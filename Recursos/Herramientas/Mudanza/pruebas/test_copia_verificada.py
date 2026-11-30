"""Pruebas de la copia con verificación y del borrado cuidadoso, con árboles temporales."""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import copia_verificada as cv  # noqa: E402


def puede_crear_enlaces() -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        try:
            os.symlink(tmp, os.path.join(tmp, "enlace"), target_is_directory=True)
            return True
        except (OSError, NotImplementedError):
            return False


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.base = Path(tempfile.mkdtemp()).resolve()
        self.origen = self.base / "origen" / "Proyecto con espacios"
        self.destino = self.base / "destino" / "Proyecto con espacios"
        (self.origen / "docs" / "vacia").mkdir(parents=True)
        (self.origen / "AGENTS.md").write_bytes(b"reglas\n")
        (self.origen / "docs" / "nota.md").write_bytes("tilde: ñandú\r\nsegunda línea\r\n".encode("utf-8"))
        (self.origen / "binario.bin").write_bytes(bytes(range(256)) * 4096)  # 1 MB
        (self.origen / "vacio.txt").write_bytes(b"")

    def tearDown(self) -> None:
        cv.borrar_arbol(self.base)

    def copiar_y_comparar(self) -> list[dict]:
        cv.copiar_elemento(self.origen, self.destino)
        return cv.comparar(cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P"))


class PruebasCopiaYVerificacion(Base):
    def test_una_copia_fiel_no_tiene_diferencias_y_el_manifiesto_dice_todo(self) -> None:
        self.assertEqual(self.copiar_y_comparar(), [])
        m = cv.manifiesto(self.destino, "P")
        self.assertEqual(sorted(m), ["P", "P/AGENTS.md", "P/binario.bin", "P/docs", "P/docs/nota.md", "P/docs/vacia", "P/vacio.txt"])
        self.assertEqual(m["P/vacio.txt"]["tam"], 0)
        self.assertEqual(len(m["P/binario.bin"]["sha256"]), 64)

    def test_un_solo_byte_distinto_se_detecta(self) -> None:
        cv.copiar_elemento(self.origen, self.destino)
        datos = bytearray((self.destino / "binario.bin").read_bytes())
        datos[500000] ^= 0x01
        mtime = (self.destino / "binario.bin").stat().st_mtime_ns
        (self.destino / "binario.bin").write_bytes(bytes(datos))
        os.utime(self.destino / "binario.bin", ns=(mtime, mtime))  # mismo tamaño y misma fecha: solo el hash lo delata
        dif = cv.comparar(cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P"))
        self.assertEqual([(d["ruta"], d["motivo"]) for d in dif], [("P/binario.bin", "difiere el contenido (SHA-256)")])

    def test_falta_sobra_y_cambio_de_tipo(self) -> None:
        cv.copiar_elemento(self.origen, self.destino)
        (self.destino / "AGENTS.md").unlink()
        (self.destino / "extra.txt").write_bytes(b"x")
        shutil.rmtree(self.destino / "docs" / "vacia")
        (self.destino / "docs" / "vacia").write_bytes(b"ahora soy un archivo")
        dif = {(d["ruta"], d["motivo"]) for d in cv.comparar(cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P"))}
        self.assertEqual(dif, {("P/AGENTS.md", "falta en la copia"), ("P/extra.txt", "sobra en la copia"), ("P/docs/vacia", "no es del mismo tipo")})

    def test_la_fecha_de_modificacion_se_conserva_y_si_cambia_se_detecta(self) -> None:
        antiguo = 1_700_000_000_000_000_000
        os.utime(self.origen / "docs" / "nota.md", ns=(antiguo, antiguo))
        self.assertEqual(self.copiar_y_comparar(), [])
        self.assertEqual((self.destino / "docs" / "nota.md").stat().st_mtime_ns, antiguo)
        os.utime(self.destino / "docs" / "nota.md", ns=(antiguo + 5_000_000_000, antiguo + 5_000_000_000))
        dif = cv.comparar(cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P"))
        self.assertEqual([d["motivo"] for d in dif], ["difiere la fecha de modificación"])

    def test_el_solo_lectura_se_conserva(self) -> None:
        os.chmod(self.origen / "AGENTS.md", stat.S_IREAD)
        try:
            self.assertEqual(self.copiar_y_comparar(), [])
            self.assertFalse((self.destino / "AGENTS.md").stat().st_mode & stat.S_IWRITE)
        finally:
            os.chmod(self.origen / "AGENTS.md", stat.S_IWRITE | stat.S_IREAD)

    @unittest.skipUnless(os.name == "nt", "el atributo oculto es de Windows")
    def test_el_atributo_oculto_de_una_carpeta_y_de_un_archivo_se_conserva(self) -> None:
        (self.origen / ".git").mkdir()
        (self.origen / ".git" / "HEAD").write_bytes(b"ref: refs/heads/main\n")
        subprocess.run(["attrib", "+H", str(self.origen / ".git")], check=True, capture_output=True)
        subprocess.run(["attrib", "+H", str(self.origen / "vacio.txt")], check=True, capture_output=True)
        self.assertEqual(self.copiar_y_comparar(), [])
        m = cv.manifiesto(self.destino, "P")
        self.assertTrue(m["P/.git"]["atributos"] & cv.ATRIBUTO_OCULTO)
        self.assertTrue(m["P/vacio.txt"]["atributos"] & cv.ATRIBUTO_OCULTO)

    @unittest.skipUnless(os.name == "nt", "las rutas largas con prefijo son de Windows")
    def test_una_ruta_de_mas_de_260_caracteres_se_copia_y_se_verifica(self) -> None:
        profunda = self.origen
        for _ in range(9):
            profunda = profunda / ("carpeta_con_un_nombre_largo_" + "x" * 12)
        os.makedirs(cv.larga(profunda), exist_ok=True)
        with open(cv.larga(profunda / "archivo.txt"), "wb") as f:
            f.write(b"muy adentro")
        self.assertGreater(len(str(profunda / "archivo.txt")), 260)
        self.assertEqual(self.copiar_y_comparar(), [])
        self.assertTrue(any(r.endswith("archivo.txt") for r in cv.manifiesto(self.destino, "P")))

    def test_un_archivo_suelto_se_copia_y_se_verifica(self) -> None:
        suelto = self.base / "suelto.md"
        suelto.write_bytes(b"hola")
        destino = self.base / "otro" / "suelto.md"
        cv.copiar_elemento(suelto, destino)
        self.assertEqual(cv.comparar(cv.manifiesto(suelto, "s"), cv.manifiesto(destino, "s")), [])

    def test_un_elemento_que_no_se_puede_leer_cuenta_como_fallo(self) -> None:
        m = cv.manifiesto(self.origen, "P")
        m["P/AGENTS.md"] = {"ruta": "P/AGENTS.md", "tipo": "ilegible", "error": "acceso denegado"}
        cv.copiar_elemento(self.origen, self.destino)
        dif = cv.comparar(m, cv.manifiesto(self.destino, "P"))
        self.assertEqual([(d["ruta"], d["motivo"]) for d in dif], [("P/AGENTS.md", "no se pudo leer")])

    def test_lo_reescrito_a_proposito_se_acepta_solo_con_el_contenido_esperado(self) -> None:
        import hashlib
        cv.copiar_elemento(self.origen, self.destino)
        nuevo = b"reglas con la ruta nueva\n"
        (self.destino / "AGENTS.md").write_bytes(nuevo)
        esperado = {"P/AGENTS.md": hashlib.sha256(nuevo).hexdigest()}
        mo, md = cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P")
        self.assertEqual(cv.comparar(mo, md, esperado), [])
        self.assertTrue(cv.comparar(mo, md))  # sin decir que se reescribió a propósito, sería una diferencia
        (self.destino / "AGENTS.md").write_bytes(b"otra cosa\n")
        dif = cv.comparar(mo, cv.manifiesto(self.destino, "P"), esperado)
        self.assertEqual([d["motivo"] for d in dif], ["lo reescrito no tiene el contenido esperado"])

    def test_la_cuenta_previa_dice_archivos_carpetas_y_bytes(self) -> None:
        archivos, carpetas, total = cv.tamano_y_cuenta([self.origen])
        self.assertEqual((archivos, carpetas), (4, 3))  # AGENTS.md, nota.md, binario.bin, vacio.txt; la raíz, docs y vacia
        self.assertEqual(total, len(b"reglas\n") + len("tilde: ñandú\r\nsegunda línea\r\n".encode("utf-8")) + 1024 * 1024)


def crear_union(enlace: Path, destino: Path) -> None:
    """Una unión de Windows (mklink /J), que no exige permisos especiales, como las que usa node_modules."""
    subprocess.run(["cmd", "/c", "mklink", "/J", str(enlace), str(destino)], check=True, capture_output=True)


@unittest.skipUnless(os.name == "nt", "las uniones son de Windows")
class PruebasUniones(Base):
    def test_una_union_a_una_carpeta_de_afuera_se_copia_como_union_sin_seguirla(self) -> None:
        afuera = self.base / "afuera"
        afuera.mkdir()
        (afuera / "enorme.bin").write_bytes(b"no debe duplicarse")
        crear_union(self.origen / "node_modules", afuera)
        self.assertEqual(self.copiar_y_comparar(), [])
        m = cv.manifiesto(self.destino, "P")
        self.assertEqual(m["P/node_modules"]["tipo"], "enlace")
        self.assertTrue(m["P/node_modules"]["union"])
        self.assertNotIn("P/node_modules/enorme.bin", m)  # no se entró en la unión

    def test_una_union_que_apunta_a_otra_cosa_se_detecta(self) -> None:
        afuera, otro = self.base / "afuera", self.base / "otro"
        afuera.mkdir()
        otro.mkdir()
        crear_union(self.origen / "enlace", afuera)
        cv.copiar_elemento(self.origen, self.destino)
        os.rmdir(self.destino / "enlace")
        crear_union(self.destino / "enlace", otro)
        dif = cv.comparar(cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P"))
        self.assertEqual([d["motivo"] for d in dif], ["el enlace no apunta a lo mismo"])

    def test_borrar_un_arbol_con_una_union_quita_la_union_y_no_toca_lo_de_afuera(self) -> None:
        afuera = self.base / "afuera"
        afuera.mkdir()
        (afuera / "importante.txt").write_bytes(b"no se borra")
        crear_union(self.origen / "enlace", afuera)
        fallos: list[str] = []
        cv.borrar_arbol(self.origen, fallos)
        self.assertEqual(fallos, [])
        self.assertFalse(self.origen.exists())
        self.assertEqual((afuera / "importante.txt").read_bytes(), b"no se borra")


@unittest.skipUnless(puede_crear_enlaces(), "crear enlaces simbólicos exige permiso")
class PruebasEnlaces(Base):
    def test_un_enlace_a_una_carpeta_de_afuera_se_copia_como_enlace_sin_seguirlo(self) -> None:
        afuera = self.base / "afuera"
        afuera.mkdir()
        (afuera / "enorme.bin").write_bytes(b"no debe duplicarse")
        os.symlink(afuera, self.origen / "node_modules", target_is_directory=True)
        self.assertEqual(self.copiar_y_comparar(), [])
        m = cv.manifiesto(self.destino, "P")
        self.assertEqual(m["P/node_modules"]["tipo"], "enlace")
        self.assertNotIn("P/node_modules/enorme.bin", m)  # no se entró en el enlace

    def test_un_enlace_que_apunta_a_otra_cosa_se_detecta(self) -> None:
        afuera, otro = self.base / "afuera", self.base / "otro"
        afuera.mkdir()
        otro.mkdir()
        os.symlink(afuera, self.origen / "enlace", target_is_directory=True)
        cv.copiar_elemento(self.origen, self.destino)
        os.rmdir(self.destino / "enlace") if os.name == "nt" else os.unlink(self.destino / "enlace")
        os.symlink(otro, self.destino / "enlace", target_is_directory=True)
        dif = cv.comparar(cv.manifiesto(self.origen, "P"), cv.manifiesto(self.destino, "P"))
        self.assertEqual([d["motivo"] for d in dif], ["el enlace no apunta a lo mismo"])

    def test_borrar_un_arbol_con_un_enlace_quita_el_enlace_y_no_toca_lo_de_afuera(self) -> None:
        afuera = self.base / "afuera"
        afuera.mkdir()
        (afuera / "importante.txt").write_bytes(b"no se borra")
        os.symlink(afuera, self.origen / "enlace", target_is_directory=True)
        fallos: list[str] = []
        cv.borrar_arbol(self.origen, fallos)
        self.assertEqual(fallos, [])
        self.assertFalse(self.origen.exists())
        self.assertEqual((afuera / "importante.txt").read_bytes(), b"no se borra")


class PruebasBorrado(Base):
    def test_borra_todo_incluidos_los_de_solo_lectura(self) -> None:
        for ruta in (self.origen / "AGENTS.md", self.origen / "docs" / "nota.md"):
            os.chmod(ruta, stat.S_IREAD)
        fallos: list[str] = []
        borrados = cv.borrar_arbol(self.origen, fallos)
        self.assertEqual(fallos, [])
        self.assertFalse(self.origen.exists())
        self.assertEqual(borrados, 7)  # 4 archivos + 3 carpetas

    def test_si_algo_no_se_puede_borrar_lo_dice_y_no_finge(self) -> None:
        from unittest import mock
        fallos: list[str] = []
        original = os.unlink

        def unlink(ruta, *a, **k):
            if str(ruta).endswith("binario.bin"):
                raise PermissionError(13, "Acceso denegado")
            return original(ruta, *a, **k)
        with mock.patch.object(cv.os, "unlink", side_effect=unlink):
            cv.borrar_arbol(self.origen, fallos)
        self.assertTrue(any("binario.bin" in f for f in fallos))
        self.assertTrue((self.origen / "binario.bin").exists())
        self.assertTrue(os.access(self.origen, os.X_OK))  # una carpeta que no se pudo vaciar no queda sin permiso de entrada (en Linux, 0600 se lo quitaba)


if __name__ == "__main__":
    unittest.main()
