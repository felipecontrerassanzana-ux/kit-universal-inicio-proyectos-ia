"""Pruebas del generador de informes con documentos sintéticos."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import generar_pdf as gp  # noqa: E402

PNG_1X1 = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c6360000002000154a24f5d0000000049454e44ae426082")


def ejecutar(*argumentos: str) -> tuple[int, str]:
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        codigo = gp.main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasMarkdown(unittest.TestCase):
    def test_titulos_y_parrafos(self) -> None:
        h = gp.markdown_a_html("# Título\n\nUna línea\ny su continuación.\n\n## Sub\n")
        self.assertIn("<h1>Título</h1>", h)
        self.assertIn("<p>Una línea y su continuación.</p>", h)
        self.assertIn("<h2>Sub</h2>", h)

    def test_listas_ordenadas_y_no_ordenadas(self) -> None:
        h = gp.markdown_a_html("- uno\n- dos\n\n1. primero\n2. segundo\n")
        self.assertIn("<ul><li>uno</li><li>dos</li></ul>", h)
        self.assertIn("<ol><li>primero</li><li>segundo</li></ol>", h)

    def test_tabla(self) -> None:
        h = gp.markdown_a_html("| A | B |\n|---|---|\n| 1 | **2** |\n")
        self.assertIn("<th>A</th><th>B</th>", h)
        self.assertIn("<td>1</td><td><strong>2</strong></td>", h)

    def test_formato_en_linea_y_escape(self) -> None:
        h = gp.markdown_a_html("Texto *cursiva* y `<código>` con <script> y [enlace](https://ejemplo.org).\n")
        self.assertIn("<em>cursiva</em>", h)
        self.assertIn("<code>&lt;código&gt;</code>", h)
        self.assertIn("&lt;script&gt;", h)
        self.assertNotIn("<script>", h)
        self.assertIn('<a href="https://ejemplo.org">enlace</a>', h)


class PruebasPagina(unittest.TestCase):
    def test_numero_y_porcentaje_no_se_separan(self) -> None:
        h = gp.markdown_a_html("Cubre el 72 % de los casos.")
        self.assertIn("72 %", h)
        self.assertNotIn("72 %", h)

    def test_tarjeta_de_cifras_no_separa_el_porcentaje(self) -> None:
        import tema_visual as tv  # noqa: PLC0415
        self.assertIn("72 %", tv.sin_corte("72 %"))

    def test_color_valido_e_invalido(self) -> None:
        self.assertEqual(gp.validar_color("#1A2b3C"), "#1A2b3C")
        with self.assertRaises(gp.ErrorDeUso):
            gp.validar_color("rojo")

    def test_logo_incrustado(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            logo = Path(tmp) / "logo.png"
            logo.write_bytes(PNG_1X1)
            self.assertTrue(gp.logo_en_linea(logo).startswith("data:image/png;base64,"))
            otro = Path(tmp) / "logo.txt"
            otro.write_text("x", encoding="utf-8")
            with self.assertRaises(gp.ErrorDeUso):
                gp.logo_en_linea(otro)

    def test_firma_sin_cortes_y_escapada(self) -> None:
        h = gp.armar_html("<p>x</p>", "Informe", "#000000", None, [("Ana <Pérez>", "Gerencia")])
        self.assertIn("Ana &lt;Pérez&gt;", h)
        self.assertIn(".firmas { break-inside: avoid", h)
        self.assertNotIn("page-break-before: always", h)


class PruebasLinea(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)
        self.md = self.base / "informe.md"
        self.md.write_text("# Resumen\n\nTodo en orden.\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_genera_html_y_no_sobrescribe(self) -> None:
        salida = self.base / "informe.html"
        codigo, texto = ejecutar(str(self.md), "--html", str(salida), "--titulo", "Informe", "--firma", "Nombre|Cargo")
        self.assertEqual(codigo, 0, texto)
        self.assertIn("Nombre", salida.read_text(encoding="utf-8"))
        codigo, _ = ejecutar(str(self.md), "--html", str(salida), "--titulo", "Informe")
        self.assertEqual(codigo, 2)

    def test_errores_de_uso(self) -> None:
        self.assertEqual(ejecutar(str(self.base / "no.md"), "--html", str(self.base / "a.html"), "--titulo", "T")[0], 2)
        self.assertEqual(ejecutar(str(self.md), "--html", str(self.base / "b.html"), "--titulo", "T", "--color", "azul")[0], 2)
        self.assertEqual(ejecutar(str(self.md), "--html", str(self.base / "c.html"), "--titulo", "T", "--firma", "|Cargo")[0], 2)

    def test_pdf_con_navegador_real(self) -> None:
        if not gp.buscar_navegador(None):
            self.skipTest("No hay Chrome ni Edge en este equipo.")
        pdf = self.base / "informe.pdf"
        codigo, texto = ejecutar(str(self.md), "--html", str(self.base / "i.html"), "--pdf", str(pdf), "--titulo", "Informe")
        self.assertEqual(codigo, 0, texto)
        self.assertTrue(pdf.read_bytes().startswith(b"%PDF"))


    def test_pdf_con_rutas_relativas(self) -> None:
        if not gp.buscar_navegador(None):
            self.skipTest("No hay Chrome ni Edge en este equipo.")
        import os
        anterior = os.getcwd()
        os.chdir(self.base)
        try:
            codigo, texto = ejecutar("informe.md", "--html", "r.html", "--pdf", "r.pdf", "--titulo", "Informe")
        finally:
            os.chdir(anterior)
        self.assertEqual(codigo, 0, texto)
        self.assertTrue((self.base / "r.pdf").read_bytes().startswith(b"%PDF"))


if __name__ == "__main__":
    unittest.main()
