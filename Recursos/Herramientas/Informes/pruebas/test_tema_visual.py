"""Pruebas del tema visual del generador de informes, con documentos sintéticos."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import generar_pdf as gp  # noqa: E402
import tema_visual as tv  # noqa: E402

PNG_1X1 = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010802000000"
    "907753de0000000c49444154789c63f8cfc0000003010100c9fe92ef0000000049454e44ae426082")


def convertir(texto: str, base: Path | None = None) -> str:
    return tv.convertir(texto, base or Path.cwd(), "#0077b6", gp.markdown_a_html)[1]


def ejecutar(*argumentos: str) -> tuple[int, str]:
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        codigo = gp.main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasColor(unittest.TestCase):
    def test_mezcla_con_blanco_y_negro(self) -> None:
        self.assertEqual(tv.mezclar("#102030", "#ffffff", 1), "#ffffff")
        self.assertEqual(tv.mezclar("#102030", "#000000", 0), "#102030")
        self.assertEqual(tv.mezclar("#ff0000", "#000000", 0.5), "#800000")

    def test_la_paleta_sale_solo_del_color_pasado(self) -> None:
        a, b = tv.paleta("#aa0000"), tv.paleta("#00aa00")
        self.assertNotEqual(a["base"], b["base"])
        self.assertTrue(all(len(v) == 7 for v in a.values()))


class PruebasBloques(unittest.TestCase):
    def test_caja_con_markdown_adentro(self) -> None:
        h = convertir("::: propongo\n**Lo que propongo:**\n\n- uno\n- dos\n:::\n")
        self.assertIn('<div class="callout propongo">', h)
        self.assertIn("<strong>Lo que propongo:</strong>", h)
        self.assertIn("<ul><li>uno</li><li>dos</li></ul>", h)

    def test_cifras(self) -> None:
        h = convertir("::: cifras\n- 113 | productos\n- 7 | textos\n:::\n")
        self.assertEqual(h.count('class="kpi"'), 2)
        self.assertIn("<b>113</b><span>productos</span>", h)

    def test_pasos_conservan_el_formato_en_linea(self) -> None:
        h = convertir("::: pasos\n1. Primero con **fuerza**.\n2. Segundo.\n:::\n")
        self.assertIn('<span class="n">2</span>', h)
        self.assertIn("<strong>fuerza</strong>", h)
        self.assertNotIn("<p>", h.split('class="pasos"')[1])

    def test_barras_una_serie_y_varias(self) -> None:
        una = convertir("::: barras\ntitulo: T\nunidad: meses\nA | 12\nB | 6\n:::\n")
        self.assertIn("<svg", una)
        self.assertIn("12 meses", una)
        self.assertIn("<figcaption", una)
        dos = convertir("::: barras\nseries: X, Y\nA | 10 | 5\n:::\n")
        self.assertEqual(dos.count("<rect"), 2 + 2)  # dos barras y dos marcas de leyenda

    def test_dinero_con_signo_y_punto_de_miles(self) -> None:  # RK-178
        h = convertir("::: barras\nunidad: pesos\nEnvío | 6613\nOtro | 1234567\n:::\n")
        self.assertIn("$6.613", h)
        self.assertIn("$1.234.567", h)
        self.assertNotIn("pesos", h)
        self.assertNotIn("6613", h)
        self.assertIn("$6.613", convertir("::: barras\nunidad: $\nA | 6.613\n:::\n"))  # también se lee con punto de miles

    def test_formato_de_valores(self) -> None:
        self.assertEqual(tv.formato_valor(1234.5), "1.234,5")
        self.assertEqual(tv.formato_valor(12, "meses"), "12 meses")
        self.assertEqual(tv.formato_valor(3500000, "CLP"), "$3.500.000")
        self.assertEqual(tv.formato_valor(0.5), "0,5")
        self.assertEqual(tv.formato_valor(1e9), "1.000.000.000")
        self.assertEqual(tv._numero("1.234.567,5", "x"), 1234567.5)
        self.assertEqual(tv._numero("3.5", "x"), 3.5)

    def test_las_barras_escalan_con_el_maximo_indicado(self) -> None:
        h = convertir("::: barras\nmaximo: 100\nA | 50\n:::\n")
        self.assertIn('width="225.0"', h)  # (560 - 110) * 50 / 100

    def test_flujo_y_relacion(self) -> None:
        f = convertir("::: flujo\nUno | a\nDos | b\nTres\n:::\n")
        self.assertEqual(f.count("<path"), 2)
        r = convertir("::: relacion\norigen: Cliente | datos\ncentro: Tienda | pedidos\nHosting | por decidir\nCorreo\n:::\n")
        self.assertIn("Cliente", r)
        self.assertEqual(r.count('stroke-dasharray="4 3"'), 2)

    def test_el_contenido_se_escapa(self) -> None:
        h = convertir("::: barras\ntitulo: <script>x</script>\nA<b> | 3\n:::\n::: cifras\n- <i>1</i> | y\n:::\n")
        self.assertNotIn("<script>", h)
        self.assertNotIn("<i>", h)

    def test_pantallas_incrustan_imagenes_de_la_carpeta(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            (base / "a.png").write_bytes(PNG_1X1)
            h = convertir("::: pantallas\na.png | Inicio | Descripción\n:::\n", base)
            self.assertIn('src="data:image/', h)
            self.assertIn("<strong>Inicio</strong>", h)

    def test_imagen_danada_con_pillow_da_un_error_claro_y_no_un_oserror(self) -> None:
        try:
            import PIL  # noqa: F401, PLC0415
        except ImportError:
            self.skipTest("sin Pillow la imagen se incrusta tal cual y no se lee")
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "rota.png").write_bytes(PNG_1X1[:40])
            with self.assertRaisesRegex(tv.ErrorTema, "No se pudo leer la imagen rota.png"):
                convertir("::: pantallas\nrota.png | Inicio\n:::\n", Path(d))

    def test_pantallas_con_columnas(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.png").write_bytes(PNG_1X1)
            h = convertir("::: pantallas\ncolumnas: 2\na.png | Inicio | Descripción\n:::\n", Path(d))
            self.assertIn("repeat(2, 1fr)", h)
            self.assertEqual(h.count("<figure"), 1)  # la línea «columnas:» no es una imagen
            self.assertIn("repeat(3, 1fr)", convertir("::: pantallas\na.png | Inicio\n:::\n", Path(d)))
            with self.assertRaises(tv.ErrorTema):
                convertir("::: pantallas\ncolumnas: 9\na.png | X\n:::\n", Path(d))

    def test_logo_en_circulo_solo_si_se_pide(self) -> None:
        normal = tv.css("#0077b6", "T")
        circulo = tv.css("#0077b6", "T", "circulo")
        self.assertNotIn("border-radius: 50%; mix-blend-mode: normal", normal)
        self.assertIn("border-radius: 50%; mix-blend-mode: normal", circulo)
        h = gp.armar_html("<p>x</p>", "T", "#0077b6", "data:image/png;base64,AA", [], {"marca": ["M"]}, True, "circulo")
        self.assertIn("object-fit: cover", h)

    def test_pantallas_no_leen_fuera_de_la_carpeta(self) -> None:
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as fuera:
            (Path(fuera) / "b.png").write_bytes(PNG_1X1)
            ruta = (Path(fuera) / "b.png").as_posix()
            with self.assertRaises(tv.ErrorTema):
                convertir(f"::: pantallas\n{ruta} | Fuera\n:::\n", Path(d))
            with self.assertRaises(tv.ErrorTema):
                convertir("::: pantallas\n../b.png | Fuera\n:::\n", Path(d))

    def test_errores_de_forma(self) -> None:
        for texto in ("::: inventado\nx\n:::\n", "::: hecho\nsin cierre\n", ":::\nsuelto\n", "::: barras\nA | no\n:::\n",
                      "::: barras\nA | 1\nB | 1 | 2\n:::\n", "::: flujo\nSolo uno\n:::\n", "::: relacion\nHosting\n:::\n",
                      "::: barras\nseries: A, B\nX | 1\n:::\n"):
            with self.subTest(texto=texto), self.assertRaises(tv.ErrorTema):
                convertir(texto)


class PruebasPosproceso(unittest.TestCase):
    def test_numeros_de_seccion_y_de_anexo(self) -> None:
        h = convertir("## 3. Garantía\n\ntexto\n\n## Anexo B. Precios\n\ntexto\n\n## Sin número\n")
        self.assertIn('<h2><span class="num">3</span>Garantía</h2>', h)
        self.assertIn('<h2><span class="num">B</span>Precios</h2>', h)
        self.assertIn("<h2>Sin número</h2>", h)

    def test_columnas_de_recomendacion_y_respuesta(self) -> None:
        h = convertir("| N.º | Tema | Recomendación | Respuesta |\n|---|---|---|---|\n| 1 | A | Hacer X | |\n| 2 | B | Sin recomendación | |\n")
        self.assertIn('<td class="rec">Hacer X</td>', h)
        self.assertIn('<td class="sinrec">Sin recomendación</td>', h)
        self.assertEqual(h.count('<td class="resp">'), 2)

    def test_una_tabla_comun_no_se_toca(self) -> None:
        h = convertir("| A | B |\n|---|---|\n| 1 | 2 |\n")
        self.assertNotIn("class=", h)


class PruebasPortada(unittest.TestCase):
    def test_se_lee_y_se_quita_del_cuerpo(self) -> None:
        meta, cuerpo = tv.separar_portada("---\nmarca: M\nclave: 12 | meses\nclave: 3 | etapas\npara: P\n---\n## Uno\n")
        self.assertEqual(meta["clave"], ["12 | meses", "3 | etapas"])
        self.assertNotIn("marca", cuerpo)
        h = tv.portada_html(meta, "Título", None)
        self.assertIn("<h1>Título</h1>", h)
        self.assertEqual(h.count("<b>12</b>") + h.count("<b>3</b>"), 2)

    def test_sin_bloque_inicial_no_hay_portada(self) -> None:
        meta, cuerpo = tv.separar_portada("## Uno\n\ntexto\n")
        self.assertIsNone(meta)
        self.assertTrue(cuerpo.startswith("## Uno"))

    def test_clave_desconocida_es_error(self) -> None:
        with self.assertRaises(tv.ErrorTema):
            tv.separar_portada("---\ninventada: x\n---\ntexto\n")


class PruebasLinea(unittest.TestCase):
    def informe(self, d: str, md: str) -> Path:
        ruta = Path(d) / "informe.md"
        ruta.write_text(md, encoding="utf-8")
        return ruta

    def test_tema_visual_arma_portada_pie_y_color(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            origen = self.informe(d, "---\nmarca: M\n---\n## 1. Uno\n\ntexto\n")
            html_ruta = Path(d) / "salida.html"
            (Path(d) / "logo.png").write_bytes(PNG_1X1)
            codigo, salida = ejecutar(str(origen), "--html", str(html_ruta), "--titulo", 'Mi "informe"', "--tema", "visual",
                                      "--color", "#aa3300", "--logo", str(Path(d) / "logo.png"), "--firma", "Ana|Cargo")
            self.assertEqual(codigo, 0, salida)
            h = html_ruta.read_text(encoding="utf-8")
            self.assertIn('class="portada"', h)
            self.assertIn("#aa3300", h)
            self.assertIn('class="logo"', h)
            self.assertIn('content: "Mi \\"informe\\" · "', h)
            self.assertIn('<h2><span class="num">1</span>Uno</h2>', h)
            self.assertIn("Ana", h)

    def test_sin_portada_el_visual_deja_un_encabezado(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            html_ruta = Path(d) / "s.html"
            codigo, _ = ejecutar(str(self.informe(d, "## Uno\n\ntexto\n")), "--html", str(html_ruta), "--titulo", "T", "--tema", "visual")
            self.assertEqual(codigo, 0)
            self.assertNotIn('class="portada"', html_ruta.read_text(encoding="utf-8"))
            self.assertIn("<header>", html_ruta.read_text(encoding="utf-8"))

    def test_el_tema_sobrio_sigue_igual_y_rechaza_bloques(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            html_ruta = Path(d) / "s.html"
            codigo, _ = ejecutar(str(self.informe(d, "## Uno\n\ntexto\n")), "--html", str(html_ruta), "--titulo", "T")
            self.assertEqual(codigo, 0)
            self.assertIn("#333333", html_ruta.read_text(encoding="utf-8"))
            self.assertNotIn("callout", html_ruta.read_text(encoding="utf-8"))
            codigo, salida = ejecutar(str(self.informe(d, "::: hecho\nx\n:::\n")), "--html", str(Path(d) / "o.html"), "--titulo", "T")
            self.assertEqual(codigo, 2)
            self.assertIn("--tema visual", salida)

    def test_un_error_del_tema_sale_con_codigo_2(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            codigo, salida = ejecutar(str(self.informe(d, "::: nada\nx\n:::\n")), "--html", str(Path(d) / "o.html"), "--titulo", "T", "--tema", "visual")
            self.assertEqual(codigo, 2)
            self.assertIn("desconocido", salida)

    def test_paginas_png_necesita_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            codigo, salida = ejecutar(str(self.informe(d, "## Uno\n")), "--html", str(Path(d) / "o.html"), "--titulo", "T", "--paginas-png", str(Path(d) / "p"))
            self.assertEqual(codigo, 2)
            self.assertIn("--pdf", salida)

    @unittest.skipUnless(gp.buscar_navegador(None), "no hay Chrome ni Edge")
    def test_impresion_real_del_tema_visual(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            md = ("---\nmarca: M\nclave: 1 | uno\n---\n## 1. Uno\n\n::: cifras\n- 1 | a\n:::\n\n::: barras\nA | 3\nB | 5\n:::\n")
            pdf = Path(d) / "s.pdf"
            codigo, salida = ejecutar(str(self.informe(d, md)), "--html", str(Path(d) / "s.html"), "--pdf", str(pdf), "--titulo", "T", "--tema", "visual")
            self.assertEqual(codigo, 0, salida)
            self.assertTrue(pdf.read_bytes().startswith(b"%PDF"))


if __name__ == "__main__":
    unittest.main()
