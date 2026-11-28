"""Reconocimiento previo de un proyecto, por código y en lectura, antes de que la IA lo lea.

Genera un informe compacto en Markdown (de unos 6 a 10 KB aunque el proyecto sea grande)
con lo que se puede saber sin comprender el contenido: qué hay, cuánto pesa, cómo está
organizado, qué archivos del kit existen y en qué estado, y qué hallazgos mecánicos hay.
La IA lo lee primero y decide qué leer entero; el informe no la reemplaza: no comprende,
no detecta contradicciones y sus heurísticas están marcadas como tales.

Uso:

    python reconocer_proyecto.py [RUTA_DEL_PROYECTO] [--kit RUTA_DEL_KIT] [--salida ARCHIVO.md]
    python reconocer_proyecto.py RUTA_DE_LA_CARPETA --contenedor [--kit RUTA_DEL_KIT] [--salida ARCHIVO.md]

Sin --salida, escribe el informe en la salida estándar. Con --salida, el archivo debe
quedar fuera de la carpeta del proyecto. Sin --kit, usa la ubicación guardada en
~/.kit-universal/ruta.txt para saber qué versión del kit es la vigente. No escribe nada
en el proyecto. Con --contenedor, la ruta es una carpeta que agrupa proyectos y el resultado es
una tabla con el estado, la versión del kit, Git, el bloqueo de pausa y los hallazgos de cada uno,
que se vuelve a medir cada vez. Sale con 0, o con 2 si la ruta no es una carpeta, la salida cae dentro o, con --contenedor, no hay proyectos.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verificar_proyecto as vp  # noqa: E402

ARCHIVO_RUTA = Path.home() / ".kit-universal" / "ruta.txt"
LIMITE_LISTA = 15
LIMITE_ESQUEMAS = 12
LIMITE_HALLAZGOS = 25
TITULOS_POR_DOCUMENTO = 5
MINIMO_ESQUEMA = 2 * 1024
RAIZ_DE_DOCUMENTOS_DEL_KIT = ("README.md", "AGENTS.md", "CLAUDE.md", "INICIO_PROYECTO.md")

VERSION_DEL_KIT_EN_MEMORIA = re.compile(r"(?i)versi[oó]n(?: metodol[oó]gica)? del kit[^0-9\n]{0,40}(\d+\.\d+\.\d+)|(?<!\w)kit(?: universal)?\**(?:\s*[:—–]|\s)\s*\**\s*v?(\d+\.\d+\.\d+)")
def version_declarada(texto: str) -> str | None:
    """La versión del kit que declara una memoria: la de su línea de estado si la tiene; si no, la primera mención."""
    for linea in texto.split("\n"):
        if "estado" in linea.lower()[:40]:
            m = VERSION_DEL_KIT_EN_MEMORIA.search(linea)
            if m:
                return m.group(1) or m.group(2)
    m = VERSION_DEL_KIT_EN_MEMORIA.search(texto)
    return (m.group(1) or m.group(2)) if m else None


VERSION_EN_README_DEL_KIT = re.compile(r"Versión metodológica: (\d+\.\d+\.\d+)")
COPIA = re.compile(r"(?i)(?:\bcopia\b|\bcopy\b|\bold\b|\bviejo\b|\bantiguo\b|\bbackup\b|\bbak\b|\brespaldo\b|\bobsoleto\b|final[_ -]final|\(\d+\)|_v\d+\b|\bv\d+\b)")
RUTA_ABSOLUTA = re.compile(r"[A-Za-z]:[\\/]+(?:Users|Documents and Settings)[\\/]|(?<![\w.])/(?:Users|home)/[A-Za-z0-9_.-]+/")
CARPETAS_PESADAS = {"venv", ".venv", "node_modules", "__pycache__", ".cache", "dist", "build", ".mypy_cache", ".pytest_cache", "target"}
CREDENCIALES_EN_URL = re.compile(r"//[^/@\s]+@")


def kb(bytes_: int) -> str:
    return f"{bytes_ / 1024:.1f} KB" if bytes_ >= 1024 else f"{bytes_} B"


def version_vigente(kit: Path | None) -> str | None:
    if kit is None:
        try:
            texto = ARCHIVO_RUTA.read_text(encoding="utf-8").strip()
        except OSError:
            return None
        kit = Path(texto) if texto else None
    if kit is None:
        return None
    try:
        encontrada = VERSION_EN_README_DEL_KIT.search((kit / "README.md").read_text(encoding="utf-8"))
    except OSError:
        return None
    return encontrada.group(1) if encontrada else None


def como_tupla(version: str) -> tuple[int, ...]:
    return tuple(int(p) for p in version.split("."))


def git(raiz: Path, *args: str) -> str | None:
    try:
        salida = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True, timeout=15).stdout
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None
    return salida.decode("utf-8", errors="replace").strip()


def archivos_del_proyecto(raiz: Path) -> tuple[list[Path], int]:
    """Los archivos del proyecto y cuántos más hay ignorados por Git (no se cuentan ni se leen).

    En un repositorio Git, son los registrados y los nuevos no ignorados; sin Git, todos.
    """
    todos = vp.archivos(raiz)
    if git(raiz, "rev-parse", "--is-inside-work-tree") != "true":
        return todos, 0
    listado = git(raiz, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if listado is None:
        return todos, 0
    visibles = sorted(p for p in (raiz / r for r in listado.split("\0") if r) if p.is_file() and not p.is_symlink())
    return visibles, max(len(todos) - len(visibles), 0)


def seccion_resumen(raiz: Path, todos: list[Path], ignorados: int = 0) -> list[str]:
    tamanos = {p: p.stat().st_size for p in todos}
    por_extension = Counter(p.suffix.lower() or "(sin extensión)" for p in todos)
    primer_nivel: dict[str, list[int]] = {}
    for p in todos:
        partes = p.relative_to(raiz).parts
        clave = partes[0] + "/" if len(partes) > 1 else "(raíz)"
        acumulado = primer_nivel.setdefault(clave, [0, 0])
        acumulado[0] += 1
        acumulado[1] += tamanos[p]
    lineas = ["## Resumen", "",
              f"- {len(todos)} archivos" + (f" (y {ignorados} más que Git ignora, que no se cuentan ni se leen)" if ignorados else "") + f", {kb(sum(tamanos.values()))}, hasta {max((len(p.relative_to(raiz).parts) for p in todos), default=0)} niveles de profundidad.",
              "- Por extensión: " + ", ".join(f"{e} {n}" for e, n in por_extension.most_common(8)) + ".", "",
              "| Carpeta de primer nivel | Archivos | Tamaño |", "|---|---|---|"]
    mayores = sorted(primer_nivel.items(), key=lambda kv: -kv[1][1])
    for clave, (n, peso) in mayores[:LIMITE_LISTA]:
        lineas.append(f"| {clave} | {n} | {kb(peso)} |")
    if len(mayores) > LIMITE_LISTA:
        lineas.append(f"| (+{len(mayores) - LIMITE_LISTA} más) | | |")
    grandes = sorted(todos, key=lambda p: -tamanos[p])[:5]
    lineas += ["", "Los cinco archivos más pesados: " + "; ".join(f"`{p.relative_to(raiz).as_posix()}` {kb(tamanos[p])}" for p in grandes) + "."]
    pesadas = sorted({parte for p in todos for parte in p.relative_to(raiz).parts[:-1] if parte in CARPETAS_PESADAS})
    if pesadas:
        lineas.append(f"Carpetas que suelen ser dependencias o salidas, y conviene no leer ni inventariar: {', '.join(f'`{c}`' for c in pesadas)}.")
    return lineas + [""]


def seccion_git(raiz: Path) -> list[str]:
    lineas = ["## Git", ""]
    if git(raiz, "rev-parse", "--is-inside-work-tree") != "true":
        return lineas + ["No es un repositorio Git (el kit lo pide como requisito).", ""]
    rama = git(raiz, "rev-parse", "--abbrev-ref", "HEAD") or "(sin commits)"
    ultimo = git(raiz, "log", "-1", "--format=%h · %cs · %s") or "(sin commits)"
    cambios = git(raiz, "status", "--porcelain")
    remotos = git(raiz, "remote", "-v") or ""
    remotos = sorted({CREDENCIALES_EN_URL.sub("//", " ".join(l.split()[:2])) for l in remotos.splitlines()})
    return lineas + [f"- Rama: `{rama}`. Último commit: {ultimo}.",
                     f"- Cambios sin guardar: {len(cambios.splitlines()) if cambios else 0}.",
                     "- Remotos: " + (", ".join(f"`{r}`" for r in remotos) if remotos else "ninguno") + ".",
                     "- No se hizo `git fetch`: no se sabe si la rama está al día con el remoto.", ""]


def primero(raiz: Path, todos: list[Path], patron: str) -> Path | None:
    """El archivo vigente más cercano a la raíz; las copias de carpetas históricas no cuentan."""
    candidatos = sorted((p for p in todos if re.fullmatch(patron, p.name, re.IGNORECASE) and not vp.es_historica(raiz, p)),
                        key=lambda p: len(p.parts))
    return candidatos[0] if candidatos else None


def seccion_kit(raiz: Path, todos: list[Path], vigente: str | None) -> tuple[list[str], str]:
    reglas = raiz / "AGENTS.md"
    memoria = vp.ubicar_memoria(raiz, todos)
    inicio = raiz / "INICIO_PROYECTO.md"
    declarada = None
    estado_vigente_kb = "—"
    if memoria:
        texto = vp.leer(memoria)
        declarada = version_declarada(texto)
        apartado = vp.estado_vigente(texto)
        estado_vigente_kb = kb(len(apartado.encode("utf-8"))) if apartado is not None else "sin apartado «Estado vigente»"
    linea_estado = "—"
    if reglas.is_file():
        for linea in [l for l in vp.leer(reglas).split("\n") if l.strip()][:vp.LINEAS_DE_ESTADO]:
            if vp.LINEA_DE_ESTADO.match(linea):
                linea_estado = linea.strip()[:120]
                break
    respaldo = raiz / "CLAUDE.md"
    filas = [("AGENTS.md", f"{kb(reglas.stat().st_size)}; línea de estado: {linea_estado}" if reglas.is_file() else "no existe"),
             ("CLAUDE.md", ("importa AGENTS.md" if "@AGENTS.md" in vp.leer(respaldo) else "existe y no importa AGENTS.md") if respaldo.is_file() else "no existe"),
             ("INICIO_PROYECTO.md", kb(inicio.stat().st_size) if inicio.is_file() else "no existe"),
             ("MEMORIA_PERSISTENTE.md", f"`{vp.rel(raiz, memoria)}`, {kb(memoria.stat().st_size)}; estado vigente: {estado_vigente_kb}; versión del kit que declara: {declarada or 'no declara'}" if memoria else "no existe")]
    for etiqueta, patron in (("Decisiones", r".*DECISIONES.*\.md"), ("Bitácora", r".*BIT[ÁA]CORA.*\.md"), ("CHANGELOG", r"CHANGELOG\.md"), ("Historia", r".*HISTORIA.*\.md")):
        encontrado = primero(raiz, todos, patron)
        filas.append((etiqueta, f"`{vp.rel(raiz, encontrado)}`, {kb(encontrado.stat().st_size)}" if encontrado else "no hay"))
    if not reglas.is_file() and not memoria and not inicio.is_file():
        situacion = "(a) no tiene entrada, reglas ni memoria persistente"
    elif declarada is None:
        situacion = "(b) tiene algo de eso, pero sin declarar la versión del kit"
    elif vigente and como_tupla(declarada) < como_tupla(vigente):
        situacion = f"(c) declara la versión {declarada}, anterior a la vigente {vigente}"
    elif vigente:
        situacion = f"declara la versión {declarada}, la vigente {vigente}: no hay nada que adoptar por versión"
    else:
        situacion = f"declara la versión {declarada}; no se pudo saber la vigente del kit (use --kit)"
    lineas = ["## Archivos del kit", "", "| Archivo | Estado |", "|---|---|"] + [f"| {a} | {b} |" for a, b in filas]
    lineas += ["", f"Situación para adoptar (heurística, a confirmar leyendo): {situacion}.", ""]
    return lineas, situacion


def titulos_de_documento(ruta: Path) -> list[str]:
    titulos = []
    for _, linea in vp.sin_bloques(vp.leer(ruta)):
        m = vp.ENCABEZADO.match(linea)
        if m and len(m.group(1)) <= 2:
            titulos.append(m.group(2)[:50])
    return titulos


def seccion_documentos(raiz: Path, todos: list[Path]) -> list[str]:
    todos_los_docs = [p for p in todos if p.suffix.lower() == ".md" and p.stat().st_size <= vp.TOPE_ESCANEO]
    docs = [p for p in todos_los_docs if not vp.es_historica(raiz, p)]
    historicos = len(todos_los_docs) - len(docs)
    grandes = sorted((p for p in docs if p.stat().st_size >= MINIMO_ESQUEMA), key=lambda p: -p.stat().st_size)
    lineas = ["## Documentos", "",
              f"{len(docs)} archivos .md vigentes; {len(grandes)} de 2 KB o más."
              + (f" Otros {historicos} están en carpetas cuyo nombre indica historia o copias (heurística): no se esquematizan ni se leen salvo duda concreta." if historicos else "")
              + (f" Esquema (encabezados de nivel 1 y 2) de los {min(len(grandes), LIMITE_ESQUEMAS)} más pesados:" if grandes else ""), ""]
    for p in grandes[:LIMITE_ESQUEMAS]:
        titulos = titulos_de_documento(p)
        resumen = " · ".join(titulos[:TITULOS_POR_DOCUMENTO]) + (f" · (+{len(titulos) - TITULOS_POR_DOCUMENTO} más)" if len(titulos) > TITULOS_POR_DOCUMENTO else "")
        lineas.append(f"- `{vp.rel(raiz, p)}` ({kb(p.stat().st_size)}): {resumen or '(sin encabezados)'}")
    if len(grandes) > LIMITE_ESQUEMAS:
        lineas.append(f"- (+{len(grandes) - LIMITE_ESQUEMAS} más)")
    return lineas + [""]


def seccion_hallazgos(raiz: Path, todos: list[Path]) -> list[str]:
    todos_los_hallazgos = vp.verificar(raiz, todos=todos)
    errores = sum(h.nivel == "ERROR" for h in todos_los_hallazgos)
    # los enlaces rotos de las carpetas históricas son cortes congelados: se resumen en una línea
    congelados = [h for h in todos_los_hallazgos if h.categoria == "enlaces" and h.nivel == "AVISO"]
    hallazgos = [h for h in todos_los_hallazgos if h not in congelados]
    lineas = ["## Hallazgos mecánicos", "", f"El verificador de proyecto da {errores} errores y {len(todos_los_hallazgos) - errores} avisos"
              + (" (los secretos se informan sin su valor):" if todos_los_hallazgos else ".")]
    lineas += [f"- {h}" for h in hallazgos[:LIMITE_HALLAZGOS]]
    if len(hallazgos) > LIMITE_HALLAZGOS:
        lineas.append(f"- (+{len(hallazgos) - LIMITE_HALLAZGOS} más; ejecute `verificar_proyecto.py` para verlos)")
    if congelados:
        lineas.append(f"- AVISO enlaces: {len(congelados)} documentos de carpetas históricas tienen enlaces rotos, como los cortes congelados que son; "
                      f"por ejemplo `{congelados[0].donde}`. No se tocan.")
    docs = [p for p in todos if p.suffix.lower() == ".md" and p.stat().st_size <= vp.TOPE_ESCANEO and not vp.es_historica(raiz, p)]
    enlazados: set[Path] = set()
    for p in docs:
        for _, linea in vp.sin_bloques(vp.leer(p)):
            for objetivo in vp.ENLACE.findall(re.sub(r"`[^`]*`", "", linea)):
                ruta = vp.unquote(objetivo.strip("<>").partition("#")[0])
                if ruta and not re.match(r"^[a-z][a-z0-9+.-]*:", ruta, re.IGNORECASE):
                    enlazados.add((p.parent / ruta).resolve())
    sin_enlazar = [p for p in docs if p.resolve() not in enlazados and p.relative_to(raiz).parts[-1] not in RAIZ_DE_DOCUMENTOS_DEL_KIT]
    if sin_enlazar:
        lineas += ["", f"Documentos .md que ningún otro enlaza (heurística; pueden ser entregables o notas): {len(sin_enlazar)}."]
        lineas += [f"- `{vp.rel(raiz, p)}`" for p in sin_enlazar[:LIMITE_LISTA]]
        if len(sin_enlazar) > LIMITE_LISTA:
            lineas.append(f"- (+{len(sin_enlazar) - LIMITE_LISTA} más)")
    copias = [p for p in todos if not vp.es_historica(raiz, p) and (COPIA.search(p.name) or any(COPIA.search(parte) for parte in p.relative_to(raiz).parts[:-1]))]
    if copias:
        lineas += ["", f"Nombres que sugieren una copia, un respaldo o una versión sustituida (heurística, por el nombre; no se abrió ninguno): {len(copias)}."]
        lineas += [f"- `{vp.rel(raiz, p)}`" for p in copias[:LIMITE_LISTA]]
        if len(copias) > LIMITE_LISTA:
            lineas.append(f"- (+{len(copias) - LIMITE_LISTA} más)")
    absolutas = []
    for p in todos:
        if vp.es_texto(p) and p.stat().st_size <= vp.TOPE_ESCANEO:
            for n, linea in enumerate(vp.leer(p).split("\n"), 1):
                if RUTA_ABSOLUTA.search(linea):
                    absolutas.append(f"`{vp.rel(raiz, p)}:{n}`")
    if absolutas:
        lineas += ["", f"Rutas absolutas de un equipo escritas en los archivos de texto (se rompen si la carpeta se mueve o el proyecto se abre en otro equipo): {len(absolutas)}."]
        lineas += [f"- {a}" for a in absolutas[:LIMITE_LISTA]]
        if len(absolutas) > LIMITE_LISTA:
            lineas.append(f"- (+{len(absolutas) - LIMITE_LISTA} más)")
    return lineas + [""]


MARCAS_DE_PROYECTO = ("AGENTS.md", "CLAUDE.md", "INICIO_PROYECTO.md", ".git")


def es_el_kit(carpeta: Path) -> bool:
    return (carpeta / "01_Inicio_Universal").is_dir() and (carpeta / "04_Recursos_Reutilizables").is_dir()


def linea_de_carpeta(raiz: Path) -> str:
    """Si la carpeta es la de un solo proyecto, contiene el kit o agrupa varios proyectos (un proyecto, una carpeta)."""
    subcarpetas = [d for d in sorted(raiz.iterdir()) if d.is_dir() and not d.name.startswith(".")]
    if es_el_kit(raiz) or any(es_el_kit(d) for d in subcarpetas):
        return "CARPETA: CONTIENE_EL_KIT · no es la carpeta de un proyecto: abrir la aplicación en la del proyecto."
    proyectos = [d.name for d in subcarpetas if any((d / m).exists() for m in MARCAS_DE_PROYECTO)]
    if len(proyectos) >= 2:
        return ("CARPETA: AGRUPA_PROYECTOS · subcarpetas con reglas o Git propios: " + ", ".join(proyectos[:8])
                + (f" (+{len(proyectos) - 8})" if len(proyectos) > 8 else "") + ". Abrir la aplicación en la del proyecto.")
    return "CARPETA: UN_PROYECTO"


def informe(raiz: Path, vigente: str | None) -> str:
    carpeta = linea_de_carpeta(raiz)
    partes = [f"# Reconocimiento de «{raiz.name}» · {date.today().isoformat()}", "", carpeta, "",
              "Generado por código y en solo lectura. Dice qué hay y cómo está organizado; no comprende el contenido ni detecta contradicciones. "
              "Lo marcado como heurística es una pista, no una conclusión: confírmela leyendo antes de afirmarla.", ""]
    if not carpeta.startswith("CARPETA: UN_PROYECTO"):
        return "\n".join(partes + ["No se reconoció el contenido: esta carpeta no es la de un solo proyecto."]) + "\n"
    todos, ignorados = archivos_del_proyecto(raiz)
    kit, _ = seccion_kit(raiz, todos, vigente)
    partes += seccion_resumen(raiz, todos, ignorados) + seccion_git(raiz) + kit + seccion_documentos(raiz, todos) + seccion_hallazgos(raiz, todos)
    return "\n".join(partes).rstrip() + "\n"


def cambios_sin_guardar(raiz: Path) -> tuple[int, int | None] | None:
    """Cuántos cambios sin guardar tiene el proyecto y hace cuántos días lleva abierto el más viejo.

    None si no es un repositorio Git. Los días salen de la fecha de modificación de los archivos
    cambiados que aún existen; si ninguno existe (solo borrados), son None.
    """
    if git(raiz, "rev-parse", "--is-inside-work-tree") != "true":
        return None
    try:
        crudo = subprocess.run(["git", "-C", str(raiz), "status", "--porcelain", "-z"], capture_output=True, check=True, timeout=30).stdout
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None
    entradas = [e for e in crudo.decode("utf-8", errors="replace").split("\0") if e]
    rutas: list[str] = []
    saltar = False
    for entrada in entradas:
        if saltar:  # en un renombrado, la entrada siguiente es la ruta de origen
            saltar = False
            continue
        rutas.append(entrada[3:])
        saltar = entrada[:1] in ("R", "C") or entrada[1:2] in ("R", "C")
    mtimes = []
    for ruta in rutas:
        try:
            mtimes.append((raiz / ruta.rstrip("/")).stat().st_mtime)
        except OSError:
            continue
    dias = int((time.time() - min(mtimes)) // 86400) if mtimes else None
    return len(rutas), dias


def tiene_bloqueo_de_escritura(raiz: Path) -> bool:
    """True si `.claude/settings.json` del proyecto tiene reglas de denegación (el bloqueo de una pausa)."""
    try:
        datos = json.loads((raiz / ".claude" / "settings.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    permisos = datos.get("permissions") if isinstance(datos, dict) else None
    return bool(isinstance(permisos, dict) and permisos.get("deny"))


def fila_de_proyecto(carpeta: Path, vigente: str | None) -> list[str]:
    """Una fila del tablero: estado, versión del kit, Git, bloqueo y hallazgos del verificador, de un proyecto."""
    todos = vp.archivos(carpeta)
    reglas = carpeta / "AGENTS.md"
    estado = "sin línea de estado"
    if reglas.is_file():
        for linea in [l for l in vp.leer(reglas).split("\n") if l.strip()][:vp.LINEAS_DE_ESTADO]:
            m = vp.LINEA_DE_ESTADO.match(linea)
            if m:
                estado = m.group(1)
                break
    memoria = vp.ubicar_memoria(carpeta, todos)
    declarada = version_declarada(vp.leer(memoria)) if memoria else None
    if declarada is None:
        version = "no declara"
    elif vigente and como_tupla(declarada) < como_tupla(vigente):
        version = f"{declarada} (atrasada)"
    else:
        version = declarada
    cambios = cambios_sin_guardar(carpeta)
    if cambios is None:
        git_texto = "sin Git"
    elif cambios[0] == 0:
        git_texto = "limpio"
    else:
        git_texto = f"{cambios[0]} sin guardar" + (f", el más viejo de hace {cambios[1]} d" if cambios[1] is not None else "")
    hallazgos = vp.verificar(carpeta, todos=todos)
    errores = sum(h.nivel == "ERROR" for h in hallazgos)
    return [carpeta.name, estado, version, git_texto, "sí" if tiene_bloqueo_de_escritura(carpeta) else "no",
            f"{errores} errores, {len(hallazgos) - errores} avisos"]


def tablero(raiz: Path, vigente: str | None) -> str | None:
    """Tabla de todos los proyectos que hay en una carpeta contenedora; None si no hay ninguno.

    Un proyecto es una subcarpeta con reglas, entrada o Git propios. La carpeta del kit no es un proyecto.
    """
    subcarpetas = [d for d in sorted(raiz.iterdir()) if d.is_dir() and not d.name.startswith(".")]
    proyectos = [d for d in subcarpetas if not es_el_kit(d) and any((d / m).exists() for m in MARCAS_DE_PROYECTO)]
    if not proyectos:
        return None
    encabezado = ["Proyecto", "Estado", "Versión del kit", "Git", "Bloqueo de pausa", "Verificador"]
    lineas = [f"# Tablero de proyectos de «{raiz.name}» · {date.today().isoformat()}", "",
              f"Generado por código y en solo lectura. Versión vigente del kit: {vigente or 'no se pudo saber (use --kit)'}. "
              "Cada fila sale de los archivos del proyecto; no comprende su contenido, y «los días» son los de la fecha de modificación "
              "de los archivos con cambios, una pista y no una certeza.", "",
              "| " + " | ".join(encabezado) + " |", "|" + "---|" * len(encabezado)]
    lineas += ["| " + " | ".join(fila_de_proyecto(p, vigente)) + " |" for p in proyectos]
    omitidas = [d.name for d in subcarpetas if d not in proyectos]
    if omitidas:
        lineas += ["", "Subcarpetas que no se tomaron por proyectos (sin reglas, entrada ni Git, o el kit): " + ", ".join(omitidas) + "."]
    return "\n".join(lineas) + "\n"


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("ruta", nargs="?", type=Path, default=Path.cwd(), help="carpeta del proyecto")
    a.add_argument("--kit", type=Path, help="carpeta del kit, para conocer su versión vigente")
    a.add_argument("--contenedor", action="store_true", help="la ruta agrupa varios proyectos: en vez del informe de uno, una tabla con el estado de cada uno")
    a.add_argument("--salida", type=Path, help="archivo donde escribir el informe, fuera del proyecto")
    args = a.parse_args(argumentos)
    raiz = args.ruta.resolve()
    if not raiz.is_dir():
        print(f"{raiz} no es una carpeta", file=sys.stderr)
        return 2
    if args.contenedor:
        texto = tablero(raiz, version_vigente(args.kit))
        if texto is None:
            print(f"{raiz} no contiene proyectos (subcarpetas con reglas, entrada o Git propios)", file=sys.stderr)
            return 2
    else:
        texto = informe(raiz, version_vigente(args.kit))
    if args.salida:
        destino = args.salida.resolve()
        if destino == raiz or raiz in destino.parents:
            print("la salida debe quedar fuera de la carpeta del proyecto", file=sys.stderr)
            return 2
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(texto.encode("utf-8"))
        print(f"Informe de {len(texto.encode('utf-8')) // 1024 or 1} KB escrito en {destino}")
    else:
        sys.stdout.write(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
