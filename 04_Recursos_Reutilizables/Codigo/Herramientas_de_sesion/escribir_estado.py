"""Lo mecánico de escribir el corte de una sesión y de colocar el bloqueo de una pausa.

Lo usa `sesion.py` (órdenes `estado` y `bloqueo`). A diferencia de `estado_proyecto.py`, escribe en el
proyecto, y por eso cada orden comprueba lo escrito y, si algo no coincide, deja los archivos como estaban.

- `estado`: la IA redacta el estado vigente nuevo en un archivo aparte; esta orden lo pone en la memoria y
  pasa el anterior, sin cambiar su texto, a la historia de la memoria con su fecha. Así la IA no lee ni
  edita la historia, que crece en cada sesión.
- `bloqueo`: copia o fusiona en `.claude/settings.json` la regla de `pausa.settings.json` del kit. No la
  retira: retirarla es de la persona, porque la regla existe para que la IA no escriba durante la pausa.
"""

from __future__ import annotations

import json
import os
import re
from datetime import date
from pathlib import Path

import estado_proyecto as ep

ENTRADA_DE_HISTORIA = re.compile(r"^## ")
FECHA = re.compile(r"\d{4}-\d{2}-\d{2}")
ENLACE_MD = re.compile(r"\]\(<?([^()<>]+?\.md)>?(?:#[^)]*)?\)")
REGLA_DE_PAUSA = Path(__file__).resolve().parents[2] / "Adaptadores" / "Claude_Code" / "pausa.settings.json"


IDENTIFICADOR = re.compile(r"\b[A-Z]{1,6}-\d{1,4}\b")
MARCA_DE_PENDIENTE = re.compile(r"\[(?:PREVISTO|INCOMPLETO|INFERIDO|vence \d{4}-\d{2}-\d{2})\]")
EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
TOPE_DOCUMENTO_BUSCADO = 2 * 1024 * 1024
LIMITE_LISTADO = 12


class ErrorDeEscritura(Exception):
    pass


def lo_que_sale(raiz: Path, memoria: Path, anterior: str, nuevo: str) -> list[str]:
    """Avisos sobre lo que sale del estado vigente al reemplazarlo, para que nada pendiente quede sin lugar.

    Un identificador (RK-30, DK-046, C-34…) que estaba en el estado anterior y ya no está en el nuevo, y que no aparece en
    ningún otro documento del proyecto (sin contar la memoria, su historia ni la bitácora, que solo dicen qué pasó), se
    avisa: si era un pendiente, se pierde de vista. Lo mismo para las líneas con una marca de pendiente (`[PREVISTO]`,
    `[INCOMPLETO]`, `[INFERIDO]`, `[vence …]`) cuyo comienzo ya no figura. Son avisos: no impiden escribir.
    """
    salen = sorted(set(IDENTIFICADOR.findall(anterior)) - set(IDENTIFICADOR.findall(nuevo)))
    sin_lugar = set(salen)
    if sin_lugar:
        memoria = memoria.resolve()
        for carpeta, subcarpetas, nombres in os.walk(raiz):
            subcarpetas[:] = [d for d in subcarpetas if d not in EXCLUIDAS and "histor" not in d.lower()]
            for nombre in nombres:
                ruta = Path(carpeta) / nombre
                minuscula = nombre.lower()
                if (not minuscula.endswith(".md") or ruta.resolve() == memoria or "histor" in minuscula
                        or "bitacora" in minuscula or "bitácora" in minuscula):
                    continue
                try:
                    if ruta.stat().st_size > TOPE_DOCUMENTO_BUSCADO:
                        continue
                    sin_lugar -= set(IDENTIFICADOR.findall(ruta.read_text(encoding="utf-8", errors="ignore")))
                except OSError:
                    continue
                if not sin_lugar:
                    break
            if not sin_lugar:
                break
    pendientes = []
    for linea in anterior.split("\n"):
        if MARCA_DE_PENDIENTE.search(linea):
            comienzo = linea.lstrip("- ").strip()[:50]
            if comienzo and comienzo not in nuevo:
                pendientes.append(comienzo)
    avisos = []
    if sin_lugar:
        avisos.append("Aviso: salen del estado vigente y no están en ningún otro documento del proyecto: " + ", ".join(sorted(sin_lugar)[:LIMITE_LISTADO])
                      + (f" (+{len(sin_lugar) - LIMITE_LISTADO} más)" if len(sin_lugar) > LIMITE_LISTADO else "")
                      + ". Si alguno es un pendiente o una decisión, anótelo en el roadmap, los casos o las decisiones antes de seguir.")
    if pendientes:
        avisos.append("Aviso: líneas con marca de pendiente del estado anterior que ya no figuran: "
                      + "; ".join(f"«{c}…»" for c in pendientes[:LIMITE_LISTADO]) + ". Confirme que ya se hicieron o vuelva a ponerlas.")
    if not avisos:
        avisos.append(f"Lo que sale del estado vigente ({len(salen)} identificadores) tiene lugar en otros documentos, y no se perdió ninguna marca de pendiente.")
    return avisos


def leer_con_saltos(ruta: Path) -> tuple[str, str]:
    """Texto con saltos LF y el salto original del archivo."""
    crudo = ruta.read_bytes()
    if crudo.startswith(b"\xef\xbb\xbf"):
        raise ErrorDeEscritura(f"{ruta.name} empieza con BOM; no se toca")
    texto = crudo.decode("utf-8")
    salto = "\r\n" if "\r\n" in texto else "\n"
    return texto.replace("\r\n", "\n"), salto


def escribir_con_saltos(ruta: Path, texto: str, salto: str) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_name(ruta.name + ".tmp")
    temporal.write_bytes(texto.replace("\n", salto).encode("utf-8"))
    os.replace(temporal, ruta)


# ---------------------------------------------------------------- estado vigente

def limites_del_estado(texto: str) -> tuple[int, int] | None:
    """Líneas [inicio, fin) del apartado «Estado vigente»."""
    lineas = texto.split("\n")
    for i, linea in enumerate(lineas):
        m = ep.ENCABEZADO.match(linea)
        if m and "estado vigente" in m.group(2).lower():
            nivel = len(m.group(1))
            for j in range(i + 1, len(lineas)):
                s = ep.ENCABEZADO.match(lineas[j])
                if s and len(s.group(1)) <= nivel:
                    return i, j
            return i, len(lineas)
    return None


def ubicar_historia(memoria: Path, texto_memoria: str, indicada: Path | None) -> Path | None:
    """El archivo de historia: el indicado; el que la memoria enlaza; uno `*HISTORIA*.md` junto a ella.
    None si la historia es una sección del mismo archivo (o no hay ninguna)."""
    if indicada:
        return indicada
    for m in ENLACE_MD.finditer(texto_memoria):
        candidato = (memoria.parent / m.group(1).strip()).resolve()
        if "HISTORIA" in candidato.name.upper() and candidato.is_file():
            return candidato
    junto = sorted(p for p in memoria.parent.glob("*.md") if "HISTORIA" in p.name.upper())
    return junto[0] if junto else None


def tramo_mas_reciente(indice: Path, texto: str) -> Path | None:
    """Si la historia es un índice de tramos (regla 8), el tramo `…_y_siguientes.md` que enlaza."""
    for m in ENLACE_MD.finditer(texto):
        if m.group(1).strip().endswith("_y_siguientes.md"):
            candidato = (indice.parent / m.group(1).strip()).resolve()
            if candidato.is_file():
                return candidato
    return None


def reciente_primero(lineas: list[str]) -> bool:
    """El orden de las entradas fechadas; sin dos fechas para comparar, la más reciente va primero."""
    fechas = [FECHA.search(l).group(0) for l in lineas if ENTRADA_DE_HISTORIA.match(l) and FECHA.search(l)]
    return len(fechas) < 2 or fechas[0] >= fechas[-1]


def insertar_entrada(texto: str, entrada: str, nivel_seccion: str | None = None) -> str:
    """Pone la entrada en su lugar según el orden del archivo. Con `nivel_seccion`, dentro de esa sección
    del mismo archivo (memoria pequeña con la historia al final)."""
    lineas = texto.split("\n")
    inicio, fin = 0, len(lineas)
    if nivel_seccion is not None:
        for i, l in enumerate(lineas):
            m = ep.ENCABEZADO.match(l)
            if m and m.group(2).lower().startswith(nivel_seccion):
                inicio, fin = i + 1, len(lineas)
                for j in range(i + 1, len(lineas)):
                    s = ep.ENCABEZADO.match(lineas[j])
                    if s and len(s.group(1)) <= len(m.group(1)):
                        fin = j
                        break
                break
        marca = "### "
    else:
        marca = "## "
    zona = lineas[inicio:fin]
    entradas = [k for k, l in enumerate(zona) if l.startswith(marca)]
    bloque = entrada.rstrip("\n").split("\n")
    if nivel_seccion is not None:
        bloque[0] = "#" + bloque[0]
    if entradas and reciente_primero([zona[k].replace(marca, "## ", 1) for k in entradas]):
        k = inicio + entradas[0]
        nuevas = lineas[:k] + bloque + [""] + lineas[k:]
    else:
        k = fin
        while k > inicio and not lineas[k - 1].strip():
            k -= 1
        nuevas = lineas[:k] + [""] + bloque + [""] + lineas[k:]
        if not entradas and inicio == 0 and k == 0:
            nuevas = bloque + [""] + lineas
    return "\n".join(nuevas)


LINEA_NUMERADA = re.compile(r"^- ([A-Za-z]+-?)(\d+) — ")


def ancla_de(titulo: str) -> str:
    """Ancla de un encabezado como la calcula GitHub: minúsculas, sin puntuación, espacios a guiones."""
    return re.sub(r"[^\w\- ]", "", titulo.strip().lower()).replace(" ", "-")


def encabezado_de_entrada(texto_destino: str, hoy: date, titulo: str) -> str:
    """El encabezado de la entrada en el formato que ya usa el archivo: «título · fecha» o «fecha · título»."""
    if hoy.isoformat() in titulo:
        return titulo  # el título ya trae la fecha: no se repite
    previos = [l[3:] for l in texto_destino.split("\n") if l.startswith("## ")]
    if previos and sum(bool(re.search(r"· \d{4}-\d{2}-\d{2}", p)) and not FECHA.match(p) for p in previos) > len(previos) / 2:
        return f"{titulo} · {hoy.isoformat()}"
    return f"{hoy.isoformat()} · {titulo}"


def linea_en_indice(texto_indice: str, tramo: Path, indice: Path, encabezado: str) -> str:
    """Agrega la línea de la entrada en la sección del tramo del índice, en su formato y en su orden.

    La sección se reconoce por un encabezado de cualquier nivel que nombra el tramo. Si sus líneas van numeradas
    (`- E42 — [título](<tramo#ancla>)`), la nueva sigue la numeración y enlaza la entrada; si no, es `- encabezado`.
    Va al final si la lista crece hacia abajo (números o fechas ascendentes) y al principio si no."""
    lineas = texto_indice.split("\n")
    nombre = tramo.name
    for i, l in enumerate(lineas):
        m = ep.ENCABEZADO.match(l)
        if not (m and len(m.group(1)) >= 2 and nombre in l):
            continue
        k = i + 1
        while k < len(lineas) and not lineas[k].strip():
            k += 1
        fin = k
        while fin < len(lineas) and lineas[fin].startswith("- "):
            fin += 1
        items = lineas[k:fin]
        numeradas = [LINEA_NUMERADA.match(x) for x in items]
        if items and all(numeradas):
            numeros = [int(x.group(2)) for x in numeradas]
            ancho = len(numeradas[-1].group(2))
            enlace = Path(os.path.relpath(tramo.resolve(), indice.parent.resolve())).as_posix()
            nueva = f"- {numeradas[-1].group(1)}{max(numeros) + 1:0{ancho}d} — [{encabezado}](<{enlace}#{ancla_de(encabezado)}>)"
            al_final = numeros[0] <= numeros[-1]
        else:
            nueva = f"- {encabezado}"
            fechas = [FECHA.search(x).group(0) for x in items if FECHA.search(x)]
            al_final = len(fechas) >= 2 and fechas[0] < fechas[-1]
        posicion = fin if al_final else k
        return "\n".join(lineas[:posicion] + [nueva] + lineas[posicion:])
    raise ErrorDeEscritura(f"el índice {indice.name} no tiene la sección del tramo {nombre}")


ENLACE_RELATIVO = re.compile(r"(\]\()(<?)([^()<>\s]+?|[^()<>]+?)(>?)((?:#[^)]*)?\))")


def ajustar_enlaces(texto: str, desde: Path, hacia: Path) -> str:
    """Rehace los enlaces relativos de un texto que pasa de la carpeta `desde` a la carpeta `hacia`."""
    if desde.resolve() == hacia.resolve():
        return texto

    def cambiar(m: re.Match) -> str:
        ruta = m.group(3)
        if re.match(r"^[a-z][a-z0-9+.-]*:|^/|^#", ruta, re.IGNORECASE) or not ruta:
            return m.group(0)
        nueva = Path(os.path.relpath((desde / ruta).resolve(), hacia.resolve())).as_posix()
        return f"{m.group(1)}{m.group(2)}{nueva}{m.group(4)}{m.group(5)}"

    return ENLACE_RELATIVO.sub(cambiar, texto)


def reemplazar_estado(raiz: Path, nuevo: Path, titulo: str | None, hoy: date, historia: Path | None = None,
                      forzar: bool = False, simular: bool = False) -> list[str]:
    memoria = ep.ubicar_memoria(raiz)
    if not memoria:
        raise ErrorDeEscritura("no se encontró la memoria persistente")
    texto, salto = leer_con_saltos(memoria)
    limites = limites_del_estado(texto)
    if not limites:
        raise ErrorDeEscritura(f"{memoria.name} no tiene un apartado «Estado vigente»: sepárelo primero (componente 04)")
    nuevo_texto, _ = leer_con_saltos(nuevo)
    nuevo_texto = nuevo_texto.strip("\n")
    primera = nuevo_texto.split("\n", 1)[0]
    m = ep.ENCABEZADO.match(primera)
    if not m or "estado vigente" not in m.group(2).lower():
        raise ErrorDeEscritura("el estado nuevo debe empezar con su encabezado, por ejemplo «## Estado vigente — AAAA-MM-DD»")
    tamano = len(nuevo_texto.encode("utf-8"))
    if tamano > ep.TOPE_ESTADO and not forzar:
        raise ErrorDeEscritura(f"el estado nuevo pesa {ep.kb(tamano)} y debe caber en unos {ep.kb(ep.TOPE_ESTADO)}: "
                               "lo que sobra es historia o va a otro registro (use --forzar solo si el responsable lo acepta)")
    lineas = texto.split("\n")
    i, j = limites
    anterior = "\n".join(lineas[i:j]).strip("\n")
    cuerpo_anterior = "\n".join(lineas[i + 1:j]).strip("\n")
    if [l.rstrip() for l in anterior.split("\n")] == [l.rstrip() for l in nuevo_texto.split("\n")]:
        return [f"Memoria: `{memoria.relative_to(raiz).as_posix()}`: el estado vigente ya es este; no se escribió nada (un cierre repetido no duplica la historia)."]
    fecha_anterior = FECHA.search(lineas[i])
    titulo = titulo or f"Estado vigente anterior{' (' + fecha_anterior.group(0) + ')' if fecha_anterior else ''}"
    cuerpo_movido = cuerpo_anterior

    def entrada_para(carpeta: Path, encabezado: str) -> str:
        nonlocal cuerpo_movido
        cuerpo_movido = ajustar_enlaces(cuerpo_anterior, memoria.parent, carpeta)
        return f"## {encabezado}\n\n{cuerpo_movido}\n"
    memoria_nueva = "\n".join(lineas[:i] + nuevo_texto.split("\n") + [""] + lineas[j:]).rstrip("\n") + "\n"

    destino = ubicar_historia(memoria, texto, historia)
    cambios: list[tuple[Path, str, str]] = []  # (archivo, texto nuevo, salto)
    informe = [f"Memoria: `{memoria.relative_to(raiz).as_posix()}`: estado vigente reemplazado ({ep.kb(tamano)})."]
    informe += lo_que_sale(raiz, memoria, anterior, nuevo_texto)
    if destino is None and any(ep.ENCABEZADO.match(l) and ep.ENCABEZADO.match(l).group(2).lower().startswith("historia")
                               for l in memoria_nueva.split("\n")):
        entrada = entrada_para(memoria.parent, encabezado_de_entrada(memoria_nueva.replace("\n### ", "\n## "), hoy, titulo))
        memoria_nueva = insertar_entrada(memoria_nueva, entrada, "historia")
        informe.append("Historia: la sección «Historia» de la misma memoria.")
    else:
        if destino is None:
            destino = memoria.with_name("MEMORIA_HISTORIA.md")
            base, salto_h = ("# Historia de la memoria\n\nLo que fue vigente y dejó de serlo. No se reescribe.\n", salto)
            informe.append(f"Historia: no había; se crea `{destino.relative_to(raiz).as_posix()}`. El estado vigente debería enlazarla.")
        else:
            base, salto_h = leer_con_saltos(destino)
        tramo = tramo_mas_reciente(destino, base)
        if tramo:
            texto_tramo, salto_t = leer_con_saltos(tramo)
            encabezado = encabezado_de_entrada(texto_tramo, hoy, titulo)
            entrada = entrada_para(tramo.parent, encabezado)
            cambios.append((tramo, insertar_entrada(texto_tramo, entrada), salto_t))
            cambios.append((destino, linea_en_indice(base, tramo, destino, encabezado), salto_h))
            informe.append(f"Historia: índice `{destino.relative_to(raiz).as_posix()}` y su tramo `{tramo.relative_to(raiz).as_posix()}`.")
        else:
            entrada = entrada_para(destino.parent, encabezado_de_entrada(base, hoy, titulo))
            cambios.append((destino, insertar_entrada(base, entrada), salto_h))
            if not any(l.startswith("Historia:") for l in informe):
                informe.append(f"Historia: `{destino.relative_to(raiz).as_posix()}`.")
        if destino.name not in nuevo_texto:
            informe.append(f"Aviso: el estado nuevo no enlaza `{destino.name}`.")
    cambios.insert(0, (memoria, memoria_nueva, salto))
    if simular:
        return ["Simulado: no se escribió nada."] + informe + ["", "Entrada que pasaría a la historia:", "", entrada]

    originales = {ruta: (ruta.read_bytes() if ruta.exists() else None) for ruta, _, _ in cambios}
    try:
        for ruta, contenido, s in cambios:
            escribir_con_saltos(ruta, contenido, s)
        # Comprobación sobre lo escrito: el estado nuevo está; el anterior, una vez y entero, en la historia.
        escrita, _ = leer_con_saltos(memoria)
        if nuevo_texto not in escrita or (anterior in escrita and anterior != nuevo_texto):
            raise ErrorDeEscritura("la memoria escrita no quedó como se esperaba")
        historia_escrita = "".join(leer_con_saltos(r)[0] for r, _, _ in cambios)
        if historia_escrita.count(cuerpo_movido) < 1:
            raise ErrorDeEscritura("el estado anterior no quedó en la historia")
    except Exception:
        for ruta, original in originales.items():
            if original is None:
                ruta.unlink(missing_ok=True)
            else:
                ruta.write_bytes(original)
        raise
    return informe


# ---------------------------------------------------------------- bloqueo de la pausa

def regla_de_pausa() -> list[str]:
    datos = json.loads(REGLA_DE_PAUSA.read_text(encoding="utf-8"))
    return list(datos["permissions"]["deny"])


def estado_del_bloqueo(raiz: Path) -> tuple[bool, str]:
    ajustes = raiz / ".claude" / "settings.json"
    if not ajustes.is_file():
        return False, "no hay `.claude/settings.json`"
    try:
        datos = json.loads(ajustes.read_text(encoding="utf-8-sig"))
    except ValueError as error:
        return False, f"`.claude/settings.json` no es JSON válido ({error})"
    deny = (datos.get("permissions") or {}).get("deny") or [] if isinstance(datos, dict) else []
    faltan = [r for r in regla_de_pausa() if r not in deny]
    return (not faltan), ("tiene la regla de la pausa" if not faltan else "no tiene la regla de la pausa")


def colocar_bloqueo(raiz: Path, simular: bool = False) -> list[str]:
    ajustes = raiz / ".claude" / "settings.json"
    reglas = regla_de_pausa()
    if ajustes.is_file():
        crudo = ajustes.read_bytes()
        try:
            datos = json.loads(crudo.decode("utf-8-sig"))
        except ValueError as error:
            raise ErrorDeEscritura(f"`.claude/settings.json` no es JSON válido ({error}); no se toca: corríjalo a mano") from error
        if not isinstance(datos, dict):
            raise ErrorDeEscritura("`.claude/settings.json` no es un objeto JSON; no se toca")
        permisos = datos.setdefault("permissions", {})
        if not isinstance(permisos, dict) or not isinstance(permisos.setdefault("deny", []), list):
            raise ErrorDeEscritura("`permissions.deny` de `.claude/settings.json` no tiene la forma esperada; no se toca")
        nuevas = [r for r in reglas if r not in permisos["deny"]]
        if not nuevas:
            return ["El bloqueo ya estaba: `.claude/settings.json` tiene la regla de la pausa. No se cambió nada."]
        permisos["deny"].extend(nuevas)
        accion = "fusionada en el `.claude/settings.json` existente, que conserva lo que tenía"
    else:
        crudo = None
        datos = {"permissions": {"deny": reglas}}
        accion = "copiada como `.claude/settings.json`"
    texto = json.dumps(datos, ensure_ascii=False, indent=2) + "\n"
    if simular:
        return [f"Simulado: la regla se habría {accion.split(' ', 1)[0]} así:", "", texto]
    escribir_con_saltos(ajustes, texto, "\n")
    try:
        if json.loads(ajustes.read_text(encoding="utf-8")) != datos:
            raise ErrorDeEscritura("lo escrito no coincide")
    except (ValueError, ErrorDeEscritura):
        if crudo is None:
            ajustes.unlink(missing_ok=True)
        else:
            ajustes.write_bytes(crudo)
        raise
    return [f"Bloqueo colocado: regla {accion}.",
            "Desde ahora Claude Code no puede editar ni crear archivos en esta carpeta. No impide que un script escriba.",
            "Se retira a mano, al reactivar: borrar la regla `" + "`, `".join(reglas) + "` de `.claude/settings.json` (o el archivo, si solo tiene eso)."]
