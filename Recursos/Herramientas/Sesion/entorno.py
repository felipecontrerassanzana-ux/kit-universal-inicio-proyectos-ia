"""Inventario del entorno de este equipo, para que una sesión sepa qué tiene antes de proponer «ver qué hay».

Uso:

    python entorno.py

Lo usa `sesion.py retomar` en su bloque «Entorno disponible» (RK-159). Detecta por código, en solo lectura y con
un tope de pocos segundos por consulta: el sistema operativo; WSL con sus distribuciones y su estado (sin arrancarlas
y sin contar las de Docker Desktop); Python, sus otras versiones instaladas y si tiene pip; Git; `gh` y si tiene
sesión; PowerShell 7 y Windows PowerShell 5.1 con PSScriptAnalyzer; ruff, como módulo de Python y en el PATH; y los módulos de Python que el kit necesita (`Recursos/Herramientas/modulos_python.json`: PyMuPDF y Pillow, para los informes); y la transcripción de audio, que es opcional y vive en un entorno propio
(`Recursos/Herramientas/Transcripcion/transcribir.py`, RK-183).

Existe porque una retoma propuso «ver qué hay en este equipo para probarlo (WSL o Docker)» cuando `wsl -l -v` lo
respondía al instante, y nada lo recordaba tras un `/clear`. Se detecta y no se escribe en la memoria, porque un
texto así se queda viejo. `wsl.exe` imprime su lista en UTF-16 salvo que se le pida UTF-8 con una variable que su
documentación oficial no describe; por eso se decodifica según lo que llegue.
"""

from __future__ import annotations

import importlib.util
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SEGUNDOS = 10
# Una línea de PowerShell que da su versión y la de PSScriptAnalyzer, separadas por «|».
GUION_POWERSHELL = ("$v = (Get-Module -ListAvailable PSScriptAnalyzer | Sort-Object Version -Descending | "
                    "Select-Object -First 1).Version; Write-Output (\"$($PSVersionTable.PSVersion)|$v\")")
VERSION = re.compile(r"\d+\.\d+(?:\.\d+)?")

# (código de salida, salida estándar y de error juntas) o None si el programa no está o no respondió a tiempo.
Ejecutor = Callable[[list[str], int], "tuple[int, bytes] | None"]


def ejecutar(orden: list[str], segundos: int = SEGUNDOS) -> tuple[int, bytes] | None:
    try:
        r = subprocess.run(orden, capture_output=True, timeout=segundos, stdin=subprocess.DEVNULL)
    except PermissionError:
        return 126, b"access denied"
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.returncode, r.stdout + r.stderr


def decodificar(crudo: bytes) -> str:
    """UTF-16 si trae bytes nulos (la salida por defecto de `wsl.exe`); si no, UTF-8."""
    if b"\x00" in crudo:
        return crudo.decode("utf-16-le", errors="replace").lstrip("﻿")
    return crudo.decode("utf-8", errors="replace")


def version_en(texto: str) -> str:
    m = VERSION.search(texto)
    return m.group(0) if m else ""


def distribuciones_wsl(texto: str) -> list[tuple[str, str, str, bool]]:
    """(nombre, estado, versión, predeterminada) de cada línea de `wsl -l -v`, sin las de Docker Desktop.

    Se lee por columnas y no por los títulos, que dependen del idioma de Windows."""
    resultado = []
    for linea in texto.splitlines()[1:]:
        partes = linea.replace("\x00", "").split()
        predeterminada = bool(partes) and partes[0] == "*"
        if predeterminada:
            partes = partes[1:]
        if len(partes) < 3 or partes[0].startswith("docker-desktop"):
            continue
        resultado.append((partes[0], partes[1], partes[-1], predeterminada))
    return resultado


def sistema() -> list[str]:
    return [f"SISTEMA: {platform.system()} {platform.release()} ({platform.version()}, {platform.machine()})"]


def wsl(correr: Ejecutor, hallar: Callable[[str], str | None], es_windows: bool) -> list[str]:
    if not es_windows:
        return []
    if not hallar("wsl.exe"):
        return ["WSL: FALTA"]
    r = correr(["wsl.exe", "--list", "--verbose"], SEGUNDOS)
    if r is None:
        return ["WSL: SIN_RESPUESTA (no respondió a tiempo)"]
    texto = decodificar(r[1])
    if r[0] != 0 and not any(x in texto.lower() for x in ("no installed distributions", "no tiene distribuciones", "no hay distribuciones")):
        return ["WSL: SIN_COMPROBAR (la consulta falló; no acredita ausencia ni requiere instalar)"]
    distros = distribuciones_wsl(texto) if r[0] == 0 else []
    if not distros:
        primera = next((l.strip() for l in texto.splitlines() if l.strip()), "sin salida")
        return [f"WSL: SIN_DISTRIBUCIONES ({primera[:120]})"]
    partes = [f"{n} ({'predeterminada, ' if p else ''}{e}, WSL {v})" for n, e, v, p in distros]
    return [f"WSL: {'; '.join(partes)}",
            "nota: esta lectura no arranca WSL; una distribución detenida arranca sola al usarla (`wsl -d NOMBRE`)"]


def python(correr: Ejecutor, hallar: Callable[[str], str | None], es_windows: bool) -> list[str]:
    pip = "con pip" if importlib.util.find_spec("pip") else "sin pip"
    linea = f"PYTHON: {platform.python_version()} ({pip}, {sys.executable})"
    if es_windows and hallar("py"):
        r = correr(["py", "-0p"], SEGUNDOS)
        if r and r[0] == 0:
            otras = sorted({m for m in re.findall(r"-V:(\d+\.\d+)", decodificar(r[1]))} - {".".join(platform.python_version_tuple()[:2])})
            if otras:
                linea += f"; otras con `py`: {', '.join(otras)}"
    return [linea]


def git(correr: Ejecutor, hallar: Callable[[str], str | None]) -> list[str]:
    if not hallar("git"):
        return ["GIT: FALTA (requisito del kit)"]
    r = correr(["git", "--version"], SEGUNDOS)
    return [f"GIT: {version_en(decodificar(r[1])) if r else 'sin respuesta'}"]


def gh(correr: Ejecutor, hallar: Callable[[str], str | None]) -> list[str]:
    if not hallar("gh"):
        return ["GH: FALTA (la CLI de GitHub; opcional)"]
    r = correr(["gh", "--version"], SEGUNDOS)
    version = version_en(decodificar(r[1])) if r else "sin respuesta"
    s = correr(["gh", "auth", "status"], SEGUNDOS)
    sesion = "sesión sin comprobar" if s is None or s[0] != 0 else "con sesión"
    if s and s[0] != 0 and any(x in decodificar(s[1]).lower() for x in ("not logged into any", "no has iniciado sesión")):
        sesion = "sin sesión"
    return [f"GH: {version}, {sesion}"]


def powershell(correr: Ejecutor, hallar: Callable[[str], str | None], es_windows: bool) -> list[str]:
    lineas, analizador = [], []
    for programa, clave in (("pwsh", "POWERSHELL_7"), ("powershell.exe", "POWERSHELL_5")):
        if clave == "POWERSHELL_5" and not es_windows:
            continue
        if not hallar(programa):
            lineas.append(f"{clave}: FALTA")
            continue
        r = correr([programa, "-NoProfile", "-NonInteractive", "-Command", GUION_POWERSHELL], 20)
        texto = decodificar(r[1]).strip().splitlines() if r and r[0] == 0 else []
        version, _, pssa = (texto[-1] if texto else "").partition("|")
        lineas.append(f"{clave}: {version.strip() or 'sin respuesta'}")
        analizador.append(f"{pssa.strip() or 'falta'} en {clave}")
    if analizador:
        lineas.append(f"PSSCRIPTANALYZER: {', '.join(analizador)}")
    return lineas


def ruff(correr: Ejecutor, hallar: Callable[[str], str | None]) -> list[str]:
    def de(orden: list[str]) -> str:
        r = correr(orden, SEGUNDOS)
        return version_en(decodificar(r[1])) if r and r[0] == 0 else ""

    modulo = de([sys.executable, "-m", "ruff", "--version"])
    en_path = de(["ruff", "--version"]) if hallar("ruff") else ""
    if not modulo and not en_path:
        return ["RUFF: FALTA"]
    if modulo and en_path and modulo != en_path:
        return [f"RUFF: {modulo} como `python -m ruff` y {en_path} como `ruff` del PATH (versiones distintas)"]
    return [f"RUFF: {modulo or en_path} ({'`python -m ruff`' if modulo else '`ruff` del PATH'})"]


def modulos_requeridos() -> list[dict[str, str]]:
    """La lista única de módulos de Python que el kit necesita (`Recursos/Herramientas/modulos_python.json`); vacía si no se puede leer."""
    ruta = Path(__file__).resolve().parents[1] / "modulos_python.json"
    try:
        return list(json.loads(ruta.read_text(encoding="utf-8"))["modulos"])
    except (OSError, ValueError, KeyError):
        return []


def modulo_python(correr: Ejecutor, modulo: str, paquete: str) -> list[str]:
    """Un módulo de Python del kit en el Python que ejecuta esta herramienta: dice su versión o cómo instalarlo."""
    clave = paquete.upper()
    r = correr([sys.executable, "-c", f"import {modulo}, importlib.metadata as m; print(m.version('{paquete}'))"], SEGUNDOS)
    version = version_en(decodificar(r[1])) if r and r[0] == 0 else ""
    return [f"{clave}: {version}"] if version else [f"{clave}: FALTA (`python -m pip install {paquete}`)"]


def pymupdf(correr: Ejecutor) -> list[str]:
    """PyMuPDF: lo piden `contar_marcas.py --pdf` y `--paginas-png` (RK-177 c, DK-057)."""
    return modulo_python(correr, "pymupdf", "pymupdf")


def carpeta_de_transcripcion() -> Path:
    """La carpeta del entorno propio de la transcripción: la misma regla que `Transcripcion/transcribir.py`."""
    base = os.environ.get("KIT_TRANSCRIPCION_DIR")
    return Path(base) if base else Path.home() / ".kit-universal" / "transcripcion"


def transcripcion(correr: Ejecutor, es_windows: bool, carpeta: Path | None = None) -> list[str]:
    """El motor de transcripción (RK-183). Es opcional y no está en el Python de esta herramienta sino en un entorno
    propio: se le pregunta a ese Python. La línea sale siempre, para que una sesión sepa que la herramienta existe
    antes de armar un entorno por su cuenta."""
    carpeta = carpeta or carpeta_de_transcripcion()
    python_propio = carpeta / "venv" / ("Scripts/python.exe" if es_windows else "bin/python")
    r = correr([str(python_propio), "-c", "import importlib.metadata as m; print(m.version('faster-whisper'))"], SEGUNDOS)
    version = version_en(decodificar(r[1])) if r and r[0] == 0 else ""
    if version:
        return [f"TRANSCRIPCION: faster-whisper {version} (entorno propio en {carpeta}; se usa con `Recursos/Herramientas/Transcripcion/transcribir.py`)"]
    if r and r[0] == 126:
        return ["TRANSCRIPCION: SIN_COMPROBAR (acceso denegado al entorno propio)"]
    if r is None or (r[0] != 0 and b"PackageNotFoundError" not in r[1]):
        try:
            python_propio.stat()
        except FileNotFoundError:
            pass
        except OSError:
            return ["TRANSCRIPCION: SIN_COMPROBAR (sin acceso al entorno propio)"]
        else:
            return ["TRANSCRIPCION: SIN_COMPROBAR (la consulta falló; no acredita ausencia)"]
    return ["TRANSCRIPCION: FALTA (opcional, para pasar audio y video a texto; se instala con "
            "`Recursos/Herramientas/Transcripcion/transcribir.py instalar`, con autorización de la persona)"]


def informe(correr: Ejecutor = ejecutar, hallar: Callable[[str], str | None] = shutil.which,
            es_windows: bool | None = None) -> list[str]:
    """Las líneas del bloque «Entorno disponible». No escribe nada; las consultas van en paralelo."""
    windows = os.name == "nt" if es_windows is None else es_windows
    tareas = [lambda: sistema(), lambda: wsl(correr, hallar, windows), lambda: python(correr, hallar, windows),
              lambda: git(correr, hallar), lambda: gh(correr, hallar), lambda: powershell(correr, hallar, windows),
              lambda: ruff(correr, hallar)]
    tareas += [(lambda m=m: modulo_python(correr, m["modulo"], m["paquete"])) for m in modulos_requeridos()]
    tareas.append(lambda: transcripcion(correr, windows))
    with ThreadPoolExecutor(max_workers=len(tareas)) as grupo:
        partes = list(grupo.map(lambda t: t(), tareas))
    lineas = [l for parte in partes for l in parte]
    lineas.append("nota: detectado ahora, en solo lectura; antes de proponer «ver qué hay» o decir «no sé si hay X», mirar aquí")
    return lineas


LINEA_REQUIERE = re.compile(r"^[\s>*-]*requiere:\s*(.+)$", re.IGNORECASE | re.MULTILINE)


def requisitos_declarados(texto: str) -> list[str]:
    """Los requisitos de la línea `requiere: a, b, c` del estado vigente de la memoria del proyecto (RK-162).
    Sin esa línea, lista vacía: un proyecto que no declara nada no recibe ningún aviso."""
    m = LINEA_REQUIERE.search(texto)
    if not m:
        return []
    sin_notas = re.sub(r"\([^)]*\)", "", m.group(1))  # un paréntesis explicativo no es un requisito
    return [r.strip(" `.").lower() for r in re.split(r"[,;]", sin_notas) if r.strip(" `.")]


def _linea(lineas: list[str], clave: str) -> str | None:
    return next((l for l in lineas if l.startswith(clave + ":")), None)


def _cumple(requisito: str, lineas: list[str]) -> bool | None:
    """True si el entorno lo tiene, False si falta, None si el requisito no es de los que se detectan."""
    def hay(clave: str, *faltas: str) -> bool:
        linea = _linea(lineas, clave)
        return bool(linea) and not any(f in linea for f in faltas)

    if requisito == "wsl":
        return hay("WSL", "FALTA", "SIN_DISTRIBUCIONES", "SIN_RESPUESTA")
    if requisito == "python":
        return hay("PYTHON")
    if requisito == "git":
        return hay("GIT", "FALTA", "sin respuesta")
    if requisito == "gh":
        return hay("GH", "FALTA")
    if requisito == "gh-sesion":
        return hay("GH", "FALTA", "sin sesión", "sesión sin comprobar")
    if requisito in ("powershell-7", "pwsh"):
        return hay("POWERSHELL_7", "FALTA", "sin respuesta")
    if requisito in ("powershell-5.1", "powershell-5"):
        return hay("POWERSHELL_5", "FALTA", "sin respuesta")
    if requisito == "psscriptanalyzer":
        return hay("PSSCRIPTANALYZER", "falta en")
    if requisito == "ruff":
        return hay("RUFF", "FALTA")
    if requisito == "transcripcion":
        return hay("TRANSCRIPCION", "FALTA")
    for modulo in modulos_requeridos():
        if requisito == modulo["paquete"]:
            return hay(modulo["paquete"].upper(), "FALTA")
    return None


def cruzar_requisitos(declarados: list[str], lineas: list[str]) -> list[str]:
    """Las líneas del bloque «Requisitos del proyecto» al cruzar lo declarado con el entorno detectado."""
    faltan, desconocidos, sin_comprobar = [], [], []
    for requisito in declarados:
        linea = _linea(lineas, _CLAVES.get(requisito, requisito.upper())) or ""
        if any(x in linea for x in ("SIN_COMPROBAR", "SIN_RESPUESTA", "sesión sin comprobar", "sin respuesta")):
            sin_comprobar.append(requisito)
            continue
        cumple = _cumple(requisito, lineas)
        if cumple is None:
            desconocidos.append(requisito)
        elif not cumple:
            faltan.append(requisito)
    salida = [f"REQUISITOS: {'FALTAN' if faltan else 'SIN_COMPROBAR' if sin_comprobar else 'EN_ORDEN'} (declarados: {', '.join(declarados)})"]
    salida += [f"falta: {r} ({_linea(lineas, _CLAVES.get(r, r.upper())) or 'no aparece en el entorno detectado'})" for r in faltan]
    salida += [f"sin comprobar: {r} (consulta fallida o sin acceso; no acredita ausencia)" for r in sin_comprobar]
    salida += [f"desconocido: «{r}» no es un requisito que se detecte (valen: {', '.join(sorted(_CLAVES))}); se dice, no se ignora" for r in desconocidos]
    if faltan:
        salida.append("nota: dilo en el informe por su efecto sobre el trabajo que se propone, sin nombrar la línea del entorno")
    return salida


_CLAVES = {"wsl": "WSL", "python": "PYTHON", "git": "GIT", "gh": "GH", "gh-sesion": "GH", "powershell-7": "POWERSHELL_7",
           "pwsh": "POWERSHELL_7", "powershell-5.1": "POWERSHELL_5", "powershell-5": "POWERSHELL_5",
           "psscriptanalyzer": "PSSCRIPTANALYZER", "ruff": "RUFF", "pymupdf": "PYMUPDF", "pillow": "PILLOW",
           "transcripcion": "TRANSCRIPCION"}


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    print("\n".join(informe()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
