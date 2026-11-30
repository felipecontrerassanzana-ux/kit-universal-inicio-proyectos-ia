"""Ejecuta un comando y devuelve su salida sin el ruido, para no gastar contexto en ella (RK-117).

Uso:

    python ejecutar_resumido.py [--tope N] [--guardar-en CARPETA] [--limite SEGUNDOS] -- COMANDO [ARGUMENTOS...]

Qué hace con la salida (la estándar y la de error, juntas y en su orden):

- quita los colores y demás secuencias de escape de terminal;
- de una línea de progreso que se reescribe con retorno de carro deja solo la última versión;
- junta las líneas idénticas seguidas («línea  [x37]») y las líneas en blanco repetidas;
- si lo que queda pasa de `--tope` líneas (120 por defecto), deja el principio, el final y TODA línea que parece
  un error, con las dos que la siguen; el resto se reemplaza por «[… N líneas omitidas …]».

Lo que nunca hace: no cambia el comando ni su código de salida (sale con el mismo), no recorta una línea de error
y no oculta que recortó. La salida completa, tal como salió, se guarda en `~/.kit-universal/salidas/` (fuera de
cualquier proyecto; quedan las últimas 30) y la última línea dice dónde, para abrirla si hace falta lo omitido.

Solo escribe esa copia. No usa dependencias externas. Requiere Python 3.9 o posterior.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SALIDAS = Path.home() / ".kit-universal" / "salidas"
CONSERVAR = 30
TOPE_POR_DEFECTO = 120
CABEZA, COLA = 20, 40
ESCAPES = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b[@-Z\\-_]")
ERROR = re.compile(r"error|fail|traceback|exception|assert|fatal|panic|denied|conflict|cannot|no such|not found|"
                   r"\bERROR\b|\bFAILED\b|rejected|aborted|timeout|timed out", re.IGNORECASE)
CONTEXTO_DEL_ERROR = 2


def limpiar(crudo: str) -> list[str]:
    """Sin escapes, con solo la última versión de cada línea de progreso, sin repeticiones seguidas ni blancos de más."""
    lineas = []
    for linea in crudo.replace("\r\n", "\n").split("\n"):
        versiones = [v for v in linea.split("\r") if v]  # una barra de progreso reescribe la línea con retorno de carro
        lineas.append(ESCAPES.sub("", versiones[-1] if versiones else "").rstrip())
    while lineas and not lineas[-1]:
        lineas.pop()
    juntas: list[tuple[str, int]] = []
    for linea in lineas:
        if juntas and juntas[-1][0] == linea:
            juntas[-1] = (linea, juntas[-1][1] + 1)
        else:
            juntas.append((linea, 1))
    return [f"{linea}  [x{n}]" if n > 1 and linea else linea for linea, n in juntas]


def resumir(lineas: list[str], tope: int) -> tuple[list[str], int]:
    """(líneas a mostrar, cuántas se omitieron). No quita ninguna línea que parezca un error."""
    if len(lineas) <= tope:
        return lineas, 0
    cabeza, cola = min(CABEZA, max(1, tope // 6)), min(COLA, max(1, tope // 3))  # proporcional al tope
    conservar = set(range(min(cabeza, len(lineas)))) | set(range(max(0, len(lineas) - cola), len(lineas)))
    for i, linea in enumerate(lineas):
        if ERROR.search(linea):
            conservar.update(range(i, min(len(lineas), i + 1 + CONTEXTO_DEL_ERROR)))
    salida: list[str] = []
    omitidas = 0
    pendientes = 0
    for i, linea in enumerate(lineas):
        if i in conservar:
            if pendientes:
                salida.append(f"[… {pendientes} líneas omitidas …]")
                pendientes = 0
            salida.append(linea)
        else:
            pendientes += 1
            omitidas += 1
    if pendientes:
        salida.append(f"[… {pendientes} líneas omitidas …]")
    return salida, omitidas


def guardar(crudo: bytes, carpeta: Path, ahora: datetime) -> Path:
    carpeta.mkdir(parents=True, exist_ok=True)
    destino = carpeta / f"{ahora:%Y%m%d-%H%M%S}-{os.getpid()}.txt"
    destino.write_bytes(crudo)
    antiguas = sorted(carpeta.glob("*.txt"), key=lambda p: p.stat().st_mtime, reverse=True)[CONSERVAR:]
    for vieja in antiguas:
        try:
            vieja.unlink()
        except OSError:
            pass
    return destino


def ejecutar(comando: list[str], limite: float | None) -> tuple[int, bytes]:
    """(código de salida, salida estándar y de error juntas). 127 si el programa no existe; 124 si pasó el límite."""
    try:
        r = subprocess.run(comando, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=limite)
    except FileNotFoundError:
        return 127, f"no se encontró el programa: {comando[0]}\n".encode()
    except subprocess.TimeoutExpired as error:
        return 124, (error.stdout or b"") + f"\n[el comando pasó del límite de {limite} s y se detuvo]\n".encode()
    return r.returncode, r.stdout


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8", errors="replace")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0], usage="%(prog)s [opciones] -- COMANDO [ARGUMENTOS...]")
    analizador.add_argument("--tope", type=int, default=TOPE_POR_DEFECTO, help="líneas desde las que se resume")
    analizador.add_argument("--guardar-en", type=Path, default=SALIDAS, help="carpeta de la copia completa de la salida")
    analizador.add_argument("--limite", type=float, help="segundos máximos del comando")
    analizador.add_argument("comando", nargs=argparse.REMAINDER, help="el comando, después de `--`")
    args = analizador.parse_args(argumentos)
    comando = args.comando[1:] if args.comando[:1] == ["--"] else args.comando
    if not comando:
        print("Error: falta el comando; se escribe después de `--`", file=sys.stderr)
        return 2
    codigo, crudo = ejecutar(comando, args.limite)
    texto = crudo.decode("utf-8", errors="replace")
    mostrar, omitidas = resumir(limpiar(texto), max(args.tope, 1))
    if mostrar:
        print("\n".join(mostrar))
    try:
        copia = guardar(crudo, args.guardar_en, datetime.now())
        donde = f"salida completa: {copia}"
    except OSError as error:
        donde = f"no se pudo guardar la salida completa ({error})"
    print(f"[código de salida {codigo}; {len(texto.splitlines())} líneas originales, {omitidas} omitidas; {donde}]")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
