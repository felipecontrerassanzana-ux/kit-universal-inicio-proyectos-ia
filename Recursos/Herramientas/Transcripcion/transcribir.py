"""Transcripción de audio y video a texto, local y sin red salvo para bajar el modelo la primera vez.

Uso:

    python transcribir.py estado
    python transcribir.py instalar [--python RUTA] [--simular]
    python transcribir.py transcribir ENTRADA [ENTRADA...] [--salida CARPETA] [--idioma es] [--modelo small]
                                              [--dispositivo auto|cpu|cuda] [--recursivo]

Solo usa la biblioteca estándar de Python. El motor (faster-whisper) vive en un entorno propio, creado una vez en
`~/.kit-universal/transcripcion/` (o donde diga `KIT_TRANSCRIPCION_DIR`), para no mezclarlo con ningún proyecto ni
crear un entorno nuevo cada vez. Nunca modifica los originales: las transcripciones van a la carpeta de salida.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

# Los paquetes del motor, con las versiones que se observaron funcionando. `av` queda por debajo de la 19 porque
# `av` 19.0.2 quitó el parámetro `metadata_errors` de `av.open` y faster-whisper 1.2.1 lo sigue pasando: con la
# última versión de `av`, que es la que pip elige, toda transcripción falla con un TypeError (observado el 2026-11-12).
PAQUETES = ["faster-whisper>=1.2,<2", "av>=11,<19"]
MODELO_PREDETERMINADO = "small"
EXTENSIONES = {".opus", ".ogg", ".oga", ".m4a", ".mp3", ".wav", ".aac", ".flac", ".amr", ".3gp", ".wma",
               ".mp4", ".mkv", ".webm", ".mov", ".avi"}
AQUI = Path(__file__).resolve().parent

Ejecutor = Callable[[list[str]], int]


def carpeta_del_entorno() -> Path:
    base = os.environ.get("KIT_TRANSCRIPCION_DIR")
    return Path(base) if base else Path.home() / ".kit-universal" / "transcripcion"


def python_del_entorno(carpeta: Path | None = None) -> Path:
    carpeta = carpeta or carpeta_del_entorno()
    return carpeta / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def version_del_motor(carpeta: Path | None = None) -> str | None:
    """La versión de faster-whisper instalada en el entorno propio, o None si el entorno o el paquete no están."""
    python = python_del_entorno(carpeta)
    if not python.is_file():
        return None
    try:
        r = subprocess.run([str(python), "-c", "import importlib.metadata as m; print(m.version('faster-whisper'))"],
                           capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return None
    salida = r.stdout.strip()
    return salida if r.returncode == 0 and salida else None


def reunir_entradas(entradas: list[str], recursivo: bool) -> tuple[list[Path], list[str]]:
    """(archivos de audio o video, avisos). Una carpeta aporta los archivos de sus extensiones conocidas, ordenados por nombre."""
    archivos: list[Path] = []
    avisos: list[str] = []
    for texto in entradas:
        ruta = Path(texto)
        if ruta.is_dir():
            hallados = sorted(p for p in (ruta.rglob("*") if recursivo else ruta.iterdir())
                              if p.is_file() and p.suffix.lower() in EXTENSIONES)
            if not hallados:
                avisos.append(f"sin audio ni video en la carpeta {ruta}")
            archivos += hallados
        elif ruta.is_file():
            archivos.append(ruta)
            if ruta.suffix.lower() not in EXTENSIONES:
                avisos.append(f"{ruta.name}: extensión poco habitual; se intenta de todos modos")
        else:
            avisos.append(f"no existe: {ruta}")
    return archivos, avisos


def correr(orden: list[str]) -> int:
    return subprocess.run(orden, stdin=subprocess.DEVNULL).returncode


def cmd_estado() -> int:
    version = version_del_motor()
    if version:
        print(f"TRANSCRIPCION: LISTO (faster-whisper {version}, entorno en {carpeta_del_entorno()})")
        return 0
    print("TRANSCRIPCION: FALTA (`python transcribir.py instalar`; crea un entorno propio y baja faster-whisper)")
    return 1


def cmd_instalar(python: str, simular: bool, ejecutar: Ejecutor = correr) -> int:
    carpeta = carpeta_del_entorno()
    if version_del_motor(carpeta):
        print(f"YA_INSTALADO: {cmd_estado_texto()}")
        return 0
    venv = carpeta / "venv"
    pasos = [[python, "-m", "venv", str(venv)],
             [str(python_del_entorno(carpeta)), "-m", "pip", "install", "--disable-pip-version-check", *PAQUETES]]
    print(f"Se crea el entorno en {venv} y se instalan: {', '.join(PAQUETES)}.")
    print("El modelo de voz no se baja ahora: se baja la primera vez que se transcribe, y su tamaño depende del modelo.")
    if simular:
        for paso in pasos:
            print("SIMULADO:", " ".join(paso))
        return 0
    carpeta.mkdir(parents=True, exist_ok=True)
    for paso in pasos:
        if ejecutar(paso) != 0:
            print(f"FALLO: no terminó `{' '.join(paso[:4])} …`; el entorno puede haber quedado a medias en {venv}: "
                  "se puede borrar esa carpeta y repetir")
            return 1
    if not version_del_motor(carpeta):
        print("FALLO: se instaló pero faster-whisper no responde en el entorno")
        return 1
    print(f"LISTO: {cmd_estado_texto()}")
    return 0


def cmd_estado_texto() -> str:
    return f"faster-whisper {version_del_motor()} en {carpeta_del_entorno()}"


def cmd_transcribir(entradas: list[str], salida: str, idioma: str, modelo: str, dispositivo: str, recursivo: bool,
                    ejecutar: Ejecutor = correr) -> int:
    if not version_del_motor():
        print("NO_INSTALADO: falta el motor. Ejecuta `python transcribir.py instalar` (pide autorización a la persona antes).")
        return 3
    archivos, avisos = reunir_entradas(entradas, recursivo)
    for aviso in avisos:
        print(f"AVISO: {aviso}", flush=True)  # antes de la salida del motor, que es otro proceso
    if not archivos:
        print("SIN_ARCHIVOS: no hay nada que transcribir")
        return 2
    # Una entrada que no existe no detiene a las demás, pero el resultado no puede ser 0: quien pidió tres archivos
    # y recibió dos tiene que saberlo por el código de salida y no solo por una línea entre otras.
    faltan = any(aviso.startswith("no existe: ") for aviso in avisos)
    orden = [str(python_del_entorno()), str(AQUI / "motor_faster_whisper.py"), *[str(a) for a in archivos],
             "--salida", salida, "--modelos", str(carpeta_del_entorno() / "modelos"), "--modelo", modelo,
             "--dispositivo", dispositivo]
    if idioma:
        orden += ["--idioma", idioma]
    return ejecutar(orden) or (1 if faltan else 0)


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("estado", help="dice si el motor está instalado")
    i = sub.add_parser("instalar", help="crea el entorno propio e instala faster-whisper")
    i.add_argument("--python", default=sys.executable, help="el Python con el que crear el entorno")
    i.add_argument("--simular", action="store_true", help="muestra qué haría, sin escribir nada")
    t = sub.add_parser("transcribir", help="transcribe archivos o carpetas de audio y video")
    t.add_argument("entradas", nargs="+")
    t.add_argument("--salida", default="transcripciones", help="carpeta de las transcripciones (por defecto ./transcripciones)")
    t.add_argument("--idioma", default="", help="código de idioma, por ejemplo es; vacío = detectarlo")
    t.add_argument("--modelo", default=MODELO_PREDETERMINADO)
    t.add_argument("--dispositivo", default="auto", choices=["auto", "cpu", "cuda"])
    t.add_argument("--recursivo", action="store_true", help="entrar también en las subcarpetas")
    a = p.parse_args(argv)
    if a.orden == "estado":
        return cmd_estado()
    if a.orden == "instalar":
        return cmd_instalar(a.python, a.simular)
    return cmd_transcribir(a.entradas, a.salida, a.idioma, a.modelo, a.dispositivo, a.recursivo)


if __name__ == "__main__":
    sys.exit(main())
