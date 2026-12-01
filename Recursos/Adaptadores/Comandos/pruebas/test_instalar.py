"""Pruebas del instalador sobre una carpeta de skills temporal."""

from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import instalar  # noqa: E402


def ejecutar(*argumentos: str, interactivo: bool = False) -> tuple[int, str]:
    salida = io.StringIO()
    # Nunca se pregunta de verdad por los módulos de Python: una prueba no debe esperar una respuesta en la terminal.
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida), \
            mock.patch.object(instalar, "es_interactivo", lambda: interactivo):
        codigo = instalar.main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasInstalador(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.destino = Path(self._tmp.name) / "skills"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_instala_todas_y_sustituye_la_ruta(self) -> None:
        codigo, texto = ejecutar("--destino", str(self.destino))
        self.assertEqual(codigo, 0, texto)
        nombres = [p.name for p in instalar.skills_del_kit()]
        self.assertGreaterEqual(len(nombres), 6)
        for nombre in nombres:
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            self.assertNotIn(instalar.MARCADOR_RUTA, contenido)
            self.assertIn(instalar.MARCA, contenido)
            self.assertTrue(contenido.startswith("---\nname: " + nombre + "\n"))

    def test_las_rutas_instaladas_existen(self) -> None:
        import re

        ejecutar("--destino", str(self.destino))
        raiz = instalar.RAIZ_KIT.as_posix()
        for nombre in (p.name for p in instalar.skills_del_kit()):
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            for ruta in re.findall(re.escape(raiz) + r"[^`\"\s]*", contenido):
                self.assertTrue(Path(ruta).exists(), f"{nombre}: no existe {ruta}")

    def test_deja_la_ubicacion_del_kit_para_los_proyectos(self) -> None:
        archivo = Path(self._tmp.name) / "datos" / "ruta.txt"
        codigo, texto = ejecutar("--destino", str(self.destino), "--archivo-ruta", str(archivo))
        self.assertEqual(codigo, 0, texto)
        self.assertEqual(archivo.read_bytes(), (instalar.RAIZ_KIT.as_posix() + "\n").encode("utf-8"))

    def test_con_destino_y_sin_archivo_de_ruta_no_toca_la_carpeta_personal(self) -> None:
        archivo = Path(self._tmp.name) / "personal" / "ruta.txt"
        original = instalar.ARCHIVO_RUTA
        instalar.ARCHIVO_RUTA = archivo
        try:
            ejecutar("--destino", str(self.destino))
        finally:
            instalar.ARCHIVO_RUTA = original
        self.assertFalse(archivo.exists())

    def test_sin_destino_usa_la_carpeta_personal_y_simular_no_escribe(self) -> None:
        archivo = Path(self._tmp.name) / "personal" / "ruta.txt"
        original = instalar.ARCHIVO_RUTA
        instalar.ARCHIVO_RUTA = archivo
        try:
            self.assertEqual(ejecutar("--simular")[0], 0)
            self.assertFalse(archivo.exists())
        finally:
            instalar.ARCHIVO_RUTA = original

    def test_versiones_avisa_si_la_ubicacion_falta_o_es_de_otra_copia(self) -> None:
        archivo = Path(self._tmp.name) / "ruta.txt"
        ejecutar("--destino", str(self.destino))
        _, texto = ejecutar("--destino", str(self.destino), "--archivo-ruta", str(archivo), "--versiones")
        self.assertIn("Falta la ubicación del kit", texto)
        archivo.write_text("C:/otra/copia" + "\n", encoding="utf-8")
        _, texto = ejecutar("--destino", str(self.destino), "--archivo-ruta", str(archivo), "--versiones")
        self.assertIn("otra copia del kit", texto)
        ejecutar("--destino", str(self.destino), "--archivo-ruta", str(archivo))
        _, texto = ejecutar("--destino", str(self.destino), "--archivo-ruta", str(archivo), "--versiones")
        self.assertNotIn("Falta la ubicación", texto)
        self.assertNotIn("otra copia del kit", texto)

    def test_simular_no_escribe(self) -> None:
        codigo, _ = ejecutar("--destino", str(self.destino), "--simular")
        self.assertEqual(codigo, 0)
        self.assertFalse(self.destino.exists())

    def test_no_pisa_una_skill_ajena(self) -> None:
        ajena = self.destino / "kit-cierre" / "SKILL.md"
        ajena.parent.mkdir(parents=True)
        ajena.write_text("---\nname: kit-cierre\n---\nmía\n", encoding="utf-8")
        codigo, texto = ejecutar("--destino", str(self.destino))
        self.assertEqual(codigo, 1)
        self.assertIn("OMITIDO", texto)
        self.assertEqual(ajena.read_text(encoding="utf-8"), "---\nname: kit-cierre\n---\nmía\n")

    def test_desinstalar_retira_solo_las_del_kit(self) -> None:
        ejecutar("--destino", str(self.destino))
        otra = self.destino / "otra" / "SKILL.md"
        otra.parent.mkdir(parents=True)
        otra.write_text("x", encoding="utf-8")
        codigo, _ = ejecutar("--destino", str(self.destino), "--desinstalar")
        self.assertEqual(codigo, 0)
        self.assertTrue(otra.exists())
        self.assertFalse((self.destino / "kit-cierre").exists())

    def test_kit_invalido_se_rechaza(self) -> None:
        codigo, _ = ejecutar("--destino", str(self.destino), "--kit", str(self._tmp.name))
        self.assertEqual(codigo, 2)


class PruebasOtrasAplicaciones(unittest.TestCase):
    def test_todos_los_comandos_instalados_exigen_pruebas_locales_en_tres_perfiles(self):
        for app in ("claude-code", "codex", "opencode"):
            destino = self.destino / app
            codigo, salida = ejecutar("--aplicacion", app, "--destino", str(destino))
            self.assertEqual(codigo, 0, salida)
            for carpeta in instalar.skills_del_kit():
                with self.subTest(aplicacion=app, comando=carpeta.name):
                    texto = (destino / carpeta.name / "SKILL.md").read_text(encoding="utf-8")
                    self.assertEqual(texto.count("Pruebas solo locales en todos los proyectos"), 1)
                    self.assertIn("No crear, activar, lanzar ni reintentar pruebas en GitHub Actions", texto)
                    self.assertIn("disparadores automáticos", texto)
                    self.assertIn("o detener la operación e informar", texto)
                    self.assertIn("No exigir CI remoto", texto)

    def test_perfil_cobertura_codex_no_promete_opencode(self):
        carpeta = next(iter(instalar.skills_del_kit()))
        codex = instalar.contenido_para(carpeta, "codex", "KIT", "3.27.1")
        opencode = instalar.contenido_para(carpeta, "opencode", "KIT", "3.27.1")
        claude = instalar.contenido_para(carpeta, "claude-code", "KIT", "3.27.1")
        self.assertIn("valida el proyecto", codex)
        self.assertIn("resultado completo", codex)
        self.assertNotIn("aún no tiene lector", codex)
        self.assertIn("aún no tiene lector compatible", opencode)
        self.assertIn("Solo con Claude Code y un registro identificado", claude)

    """Versión para ChatGPT Codex y OpenCode: sin lo propio de Claude Code."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.destino = Path(self._tmp.name) / "skills"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def instalar(self, aplicacion: str = "codex") -> None:
        codigo, texto = ejecutar("--aplicacion", aplicacion, "--destino", str(self.destino))
        self.assertEqual(codigo, 0, texto)

    def test_sin_texto_propio_de_claude_code(self) -> None:
        self.instalar()
        for nombre in (p.name for p in instalar.skills_del_kit()):
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            sin_frases = contenido
            for frase in instalar.FRASES_CON_CLAUDE_CODE:
                sin_frases = sin_frases.replace(frase, "")
            for propio in ("Claude Code", "$ARGUMENTS", "`/kit-", "/model", "MODELOS.md", ".claude/settings.json",
                           "disable-model-invocation", "argument-hint", "RUTA_DEL_KIT"):
                self.assertNotIn(propio, sin_frases, f"{nombre}: queda {propio}")
            self.assertIn(instalar.MARCA, contenido)

    def test_la_condicion_de_claude_code_se_conserva_en_las_otras_aplicaciones(self) -> None:
        """El CLAUDE.md de respaldo se propone solo si el proyecto se usa con Claude Code; la frase no debe volverse «esta aplicación»."""
        self.instalar("opencode")
        for nombre in ("kit-adoptar", "kit-recibir", "kit-iniciar"):
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("se usa o se usará con Claude Code", contenido, nombre)
            self.assertNotIn("se usa o se usará con esta aplicación", contenido, nombre)

    def test_cabecera_valida_con_metadatos_de_opencode(self) -> None:
        import re

        self.instalar("opencode")
        for nombre in (p.name for p in instalar.skills_del_kit()):
            self.assertRegex(nombre, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            cabecera = contenido.split("\n---\n", 1)[0]
            self.assertTrue(cabecera.startswith("---\nname: " + nombre + "\ndescription: "), nombre)
            self.assertNotIn("opencode/slash", cabecera)
            self.assertIn('opencode/autoinvoke: "false"', cabecera)
            self.assertEqual(len(re.findall(r"^Nivel de modelo: ", contenido, re.MULTILINE)), 1, nombre)
            self.assertIn("NIVELES_DE_MODELO.md", contenido, nombre)
            self.assertIn("modo reducido", contenido, nombre)
            self.assertIn("AVISO DEL KIT: el modelo en uso en esta sesión es", contenido, nombre)
        cierre = (self.destino / "kit-cierre" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("cliente actual", cierre)
        self.assertTrue((instalar.ORIGEN.parent.parent / "NIVELES_DE_MODELO.md").is_file())

    def test_los_comandos_de_entrada_comprueban_la_carpeta_y_no_inventan(self) -> None:
        """Casos C-17 y C-18: una carpeta que agrupa, nombres derivados del mantenimiento, datos supuestos y turnos cortados."""
        self.instalar("opencode")
        for nombre in ("kit-adoptar", "kit-recibir", "kit-iniciar"):
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("la carpeta de trabajo es la de un solo proyecto", contenido, nombre)
            self.assertIn("queda como pendiente y no se supone", contenido, nombre)
            self.assertIn("03_ESTRUCTURA_BASE_CARPETAS.md", contenido, nombre)
            self.assertIn("en ese mismo turno", contenido, nombre)

    def test_codex_no_los_ejecuta_por_su_cuenta(self) -> None:
        self.instalar()
        for nombre in (p.name for p in instalar.skills_del_kit()):
            yaml = self.destino / nombre / "agents" / "openai.yaml"
            self.assertEqual(yaml.read_text(encoding="utf-8"), "policy:\n  allow_implicit_invocation: false\n")

    def test_los_destinos_por_defecto_no_colisionan_y_conservan_sus_perfiles(self) -> None:
        casa = Path(self._tmp.name)
        destinos = {"claude-code": casa / ".claude" / "skills", "codex": casa / ".agents" / "skills",
                    "opencode": casa / ".config" / "opencode" / "skills"}
        self.assertEqual(len(set(instalar.APLICACIONES.values())), 3)
        self.assertEqual(instalar.APLICACIONES["opencode"].parts[-3:], (".config", "opencode", "skills"))
        with mock.patch.object(instalar, "APLICACIONES", destinos), \
                mock.patch.object(instalar, "ARCHIVO_RUTA", casa / "ruta.txt"):
            for app in ("codex", "opencode", "codex", "opencode"):
                codigo, texto = ejecutar("--aplicacion", app)
                self.assertEqual(codigo, 0, texto)
        for nombre in (p.name for p in instalar.skills_del_kit()):
            codex = destinos["codex"] / nombre / "SKILL.md"
            opencode = destinos["opencode"] / nombre / "SKILL.md"
            self.assertIn("--aplicacion codex", codex.read_text(encoding="utf-8"))
            self.assertNotIn("opencode/autoinvoke", codex.read_text(encoding="utf-8"))
            self.assertIn("--aplicacion opencode", opencode.read_text(encoding="utf-8"))
            self.assertIn("opencode/autoinvoke", opencode.read_text(encoding="utf-8"))
            self.assertTrue((codex.parent / "agents" / "openai.yaml").is_file())
            self.assertFalse((opencode.parent / "agents" / "openai.yaml").exists())

    def test_opencode_retira_solo_el_yaml_que_instalo_el_kit(self) -> None:
        self.instalar("codex")
        propio = self.destino / "kit-retomar" / "agents" / "openai.yaml"
        ajeno = self.destino / "kit-cierre" / "agents" / "openai.yaml"
        ajeno.write_text("policy: propia\n", encoding="utf-8")
        self.instalar("opencode")
        self.assertFalse(propio.exists())
        self.assertEqual(ajeno.read_text(encoding="utf-8"), "policy: propia\n")

    def test_codex_y_opencode_abren_la_conversacion_con_new(self) -> None:
        """Caso C-46: en la app de Codex no hay /clear; /new abre una conversación nueva (también en OpenCode)."""
        self.instalar()
        contenido = (self.destino / "kit-cierre" / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("`/clear`", contenido)
        self.assertIn("cliente actual", contenido)

    def test_las_rutas_instaladas_existen(self) -> None:
        import re

        self.instalar()
        raiz = instalar.RAIZ_KIT.as_posix()
        for nombre in (p.name for p in instalar.skills_del_kit()):
            contenido = (self.destino / nombre / "SKILL.md").read_text(encoding="utf-8")
            for ruta in re.findall(re.escape(raiz) + r"[^`\"\s]*", contenido):
                self.assertTrue(Path(ruta).exists(), f"{nombre}: no existe {ruta}")

    def test_desinstalar_retira_tambien_el_archivo_de_codex(self) -> None:
        self.instalar()
        codigo, _ = ejecutar("--aplicacion", "codex", "--destino", str(self.destino), "--desinstalar")
        self.assertEqual(codigo, 0)
        self.assertFalse((self.destino / "kit-cierre").exists())


class PruebasVersionYObsoletos(unittest.TestCase):
    """La versión del kit escrita en cada comando y el retiro de los que ya no existen."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.destino = Path(self._tmp.name) / "skills"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_la_version_del_readme_se_lee(self) -> None:
        version = instalar.version_del_kit(instalar.RAIZ_KIT)
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")

    def test_sin_readme_la_version_es_desconocida(self) -> None:
        self.assertEqual(instalar.version_del_kit(Path(self._tmp.name)), "desconocida")

    def test_cada_comando_instalado_lleva_la_version(self) -> None:
        version = instalar.version_del_kit(instalar.RAIZ_KIT)
        for aplicacion in ("claude-code", "codex"):
            destino = self.destino / aplicacion
            ejecutar("--aplicacion", aplicacion, "--destino", str(destino))
            for nombre in (p.name for p in instalar.skills_del_kit()):
                archivo = destino / nombre / "SKILL.md"
                contenido = archivo.read_text(encoding="utf-8")
                self.assertEqual(contenido.count(instalar.MARCA_VERSION), 1, f"{aplicacion}/{nombre}")
                self.assertEqual(instalar.version_instalada(archivo), version)
                self.assertTrue(contenido.startswith("---\nname: " + nombre + "\n"))

    def test_versiones_avisa_de_los_que_quedaron_atras(self) -> None:
        ejecutar("--destino", str(self.destino))
        _, texto = ejecutar("--destino", str(self.destino), "--versiones")
        self.assertNotIn("no coinciden", texto)
        viejo = self.destino / "kit-cierre" / "SKILL.md"
        viejo.write_text(viejo.read_text(encoding="utf-8").replace(instalar.MARCA_VERSION, "<!-- x ", 1), encoding="utf-8")
        _, texto = ejecutar("--destino", str(self.destino), "--versiones")
        self.assertIn("sin versión", texto)
        self.assertIn("1 no coinciden", texto)

    def crear_obsoleto(self, con_marca: bool) -> Path:
        ejecutar("--aplicacion", "codex", "--destino", str(self.destino))
        obsoleto = self.destino / "kit-viejo" / "SKILL.md"
        obsoleto.parent.mkdir(parents=True)
        obsoleto.write_text("---\nname: kit-viejo\n---\n" + (instalar.MARCA if con_marca else "ajena") + "\n", encoding="utf-8")
        (obsoleto.parent / "agents").mkdir()
        (obsoleto.parent / "agents" / "openai.yaml").write_text(instalar.OPENAI_YAML, encoding="utf-8")
        return obsoleto

    def test_retira_el_obsoleto_con_marca_y_deja_los_vigentes(self) -> None:
        obsoleto = self.crear_obsoleto(True)
        codigo, texto = ejecutar("--destino", str(self.destino), "--retirar-obsoletos")
        self.assertEqual(codigo, 0, texto)
        self.assertFalse(obsoleto.parent.exists())
        for nombre in (p.name for p in instalar.skills_del_kit()):
            self.assertTrue((self.destino / nombre / "SKILL.md").is_file(), nombre)

    def test_no_retira_lo_ajeno(self) -> None:
        ajeno = self.crear_obsoleto(False)
        ejecutar("--destino", str(self.destino), "--retirar-obsoletos")
        self.assertTrue(ajeno.is_file())

    def test_en_simulacion_no_retira(self) -> None:
        propio = self.crear_obsoleto(True)
        ejecutar("--destino", str(self.destino), "--retirar-obsoletos", "--simular")
        self.assertTrue(propio.is_file())

    def test_sin_carpeta_de_destino_no_falla(self) -> None:
        codigo, texto = ejecutar("--destino", str(self.destino), "--retirar-obsoletos")
        self.assertEqual(codigo, 0, texto)
        self.assertIn("No hay comandos obsoletos", texto)


class PruebasModulosDelKit(unittest.TestCase):
    """Los módulos de Python del kit (PyMuPDF y Pillow, DK-057) se dejan instalados al instalar el kit."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.destino = Path(self._tmp.name) / "skills"

    def correr(self, *extra: str, faltan: list[str], retorno_pip: int = 0, interactivo: bool = False,
               respuesta: str = "n") -> tuple[int, str, list[list[str]]]:
        llamadas: list[list[str]] = []
        lista = [{"modulo": p, "paquete": p, "para": f"usar {p}"} for p in faltan]

        def falso_run(orden: list[str], **_: object) -> subprocess.CompletedProcess:
            llamadas.append(orden)
            return subprocess.CompletedProcess(orden, retorno_pip)

        def falso_faltantes(_kit: Path) -> list[dict[str, str]]:
            # Tras un pip que terminó bien, ya no falta ninguno.
            return [] if (llamadas and retorno_pip == 0) else lista

        with mock.patch.object(instalar, "modulos_faltantes", falso_faltantes), \
                mock.patch.object(instalar.subprocess, "run", falso_run), \
                mock.patch("builtins.input", lambda _msg="": respuesta):
            codigo, texto = ejecutar("--destino", str(self.destino), *extra, interactivo=interactivo)
        return codigo, texto, llamadas

    def test_la_lista_unica_trae_pymupdf_y_pillow(self) -> None:
        self.assertEqual(["pymupdf", "pillow"], [m["paquete"] for m in instalar.modulos_requeridos(instalar.RAIZ_KIT)])

    def test_sin_faltantes_no_avisa_ni_instala(self) -> None:
        codigo, texto, llamadas = self.correr(faltan=[])
        self.assertEqual(0, codigo, texto)
        self.assertNotIn("módulos", texto)
        self.assertEqual([], llamadas)

    def test_sin_persona_avisa_con_la_orden_y_no_instala(self) -> None:
        codigo, texto, llamadas = self.correr(faltan=["pymupdf", "pillow"])
        self.assertEqual(0, codigo, texto)
        self.assertIn("AVISO: faltan módulos de Python que el kit necesita (pymupdf, pillow)", texto)
        self.assertIn("-m pip install pymupdf pillow", texto)
        self.assertEqual([], llamadas)

    def test_con_la_bandera_instala_todos_con_pip_del_mismo_python(self) -> None:
        codigo, texto, llamadas = self.correr("--instalar-modulos", faltan=["pymupdf", "pillow"])
        self.assertEqual(0, codigo, texto)
        self.assertEqual([[sys.executable, "-m", "pip", "install", "pymupdf", "pillow"]], llamadas)
        self.assertIn("Correcto: pymupdf, pillow instalados", texto)

    def test_con_una_persona_pregunta_e_instala_solo_si_dice_que_si(self) -> None:
        codigo, texto, llamadas = self.correr(faltan=["pillow"], interactivo=True, respuesta="s")
        self.assertEqual(0, codigo, texto)
        self.assertEqual([[sys.executable, "-m", "pip", "install", "pillow"]], llamadas)
        codigo, texto, llamadas = self.correr(faltan=["pillow"], interactivo=True, respuesta="n")
        self.assertEqual(0, codigo, texto)
        self.assertEqual([], llamadas)
        self.assertIn("AVISO", texto)

    def test_si_pip_falla_sale_con_uno_y_lo_dice(self) -> None:
        codigo, texto, _ = self.correr("--instalar-modulos", faltan=["pymupdf"], retorno_pip=1)
        self.assertEqual(1, codigo, texto)
        self.assertIn("no se pudieron instalar pymupdf", texto)

    def test_simular_no_revisa_ni_instala(self) -> None:
        codigo, texto, llamadas = self.correr("--simular", "--instalar-modulos", faltan=["pymupdf"])
        self.assertEqual(0, codigo, texto)
        self.assertEqual([], llamadas)
        self.assertNotIn("módulos", texto)


class PruebasCodificacionDeSalida(unittest.TestCase):
    """La salida redirigida sale en UTF-8 aunque el entorno defina PYTHONIOENCODING y se use -I (RK-57)."""

    def test_la_salida_redirigida_es_utf8_con_el_entorno_definido_y_modo_aislado(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            entorno = dict(os.environ, PYTHONIOENCODING="utf-8:surrogateescape")
            entorno.pop("PYTHONUTF8", None)
            # Con -I Python ignora PYTHONIOENCODING: en Windows la salida cae en la página de códigos local.
            resultado = subprocess.run(
                [sys.executable, "-I", str(Path(instalar.__file__)), "--aplicacion", "codex",
                 "--destino", str(Path(tmp) / "skills"), "--simular"],
                capture_output=True, env=entorno, check=False,
            )
        self.assertEqual(resultado.returncode, 0, resultado.stderr.decode("utf-8", "replace"))
        texto = resultado.stdout.decode("utf-8")
        self.assertIn("Aplicación: codex", texto)


if __name__ == "__main__":
    unittest.main()
