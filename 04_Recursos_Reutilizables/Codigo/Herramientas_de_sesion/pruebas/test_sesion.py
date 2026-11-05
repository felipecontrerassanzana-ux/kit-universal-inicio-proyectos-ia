"""Pruebas de la herramienta de sesión con carpetas temporales sintéticas."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import sesion  # noqa: E402

AHORA = datetime(2026, 11, 3, 18, 7, 59)
TABLA = "| Fecha | Cierre | Qué se hizo |\n|---|---|---|\n| 2026-11-02 | 10:00 | Antes. |\n"


class PruebasBitacora(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_crea_la_bitacora_con_su_encabezado_junto_a_la_memoria(self) -> None:
        (self.raiz / "Documentos").mkdir()
        (self.raiz / "Documentos" / "MEMORIA_PERSISTENTE.md").write_text("# M\n", encoding="utf-8")
        archivo = sesion.ubicar_bitacora(self.raiz)
        self.assertEqual(archivo, self.raiz / "Documentos" / sesion.NOMBRE)
        linea = sesion.agregar(archivo, "Se hizo algo.", AHORA)
        self.assertEqual(linea, "| 2026-11-03 | 18:07 | Se hizo algo. |")
        texto = archivo.read_text(encoding="utf-8")
        self.assertTrue(texto.startswith("# Bitácora de sesiones"))
        self.assertTrue(texto.endswith("| 2026-11-03 | 18:07 | Se hizo algo. |\n"))

    def test_sin_memoria_la_crea_en_la_raiz(self) -> None:
        self.assertEqual(sesion.ubicar_bitacora(self.raiz), self.raiz / sesion.NOMBRE)

    def test_usa_la_bitacora_existente_mas_cercana_a_la_raiz(self) -> None:
        (self.raiz / "a" / "b").mkdir(parents=True)
        (self.raiz / "a" / "b" / sesion.NOMBRE).write_text(TABLA, encoding="utf-8")
        (self.raiz / "a" / sesion.NOMBRE).write_text(TABLA, encoding="utf-8")
        self.assertEqual(sesion.ubicar_bitacora(self.raiz), self.raiz / "a" / sesion.NOMBRE)

    def test_agrega_al_final_sin_tocar_lo_anterior(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        archivo.write_text(TABLA, encoding="utf-8")
        sesion.agregar(archivo, "Nueva.", AHORA)
        self.assertEqual(archivo.read_text(encoding="utf-8"), TABLA + "| 2026-11-03 | 18:07 | Nueva. |\n")

    def test_conserva_los_saltos_de_linea_crlf(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        archivo.write_bytes(TABLA.replace("\n", "\r\n").encode("utf-8"))
        sesion.agregar(archivo, "Nueva.", AHORA)
        crudo = archivo.read_bytes()
        self.assertTrue(crudo.endswith(b"| 2026-11-03 | 18:07 | Nueva. |\r\n"))
        self.assertEqual(crudo.count(b"\n"), crudo.count(b"\r\n"))

    def test_agrega_aunque_el_archivo_no_termine_en_salto_de_linea(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        archivo.write_text(TABLA.rstrip("\n"), encoding="utf-8")
        sesion.agregar(archivo, "Nueva.", AHORA)
        self.assertEqual(archivo.read_text(encoding="utf-8"), TABLA + "| 2026-11-03 | 18:07 | Nueva. |\n")

    def test_una_sola_linea_y_barras_escapadas(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        archivo.write_text(TABLA, encoding="utf-8")
        linea = sesion.agregar(archivo, "Uno | dos\ny   tres", AHORA)
        self.assertEqual(linea, "| 2026-11-03 | 18:07 | Uno \\| dos y tres |")

    def test_texto_vacio_se_rechaza_y_no_escribe(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        with self.assertRaises(sesion.ErrorDeUso):
            sesion.agregar(archivo, "   \n ", AHORA)
        self.assertFalse(archivo.exists())

    def test_un_archivo_que_no_es_una_tabla_no_se_toca(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        archivo.write_text("# Otra cosa\n\nTexto libre.\n", encoding="utf-8")
        with self.assertRaises(sesion.ErrorDeUso):
            sesion.agregar(archivo, "Nueva.", AHORA)
        self.assertEqual(archivo.read_text(encoding="utf-8"), "# Otra cosa\n\nTexto libre.\n")

    def test_simular_no_escribe(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        linea = sesion.agregar(archivo, "Nueva.", AHORA, simular=True)
        self.assertIn("18:07", linea)
        self.assertFalse(archivo.exists())

    def test_la_orden_toma_la_hora_del_reloj_y_no_acepta_otra(self) -> None:
        salida, error = io.StringIO(), io.StringIO()
        with redirect_stdout(salida), redirect_stderr(error):
            codigo = sesion.main(["bitacora", "Hecho.", "--proyecto", str(self.raiz)])
        self.assertEqual(codigo, 0)
        linea = (self.raiz / sesion.NOMBRE).read_text(encoding="utf-8").splitlines()[-1]
        escrita = datetime.strptime(linea.split("|")[1].strip() + " " + linea.split("|")[2].strip(), "%Y-%m-%d %H:%M")
        self.assertLess(abs((datetime.now() - escrita).total_seconds()), 120)
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            sesion.main(["bitacora", "Hecho.", "--hora", "09:00"])

    def test_repetir_la_misma_linea_el_mismo_dia_no_la_duplica(self) -> None:
        for _ in range(2):
            with redirect_stdout(io.StringIO()) as salida, redirect_stderr(io.StringIO()):
                self.assertEqual(sesion.main(["bitacora", "Hecho.", "--proyecto", str(self.raiz)]), 0)
        self.assertIn("ya tiene hoy", salida.getvalue())
        self.assertEqual((self.raiz / sesion.NOMBRE).read_text(encoding="utf-8").count("| Hecho. |"), 1)
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            sesion.main(["bitacora", "Otra cosa.", "--proyecto", str(self.raiz)])
        self.assertEqual((self.raiz / sesion.NOMBRE).read_text(encoding="utf-8").count("| Otra cosa. |"), 1)

    def test_una_bitacora_en_lista_sigue_su_formato_y_no_se_duplica(self) -> None:
        archivo = self.raiz / sesion.NOMBRE
        archivo.write_text("# Bitácora\n\n- 2026-11-02 13:14 — Antes.\n", encoding="utf-8")
        linea = sesion.agregar(archivo, "Se hizo | algo.", AHORA)
        self.assertEqual(linea, f"- {AHORA:%Y-%m-%d} {AHORA:%H:%M} — Se hizo | algo.")
        self.assertTrue(archivo.read_text(encoding="utf-8").endswith(linea + "\n"))
        self.assertTrue(sesion.ya_registrada(archivo, "Se hizo | algo.", AHORA))
        self.assertFalse(sesion.ya_registrada(archivo, "Otra cosa.", AHORA))

    def test_carpeta_inexistente_sale_con_2(self) -> None:
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(sesion.main(["bitacora", "x", "--proyecto", str(self.raiz / "no_existe")]), 2)


class PruebasPrepararCierre(unittest.TestCase):
    """RK-120: lo mecánico del comienzo del cierre y la medición del final, en una sola llamada cada uno."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name) / "proyecto"
        self.marcas = Path(self._tmp.name) / "marcas"
        self.raiz.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_sin_cambios_no_pone_marca(self) -> None:
        lineas = sesion.preparar_cierre(self.raiz, self.marcas, AHORA, True)
        self.assertTrue(lineas[0].startswith("MARCA: no se pone"))
        self.assertFalse(self.marcas.exists())

    def test_con_cambios_pone_la_marca_y_dice_que_no_es_git(self) -> None:
        lineas = sesion.preparar_cierre(self.raiz, self.marcas, AHORA, False)
        self.assertTrue(lineas[0].startswith("MARCA: cierre en curso desde 2026-11-03 18:07:59"))
        self.assertEqual(len(list(self.marcas.glob("*.json"))), 1)
        self.assertTrue(any(l.startswith("GIT: no es un repositorio") for l in lineas))

    def test_consumo_sin_registros_dice_sin_datos_y_no_falla(self) -> None:
        anterior = sesion.CONSUMO
        try:
            sesion.CONSUMO = Path(self._tmp.name) / "no-existe.py"
            self.assertEqual(sesion.consumo_de_la_sesion(self.raiz)[0], "CONSUMO: SIN_DATOS")
        finally:
            sesion.CONSUMO = anterior

    def test_la_herramienta_de_consumo_esta_donde_la_busca_sesion(self) -> None:
        self.assertTrue(sesion.CONSUMO.is_file(), sesion.CONSUMO)


if __name__ == "__main__":
    unittest.main()
