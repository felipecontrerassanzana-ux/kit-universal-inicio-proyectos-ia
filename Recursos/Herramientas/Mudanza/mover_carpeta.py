r"""Mueve una carpeta que agrupa proyectos copiando y verificando, y rehace todo lo que dependía de su ruta, en este equipo.

Sirve para cualquier ruta de origen y de destino, por ejemplo subir los proyectos de `Documentos\Proyectos IA\ChatGPT`
a `Documentos\Proyectos IA`. Con un solo proyecto, use `mover_proyecto.py`. Uso:

    python mover_carpeta.py ANTES DESPUES                      # comprobación: no escribe nada
    python mover_carpeta.py ANTES DESPUES --comprobar-uso      # además, qué carpetas están en uso y si hay espacio
    python mover_carpeta.py ANTES DESPUES --aplicar [--forzar] # copia, verifica y reescribe; el original no se toca
    python mover_carpeta.py ANTES --listar-json                # qué hay en el primer nivel, con su peso y su estado de Git
    python mover_carpeta.py ANTES DESPUES --solo A B ...       # lleva solo esos elementos; los demás se quedan en ANTES
    python mover_carpeta.py --borrar-original REGISTRO [--aplicar]   # paso aparte: sin --aplicar solo comprueba
    python mover_carpeta.py --revisar-restos REGISTRO [--aplicar]    # paso aparte: revisa (y con --aplicar repara) las rutas

  ANTES, DESPUES  rutas absolutas actual y nueva. Cada ruta que estaba bajo ANTES pasa a estar bajo DESPUES.
  --aplicar       escribe. Sin ella no se escribe nada, nunca.
  --modo          «copiar» (el predeterminado) o «mover». Copiar duplica, prueba que la copia es idéntica y deja el original
                  intacto; mover lo renombra (rápido, sin copia ni prueba, solo en el mismo disco).
  --registro      carpeta donde se deja el registro de cada mudanza (por defecto ~/.kit-universal/mudanzas).
  --forzar        aplica aunque algún proyecto tenga cambios sin guardar en Git (la comprobación los lista).
  --solo          lleva solo los elementos nombrados del primer nivel de ANTES (por defecto, todos). Los que se quedan siguen en ANTES
                  como vecinos: sus referencias a lo que se fue se reescriben en su sitio, y las referencias a lo que se queda no cambian.
                  Con --solo, el destino se crea si no existe y ANTES no se quita. Las rutas se reescriben elemento por elemento, no por prefijo.
  --sin-vecinos   no revisa los proyectos que ya estaban en la carpeta de destino.
  --revisar-restos REGISTRO   revisa, en solo lectura, si tras la mudanza cuyo registro es esa carpeta queda algo apuntando a la ruta
                  antigua (el barrido de `restos_de_ruta.py`); con --aplicar repara lo reescribible, con respaldo, y no toca un proyecto
                  con cambios sin guardar en Git salvo con --forzar (tras una mudanza lo están los que ella reescribió). Termina con `REVISION_DE_RUTAS: SIN_RESTOS` o `CON_RESTOS`.
  --incluir-historicas  reescribe también las carpetas históricas (por defecto son cortes congelados).
  --no-reinstalar no vuelve a instalar los comandos del kit.
  --comprobar-uso en la comprobación, mira además qué carpetas están en uso (las renombra un instante y las devuelve) y si hay
                  espacio, y termina con una línea `LISTO_PARA_MOVER: SI` o `NO (motivo)`. Con --aplicar se comprueba siempre. Al copiar, que algo esté
                  en uso se avisa y no impide copiar. Al copiar, además, prevé sin escribir nada los restos de la ruta antigua que la
                  mudanza dejaría (el mismo barrido de la fase 7b, calculado sobre el origen), y si habría alguno que bloquea dice `NO`.
                  Recorre todos los archivos de los proyectos, así que con mucho contenido tarda minutos.
  --borrar-original REGISTRO   borra el original de una mudanza completa, tras volver a comprobar que no cambió.

Qué hace con --aplicar en modo copiar, en este orden (si una fase falla, lo que ya estaba queda como estaba y el original no se toca):
  1. Espacio: comprueba que el disco tenga lugar para la copia.
  2. Manifiesto del origen: tipo, tamaño, fecha, atributos y SHA-256 de cada elemento; si algo no se puede leer, se detiene.
  3. Copia de cada elemento (robocopy en Windows; los enlaces y las uniones se copian como enlaces, sin seguirlos).
  4. Verificación: manifiesto de la copia comparado con el del origen; cualquier diferencia detiene todo y quita la copia.
  5. Reescribe las rutas absolutas solo en la copia (la lógica de `mover_proyecto.py`), con el hash de cada archivo antes y después.
  6. Segunda verificación: la copia solo difiere del origen en lo reescrito, y lo reescrito tiene el hash esperado.
  7. Reescribe en su sitio las rutas de los proyectos vecinos (los que ya estaban en el destino), con respaldo de cada original.
  8. El equipo: copia y verifica el historial y la memoria de Claude Code, y actualiza `ruta.txt`, el registro de ubicaciones
     y los comandos instalados, con respaldo de lo anterior.
En Windows, una carpeta con una ventana de VS Code, una sesión de Claude Code o un programa con ella como carpeta de trabajo está
«en uso». Al mover (renombrar) se comprueba antes de empezar y, si algo lo está, no se mueve nada. Al copiar solo se avisa, porque el
original no se toca (y la carpeta de origen misma ni se prueba); si un archivo cambia mientras se copia, la verificación lo detecta.
Borrar el original sí las necesita libres, y lo comprueba antes de borrar nada.

Todo queda en una carpeta de registro por mudanza: informe con la hora de cada línea, manifiestos de cada archivo, verificaciones,
archivos reescritos, respaldos y resultado. Borrar el original es otra orden: vuelve a comprobar que el original no cambió desde
la copia y que todo está en el destino, y solo entonces borra; los historiales de Claude Code del origen se dejan.

Lo que no se copia ni se compara: los permisos de acceso (ACL), los flujos de datos alternativos, la fecha de creación y los propietarios.
Reescribe, con respaldo, las rutas de `Actualizar accesos.cmd` y `Horas por proyecto.cmd` de la carpeta `Proyectos IA` del escritorio.
Reescribe también, con respaldo, la ruta del kit de `~/.claude/CLAUDE.md` y las claves de proyecto de `~/.claude.json` (permisos y
confianza por carpeta; si Claude Code lo cambia mientras tanto, no lo escribe y avisa). Lo que solo informa, sin tocarlo: lo que de
esos archivos quedara sin reescribir, los accesos directos (.lnk) y las ventanas recientes de VS Code. Sale con 0 si terminó, con 1 si la mudanza falló o quedó incompleta y con 2 si no pudo empezar.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))

import enlaces_relativos as er  # noqa: E402
import mover_proyecto as mp  # noqa: E402

LIMITE_LINEAS = 40
ARCHIVOS_DEL_EQUIPO = (".claude/CLAUDE.md", ".claude.json")


class ErrorDeUso(Exception):
    pass


clave, reubicar, reubicar_pares = er.clave, er.reubicar, er.reubicar_pares  # viven en enlaces_relativos, que no importa a este módulo


def con_el_estilo_de(original: str, nueva: str) -> str:
    """Conserva las barras que usaba la ruta original."""
    return nueva.replace("\\", "/") if "/" in original and "\\" not in original else nueva


def codificar_claude(ruta: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", ruta)


def tiene_git(carpeta: Path) -> bool:
    return (carpeta / ".git").exists()


def repositorios_dentro(carpeta: Path, profundidad: int = 2) -> list[Path]:
    """La carpeta si es un repositorio de Git; si no, los repositorios que contiene hasta `profundidad` niveles
    (una carpeta que agrupa proyectos no tiene Git propio, pero los proyectos de dentro sí)."""
    if tiene_git(carpeta):
        return [carpeta]
    if profundidad == 0:
        return []
    hallados = []
    for hijo in sorted(p for p in carpeta.iterdir() if p.is_dir() and p.name not in mp.EXCLUIDAS):
        hallados += repositorios_dentro(hijo, profundidad - 1)
    return hallados


def sin_guardar(carpeta: Path) -> bool:
    return bool((mp.git(carpeta, "status", "--porcelain") or "").strip())


class Plan:
    def __init__(self) -> None:
        self.modo = ""
        self.movidos: list[Path] = []  # elementos de ANTES (o ANTES entera si se renombra)
        self.vecinos: list[Path] = []
        self.sucios: list[str] = []
        self.nombres_de_carpetas: list[str] = []  # los hijos que son carpetas, anotados antes de mover
        self.pares: list[tuple[str, str]] = []  # (ruta antigua, ruta nueva): uno solo si se mueve toda la carpeta, uno por elemento con --solo
        self.quedan: list[Path] = []  # con --solo, los proyectos que se quedan en ANTES
        self.parcial = False


def plan_de_movimiento(antes: Path, despues: Path, vecinos: bool, solo: list[str] | None = None) -> Plan:
    if not antes.is_dir():
        raise ErrorDeUso(f"{antes} no existe o no es una carpeta")
    if clave(str(antes)) == clave(str(despues)):
        raise ErrorDeUso("ANTES y DESPUES son la misma ruta")
    if clave(str(despues)).startswith(clave(str(antes)) + os.sep):
        raise ErrorDeUso("el destino no puede estar dentro del origen")
    plan = Plan()
    plan.pares = [(str(antes), str(despues))]
    if solo:
        nombres = list(dict.fromkeys(solo))
        presentes = {e.name: e for e in antes.iterdir()}
        faltan = [n for n in nombres if n not in presentes]
        if faltan:
            raise ErrorDeUso("no están en la carpeta de origen: " + ", ".join(faltan))
        if despues.exists() and not despues.is_dir():
            raise ErrorDeUso(f"{despues} existe y no es una carpeta")
        if not despues.exists() and not despues.parent.is_dir():
            raise ErrorDeUso(f"la carpeta {despues.parent} no existe")
        plan.modo, plan.parcial = "fusionar", True
        elementos = [presentes[n] for n in sorted(nombres)]
        plan.movidos = elementos
        choques = [e.name for e in elementos if os.path.lexists(despues / e.name)]
        if choques:
            raise ErrorDeUso("ya existen en el destino, no se sobrescribe: " + ", ".join(choques[:10]) + (" ..." if len(choques) > 10 else ""))
        plan.pares = [(str(e), str(despues / e.name)) for e in elementos]
        hijos = [e for e in elementos if e.is_dir()]
        carpeta_de_vecinos = despues
        plan.quedan = sorted(p for p in antes.iterdir() if p.is_dir() and p.name not in mp.EXCLUIDAS and p.name not in nombres)
    elif not despues.exists():
        if not despues.parent.is_dir():
            raise ErrorDeUso(f"la carpeta {despues.parent} no existe")
        plan.modo = "renombrar"
        plan.movidos = [antes]
        hijos = sorted(p for p in antes.iterdir() if p.is_dir())
        carpeta_de_vecinos = despues.parent
    else:
        if not despues.is_dir():
            raise ErrorDeUso(f"{despues} existe y no es una carpeta")
        plan.modo = "fusionar"
        elementos = sorted(antes.iterdir())
        plan.movidos = elementos
        choques = [e.name for e in elementos if os.path.lexists(despues / e.name)]
        if choques:
            raise ErrorDeUso("ya existen en el destino, no se sobrescribe: " + ", ".join(choques[:10]) + (" ..." if len(choques) > 10 else ""))
        hijos = [e for e in elementos if e.is_dir()]
        carpeta_de_vecinos = despues
    hijos = [h for h in hijos if h.name != ".git"]
    plan.nombres_de_carpetas = [h.name for h in hijos]
    plan.sucios = [str(r.relative_to(antes)).replace("\\", "/") for h in hijos for r in repositorios_dentro(h) if sin_guardar(r)]
    if vecinos and carpeta_de_vecinos.is_dir():
        nombres = {h.name for h in hijos}
        plan.vecinos = sorted(p for p in carpeta_de_vecinos.iterdir()
                              if p.is_dir() and p.name not in mp.EXCLUIDAS and clave(str(p)) != clave(str(antes))
                              and not (plan.modo == "fusionar" and p.name in nombres))
    if vecinos and plan.quedan:
        plan.vecinos = sorted(plan.vecinos + plan.quedan)
    plan.sucios += [f"{r.relative_to(v.parent).as_posix()} (vecino)" for v in plan.vecinos for r in repositorios_dentro(v) if sin_guardar(r)]
    return plan


def carpetas_a_reescribir(plan: Plan, antes: Path, despues: Path, ya_movido: bool) -> list[tuple[str, Path, str]]:
    """(nombre, carpeta donde buscar ahora, dónde está: «antes», «despues» o «fija») de cada proyecto movido y de cada vecino."""
    resultado = []
    if plan.modo == "renombrar":
        base = despues if ya_movido else antes
        hijos = sorted(p for p in base.iterdir() if p.is_dir() and p.name != ".git")
    else:
        hijos = [(despues if ya_movido else antes) / nombre for nombre in plan.nombres_de_carpetas]
    resultado += [(h.name, h, "despues" if ya_movido else "antes") for h in hijos]
    resultado += [(f"{v.name} (vecino)", v, "fija") for v in plan.vecinos]
    return resultado


def reescribir(carpetas: list[tuple[str, Path, str]], antes: str, despues: str, aplicar: bool, historicas: bool,
               pares: list[tuple[str, str]] | None = None) -> tuple[list[str], int]:
    informe, fallos = [], 0
    for nombre, carpeta, donde in carpetas:
        plan = mp.planear(carpeta, antes, despues, historicas, pares, donde)
        total = sum(n for _, n in plan.cambios.values())
        extra = []
        if plan.historicas:
            extra.append(f"{sum(plan.historicas.values())} en carpetas históricas sin tocar")
        if plan.ambiguas:
            extra.append(f"{sum(plan.ambiguas.values())} ambiguas, a revisar a mano")
        if plan.no_reconocidas:
            extra.append(f"{sum(plan.no_reconocidas.values())} en textos de extensión desconocida, a revisar a mano")
        if not total and not extra:
            continue
        informe.append(f"  {nombre}: {total} apariciones en {len(plan.cambios)} archivos" + (f" ({'; '.join(extra)})" if extra else ""))
        if aplicar:
            for ruta, (nuevo, _) in plan.cambios.items():
                try:
                    ruta.write_bytes(nuevo.encode("utf-8"))
                except OSError as error:
                    fallos += 1
                    informe.append(f"    No se pudo escribir {ruta}: {error}")
    return informe or ["  Ningún archivo menciona la ruta antigua."], fallos


SONDA = ".kit-sonda"


def en_uso(elementos: list[Path]) -> list[str]:
    """Los elementos que el sistema no deja renombrar ahora, señal de que una ventana o un programa los usa.

    Cada uno se renombra un instante a un nombre temporal y se devuelve a su nombre. En Windows, una carpeta que tiene
    abierta una ventana de VS Code, una sesión de Claude Code o cualquier programa con ella (o con algo de su interior)
    como carpeta de trabajo no se puede renombrar ni mover. Si un elemento no se pudiera devolver a su nombre, falla con
    el aviso de qué renombrar a mano.
    """
    bloqueados = []
    for elemento in elementos:
        temporal = elemento.with_name(elemento.name + SONDA)
        if os.path.lexists(temporal):
            bloqueados.append(f"{elemento.name} (ya existe {temporal.name}; quitarlo a mano)")
            continue
        try:
            os.rename(elemento, temporal)
        except OSError:
            bloqueados.append(elemento.name)
            continue
        try:
            os.rename(temporal, elemento)
        except OSError as error:
            raise ErrorDeUso(f"{elemento} quedó con el nombre {temporal.name} y no se pudo devolver ({error}). Renombrarla a mano a {elemento.name}.") from error
    return bloqueados


def mover(plan: Plan, antes: Path, despues: Path) -> list[str]:
    informe = []
    try:
        if plan.modo == "renombrar":
            shutil.move(str(antes), str(despues))
            informe.append(f"Carpeta renombrada: {antes} -> {despues}")
        else:
            despues.mkdir(exist_ok=True)
            for elemento in plan.movidos:
                shutil.move(str(elemento), str(despues / elemento.name))
            informe.append(f"Movidos {len(plan.movidos)} elementos de {antes} a {despues}")
            if not any(antes.iterdir()):
                antes.rmdir()
                informe.append(f"Carpeta vacía quitada: {antes}")
            else:
                informe.append(f"{antes} no quedó vacía y se dejó")
    except OSError as error:
        raise ErrorDeUso(f"no se pudo mover (¿una ventana o un programa usa la carpeta?): {error}. Lo ya movido queda movido; "
                         "intercambiar ANTES y DESPUES deshace.") from error
    return informe


def actualizar_kit_universal(home: Path, antes: str, despues: str, aplicar: bool, pares: list[tuple[str, str]] | None = None, parcial: bool = False) -> tuple[list[str], str | None]:
    """Reescribe `ruta.txt` y el registro de ubicaciones. Devuelve el informe y la nueva ruta del kit, si se movió."""
    informe, nueva_ruta_del_kit = [], None
    pares = pares or [(antes, despues)]
    base = home / ".kit-universal"
    ruta_txt = base / "ruta.txt"
    if ruta_txt.is_file():
        actual = ruta_txt.read_text(encoding="utf-8").strip()
        nueva = reubicar_pares(actual, pares)
        if nueva:
            nueva = con_el_estilo_de(actual, nueva)
            nueva_ruta_del_kit = nueva
            informe.append(f"~/.kit-universal/ruta.txt: {actual} -> {nueva}")
            if aplicar:
                ruta_txt.write_text(nueva + "\n", encoding="utf-8", newline="\n")
        else:
            informe.append("~/.kit-universal/ruta.txt: la ruta del kit no estaba bajo la carpeta movida; no cambia.")
    carpeta = base / "carpeta_proyectos.txt"
    if carpeta.is_file():
        actual = carpeta.read_text(encoding="utf-8-sig").strip()
        nueva = despues if not parcial and clave(actual) == clave(antes) else reubicar_pares(actual, pares)
        if nueva:
            informe.append("~/.kit-universal/carpeta_proyectos.txt: ruta actualizada")
            if aplicar:
                escribir_atomico(carpeta, (con_el_estilo_de(actual, nueva) + "\n").encode("utf-8"))
    registro = base / "proyectos.json"
    if registro.is_file():
        try:
            datos = json.loads(registro.read_text(encoding="utf-8"))
            proyectos = datos["proyectos"]
        except (OSError, ValueError, KeyError, TypeError) as error:
            informe.append(f"~/.kit-universal/proyectos.json no se puede leer ({error}); no se modificó.")
            return informe, nueva_ruta_del_kit
        cambiadas = 0
        for entrada in proyectos.values():
            nuevas = []
            for r in entrada.get("rutas", []):
                n = reubicar_pares(r, pares)
                cambiadas += 1 if n else 0
                nuevas.append(con_el_estilo_de(r, n) if n else r)
            entrada["rutas"] = nuevas
        informe.append(f"~/.kit-universal/proyectos.json: {cambiadas} rutas de proyectos actualizadas.")
        if aplicar and cambiadas:
            registro.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return informe, nueva_ruta_del_kit


def historiales_de_claude(proyectos: Path, antes: str, despues: str, pares: list[tuple[str, str]] | None = None) -> list[tuple[Path, Path]]:
    """(carpeta de origen, carpeta de destino) del historial de Claude Code de lo que se mueve. Con una sola carpeta, también el de
    sus subcarpetas (nombre que sigue al prefijo). Con --solo solo el de cada elemento: el prefijo de «Web Tecno» también es el de
    «Web Tecno 2», que se codifican igual, y no se le debe llevar el historial a otro."""
    resultado = []
    exacto = bool(pares) and not (len(pares) == 1 and clave(pares[0][0]) == clave(antes))
    for a, d in pares or [(antes, despues)]:
        viejo, nuevo = codificar_claude(os.path.normpath(a)), codificar_claude(os.path.normpath(d))
        for carpeta in sorted(p for p in proyectos.iterdir() if p.is_dir()):
            nombre = carpeta.name
            if nombre.lower() == viejo.lower() or (not exacto and nombre.lower().startswith(viejo.lower() + "-")):
                resultado.append((carpeta, proyectos / (nuevo + nombre[len(viejo):])))
    return resultado


def mover_historial_de_claude(home: Path, antes: str, despues: str, aplicar: bool, pares: list[tuple[str, str]] | None = None) -> list[str]:
    """Renombra en `~/.claude/projects/` el historial y la memoria automática de cada carpeta movida."""
    proyectos = home / ".claude" / "projects"
    if not proyectos.is_dir():
        return ["Historial de Claude Code: no se encontró ~/.claude/projects/."]
    informe, movidos, choques = [], 0, []
    for carpeta, destino in historiales_de_claude(proyectos, antes, despues, pares):
        nombre = carpeta.name
        if destino.exists():
            choques.append(nombre)
            continue
        movidos += 1
        if aplicar:
            carpeta.rename(destino)
    informe.append(f"Historial y memoria automática de Claude Code: {movidos} carpetas de `~/.claude/projects/` pasan a la ruta nueva.")
    if choques:
        informe.append(f"  Ya existía el destino y no se movieron (se revisan a mano): {', '.join(choques[:10])}")
    return informe


def reinstalar_comandos(kit: str, home: Path | None = None) -> list[str]:
    """Vuelve a instalar los comandos del kit desde su nueva ubicación."""
    instalador = Path(kit) / "04_Recursos_Reutilizables" / "Adaptadores" / "Comandos_del_kit" / "instalar.py"
    if not instalador.is_file():
        return [f"No se reinstalaron los comandos: no existe {instalador}."]
    informe = []
    home = home or Path.home()
    destinos = {"claude-code": home / ".claude/skills", "codex": home / ".agents/skills",
                "opencode": home / ".config/opencode/skills"}
    for aplicacion, destino in destinos.items():
        if not any("<!-- kit-universal:adaptador-claude-code -->" in p.read_text(encoding="utf-8", errors="replace")
                   for p in destino.glob("kit-*/SKILL.md")):
            continue
        r = subprocess.run([sys.executable, "-I", str(instalador), "--aplicacion", aplicacion, "--kit", kit], capture_output=True)
        informe.append(f"Comandos de {aplicacion}: " + ("reinstalados." if r.returncode == 0 else
                       f"falló la reinstalación (código {r.returncode}): {r.stderr.decode('utf-8', 'replace').strip()[:200]}"))
    return informe or ["Comandos: ninguna aplicación tenía comandos del kit; no se crearon carpetas."]


AYUDAS_DEL_ESCRITORIO = ("Actualizar accesos.cmd", "Horas por proyecto.cmd")
RAICES = re.compile(r"(-Raices\s+)((?:'(?:[^']|'')*'(?:\s*,\s*)?)+)")
EXCLUIR = re.compile(r"(\s+-Excluir\s+)((?:'(?:[^']|'')*'(?:\s*,\s*)?)+)")
ELEMENTO = re.compile(r"'(?:[^']|'')*'")


def carpetas_de_accesos(home: Path) -> list[Path]:
    """Las carpetas «Proyectos IA» del escritorio donde el instalador deja sus archivos de ayuda."""
    candidatas = (home / "Desktop" / "Proyectos IA", home / "OneDrive" / "Desktop" / "Proyectos IA")
    return [c for c in candidatas if c.is_dir()]


def ordenar_listas_de_accesos(texto: str, antes: str, despues: str, modo: str) -> str:
    """Tras mover, las raíces de «Actualizar accesos.cmd» pueden quedar repetidas (la carpeta movida y la de destino son ahora
    la misma) y la exclusión del nombre de la carpeta movida sobra: se quita la repetición y la exclusión."""
    def sin_repetidas(m: re.Match[str]) -> str:
        vistas: set[str] = set()
        elementos = []
        for e in ELEMENTO.findall(m.group(2)):
            k = clave(e[1:-1].replace("''", "'").rstrip("\\/"))
            if k not in vistas:
                vistas.add(k)
                elementos.append(e)
        return m.group(1) + ",".join(elementos)

    def sin_la_movida(m: re.Match[str]) -> str:
        movida = os.path.basename(os.path.normpath(antes)).lower()
        nombre_nuevo = os.path.basename(os.path.normpath(despues))
        elementos = []
        for e in ELEMENTO.findall(m.group(2)):
            if e[1:-1].lower() != movida:
                elementos.append(e)
            elif modo == "renombrar":
                elementos.append("'" + nombre_nuevo.replace("'", "''") + "'")
        return (m.group(1) + ",".join(elementos)) if elementos else ""

    return EXCLUIR.sub(sin_la_movida, RAICES.sub(sin_repetidas, texto))


def reescribir_accesos(home: Path, antes: str, despues: str, aplicar: bool, modo: str, respaldo: Path,
                       pares: list[tuple[str, str]] | None = None, parcial: bool = False) -> list[str]:
    """Reescribe las rutas de «Actualizar accesos.cmd» y «Horas por proyecto.cmd» del escritorio. Con respaldo del original."""
    informe = []
    for carpeta in carpetas_de_accesos(home):
        for nombre in AYUDAS_DEL_ESCRITORIO:
            ruta = carpeta / nombre
            texto = mp.leer_texto(ruta) if ruta.is_file() else None
            if texto is None:
                continue
            nuevo, total = texto, 0
            for patron, reemplazo, _ in mp.reglas_de(antes, despues, pares):
                nuevo, n = patron.subn(lambda _m, r=reemplazo: r, nuevo)
                total += n
            ordenado = nuevo if parcial else ordenar_listas_de_accesos(nuevo, antes, despues, modo)
            if ordenado == texto:
                continue
            informe.append(f"- {ruta}: {total} rutas reescritas" + (" y las carpetas de proyectos ordenadas" if ordenado != nuevo else "") + ".")
            nuevo = ordenado
            if aplicar:
                destino = respaldo / ruta.name
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ruta, destino)
                ruta.write_bytes(nuevo.encode("utf-8"))
    return (["Archivos de ayuda del escritorio (con respaldo del original en el registro):"] + informe) if informe else []


def escribir_atomico(ruta: Path, datos: bytes) -> None:
    temporal = ruta.with_name(ruta.name + ".kit-nuevo")
    temporal.write_bytes(datos)
    os.replace(temporal, ruta)


def reescribir_equipo_de_claude(home: Path, antes: str, despues: str, aplicar: bool, respaldo: Path,
                                pares: list[tuple[str, str]] | None = None) -> list[str]:
    """Reescribe, con respaldo, la ruta del kit de `~/.claude/CLAUDE.md` y las claves de proyecto de `~/.claude.json`.

    `.claude.json` lo reescribe Claude Code mientras corre: se cambian solo las claves de `projects` que estaban bajo la carpeta
    movida y, si el archivo cambió mientras tanto, no se escribe y se avisa. Una clave cuyo destino ya existe no se pisa.
    """
    informe: list[str] = []
    claude_md = home / ".claude" / "CLAUDE.md"
    texto = mp.leer_texto(claude_md) if claude_md.is_file() else None
    if texto is not None:
        nuevo, total = texto, 0
        for patron, reemplazo, _ in mp.reglas_de(antes, despues, pares):
            nuevo, n = patron.subn(lambda _m, r=reemplazo: r, nuevo)
            total += n
        if total:
            informe.append(f"- ~/.claude/CLAUDE.md: {total} rutas reescritas.")
            if aplicar:
                respaldo.mkdir(parents=True, exist_ok=True)
                shutil.copy2(claude_md, respaldo / "CLAUDE.md")
                escribir_atomico(claude_md, nuevo.encode("utf-8"))
    for relativa in (".claude/settings.json", ".codex/hooks.json"):
        ruta = home / relativa
        if not ruta.is_file():
            continue
        bruto = ruta.read_bytes()
        try:
            texto = bruto.decode("utf-8-sig")
            json.loads(texto)
            nuevo = texto
            for patron, reemplazo, _ in mp.reglas_de(antes, despues, pares):
                nuevo = patron.sub(lambda _m, r=reemplazo: r, nuevo)
            json.loads(nuevo)
        except (ValueError, UnicodeError):
            informe.append(f"- {relativa}: JSON ilegible; no se modificó.")
            continue
        if nuevo != texto:
            informe.append(f"- {relativa}: rutas de ganchos actualizadas; revisar su aprobación en el cliente.")
            if aplicar:
                if ruta.read_bytes() != bruto:
                    informe.append(f"- {relativa}: cambió durante la lectura; no se escribió.")
                    continue
                copia = respaldo.parent / relativa.lstrip(".")
                copia.parent.mkdir(parents=True, exist_ok=True)
                copia.write_bytes(bruto)
                escribir_atomico(ruta, (b"\xef\xbb\xbf" if bruto.startswith(b"\xef\xbb\xbf") else b"") + nuevo.encode("utf-8"))
    claude_json = home / ".claude.json"
    if claude_json.is_file():
        informe += _reescribir_claude_json(claude_json, antes, despues, aplicar, respaldo, pares)
    return (["Archivos de Claude Code en este equipo (con respaldo del original):"] + informe) if informe else informe


def _reescribir_claude_json(claude_json: Path, antes: str, despues: str, aplicar: bool, respaldo: Path,
                            pares: list[tuple[str, str]] | None = None) -> list[str]:
    bruto = claude_json.read_bytes()
    estado = claude_json.stat()
    try:
        texto_json = bruto.decode("utf-8")
        proyectos = json.loads(texto_json)["projects"]
        if not isinstance(proyectos, dict):
            return []
    except (ValueError, KeyError, UnicodeDecodeError):
        return []
    informe: list[str] = []
    nuevo_json, renombradas, choques, sin_ubicar = texto_json, 0, [], []
    for clave_vieja in list(proyectos):
        destino = reubicar_pares(clave_vieja, pares or [(antes, despues)])
        if not destino:
            continue
        destino = con_el_estilo_de(clave_vieja, destino)
        if clave_vieja[1:2] == ":" and clave_vieja[0].islower():
            destino = destino[0].lower() + destino[1:]
        if destino in proyectos:
            choques.append(clave_vieja)
            continue
        for ascii_ in (False, True):
            viejo_token, nuevo_token = json.dumps(clave_vieja, ensure_ascii=ascii_), json.dumps(destino, ensure_ascii=ascii_)
            if nuevo_json.count(viejo_token + ":") == 1:
                nuevo_json = nuevo_json.replace(viejo_token + ":", nuevo_token + ":")
                renombradas += 1
                break
        else:
            sin_ubicar.append(clave_vieja)
    if renombradas or choques or sin_ubicar:
        informe.append(f"- ~/.claude.json: {renombradas} claves de proyecto pasan a la ruta nueva" + (" (permisos y confianza por carpeta)." if renombradas else "."))
        informe += [f"  Ya existía la clave de destino y no se pisó: {c}" for c in choques]
        informe += [f"  No se pudo ubicar la clave en el texto; se corrige a mano: {c}" for c in sin_ubicar]
    if aplicar and renombradas:
        try:
            valido = len(json.loads(nuevo_json)["projects"]) == len(proyectos)
        except (ValueError, KeyError):
            valido = False
        actual = claude_json.stat()
        if not valido:
            informe.append("  El resultado no era un JSON válido o perdía proyectos: no se escribió nada en ~/.claude.json.")
        elif (actual.st_mtime_ns, actual.st_size) != (estado.st_mtime_ns, estado.st_size):
            informe.append("  ~/.claude.json cambió mientras se reescribía (¿Claude Code abierto?): no se escribió; repetir con Claude Code cerrado.")
        else:
            respaldo.mkdir(parents=True, exist_ok=True)
            (respaldo / ".claude.json").write_bytes(bruto)
            escribir_atomico(claude_json, nuevo_json.encode("utf-8"))
    return informe


def lo_que_solo_se_informa(home: Path, antes: str, omitir_equipo: bool = False, pares: list[tuple[str, str]] | None = None) -> list[str]:
    patron = re.compile("|".join(re.escape(f) for a in ([p[0] for p in pares] if pares else [antes])
                                 for f in dict.fromkeys(mp.variantes(os.path.normpath(a)))), re.IGNORECASE)
    informe = ["Lo que esta herramienta solo informa y no toca:"]
    for relativo in (() if omitir_equipo else ARCHIVOS_DEL_EQUIPO):
        ruta = home / relativo
        if ruta.is_file():
            try:
                n = len(patron.findall(ruta.read_text(encoding="utf-8", errors="replace")))
            except OSError:
                continue
            if n:
                informe.append(f"- ~/{relativo} sigue mencionando la ruta antigua {n} veces tras reescribirlo: se corrige a mano.")
    informe.append("- Accesos directos (.lnk) del escritorio: ejecutar `Actualizar accesos.cmd` en la carpeta `Proyectos IA` del escritorio, si se usa. "
                   "Esta herramienta ya reescribe las rutas de ese archivo y de `Horas por proyecto.cmd`; si están en otra carpeta, se corrigen a mano.")
    informe.append("- Ventanas recientes de VS Code: se vuelve a abrir cada carpeta.")
    return informe


def ejecutar(antes: str, despues: str, aplicar: bool, forzar: bool, vecinos: bool, historicas: bool, reinstalar: bool, home: Path,
             reinstalador: Callable[[str], list[str]] = reinstalar_comandos, comprobar_uso: bool = False, modo: str = "copiar",
             registro: Path | None = None, solo: list[str] | None = None, avance: Callable[[str], None] | None = None) -> tuple[list[str], int]:
    """`modo` «copiar» (el predeterminado): copia, verifica archivo por archivo y deja el original intacto; «mover»: lo renombra."""
    if modo not in ("copiar", "mover"):
        raise ErrorDeUso(f"modo desconocido: {modo}")
    antes, despues = os.path.normpath(antes), os.path.normpath(despues)
    if not (os.path.isabs(antes) and os.path.isabs(despues)):
        raise ErrorDeUso("ANTES y DESPUES deben ser rutas absolutas")
    plan = plan_de_movimiento(Path(antes), Path(despues), vecinos, solo)
    if aplicar and plan.sucios and not forzar:
        raise ErrorDeUso("estos proyectos tienen cambios sin guardar en Git; guárdelos antes o use --forzar: " + ", ".join(plan.sucios))
    # Mover renombra: antes de empezar se comprueba que nada esté en uso, porque una mudanza a medias es peor que ninguna.
    # Copiar no toca el original, así que «en uso» solo avisa (la carpeta de origen misma ni se prueba: una ventana, una sesión o
    # este instalador pueden tenerla de carpeta de trabajo y eso no impide copiar). Borrar el original, que sí las necesita
    # libres, lo comprueba antes de borrar.
    bloqueados = en_uso(plan.movidos + ([Path(antes)] if plan.modo == "fusionar" and modo == "mover" and not plan.parcial else [])) if (aplicar or comprobar_uso) else []
    if aplicar and bloqueados and modo == "mover":
        raise ErrorDeUso("no se movió nada porque estas carpetas están en uso (cerrar las ventanas de VS Code y de Claude Code, y los programas que las usen): "
                         + ", ".join(bloqueados))
    if modo == "copiar" and aplicar:
        import mudanza_verificada
        return mudanza_verificada.copiar_y_verificar(antes, despues, plan, historicas, reinstalar, home, reinstalador,
                                                     registro or home / ".kit-universal" / "mudanzas", en_uso=bloqueados)
    cabecera = "" if aplicar else ("Simulación: no se movió ni se reescribió nada (la comprobación de uso renombra cada carpeta un instante y la devuelve). "
                                   if comprobar_uso else "Simulación: no se escribió nada. ")
    informe = [cabecera + f"{plan.modo.capitalize()} {antes} -> {despues} ({len(plan.movidos)} elementos)."]
    if plan.parcial:
        informe.append("Solo estos elementos: " + ", ".join(e.name for e in plan.movidos) + ". Se quedan en el origen, como vecinos: "
                       + (", ".join(p.name for p in plan.quedan) or "ningún proyecto") + ".")
    sin_espacio = False
    if modo == "copiar":
        import copia_verificada
        archivos, carpetas, total = copia_verificada.tamano_y_cuenta([o for o in plan.movidos])
        destino_para_espacio = Path(despues) if Path(despues).exists() else Path(despues).parent
        libre = shutil.disk_usage(str(destino_para_espacio)).free
        necesario = int(total * 1.05) + 200 * 1024 * 1024
        sin_espacio = libre < necesario
        informe.append(f"Modo copiar: se copian {archivos} archivos y {carpetas} carpetas ({total / 1024 ** 3:.2f} GB), se verifica la copia archivo por archivo "
                       f"(SHA-256) y el original no se toca; borrarlo es un paso aparte. Espacio libre: {libre / 1024 ** 3:.1f} GB"
                       + (" (NO alcanza)." if sin_espacio else " (alcanza)."))
    if comprobar_uso and not aplicar:
        if not bloqueados:
            informe.append("En uso: ninguna de las carpetas a mover.")
        elif modo == "copiar":
            informe.append("En uso (se puede copiar igual; para borrar el original después habrá que cerrarlas): " + ", ".join(bloqueados))
        else:
            informe.append("En uso (Windows no las deja mover): " + ", ".join(bloqueados))
    if plan.sucios:
        informe.append(f"Con cambios sin guardar en Git ({len(plan.sucios)}): {', '.join(plan.sucios[:LIMITE_LINEAS])}")
    restos_previstos: list[dict] = []
    if comprobar_uso and not aplicar and modo == "copiar":
        # Lo que la mudanza dejaría apuntando a la ruta antigua, calculado sobre el origen sin copiar nada (RK-109).
        import restos_de_ruta
        restos_previstos = restos_de_ruta.buscar([(carpeta, donde) for _, carpeta, donde in carpetas_a_reescribir(plan, Path(antes), Path(despues), False)],
                                                 plan.pares, historicas, prever=True, base=(antes, despues), avance=avance)
        informe += ["Previsión de restos de la ruta antigua tras copiar (no se escribió nada):"]             + ["  " + linea if not linea.startswith("  ") else linea for linea in restos_de_ruta.resumen(restos_previstos)]
    fallos = 0
    if aplicar:
        informe += mover(plan, Path(antes), Path(despues))
    informe.append("Rutas absolutas escritas en los archivos de los proyectos:")
    texto, fallos = reescribir(carpetas_a_reescribir(plan, Path(antes), Path(despues), aplicar), antes, despues, aplicar, historicas, plan.pares)
    informe += texto[:LIMITE_LINEAS] + ([f"  (+{len(texto) - LIMITE_LINEAS} líneas más)"] if len(texto) > LIMITE_LINEAS else [])
    kit_informe, kit_nuevo = actualizar_kit_universal(home, antes, despues, aplicar, plan.pares, plan.parcial)
    informe += kit_informe
    respaldo_escritorio = home / ".kit-universal" / "respaldos" / datetime.now().strftime("%Y%m%d-%H%M%S") / "escritorio"
    informe += reescribir_accesos(home, antes, despues, aplicar, plan.modo, respaldo_escritorio, plan.pares, plan.parcial)
    informe += reescribir_equipo_de_claude(home, antes, despues, aplicar, respaldo_escritorio.parent / "claude", plan.pares)
    informe += mover_historial_de_claude(home, antes, despues, aplicar, plan.pares)
    if kit_nuevo:
        if aplicar and reinstalar:
            informe += reinstalador(kit_nuevo)
        else:
            informe.append(f"Comandos del kit: se reinstalarían con `instalar.py --kit {kit_nuevo}`" + ("." if not aplicar else " (omitido por --no-reinstalar)."))
    informe += lo_que_solo_se_informa(home, antes, omitir_equipo=not aplicar, pares=plan.pares)
    if comprobar_uso and not aplicar:
        motivos = (["hay carpetas en uso"] if bloqueados and modo == "mover" else []) + (["hay proyectos con cambios sin guardar y no se pidió --forzar"] if plan.sucios and not forzar else []) \
            + (["no hay espacio en el disco para la copia"] if sin_espacio else [])             + ([f"la mudanza dejaría {n_previstos} referencias a la ruta antigua sin resolver (están arriba)"] if (n_previstos := len([r for r in restos_previstos if r["clase"] in ("enlace_roto", "ruta_absoluta_sin_reescribir", "extension_desconocida")])) else [])
        informe.append("LISTO_PARA_MOVER: SI" if not motivos else "LISTO_PARA_MOVER: NO (" + "; ".join(motivos) + ")")
    return informe, 1 if fallos else 0


def revisar_restos(carpeta_registro: Path, aplicar: bool, home: Path, forzar: bool = False,
                   avance: Callable[[str], None] | None = None) -> tuple[list[str], int]:
    """Revisa (y con `aplicar` repara) las rutas de una mudanza ya hecha, a partir del `resultado.json` de su registro (RK-112).

    Es el barrido de `restos_de_ruta.py` aplicado a lo que dice el registro: qué se movió y adónde. Sin `aplicar` no escribe nada. Un proyecto con cambios sin guardar en Git no se repara salvo con `forzar`, y tras una mudanza lo
    están los que ella misma reescribió.
    `avance`, si se da, recibe una línea por proyecto («Revisando 3 de 28: nombre…») mientras barre, para que quien espera vea que sigue.
    Termina con 0 aunque queden restos (lo dice la última línea); 2 si el registro no sirve."""
    import restos_de_ruta
    archivo = carpeta_registro / "resultado.json"
    try:
        resultado = json.loads(archivo.read_text(encoding="utf-8"))
        antes, despues = os.path.normpath(resultado["antes"]), os.path.normpath(resultado["despues"])
        elementos = resultado.get("elementos", [])
        pares = [(e["origen"], e["destino"]) for e in elementos] or [(antes, despues)]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise ErrorDeUso(f"{carpeta_registro} no es el registro de una mudanza ({error})") from error
    movidos = {er.clave(e["destino"]) for e in elementos}
    try:
        carpetas = restos_de_ruta.carpetas_de([Path(despues)], movidos)
    except mp.ErrorDeUso as error:
        raise ErrorDeUso(f"la carpeta de destino de la mudanza ya no está: {error}") from error
    # El original, mientras no se borre, puede quedar dentro del destino (subir proyectos de `ChatGPT` a su carpeta madre): no es de
    # la mudanza y no se revisa ni se repara.
    carpetas = [(c, donde) for c, donde in carpetas
                if not er.reubicar_pares(str(c), [(a, a) for a in {antes, *(o for o, _ in pares)}])]
    informe = [f"Revisión de las rutas de la mudanza del {str(resultado.get('inicio', '')).replace('T', ' ')}: {antes} -> {despues} "
               f"({len(carpetas)} proyectos revisados, {'con reparación' if aplicar else 'solo lectura'})."]
    if aplicar:
        respaldo = home / ".kit-universal" / "respaldos" / datetime.now().strftime("%Y%m%d-%H%M%S") / "restos"
        informe.append("Reparación:")
        informe += restos_de_ruta.reparar(carpetas, antes, despues, pares, respaldo, False, forzar)
    contados = iter(range(1, len(carpetas) + 1))
    restos = restos_de_ruta.buscar(carpetas, pares, False,
                                   avance=(lambda nombre: avance(f"Revisando {next(contados)} de {len(carpetas)}: {nombre}…")) if avance else None)
    informe += restos_de_ruta.resumen(restos)
    informe.append("REVISION_DE_RUTAS: " + ("CON_RESTOS" if restos_de_ruta.bloqueantes(restos) else "SIN_RESTOS"))
    return informe, 0


def listar_elementos(antes: Path, despues: Path | None) -> list[dict]:
    """Lo que hay en el primer nivel de `antes`, para elegir qué se lleva: nombre, tipo, tamaño, estado de Git y si choca con el destino."""
    if not antes.is_dir():
        raise ErrorDeUso(f"{antes} no existe o no es una carpeta")
    import copia_verificada
    resultado = []
    for e in sorted(antes.iterdir(), key=lambda p: p.name.lower()):
        if e.name == ".git":
            continue
        archivos, carpetas, total = copia_verificada.tamano_y_cuenta([e])
        if not e.is_dir():
            git = "archivo"
        else:
            repos = repositorios_dentro(e)
            git = "sin Git" if not repos else ("cambios sin guardar" if any(sin_guardar(r) for r in repos) else "al día")
        resultado.append({"nombre": e.name, "tipo": "carpeta" if e.is_dir() else "archivo", "bytes": total, "archivos": archivos, "git": git,
                          "choca": bool(despues and os.path.lexists(despues / e.name))})
    return resultado


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("antes", nargs="?")
    a.add_argument("despues", nargs="?")
    a.add_argument("--modo", choices=("copiar", "mover"), default="copiar")
    a.add_argument("--registro", type=Path, help="carpeta donde se deja el registro de cada mudanza (por defecto ~/.kit-universal/mudanzas)")
    a.add_argument("--borrar-original", type=Path, metavar="REGISTRO",
                   help="borra el original de la mudanza cuyo registro es esta carpeta, tras comprobar que no cambió; sin --aplicar solo comprueba")
    a.add_argument("--revisar-restos", type=Path, metavar="REGISTRO",
                   help="revisa si la mudanza cuyo registro es esta carpeta dejó rutas antiguas; con --aplicar repara lo reescribible")
    a.add_argument("--aplicar", action="store_true")
    a.add_argument("--forzar", action="store_true")
    a.add_argument("--sin-vecinos", action="store_true")
    a.add_argument("--solo", nargs="+", metavar="NOMBRE", help="lleva solo estos elementos del primer nivel de ANTES; los demás se quedan")
    a.add_argument("--listar-json", action="store_true", help="imprime qué hay en el primer nivel de ANTES, con su peso y su estado de Git")
    a.add_argument("--incluir-historicas", action="store_true")
    a.add_argument("--no-reinstalar", action="store_true")
    a.add_argument("--comprobar-uso", action="store_true")
    args = a.parse_args(argumentos)
    try:
        if args.borrar_original:
            import mudanza_verificada
            informe, codigo = mudanza_verificada.borrar_original(args.borrar_original, args.aplicar)
            print("\n".join(informe))
            return codigo
        if args.revisar_restos:
            informe, codigo = revisar_restos(args.revisar_restos, args.aplicar, Path.home(), args.forzar, avance=lambda linea: print(linea, flush=True))
            print("\n".join(informe))
            return codigo
        if args.listar_json:
            if not args.antes:
                raise ErrorDeUso("falta ANTES")
            print(json.dumps(listar_elementos(Path(args.antes), Path(args.despues) if args.despues else None), ensure_ascii=False, indent=1))
            return 0
        if not (args.antes and args.despues):
            raise ErrorDeUso("faltan ANTES y DESPUES")
        informe, codigo = ejecutar(args.antes, args.despues, args.aplicar, args.forzar, not args.sin_vecinos, args.incluir_historicas,
                                   not args.no_reinstalar, Path.home(), comprobar_uso=args.comprobar_uso, modo=args.modo, registro=args.registro,
                                   solo=args.solo,
                                   avance=(lambda nombre: print(f"Previendo restos en {nombre}…", flush=True)) if args.comprobar_uso else None)
    except (ErrorDeUso, mp.ErrorDeUso) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print("\n".join(informe))
    return codigo


if __name__ == "__main__":
    # Se vuelve a importar con su nombre para que haya una sola copia del módulo: lo que importa mudanza_verificada comparte sus clases.
    import mover_carpeta
    sys.exit(mover_carpeta.main())
