"""Pruebas de `mover_archivos.py` con árboles temporales; las de Git, con un repositorio temporal."""

from __future__ import annotations

import contextlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import mover_archivos as ma  # noqa: E402

CABECERA = "# Movimientos\n\n| Fecha | Antes | Después | Motivo |\n|---|---|---|---|\n"


def fila(antes: str, despues: str) -> str:
    return f"| 2026-11-10 | `{antes}` | `{despues}` | Segmentar |\n"


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.raiz = Path(tempfile.mkdtemp()).resolve()
        self.escribir("docs/MOVIMIENTOS.md", CABECERA)

    def tearDown(self) -> None:
        shutil.rmtree(self.raiz, ignore_errors=True)

    def escribir(self, rel: str, texto: str | bytes) -> Path:
        ruta = self.raiz / rel
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_bytes(texto if isinstance(texto, bytes) else texto.encode("utf-8"))
        return ruta

    def leer(self, rel: str) -> str:
        return (self.raiz / rel).read_bytes().decode("utf-8")

    def tabla(self, *filas: tuple[str, str]) -> None:
        texto = self.leer("docs/MOVIMIENTOS.md") + "".join(fila(a, d) for a, d in filas)
        self.escribir("docs/MOVIMIENTOS.md", texto)

    def correr(self, *args: str) -> tuple[int, str, str]:
        salida, error = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(error):
            codigo = ma.main([args[0], str(self.raiz), *args[1:]])
        return codigo, salida.getvalue(), error.getvalue()

    def aplicar(self, *extra: str) -> tuple[int, str, str]:
        return self.correr("aplicar", "--tabla", "docs/MOVIMIENTOS.md", *extra)


class Git(Base):
    def setUp(self) -> None:
        super().setUp()
        self.git("init", "-q")
        self.git("config", "user.email", "prueba@ejemplo.cl")
        self.git("config", "user.name", "Prueba")
        self.git("config", "core.autocrlf", "false")

    def git(self, *args: str) -> str:
        return subprocess.run(["git", "-C", str(self.raiz), *args], capture_output=True, check=True, text=True).stdout

    def guardar(self) -> None:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")


class PruebasMoverYCorregir(Base):
    def test_1_mover_a_una_subcarpeta_corrige_los_enlaces_salientes_y_entrantes(self) -> None:
        self.escribir("docs/inv/garantias.md", "Ver [índice](../INDICE.md) y [otro](otro.md).\n")
        self.escribir("docs/inv/otro.md", "Vuelve a [garantías](garantias.md).\n")
        self.escribir("docs/INDICE.md", "- [Garantías](inv/garantias.md)\n")
        self.tabla(("docs/inv/garantias.md", "docs/inv/mercado/garantias.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertFalse((self.raiz / "docs/inv/garantias.md").exists())
        self.assertEqual(self.leer("docs/inv/mercado/garantias.md"), "Ver [índice](../../INDICE.md) y [otro](../otro.md).\n")
        self.assertEqual(self.leer("docs/inv/otro.md"), "Vuelve a [garantías](mercado/garantias.md).\n")
        self.assertEqual(self.leer("docs/INDICE.md"), "- [Garantías](inv/mercado/garantias.md)\n")
        self.assertIn("ningún enlace roto nuevo", salida)

    def test_2_renombrar_con_un_nombre_unico_reescribe_la_cita_suelta(self) -> None:
        self.escribir("docs/a/viejo.md", "x\n")
        self.escribir("docs/nota.md", "Según viejo.md, y no viejo.md.bak ni mi-viejo.md.\n")
        self.tabla(("docs/a/viejo.md", "docs/a/nuevo.md"))
        self.assertEqual(self.aplicar()[0], 0)
        self.assertEqual(self.leer("docs/nota.md"), "Según nuevo.md, y no viejo.md.bak ni mi-viejo.md.\n")

    def test_3_renombrar_un_nombre_repetido_deja_la_cita_para_revisar(self) -> None:
        self.escribir("docs/a/README.md", "a\n")
        self.escribir("docs/b/README.md", "b\n")
        self.escribir("docs/nota.md", "Ver README.md.\n")
        self.tabla(("docs/a/README.md", "docs/a/LEEME.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertEqual(self.leer("docs/nota.md"), "Ver README.md.\n")
        self.assertIn("hay 2 archivos con ese nombre", salida)

    def test_4_un_registro_historico_cambia_solo_el_destino_del_enlace(self) -> None:
        original = ("## 2026-10-01\n\nSe decidió X; detalle en [la revisión](../inv/revision.md), sección 3.\n"
                    "Texto que no se toca: revision, inv, ../inv.\n")
        self.escribir("docs/historico/DECISIONES.md", original)
        self.escribir("docs/inv/revision.md", "r\n")
        self.tabla(("docs/inv/revision.md", "docs/inv/maqueta/revision.md"))
        self.assertEqual(self.aplicar()[0], 0)
        esperado = original.replace("](../inv/revision.md)", "](../inv/maqueta/revision.md)")
        self.assertEqual(self.leer("docs/historico/DECISIONES.md"), esperado)
        self.assertEqual(len(self.leer("docs/historico/DECISIONES.md")) - len(original), len("maqueta/"))

    def test_5_aplicar_dos_veces_no_cambia_nada_la_segunda(self) -> None:
        self.escribir("docs/a.md", "[b](b.md)\n")
        self.escribir("docs/b.md", "b\n")
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        self.assertEqual(self.aplicar()[0], 0)
        huella = ma.huella_de_arbol(self.raiz)
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0)
        self.assertIn("Nada que mover", salida)
        self.assertEqual(ma.huella_de_arbol(self.raiz), huella)

    def test_6_una_cadena_a_b_c_se_resuelve_en_orden(self) -> None:
        self.escribir("docs/a.md", "a\n")
        self.escribir("docs/indice.md", "[a](a.md) y `docs/a.md`\n")
        self.tabla(("docs/a.md", "docs/b/a.md"), ("docs/b/a.md", "docs/c/a.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertTrue((self.raiz / "docs/c/a.md").is_file())
        self.assertFalse((self.raiz / "docs/b").exists())
        self.assertEqual(self.leer("docs/indice.md"), "[a](c/a.md) y `docs/c/a.md`\n")

    def test_7_una_fila_en_conflicto_o_perdida_detiene_todo_sin_escribir(self) -> None:
        self.escribir("docs/a.md", "a\n")
        self.escribir("docs/sub/a.md", "otra a\n")
        self.escribir("docs/c.md", "[a](a.md)\n")
        self.tabla(("docs/c.md", "docs/sub/c.md"), ("docs/a.md", "docs/sub/a.md"), ("docs/nada.md", "docs/sub/nada.md"))
        huella = ma.huella_de_arbol(self.raiz)
        codigo, _, error = self.aplicar()
        self.assertEqual(codigo, 2)
        self.assertIn("conflicto", error)
        self.assertIn("perdida", error)
        self.assertEqual(ma.huella_de_arbol(self.raiz), huella)

    def test_9_un_roto_de_antes_no_bloquea_y_uno_nuevo_si(self) -> None:
        self.escribir("docs/a.md", "[viejo roto](no-existe.md) y [img](img/foto.png)\n")
        self.escribir("docs/img/foto.png", b"\x89PNG")
        self.tabla(("docs/a.md", "docs/sub/a.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertIn("ya estaban rotos antes", salida)
        self.assertEqual(self.leer("docs/sub/a.md"), "[viejo roto](no-existe.md) y [img](../img/foto.png)\n")

    def test_9b_un_roto_nuevo_previsto_impide_aplicar_sin_escribir_nada(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.escribir("docs/a.md", "[b](b.md) y [c](c.md)\n")
        self.escribir("docs/c.md", "c\n")
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        huella = ma.huella_de_arbol(self.raiz)
        # Una biblioteca que no corrigiera nada dejaría roto el enlace a b.md: la herramienta debe preverlo y negarse.
        with mock.patch.object(ma.er, "reescribir", lambda texto, *_a, **_k: (texto, [])):
            codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 1, salida)
        self.assertIn("ENLACES ROTOS NUEVOS (1)", salida)
        self.assertIn("docs/a.md:1: b.md", salida)
        self.assertIn("No se aplicó", salida)
        self.assertEqual(ma.huella_de_arbol(self.raiz), huella)

    def test_9c_un_documento_que_no_es_utf8_se_informa_y_no_se_toca(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.escribir("docs/d.md", "[b](b.md) \xe9\n".encode("latin-1"))
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertIn("1 archivos de texto no se pudieron leer como UTF-8", salida)
        self.assertEqual((self.raiz / "docs/d.md").read_bytes(), "[b](b.md) \xe9\n".encode("latin-1"))

    def test_10_crlf_y_bom_se_conservan(self) -> None:
        self.escribir("docs/b.md", "b\r\n")
        self.escribir("docs/a.md", "﻿# A\r\n\r\n[b](b.md)\r\n".encode("utf-8"))
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        self.assertEqual(self.aplicar()[0], 0)
        self.assertEqual((self.raiz / "docs/a.md").read_bytes(), "﻿# A\r\n\r\n[b](sub/b.md)\r\n".encode("utf-8"))
        self.assertEqual((self.raiz / "docs/sub/b.md").read_bytes(), b"b\r\n")

    def test_11_una_carpeta_que_iria_dentro_de_si_misma_se_rechaza(self) -> None:
        self.escribir("docs/inv/a.md", "a\n")
        self.tabla(("docs/inv", "docs/inv/sub"))
        codigo, _, error = self.aplicar()
        self.assertEqual(codigo, 2)
        self.assertIn("dentro de sí misma", error)

    def test_12_simular_no_escribe_nada(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.escribir("docs/a.md", "[b](b.md) `docs/b.md`\n")
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        huella = ma.huella_de_arbol(self.raiz)
        codigo, salida, _ = self.correr("simular", "--tabla", "docs/MOVIMIENTOS.md")
        self.assertEqual(codigo, 0)
        self.assertIn("Simulación: no se escribió nada", salida)
        self.assertIn("b.md → sub/b.md", salida)
        self.assertEqual(ma.huella_de_arbol(self.raiz), huella)


class PruebasAjustesDelDiseno(Base):
    def test_la_tabla_de_movimientos_nunca_se_reescribe(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        antes = self.leer("docs/MOVIMIENTOS.md")
        self.assertEqual(self.aplicar()[0], 0)
        self.assertEqual(self.leer("docs/MOVIMIENTOS.md"), antes)

    def test_una_carpeta_entera_corrige_las_citas_por_ruta_y_los_enlaces_de_dentro(self) -> None:
        self.escribir("docs/01-inv/a.md", "[raíz](../../README.md)\n")
        self.escribir("docs/01-inv/b.md", "[a](a.md)\n")
        self.escribir("docs/01-investigacion-vieja.md", "no se toca\n")
        self.escribir("README.md", "Ver `docs/01-inv/a.md`, la carpeta docs/01-inv/ y docs/01-investigacion-vieja.md.\n")
        self.escribir("script.py", "RUTA = 'docs/01-inv/a.md'\n")
        self.tabla(("docs/01-inv", "docs/investigacion/01-inv"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertEqual(self.leer("docs/investigacion/01-inv/a.md"), "[raíz](../../../README.md)\n")
        self.assertEqual(self.leer("docs/investigacion/01-inv/b.md"), "[a](a.md)\n")
        self.assertEqual(self.leer("README.md"), "Ver `docs/investigacion/01-inv/a.md`, la carpeta docs/investigacion/01-inv/ "
                                                 "y docs/01-investigacion-vieja.md.\n")
        self.assertEqual(self.leer("script.py"), "RUTA = 'docs/01-inv/a.md'\n")
        self.assertIn("script.py: cita la ruta `docs/01-inv`", salida)

    def test_un_enlace_ya_roto_escrito_desde_la_raiz_no_se_toma_por_cita(self) -> None:
        # Caso de la copia real: un corte histórico copió un README de la raíz y sus enlaces `](docs/…)` quedaron rotos.
        self.escribir("docs/g/acta.md", "a\n")
        corte = "Ver [acta](docs/g/acta.md) y la ruta `docs/g/acta.md`.\n"
        self.escribir("docs/historico/corte/README.md", corte)
        self.tabla(("docs/g/acta.md", "docs/g/actas/acta.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertEqual(self.leer("docs/historico/corte/README.md"), corte.replace("`docs/g/acta.md`", "`docs/g/actas/acta.md`"))

    def test_en_una_carpeta_historica_la_cita_por_nombre_queda_para_revisar_y_el_enlace_se_corrige(self) -> None:
        self.escribir("docs/viejo.md", "v\n")
        self.escribir("docs/historico/2026-10.md", "Se escribió viejo.md ([aquí](../viejo.md)).\n")
        self.tabla(("docs/viejo.md", "docs/nuevo.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertEqual(self.leer("docs/historico/2026-10.md"), "Se escribió viejo.md ([aquí](../nuevo.md)).\n")
        self.assertIn("carpeta histórica", salida)

    def test_un_enlace_roto_que_el_reorden_arregla_no_cuenta_como_nuevo(self) -> None:
        # Un enlace escrito ya hacia la ubicación nueva está roto antes y funciona después.
        self.escribir("docs/a.md", "a\n")
        self.escribir("docs/f.md", "[futuro](sub/a.md) y [hoy](a.md)\n")
        self.tabla(("docs/a.md", "docs/sub/a.md"))
        codigo, salida, _ = self.aplicar()
        self.assertEqual(codigo, 0, salida)
        self.assertEqual(self.leer("docs/f.md"), "[futuro](sub/a.md) y [hoy](sub/a.md)\n")
        self.assertEqual(ma.comprobar(self.raiz, True), [])

    def test_el_anclaje_y_los_angulos_se_conservan_en_el_enlace_corregido(self) -> None:
        self.escribir("docs/mi archivo.md", "m\n")
        self.escribir("docs/c.md", "[x](mi%20archivo.md#parte) [y](<mi archivo.md>)\n")
        self.tabla(("docs/mi archivo.md", "docs/sub/mi archivo.md"))
        self.assertEqual(self.aplicar()[0], 0)
        self.assertEqual(self.leer("docs/c.md"), "[x](sub/mi%20archivo.md#parte) [y](<sub/mi archivo.md>)\n")


class PruebasConGit(Git):
    def test_8_git_con_cambios_sin_guardar_se_niega_salvo_con_forzar(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        self.guardar()
        self.escribir("docs/sin-guardar.md", "x\n")
        codigo, _, error = self.aplicar()
        self.assertEqual(codigo, 2)
        self.assertIn("cambios sin guardar", error)
        self.assertTrue((self.raiz / "docs/b.md").exists())
        codigo, salida, _ = self.aplicar("--forzar")
        self.assertEqual(codigo, 0, salida)
        self.assertTrue((self.raiz / "docs/sub/b.md").exists())

    def test_la_tabla_sin_guardar_no_cuenta_como_cambio_sin_guardar(self) -> None:
        # Fallo observado en el primer reorden real (C-59): la tabla se escribe antes de simular, y `aplicar` se negaba
        # por ella misma; había que hacer un commit extra solo para la tabla.
        self.escribir("docs/b.md", "b\n")
        self.guardar()
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        codigo, salida, error = self.aplicar()
        self.assertEqual(codigo, 0, salida + error)
        self.assertTrue((self.raiz / "docs/sub/b.md").exists())

    def test_la_tabla_no_excusa_otros_cambios_sin_guardar(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.guardar()
        self.tabla(("docs/b.md", "docs/sub/b.md"))
        self.escribir("docs/otro.md", "x\n")
        codigo, _, error = self.aplicar()
        self.assertEqual(codigo, 2)
        self.assertIn("cambios sin guardar", error)
        self.assertTrue((self.raiz / "docs/b.md").exists())

    def test_git_ve_el_movimiento_como_renombre_y_la_carpeta_lleva_lo_no_registrado(self) -> None:
        self.escribir("docs/inv/a.md", "a\n" * 20)
        self.tabla(("docs/inv", "docs/investigacion"))
        self.guardar()
        self.escribir(".gitignore", "")  # sin efecto: solo para dejar el árbol sucio y forzar
        self.escribir("docs/inv/nuevo-sin-registrar.md", "n\n")
        codigo, salida, _ = self.aplicar("--forzar")
        self.assertEqual(codigo, 0, salida)
        self.assertTrue((self.raiz / "docs/investigacion/nuevo-sin-registrar.md").is_file())
        self.assertFalse((self.raiz / "docs/inv").exists())
        estado = self.git("status", "--porcelain")
        self.assertIn("R  docs/inv/a.md -> docs/investigacion/a.md", estado)
        self.assertIn("dos commits", salida)

    def test_el_indice_queda_con_solo_los_movimientos_y_el_arbol_con_los_enlaces(self) -> None:
        self.escribir("docs/b.md", "b\n")
        self.escribir("docs/a.md", "[b](b.md)\n")
        self.tabla(("docs/a.md", "docs/sub/a.md"))
        self.guardar()
        self.assertEqual(self.aplicar()[0], 0)
        self.assertEqual(self.git("show", ":docs/sub/a.md"), "[b](b.md)\n")  # en el índice, el contenido de antes
        self.assertEqual(self.leer("docs/sub/a.md"), "[b](../b.md)\n")


class PruebasComprobar(Base):
    def test_comprobar_lista_los_rotos_y_estricto_falla(self) -> None:
        self.escribir("docs/a.md", "[x](no.md) [y](a.md) ver ./tampoco.md\n")
        codigo, salida, _ = self.correr("comprobar")
        self.assertEqual(codigo, 0)
        self.assertIn("docs/a.md:1: no.md", salida)
        self.assertNotIn("tampoco", salida)
        self.assertEqual(self.correr("comprobar", "--estricto")[0], 1)
        self.assertIn("tampoco", self.correr("comprobar", "--sueltas")[1])


if __name__ == "__main__":
    unittest.main()
