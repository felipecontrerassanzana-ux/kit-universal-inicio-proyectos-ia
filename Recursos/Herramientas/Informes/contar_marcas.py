"""Cuenta por código las marcas «[a confirmar …]» de un informe.

Un informe en borrador lleva la marca «[a confirmar por quien firma]» pegada a cada
recomendación, compromiso o afirmación que nadie respaldó. Contarlas a ojo falla
(RK-177 c: se dijeron 26 y eran 27), así que este script las cuenta y dice en qué
línea está cada una. Con `--pdf` cuenta también las que quedaron en el PDF y si
dice «BORRADOR» (necesita PyMuPDF, requisito del kit; sin él sale con 2 y no da por buena una comprobación que no hizo).

Solo lee los archivos que se le pasan y no escribe nada. Código de salida: 0 si no
queda ninguna marca; 1 si queda alguna; 2 si un archivo no se puede leer.
Requiere Python 3.9 o posterior.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# La marca puede partirse entre dos líneas del Markdown o del PDF: \s+ acepta el salto.
MARCA = re.compile(r"\[\s*a\s+confirmar[^\]]*\]", re.IGNORECASE)
MARCA_EXACTA = re.compile(r"\[\s*a\s+confirmar\s+por\s+quien\s+firma\s*\]", re.IGNORECASE)


def marcas_con_linea(texto: str) -> list[tuple[int, str]]:
    """Cada marca con el número de línea (desde 1) donde empieza."""
    return [(texto.count("\n", 0, m.start()) + 1, " ".join(m.group(0).split()))
            for m in MARCA.finditer(texto)]


def texto_del_pdf(ruta: Path) -> str | None:
    try:
        import pymupdf  # noqa: PLC0415
    except ImportError:
        return None
    with pymupdf.open(ruta) as doc:
        return "\n".join(pagina.get_text() for pagina in doc)


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Cuenta las marcas «[a confirmar …]» de un informe.")
    parser.add_argument("markdown", help="Informe en Markdown.")
    parser.add_argument("--pdf", help="PDF generado: cuenta también sus marcas y si dice BORRADOR.")
    args = parser.parse_args(argv)

    try:
        texto = Path(args.markdown).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"ERROR: no se pudo leer {args.markdown}: {error}")
        return 2
    marcas = marcas_con_linea(texto)
    otras = [m for _, m in marcas if not MARCA_EXACTA.fullmatch(m)]
    print(f"MARCAS_EN_TEXTO: {len(marcas)}")
    for linea, marca in marcas:
        print(f"  línea {linea}: {marca}")
    if otras:
        print(f"nota: {len(otras)} no dicen «por quien firma»; cuentan igual y conviene unificarlas.")

    pendientes = len(marcas)
    if args.pdf:
        try:
            pdf = texto_del_pdf(Path(args.pdf))
        except Exception as error:  # noqa: BLE001 - PyMuPDF lanza varios tipos
            print(f"ERROR: no se pudo leer {args.pdf}: {error}")
            return 2
        if pdf is None:
            print("ERROR: falta PyMuPDF, requisito del kit, y sin él el PDF no se puede comprobar. "
                  "Instálalo con: python -m pip install pymupdf")
            return 2
        else:
            en_pdf = len(MARCA.findall(pdf))
            print(f"MARCAS_EN_PDF: {en_pdf}")
            print(f"BORRADOR_EN_PDF: {len(re.findall('BORRADOR', pdf))}")
            pendientes += en_pdf
    print("RESULTADO: SIN_MARCAS" if pendientes == 0 else f"RESULTADO: CON_MARCAS ({pendientes})")
    return 0 if pendientes == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
