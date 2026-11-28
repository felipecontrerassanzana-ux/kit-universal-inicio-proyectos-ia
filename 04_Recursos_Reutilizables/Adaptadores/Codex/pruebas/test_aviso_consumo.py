"""Aviso entre mensajes sin doble caché ni repetición de cuota."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import aviso_consumo as ac  # noqa: E402


class AvisoConsumo(unittest.TestCase):
    def test_contexto_y_cuota_reservada(self):
        datos = {"sesion": "hilo", "fecha": "hoy", "ultimo_pedido": {"input_tokens": 120000, "cached_input_tokens": 100000}, "avisos": [], "cuota_observada": {}}
        with tempfile.TemporaryDirectory() as tmp, patch.object(ac.cs, "leer", return_value=datos):
            entrada = {"session_id": "hilo", "cwd": tmp, "transcript_path": tmp + "/actual.jsonl"}
            self.assertEqual(ac.evaluar_entrada(entrada, Path(tmp)), "")
            datos["ultimo_pedido"]["input_tokens"] = 150000
            self.assertIn("150000", ac.evaluar_entrada(entrada, Path(tmp)))
            datos["ultimo_pedido"]["input_tokens"] = 120000
            datos["avisos"] = [{"ventana": "primary", "usado": 90, "umbral": 90, "reinicio": 9999999999}]
            self.assertIn("cuenta compartida", ac.evaluar_entrada(entrada, Path(tmp)))
            self.assertEqual(ac.evaluar_entrada(entrada, Path(tmp)), "")
