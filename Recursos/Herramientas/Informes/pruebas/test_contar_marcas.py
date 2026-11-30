"""Pruebas del contador de marcas «[a confirmar …]»."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import contar_marcas as cm  # noqa: E402


def ejecutar(*argumentos: str) -> tuple[int, str]:
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        codigo = cm.main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasContarMarcas(unittest.TestCase):
    def escribir(self, carpeta: str, texto: str) -> str:
        ruta = Path(carpeta) / "informe.md"
        ruta.write_bytes(texto.encode("utf-8"))
        return str(ruta)

    def test_cuenta_cada_marca_con_su_linea(self) -> None:
        texto = ("# T\n\nRecomiendo A [a confirmar por quien firma].\n\n"
                 "Y B [a confirmar por quien firma] y C [a confirmar por quien firma].\n")
        self.assertEqual([(3, "[a confirmar por quien firma]"), (5, "[a confirmar por quien firma]"),
                          (5, "[a confirmar por quien firma]")], cm.marcas_con_linea(texto))

    def test_marca_partida_entre_lineas_cuenta_una_vez(self) -> None:
        texto = "Algo [a confirmar\npor quien firma] más."
        self.assertEqual(1, len(cm.marcas_con_linea(texto)))

    def test_texto_sin_marcas_sale_con_cero(self) -> None:
        with tempfile.TemporaryDirectory() as carpeta:
            codigo, salida = ejecutar(self.escribir(carpeta, "Todo confirmado. Se habla de la regla a confirmar.\n"))
        self.assertEqual(0, codigo)
        self.assertIn("MARCAS_EN_TEXTO: 0", salida)
        self.assertIn("RESULTADO: SIN_MARCAS", salida)

    def test_con_marcas_sale_con_uno_y_dice_cuantas(self) -> None:
        with tempfile.TemporaryDirectory() as carpeta:
            codigo, salida = ejecutar(self.escribir(carpeta, "A [a confirmar por quien firma].\nB [a confirmar por quien firma].\n"))
        self.assertEqual(1, codigo)
        self.assertIn("MARCAS_EN_TEXTO: 2", salida)
        self.assertIn("línea 2", salida)
        self.assertIn("CON_MARCAS (2)", salida)

    def test_variante_de_la_marca_se_cuenta_y_se_avisa(self) -> None:
        with tempfile.TemporaryDirectory() as carpeta:
            codigo, salida = ejecutar(self.escribir(carpeta, "A [a confirmar con el abogado].\n"))
        self.assertEqual(1, codigo)
        self.assertIn("no dicen «por quien firma»", salida)

    def test_archivo_inexistente_sale_con_dos(self) -> None:
        codigo, salida = ejecutar("no-existe-informe.md")
        self.assertEqual(2, codigo)
        self.assertIn("ERROR", salida)

    def test_pdf_ilegible_o_sin_pymupdf_sale_con_dos(self) -> None:
        with tempfile.TemporaryDirectory() as carpeta:
            md = self.escribir(carpeta, "Listo.\n")
            pdf = Path(carpeta) / "roto.pdf"
            pdf.write_bytes(b"no es un pdf")
            codigo, salida = ejecutar(md, "--pdf", str(pdf))
        # Con PyMuPDF, el PDF roto no se puede leer; sin él, la comprobación no se hizo: en los dos casos es 2.
        self.assertEqual(2, codigo)
        self.assertIn("ERROR", salida)


if __name__ == "__main__":
    unittest.main()
