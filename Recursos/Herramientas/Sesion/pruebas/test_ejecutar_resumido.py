"""Pruebas del ejecutor de comandos con salida resumida (RK-117)."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import ejecutar_resumido as er  # noqa: E402

ESC = chr(27)
CR = chr(13)


class PruebasLimpiar(unittest.TestCase):
    def test_quita_colores(self) -> None:
        self.assertEqual(er.limpiar(f"{ESC}[31mrojo{ESC}[0m normal"), ["rojo normal"])

    def test_la_barra_de_progreso_deja_su_ultima_version(self) -> None:
        self.assertEqual(er.limpiar(f"10%{CR}50%{CR}100%"), ["100%"])

    def test_junta_repetidas_seguidas_y_blancos(self) -> None:
        self.assertEqual(er.limpiar("a\nb\nb\nb\n\n\n\nc\n"), ["a", "b  [x3]", "", "c"])


class PruebasResumir(unittest.TestCase):
    def test_bajo_el_tope_no_toca_nada(self) -> None:
        lineas = [f"l{i}" for i in range(10)]
        self.assertEqual(er.resumir(lineas, 20), (lineas, 0))

    def test_sobre_el_tope_conserva_los_errores_y_dice_cuantas_omitio(self) -> None:
        lineas = [f"ok {i}" for i in range(300)]
        lineas[150] = "ValueError: algo se rompió"
        mostrar, omitidas = er.resumir(lineas, 30)
        self.assertIn("ValueError: algo se rompió", mostrar)
        self.assertIn("ok 0", mostrar)
        self.assertIn("ok 299", mostrar)
        self.assertGreater(omitidas, 200)
        self.assertTrue(any("líneas omitidas" in l for l in mostrar))
        self.assertEqual(omitidas + sum(1 for l in mostrar if not l.startswith("[…")), 300)

    def test_ninguna_linea_de_error_se_pierde_aunque_sean_muchas(self) -> None:
        lineas = [f"ok {i}" if i % 10 else f"FAILED prueba {i}" for i in range(400)]
        mostrar, _ = er.resumir(lineas, 30)
        for i in range(0, 400, 10):
            self.assertIn(f"FAILED prueba {i}", mostrar)


class PruebasEjecutar(unittest.TestCase):
    def correr(self, *comando: str, tope: str = "120") -> tuple[int, str, Path]:
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp) / "salidas"
            salida = io.StringIO()
            with redirect_stdout(salida):
                codigo = er.main(["--tope", tope, "--guardar-en", str(carpeta), "--", sys.executable, "-c", *comando])
            copias = list(carpeta.glob("*.txt"))
            return codigo, salida.getvalue(), (copias[0].read_text(encoding="utf-8") if copias else "")

    def test_devuelve_el_codigo_del_comando_y_guarda_la_salida_completa(self) -> None:
        codigo, mostrado, guardado = self.correr("print('hola'); raise SystemExit(7)")
        self.assertEqual(codigo, 7)
        self.assertIn("hola", mostrado)
        self.assertIn("código de salida 7", mostrado)
        self.assertIn("salida completa:", mostrado)
        self.assertIn("hola", guardado)

    def test_una_salida_larga_se_resume_y_la_copia_conserva_todo(self) -> None:
        codigo, mostrado, guardado = self.correr("[print('linea', i) for i in range(500)]", tope="30")
        self.assertEqual(codigo, 0)
        self.assertLess(len(mostrado.splitlines()), 80)
        self.assertEqual(len(guardado.splitlines()), 500)
        self.assertIn("omitidas", mostrado)

    def test_un_programa_inexistente_da_127(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()) as salida:
            codigo = er.main(["--guardar-en", tmp, "--", "programa-que-no-existe-xyz"])
        self.assertEqual(codigo, 127)
        self.assertIn("no se encontró el programa", salida.getvalue())

    def test_sin_comando_da_2(self) -> None:
        self.assertEqual(er.main([]), 2)

    def test_conserva_solo_las_ultimas_copias(self) -> None:
        from datetime import datetime
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp)
            for i in range(er.CONSERVAR + 5):
                (carpeta / f"vieja{i:03d}.txt").write_text("x", encoding="utf-8")
            er.guardar(b"nueva", carpeta, datetime(2026, 11, 5, 12, 0, 0))
            self.assertEqual(len(list(carpeta.glob("*.txt"))), er.CONSERVAR)


if __name__ == "__main__":
    unittest.main()
