"""Pruebas de la copia fiel de un proyecto de prueba, sobre repositorios sintéticos."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import copiar_proyecto as cp  # noqa: E402

ANTIGUO = 1_700_000_000  # una fecha de 2023


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.base = Path(tempfile.mkdtemp()).resolve()
        self.origen = self.base / "original"
        self.destino = self.base / "copias" / "prueba"
        self.home = self.base / "home" / ".kit-universal"
        self.registros = self.base / "claude" / "projects"
        self.origen.mkdir()

    def tearDown(self) -> None:
        cp.borrar_arbol(self.base)

    def git(self, *args: str, carpeta: Path | None = None) -> str:
        return subprocess.run(["git", "-C", str(carpeta or self.origen), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                              check=True, capture_output=True, text=True).stdout

    def escribir(self, ruta: str, texto: str, antiguedad: int | None = None) -> None:
        destino = self.origen / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, encoding="utf-8", newline="")
        if antiguedad:
            os.utime(destino, (antiguedad, antiguedad))

    def proyecto_con_cambios(self) -> None:
        for ruta in ("a.md", "b.md", "c.md", "d.md", "Documentos/e.md", "99_Credenciales_Privadas/accesos.txt"):
            self.escribir(ruta, f"{ruta}\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.git("remote", "add", "origin", str(self.base / "remoto.git"))
        self.escribir("a.md", "preparado\n")  # cambio en el índice
        self.git("add", "a.md")
        self.escribir("b.md", "sin preparar\n", ANTIGUO)  # cambio solo en el árbol, y viejo
        (self.origen / "c.md").unlink()  # borrado sin preparar
        self.git("rm", "-q", "d.md")  # borrado preparado
        self.escribir("nuevo.md", "sin versionar\n")
        self.escribir("Documentos/otro/nuevo2.md", "sin versionar en una carpeta\n")
        self.escribir(".gitignore", "ignorado.log\n")
        self.escribir("ignorado.log", "no viaja\n")

    def copiar(self, excluir: list[str] | None = None) -> list[str]:
        return cp.copiar(self.origen, self.destino, excluir or [], self.home)


class PruebasCopiar(Base):
    def test_la_copia_reproduce_indice_arbol_sin_versionar_y_borrados(self) -> None:
        self.proyecto_con_cambios()
        salida = self.copiar()
        self.assertEqual(salida[0], "COPIA: FIEL", salida)
        # el estado de Git coincide, salvo lo que se quitó a propósito: la carpeta de credenciales aparece borrada
        self.assertLessEqual(cp.estado(self.origen), cp.estado(self.destino))
        self.assertEqual(cp.estado(self.destino) - cp.estado(self.origen), {" D 99_Credenciales_Privadas/accesos.txt"})
        self.assertEqual((self.destino / "a.md").read_text(), "preparado\n")
        self.assertEqual((self.destino / "b.md").read_text(), "sin preparar\n")
        self.assertFalse((self.destino / "c.md").exists())
        self.assertFalse((self.destino / "d.md").exists())
        self.assertTrue((self.destino / "Documentos/otro/nuevo2.md").is_file())

    def test_lo_ignorado_no_viaja_y_el_remoto_se_quita(self) -> None:
        self.proyecto_con_cambios()
        self.copiar()
        self.assertFalse((self.destino / "ignorado.log").exists())
        self.assertEqual(self.git("remote", carpeta=self.destino).strip(), "")
        self.assertEqual(self.git("remote", carpeta=self.origen).strip(), "origin")

    def test_conserva_la_fecha_de_modificacion_de_los_cambios(self) -> None:
        self.proyecto_con_cambios()
        self.copiar()
        self.assertEqual(int((self.destino / "b.md").stat().st_mtime), ANTIGUO)

    def test_quita_la_carpeta_de_credenciales_versionada_y_lo_dice(self) -> None:
        self.proyecto_con_cambios()
        salida = "\n".join(self.copiar())
        self.assertFalse((self.destino / "99_Credenciales_Privadas").exists())
        self.assertIn("99_Credenciales_Privadas", salida)
        self.assertTrue((self.origen / "99_Credenciales_Privadas" / "accesos.txt").is_file())  # el original, intacto

    def test_el_resumen_de_lo_quitado_se_acorta_si_son_muchos(self) -> None:
        self.assertEqual(cp.resumen_de_quitados([]), "nada")
        self.assertEqual(cp.resumen_de_quitados(["a", "b"]), "a, b")
        largo = cp.resumen_de_quitados([f"x{i}" for i in range(8)])
        self.assertTrue(largo.startswith("x0, x1, x2, x3, x4 (+3 más"))

    def test_excluir_quita_rutas_a_pedido(self) -> None:
        self.proyecto_con_cambios()
        self.copiar(["Documentos"])
        self.assertFalse((self.destino / "Documentos").exists())
        self.assertTrue((self.destino / "nuevo.md").exists())

    def test_el_original_no_cambia(self) -> None:
        self.proyecto_con_cambios()
        antes = cp.estado(self.origen)
        self.copiar()
        self.assertEqual(cp.estado(self.origen), antes)

    def test_respalda_el_home_del_kit_y_limpiar_lo_restaura(self) -> None:
        self.proyecto_con_cambios()
        self.home.mkdir(parents=True)
        (self.home / "proyectos.json").write_text("original", encoding="utf-8")
        self.copiar()
        (self.home / "proyectos.json").write_text("tocado por la prueba", encoding="utf-8")
        (self.home / "cierres").mkdir()
        sesion = self.registros / cp.clave_de_registros(self.destino)
        sesion.mkdir(parents=True)
        (sesion / "x.jsonl").write_text("{}", encoding="utf-8")
        otra = self.registros / "otro-proyecto"
        otra.mkdir()
        cp.limpiar(self.destino, self.registros)
        self.assertEqual((self.home / "proyectos.json").read_text(), "original")
        self.assertFalse((self.home / "cierres").exists())
        self.assertFalse(self.destino.exists())
        self.assertFalse(sesion.exists())
        self.assertTrue(otra.exists())
        self.assertFalse(cp.auxiliar(self.destino, ".copia.json").exists())
        self.assertFalse(cp.auxiliar(self.destino, ".respaldo-kit-universal").exists())

    def test_si_el_home_no_existia_limpiar_lo_quita(self) -> None:
        self.proyecto_con_cambios()
        self.copiar()
        self.home.mkdir(parents=True)
        (self.home / "creado.json").write_text("{}", encoding="utf-8")
        cp.limpiar(self.destino, self.registros)
        self.assertFalse(self.home.exists())


class PruebasCopiarSinGit(Base):
    def proyecto_sin_git(self) -> None:
        for ruta in ("AGENTS.md", "Documentos/nota.md", "docs/a/b/profundo.md", "99_Credenciales_Privadas/accesos.txt"):
            self.escribir(ruta, f"{ruta}\n")
        self.escribir("antiguo.md", "viejo\n", ANTIGUO)

    def test_copia_simple_fiel_sin_crear_un_repositorio_y_conserva_las_fechas(self) -> None:
        self.proyecto_sin_git()
        salida = cp.copiar(self.origen, self.destino, [], self.home, sin_git=True)
        self.assertEqual(salida[0], "COPIA: FIEL", salida)
        self.assertFalse((self.destino / ".git").exists())
        self.assertEqual((self.destino / "docs" / "a" / "b" / "profundo.md").read_text(encoding="utf-8"), "docs/a/b/profundo.md\n")
        self.assertEqual(int((self.destino / "antiguo.md").stat().st_mtime), ANTIGUO)
        self.assertIn("no tiene Git", "\n".join(salida))
        self.assertFalse((self.destino / "99_Credenciales_Privadas").exists())  # lo de credenciales no viaja
        marca = json.loads(cp.auxiliar(self.destino, ".copia.json").read_text(encoding="utf-8"))
        self.assertTrue(marca["sin_git"])
        self.assertIn("99_Credenciales_Privadas", marca["quitados"])

    def test_el_original_no_cambia_y_limpiar_borra_la_copia(self) -> None:
        self.proyecto_sin_git()
        antes = {p.relative_to(self.origen).as_posix(): p.read_bytes() for p in self.origen.rglob("*") if p.is_file()}
        self.assertEqual(cp.main(["copiar", str(self.origen), str(self.destino), "--sin-git", "--home", str(self.home)]), 0)
        self.assertEqual({p.relative_to(self.origen).as_posix(): p.read_bytes() for p in self.origen.rglob("*") if p.is_file()}, antes)
        self.assertEqual(cp.main(["limpiar", str(self.destino), "--registros", str(self.registros)]), 0)
        self.assertFalse(self.destino.exists())


class PruebasProtecciones(Base):
    def test_no_limpia_una_carpeta_que_no_creo_la_herramienta(self) -> None:
        carpeta = self.base / "importante"
        carpeta.mkdir()
        (carpeta / "dato.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(cp.ErrorDeUso):
            cp.limpiar(carpeta, self.registros)
        self.assertTrue((carpeta / "dato.txt").exists())

    def test_no_copia_dentro_del_original_ni_sobre_una_carpeta_con_contenido(self) -> None:
        self.proyecto_con_cambios()
        with self.assertRaises(cp.ErrorDeUso):
            cp.copiar(self.origen, self.origen / "copia", [], self.home)
        self.destino.mkdir(parents=True)
        (self.destino / "algo.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(cp.ErrorDeUso):
            self.copiar()

    def test_no_copia_una_carpeta_sin_git_ni_una_subcarpeta(self) -> None:
        (self.origen / "x.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(cp.ErrorDeUso):
            self.copiar()
        self.proyecto_con_cambios()
        with self.assertRaises(cp.ErrorDeUso):
            cp.copiar(self.origen / "Documentos", self.destino, [], self.home)

    def test_la_orden_sale_con_2_si_no_puede_y_con_0_si_copia_y_limpia(self) -> None:
        self.assertEqual(cp.main(["copiar", str(self.origen), str(self.destino), "--home", str(self.home)]), 2)
        self.proyecto_con_cambios()
        self.assertEqual(cp.main(["copiar", str(self.origen), str(self.destino), "--home", str(self.home)]), 0)
        self.assertEqual(cp.main(["limpiar", str(self.destino), "--registros", str(self.registros)]), 0)
        self.assertFalse(self.destino.exists())

    def test_un_origen_sin_git_se_rechaza_y_dice_como_copiarlo_a_proposito(self) -> None:
        (self.origen / "x.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(cp.ErrorDeUso) as contexto:
            self.copiar()
        self.assertIn("--sin-git", str(contexto.exception))

    def test_sin_git_no_acepta_un_origen_que_si_tiene_git(self) -> None:
        self.proyecto_con_cambios()
        with self.assertRaises(cp.ErrorDeUso):
            cp.copiar(self.origen, self.destino, [], self.home, sin_git=True)

    def test_la_marca_dice_de_donde_viene(self) -> None:
        self.proyecto_con_cambios()
        self.copiar()
        marca = json.loads(cp.auxiliar(self.destino, ".copia.json").read_text(encoding="utf-8"))
        self.assertEqual(Path(marca["origen"]), self.origen)
        self.assertIn("99_Credenciales_Privadas", marca["quitados"])


if __name__ == "__main__":
    unittest.main()
