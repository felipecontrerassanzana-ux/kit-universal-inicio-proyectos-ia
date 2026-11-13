"""Pruebas del contador de consumo con registros de sesión sintéticos."""

from __future__ import annotations

import contextlib
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import consumo_por_proyecto as cp  # noqa: E402

CARPETA = "C:/trabajo/proyecto"
contador = iter(range(1, 10_000))


def hora() -> str:
    return f"2026-11-03T10:{next(contador) % 60:02d}:00Z"


def respuesta(id_: str, contexto: int, salida: int = 10, modelo: str = "claude-sonnet-5-5") -> str:
    return json.dumps({"type": "assistant", "cwd": CARPETA, "timestamp": hora(), "message": {
        "id": id_, "model": modelo,
        "usage": {"input_tokens": 2, "cache_creation_input_tokens": 0, "cache_read_input_tokens": contexto - 2, "output_tokens": salida}}})


def comando(nombre: str) -> str:
    return json.dumps({"type": "user", "cwd": CARPETA, "timestamp": hora(), "message": {
        "role": "user", "content": f"<command-message>{nombre}</command-message>\n<command-name>/{nombre}</command-name>"}})


def persona(texto: str = "sigue") -> str:
    return json.dumps({"type": "user", "cwd": CARPETA, "timestamp": hora(), "message": {
        "role": "user", "content": [{"type": "text", "text": texto}]}})


def texto_del_comando() -> str:
    return json.dumps({"type": "user", "isMeta": True, "timestamp": hora(), "message": {
        "role": "user", "content": [{"type": "text", "text": "Base directory for this skill"}]}})


def salida_de_herramienta(texto: str) -> str:
    return json.dumps({"type": "user", "timestamp": hora(), "message": {
        "role": "user", "content": [{"type": "tool_result", "content": texto}]}})


class PruebasConsumo(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.registros = Path(self._tmp.name) / "projects"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def sesion(self, lineas: list[str], nombre: str = "s1", carpeta: str = "C--trabajo-proyecto") -> Path:
        destino = self.registros / carpeta
        destino.mkdir(parents=True, exist_ok=True)
        archivo = destino / f"{nombre}.jsonl"
        archivo.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        return archivo

    def registrar_mudanza(self, antes: str, despues: str, estado: str = "COMPLETA", borrado: bool = True) -> Path:
        carpeta = Path(self._tmp.name) / "mudanzas"
        (carpeta / "20261104-120000").mkdir(parents=True, exist_ok=True)
        (carpeta / "20261104-120000" / "resultado.json").write_text(json.dumps(
            {"estado": estado, "original_borrado": borrado, "antes": antes, "despues": despues}), encoding="utf-8")
        return carpeta

    def test_registro_actual_no_elige_otra_sesion_de_la_misma_carpeta(self) -> None:
        actual = self.sesion([respuesta("actual", 40_000, modelo="claude-actual")], nombre="actual")
        self.sesion([respuesta("ajena", 900_000, modelo="claude-ajena")], nombre="otra")
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            self.assertEqual(cp.main(["--registro-actual", str(actual), "--actual", CARPETA]), 0)
        self.assertIn("modelo actual", salida.getvalue())
        self.assertNotIn("ajena", salida.getvalue())
        self.assertNotIn("proyecto entero:", salida.getvalue())

    def test_registro_actual_inaccesible_no_recurre_a_otra_sesion(self) -> None:
        self.sesion([respuesta("ajena", 900_000)])
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            self.assertEqual(cp.main(["--registro-actual", str(self.registros / "no-existe"), "--actual", CARPETA]), 0)
        self.assertIn("CONSUMO: SIN_DATOS", salida.getvalue())

    def test_sesion_copiada_por_una_mudanza_cuenta_una_vez(self) -> None:
        self.sesion([respuesta("a", 40_000), respuesta("b", 50_000)], carpeta="vieja")
        self.sesion([respuesta("a", 40_000), respuesta("b", 50_000)], carpeta="nueva")
        sesiones = cp.reunir(self.registros, "", [], None, None)
        self.assertEqual(len(sesiones), 1)
        self.assertEqual(sesiones[0].entrada, 90_000)

    def test_entre_copias_vale_la_mas_grande(self) -> None:
        self.sesion([respuesta("a", 40_000)], carpeta="vieja")
        self.sesion([respuesta("a", 40_000), respuesta("b", 50_000)], carpeta="nueva")
        sesiones = cp.reunir(self.registros, "", [], None, None)
        self.assertEqual([s.respuestas for s in sesiones], [2])

    def test_sesiones_anteriores_a_la_mudanza_se_cuentan_en_la_carpeta_nueva(self) -> None:
        self.sesion([respuesta("a", 40_000)], nombre="s1", carpeta="vieja")  # su cwd es C:/trabajo/proyecto
        alias = cp.leer_alias([self.registrar_mudanza("C:/trabajo", "C:/nuevo")])
        sesiones = cp.reunir(self.registros, "C:/nuevo/proyecto", [], None, None, alias)
        self.assertEqual(len(sesiones), 1)
        self.assertEqual(Path(sesiones[0].carpeta), Path("C:/nuevo/proyecto"))
        self.assertEqual(len(cp.reunir(self.registros, "C:/nuevo/proyecto", [], None, None)), 0)

    def test_respuesta_repetida_cuenta_una_vez(self) -> None:
        archivo = self.sesion([respuesta("a", 40_000), respuesta("a", 40_000, 20), respuesta("b", 50_000)])
        s = cp.leer_sesion(archivo)
        self.assertEqual(s.respuestas, 2)
        self.assertEqual(s.entrada, 90_000)
        self.assertEqual(s.salida, 30)
        self.assertEqual(s.contexto_inicial, 40_000)
        self.assertEqual(s.contexto_maximo, 50_000)

    def test_comando_y_su_primera_respuesta(self) -> None:
        archivo = self.sesion([comando("kit-retomar"), texto_del_comando(), respuesta("a", 48_000), respuesta("b", 55_000),
                               respuesta("c", 62_000), persona(), respuesta("d", 70_000)])
        s = cp.leer_sesion(archivo)
        self.assertEqual(s.comandos, ["kit-retomar"])
        tramo = s.tramos[0]
        self.assertEqual(tramo.contexto_inicial, 48_000)
        self.assertEqual(tramo.primer_turno, 62_000)
        self.assertEqual(tramo.entrada_primer_turno, 165_000)
        self.assertEqual(tramo.contexto_final, 70_000)
        self.assertEqual(tramo.respuestas, 4)

    def test_nombre_en_la_salida_de_una_herramienta_no_es_comando(self) -> None:
        archivo = self.sesion([respuesta("a", 40_000), salida_de_herramienta("<command-name>/kit-adoptar</command-name>"),
                               respuesta("b", 41_000)])
        self.assertEqual(cp.leer_sesion(archivo).comandos, [])

    def test_model_no_corta_el_tramo_y_clear_si(self) -> None:
        archivo = self.sesion([comando("kit-adoptar"), respuesta("a", 50_000), comando("model"), respuesta("b", 60_000),
                               comando("clear"), respuesta("c", 45_000)])
        s = cp.leer_sesion(archivo)
        self.assertEqual(s.comandos, ["kit-adoptar"])
        self.assertEqual(s.tramos[0].respuestas, 2)
        self.assertEqual([t.comando for t in s.tramos], ["kit-adoptar", "clear"])

    def test_subagentes_aparte(self) -> None:
        archivo = self.sesion([respuesta("a", 40_000)])
        sub = archivo.with_suffix("") / "subagents"
        sub.mkdir(parents=True)
        (sub / "agent-1.jsonl").write_text(respuesta("x", 30_000, 5) + "\n" + persona() + "\n", encoding="utf-8")
        s = cp.leer_sesion(archivo)
        self.assertEqual((s.subagentes, s.entrada_subagentes, s.salida_subagentes), (1, 30_000, 5))
        self.assertEqual(s.entrada, 40_000)

    def test_lineas_danadas_y_sin_consumo(self) -> None:
        self.sesion(["no es json", json.dumps([1, 2]), persona()], nombre="vacia")
        self.sesion([respuesta("a", 40_000)], nombre="buena")
        sesiones = cp.reunir(self.registros, "", [], None, None)
        self.assertEqual(len(sesiones), 1)

    def test_filtro_por_raiz_y_excluir(self) -> None:
        self.sesion([respuesta("a", 40_000)])
        self.assertEqual(len(cp.reunir(self.registros, "C:/trabajo", [], None, None)), 1)
        self.assertEqual(len(cp.reunir(self.registros, "C:/otro", [], None, None)), 0)
        self.assertEqual(len(cp.reunir(self.registros, "", ["proyecto"], None, None)), 0)

    def test_informe_y_csv(self) -> None:
        self.sesion([comando("kit-retomar"), respuesta("a", 48_000), respuesta("b", 200_000), persona()])
        salida = io.StringIO()
        csv_ = Path(self._tmp.name) / "consumo.csv"
        with contextlib.redirect_stdout(salida):
            codigo = cp.main(["--registros", str(self.registros), "--sesiones", "--csv", str(csv_)])
        self.assertEqual(codigo, 0)
        texto = salida.getvalue()
        self.assertIn("| proyecto | 1 | 2 | 248k |", texto)
        self.assertIn("`/kit-retomar` | 1 | 48k | 152k |", texto)
        self.assertIn("200k ⚠", texto)
        with csv_.open(encoding="utf-8-sig") as f:
            filas = list(csv.reader(f))
        self.assertEqual(filas[1][2], "kit-retomar")
        self.assertEqual(filas[1][7], "248000")

    def test_actual_toma_la_sesion_mas_reciente_del_proyecto(self) -> None:
        self.sesion([respuesta("a", 40_000)], nombre="vieja")
        self.sesion([comando("kit-retomar"), respuesta("b", 48_000), respuesta("c", 200_000), comando("clear"),
                     respuesta("d", 45_000), respuesta("e", 60_000)], nombre="nueva")
        sesiones = cp.reunir(self.registros, CARPETA, [], None, None)
        lineas = cp.informar_actual(sesiones, CARPETA, 150)
        self.assertEqual(lineas[0], "CONSUMO: EN_RANGO")
        self.assertIn("contexto ahora: 60k", lineas[2])
        self.assertIn("máximo 200k", lineas[2])
        self.assertIn("/kit-retomar", "\n".join(lineas))
        self.assertTrue(any(l.startswith("proyecto entero: 2 sesiones") for l in lineas), lineas)

    def test_actual_larga_y_sin_datos(self) -> None:
        self.sesion([respuesta("a", 40_000), respuesta("b", 300_000)])
        sesiones = cp.reunir(self.registros, CARPETA, [], None, None)
        self.assertEqual(cp.informar_actual(sesiones, CARPETA, 150)[0], "CONSUMO: LARGA")
        self.assertEqual(cp.informar_actual(sesiones, "C:/otro", 150)[0], "CONSUMO: SIN_DATOS")

    def test_sin_carpeta_de_registros(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cp.main(["--registros", str(self.registros / "no")]), 2)


if __name__ == "__main__":
    unittest.main()
