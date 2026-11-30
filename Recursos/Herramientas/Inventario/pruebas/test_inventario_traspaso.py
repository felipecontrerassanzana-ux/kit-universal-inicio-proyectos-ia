"""Pruebas del inventario sobre carpetas temporales sintéticas."""

from __future__ import annotations

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import inventario_traspaso as inv  # noqa: E402


def ejecutar(*argumentos: str) -> tuple[int, str]:
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        codigo = inv.main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasInventario(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)
        self.origen = self.base / "origen"
        (self.origen / "docs").mkdir(parents=True)
        (self.origen / ".git").mkdir()
        (self.origen / "LEEME.md").write_text("uno\n", encoding="utf-8")
        (self.origen / "docs" / "Decisión ñ.md").write_text("dos\n", encoding="utf-8")
        (self.origen / "docs" / "datos.bin").write_bytes(b"\x00\x01\r\n")
        (self.origen / ".git" / "config").write_text("x", encoding="utf-8")
        self.tsv = self.base / "inventario.tsv"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def inventariar(self, *extra: str) -> tuple[int, str]:
        return ejecutar("inventariar", str(self.origen), "--salida", str(self.tsv), *extra)

    def test_inventario_lista_todo_menos_git(self) -> None:
        codigo, texto = self.inventariar()
        self.assertEqual(codigo, 0, texto)
        rutas = [fila["ruta"] for fila in inv.leer_inventario(self.tsv)]
        self.assertEqual(rutas, ["docs/datos.bin", "docs/Decisión ñ.md", "LEEME.md"])
        self.assertIn(".git/", texto)

    def test_salida_dentro_del_origen_se_rechaza(self) -> None:
        codigo, _ = ejecutar("inventariar", str(self.origen), "--salida", str(self.origen / "inv.tsv"))
        self.assertEqual(codigo, 2)
        self.assertFalse((self.origen / "inv.tsv").exists())

    def test_no_sobrescribe_sin_permiso(self) -> None:
        self.inventariar()
        codigo, _ = self.inventariar()
        self.assertEqual(codigo, 2)
        codigo, _ = self.inventariar("--sobrescribir")
        self.assertEqual(codigo, 0)

    def test_el_origen_no_cambia(self) -> None:
        antes = inv.recorrer(self.origen, [])[0]
        self.inventariar()
        ejecutar("comparar", str(self.origen), str(self.origen))
        self.assertEqual(antes, inv.recorrer(self.origen, [])[0])

    def test_tratamiento_exige_valor_y_motivo(self) -> None:
        self.inventariar()
        codigo, texto = ejecutar("tratamiento", str(self.tsv))
        self.assertEqual(codigo, 1)
        self.assertIn("sin tratamiento", texto)

        filas = inv.leer_inventario(self.tsv)
        filas[0]["tratamiento"] = "excluido"
        filas[1]["tratamiento"] = "incluido"
        filas[2]["tratamiento"] = "copiar"
        inv.escribir_inventario(self.tsv, filas, [])
        codigo, texto = ejecutar("tratamiento", str(self.tsv))
        self.assertEqual(codigo, 1)
        self.assertIn("excluido sin motivo", texto)
        self.assertIn("no válido", texto)

        filas[0]["motivo"] = "binario regenerable"
        filas[2]["tratamiento"] = "pendiente"
        inv.escribir_inventario(self.tsv, filas, [])
        codigo, texto = ejecutar("tratamiento", str(self.tsv))
        self.assertEqual(codigo, 0, texto)
        self.assertIn("pendientes", texto)

    def test_previo_conserva_tratamiento(self) -> None:
        self.inventariar()
        filas = inv.leer_inventario(self.tsv)
        for fila in filas:
            fila["tratamiento"] = "incluido"
        inv.escribir_inventario(self.tsv, filas, [])
        (self.origen / "LEEME.md").write_text("cambiado\n", encoding="utf-8")
        (self.origen / "nuevo.md").write_text("n\n", encoding="utf-8")
        nuevo = self.base / "inventario2.tsv"
        codigo, texto = ejecutar("inventariar", str(self.origen), "--salida", str(nuevo), "--previo", str(self.tsv))
        self.assertEqual(codigo, 0, texto)
        por_ruta = {fila["ruta"]: fila for fila in inv.leer_inventario(nuevo)}
        self.assertEqual(por_ruta["LEEME.md"]["tratamiento"], "incluido")
        self.assertEqual(por_ruta["nuevo.md"]["tratamiento"], "")
        self.assertIn("con contenido cambiado: 1", texto)

    def test_comparar_detecta_faltante_sobrante_y_distinto(self) -> None:
        destino = self.base / "destino"
        (destino / "docs").mkdir(parents=True)
        (destino / "LEEME.md").write_text("uno\n", encoding="utf-8")
        (destino / "docs" / "Decisión ñ.md").write_text("otro\n", encoding="utf-8")
        (destino / "extra.md").write_text("e\n", encoding="utf-8")
        codigo, texto = ejecutar("comparar", str(self.origen), str(destino))
        self.assertEqual(codigo, 1)
        self.assertIn("Solo en A: 1", texto)
        self.assertIn("Solo en B: 1", texto)
        self.assertIn("Contenido distinto: 1", texto)

    def test_comparar_copia_identica_y_solo_incluidos(self) -> None:
        import shutil

        destino = self.base / "destino"
        shutil.copytree(self.origen, destino, ignore=shutil.ignore_patterns(".git"))
        codigo, texto = ejecutar("comparar", str(self.origen), str(destino))
        self.assertEqual(codigo, 0, texto)

        self.inventariar()
        filas = inv.leer_inventario(self.tsv)
        for fila in filas:
            fila["tratamiento"] = "incluido"
        filas[0]["tratamiento"] = "excluido"
        filas[0]["motivo"] = "fuera del alcance"
        inv.escribir_inventario(self.tsv, filas, [])
        codigo, texto = ejecutar("comparar", str(self.tsv), str(destino), "--solo-incluidos")
        self.assertEqual(codigo, 1)
        self.assertIn("sin estar incluidos", texto)
        (destino / "docs" / "datos.bin").unlink()
        codigo, texto = ejecutar("comparar", str(self.tsv), str(destino), "--solo-incluidos")
        self.assertEqual(codigo, 0, texto)

    def test_enlace_simbolico_no_se_sigue(self) -> None:
        fuera = self.base / "fuera"
        fuera.mkdir()
        (fuera / "secreto.txt").write_text("s", encoding="utf-8")
        try:
            os.symlink(fuera, self.origen / "enlace", target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("El entorno no permite crear enlaces simbólicos.")
        self.inventariar()
        por_ruta = {fila["ruta"]: fila for fila in inv.leer_inventario(self.tsv)}
        self.assertEqual(por_ruta["enlace"]["sha256"], inv.ENLACE)
        self.assertNotIn("enlace/secreto.txt", por_ruta)

    def test_segun_git_omite_lo_ignorado(self) -> None:
        if not shutil.which("git"):
            self.skipTest("Git no está disponible.")
        shutil.rmtree(self.origen / ".git")
        subprocess.run(["git", "init", "-q", str(self.origen)], check=True, capture_output=True)
        (self.origen / ".gitignore").write_text("data/\n*.log\n", encoding="utf-8")
        (self.origen / "data" / "cache").mkdir(parents=True)
        (self.origen / "data" / "cache" / "grande.bin").write_bytes(b"x" * 1000)
        (self.origen / "traza.log").write_text("l", encoding="utf-8")
        (self.origen / "nuevo sin registrar.md").write_text("n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.origen), "add", "LEEME.md"], check=True, capture_output=True)
        codigo, texto = self.inventariar("--segun-git")
        self.assertEqual(codigo, 0, texto)
        rutas = [fila["ruta"] for fila in inv.leer_inventario(self.tsv)]
        self.assertEqual(rutas, [".gitignore", "docs/datos.bin", "docs/Decisión ñ.md", "LEEME.md", "nuevo sin registrar.md"])
        self.assertIn("data/", texto)
        self.assertIn("traza.log", texto)
        self.assertIn("ignorado_por_git: data/, traza.log", self.tsv.read_text(encoding="utf-8"))

    def test_segun_git_sin_repositorio_inventaria_todo(self) -> None:
        aislada = Path(tempfile.mkdtemp(dir=self.base))
        (aislada / "a.txt").write_text("a", encoding="utf-8")
        salida = self.base / "aislada.tsv"
        if inv._git(aislada, "rev-parse", "--is-inside-work-tree") is not None:
            self.skipTest("La carpeta temporal está dentro de un repositorio Git.")
        codigo, texto = ejecutar("inventariar", str(aislada), "--salida", str(salida), "--segun-git")
        self.assertEqual(codigo, 0, texto)
        self.assertIn("se inventaría todo", texto)
        self.assertEqual([fila["ruta"] for fila in inv.leer_inventario(salida)], ["a.txt"])


if __name__ == "__main__":
    unittest.main()
