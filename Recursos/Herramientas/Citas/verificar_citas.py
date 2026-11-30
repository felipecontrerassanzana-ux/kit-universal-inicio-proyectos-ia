"""Verifica que las citas de una investigación aparezcan en las fuentes que se descargaron a archivos.

Uso:
    python verificar_citas.py citas.json [--fuentes CARPETA]

`citas.json` es una lista de entradas (o un objeto con la lista en "entradas"). Cada entrada lleva `pregunta`, `afirmacion`,
`fuente` (el archivo de texto donde se guardó la página), `cita`, `fecha` y `confianza` (alta, media o baja); `direccion` es
opcional. Las rutas de `fuente` son relativas a la carpeta de `citas.json`, o a `--fuentes` si se indica.

De cada `cita` se comprueban las frases entre comillas (" \u201c \u201d \u00ab \u00bb \u201e); si no tiene comillas, la cita entera. Cada frase debe
aparecer en el archivo de la fuente, sin distinguir mayúsculas y normalizando espacios, comillas, guiones y tildes compuestas.
No lee la red ni modifica nada. Dice que el texto está donde se afirma, no que la fuente tenga razón.

Sale con 0 si todas las entradas quedan verificadas, 1 si alguna no, y 2 si `citas.json` no se puede leer.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

CAMPOS = ("pregunta", "afirmacion", "fuente", "cita", "fecha", "confianza")
CONFIANZAS = ("alta", "media", "baja")
FRASE_CORTA = 15  # una frase de menos caracteres coincide casi por azar: se avisa

VERIFICADA = "VERIFICADA"
FRASE_AUSENTE = "FRASE_AUSENTE"
FUENTE_SIN_LEER = "FUENTE_SIN_LEER"
INCOMPLETA = "INCOMPLETA"

_COMILLAS = str.maketrans({c: '"' for c in "\u201c\u201d\u201e\u201f\u00ab\u00bb\u2033"} | {c: "'" for c in "\u2018\u2019\u201a\u201b\u2032"})
_GUIONES = str.maketrans({c: "-" for c in "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"})
_INVISIBLES = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"))


class ErrorDeUso(Exception):
    pass


@dataclass
class Resultado:
    indice: int
    afirmacion: str
    estado: str
    detalle: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)


def normalizar(texto: str) -> str:
    """Texto comparable: NFKC, sin invisibles ni comillas, guiones unificados, minúsculas y espacios simples."""
    texto = unicodedata.normalize("NFKC", texto).translate(_INVISIBLES).translate(_COMILLAS).translate(_GUIONES)
    return re.sub(r"\s+", " ", texto.replace('"', "").replace("'", "").casefold()).strip()


def frases_de(cita: str) -> list[str]:
    """Las frases entre comillas de la cita; si no hay ninguna, la cita entera."""
    unificada = cita.translate(_COMILLAS)
    entre = [f.strip() for f in re.findall(r'"([^"]+)"', unificada) if f.strip()]
    return entre or ([cita.strip()] if cita.strip() else [])


def _texto_de(ruta: Path) -> str | None:
    try:
        return ruta.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def verificar(entradas: list[object], base: Path) -> list[Resultado]:
    resultados: list[Resultado] = []
    leidas: dict[Path, str | None] = {}
    for i, entrada in enumerate(entradas, 1):
        if not isinstance(entrada, dict):
            resultados.append(Resultado(i, "(entrada que no es un objeto)", INCOMPLETA, ["la entrada no es un objeto JSON"]))
            continue
        afirmacion = str(entrada.get("afirmacion") or "(sin afirmación)")
        faltan = [c for c in CAMPOS if not str(entrada.get(c) or "").strip()]
        problemas = [f"falta el campo \u00ab{c}\u00bb" for c in faltan]
        confianza = str(entrada.get("confianza") or "").strip().lower()
        if confianza and confianza not in CONFIANZAS:
            problemas.append(f"\u00abconfianza\u00bb debe ser alta, media o baja, no \u00ab{entrada.get('confianza')}\u00bb")
        if problemas:
            resultados.append(Resultado(i, afirmacion, INCOMPLETA, problemas))
            continue
        ruta = (base / str(entrada["fuente"])).resolve()
        if ruta not in leidas:
            leidas[ruta] = _texto_de(ruta)
        fuente = leidas[ruta]
        if not fuente or not fuente.strip():
            motivo = "no existe o no se puede leer" if fuente is None else "está vacía"
            resultados.append(Resultado(i, afirmacion, FUENTE_SIN_LEER, [f"la fuente {entrada['fuente']} {motivo}"]))
            continue
        pajar = normalizar(fuente)
        frases = frases_de(str(entrada["cita"]))
        ausentes = [f for f in frases if normalizar(f) not in pajar]
        avisos = [f"frase corta, coincide casi por azar: \u00ab{f}\u00bb" for f in frases if len(normalizar(f)) < FRASE_CORTA and f not in ausentes]
        if ausentes:
            resultados.append(Resultado(i, afirmacion, FRASE_AUSENTE, [f"no aparece en la fuente: \u00ab{f}\u00bb" for f in ausentes], avisos))
        else:
            resultados.append(Resultado(i, afirmacion, VERIFICADA, [], avisos))
    return resultados


def leer_entradas(archivo: Path) -> list[object]:
    try:
        datos = json.loads(archivo.read_text(encoding="utf-8-sig"))
    except OSError as error:
        raise ErrorDeUso(f"no se pudo leer {archivo}: {error}") from error
    except json.JSONDecodeError as error:
        raise ErrorDeUso(f"{archivo} no es JSON válido: {error}") from error
    if isinstance(datos, dict):
        datos = datos.get("entradas")
    if not isinstance(datos, list) or not datos:
        raise ErrorDeUso(f"{archivo} debe ser una lista de entradas, o un objeto con la lista en \u00abentradas\u00bb, y no puede estar vacío")
    return datos


def informe(resultados: list[Resultado]) -> str:
    lineas: list[str] = []
    for r in resultados:
        lineas.append(f"{r.estado:<16} #{r.indice}: {r.afirmacion}")
        lineas.extend(f"    - {d}" for d in r.detalle)
        lineas.extend(f"    ! {a}" for a in r.avisos)
    buenas = sum(r.estado == VERIFICADA for r in resultados)
    lineas.append("")
    lineas.append(f"{buenas} de {len(resultados)} entradas verificadas.")
    por_estado = {e: sum(r.estado == e for r in resultados) for e in (FRASE_AUSENTE, FUENTE_SIN_LEER, INCOMPLETA)}
    resto = ", ".join(f"{n} {e}" for e, n in por_estado.items() if n)
    if resto:
        lineas.append(f"No verificadas: {resto}. Se corrigen o pasan a \u00abno confirmado\u00bb; no se entregan como evidencia.")
    return "\n".join(lineas)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("citas", help="archivo JSON con las entradas")
    ap.add_argument("--fuentes", default="", help="carpeta contra la que se resuelven las rutas de `fuente` (por omisión, la del archivo de citas)")
    args = ap.parse_args(argv)
    archivo = Path(args.citas).resolve()

    def escribir(texto: str) -> None:
        sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
        sys.stdout.flush()

    try:
        entradas = leer_entradas(archivo)
    except ErrorDeUso as error:
        escribir(f"error: {error}")
        return 2
    base = Path(args.fuentes).resolve() if args.fuentes else archivo.parent
    resultados = verificar(entradas, base)
    escribir(informe(resultados))
    return 0 if all(r.estado == VERIFICADA for r in resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
