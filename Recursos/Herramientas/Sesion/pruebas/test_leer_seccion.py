"""Pruebas de `leer_seccion.py` con documentos sintéticos."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import leer_seccion as ls  # noqa: E402

DOC = """# Perfiles

Intro.

## P-01 — Claude Desktop

Uno.

## P-02 — Claude Code

Dos.

### Detalle de P-02

Más.

```text
## Esto no es un encabezado
```

## P-03 — Codex

Tres.

## Convenciones de nombres y recorrido

Nombres.
"""


class PruebasLeerSeccion(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.archivo = Path(self._tmp.name) / "doc.md"
        self.archivo.write_text(DOC, encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_seccion_con_subsecciones_y_bloque_de_codigo(self) -> None:
        parte = ls.secciones(DOC, ["P-02"])[0]
        self.assertTrue(parte.startswith("## P-02 — Claude Code"))
        self.assertIn("### Detalle de P-02", parte)
        self.assertIn("## Esto no es un encabezado", parte)
        self.assertNotIn("P-03", parte)

    def test_sin_tildes_ni_mayusculas_y_exacto_antes_que_parcial(self) -> None:
        self.assertIn("Nombres.", ls.secciones(DOC, ["convenciones de nombres y recorrido"])[0])
        self.assertIn("Nombres.", ls.secciones(DOC, ["CONVENCIONES DE NOMBRES"])[0])
        self.assertTrue(ls.secciones(DOC, ["Detalle de P-02"])[0].startswith("### Detalle"))

    def test_varias_secciones(self) -> None:
        partes = ls.secciones(DOC, ["P-01", "P-03"])
        self.assertEqual([p.split("\n")[0] for p in partes], ["## P-01 — Claude Desktop", "## P-03 — Codex"])

    def test_ambiguo_y_ausente(self) -> None:
        with self.assertRaises(ls.ErrorDeUso):
            ls.secciones(DOC, ["Claude"])
        with self.assertRaises(ls.ErrorDeUso):
            ls.secciones(DOC, ["P-09"])

    def test_orden_y_listar(self) -> None:
        with redirect_stdout(io.StringIO()) as salida:
            self.assertEqual(ls.main([str(self.archivo), "P-02"]), 0)
        self.assertIn("Dos.", salida.getvalue())
        with redirect_stdout(io.StringIO()) as salida:
            ls.main([str(self.archivo), "--listar"])
        self.assertIn("  ## P-02 — Claude Code", salida.getvalue())
        self.assertNotIn("Esto no es", salida.getvalue())
        with redirect_stderr(io.StringIO()) as error, redirect_stdout(io.StringIO()):
            self.assertEqual(ls.main([str(self.archivo), "P-09"]), 2)
        self.assertIn("P-03 — Codex", error.getvalue())


if __name__ == "__main__":
    unittest.main()
