"""Herramientas mecánicas del cierre de una sesión, para no gastar a la IA en ellas.

Uso:

    python sesion.py bitacora "Lo que se hizo en la sesión." [--proyecto RUTA] [--simular]

bitacora   agrega una línea a BITACORA_SESIONES.md con la fecha y la hora de cierre
           leídas del reloj del equipo; nunca se escriben a mano ni se reciben por
           parámetro, porque una hora inventada fue un fallo observado. Si el
           archivo no existe, lo crea junto a MEMORIA_PERSISTENTE.md (o en la raíz
           del proyecto). Conserva los saltos de línea que ya tiene y no toca nada
           más que esa línea nueva al final.

Sale con 0 si escribió (o simuló), y con 2 si no pudo: texto vacío, carpeta
inexistente o un archivo que no termina en una tabla de bitácora.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

NOMBRE = "BITACORA_SESIONES.md"
EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
ENCABEZADO = (
    "# Bitácora de sesiones\n"
    "\n"
    "Una línea por sesión de trabajo: fecha, hora de cierre y qué se hizo. La duración no se anota.\n"
    "\n"
    "| Fecha | Cierre | Qué se hizo |\n"
    "|---|---|---|\n"
)


class ErrorDeUso(Exception):
    pass


def buscar(raiz: Path, nombre: str) -> Path | None:
    """El archivo con ese nombre más cercano a la raíz del proyecto."""
    encontrados = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = [d for d in subcarpetas if d not in EXCLUIDAS]
        if nombre in nombres:
            encontrados.append(Path(carpeta) / nombre)
    return min(encontrados, key=lambda p: len(p.parts), default=None)


def ubicar_bitacora(raiz: Path) -> Path:
    existente = buscar(raiz, NOMBRE)
    if existente:
        return existente
    memoria = buscar(raiz, "MEMORIA_PERSISTENTE.md")
    return (memoria.parent if memoria else raiz) / NOMBRE


def limpiar(texto: str) -> str:
    """Una sola línea, sin saltos y con las barras verticales escapadas para no romper la tabla."""
    una_linea = " ".join(texto.split())
    if not una_linea:
        raise ErrorDeUso("el texto de la bitácora está vacío")
    return una_linea.replace("|", "\\|")


def agregar(archivo: Path, texto: str, ahora: datetime, simular: bool = False) -> str:
    """Agrega la línea de esta sesión y devuelve la línea escrita."""
    texto = limpiar(texto)
    linea = f"| {ahora:%Y-%m-%d} | {ahora:%H:%M} | {texto} |"
    if archivo.exists():
        crudo = archivo.read_bytes()
        salto = "\r\n" if b"\r\n" in crudo else "\n"
        contenido = crudo.decode("utf-8")
        ultimas = [l for l in contenido.splitlines() if l.strip()]
        if not ultimas or not ultimas[-1].lstrip().startswith("|"):
            raise ErrorDeUso(f"{archivo.name} no termina en una tabla de bitácora; no se tocó")
        if not contenido.endswith(("\n", "\r")):
            contenido += salto
        nuevo = contenido + linea + salto
    else:
        salto = "\n"
        nuevo = ENCABEZADO + linea + "\n"
    if not simular:
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_bytes(nuevo.encode("utf-8"))
    return linea


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = analizador.add_subparsers(dest="orden", required=True)
    b = sub.add_parser("bitacora", help="agrega la línea de esta sesión a la bitácora")
    b.add_argument("texto", help="qué se hizo en la sesión, en una frase")
    b.add_argument("--proyecto", type=Path, default=Path.cwd(), help="carpeta del proyecto")
    b.add_argument("--simular", action="store_true", help="mostrar la línea sin escribirla")
    args = analizador.parse_args(argumentos)
    raiz = args.proyecto.resolve()
    try:
        if not raiz.is_dir():
            raise ErrorDeUso(f"{raiz} no es una carpeta")
        archivo = ubicar_bitacora(raiz)
        linea = agregar(archivo, args.texto, datetime.now(), args.simular)
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print(("Simulado, no se escribió en " if args.simular else "Agregado a ") + archivo.relative_to(raiz).as_posix() + ":")
    print(linea)
    return 0


if __name__ == "__main__":
    sys.exit(main())
