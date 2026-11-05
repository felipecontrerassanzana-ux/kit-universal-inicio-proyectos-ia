"""Revisión automática de redacción de un documento antes de entregarlo.

Señala, sin modificar nada: palabras repetidas dentro de una misma oración,
oraciones largas, oraciones repetidas en el documento y frases del resumen
copiadas del cuerpo. Es una ayuda para la revisión del método de narrativa,
no la reemplaza: no juzga el sentido, el orden del relato ni el PDF final.

Lee archivos Markdown o de texto. No escribe nada.
Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

MAX_PALABRAS = 30
MIN_LETRAS = 4
LARGO_COPIA = 6

# Palabras frecuentes que no cuentan como repetición. En minúsculas y sin tildes.
COMUNES = set("""
a al algo ante antes asi aun bajo bien cada como con contra cual cuando de del desde donde dos durante e el ella ellas ellos en
entre era eran es esa esas ese eso esos esta estaba estado estan estar estas este esto estos fue fueron ha haber habia han hasta hay
la las le les lo los mas me mi mientras muy nada ni no nos o otra otras otro otros para pero poco por porque puede pueden que quien
se sea segun ser si sin sino sobre solo son su sus tambien tan tanto te tiene tienen todo todos tras tu un una uno unos y ya
cuya cuyo debe deben hacer hace hecho mismo misma otra sido siendo cosa vez veces asi aqui alli ahora entonces luego
""".split())


@dataclass
class Hallazgo:
    linea: int
    tipo: str
    detalle: str

    def texto(self) -> str:
        return f"línea {self.linea}: {self.tipo}: {self.detalle}"


def sin_tildes(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


def palabras(texto: str) -> list[str]:
    return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", texto)


def limpiar_markdown(linea: str) -> str:
    linea = re.sub(r"`[^`]*`", " ", linea)
    linea = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", linea)
    linea = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", linea)
    linea = re.sub(r"^\s*(#+|[-*+]|\d+[.)])\s+", "", linea)
    return linea.replace("**", "").replace("__", "").replace("*", "").replace(">", " ")


def bloques(texto: str) -> list[tuple[int, str, str]]:
    """Devuelve (línea inicial, sección, texto) de cada párrafo o elemento de lista.

    Omite bloques de código y tablas. La sección es el último título visto.
    """
    salida: list[tuple[int, str, str]] = []
    seccion = ""
    actual: list[str] = []
    inicio = 0
    en_codigo = False
    lineas = texto.splitlines()
    # Una cabecera YAML al inicio, entre dos líneas «---», no es texto del documento.
    if lineas and lineas[0].strip() == "---" and "---" in [l.strip() for l in lineas[1:]]:
        fin = 1 + [l.strip() for l in lineas[1:]].index("---")
        lineas = [""] * (fin + 1) + lineas[fin + 1:]

    def cerrar() -> None:
        nonlocal actual
        if actual:
            salida.append((inicio, seccion, " ".join(actual)))
        actual = []

    for numero, cruda in enumerate(lineas, start=1):
        if cruda.strip().startswith("```"):
            cerrar()
            en_codigo = not en_codigo
            continue
        if en_codigo:
            continue
        if not cruda.strip() or cruda.lstrip().startswith("|"):
            cerrar()
            continue
        if re.match(r"^\s*#+\s", cruda):
            cerrar()
            seccion = limpiar_markdown(cruda).strip()
            continue
        if re.match(r"^\s*([-*+]|\d+[.)])\s+", cruda):
            cerrar()
        if not actual:
            inicio = numero
        actual.append(limpiar_markdown(cruda).strip())
    cerrar()
    return salida


def oraciones(bloque: str) -> list[str]:
    partes = re.split(r"(?<=[.!?…])\s+(?=[«\"(¿¡]?[A-ZÁÉÍÓÚÑ0-9])", bloque)
    return [p.strip() for p in partes if palabras(p)]


def revisar(texto: str, max_palabras: int = MAX_PALABRAS, min_letras: int = MIN_LETRAS,
            largo_copia: int = LARGO_COPIA) -> list[Hallazgo]:
    hallazgos: list[Hallazgo] = []
    vistas: dict[str, int] = {}
    resumen: list[tuple[int, list[str], str]] = []
    cuerpo: list[tuple[int, list[str]]] = []

    for linea, seccion, bloque in bloques(texto):
        es_resumen = "resumen" in sin_tildes(seccion).lower()
        for oracion in oraciones(bloque):
            lista = palabras(oracion)
            normal = [sin_tildes(p).lower() for p in lista]

            conteo: dict[str, int] = {}
            for p in normal:
                if len(p) >= min_letras and p not in COMUNES:
                    conteo[p] = conteo.get(p, 0) + 1
            repetidas = sorted(p for p, n in conteo.items() if n > 1)
            if repetidas:
                hallazgos.append(Hallazgo(linea, "palabra repetida", f"«{', '.join(repetidas)}» en: {oracion}"))

            if len(lista) > max_palabras:
                hallazgos.append(Hallazgo(linea, "oración larga", f"{len(lista)} palabras: {oracion[:90]}…"))

            if len(normal) >= largo_copia:
                clave = " ".join(normal)
                if clave in vistas:
                    hallazgos.append(Hallazgo(linea, "oración repetida", f"igual a la de la línea {vistas[clave]}: {oracion}"))
                else:
                    vistas[clave] = linea

            if es_resumen:
                resumen.append((linea, normal, oracion))
            else:
                cuerpo.append((linea, normal))

    def tramos(seq: list[str]) -> set[str]:
        return {" ".join(seq[i:i + largo_copia]) for i in range(len(seq) - largo_copia + 1)}

    tramos_cuerpo: dict[str, int] = {}
    for linea, normal in cuerpo:
        for tramo in tramos(normal):
            tramos_cuerpo.setdefault(tramo, linea)
    for linea, normal, oracion in resumen:
        comunes = [tramos_cuerpo[t] for t in tramos(normal) if t in tramos_cuerpo]
        if comunes:
            hallazgos.append(Hallazgo(linea, "resumen copiado", f"repite {largo_copia} o más palabras seguidas de la línea {min(comunes)}: {oracion}"))

    return sorted(hallazgos, key=lambda h: (h.linea, h.tipo))


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            # Con la salida redirigida, Windows usa la página de códigos local y daña los acentos.
            if not flujo.isatty() and (flujo.encoding or "").lower().replace("-", "") != "utf8":
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description="Revisión automática de redacción antes de entregar un documento.")
    parser.add_argument("archivos", nargs="+", help="Archivos Markdown o de texto.")
    parser.add_argument("--max-palabras", type=int, default=MAX_PALABRAS, help=f"Largo máximo de una oración. Por defecto {MAX_PALABRAS}.")
    parser.add_argument("--min-letras", type=int, default=MIN_LETRAS, help=f"Largo mínimo de una palabra para contar repeticiones. Por defecto {MIN_LETRAS}.")
    args = parser.parse_args(argv)

    total = 0
    for nombre in args.archivos:
        ruta = Path(nombre)
        if not ruta.is_file():
            print(f"Error: no existe {ruta}", file=sys.stderr)
            return 2
        hallazgos = revisar(ruta.read_text(encoding="utf-8-sig"), args.max_palabras, args.min_letras)
        print(f"{ruta}: {len(hallazgos)} hallazgos")
        for h in hallazgos:
            print("  " + h.texto())
        total += len(hallazgos)
    print("Ayuda automática: no revisa el sentido, el orden del relato, las fechas ni el PDF. Una repetición puede ser énfasis deliberado.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
