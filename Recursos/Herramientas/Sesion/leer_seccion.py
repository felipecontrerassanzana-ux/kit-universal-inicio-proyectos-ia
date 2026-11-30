"""Entrega solo las secciones pedidas de un documento Markdown, por su encabezado, para no leerlo entero.

Uso:

    python leer_seccion.py ARCHIVO.md "título" ["otro título" ...]
    python leer_seccion.py ARCHIVO.md --listar

Cada título se busca entre los encabezados del documento, sin distinguir mayúsculas ni tildes: primero el que
coincide entero; si no hay, el único que empieza con él; si tampoco, el único que lo contiene. La sección va desde su encabezado hasta el siguiente de igual o
mayor nivel, con sus subsecciones. Los encabezados dentro de bloques de código no cuentan. `--listar` muestra los
encabezados con el peso de cada sección, para elegir.

Solo lee. Sale con 0 si encontró todo, y con 2 si un título no está o es ambiguo: entonces lista los encabezados
para que la IA elija, en vez de suponer.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

ENCABEZADO = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
CERCA = re.compile(r"^\s*(```|~~~)")


class ErrorDeUso(Exception):
    pass


def normal(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto)
    sin_tildes = "".join(c for c in sin_tildes if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[`*_«»\"']", "", sin_tildes)).strip().lower()


def encabezados(lineas: list[str]) -> list[tuple[int, int, str]]:
    """(línea, nivel, título) de cada encabezado fuera de bloques de código."""
    salida, en_bloque = [], False
    for i, linea in enumerate(lineas):
        if CERCA.match(linea):
            en_bloque = not en_bloque
            continue
        m = None if en_bloque else ENCABEZADO.match(linea)
        if m:
            salida.append((i, len(m.group(1)), m.group(2)))
    return salida


def fin_de(lineas: list[str], lista: list[tuple[int, int, str]], k: int) -> int:
    _, nivel, _ = lista[k]
    for i, n, _ in lista[k + 1:]:
        if n <= nivel:
            return i
    return len(lineas)


def buscar(lista: list[tuple[int, int, str]], titulo: str) -> int:
    buscado = normal(titulo)
    exactos = [k for k, (_, _, t) in enumerate(lista) if normal(t) == buscado]
    if len(exactos) == 1:
        return exactos[0]
    if len(exactos) > 1:
        raise ErrorDeUso(f"«{titulo}» coincide con {len(exactos)} encabezados")
    al_inicio = [k for k, (_, _, t) in enumerate(lista) if normal(t).startswith(buscado)]
    if len(al_inicio) == 1:
        return al_inicio[0]
    parciales = [k for k, (_, _, t) in enumerate(lista) if buscado in normal(t)]
    if len(parciales) == 1:
        return parciales[0]
    if parciales:
        raise ErrorDeUso(f"«{titulo}» está en {len(parciales)} encabezados: " + "; ".join(lista[k][2] for k in parciales[:6]))
    raise ErrorDeUso(f"«{titulo}» no es un encabezado del documento")


def kb(n: int) -> str:
    return f"{n / 1024:.1f} KB" if n >= 1024 else f"{n} B"


def listar(lineas: list[str], lista: list[tuple[int, int, str]]) -> list[str]:
    salida = []
    for k, (i, nivel, titulo) in enumerate(lista):
        peso = len("\n".join(lineas[i:fin_de(lineas, lista, k)]).encode("utf-8"))
        salida.append(f"{'  ' * (nivel - 1)}{'#' * nivel} {titulo}  ({kb(peso)})")
    return salida


def secciones(texto: str, titulos: list[str]) -> list[str]:
    lineas = texto.replace("\r\n", "\n").split("\n")
    lista = encabezados(lineas)
    partes = []
    for titulo in titulos:
        k = buscar(lista, titulo)
        partes.append("\n".join(lineas[lista[k][0]:fin_de(lineas, lista, k)]).rstrip())
    return partes


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("archivo", type=Path)
    a.add_argument("titulos", nargs="*", help="encabezados de las secciones que se quieren")
    a.add_argument("--listar", action="store_true", help="mostrar los encabezados con el peso de cada sección")
    args = a.parse_args(argumentos)
    if not args.archivo.is_file():
        print(f"Error: no existe {args.archivo}", file=sys.stderr)
        return 2
    texto = args.archivo.read_text(encoding="utf-8-sig", errors="replace")
    lineas = texto.replace("\r\n", "\n").split("\n")
    if args.listar or not args.titulos:
        print("\n".join(listar(lineas, encabezados(lineas))))
        return 0
    try:
        partes = secciones(texto, args.titulos)
    except ErrorDeUso as error:
        print(f"Error: {error}. Encabezados del documento:", file=sys.stderr)
        print("\n".join(listar(lineas, encabezados(lineas))), file=sys.stderr)
        return 2
    print(f"<!-- {args.archivo.name}: {len(partes)} sección(es) de {kb(len(texto.encode('utf-8')))} -->")
    print("\n\n".join(partes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
