"""Selección del tramo activo por las secciones del índice, sin recorrer históricos."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote

SECCION = re.compile(r"^#{2,3}\s+.*?\]\((?:<([^>\n]+)>|([^\s)]+))\)")


def tramo_activo(indice: Path, texto: str) -> tuple[Path, str] | None:
    """Ignora enlaces del preámbulo; compara fechas o números de extremos.

    Sin dos identificadores comparables, conserva el orden reciente primero.
    Un tramo declarado pero inexistente se rechaza, para no escribir en el viejo.
    """
    secciones = []
    en_codigo = False
    for linea in texto.splitlines():
        if linea.lstrip().startswith(("```", "~~~")):
            en_codigo = not en_codigo
        m = None if en_codigo else SECCION.match(linea)
        if not m:
            continue
        ruta = unquote(m.group(1) or m.group(2))
        if re.match(r"^[a-z][a-z0-9+.-]*:|^/", ruta, re.I) or not ruta.endswith(".md"):
            continue
        destino = (indice.parent / ruta).resolve()
        if not destino.is_file():
            raise ValueError(f"{indice.name}: el tramo declarado {ruta} no existe")
        # Los nombres generados llevan fecha ISO o prefijo y número (MK-099, E10).
        numeros = tuple(int(n) for n in re.findall(r"\d+", destino.stem.split("_", 1)[0]))
        secciones.append((destino, linea, numeros))
    if not secciones:
        return None
    primero, ultimo = secciones[0], secciones[-1]
    elegido = ultimo if primero[2] and ultimo[2] and primero[2] < ultimo[2] else primero
    return elegido[0], elegido[1]
