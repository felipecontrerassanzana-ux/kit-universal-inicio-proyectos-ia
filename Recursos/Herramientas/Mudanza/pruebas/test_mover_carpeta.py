"""Pruebas de la herramienta para mover una carpeta que agrupa proyectos, con árboles y un equipo falso temporales."""

from __future__ import annotations

import atexit
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import mover_carpeta as mc  # noqa: E402

_FIJA: Path | None = None  # carpeta temporal con el árbol de ejemplo y su plantilla, compartida por todas las pruebas


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class Base(unittest.TestCase):
    def setUp(self) -> None:
        """Monta el árbol de ejemplo una sola vez por ejecución (con sus repositorios de Git, que son lo caro: cada `git`
        es un proceso) y lo copia en la misma ruta para cada prueba. La ruta no cambia entre pruebas porque los archivos
        guardan rutas absolutas dentro de su texto y de sus commits."""
        global _FIJA
        if _FIJA is None:
            _FIJA = Path(tempfile.mkdtemp()).resolve()
            atexit.register(shutil.rmtree, _FIJA, True)
            self.base = _FIJA / "base"
            self._montar()
            shutil.copytree(self.base, _FIJA / "plantilla", symlinks=True)
        else:
            self.base = _FIJA / "base"
            shutil.copytree(_FIJA / "plantilla", self.base, symlinks=True)
        self._atributos()

    def _atributos(self) -> None:
        self.raiz = self.base / "Proyectos IA"
        self.contenedora = self.raiz / "ChatGPT"
        self.home = self.base / "home"
        self.antes, self.despues = str(self.contenedora), str(self.raiz)
        self.kit = self.contenedora / "Kit"
        self.a = self.contenedora / "Proyecto A"
        self.b = self.contenedora / "Proyecto B"  # sin Git
        self.vecino = self.raiz / "Vecino"
        self.claude = self.home / ".claude" / "projects" / mc.codificar_claude(str(self.a))
        self.reinstalaciones: list[str] = []

    def _montar(self) -> None:
        self.raiz = self.base / "Proyectos IA"
        self.contenedora = self.raiz / "ChatGPT"
        self.contenedora.mkdir(parents=True)
        self.home = self.base / "home"
        (self.home / ".kit-universal").mkdir(parents=True)
        (self.home / ".claude" / "projects").mkdir(parents=True)
        self.antes, self.despues = str(self.contenedora), str(self.raiz)
        self.kit = self.contenedora / "Kit"
        self.git_proyecto(self.kit, f"Kit en {self.kit}\n")
        self.a = self.git_proyecto(self.contenedora / "Proyecto A", f"Ruta: {self.contenedora / 'Proyecto A'}\nKit: {self.kit}\n")
        self.b = self.contenedora / "Proyecto B"  # sin Git
        self.b.mkdir()
        (self.b / "notas.md").write_text(f"Kit: {str(self.kit).replace(chr(92), '/')}\n", encoding="utf-8")
        self.vecino = self.git_proyecto(self.raiz / "Vecino", f"Usa el kit en {self.kit}\n")
        (self.home / ".kit-universal" / "ruta.txt").write_text(str(self.kit).replace("\\", "/") + "\n", encoding="utf-8")
        (self.home / ".kit-universal" / "proyectos.json").write_text(json.dumps(
            {"version": 1, "proyectos": {"abc": {"nombre": "Proyecto A", "rutas": [str(self.a)], "visto": "2026-11-03"}}}), encoding="utf-8")
        self.claude = self.home / ".claude" / "projects" / mc.codificar_claude(str(self.a))
        (self.claude / "memory").mkdir(parents=True)
        (self.claude / "memory" / "feedback.md").write_text("preferencia\n", encoding="utf-8")

    def tearDown(self) -> None:
        def quitar(funcion, camino, *_):
            os.chmod(camino, 0o700)
            funcion(camino)
        shutil.rmtree(self.base, onexc=quitar)

    def git_proyecto(self, carpeta: Path, texto: str) -> Path:
        carpeta.mkdir(parents=True)
        (carpeta / "AGENTS.md").write_text(texto, encoding="utf-8", newline="")
        for orden in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "base"]):
            subprocess.run(["git", "-C", str(carpeta), "-c", "user.name=t", "-c", "user.email=t@t", *orden], check=True, capture_output=True)
            if orden[0] == "init":
                # Para que la copia de la plantilla (otro inodo y otro ctime) no obligue a Git a reescribir su índice al primer
                # `status`, lo que cambiaría archivos de `.git` que las pruebas comparan: se compara solo tamaño y fecha.
                with open(carpeta / ".git" / "config", "a", encoding="utf-8", newline="\n") as f:
                    f.write("[core]\n\tcheckStat = minimal\n\ttrustctime = false\n")
        return carpeta

    def correr(self, antes=None, despues=None, aplicar=False, **opciones):
        argumentos = dict(forzar=False, vecinos=True, historicas=False, reinstalar=True, comprobar_uso=False, modo="mover", solo=None, avance=None)
        argumentos.update(opciones)
        return mc.ejecutar(antes or self.antes, despues or self.despues, aplicar, argumentos["forzar"], argumentos["vecinos"],
                           argumentos["historicas"], argumentos["reinstalar"], self.home,
                           lambda kit: self.reinstalaciones.append(kit) or [f"reinstalado desde {kit}"], comprobar_uso=argumentos["comprobar_uso"], modo=argumentos["modo"], registro=self.base / "registros", solo=argumentos["solo"], avance=argumentos["avance"])


class PruebasFusionar(Base):
    def test_la_simulacion_no_escribe_nada_y_dice_que_haria(self) -> None:
        antes_del_arbol = sorted(str(p.relative_to(self.base)) for p in self.base.rglob("*") if ".git" not in p.parts)
        informe, codigo = self.correr()
        self.assertEqual(codigo, 0)
        self.assertEqual(sorted(str(p.relative_to(self.base)) for p in self.base.rglob("*") if ".git" not in p.parts), antes_del_arbol)
        texto = "\n".join(informe)
        self.assertIn("Simulación: no se escribió nada", texto)
        self.assertIn("Proyecto A:", texto)
        self.assertIn("Vecino (vecino):", texto)
        self.assertIn("1 carpetas de `~/.claude/projects/` pasan", texto)
        self.assertEqual(self.reinstalaciones, [])
        self.assertIn(str(self.kit), (self.a / "AGENTS.md").read_text(encoding="utf-8"))

    def test_aplicar_mueve_reescribe_y_actualiza_el_equipo(self) -> None:
        informe, codigo = self.correr(aplicar=True)
        self.assertEqual(codigo, 0, informe)
        for nombre in ("Kit", "Proyecto A", "Proyecto B"):
            self.assertTrue((self.raiz / nombre).is_dir(), nombre)
        self.assertFalse(self.contenedora.exists())
        nuevo_kit = str(self.raiz / "Kit")
        self.assertEqual((self.raiz / "Proyecto A" / "AGENTS.md").read_text(encoding="utf-8"),
                         f"Ruta: {self.raiz / 'Proyecto A'}\nKit: {nuevo_kit}\n")
        self.assertEqual((self.raiz / "Proyecto B" / "notas.md").read_text(encoding="utf-8"), f"Kit: {nuevo_kit.replace(chr(92), '/')}\n")
        self.assertEqual(self.vecino.joinpath("AGENTS.md").read_text(encoding="utf-8"), f"Usa el kit en {nuevo_kit}\n")
        self.assertEqual((self.home / ".kit-universal" / "ruta.txt").read_text(encoding="utf-8").strip(), nuevo_kit.replace("\\", "/"))
        registro = json.loads((self.home / ".kit-universal" / "proyectos.json").read_text(encoding="utf-8"))
        self.assertEqual(registro["proyectos"]["abc"]["rutas"], [str(self.raiz / "Proyecto A")])
        self.assertEqual(self.reinstalaciones, [nuevo_kit.replace("\\", "/")])

    def test_mueve_la_memoria_automatica_de_claude_a_la_ruta_nueva(self) -> None:
        self.correr(aplicar=True)
        nueva = self.home / ".claude" / "projects" / mc.codificar_claude(str(self.raiz / "Proyecto A"))
        self.assertEqual((nueva / "memory" / "feedback.md").read_text(encoding="utf-8"), "preferencia\n")
        self.assertFalse(self.claude.exists())

    def test_choque_de_nombres_no_toca_nada(self) -> None:
        (self.raiz / "Kit").mkdir()
        with self.assertRaises(mc.ErrorDeUso) as e:
            self.correr(aplicar=True)
        self.assertIn("Kit", str(e.exception))
        self.assertTrue((self.contenedora / "Proyecto A").is_dir())
        self.assertIn(str(self.kit), (self.a / "AGENTS.md").read_text(encoding="utf-8"))

    def test_cambios_sin_guardar_exigen_forzar_y_la_simulacion_los_lista(self) -> None:
        (self.a / "pendiente.md").write_text("x\n", encoding="utf-8")
        informe, _ = self.correr()
        self.assertIn("Con cambios sin guardar en Git (1): Proyecto A", "\n".join(informe))
        with self.assertRaises(mc.ErrorDeUso):
            self.correr(aplicar=True)
        self.assertTrue(self.contenedora.exists())
        self.correr(aplicar=True, forzar=True)
        self.assertTrue((self.raiz / "Proyecto A" / "pendiente.md").exists())

    def test_un_repositorio_con_cambios_dentro_de_una_carpeta_que_agrupa_tambien_se_avisa(self) -> None:
        interno = self.git_proyecto(self.raiz / "Agrupa" / "Interno", f"Kit: {self.kit}\n")  # la carpeta Agrupa no tiene Git
        (interno / "pendiente.md").write_text("x\n", encoding="utf-8")
        informe, _ = self.correr()
        self.assertIn("Agrupa/Interno (vecino)", "\n".join(informe))
        with self.assertRaises(mc.ErrorDeUso):
            self.correr(aplicar=True)

    def test_sin_vecinos_no_los_revisa(self) -> None:
        self.correr(aplicar=True, vecinos=False)
        self.assertIn(str(self.kit), self.vecino.joinpath("AGENTS.md").read_text(encoding="utf-8"))

    def test_no_reinstalar_lo_omite(self) -> None:
        informe, _ = self.correr(aplicar=True, reinstalar=False)
        self.assertEqual(self.reinstalaciones, [])
        self.assertIn("omitido por --no-reinstalar", "\n".join(informe))

    def test_el_claude_md_global_se_reescribe_y_lo_que_queda_se_informa(self) -> None:
        archivo = self.home / ".claude" / "CLAUDE.md"
        archivo.write_text(f"Kit: {self.kit}\nOtro: {self.contenedora} Proyectos\n", encoding="utf-8")  # la segunda es ambigua: no se reescribe
        informe, _ = self.correr(aplicar=True)
        texto = "\n".join(informe)
        self.assertIn("~/.claude/CLAUDE.md: 1 rutas reescritas", texto)
        self.assertIn("~/.claude/CLAUDE.md sigue mencionando la ruta antigua 1 veces", texto)
        self.assertEqual(archivo.read_text(encoding="utf-8"), f"Kit: {self.raiz / 'Kit'}\nOtro: {self.contenedora} Proyectos\n")


class PruebasRenombrar(Base):
    def test_si_el_destino_no_existe_renombra_la_carpeta(self) -> None:
        nuevo = self.raiz / "Proyectos"
        informe, codigo = self.correr(despues=str(nuevo), aplicar=True)
        self.assertEqual(codigo, 0, informe)
        self.assertTrue((nuevo / "Proyecto A").is_dir())
        self.assertFalse(self.contenedora.exists())
        self.assertEqual((nuevo / "Proyecto A" / "AGENTS.md").read_text(encoding="utf-8"),
                         f"Ruta: {nuevo / 'Proyecto A'}\nKit: {nuevo / 'Kit'}\n")
        self.assertEqual(self.vecino.joinpath("AGENTS.md").read_text(encoding="utf-8"), f"Usa el kit en {nuevo / 'Kit'}\n")

    def test_intercambiar_antes_y_despues_deshace_un_renombrado(self) -> None:
        nuevo = self.raiz / "Proyectos"
        originales = {p: p.read_bytes() for p in (self.a / "AGENTS.md", self.kit / "AGENTS.md", self.b / "notas.md", self.vecino / "AGENTS.md")}
        self.correr(despues=str(nuevo), aplicar=True)
        # tras aplicar, los proyectos quedan con cambios sin guardar (las rutas reescritas): para deshacer hace falta --forzar
        with self.assertRaises(mc.ErrorDeUso):
            self.correr(antes=str(nuevo), despues=self.antes, aplicar=True)
        self.correr(antes=str(nuevo), despues=self.antes, aplicar=True, forzar=True)
        self.assertTrue(self.contenedora.is_dir())
        for ruta, bytes_originales in originales.items():
            self.assertEqual(ruta.read_bytes(), bytes_originales, ruta)
        registro = json.loads((self.home / ".kit-universal" / "proyectos.json").read_text(encoding="utf-8"))
        self.assertEqual(registro["proyectos"]["abc"]["rutas"], [str(self.a)])
        self.assertTrue(self.claude.is_dir())


class PruebasUso(Base):
    def bloquear(self, *nombres: str):
        """Hace que el sistema «no deje» renombrar esas carpetas, como hace Windows con una carpeta en uso."""
        original = os.rename

        def rename(origen, destino, *a, **k):
            if Path(origen).name in nombres:
                raise PermissionError(13, "Acceso denegado", str(origen))
            return original(origen, destino, *a, **k)
        return mock.patch.object(mc.os, "rename", side_effect=rename)

    def test_sin_nada_en_uso_dice_listo_y_no_deja_rastro(self) -> None:
        antes_del_arbol = sorted(str(p.relative_to(self.base)) for p in self.base.rglob("*") if ".git" not in p.parts)
        informe, codigo = self.correr(comprobar_uso=True)
        texto = chr(10).join(informe)
        self.assertEqual(codigo, 0)
        self.assertIn("En uso: ninguna de las carpetas a mover.", texto)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")
        self.assertEqual(sorted(str(p.relative_to(self.base)) for p in self.base.rglob("*") if ".git" not in p.parts), antes_del_arbol)
        self.assertNotIn(mc.SONDA, texto.replace("la comprobación de uso renombra", ""))

    def test_una_carpeta_en_uso_se_nombra_y_la_simulacion_dice_que_no_esta_lista(self) -> None:
        with self.bloquear("Proyecto A"):
            informe, _ = self.correr(comprobar_uso=True)
        texto = chr(10).join(informe)
        self.assertIn("En uso (Windows no las deja mover): Proyecto A", texto)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: NO (hay carpetas en uso)")
        self.assertTrue((self.contenedora / "Proyecto A").is_dir())  # nada quedó con el nombre de la sonda
        self.assertFalse(any(p.name.endswith(mc.SONDA) for p in self.base.rglob("*")))

    def test_aplicar_con_algo_en_uso_se_niega_antes_de_mover_nada(self) -> None:
        with self.bloquear("Proyecto B"):
            with self.assertRaises(mc.ErrorDeUso) as e:
                self.correr(aplicar=True)
        self.assertIn("Proyecto B", str(e.exception))
        self.assertIn("no se movió nada", str(e.exception))
        for nombre in ("Kit", "Proyecto A", "Proyecto B"):
            self.assertTrue((self.contenedora / nombre).is_dir(), nombre)
        self.assertIn(str(self.kit), (self.a / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertEqual(self.reinstalaciones, [])

    def test_la_carpeta_contenedora_en_uso_tambien_se_detecta_al_fusionar(self) -> None:
        with self.bloquear("ChatGPT"):
            informe, _ = self.correr(comprobar_uso=True)
        self.assertIn("En uso (Windows no las deja mover): ChatGPT", chr(10).join(informe))

    def test_cambios_sin_guardar_sin_forzar_tampoco_es_listo(self) -> None:
        (self.a / "pendiente.md").write_text("x" + chr(10), encoding="utf-8")
        informe, _ = self.correr(comprobar_uso=True)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: NO (hay proyectos con cambios sin guardar y no se pidió --forzar)")
        informe, _ = self.correr(comprobar_uso=True, forzar=True)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")

    def test_un_resto_de_una_sonda_anterior_se_avisa_y_no_se_pisa(self) -> None:
        (self.contenedora / ("Kit" + mc.SONDA)).mkdir()
        informe, _ = self.correr(comprobar_uso=True)
        self.assertIn("ya existe Kit" + mc.SONDA, chr(10).join(informe))

    @unittest.skipUnless(os.name == "nt", "el bloqueo por carpeta en uso es de Windows")
    def test_en_windows_una_carpeta_con_un_archivo_abierto_adentro_esta_en_uso(self) -> None:
        with open(self.a / "AGENTS.md", "r", encoding="utf-8"):
            informe, _ = self.correr(comprobar_uso=True)
        self.assertIn("Proyecto A", chr(10).join(l for l in informe if l.startswith("En uso (")))
        self.assertTrue(informe[-1].startswith("LISTO_PARA_MOVER: NO"))
        self.assertTrue((self.contenedora / "Proyecto A" / "AGENTS.md").is_file())


    @unittest.skipUnless(os.name == "nt", "el bloqueo por carpeta en uso es de Windows")
    def test_en_windows_un_programa_con_la_carpeta_como_carpeta_de_trabajo_la_bloquea(self) -> None:
        # lo que hace una ventana de VS Code o una sesión de Claude Code abierta en un proyecto
        proceso = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"], cwd=self.b)
        try:
            informe, _ = self.correr(comprobar_uso=True)
            self.assertIn("Proyecto B", chr(10).join(l for l in informe if l.startswith("En uso (")))
            with self.assertRaises(mc.ErrorDeUso):
                self.correr(aplicar=True)
            self.assertTrue(self.b.is_dir())
        finally:
            proceso.kill()
            proceso.wait()
        informe, _ = self.correr(comprobar_uso=True)  # al cerrar el programa, ya no hay bloqueo
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")


class PruebasRechazos(Base):
    def test_rechaza_lo_que_no_se_puede_hacer(self) -> None:
        for antes, despues in ((str(self.base / "no_existe"), str(self.raiz)), (self.antes, self.antes),
                               (self.antes, str(self.contenedora / "dentro")), ("relativa", self.despues)):
            with self.assertRaises(mc.ErrorDeUso, msg=(antes, despues)):
                self.correr(antes=antes, despues=despues)

    def test_el_destino_que_es_un_archivo_se_rechaza(self) -> None:
        archivo = self.base / "archivo.txt"
        archivo.write_text("x", encoding="utf-8")
        with self.assertRaises(mc.ErrorDeUso):
            self.correr(despues=str(archivo))

    def test_la_orden_sale_con_2_si_no_puede_y_con_0_en_simulacion(self) -> None:
        for argumentos, esperado in (([str(self.base / "no_existe"), self.despues], 2), ([self.antes, self.despues], 0)):
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                codigo = mc.main(argumentos) if esperado == 2 else mc.ejecutar(self.antes, self.despues, False, False, True, False, True, self.home)[1]
            self.assertEqual(codigo, esperado)

    def test_reubicar_conserva_el_estilo_de_las_barras_y_distingue_prefijos(self) -> None:
        self.assertEqual(mc.reubicar(self.antes + os.sep + "X", self.antes, self.despues), os.path.join(self.despues, "X"))
        self.assertIsNone(mc.reubicar(self.antes + "2" + os.sep + "X", self.antes, self.despues))
        self.assertEqual(mc.con_el_estilo_de("C:/a/b", "C:\\a\\c"), "C:/a/c")
        self.assertEqual(mc.con_el_estilo_de("C:\\a\\b", "C:\\a\\c"), "C:\\a\\c")


if __name__ == "__main__":
    unittest.main()


class EquipoTandaDos(unittest.TestCase):
    def test_carpeta_y_ganchos_con_respaldo(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            base = home / ".kit-universal"
            base.mkdir()
            (base / "carpeta_proyectos.txt").write_text("C:/antes\n", encoding="utf-8")
            mc.actualizar_kit_universal(home, "C:/antes", "C:/despues", True)
            self.assertIn("despues", (base / "carpeta_proyectos.txt").read_text())
            ruta = home / ".codex/hooks.json"
            ruta.parent.mkdir()
            original = json.dumps({"command": "python C:/antes/kit/aviso.py"}).encode()
            ruta.write_bytes(original)
            mc.reescribir_equipo_de_claude(home, "C:/antes", "C:/despues", True, home / "equipo/claude")
            self.assertIn("despues", json.loads(ruta.read_text())["command"])
            self.assertEqual((home / "equipo/codex/hooks.json").read_bytes(), original)

    def test_reinstala_solo_aplicacion_preexistente(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            skill = home / ".agents/skills/kit-retomar/SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text("<!-- kit-universal:adaptador-claude-code -->")
            with mock.patch.object(Path, "is_file", return_value=True), mock.patch.object(mc.subprocess, "run") as run:
                run.return_value.returncode = 0
                mc.reinstalar_comandos(str(home), home)
                self.assertEqual(run.call_count, 1)
                self.assertIn("codex", run.call_args.args[0])
