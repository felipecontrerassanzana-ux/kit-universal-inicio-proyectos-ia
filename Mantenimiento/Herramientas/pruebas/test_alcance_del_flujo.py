"""Pruebas de la herramienta que decide qué pruebas protegen lo que cambió y las corre (DK-053, RK-144)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import alcance_del_flujo as af  # noqa: E402

CC = "04_Recursos_Reutilizables/Adaptadores/Claude_Code/pruebas"
CMD = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/pruebas"
SES = "04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/pruebas"
INS = "04_Recursos_Reutilizables/Codigo/Instalador_del_kit/pruebas"
MUD = "04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas"
NUC = "04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas"
VER = "04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto/pruebas"
PDF = "04_Recursos_Reutilizables/Codigo/Generador_PDF/pruebas"
BAN = "Mantenimiento/Banco_de_pruebas/pruebas"
MAN = "Mantenimiento/Herramientas/pruebas"
CARPETAS = {c: "python" for c in (CC, CMD, SES, MUD, VER, PDF, BAN, MAN)} | {INS: "powershell", NUC: "powershell"}


def todas(cambiados, todo=False) -> list[str]:
    return af.decidir("todos", cambiados, todo, CARPETAS)


def grupo(nombre, cambiados, todo=False) -> list[str]:
    return af.decidir(nombre, cambiados, todo, CARPETAS)


class PruebasLoQueCorreSegunLoQueCambio(unittest.TestCase):
    def test_selector_de_tramos_arrastra_mantenimiento_sin_ampliar_otros_cambios(self) -> None:
        self.assertEqual(todas([af.SESION + '/tramos_registro.py']), sorted([SES, BAN, MAN]))
        self.assertEqual(todas([af.SESION + '/escribir_estado.py']), sorted([SES, BAN]))

    def test_documentos_sin_cambio_del_visor_no_disparan_conversion_global(self) -> None:
        cambiados = ["README.md", "Mantenimiento/ROADMAP_KIT.md", "CHANGELOG.md", "01_Inicio_Universal/05_AGENTS_PLANTILLA.md"]
        self.assertEqual(todas(cambiados), [])
        self.assertEqual(grupo("analisis", cambiados), ["no"])

    def test_una_imagen_o_un_texto_no_corren_nada(self) -> None:
        self.assertEqual(todas(["04_Recursos_Reutilizables/Imagenes/ciclo.svg", "notas.txt"]), [])

    def test_el_documento_de_una_herramienta_no_corre_sus_pruebas(self) -> None:
        self.assertEqual(todas(["04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/README.md"]), [])
        self.assertEqual(todas(["04_Recursos_Reutilizables/Codigo/Mover_proyecto/README.md"]), [])

    def test_un_comando_corre_las_pruebas_de_los_comandos_y_la_de_las_guias(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills/kit-retomar/SKILL.md"]
        self.assertEqual(grupo("documentos", cambiados), [CMD])
        self.assertEqual(grupo("demas", cambiados), [])
        self.assertEqual(grupo("analisis", cambiados), ["no"])

    def test_codigo_y_documentos_juntos_corren_en_el_grupo_del_codigo_y_enteras(self) -> None:
        cambiados = ["README.md", "04_Recursos_Reutilizables/Codigo/Instalador_del_kit/mantenimiento.ps1"]
        self.assertEqual(grupo("powershell", cambiados), [INS])
        self.assertEqual(grupo("documentos", cambiados), [])
        elegidas, _ = af.seleccionar(cambiados, "", CARPETAS)
        self.assertTrue(elegidas[INS].entera)

    def test_cambiar_un_script_de_prueba_corre_solo_ese_script(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Codigo/Instalador_del_kit/pruebas/probar-pasos.ps1"]
        self.assertEqual(grupo("powershell", cambiados), [INS])
        elegidas, _ = af.seleccionar(cambiados, "", CARPETAS)
        self.assertEqual((elegidas[INS].scripts, elegidas[INS].entera), ({"probar-pasos.ps1"}, False))

    def test_el_codigo_de_una_herramienta_sin_dependientes_corre_solo_las_suyas(self) -> None:
        self.assertEqual(todas(["04_Recursos_Reutilizables/Codigo/Generador_PDF/generar_pdf.py"]), [PDF])
        self.assertEqual(todas(["04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto/verificar_proyecto.py"]), sorted([VER, BAN]))

    def test_sesion_corre_la_suya_y_la_del_banco_que_la_ejecuta(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/sesion.py"]
        self.assertEqual(todas(cambiados), sorted([SES, BAN]))
        self.assertEqual(grupo("mudanza", cambiados), [])
        self.assertEqual(grupo("sesion", cambiados), [SES])
        self.assertEqual(grupo("demas", cambiados), [BAN])
        self.assertEqual(grupo("analisis", cambiados), ["no"])  # el de PowerShell; ruff corre siempre, en Linux

    def test_la_mudanza_arrastra_a_quien_la_usa_de_forma_transitiva(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Codigo/Mover_proyecto/restos_de_ruta.py"]
        # sesión importa restos_de_ruta; el banco ejecuta sesión; el instalador ejecuta mover_carpeta.
        self.assertEqual(todas(cambiados), sorted([SES, INS, MUD, BAN]))

    def test_cambiar_solo_las_pruebas_no_arrastra_a_los_dependientes(self) -> None:
        self.assertEqual(todas(["04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas/test_copia_verificada.py"]), [MUD])
        self.assertEqual(todas(["04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/pruebas/test_sesion.py"]), [SES])

    def test_una_dependencia_de_un_archivo_cuenta_solo_ese_archivo(self) -> None:
        # La mudanza usa instalar.py, no los SKILL.md ni el resto de los comandos.
        instalar = ["04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/instalar.py"]
        self.assertEqual(todas(instalar), sorted([CMD, SES, INS, MUD, BAN]))
        otro = ["04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/otro.py"]
        self.assertEqual(todas(otro), [CMD])

    def test_el_adaptador_de_claude_code_arrastra_a_sesion_y_al_instalador(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Adaptadores/Claude_Code/pausa.settings.json"]
        self.assertEqual(todas(cambiados), sorted([CC, SES, INS, BAN]))

    def test_el_nucleo_recuperable_corre_el_suyo_y_el_del_instalador(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/motor-instalacion.ps1"]
        self.assertEqual(todas(cambiados), [INS, NUC])
        self.assertEqual(grupo("powershell", cambiados), [INS, NUC])
        self.assertEqual(grupo("demas", cambiados), [])

    def test_el_lanzador_de_la_raiz_es_del_instalador(self) -> None:
        self.assertEqual(todas(["Instalador del kit.cmd"]), [INS])

    def test_los_archivos_sin_pruebas_solo_corren_el_analisis(self) -> None:
        for archivo in ("ruff.toml", "04_Recursos_Reutilizables/Imagenes/generar_diagramas.py"):
            self.assertEqual(todas([archivo]), [], archivo)
            self.assertEqual(grupo("analisis", [archivo]), ["no"], archivo)  # solo ruff, en Linux, los mira
        self.assertEqual(todas(["LICENSE"]), [])
        self.assertEqual(grupo("documentos", None), [])  # corriendo todo, nada queda en el grupo de documentos

    def test_un_archivo_de_ninguna_herramienta_corre_todo(self) -> None:
        self.assertEqual(todas(["03_Modulos_Especializados/datos.json"]), sorted(CARPETAS))

    def test_en_github_el_flujo_y_el_fin_de_linea_corren_todo(self) -> None:
        for archivo in (".github/workflows/comprobar.yml", ".gitattributes"):
            self.assertEqual(todas([archivo]), sorted(CARPETAS), archivo)
            self.assertEqual(grupo("analisis", [archivo]), ["si"], archivo)

    def test_en_el_equipo_el_flujo_corre_solo_la_prueba_que_lo_lee(self) -> None:
        """RK-160: correr todo aquí no prueba el YAML; lo prueba su contraste con la herramienta, y lo demás GitHub."""
        cambiados = [".github/workflows/comprobar.yml"]
        self.assertEqual(af.decidir("todos", cambiados, False, CARPETAS, local=True), [MAN])
        self.assertEqual(af.decidir("documentos", cambiados, False, CARPETAS, local=True), [MAN])
        self.assertEqual(af.decidir("analisis", cambiados, False, CARPETAS, local=True), ["no"])
        texto = af.resumen("todos", cambiados, False, CARPETAS, local=True)
        self.assertIn("Flujo remoto desactivado (DK-069)", texto)
        self.assertIn("test_alcance_del_flujo.py contrasta el flujo", texto)

    def test_en_el_equipo_el_fin_de_linea_no_corre_nada_y_lo_avisa(self) -> None:
        self.assertEqual(af.decidir("todos", [".gitattributes"], False, CARPETAS, local=True), [])
        self.assertIn("Requiere copia nueva local", af.resumen("todos", [".gitattributes"], False, CARPETAS, local=True))
        self.assertNotIn("Requiere copia nueva local", af.resumen("todos", [".gitattributes"], False, CARPETAS))  # allí corre todo

    def test_en_el_equipo_un_archivo_desconocido_sigue_corriendo_todo(self) -> None:
        cambiados = [".github/workflows/comprobar.yml", "03_Modulos_Especializados/datos.json"]
        self.assertEqual(af.decidir("todos", cambiados, False, CARPETAS, local=True), sorted(CARPETAS))

    def test_gitignore_no_corre_pruebas_en_ningun_lado(self) -> None:
        """Ninguna prueba lee el `.gitignore` del kit y no cambia lo que se descarga."""
        for local in (False, True):
            self.assertEqual(af.decidir("todos", [".gitignore"], False, CARPETAS, local), [], local)
            self.assertEqual(af.decidir("analisis", [".gitignore"], False, CARPETAS, local), ["no"], local)

    def test_los_documentos_de_github_y_el_codigo_del_flujo_corren_solo_lo_suyo(self) -> None:
        """RK-157: el CONTRIBUTING es un documento; el selector y el comprobador son código de `Mantenimiento/Herramientas`."""
        self.assertEqual(todas([".github/CONTRIBUTING.md"]), [])
        for archivo in ("Mantenimiento/Herramientas/alcance_del_flujo.py", "Mantenimiento/Herramientas/comprobar_kit.py"):
            self.assertEqual(todas([archivo]), [MAN], archivo)
            self.assertEqual(grupo("analisis", [archivo]), ["no"], archivo)  # ruff los mira siempre, en Linux

    def test_todo_corre_todo(self) -> None:
        self.assertEqual(todas(["README.md"], todo=True), sorted(CARPETAS))
        self.assertEqual(grupo("analisis", ["README.md"], todo=True), ["si"])

    def test_sin_saber_que_cambio_se_corre_todo(self) -> None:
        self.assertEqual(todas(None), sorted(CARPETAS))
        self.assertEqual(grupo("analisis", None), ["si"])

    def test_una_diferencia_vacia_no_corre_nada(self) -> None:
        self.assertEqual(todas([]), [])
        self.assertEqual(grupo("analisis", []), ["no"])

    def test_un_grupo_desconocido_falla(self) -> None:
        with self.assertRaises(ValueError):
            grupo("otro", ["a.py"])

    def test_los_grupos_reparten_cada_carpeta_una_sola_vez(self) -> None:
        reunidas = [c for g in af.GRUPOS for c in grupo(g, None)]
        self.assertEqual(sorted(reunidas), sorted(CARPETAS))
        self.assertEqual(len(reunidas), len(set(reunidas)))


class PruebasElResumen(unittest.TestCase):
    def test_dice_por_que_corre_cada_carpeta(self) -> None:
        texto = af.resumen("todos", ["04_Recursos_Reutilizables/Codigo/Mover_proyecto/restos_de_ruta.py"], False, CARPETAS)
        self.assertIn(f"- `{MUD}`: cambió `04_Recursos_Reutilizables/Codigo/Mover_proyecto/restos_de_ruta.py`", texto)
        self.assertIn(f"- `{SES}`: depende de `04_Recursos_Reutilizables/Codigo/Mover_proyecto`", texto)
        self.assertIn(f"- `{BAN}`: depende de `04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion`", texto)

    def test_dice_que_parte_corre(self) -> None:
        texto = af.resumen("documentos", [".github/workflows/comprobar.yml"], False, CARPETAS, local=True)
        self.assertIn("(solo `test_alcance_del_flujo.py`)", texto)

    def test_dice_cuando_no_corre_nada_y_cuando_corre_todo(self) -> None:
        self.assertIn("No corre nada", af.resumen("mudanza", ["README.md"], False, CARPETAS))
        self.assertIn("Corre todo el grupo: cambió `.github/workflows/comprobar.yml`, que solo se prueba en una copia nueva",
                      af.resumen("sesion", [".github/workflows/comprobar.yml"], False, CARPETAS))
        self.assertIn("No corre: no cambió PowerShell", af.resumen("analisis", ["README.md"], False, CARPETAS))


class PruebasLasCarpetasDelKit(unittest.TestCase):
    def test_se_descubren_las_de_python_y_las_de_powershell(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            for ruta, archivo in (("Nueva/pruebas", "test_x.py"), ("Otra/pruebas", "probar-x.ps1"), ("Otra/docs", "test_no.py")):
                (raiz / ruta).mkdir(parents=True)
                (raiz / ruta / archivo).write_text("", encoding="utf-8")
            self.assertEqual(af.carpetas_de_pruebas(raiz), {"Nueva/pruebas": "python", "Otra/pruebas": "powershell"})

    def test_una_carpeta_nueva_con_pruebas_cae_en_un_grupo(self) -> None:
        carpetas = {"Nueva/pruebas": "python", "Otra/pruebas": "powershell"}
        self.assertEqual(af.decidir("demas", None, True, carpetas), ["Nueva/pruebas"])
        self.assertEqual(af.decidir("powershell", None, True, carpetas), ["Otra/pruebas"])

    def test_en_este_repositorio_cada_carpeta_cae_en_un_solo_grupo_y_ninguna_mezcla_lenguajes(self) -> None:
        carpetas = af.carpetas_de_pruebas(af.RAIZ)
        self.assertGreaterEqual(len(carpetas), 13)
        self.assertEqual(carpetas[INS], "powershell")
        reunidas = [c for g in af.GRUPOS for c in af.decidir(g, None, True, carpetas)]
        self.assertEqual(sorted(reunidas), sorted(carpetas))
        for carpeta in carpetas:
            tiene_py = any((af.RAIZ / carpeta).glob("test_*.py"))
            tiene_ps = any((af.RAIZ / carpeta).glob("probar-*.ps1"))
            self.assertFalse(tiene_py and tiene_ps, f"{carpeta} mezcla pruebas de Python y de PowerShell")


class PruebasLaGuardiaDelMapa(unittest.TestCase):
    """El mapa de dependencias no puede envejecer en silencio."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.herramientas = sorted({af.herramienta_de_carpeta(c) for c in af.carpetas_de_pruebas(af.RAIZ)})
        cls.referencias = af.referencias_entre_herramientas(af.RAIZ, cls.herramientas)

    def test_toda_referencia_en_ejecucion_entre_herramientas_esta_declarada(self) -> None:
        faltan = [f"{a}: «{v}» -> {o}" for h, o, a, v in self.referencias
                  if not af.declarada(h, o) and a not in af.REFERENCIAS_SIN_DEPENDENCIA]
        self.assertEqual(faltan, [], "declarar en DEPENDENCIAS o justificar en REFERENCIAS_SIN_DEPENDENCIA")

    def test_toda_dependencia_declarada_se_ve_en_el_codigo(self) -> None:
        vistas = {(h, o) for h, o, _, _ in self.referencias}
        for dependiente, usos in af.DEPENDENCIAS.items():
            for prefijo in usos:
                objetivo = af.herramienta_de(prefijo + "/x", self.herramientas) if prefijo in self.herramientas else af.herramienta_de(prefijo, self.herramientas)
                self.assertIn((dependiente, objetivo), vistas, f"{dependiente} -> {prefijo}: ya no se ve en el código")

    def test_lo_declarado_existe(self) -> None:
        for dependiente, usos in af.DEPENDENCIAS.items():
            self.assertIn(dependiente, self.herramientas)
            for prefijo in usos:
                self.assertTrue((af.RAIZ / prefijo).exists(), prefijo)
        for herramienta, reglas in af.ARCHIVOS_QUE_LEEN_LAS_PRUEBAS.items():
            self.assertIn(herramienta, self.herramientas)
            for patron, script, _ in reglas:
                self.assertTrue(patron == "*.md" or (af.RAIZ / patron).exists(), patron)
                self.assertTrue(not script or (af.RAIZ / herramienta / "pruebas" / script).is_file(), script)
        for archivo in list(af.REFERENCIAS_SIN_DEPENDENCIA) + list(af.DE_UNA_HERRAMIENTA) + list(af.SIN_PRUEBAS):
            self.assertTrue((af.RAIZ / archivo).is_file(), archivo)
        for codigo, prueba in af.PRUEBAS_POR_ARCHIVO.items():
            self.assertTrue((af.RAIZ / codigo).is_file(), codigo)
            herramienta = af.herramienta_de(codigo, self.herramientas)
            self.assertIsNotNone(herramienta)
            self.assertTrue((af.RAIZ / herramienta / "pruebas" / prueba).is_file(), prueba)

    def test_la_deteccion_ve_un_import_y_una_ruta_y_no_un_mensaje(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            for ruta, texto in (("A/a.py", "import b\n"), ("A/c.py", "RUTA = 'x/B/b.py'\n"),
                                ("A/d.py", "print('reinstalar con `b.py` en B')\n"), ("A/e.ps1", "$x = Join-Path $k 'B\\b.py'\n"),
                                ("A/pruebas/test_a.py", ""), ("B/b.py", ""), ("B/pruebas/test_b.py", "")):
                (raiz / ruta).parent.mkdir(parents=True, exist_ok=True)
                (raiz / ruta).write_text(texto, encoding="utf-8")
            with mock.patch.object(af, "_git", return_value=["A/a.py", "A/c.py", "A/d.py", "A/e.ps1", "A/pruebas/test_a.py", "B/b.py", "B/pruebas/test_b.py"]):
                referencias = af.referencias_entre_herramientas(raiz, ["A", "B"])
        self.assertEqual({(a, v) for _, _, a, v in referencias}, {("A/a.py", "import b"), ("A/c.py", "x/B/b.py"), ("A/e.ps1", "B\\b.py")})

    def test_carpeta_homonima_bajo_otro_padre_no_es_dependencia(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            archivos = {"A/a.py": "otra = 'Otra/Herramientas/archivo.json'\nreal = 'Control/Herramientas/script.py'\n",
                        "Control/Herramientas/script.py": ""}
            for ruta, texto in archivos.items():
                p = raiz / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(texto, encoding="utf-8")
            with mock.patch.object(af, "_git", return_value=list(archivos)):
                referencias = af.referencias_entre_herramientas(raiz, ["A", "Control/Herramientas"])
            self.assertEqual({r[3] for r in referencias}, {"Control/Herramientas/script.py"})


    def test_ruta_partida_no_confunde_palabras_con_carpetas(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            archivos = {"A/a.py": 'ruta = base / "Recursos" / "Herramientas" / "Sesion" / "sesion.py"\npalabra = "Claude"\n',
                        "A/a.ps1": '<# ejemplo: "Pruebas" #>\n$r = "Recursos/Herramientas/Pruebas/script.ps1"\n',
                        "Recursos/Herramientas/Sesion/sesion.py": ""}
            for ruta, texto in archivos.items():
                p = raiz / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(texto, encoding="utf-8")
            with mock.patch.object(af, "_git", return_value=list(archivos)):
                referencias = af.referencias_entre_herramientas(raiz, ["A", "Mantenimiento/Herramientas",
                    "Recursos/Herramientas/Sesion", "Recursos/Herramientas/Pruebas", "Recursos/Adaptadores/Claude"])
            self.assertEqual({r[1] for r in referencias}, {"Recursos/Herramientas/Sesion", "Recursos/Herramientas/Pruebas"})


class PruebasCorrer(unittest.TestCase):
    def test_powershell_corre_cada_script_en_los_dos_interpretes_con_su_carpeta_de_registros(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            (raiz / "H/pruebas").mkdir(parents=True)
            (raiz / "H/pruebas/probar-a.ps1").write_text("param([string]$CarpetaLogs = '')\n", encoding="utf-8")
            (raiz / "H/pruebas/probar-b.ps1").write_text("param([string]$CarpetaSalida = '')\n", encoding="utf-8")
            (raiz / "H/pruebas/ejecutar-todo.ps1").write_text("", encoding="utf-8")
            ordenes = af.ordenes("H/pruebas", "powershell", raiz, Path(t) / "logs")
            solo = af.ordenes("H/pruebas", "powershell", raiz, Path(t) / "logs", ("pwsh",), {"probar-b.ps1"})
        self.assertEqual([n for n, _, _ in ordenes], ["H/pruebas/probar-a.ps1 (pwsh)", "H/pruebas/probar-a.ps1 (powershell.exe)",
                                                      "H/pruebas/probar-b.ps1 (pwsh)", "H/pruebas/probar-b.ps1 (powershell.exe)"])
        self.assertIn("-CarpetaLogs", ordenes[0][1])
        self.assertIn("-CarpetaSalida", ordenes[2][1])
        self.assertEqual([n for n, _, _ in solo], ["H/pruebas/probar-b.ps1 (pwsh)"])

    def test_un_fallo_se_informa_y_hace_fallar_el_conjunto(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            for nombre, cuerpo in (("Bien", "pass"), ("Mal", "self.fail('roto')")):
                (raiz / nombre / "pruebas").mkdir(parents=True)
                (raiz / nombre / "pruebas" / "test_x.py").write_text(
                    f"import unittest\nclass T(unittest.TestCase):\n    def test_x(self):\n        {cuerpo}\n", encoding="utf-8")
            salida: list[str] = []
            with mock.patch.dict("os.environ", {"GITHUB_ACTIONS": ""}):
                bien, resultados = af.correr(["Bien/pruebas", "Mal/pruebas"], {"Bien/pruebas": "python", "Mal/pruebas": "python"}, raiz, salida.append)
        self.assertFalse(bien)
        self.assertEqual([(n, p) for n, p, _ in resultados], [("Bien/pruebas", True), ("Mal/pruebas", False)])
        self.assertIn("roto", "\n".join(salida))


class PruebasLoQueCambioEnElEquipo(unittest.TestCase):
    def test_suma_lo_comprometido_lo_no_guardado_y_lo_nuevo(self) -> None:
        respuestas = {("merge-base", "origin/main", "HEAD"): ["abc"],
                      ("-c", "core.quotepath=false", "diff", "--name-only", "abc"): ["a.py", "b.md"],
                      ("-c", "core.quotepath=false", "ls-files", "--others", "--exclude-standard"): ["nuevo.py"]}
        with mock.patch.object(af, "_git", side_effect=lambda raiz, *args: respuestas[args]):
            self.assertEqual(af.archivos_cambiados_en_el_equipo("origin/main", Path(".")), ["a.py", "b.md", "nuevo.py"])

    def test_sin_base_conocida_no_sabe_que_cambio(self) -> None:
        with mock.patch.object(af, "_git", return_value=None):
            self.assertIsNone(af.archivos_cambiados_en_el_equipo("origin/main", Path(".")))


class PruebasLaUltimaCorridaVerde(unittest.TestCase):
    """RK-157: una rama que lleva un cambio del flujo sin integrar no hace correr todo en cada unidad."""

    def _git(self, raiz: Path, *args: str) -> str:
        r = subprocess.run(["git", "-C", str(raiz), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                           capture_output=True, check=True)
        return r.stdout.decode("utf-8").strip()

    def _repo(self, tmp: str) -> Path:
        raiz = Path(tmp)
        self._git(raiz, "init", "-q")
        (raiz / ".github").mkdir()
        (raiz / ".github" / "flujo.yml").write_text("a\n", encoding="utf-8")
        (raiz / "a.py").write_text("a\n", encoding="utf-8")
        self._git(raiz, "add", "-A")
        self._git(raiz, "commit", "-qm", "base")
        return raiz

    def test_sin_marca_no_sabe_y_compara_con_la_base(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self._repo(tmp)
            self.assertIsNone(af.archivos_desde_la_ultima_corrida_verde(raiz, af.foto_del_arbol(raiz)))

    def test_solo_lo_cambiado_despues_de_la_marca_aunque_se_comprometa(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self._repo(tmp)
            (raiz / ".github" / "flujo.yml").write_text("cambio del flujo\n", encoding="utf-8")  # antes de la marca
            af.guardar_marca_verde(raiz, af.foto_del_arbol(raiz))
            (raiz / "b.md").write_text("nuevo\n", encoding="utf-8")
            self._git(raiz, "add", "-A")
            self._git(raiz, "commit", "-qm", "unidad")  # comprometer no cambia el contenido ya visto
            (raiz / "a.py").write_text("b\n", encoding="utf-8")
            self.assertEqual(af.archivos_desde_la_ultima_corrida_verde(raiz, af.foto_del_arbol(raiz)), ["a.py", "b.md"])
            self.assertEqual(af.archivos_cambiados_en_el_equipo("HEAD~1", raiz), [".github/flujo.yml", "a.py", "b.md"])

    def test_la_foto_no_toca_el_indice_ni_deja_restos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self._repo(tmp)
            (raiz / "x.py").write_text("x\n", encoding="utf-8")
            antes = self._git(raiz, "status", "--porcelain")
            self.assertIsNotNone(af.foto_del_arbol(raiz))
            self.assertEqual(self._git(raiz, "status", "--porcelain"), antes)
            self.assertFalse((raiz / ".git" / "kit-indice-temporal").exists())

    def test_una_marca_invalida_se_ignora(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self._repo(tmp)
            (raiz / ".git" / af.MARCA_VERDE).write_text("no es un sha\n", encoding="utf-8")
            self.assertIsNone(af.archivos_desde_la_ultima_corrida_verde(raiz, af.foto_del_arbol(raiz)))
            (raiz / ".git" / af.MARCA_VERDE).write_text("0" * 40 + "\n", encoding="utf-8")
            self.assertIsNone(af.archivos_desde_la_ultima_corrida_verde(raiz, af.foto_del_arbol(raiz)))


class PruebasLaBaseEnElEquipo(unittest.TestCase):
    """RK-160: una sola base en el equipo; `--base` solo muestra y nunca deja la marca."""

    def _git(self, raiz: Path, *args: str) -> None:
        subprocess.run(["git", "-C", str(raiz), "-c", "user.name=t", "-c", "user.email=t@t", *args], capture_output=True, check=True)

    def _correr(self, raiz: Path, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-I", str(Path(af.__file__)), "todos", "--local", "--raiz", str(raiz), "--motivo", "Prueba de conservación de la base y la marca local", *args],
                              capture_output=True)

    def _repo(self, tmp: str) -> Path:
        raiz = Path(tmp)
        self._git(raiz, "init", "-q")
        (raiz / "a.md").write_text("a\n", encoding="utf-8")
        self._git(raiz, "add", "-A")
        self._git(raiz, "commit", "-qm", "base")
        return raiz

    def test_con_base_no_deja_la_marca_y_sin_base_si(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self._repo(tmp)
            marca = raiz / ".git" / af.MARCA_VERDE
            r = self._correr(raiz, "--base", "HEAD", "--correr")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("Base de la comparación: HEAD", r.stderr.decode("utf-8"))
            self.assertFalse(marca.exists())
            # Sin marca ni `origin/main`, Git no da la diferencia: corre todo (aquí, nada) y deja la primera marca.
            r = self._correr(raiz, "--correr")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(marca.is_file())

    def test_nada_que_correr_deja_la_marca_y_la_siguiente_no_cuenta_lo_ya_visto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self._repo(tmp)
            af.guardar_marca_verde(raiz, af.foto_del_arbol(raiz))
            (raiz / "b.md").write_text("b\n", encoding="utf-8")
            r = self._correr(raiz, "--correr")
            self.assertIn("la última corrida local en verde (1 archivos distintos)", r.stderr.decode("utf-8"))
            r = self._correr(raiz, "--explicar")
            self.assertIn("la última corrida local en verde (0 archivos distintos)", r.stderr.decode("utf-8"))


class PruebasElFlujoYLaHerramienta(unittest.TestCase):
    """El YAML solo corre en GitHub; esto contrasta en el equipo lo que pide a la herramienta con lo que ella acepta y da."""

    @classmethod
    def setUpClass(cls) -> None:
        texto = (af.RAIZ / af.FLUJO / "comprobar.yml").read_text(encoding="utf-8")
        cls.yaml = "\n".join(l for l in texto.splitlines() if not l.lstrip().startswith("#"))  # sin los comentarios
        cls.opciones = {o for accion in af.analizador()._actions for o in accion.option_strings}
        cls.grupos = set(next(a for a in af.analizador()._actions if a.dest == "grupo").choices)

    def test_no_hay_disparadores_automaticos_de_pruebas_remotas(self) -> None:
        eventos = self.yaml.split("on:\n", 1)[1].split("\npermissions:", 1)[0]
        self.assertEqual(eventos.strip(), "workflow_dispatch:")

    def test_cada_llamada_usa_un_grupo_y_opciones_que_existen(self) -> None:
        llamadas = re.findall(r"alcance_del_flujo\.py\s+(\S+)", self.yaml)
        self.assertGreaterEqual(len(llamadas), 3)
        for grupo in llamadas:
            self.assertTrue(grupo.strip('"') == "$GRUPO" or grupo in self.grupos, grupo)
        usadas = set()
        for linea in self.yaml.splitlines():
            if "alcance_del_flujo.py" in linea or "opciones+=" in linea:
                usadas |= set(re.findall(r"(?<![\w-])(--[a-z][a-z-]*)", linea))
        self.assertTrue(usadas, "no se hallaron opciones")
        self.assertEqual(usadas - self.opciones, set())

    def test_las_salidas_y_la_matriz_que_usa_existen_en_el_plan(self) -> None:
        plan = af.plan_del_flujo(None, True, af.carpetas_de_pruebas(af.RAIZ))
        self.assertEqual(set(re.findall(r"steps\.plan\.outputs\.(\w+)", self.yaml)), set(plan))
        self.assertLessEqual(set(re.findall(r"needs\.alcance\.outputs\.(\w+)", self.yaml)), set(plan))
        campos = set(json.loads(plan["matriz"])["include"][0])
        self.assertLessEqual(set(re.findall(r"matrix\.(\w+)", self.yaml)), campos)

    def test_los_grupos_de_la_matriz_los_acepta_la_orden(self) -> None:
        plan = af.plan_del_flujo(None, True, af.carpetas_de_pruebas(af.RAIZ))
        for trabajo in json.loads(plan["matriz"])["include"]:
            self.assertIn(trabajo["grupo"], self.grupos)
            self.assertIn(trabajo["interprete"], ("",) + af.INTERPRETES_DE_POWERSHELL)


class PruebasSeleccionProporcional(unittest.TestCase):
    def _muestra(self, raiz: Path) -> tuple[str, dict[str, str]]:
        carpeta = raiz / "H/pruebas"
        carpeta.mkdir(parents=True)
        (carpeta / "test_a.py").write_text(
            "import unittest\nclass Casos(unittest.TestCase):\n"
            "    def test_bien(self): pass\n"
            "    def test_bien_otro(self): self.fail('NO DEBE CORRER')\n", encoding="utf-8")
        return "H/pruebas/test_a.py", {"H/pruebas": "python"}

    def test_cambiar_prueba_python_o_selector_no_elige_toda_la_carpeta(self) -> None:
        for ruta in (f"{MAN}/test_alcance_del_flujo.py", f"{af.HERRAMIENTAS_DEL_MANTENIMIENTO}/alcance_del_flujo.py"):
            elegidas, _ = af.seleccionar([ruta], "", CARPETAS)
            self.assertEqual((elegidas[MAN].scripts, elegidas[MAN].entera), ({"test_alcance_del_flujo.py"}, False))
        # Un helper no identificado sigue exigiendo la carpeta completa.
        elegidas, _ = af.seleccionar([f"{MAN}/ayuda.py"], "", CARPETAS)
        self.assertTrue(elegidas[MAN].entera)

    def test_valida_archivo_clase_metodo_y_elimina_solapamientos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            archivo, carpetas = self._muestra(raiz)
            seleccion = af.seleccion_explicita([archivo + "::Casos.test_bien"], raiz, carpetas)
            self.assertEqual(seleccion, {"H/pruebas": {"test_a.py::Casos.test_bien"}})
            for mas_general in (archivo + "::Casos", archivo):
                seleccion = af.seleccion_explicita([archivo + "::Casos.test_bien", mas_general], raiz, carpetas)
                self.assertEqual(sum(map(len, seleccion.values())), 1)

    def test_rechaza_rutas_y_casos_inexistentes_sin_importar(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            archivo, carpetas = self._muestra(raiz)
            for caso in ("Otra", "Casos.test_ausente", "Casos.*", "Casos.test_bien::otro"):
                with self.assertRaises(ValueError):
                    af.seleccion_explicita([archivo + "::" + caso], raiz, carpetas)
            for ruta in ("../fuera.py", str((raiz / archivo).resolve()), "H/pruebas/no_existe.py"):
                with self.assertRaises(ValueError):
                    af.seleccion_explicita([ruta], raiz, carpetas)

    def test_sin_motivo_no_ejecuta_y_no_consulta_git(self) -> None:
        with mock.patch.object(af, "foto_del_arbol") as foto, mock.patch.object(af, "correr") as correr:
            with self.assertRaises(SystemExit) as error:
                af.main(["todos", "--local", "--correr"])
            self.assertEqual(error.exception.code, 2)
            foto.assert_not_called()
            correr.assert_not_called()

    def test_seleccion_explicita_no_se_combina_con_todo_ni_otro_grupo(self) -> None:
        for args in (["todos", "--todo"], ["sesion"]):
            with self.assertRaises(SystemExit) as error:
                af.main([*args, "--prueba", "no_importa.py"])
            self.assertEqual(error.exception.code, 2)

    def test_ordenes_de_python_respetan_archivo_clase_y_metodo(self) -> None:
        ordenes = af.ordenes("H/pruebas", "python", Path("."), Path("logs"),
                             scripts={"test_a.py", "test_b.py::Casos", "test_c.py::Casos.test_uno"})
        self.assertEqual(len(ordenes), 3)
        self.assertEqual([o[o.index("-p") + 1] for _, o, _ in ordenes], ["test_a.py", "test_b.py", "test_c.py"])
        self.assertNotIn("-k", ordenes[0][1])
        self.assertEqual(ordenes[1][1][-1], "*.Casos.*")
        self.assertEqual(ordenes[2][1][-1], "*.Casos.test_uno")

    def test_ejecucion_real_omite_el_otro_metodo_y_no_deja_marca_global(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = PruebasLaUltimaCorridaVerde()._repo(tmp)
            archivo, _ = self._muestra(raiz)
            marca = raiz / ".git" / af.MARCA_VERDE
            marca.write_text("marca anterior", encoding="utf-8")
            orden = [sys.executable, "-I", str(Path(af.__file__)), "todos", "--local", "--raiz", str(raiz),
                     "--prueba", archivo + "::Casos.test_bien", "--motivo", "Probar aislamiento de método y conservación de marca", "--correr"]
            bien = subprocess.run(orden, capture_output=True)
            self.assertEqual(bien.returncode, 0, bien.stderr.decode())
            self.assertIn("No deja marca global", bien.stdout.decode())
            self.assertNotIn("NO DEBE CORRER", bien.stdout.decode())
            self.assertEqual(marca.read_text(encoding="utf-8"), "marca anterior")
            orden[orden.index(archivo + "::Casos.test_bien")] = archivo + "::Casos.test_bien_otro"
            mal = subprocess.run(orden, capture_output=True)
            self.assertEqual(mal.returncode, 1)
            self.assertIn("NO DEBE CORRER", mal.stdout.decode())

    def test_cero_pruebas_no_cuenta_como_validacion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            carpeta = raiz / "H/pruebas"
            carpeta.mkdir(parents=True)
            (carpeta / "test_vacio.py").write_text("# sin casos\n", encoding="utf-8")
            salida: list[str] = []
            bien, _ = af.correr(["H/pruebas"], {"H/pruebas": "python"}, raiz, salida.append,
                               scripts={"H/pruebas": {"test_vacio.py"}})
            self.assertFalse(bien)
            self.assertIn("Selección sin pruebas ejecutadas", "\n".join(salida))



class PruebasElPlanDelFlujo(unittest.TestCase):
    """MK-228: un trabajo de Windows que no tiene nada que correr no se arranca, porque cuesta un minuto doble."""

    @staticmethod
    def plan(cambiados, todo=False) -> dict[str, str]:
        return af.plan_del_flujo(cambiados, todo, CARPETAS)

    @staticmethod
    def nombres(plan) -> list[str]:
        return [t["nombre"] for t in json.loads(plan["matriz"])["include"]]

    def test_solo_documentos_no_arranca_ningun_trabajo_de_pruebas_ni_el_analisis(self) -> None:
        plan = self.plan(["README.md", "Mantenimiento/ROADMAP_KIT.md"])
        self.assertEqual((plan["hay_pruebas"], plan["analisis"]), ("no", "no"))
        self.assertEqual(json.loads(plan["matriz"]), {"include": []})

    def test_un_cambio_de_una_herramienta_arranca_solo_el_trabajo_de_su_grupo(self) -> None:
        plan = self.plan(["04_Recursos_Reutilizables/Codigo/Generador_PDF/generar.py"])
        self.assertEqual((plan["hay_pruebas"], plan["analisis"]), ("si", "no"))
        self.assertEqual(self.nombres(plan), ["demas"])

    def test_el_powershell_arranca_los_dos_interpretes(self) -> None:
        plan = self.plan(["04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/motor.ps1"])
        self.assertEqual([n for n in self.nombres(plan) if "PowerShell" in n], ["PowerShell 7", "Windows PowerShell 5.1"])

    def test_con_todo_o_sin_saber_que_cambio_arranca_todo(self) -> None:
        todos = [t[0] for t in af.TRABAJOS_DE_PRUEBAS]
        for plan in (self.plan(["README.md"], todo=True), self.plan(None)):
            self.assertEqual((self.nombres(plan), plan["analisis"]), (todos, "si"))

    def test_cada_trabajo_de_la_matriz_trae_lo_que_el_flujo_necesita(self) -> None:
        for trabajo in json.loads(self.plan(None)["matriz"])["include"]:
            self.assertEqual(set(trabajo), {"nombre", "grupo", "interprete", "sistema"})
            self.assertIn(trabajo["grupo"], af.GRUPOS)

    def test_las_pruebas_de_python_corren_en_linux_y_las_de_powershell_en_windows(self) -> None:
        """RK-156 C: Linux cuenta la mitad de la cuota; los probar-*.ps1 necesitan Windows (y los dos intérpretes)."""
        sistemas = {t["nombre"]: t["sistema"] for t in json.loads(self.plan(None)["matriz"])["include"]}
        self.assertEqual(sistemas, {"mudanza": af.LINUX, "sesion": af.LINUX, "demas": af.LINUX,
                                    "PowerShell 7": af.WINDOWS, "Windows PowerShell 5.1": af.WINDOWS})

    def test_la_salida_son_lineas_clave_valor_para_github_output(self) -> None:
        salida = subprocess.run([sys.executable, "-I", str(Path(af.__file__)), "plan", "--todo"], capture_output=True, check=True)
        lineas = salida.stdout.decode("utf-8").splitlines()
        self.assertEqual([l.split("=", 1)[0] for l in lineas], ["analisis", "hay_pruebas", "matriz"])
        self.assertEqual(json.loads(lineas[2].split("=", 1)[1])["include"][0]["nombre"], "mudanza")


if __name__ == "__main__":
    unittest.main()
