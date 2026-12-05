"""Pruebas de la herramienta de sesión con carpetas temporales sintéticas."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import sesion  # noqa: E402

AHORA = datetime(2026, 11, 3, 18, 7, 59)
TABLA = "| Fecha | Cierre | Qué se hizo |\n|---|---|---|\n| 2026-11-02 | 10:00 | Antes. |\n"


class PruebasModelo(unittest.TestCase):
    def test_proyecto_inexistente_no_reutiliza_el_modelo_del_hilo(self):
        with tempfile.TemporaryDirectory() as tmp:
            lineas = sesion.modelo_de_la_sesion(Path(tmp) / "eliminado", "codex")
            self.assertEqual(lineas, ["MODELO: SIN_DATOS", "nota: la carpeta del proyecto no existe"])

    def test_cli_lee_turno_actual_y_rechaza_hilo_ajeno(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            registro = raiz / "actual.jsonl"
            eventos = [
                {"type": "session_meta", "payload": {"id": "actual", "cwd": str(raiz), "source": "vscode"}},
                {"type": "event_msg", "payload": {"type": "task_started", "turn_id": "turno"}},
                {"type": "turn_context", "payload": {"turn_id": "turno", "cwd": str(raiz),
                                                       "model": "gpt-6.1-sol", "effort": "medium"}},
            ]
            registro.write_text("\n".join(json.dumps(e) for e in eventos) + "\n", encoding="utf-8")
            for identidad, esperado in (("actual", "MODELO: DATOS"), ("ajeno", "MODELO: SIN_DATOS")):
                with self.subTest(identidad=identidad), mock.patch.dict(
                        sesion.os.environ, {"CODEX_THREAD_ID": identidad, "CODEX_SESSION_ID": ""}):
                    salida = io.StringIO()
                    with redirect_stdout(salida):
                        self.assertEqual(sesion.main(["modelo", "--aplicacion", "codex", "--proyecto", str(raiz),
                                                      "--sesion", str(registro)]), 0)
                    lineas = salida.getvalue().splitlines()
                    self.assertEqual(lineas[0], esperado)
                    if identidad == "actual":
                        datos = json.loads(lineas[1])
                        self.assertEqual((datos["modelo"], datos["esfuerzo"], datos["nivel"]),
                                         ("gpt-6.1-sol", "medium", "intermedio"))

    def test_sin_identidad_no_consulta_modelo_predeterminado(self):
        with mock.patch.dict(sesion.os.environ, {"CODEX_THREAD_ID": "", "CODEX_SESSION_ID": ""}):
            self.assertEqual(sesion.modelo_de_la_sesion(Path.cwd(), "codex")[0], "MODELO: SIN_DATOS")
        self.assertEqual(sesion.modelo_de_la_sesion(Path.cwd(), "opencode")[0], "MODELO: SIN_DATOS")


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

    def test_no_escribe_en_la_copia_historica_mas_cercana(self) -> None:
        historica = self.raiz / "Historico" / sesion.NOMBRE
        vigente = self.raiz / "Documentos" / "05 Decisiones" / sesion.NOMBRE
        for archivo in (historica, vigente):
            archivo.parent.mkdir(parents=True)
            archivo.write_text(TABLA, encoding="utf-8")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            codigo = sesion.main(["bitacora", "Trabajo vigente.", "--proyecto", str(self.raiz)])
        self.assertEqual(codigo, 0)
        self.assertEqual(historica.read_text(encoding="utf-8"), TABLA)
        self.assertIn("Trabajo vigente.", vigente.read_text(encoding="utf-8"))
        self.assertEqual(sesion.estado_proyecto.ubicar_bitacora(self.raiz), vigente)
        self.assertEqual(sesion.buscar(self.raiz, sesion.NOMBRE), vigente)

    def test_prefiere_la_bitacora_junto_a_la_memoria_declarada(self) -> None:
        (self.raiz / "AGENTS.md").write_text(
            "Estado: EN_EJECUCION. Detalle en `Documentos/MEMORIA_PERSISTENTE.md`.\n", encoding="utf-8")
        documentos = self.raiz / "Documentos"
        documentos.mkdir()
        (documentos / "MEMORIA_PERSISTENTE.md").write_text("# Memoria\n", encoding="utf-8")
        for archivo in (self.raiz / sesion.NOMBRE, documentos / sesion.NOMBRE):
            archivo.write_text(TABLA, encoding="utf-8")
        self.assertEqual(sesion.ubicar_bitacora(self.raiz), documentos / sesion.NOMBRE)

    def test_no_confunde_archivos_del_proyecto_con_una_copia(self) -> None:
        carpeta = self.raiz / "Archivos_del_proyecto"
        carpeta.mkdir()
        archivo = carpeta / sesion.NOMBRE
        archivo.write_text(TABLA, encoding="utf-8")
        self.assertEqual(sesion.ubicar_bitacora(self.raiz), archivo)

    def test_bitacoras_ambiguas_no_se_modifican(self) -> None:
        archivos = [self.raiz / n / sesion.NOMBRE for n in ("a", "b")]
        for archivo in archivos:
            archivo.parent.mkdir()
            archivo.write_text(TABLA, encoding="utf-8")
        salida = io.StringIO()
        with redirect_stdout(io.StringIO()), redirect_stderr(salida):
            codigo = sesion.main(["bitacora", "No debe escribirse.", "--proyecto", str(self.raiz)])
        self.assertEqual(codigo, 2)
        self.assertIn("ambiguos", salida.getvalue())
        self.assertTrue(all(a.read_text(encoding="utf-8") == TABLA for a in archivos))

    def test_solo_copia_historica_crea_la_bitacora_fuera_de_ella(self) -> None:
        historica = self.raiz / "Congelado" / sesion.NOMBRE
        historica.parent.mkdir()
        historica.write_text(TABLA, encoding="utf-8")
        self.assertEqual(sesion.ubicar_bitacora(self.raiz), self.raiz / sesion.NOMBRE)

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
