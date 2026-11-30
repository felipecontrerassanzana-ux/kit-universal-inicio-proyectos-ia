"""Pruebas de lo común entre las herramientas que leen los registros de sesión (RK-122)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import consumo_por_proyecto as cp  # noqa: E402
import registros_claude as rc  # noqa: E402
import tiempo_por_proyecto as tp  # noqa: E402


class PruebasRegistrosClaude(unittest.TestCase):
    def test_las_dos_herramientas_usan_la_misma_capa(self) -> None:
        for nombre in ("elegir_copias", "carpetas_de_mudanzas", "leer_alias", "aplicar_alias"):
            self.assertIs(getattr(tp, nombre), getattr(rc, nombre))
            self.assertIs(getattr(cp, nombre), getattr(rc, nombre))

    def test_elegir_copias_deja_la_mas_grande_de_cada_sesion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "vieja").mkdir()
            (raiz / "nueva").mkdir()
            (raiz / "vieja" / "s1.jsonl").write_text("a\n", encoding="utf-8")
            (raiz / "nueva" / "s1.jsonl").write_text("a\nb\nc\n", encoding="utf-8")
            (raiz / "vieja" / "s2.jsonl").write_text("x\n", encoding="utf-8")
            elegidas = rc.elegir_copias(sorted(raiz.glob("*/*.jsonl")))
            self.assertEqual([(p.parent.name, p.stem) for p in elegidas], [("nueva", "s1"), ("vieja", "s2")])

    def test_aplicar_alias_cambia_el_prefijo_y_deja_lo_demas(self) -> None:
        alias = [("C:/viejo", "C:/nuevo")]
        self.assertEqual(rc.aplicar_alias("C:/viejo", alias), "C:/nuevo")
        self.assertEqual(Path(rc.aplicar_alias("C:/viejo/proyecto", alias)), Path("C:/nuevo/proyecto"))
        self.assertEqual(rc.aplicar_alias("C:/viejo2/proyecto", alias), "C:/viejo2/proyecto")


if __name__ == "__main__":
    unittest.main()
