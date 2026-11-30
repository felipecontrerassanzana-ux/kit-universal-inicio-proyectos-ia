"""Pruebas de la herramienta para mover un proyecto, con carpetas temporales sintéticas."""

from __future__ import annotations

import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import mover_proyecto as mp  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name).resolve()
        (self.base / "ChatGPT").mkdir()
        (self.base / "Proyectos IA").mkdir()
        self.proyecto = self.base / "ChatGPT" / "Web Demo"
        self.proyecto.mkdir()
        self.antes = str(self.proyecto)
        self.despues = str(self.base / "Proyectos IA" / "Web Demo")
        self.home = self.base / "home"
        self.home.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def escribir(self, ruta: str, texto: str, crudo: bool = False) -> Path:
        destino = self.proyecto / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        if crudo:
            destino.write_bytes(texto.encode("utf-8"))
        else:
            destino.write_text(texto, encoding="utf-8", newline="")
        return destino

    def correr(self, aplicar: bool = False, hacer_mover: bool = False, historicas: bool = False, forzar: bool = False,
               buscar: list[Path] | None = None, antes: str | None = None, despues: str | None = None) -> tuple[list[str], int]:
        return mp.ejecutar(antes or self.antes, despues or self.despues, hacer_mover, aplicar, historicas, forzar,
                           buscar or [], None, self.home)

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.proyecto), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       check=True, capture_output=True)


class PruebasReescritura(Base):
    def test_reescribe_las_cuatro_formas_de_la_ruta(self) -> None:
        barras = self.antes.replace("\\", "/")
        self.escribir("AGENTS.md", f"Ruta: {self.antes}\\Documentos\nOtra: {barras}/x.md\n")
        self.escribir("config.json", '{"ruta": "' + self.antes.replace("\\", "\\\\") + '"}\n')
        self.escribir("enlace.md", f"[a](file:///{quote(barras, safe='/:')}/y.md)\n")
        self.correr(aplicar=True)
        nuevo = self.despues
        self.assertIn(f"Ruta: {nuevo}\\Documentos", (self.proyecto / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertIn(nuevo.replace("\\", "/") + "/x.md", (self.proyecto / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertIn('"' + nuevo.replace("\\", "\\\\") + '"', (self.proyecto / "config.json").read_text(encoding="utf-8"))
        self.assertIn(quote(nuevo.replace("\\", "/"), safe="/:") + "/y.md", (self.proyecto / "enlace.md").read_text(encoding="utf-8"))
        self.assertNotIn("ChatGPT", "".join(p.read_text(encoding="utf-8") for p in self.proyecto.glob("*") if p.is_file()))

    def test_la_simulacion_no_escribe_nada(self) -> None:
        archivo = self.escribir("AGENTS.md", f"Ruta: {self.antes}\n")
        informe, codigo = self.correr()
        self.assertEqual(codigo, 0)
        self.assertIn("Simulación: no se escribió nada", informe[0])
        self.assertIn("1 apariciones", "\n".join(informe))
        self.assertIn("(1 con \\)" if os.sep == "\\" else "(1 con /)", "\n".join(informe))
        self.assertIn(self.antes, archivo.read_text(encoding="utf-8"))

    def test_no_toca_otra_carpeta_cuyo_nombre_empieza_igual(self) -> None:
        archivo = self.escribir("notas.md", f"Otra carpeta: {self.antes}2\\x\nY esta: {self.antes}\\x\n")
        self.correr(aplicar=True)
        texto = archivo.read_text(encoding="utf-8")
        self.assertIn(f"{self.antes}2\\x", texto)
        self.assertIn(f"{self.despues}\\x", texto)

    def test_una_aparicion_seguida_de_un_espacio_y_una_palabra_es_ambigua_y_no_se_reescribe(self) -> None:
        archivo = self.escribir("notas.md", f"Copia en {self.antes} respaldo y {self.antes}.\n")
        informe, _ = self.correr(aplicar=True)
        texto = archivo.read_text(encoding="utf-8")
        self.assertIn(f"Copia en {self.antes} respaldo", texto)
        self.assertIn(f"y {self.despues}.", texto)
        self.assertTrue(any("ambiguas" in linea for linea in informe))

    def test_ignora_mayusculas_de_la_unidad_y_final_de_linea(self) -> None:
        raro = self.antes[0].swapcase() + self.antes[1:]
        archivo = self.escribir("notas.md", f"{raro}\nfin\n")
        self.correr(aplicar=True)
        self.assertEqual(archivo.read_text(encoding="utf-8"), f"{self.despues}\nfin\n")

    def test_las_carpetas_historicas_se_dejan_y_se_reescriben_con_la_opcion(self) -> None:
        archivo = self.escribir("Historico/corte/nota.md", f"Ruta: {self.antes}\\x\n")
        informe, _ = self.correr(aplicar=True)
        self.assertIn(self.antes, archivo.read_text(encoding="utf-8"))
        self.assertTrue(any("carpetas históricas no se tocan" in linea for linea in informe))
        self.correr(aplicar=True, historicas=True)
        self.assertIn(self.despues, archivo.read_text(encoding="utf-8"))

    def test_conserva_saltos_de_linea_y_bom(self) -> None:
        crlf = self.escribir("a.md", f"uno\r\n{self.antes}\r\ntres\r\n")
        bom = self.proyecto / "b.md"
        bom.write_bytes(b"\xef\xbb\xbf" + f"{self.antes}\n".encode("utf-8"))
        self.correr(aplicar=True)
        self.assertEqual(crlf.read_bytes(), f"uno\r\n{self.despues}\r\ntres\r\n".encode("utf-8"))
        self.assertEqual(bom.read_bytes(), b"\xef\xbb\xbf" + f"{self.despues}\n".encode("utf-8"))

    def test_no_toca_binarios_ni_extensiones_desconocidas(self) -> None:
        (self.proyecto / "foto.png").write_bytes(b"\x89PNG\x00\xff" + self.antes.encode("utf-8"))
        (self.proyecto / "datos.bin").write_bytes(self.antes.encode("utf-8"))
        invalido = self.proyecto / "raro.txt"
        invalido.write_bytes(b"\xff\xfe" + self.antes.encode("utf-8"))
        informe, _ = self.correr(aplicar=True)
        self.assertIn(self.antes.encode("utf-8"), (self.proyecto / "foto.png").read_bytes())
        self.assertIn(self.antes.encode("utf-8"), (self.proyecto / "datos.bin").read_bytes())
        self.assertIn(self.antes.encode("utf-8"), invalido.read_bytes())
        self.assertTrue(any("no se pudieron leer como UTF-8" in linea for linea in informe))

    @unittest.skipUnless(os.name == "nt", "las uniones son de Windows")
    def test_un_proyecto_sin_git_no_entra_en_una_union_que_apunta_afuera(self) -> None:
        # En un proyecto sin Git el recorrido era os.walk, que sigue las uniones: podía reescribir archivos de fuera del proyecto
        afuera = self.base / "cache_de_otro_programa"
        afuera.mkdir()
        ajeno = afuera / "config.json"
        ajeno.write_text(f'{{"ruta": "{self.antes.replace(chr(92), "/")}"}}', encoding="utf-8")
        propio = self.escribir("AGENTS.md", f"Ruta: {self.antes}\n")
        subprocess.run(["cmd", "/c", "mklink", "/J", str(self.proyecto / "node_modules"), str(afuera)], check=True, capture_output=True)
        try:
            antes_del_ajeno = ajeno.read_bytes()
            informe, _ = self.correr(aplicar=True)
        finally:
            os.rmdir(self.proyecto / "node_modules")
        self.assertEqual(ajeno.read_bytes(), antes_del_ajeno)  # lo de afuera, intacto
        self.assertIn(self.despues, propio.read_text(encoding="utf-8"))  # lo propio, reescrito
        self.assertNotIn("config.json", "\n".join(informe))

    def test_reescribe_scripts_de_modulos_de_javascript(self) -> None:
        # una prueba sobre un proyecto real dejó sin reescribir tres .mjs: faltaban en la lista de extensiones
        for nombre in ("a.mjs", "b.cjs", "c.tsx"):
            (self.proyecto / nombre).write_text(f'const raiz = "{self.antes}";\n', encoding="utf-8")
        self.correr(aplicar=True)
        for nombre in ("a.mjs", "b.cjs", "c.tsx"):
            self.assertEqual((self.proyecto / nombre).read_text(encoding="utf-8"), f'const raiz = "{self.despues}";\n')

    def test_avisa_de_un_texto_con_extension_desconocida_que_menciona_la_ruta_y_no_lo_toca(self) -> None:
        (self.proyecto / "datos.xyz").write_text(f"ruta: {self.antes}\n", encoding="utf-8")
        (self.proyecto / "foto.png").write_bytes(b"\x89PNG\x00\xff" + self.antes.encode("utf-8"))
        informe, _ = self.correr(aplicar=True)
        self.assertEqual((self.proyecto / "datos.xyz").read_text(encoding="utf-8"), f"ruta: {self.antes}\n")
        texto = "\n".join(informe)
        self.assertIn("extensión que la herramienta no reconoce", texto)
        self.assertIn("datos.xyz", texto)
        self.assertNotIn("foto.png", texto)  # un binario no es texto


class PruebasGitYMover(Base):
    def test_con_cambios_sin_guardar_en_git_se_niega_salvo_con_forzar(self) -> None:
        if not shutil.which("git"):
            self.skipTest("requiere Git")
        self.escribir("AGENTS.md", f"Ruta: {self.antes}\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.escribir("nuevo.md", "sin guardar\n")
        with self.assertRaises(mp.ErrorDeUso):
            self.correr(aplicar=True)
        self.correr(aplicar=True, forzar=True)
        self.assertIn(self.despues, (self.proyecto / "AGENTS.md").read_text(encoding="utf-8"))

    def test_con_git_limpio_aplica_y_no_toca_lo_ignorado(self) -> None:
        if not shutil.which("git"):
            self.skipTest("requiere Git")
        self.escribir(".gitignore", "salidas/\n")
        self.escribir("AGENTS.md", f"Ruta: {self.antes}\n")
        ignorado = self.escribir("salidas/log.md", f"{self.antes}\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.correr(aplicar=True)
        self.assertIn(self.despues, (self.proyecto / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertEqual(ignorado.read_text(encoding="utf-8"), f"{self.antes}\n")

    def test_mover_cambia_la_carpeta_y_reescribe_en_la_nueva_ubicacion(self) -> None:
        self.escribir("AGENTS.md", f"Ruta: {self.antes}\\x\n")
        informe, codigo = self.correr(aplicar=True, hacer_mover=True)
        self.assertEqual(codigo, 0)
        self.assertFalse(self.proyecto.exists())
        nueva = Path(self.despues)
        self.assertEqual((nueva / "AGENTS.md").read_text(encoding="utf-8"), f"Ruta: {self.despues}\\x\n")
        self.assertTrue(any("Carpeta movida" in linea for linea in informe))

    def test_mover_se_niega_si_el_destino_existe_o_sin_aplicar(self) -> None:
        Path(self.despues).mkdir()
        with self.assertRaises(mp.ErrorDeUso):
            self.correr(aplicar=True, hacer_mover=True)
        self.assertTrue(self.proyecto.exists())
        shutil.rmtree(self.despues)
        with self.assertRaises(mp.ErrorDeUso):
            self.correr(aplicar=False, hacer_mover=True)

    def test_revisa_la_carpeta_nueva_si_ya_se_movio_a_mano(self) -> None:
        self.escribir("AGENTS.md", f"Ruta: {self.antes}\n")
        shutil.move(self.antes, self.despues)
        informe, _ = self.correr(aplicar=True)
        self.assertEqual((Path(self.despues) / "AGENTS.md").read_text(encoding="utf-8"), f"Ruta: {self.despues}\n")
        self.assertIn(self.despues, informe[0])


class PruebasInformeYErrores(Base):
    def test_informa_el_historial_de_claude_code_de_la_ruta_antigua_sin_tocarlo(self) -> None:
        historial = self.home / ".claude" / "projects" / mp.codificar_claude(self.antes)
        historial.mkdir(parents=True)
        (historial / "sesion.jsonl").write_text("{}", encoding="utf-8")
        informe, _ = self.correr()
        self.assertTrue(any("Historial de Claude Code: existe" in linea and "1 archivos" in linea for linea in informe))
        self.assertTrue((historial / "sesion.jsonl").exists())

    def test_la_codificacion_del_historial_coincide_con_la_observada(self) -> None:
        self.assertEqual(mp.codificar_claude(r"C:\Users\Persona\Documents\Mis Proyectos\Sitio Demo"),
                         "C--Users-Persona-Documents-Mis-Proyectos-Sitio-Demo")

    def test_sin_historial_lo_dice(self) -> None:
        informe, _ = self.correr()
        self.assertTrue(any("no se encontró uno" in linea for linea in informe))

    def test_informa_otros_proyectos_que_mencionan_la_ruta_sin_modificarlos(self) -> None:
        otros = self.base / "otros"
        vecino = otros / "Vecino"
        vecino.mkdir(parents=True)
        nota = vecino / "nota.md"
        nota.write_text(f"Ver {self.antes}\\x\n", encoding="utf-8")
        (otros / "Limpio").mkdir()
        (otros / "Limpio" / "a.md").write_text("nada\n", encoding="utf-8")
        informe, _ = self.correr(buscar=[otros])
        texto = "\n".join(informe)
        self.assertIn("`Vecino`: 1 referencias", texto)
        self.assertNotIn("`Limpio`", texto)
        self.assertEqual(nota.read_text(encoding="utf-8"), f"Ver {self.antes}\\x\n")

    def test_errores_de_uso(self) -> None:
        with self.assertRaises(mp.ErrorDeUso):
            self.correr(antes="relativa/ruta")
        with self.assertRaises(mp.ErrorDeUso):
            self.correr(despues=self.antes.upper())
        with self.assertRaises(mp.ErrorDeUso):
            mp.ejecutar(str(self.base / "no" / "a"), str(self.base / "no" / "b"), False, False, False, False, [], None, self.home)

    def test_la_orden_sale_con_2_ante_un_error_y_con_0_en_simulacion(self) -> None:
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(mp.main(["relativa", "otra"]), 2)
            self.assertEqual(mp.main([self.antes, self.despues]), 0)


if __name__ == "__main__":
    unittest.main()
