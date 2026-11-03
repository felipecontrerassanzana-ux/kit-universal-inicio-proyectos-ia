"""Pruebas del generador del proyecto de ensayo."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import crear_proyecto_de_ensayo as ce  # noqa: E402


class PruebasCrear(unittest.TestCase):
    def test_crea_archivos_y_un_commit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            destino = ce.crear(Path(tmp) / "ensayo")
            for nombre in ce.ARCHIVOS:
                self.assertTrue((destino / nombre).is_file())
            registro = subprocess.run(["git", "log", "--oneline"], cwd=destino, capture_output=True, text=True, check=True)
            self.assertEqual(len(registro.stdout.strip().splitlines()), 1)
            estado = subprocess.run(["git", "status", "--short"], cwd=destino, capture_output=True, text=True, check=True)
            self.assertEqual(estado.stdout, "")

    def test_rechaza_carpeta_con_contenido(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "algo.txt").write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                ce.crear(Path(tmp))

    def test_rechaza_destino_dentro_del_kit(self) -> None:
        with self.assertRaises(ValueError):
            ce.crear(ce.RAIZ_DEL_KIT / "Mantenimiento" / "ensayo_prohibido")
        self.assertFalse((ce.RAIZ_DEL_KIT / "Mantenimiento" / "ensayo_prohibido").exists())


if __name__ == "__main__":
    unittest.main()
