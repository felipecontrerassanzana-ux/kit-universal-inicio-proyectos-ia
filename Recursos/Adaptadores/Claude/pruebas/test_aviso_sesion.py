"""Contrato de SessionStart: UTF-8, identidad explícita y degradación silenciosa."""
import subprocess
import sys
import unittest
import json
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "aviso_sesion.py"


class IdentidadSesion(unittest.TestCase):
    def test_payload_y_bom(self):
        for prefijo in (b"", b"\xef\xbb\xbf"):
            r = subprocess.run([sys.executable, "-I", str(SCRIPT)], input=prefijo + json.dumps({"transcript_path": "C:/sesión/actual.jsonl"}).encode(), capture_output=True)
            self.assertEqual(r.returncode, 0)
            self.assertIn('--sesion "C:/sesión/actual.jsonl"', r.stdout.decode())

    def test_entrada_invalida_silenciosa(self):
        for valor in (b"", b"{roto", b"[]", b'{}', json.dumps({"transcript_path": "ruta\ninyectada"}).encode()):
            r = subprocess.run([sys.executable, "-I", str(SCRIPT)], input=valor, capture_output=True)
            self.assertEqual((r.returncode, r.stdout), (0, b""))
