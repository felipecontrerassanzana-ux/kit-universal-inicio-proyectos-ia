"""Pruebas del comparador de reglas con un kit y un proyecto sintéticos."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import comparar_reglas as cr  # noqa: E402

PLANTILLA = """# Plantilla 11

```text
# Reglas del proyecto

## Autoridad y permisos

- Conversar, investigar en solo lectura, documentar e implementar son permisos distintos. Autorizar uno no habilita los demás.
- Pausar y retomar requieren indicación humana explícita del responsable del proyecto.
- No guardar contraseñas, tokens ni secretos en archivos ordinarios del proyecto.
```
"""
CHANGELOG = """# Changelog

## [Sin publicar]

- Algo nuevo.

## [3.2.0] - 2026-10-20

- Cambio de la 3.2.0.

## [3.1.0] - 2026-10-19

- Cambio de la 3.1.0.

## [3.0.0] - 2026-10-18

- Cambio de la 3.0.0.
"""
ANTERIOR = """# Anterior

## 2026-10-14 — v2.7.0 — nivel de modelo

- Cambio de la 2.7.0.
"""


class PruebasComparar(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        self.kit = base / "kit"
        (self.kit / cr.PLANTILLA).parent.mkdir(parents=True)
        (self.kit / cr.PLANTILLA).write_text(PLANTILLA, encoding="utf-8")
        (self.kit / "README.md").write_text("Versión metodológica: 3.2.0 · 2026-10-20\n", encoding="utf-8")
        (self.kit / "CHANGELOG.md").write_text(CHANGELOG, encoding="utf-8")
        (self.kit / "Documentos").mkdir()
        (self.kit / "Documentos" / "CHANGELOG_ANTERIOR.md").write_text(ANTERIOR, encoding="utf-8")
        self.proyecto = base / "proyecto"
        (self.proyecto / "Documentos").mkdir(parents=True)
        (self.proyecto / "AGENTS.md").write_text(
            "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-1. Detalle en la memoria.\n\n## Permisos\n\n"
            "- Conversar, investigar en solo lectura, documentar e implementar son permisos distintos. Autorizar uno no habilita los demás.\n"
            "- Pausar y retomar requieren indicación expresa de Ana, responsable del proyecto.\n"
            "- Los planos del cliente se guardan solo en la carpeta de entregables firmados.\n", encoding="utf-8")
        (self.proyecto / "Documentos" / "MEMORIA_PERSISTENTE.md").write_text(
            "# Memoria\n\n## Estado vigente\n\n- Versión del kit adoptada: 3.0.0.\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_clasifica_iguales_cambiadas_faltantes_y_propias(self) -> None:
        iguales, cambiadas, faltan, propias = cr.comparar((self.proyecto / "AGENTS.md").read_text(encoding="utf-8"),
                                                          cr.bloque_de_la_plantilla(self.kit))
        self.assertEqual(len(iguales), 1)
        self.assertEqual(len(cambiadas), 1)
        self.assertIn("Ana", cambiadas[0][2])
        self.assertEqual(len(faltan), 1)
        self.assertIn("contraseñas", faltan[0][1])
        self.assertTrue(any("planos" in r for _, r in propias))

    def test_cambios_del_kit_desde_la_version_de_la_memoria(self) -> None:
        texto = "\n".join(cr.informe(self.proyecto, self.kit, None, True))
        self.assertIn("Versión del kit que declara la memoria: 3.0.0", texto)
        self.assertIn("## Cambios del kit entre 3.0.0 y 3.2.0", texto)
        self.assertIn("Cambio de la 3.1.0", texto)
        self.assertIn("Algo nuevo", texto)
        self.assertNotIn("Cambio de la 3.0.0", texto)
        self.assertNotIn("2.7.0", texto)

    def test_desde_una_version_anterior_incluye_el_changelog_anterior(self) -> None:
        entradas = cr.entradas_entre(self.kit, "2.6.0", "3.2.0")
        self.assertTrue(any("2.7.0" in e for e in entradas))

    def test_al_dia_y_sin_version(self) -> None:
        self.assertIn("nada que adoptar", "\n".join(cr.informe(self.proyecto, self.kit, "3.2.0", True)))
        (self.proyecto / "Documentos" / "MEMORIA_PERSISTENTE.md").write_text("# Memoria\n", encoding="utf-8")
        self.assertIn("Sin versión declarada", "\n".join(cr.informe(self.proyecto, self.kit, None, True)))

    def test_orden_y_errores(self) -> None:
        with redirect_stdout(io.StringIO()) as salida:
            self.assertEqual(cr.main([str(self.proyecto), "--kit", str(self.kit), "--sin-changelog"]), 0)
        self.assertNotIn("Cambios del kit", salida.getvalue())
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cr.main([str(self.proyecto / "no"), "--kit", str(self.kit)]), 2)
            self.assertEqual(cr.main([str(self.proyecto), "--kit", str(self.proyecto)]), 2)


if __name__ == "__main__":
    unittest.main()
