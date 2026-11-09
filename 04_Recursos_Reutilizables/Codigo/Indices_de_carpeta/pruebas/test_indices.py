"""Pruebas de los índices de carpeta con carpetas sintéticas."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import indices as ix  # noqa: E402

HERRAMIENTA = Path(__file__).resolve().parent.parent / "indices.py"


class Base(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.raiz = Path(d.name)

    def archivo(self, ruta: str, texto: str = "x") -> Path:
        p = self.raiz / ruta
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(texto.encode("utf-8"))
        return p

    def indice(self, carpeta: str, texto: str) -> Path:
        return self.archivo(f"{carpeta}/INDICE.md" if carpeta else "INDICE.md", texto)

    def difs(self, tipo: str | None = None) -> list[str]:
        informe = ix.comprobar(self.raiz)
        return sorted(d.detalle or d.indice for d in informe.diferencias if tipo is None or d.tipo == tipo)


class Menciones(Base):
    def test_enlace_codigo_y_nombre_suelto_cubren(self):
        for n in ("a.md", "b.json", "c.png"):
            self.archivo(f"docs/{n}")
        self.indice("docs", "# Índice\n\n| [A](a.md) | `b.json` | la captura c.png |\n")
        self.assertEqual(self.difs(), [])

    def test_enlace_con_espacios_entre_angulos_y_codificado(self):
        self.archivo("docs/Informe final (borrador).pdf")
        self.archivo("docs/otro informe.pdf")
        self.indice("docs", "[uno](<Informe final (borrador).pdf>) y [dos](otro%20informe.pdf#p2)\n")
        self.assertEqual(self.difs(), [])

    def test_sin_fila_nombra_archivos_y_carpetas(self):
        self.archivo("docs/a.md")
        self.archivo("docs/nuevo.md")
        self.archivo("docs/sub/x.txt")
        self.indice("docs", "[A](a.md)\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["nuevo.md", "sub/"])

    def test_un_enlace_dentro_de_una_subcarpeta_la_cubre(self):
        self.archivo("docs/informes/01/primero.pdf")
        self.indice("docs", "[Primero](informes/01/primero.pdf)\n")
        self.assertEqual(self.difs(), [])

    def test_nombre_de_carpeta_entre_comillas_con_barra(self):
        self.archivo("docs/fuente/a.html")
        self.indice("docs", "La subcarpeta `fuente/` guarda lo editable.\n")
        self.assertEqual(self.difs(), [])

    def test_mayusculas_no_importan(self):
        self.archivo("docs/Datos.CSV")
        self.indice("docs", "`datos.csv`\n")
        self.assertEqual(self.difs(), [])

    def test_ignora_ocultos_cache_y_su_archivo_de_huellas(self):
        self.archivo("docs/.oculto")
        self.archivo("docs/__pycache__/m.pyc")
        self.archivo("docs/INDICE.huellas.json", '{"archivos": {}}')
        self.indice("docs", "vacío\n")
        self.assertEqual(self.difs(), [])

    def test_comentario_ignorar(self):
        self.archivo("docs/a.tmp")
        self.archivo("docs/b.log")
        self.indice("docs", "<!-- indices: ignorar *.tmp *.log -->\n")
        self.assertEqual(self.difs(), [])

    def test_opcion_ignorar(self):
        self.archivo("docs/a.tmp")
        self.indice("docs", "nada\n")
        self.assertEqual([d.tipo for d in ix.comprobar(self.raiz, extra=["*.tmp"]).diferencias], [])


class Patrones(Base):
    def test_asterisco(self):
        for n in ("CONTROL_1.json", "CONTROL_22.json", "OTRO.json"):
            self.archivo(f"e/{n}")
        self.indice("e", "| `CONTROL_*.json` | controles |\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["OTRO.json"])

    def test_asterisco_en_medio(self):
        for n in ("v0.16-inicio-1440.png", "v0.16-ficha-agotado-1440.png", "v0.16-inicio-390.png"):
            self.archivo(f"e/{n}")
        self.indice("e", "`v0.16-*-1440.png`\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["v0.16-inicio-390.png"])

    def test_marcadores_entre_llaves_no_cruzan_punto_ni_guion_bajo(self):
        for n in ("inicio-1440.png", "familia-monitor-390.png", "v0.14-inicio-1440.png", "MAPA_1_D-029.png"):
            self.archivo(f"e/{n}")
        self.indice("e", "Nombres: `{vista}-{ancho}.png`.\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["MAPA_1_D-029.png", "v0.14-inicio-1440.png"])

    def test_rango_numerico(self):
        for i in range(1, 6):
            self.archivo(f"e/MAPA_FAMILIA_{i}_v0.4.png")
        self.archivo("e/MAPA_FAMILIA_x_v0.4.png")
        self.indice("e", "MAPA_FAMILIA_1…5_v0.4.png y MAPA_FAMILIA_1...5_v0.4.png\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["MAPA_FAMILIA_x_v0.4.png"])

    def test_prefijo_sin_extension(self):
        self.archivo("h/PAUSA_D-026_2026-10-06/a.md")
        self.archivo("h/ESTRUCTURA_v0.1_2026-10-06.md")
        self.archivo("h/ESTRUCTURA_v0.2_2026-10-06.md")
        self.indice("h", "`PAUSA_D-026`, `ESTRUCTURA_v0.1` y `v0.2`\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["ESTRUCTURA_v0.2_2026-10-06.md"])

    def test_prefijo_exige_separador(self):
        self.archivo("h/PAUSA_D-0261.md")
        self.indice("h", "`PAUSA_D-026`\n")
        self.assertEqual(self.difs(ix.SIN_FILA), ["PAUSA_D-0261.md"])


class Huerfanas(Base):
    def test_enlace_a_lo_que_no_existe(self):
        self.archivo("docs/a.md")
        self.indice("docs", "[A](a.md) [B](borrado.md) [C](../otra/carpeta.md) [web](https://x.cl/y.md) [ancla](#arriba)\n")
        self.assertEqual(self.difs(ix.HUERFANA), ["../otra/carpeta.md", "borrado.md"])

    def test_enlace_dentro_de_un_bloque_de_codigo_no_cuenta(self):
        self.indice("docs", "```\n[x](no-existe.md)\n```\n")
        self.assertEqual(self.difs(), [])

    def test_enlace_de_referencia(self):
        self.indice("docs", "[a][1]\n\n[1]: falta.md\n")
        self.assertEqual(self.difs(ix.HUERFANA), ["falta.md"])


class Vacias(Base):
    def test_carpeta_vacia_dentro_de_lo_indexado_sale_una_vez(self):
        (self.raiz / "docs/vieja").mkdir(parents=True)
        (self.raiz / "docs/b/vacia").mkdir(parents=True)
        self.archivo("docs/b/x.md")
        self.indice("docs", "`b/`\n")
        informe = ix.comprobar(self.raiz)
        self.assertEqual(sorted((d.tipo, d.indice) for d in informe.diferencias),
                         [(ix.CARPETA_VACIA, "docs/b/vacia/"), (ix.CARPETA_VACIA, "docs/vieja/")])

    def test_fuera_de_lo_indexado_no_se_mira(self):
        (self.raiz / "logs").mkdir()
        self.indice("docs", "nada\n")
        self.assertEqual(self.difs(), [])


class Sellos(Base):
    def preparar(self):
        self.archivo("d/a.md", "uno")
        self.archivo("d/b.md", "dos")
        self.archivo("d/CONTROL_1.json", "{}")
        self.indice("d", "[A](a.md) `b.md` `CONTROL_*.json`\n")

    def test_sin_huellas_no_hay_vencidas(self):
        self.preparar()
        self.archivo("d/a.md", "cambiado")
        self.assertEqual(self.difs(), [])

    def test_sellar_y_vencer(self):
        self.preparar()
        lineas = ix.sellar(self.raiz / "d", [], False)
        datos = json.loads((self.raiz / "d/INDICE.huellas.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(datos["archivos"]), ["a.md", "b.md"])
        self.assertIn("patrón", lineas[1])
        self.assertEqual(self.difs(), [])
        self.archivo("d/a.md", "cambiado")
        self.archivo("d/CONTROL_1.json", '{"x": 1}')
        self.assertEqual(self.difs(ix.VENCIDA), ["a.md"])

    def test_sellar_un_archivo_conserva_los_demas(self):
        self.preparar()
        ix.sellar(self.raiz / "d", [], False)
        self.archivo("d/a.md", "cambiado")
        self.archivo("d/b.md", "cambiado")
        ix.sellar(self.raiz / "d", ["a.md"], False)
        self.assertEqual(self.difs(ix.VENCIDA), ["b.md"])

    def test_archivo_nombrado_sin_sello(self):
        self.preparar()
        ix.sellar(self.raiz / "d", [], False)
        self.archivo("d/c.md")
        self.indice("d", "[A](a.md) `b.md` `c.md` `CONTROL_*.json`\n")
        self.assertEqual(self.difs(ix.VENCIDA), ["c.md (sin sello)"])

    def test_no_sella_lo_de_un_patron_ni_lo_sin_fila(self):
        self.preparar()
        with self.assertRaises(ix.ErrorDeUso):
            ix.sellar(self.raiz / "d", ["CONTROL_1.json"], False)

    def test_simular_no_escribe(self):
        self.preparar()
        ix.sellar(self.raiz / "d", [], True)
        self.assertFalse((self.raiz / "d/INDICE.huellas.json").exists())

    def test_carpeta_sin_indice(self):
        (self.raiz / "x").mkdir()
        with self.assertRaises(ix.ErrorDeUso):
            ix.sellar(self.raiz / "x", [], False)

    def test_huellas_ilegibles_son_error_de_uso(self):
        self.preparar()
        self.archivo("d/INDICE.huellas.json", "no es json")
        with self.assertRaises(ix.ErrorDeUso):
            ix.comprobar(self.raiz)


class Resumen(Base):
    def test_sin_indices(self):
        self.assertEqual(ix.linea_resumen(ix.comprobar(self.raiz)), "INDICES: SIN_INDICES")
        self.assertEqual(ix.lineas_para_sesion(self.raiz), [])

    def test_en_orden_calla_en_la_sesion(self):
        self.archivo("d/a.md")
        self.indice("d", "`a.md`\n")
        self.assertTrue(ix.linea_resumen(ix.comprobar(self.raiz)).startswith("INDICES: EN_ORDEN (1 índice, 1 entradas"))
        self.assertEqual(ix.lineas_para_sesion(self.raiz), [])

    def test_diferencias_en_la_sesion_con_tope(self):
        for i in range(6):
            self.archivo(f"d/n{i}.md")
        (self.raiz / "d/vacia").mkdir()
        self.indice("d", "[x](falta.md)\n")
        lineas = ix.lineas_para_sesion(self.raiz)
        self.assertEqual(lineas[0], "INDICES: DIFERENCIAS (6 sin fila, 1 huérfana, 1 carpeta vacía; 1 índice, 7 entradas)")
        self.assertEqual(lineas[4], "  … y 5 más")
        self.assertIn("comprobar", lineas[-1])
        self.assertEqual(len(lineas), 6)


class Mapa(Base):
    def test_mapa_enlaces_titulos_y_sugerencias(self):
        self.archivo("README.md", "# Proyecto\n\n[guía](docs/guia.md)\n")
        self.archivo("docs/guia.md", "# La guía\n\n[otra](sola.md)\n")
        self.archivo("docs/sola.md", "# Sola\n")
        self.archivo("docs/huerfano.md", "# Nadie me enlaza\n")
        self.archivo("docs/p.html", "<html><title> Página  web </title></html>")
        for i in range(5):
            self.archivo(f"capturas/c{i}.png")
        mapa = ix.armar_mapa(self.raiz)
        a = mapa["archivos"]
        self.assertEqual(a["docs/guia.md"]["titulo"], "La guía")
        self.assertEqual(a["docs/p.html"]["titulo"], "Página web")
        self.assertEqual(a["docs/guia.md"]["enlaces_entrada"], 1)
        self.assertEqual(a["docs/guia.md"]["enlaces_salida"], ["docs/sola.md"])
        resumen = "\n".join(ix.resumen_mapa(mapa, umbral=3))
        self.assertIn("capturas (5 entradas)", resumen)
        self.assertIn("docs/huerfano.md", resumen)
        self.assertNotIn("README.md\n", resumen)

    def test_comparar_cortes(self):
        self.archivo("a.md", "uno")
        self.archivo("b.md", "dos")
        antes = ix.armar_mapa(self.raiz)
        self.archivo("a.md", "uno cambiado")
        (self.raiz / "b.md").unlink()
        self.archivo("c.md", "tres")
        lineas = ix.comparar_mapas(antes, ix.armar_mapa(self.raiz))
        self.assertTrue(lineas[0].endswith("1 nuevos, 1 quitados, 1 cambiados, +0.0 MB"))


class LineaDeOrdenes(Base):
    def correr(self, *args: str) -> tuple[int, str]:
        r = subprocess.run([sys.executable, "-I", str(HERRAMIENTA), *args], capture_output=True)
        return r.returncode, r.stdout.decode("utf-8")

    def test_codigos_de_salida(self):
        self.archivo("d/a.md")
        self.indice("d", "`a.md`\n")
        self.assertEqual(self.correr("comprobar", str(self.raiz))[0], 0)
        self.archivo("d/ñandú con tilde.md")
        codigo, salida = self.correr("comprobar", str(self.raiz))
        self.assertEqual(codigo, 1)
        self.assertIn("ñandú con tilde.md", salida)
        self.assertEqual(self.correr("comprobar", str(self.raiz / "no-existe"))[0], 2)

    def test_breve_es_una_linea(self):
        self.archivo("d/a.md")
        self.indice("d", "nada\n")
        codigo, salida = self.correr("comprobar", str(self.raiz), "--breve")
        self.assertEqual((codigo, len(salida.strip().splitlines())), (1, 1))

    def test_sellar_y_mapa_desde_la_linea(self):
        self.archivo("d/a.md")
        self.indice("d", "`a.md`\n")
        self.assertEqual(self.correr("sellar", str(self.raiz / "d"))[0], 0)
        corte = self.raiz.parent / f"{self.raiz.name}_corte.json"
        self.addCleanup(lambda: corte.unlink(missing_ok=True))
        codigo, salida = self.correr("mapa", str(self.raiz), "--guardar", str(corte))
        self.assertEqual(codigo, 0)
        self.assertTrue(corte.is_file())
        codigo, salida = self.correr("mapa", str(self.raiz), "--comparar", str(corte))
        self.assertIn("0 nuevos, 0 quitados, 0 cambiados", salida)
        self.assertEqual(self.correr("mapa", str(self.raiz), "--comparar", str(self.raiz / "no.json"))[0], 2)


if __name__ == "__main__":
    unittest.main()
