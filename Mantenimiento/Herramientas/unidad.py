"""Registra una unidad de trabajo del mantenimiento y publica versiones, sin que la IA escriba un script por unidad.

Es una herramienta del mantenimiento, no de los proyectos: no se comparte con el kit. Cada unidad obliga a
tocar entre siete y diez archivos con el mismo formato; esta herramienta lo hace desde un JSON con los datos,
comprueba el resultado con el comprobador de coherencia y, si algo queda mal, restaura todo. Uso, desde la
raíz del repositorio:

    python -I Mantenimiento/Herramientas/unidad.py ids
    python -I Mantenimiento/Herramientas/unidad.py registrar DATOS.json [--simular]
    python -I Mantenimiento/Herramientas/unidad.py publicar 3.10.3 --porque "..." --comprobacion "..." [--adopcion "..."] [--simular]
    python -I Mantenimiento/Herramientas/unidad.py indices [--simular]
    python -I Mantenimiento/Herramientas/unidad.py etiquetar [--empujar] [--simular]

ids        dice el siguiente identificador de mejora (MK) y de roadmap (RK) libres.
registrar  escribe la unidad en el registro de mejoras y su índice, el CHANGELOG («Sin publicar»), la
           memoria, la bitácora, la historia y su índice y el roadmap, según el JSON (ver abajo).
publicar   convierte «Sin publicar» en una versión nueva y actualiza la versión en los documentos que la
           citan. La unidad que la publica se registra aparte con `registrar`.
indices    agrega a los índices las entradas de los tramos más recientes que les falten.
etiquetar  después de integrar la solicitud de revisión que publica una versión, pone en la punta de `main` la
           etiqueta `vX.Y.Z` y, con --empujar, la sube (DK-051, RK-133). Un equipo que actualiza el kit recibe hasta
           la última etiqueta, no hasta la punta de `main`. Exige main limpio e igual a origin/main.

El JSON de `registrar` lleva: mk, titulo, problema, regla, brecha, cambio, archivos y nota (obligatorios);
rk y fecha (opcionales; la fecha por defecto es la de hoy); changelog (lista de {tipo, linea}); memoria (texto que
se suma a «Sin publicar» del estado vigente); bitacora (texto que se suma a la línea de la sesión); historia
({titulo, texto, vigente}, donde vigente es «Estado que dejó de ser vigente»); roadmap ({cerrar: [{rk, texto}],
agregar: [«| RK-NN | ... |»]}).

Sale con 0 si escribió o simuló, y con 2 si no pudo; no deja nada a medias.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import comprobar_kit  # noqa: E402
from tramos_registro import tramo_activo  # noqa: E402

TIPOS = ("Agregado", "Cambiado", "Obsoleto", "Eliminado", "Corregido", "Seguridad")
CELDAS = ("problema", "regla", "brecha", "cambio", "archivos")
ADOPCION_POR_DEFECTO = ("Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo "
                        "el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.")
PATRONES_DE_VERSION = (
    (r"Versión metodológica: {v} · \d{{4}}-\d{{2}}-\d{{2}}", "Versión metodológica: {n} · {hoy}"),
    (r"\*\*Versión {v}, del \d{{4}}-\d{{2}}-\d{{2}}\.\*\*", "**Versión {n}, del {hoy}.**"),
    (r"Versión del kit {v} · \d{{4}}-\d{{2}}-\d{{2}}", "Versión del kit {n} · {hoy}"),
    (r"referencia kit {v}", "referencia kit {n}"),
)


def agregar_a_sin_publicar(m: "Texto", extra: str) -> None:
    """Anota `extra` como sin publicar en la memoria, sea cual sea la forma que tenga el estado vigente.

    Formas, en este orden: una viñeta «- Sin publicar: …» (se le suma al final); la frase antigua «Nada sin publicar.»;
    «. Detalle en la [historia]»; si no hay ninguna, una viñeta nueva bajo la primera viñeta del estado vigente."""
    lineas = m.s.split("\n")
    for i, linea in enumerate(lineas):
        if linea.startswith("- Sin publicar:"):
            lineas[i] = linea.rstrip().rstrip(".") + f"; {extra}."
            m.s = "\n".join(lineas)
            return
    if "Nada sin publicar." in m.s:
        m.sub("Nada sin publicar.", f"Sin publicar: {extra}.")
    elif ". Detalle en la [historia]" in m.s:
        m.sub(". Detalle en la [historia]", f"; {extra}. Detalle en la [historia]")
    else:
        for i, linea in enumerate(lineas):
            if linea.startswith("- "):
                lineas.insert(i + 1, f"- Sin publicar: {extra}.")
                m.s = "\n".join(lineas)
                return
        raise ErrorDeUso(f"{m.ruta.name}: no hay dónde anotar lo que queda sin publicar")


class ErrorDeUso(Exception):
    pass


class Texto:
    """Un archivo de texto editado en memoria: normaliza CRLF a LF y guarda con el estilo que tenía."""

    def __init__(self, ruta: Path) -> None:
        self.ruta = ruta
        self.original = ruta.read_bytes()
        crudo = self.original.decode("utf-8")
        self.crlf = "\r\n" in crudo
        self.s = crudo.replace("\r\n", "\n")

    def sub(self, viejo: str, nuevo: str) -> None:
        if self.s.count(viejo) != 1:
            raise ErrorDeUso(f"{self.ruta.name}: se esperaba encontrar una vez «{viejo[:60]}» y se encontró {self.s.count(viejo)}")
        self.s = self.s.replace(viejo, nuevo)

    def bytes_nuevos(self) -> bytes:
        return (self.s.replace("\n", "\r\n") if self.crlf else self.s).encode("utf-8")

    def cambio(self) -> bool:
        return self.bytes_nuevos() != self.original


def leer_json(ruta: Path) -> dict:
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise ErrorDeUso(f"no se pudo leer {ruta}: {error}") from error
    if not isinstance(datos, dict):
        raise ErrorDeUso("el JSON debe ser un objeto")
    return datos


def celda(texto: str) -> str:
    return " ".join(str(texto).split()).replace("|", "\\|")


def archivos_de(raiz: Path) -> dict[str, Path]:
    m = raiz / "Mantenimiento"
    return {"registro_indice": m / "REGISTRO_MEJORAS_KIT.md", "memoria": m / "MEMORIA_PERSISTENTE_KIT.md",
            "bitacora": m / "BITACORA_SESIONES.md", "historia_indice": m / "MEMORIA_HISTORIA_KIT.md",
            "roadmap": m / "ROADMAP_KIT.md", "cerradas": m / "ROADMAP_CERRADAS.md", "changelog": raiz / "CHANGELOG.md"}


def tramo_reciente(indice: Texto, base: Path) -> tuple[Path, str]:
    """Usa el mismo selector que la escritura de estado y el comprobador."""
    try:
        elegido = tramo_activo(indice.ruta, indice.s)
    except ValueError as error:
        raise ErrorDeUso(str(error)) from error
    if not elegido:
        raise ErrorDeUso(f"{indice.ruta.name} no declara secciones de tramos")
    return elegido


def insertar_tras_encabezado(texto: str, encabezado: str, linea: str) -> str:
    """Agrega `linea` como primera línea de la lista bajo `encabezado`."""
    marca = f"{encabezado}\n\n"
    if texto.count(marca) != 1:
        raise ErrorDeUso(f"no se encontró una sola vez el encabezado «{encabezado[:60]}»")
    return texto.replace(marca, marca + linea + "\n", 1)


def numero_mayor(texto: str, prefijo: str) -> int:
    return max((int(n) for n in re.findall(rf"\b{prefijo}-(\d+)\b", texto)), default=0)


def comando_ids(raiz: Path) -> list[str]:
    f = archivos_de(raiz)
    registro = f["registro_indice"].read_text(encoding="utf-8")
    roadmap = f["roadmap"].read_text(encoding="utf-8") + f["cerradas"].read_text(encoding="utf-8")
    return [f"siguiente mejora: MK-{numero_mayor(registro, 'MK') + 1}", f"siguiente roadmap: RK-{numero_mayor(roadmap, 'RK') + 1}"]


# ---------------------------------------------------------------- registrar

def validar(d: dict, raiz: Path) -> None:
    faltan = [c for c in ("mk", "titulo", *CELDAS, "nota") if not str(d.get(c, "")).strip()]
    if faltan:
        raise ErrorDeUso("faltan campos obligatorios: " + ", ".join(faltan))
    if not re.fullmatch(r"MK-\d+", d["mk"]):
        raise ErrorDeUso("mk debe ser como MK-132")
    if d.get("rk") and not re.fullmatch(r"RK-\d+", d["rk"]):
        raise ErrorDeUso("rk debe ser como RK-78")
    indice = archivos_de(raiz)["registro_indice"].read_text(encoding="utf-8")
    if re.search(rf"(?m)^- {re.escape(d['mk'])} —", indice):
        raise ErrorDeUso(f"{d['mk']} ya está en el registro de mejoras")
    for item in d.get("changelog", []):
        if item.get("tipo") not in TIPOS or not str(item.get("linea", "")).strip():
            raise ErrorDeUso(f"cada línea de changelog necesita un tipo de {', '.join(TIPOS)} y su línea")


def titulo_de_registro(d: dict, fecha: str) -> str:
    return f"{d['mk']} — {d['titulo']} · {fecha}" + (f" · {d['rk']}" if d.get("rk") else "")


def editar_changelog(c: Texto, d: dict) -> None:
    marca = "## [Sin publicar]\n"
    if c.s.count(marca) != 1:
        raise ErrorDeUso("CHANGELOG.md no tiene una sola sección «Sin publicar»")
    inicio = c.s.index(marca) + len(marca)
    siguiente = re.search(r"(?m)^## \[", c.s[inicio:])
    fin = inicio + siguiente.start() if siguiente else len(c.s)
    bloque = c.s[inicio:fin]
    for item in d["changelog"]:
        tipo, linea = item["tipo"], str(item["linea"]).strip().rstrip(".")
        enlace = f"([{d['mk']}](Mantenimiento/REGISTRO_MEJORAS_KIT.md))"
        if linea.endswith(enlace):  # la línea ya traía el enlace: no se repite (pasó en MK-209 y MK-210)
            linea = linea[: -len(enlace)].rstrip()
        nueva = f"- {linea} {enlace}.\n"
        encabezado = f"### {tipo}\n\n"
        if encabezado in bloque:
            bloque = bloque.replace(encabezado, encabezado + nueva, 1)
        else:
            posteriores = [t for t in TIPOS[TIPOS.index(tipo) + 1:] if f"### {t}\n" in bloque]
            seccion = f"### {tipo}\n\n{nueva}\n"
            if posteriores:
                bloque = bloque.replace(f"### {posteriores[0]}\n", seccion + f"### {posteriores[0]}\n", 1)
            else:
                existente = bloque.strip("\n")
                bloque = "\n" + (existente + "\n\n" if existente else "") + seccion
    c.s = c.s[:inicio] + bloque + c.s[fin:]


def plan_registrar(raiz: Path, d: dict) -> list[Texto]:
    validar(d, raiz)
    f = archivos_de(raiz)
    fecha = d.get("fecha") or date.today().isoformat()
    texto = Texto
    cambios: list[Texto] = []

    indice = texto(f["registro_indice"])
    tramo, encabezado = tramo_reciente(indice, f["registro_indice"].parent)
    linea_indice = f"- {titulo_de_registro(d, fecha)}"
    indice.s = insertar_tras_encabezado(indice.s, encabezado, linea_indice)
    registro = texto(tramo)
    entrada = (f"## {titulo_de_registro(d, fecha)}\n\n| Problema | Regla existente | Brecha | Cambio | Archivos |\n|---|---|---|---|---|\n"
               f"| {' | '.join(celda(d[c]) for c in CELDAS)} |\n\n{str(d['nota']).strip()}\n\n")
    primera = re.search(r"(?m)^## MK-", registro.s)
    if not primera and re.search(r"(?m)^## ", registro.s):
        raise ErrorDeUso(f"{tramo.name} no tiene ninguna entrada MK- donde insertar")
    posicion = primera.start() if primera else len(registro.s.rstrip())
    registro.s = registro.s[:posicion].rstrip() + "\n\n" + entrada + registro.s[posicion:]
    cambios += [indice, registro]

    if d.get("changelog"):
        c = texto(f["changelog"])
        editar_changelog(c, d)
        cambios.append(c)

    if d.get("memoria"):
        m = texto(f["memoria"])
        extra = str(d["memoria"]).strip().rstrip(".")
        agregar_a_sin_publicar(m, extra)
        cambios.append(m)

    if d.get("bitacora"):
        b = texto(f["bitacora"])
        lineas = b.s.rstrip("\n").split("\n")
        if not lineas[-1].startswith("|") or not lineas[-1].endswith(" |"):
            raise ErrorDeUso("la bitácora no termina en una fila de tabla")
        lineas[-1] = lineas[-1][:-2] + f"; {str(d['bitacora']).strip().rstrip('.')} |"
        b.s = "\n".join(lineas) + "\n"
        cambios.append(b)

    if d.get("historia"):
        h = d["historia"]
        if not all(str(h.get(k, "")).strip() for k in ("titulo", "texto", "vigente")):
            raise ErrorDeUso("historia necesita titulo, texto y vigente")
        hi = texto(f["historia_indice"])
        tramo_h, enc_h = tramo_reciente(hi, f["historia_indice"].parent)
        encabezado_h = f"{fecha} · {h['titulo']}"
        hi.s = insertar_tras_encabezado(hi.s, enc_h, f"- {encabezado_h}")
        th = texto(tramo_h)
        primera = re.search(r"(?m)^## ", th.s)
        posicion = primera.start() if primera else len(th.s.rstrip())
        th.s = (th.s[:posicion].rstrip() + f"\n\n## {encabezado_h}\n\n{str(h['texto']).strip()}\n\n"
                f"Estado que dejó de ser vigente: {str(h['vigente']).strip()}\n\n" + th.s[posicion:])
        cambios += [hi, th]

    rm = d.get("roadmap") or {}
    if rm.get("cerrar") or rm.get("agregar"):
        r = texto(f["roadmap"])
        ce = texto(f["cerradas"]) if rm.get("cerrar") else None
        for item in rm.get("cerrar", []):
            fila = next((l for l in r.s.split("\n") if l.startswith(f"| {item['rk']} |")), None)
            if fila is None:
                raise ErrorDeUso(f"{item['rk']} no está en el roadmap")
            r.s = r.s.replace(fila + "\n", "", 1)
            separador = "| ID | Qué pasó |\n|---|---|\n"
            if ce is None or ce.s.count(separador) != 1:
                raise ErrorDeUso("ROADMAP_CERRADAS.md no tiene la tabla esperada")
            ce.s = ce.s.replace(separador, separador + f"| {item['rk']} | {celda(item['texto'])} |\n", 1)
        if rm.get("agregar"):
            filas = [l for l in r.s.split("\n") if re.match(r"\| RK-\d+ \|", l)]
            ultima = max(filas, key=lambda l: int(re.match(r"\| RK-(\d+) \|", l).group(1)))
            nuevas = [str(x).strip() for x in rm["agregar"]]
            if not all(re.match(r"\| RK-\d+ \|.*\|$", x) for x in nuevas):
                raise ErrorDeUso("cada fila de roadmap.agregar debe ser «| RK-NN | ... |»")
            r.s = r.s.replace(ultima + "\n", ultima + "\n" + "\n".join(nuevas) + "\n", 1)
        cambios.append(r)
        if ce is not None:
            cambios.append(ce)
    return cambios


# ---------------------------------------------------------------- publicar

def tipo_de_cambio(anterior: str, nueva: str) -> str:
    a, n = (tuple(int(p) for p in v.split(".")) for v in (anterior, nueva))
    if n <= a:
        raise ErrorDeUso(f"la versión {nueva} no es posterior a la {anterior}")
    return "MAYOR" if n[0] > a[0] else "MENOR" if n[1] > a[1] else "PARCHE"


def archivos_que_citan(raiz: Path, version: str) -> list[Path]:
    try:
        resultado = subprocess.run(["git", "-C", str(raiz), "grep", "-l", "-F", version, "--", ".", ":!Mantenimiento", ":!CHANGELOG.md", ":!Documentos/CHANGELOG_ANTERIOR.md"],
                                   capture_output=True, check=False)
        if resultado.returncode in (0, 1):  # 1: Git funcionó y no encontró nada
            return [raiz / p for p in resultado.stdout.decode("utf-8").split("\n") if p.strip()]
    except OSError:
        pass
    return [p for p in raiz.rglob("*.md") if "Mantenimiento" not in p.relative_to(raiz).parts and p.name not in ("CHANGELOG.md", "CHANGELOG_ANTERIOR.md")
            and version in p.read_text(encoding="utf-8", errors="ignore")]


def plan_publicar(raiz: Path, nueva: str, porque: str, comprobacion: str, adopcion: str, hoy: str) -> tuple[list[Texto], list[str]]:
    if not re.fullmatch(r"\d+\.\d+\.\d+", nueva):
        raise ErrorDeUso("la versión debe ser como 3.10.3")
    f = archivos_de(raiz)
    c = Texto(f["changelog"])
    m = re.search(r"(?m)^## \[(\d+\.\d+\.\d+)\] - \d{4}-\d{2}-\d{2}$", c.s)
    if not m:
        raise ErrorDeUso("CHANGELOG.md no tiene una versión publicada")
    anterior = m.group(1)
    tipo = tipo_de_cambio(anterior, nueva)
    inicio = c.s.index("## [Sin publicar]\n") + len("## [Sin publicar]\n")
    cuerpo = c.s[inicio:m.start()].strip("\n")
    if not cuerpo:
        raise ErrorDeUso("«Sin publicar» está vacío: no hay nada que publicar")
    nuevo_bloque = (f"\n## [{nueva}] - {hoy}\n\nPor qué {tipo}: {porque.strip()}\n\n{cuerpo}\n\n### Para adoptarla\n\n{adopcion.strip()}\n\n"
                    f"### Comprobación\n\n{comprobacion.strip()}\n\n")
    c.s = c.s[:inicio] + nuevo_bloque + c.s[m.start():]
    cambios = [c]
    sin_tocar = []
    for ruta in archivos_que_citan(raiz, anterior):
        t = Texto(ruta)
        total = 0
        for patron, reemplazo in PATRONES_DE_VERSION:
            t.s, n = re.subn(patron.format(v=re.escape(anterior)), reemplazo.format(n=nueva, hoy=hoy), t.s)
            total += n
        lineas = t.s.splitlines(keepends=True)
        cabecera, n = re.subn(rf"\bkit {re.escape(anterior)}\b", f"kit {nueva}", "".join(lineas[:10]))
        t.s = cabecera + "".join(lineas[10:])
        total += n
        if total:
            cambios.append(t)
        else:
            sin_tocar.append(f"{ruta.relative_to(raiz).as_posix()} menciona {anterior} y no se cambió: revíselo")
    mem = Texto(f["memoria"])
    if f"kit {anterior} en `main`" in mem.s:
        mem.s = mem.s.replace(f"kit {anterior} en `main`", f"kit {nueva} en `main`", 1)
        cambios.append(mem)
    return cambios, sin_tocar


# ---------------------------------------------------------------- etiquetar

def _git(raiz: Path, *args: str) -> tuple[int, str]:
    try:
        r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=False)
    except OSError as error:
        raise ErrorDeUso(f"no se pudo ejecutar Git: {error}") from error
    return r.returncode, (r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")).strip()


def etiquetar(raiz: Path, simular: bool, empujar: bool) -> list[str]:
    """Pone la etiqueta `vX.Y.Z` de la versión publicada en la punta de la rama principal, ya integrada (DK-051, RK-133).

    Un equipo que usa el kit recibe solo versiones publicadas: «Actualizar el kit» y el aviso de la retoma comparan contra
    la última etiqueta `v*`, no contra la punta de `main`, que puede traer trabajo entre dos publicaciones. La etiqueta
    se pone después de integrar la solicitud de revisión que publica la versión, nunca antes: por eso no es parte de `publicar`.
    """
    leido = re.search(r"Versión metodológica: (\d+\.\d+\.\d+)", (raiz / "README.md").read_text(encoding="utf-8"))
    if not leido:
        raise ErrorDeUso("el README no declara la versión")
    version = leido.group(1)
    publicada = re.search(r"(?m)^## \[(\d+\.\d+\.\d+)\] - \d{4}-\d{2}-\d{2}$", (raiz / "CHANGELOG.md").read_text(encoding="utf-8"))
    if not publicada or publicada.group(1) != version:
        raise ErrorDeUso(f"el README dice {version} y la última versión publicada en el CHANGELOG es {publicada.group(1) if publicada else 'ninguna'}: publica antes la versión")
    etiqueta = f"v{version}"
    if _git(raiz, "rev-parse", "--git-dir")[0] != 0:
        raise ErrorDeUso("la raíz no es un repositorio Git")
    rama = _git(raiz, "branch", "--show-current")[1]
    if rama != "main":
        raise ErrorDeUso(f"la etiqueta se pone en la rama principal, y esta es «{rama or 'sin rama'}»: integra antes la solicitud de revisión y cambia a main")
    if _git(raiz, "status", "--porcelain")[1]:
        raise ErrorDeUso("hay cambios sin guardar: no se etiqueta con el árbol sucio")
    codigo, salida = _git(raiz, "fetch", "--quiet", "origin")
    if codigo != 0:
        raise ErrorDeUso(f"no se pudo consultar el remoto: {salida}")
    local, remoto = _git(raiz, "rev-parse", "HEAD")[1], _git(raiz, "rev-parse", "origin/main")[1]
    if local != remoto:
        raise ErrorDeUso("main no coincide con origin/main: trae lo integrado (git pull) y vuelve a intentarlo, para no etiquetar un commit que el remoto no tiene")
    if _git(raiz, "tag", "--list", etiqueta)[1]:
        raise ErrorDeUso(f"la etiqueta {etiqueta} ya existe")
    informe = [f"{'Se pondría' if simular else 'Puesta'} la etiqueta {etiqueta} en {local[:7]}" + (" y se subiría a origin" if empujar else "")]
    if simular:
        return informe
    codigo, salida = _git(raiz, "tag", "-a", etiqueta, "-m", f"Kit Universal {version}")
    if codigo != 0:
        raise ErrorDeUso(f"no se pudo crear la etiqueta: {salida}")
    if empujar:
        codigo, salida = _git(raiz, "push", "origin", etiqueta)
        if codigo != 0:
            raise ErrorDeUso(f"la etiqueta {etiqueta} se creó en local pero no se pudo subir ({salida}); súbela con `git push origin {etiqueta}`")
        informe.append(f"Subida a origin: los equipos que actualicen el kit recibirán la {version}.")
    else:
        informe.append(f"Falta subirla: `git push origin {etiqueta}`; hasta entonces ningún otro equipo la ve.")
    return informe


# ---------------------------------------------------------------- índices

def plan_indices(raiz: Path) -> tuple[list[Texto], list[str]]:
    f = archivos_de(raiz)
    informe, cambios = [], []
    for clave in ("historia_indice", "registro_indice"):
        indice = Texto(f[clave])
        base = f[clave].parent
        tramo, encabezado = tramo_reciente(indice, base)
        texto = tramo.read_text(encoding="utf-8")
        titulos = re.findall(r"(?m)^## (.+)$", texto)
        faltan = [t for t in titulos if f"- {t}\n" not in indice.s]
        if faltan:
            # se agregan en el orden del tramo, tras el encabezado de su sección
            marca = f"{encabezado}\n\n"
            if indice.s.count(marca) != 1:
                raise ErrorDeUso(f"no se encontró el encabezado de {tramo.name} en {f[clave].name}")
            lineas = "".join(f"- {t}\n" for t in faltan)
            indice.s = indice.s.replace(marca, marca + lineas, 1)
            informe.append(f"{f[clave].name}: {len(faltan)} entradas de {tramo.name} no estaban en el índice")
            cambios.append(indice)
    return cambios, informe


# ---------------------------------------------------------------- escritura con restauración

def aplicar(raiz: Path, cambios: list[Texto], simular: bool) -> list[str]:
    """Escribe los cambios, los comprueba con el comprobador de coherencia y restaura todo si algo quedó mal."""
    reales = [c for c in cambios if c.cambio()]
    informe = [f"{'Se escribirían' if simular else 'Escritos'} {len(reales)} archivos: " + ", ".join(c.ruta.relative_to(raiz).as_posix() for c in reales)]
    if simular:
        return informe
    previos = set(comprobar_kit.comprobar(raiz))
    for c in reales:
        c.ruta.write_bytes(c.bytes_nuevos())
    problemas = [p for p in comprobar_kit.comprobar(raiz) if p not in previos]
    if problemas:
        for c in reales:
            c.ruta.write_bytes(c.original)
        raise ErrorDeUso("el comprobador de coherencia halló problemas y se restauró todo:\n" + "\n".join(problemas[:10]))
    informe.append("Comprobador de coherencia: 0 problemas.")
    return informe


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--raiz", type=Path, default=Path(__file__).resolve().parents[2], help="raíz del repositorio del kit")
    sub = a.add_subparsers(dest="orden", required=True)
    sub.add_parser("ids")
    r = sub.add_parser("registrar")
    r.add_argument("datos", type=Path)
    p = sub.add_parser("publicar")
    p.add_argument("version")
    p.add_argument("--porque", required=True)
    p.add_argument("--comprobacion", required=True)
    p.add_argument("--adopcion", default=ADOPCION_POR_DEFECTO)
    sub.add_parser("indices")
    e = sub.add_parser("etiquetar")
    e.add_argument("--empujar", action="store_true", help="subir la etiqueta a origin después de crearla")
    for o in (r, p, e, sub.choices["indices"]):
        o.add_argument("--simular", action="store_true")
    args = a.parse_args(argumentos)
    raiz = args.raiz.resolve()
    try:
        if args.orden == "ids":
            informe = comando_ids(raiz)
        elif args.orden == "registrar":
            informe = aplicar(raiz, plan_registrar(raiz, leer_json(args.datos)), args.simular)
        elif args.orden == "publicar":
            cambios, avisos = plan_publicar(raiz, args.version, args.porque, args.comprobacion, args.adopcion, date.today().isoformat())
            informe = aplicar(raiz, cambios, args.simular) + avisos
            informe.append("Falta: registrar la unidad que publica (`registrar`) y ejecutar `instalar.py` para actualizar los comandos instalados.")
        elif args.orden == "etiquetar":
            informe = etiquetar(raiz, args.simular, args.empujar)
        else:
            cambios, avisos = plan_indices(raiz)
            informe = (aplicar(raiz, cambios, args.simular) if cambios else ["Los índices ya recogen todas las entradas de los tramos más recientes."]) + avisos
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print("\n".join(informe))
    return 0


if __name__ == "__main__":
    sys.exit(main())
