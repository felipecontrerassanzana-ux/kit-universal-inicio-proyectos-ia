"""Pruebas del aviso de conversación larga con registros sintéticos."""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

AQUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AQUI))

import aviso_conversacion as av  # noqa: E402


def respuesta(contexto: int, modelo: str = "claude-sonnet-5-5", lateral: bool = False) -> str:
    return json.dumps({"type": "assistant", "isSidechain": lateral, "message": {
        "model": modelo,
        "usage": {"input_tokens": 2, "cache_creation_input_tokens": 0, "cache_read_input_tokens": contexto - 2, "output_tokens": 5}}})


def persona() -> str:
    return json.dumps({"type": "user", "message": {"role": "user", "content": "sigue"}})


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.registro = Path(self.tmp.name) / "s.jsonl"

    def escribir(self, lineas: list[str]) -> None:
        self.registro.write_text("\n".join(lineas) + "\n", encoding="utf-8")


class Contexto(Base):
    def test_toma_la_ultima_respuesta(self) -> None:
        self.escribir([respuesta(50_000), persona(), respuesta(120_000), persona()])
        self.assertEqual(av.contexto_de_la_ultima_respuesta(self.registro), 120_000)

    def test_ignora_subagentes_y_respuestas_sinteticas(self) -> None:
        self.escribir([respuesta(90_000), respuesta(400_000, lateral=True), respuesta(10, modelo="<synthetic>")])
        self.assertEqual(av.contexto_de_la_ultima_respuesta(self.registro), 90_000)

    def test_sin_respuestas(self) -> None:
        self.escribir([persona()])
        self.assertIsNone(av.contexto_de_la_ultima_respuesta(self.registro))

    def test_lineas_corruptas_se_saltan(self) -> None:
        self.escribir([respuesta(70_000), "{no es json", ""])
        self.assertEqual(av.contexto_de_la_ultima_respuesta(self.registro), 70_000)

    def test_registro_grande_con_la_respuesta_lejos_del_final(self) -> None:
        relleno = json.dumps({"type": "user", "message": {"role": "user", "content": "x" * 300_000}})
        self.escribir([respuesta(130_000), relleno, relleno])   # más de 256 KB después de la respuesta
        self.assertEqual(av.contexto_de_la_ultima_respuesta(self.registro), 130_000)


class Aviso(Base):
    def test_bajo_el_umbral_no_dice_nada(self) -> None:
        self.escribir([respuesta(149_999)])
        self.assertEqual(av.aviso(self.registro, 150), "")

    def test_desde_el_umbral_avisa_una_linea(self) -> None:
        self.escribir([respuesta(150_000)])
        texto = av.aviso(self.registro, 150)
        self.assertIn("150k", texto)
        self.assertIn("/kit-cierre", texto)
        self.assertNotIn("\n", texto)

    def test_umbral_por_variable_de_entorno(self) -> None:
        with mock.patch.dict(os.environ, {"KIT_AVISO_CONTEXTO_MIL": "80"}):
            self.assertEqual(av.umbral_mil(), 80)
        for malo in ("abc", "0", "-5", ""):
            with mock.patch.dict(os.environ, {"KIT_AVISO_CONTEXTO_MIL": malo}):
                self.assertEqual(av.umbral_mil(), av.UMBRAL_MIL)


class ComoGancho(Base):
    """Se ejecuta el script como lo hace Claude Code: JSON por la entrada estándar."""

    def correr(self, entrada: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-I", str(AQUI / "aviso_conversacion.py")], input=entrada,
                              capture_output=True, text=True, encoding="utf-8", timeout=30)

    def test_corto_sale_vacio_con_codigo_0(self) -> None:
        self.escribir([respuesta(20_000)])
        r = self.correr(json.dumps({"transcript_path": str(self.registro)}))
        self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))

    def test_largo_escribe_el_aviso(self) -> None:
        self.escribir([respuesta(200_000)])
        r = self.correr(json.dumps({"transcript_path": str(self.registro)}))
        self.assertEqual(r.returncode, 0)
        self.assertIn("AVISO DEL KIT", r.stdout)
        self.assertIn("200k", r.stdout)

    def test_entradas_malas_no_fallan(self) -> None:
        for entrada in ("", "no es json", "[]", "{}", json.dumps({"transcript_path": "no/existe.jsonl"})):
            r = self.correr(entrada)
            self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""), entrada)


if __name__ == "__main__":
    unittest.main()
