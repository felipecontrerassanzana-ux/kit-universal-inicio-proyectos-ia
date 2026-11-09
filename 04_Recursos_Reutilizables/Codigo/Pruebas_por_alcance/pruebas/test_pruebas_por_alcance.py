"""Pruebas de pruebas_por_alcance.py: la selección, la guardia, la lectura de la configuración y la orden completa sobre un repositorio real."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pruebas_por_alcance as pa  # noqa: E402

PASA = ["python", "-c", "pass"]
FALLA = ["python", "-c", "import sys; sys.exit(3)"]


def config(**extra):
    grupos = {
        "nucleo": {"codigo": ["src/nucleo/"], "pruebas": ["pruebas/nucleo/"], "orden": PASA},
        "api": {"codigo": ["src/api/"], "pruebas": ["pruebas/api/"], "orden": PASA, "depende_de": ["nucleo"]},
        "web": {"codigo": ["src/web/", "app.py"], "pruebas": ["pruebas/web/"], "orden": PASA, "depende_de": ["api"]},
        "aparte": {"codigo": ["src/aparte/"], "pruebas": ["pruebas/aparte/"], "orden": PASA},
    }
    datos = {"grupos": grupos, "siempre_todo": ["requirements.txt"], "sin_pruebas": ["docs/", "README.md"], **extra}
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / pa.ARCHIVO).write_text(json.dumps(datos), encoding="utf-8")
        return pa.leer_config(Path(d))


class Seleccion(unittest.TestCase):
    def setUp(self):
        self.cfg = config()

    def elegir(self, *cambiados):
        return pa.seleccionar(self.cfg, list(cambiados))

    def test_el_codigo_de_un_grupo_arrastra_a_los_que_dependen_de_el_de_forma_transitiva(self):
        elegidos, motivo = self.elegir("src/nucleo/base.py")
        self.assertEqual(motivo, "")
        self.assertEqual(sorted(elegidos), ["api", "nucleo", "web"])
        self.assertIn("depende de «api»", " ".join(elegidos["web"]))

    def test_el_codigo_de_una_hoja_corre_solo_esa_hoja(self):
        self.assertEqual(list(self.elegir("src/web/vista.py")[0]), ["web"])
        self.assertEqual(list(self.elegir("app.py")[0]), ["web"])

    def test_un_grupo_independiente_no_corre_con_el_cambio_de_otro(self):
        self.assertNotIn("aparte", self.elegir("src/nucleo/base.py")[0])

    def test_un_cambio_solo_de_pruebas_corre_solo_ese_grupo(self):
        elegidos, _ = self.elegir("pruebas/nucleo/test_base.py")
        self.assertEqual(list(elegidos), ["nucleo"])

    def test_las_pruebas_de_un_grupo_no_arrastran_a_los_dependientes(self):
        self.assertEqual(list(self.elegir("pruebas/api/test_a.py")[0]), ["api"])

    def test_la_documentacion_no_corre_nada(self):
        self.assertEqual(self.elegir("docs/guia.md", "README.md"), ({}, ""))

    def test_la_configuracion_hace_correr_todo(self):
        for ruta in ("pruebas.json", "requirements.txt"):
            elegidos, motivo = self.elegir(ruta)
            self.assertEqual(sorted(elegidos), ["aparte", "api", "nucleo", "web"], ruta)
            self.assertIn(ruta, motivo)

    def test_un_archivo_desconocido_hace_correr_todo(self):
        elegidos, motivo = self.elegir("scripts/desplegar.sh")
        self.assertEqual(len(elegidos), 4)
        self.assertIn("no pertenece a ningún grupo", motivo)

    def test_sin_diferencia_de_git_corre_todo(self):
        elegidos, motivo = pa.seleccionar(self.cfg, None)
        self.assertEqual(len(elegidos), 4)
        self.assertIn("ante la duda", motivo)

    def test_todo_pedido_corre_todo_aunque_nada_cambie(self):
        elegidos, motivo = pa.seleccionar(self.cfg, [], "--todo")
        self.assertEqual((len(elegidos), motivo), (4, "--todo"))

    def test_sin_cambios_no_corre_nada(self):
        self.assertEqual(pa.seleccionar(self.cfg, []), ({}, ""))

    def test_un_documento_junto_a_codigo_no_quita_nada(self):
        elegidos, _ = self.elegir("docs/a.md", "src/aparte/x.py")
        self.assertEqual(list(elegidos), ["aparte"])

    def test_una_ruta_sin_barra_final_es_un_archivo_y_no_un_prefijo(self):
        self.assertEqual(pa.seleccionar(self.cfg, ["app.py.bak"])[1].startswith("`app.py.bak`"), True)

    def test_una_dependencia_ciclica_termina(self):
        cfg = config()
        cfg.grupos["nucleo"].depende_de = ("web",)
        elegidos, _ = pa.seleccionar(cfg, ["src/api/x.py"])
        self.assertEqual(sorted(elegidos), ["api", "nucleo", "web"])


class Configuracion(unittest.TestCase):
    def leer(self, datos):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / pa.ARCHIVO).write_text(json.dumps(datos), encoding="utf-8")
            return pa.leer_config(Path(d))

    def test_rechaza_lo_que_no_se_puede_ejecutar_o_proteger(self):
        base = {"codigo": ["a/"], "orden": PASA}
        casos = [
            {"grupos": {}},
            {"grupos": {"g": {"codigo": ["a/"]}}},
            {"grupos": {"g": {"orden": PASA}}},
            {"grupos": {"g": {**base, "depende_de": ["otro"]}}},
            {"grupos": {"g": {**base, "depende_de": ["g"]}}},
            {"grupos": {"g": {**base, "codigo": "a/"}}},
        ]
        for caso in casos:
            with self.subTest(caso=caso), self.assertRaises(pa.ErrorDeUso):
                self.leer(caso)

    def test_sin_archivo_o_con_json_roto_da_error_de_uso(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(pa.ErrorDeUso):
                pa.leer_config(Path(d))
            (Path(d) / pa.ARCHIVO).write_text("{no es json", encoding="utf-8")
            with self.assertRaises(pa.ErrorDeUso):
                pa.leer_config(Path(d))


class Guardia(unittest.TestCase):
    def proyecto(self, archivos, **extra):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        raiz = Path(d.name)
        for ruta, texto in archivos.items():
            (raiz / ruta).parent.mkdir(parents=True, exist_ok=True)
            (raiz / ruta).write_text(texto, encoding="utf-8")
        cfg = {"grupos": {
            "nucleo": {"codigo": ["src/nucleo/"], "orden": PASA},
            "api": {"codigo": ["src/api/"], "orden": PASA, "depende_de": ["nucleo"]},
        }, **extra}
        (raiz / pa.ARCHIVO).write_text(json.dumps(cfg), encoding="utf-8")
        return raiz

    def test_lo_declarado_que_coincide_no_da_problemas(self):
        raiz = self.proyecto({"src/nucleo/base.py": "X = 1\n", "src/api/rutas.py": "from base import X\n"})
        self.assertEqual(pa.guardia(pa.leer_config(raiz), raiz, ["src/nucleo/base.py", "src/api/rutas.py"]), [])

    def test_una_importacion_sin_declarar_es_un_problema(self):
        raiz = self.proyecto({"src/nucleo/base.py": "from rutas import f\n", "src/api/rutas.py": "def f(): pass\n"})
        problemas = pa.guardia(pa.leer_config(raiz), raiz, ["src/nucleo/base.py", "src/api/rutas.py"])
        self.assertEqual(len(problemas), 2)  # la importación nueva y la dependencia declarada que ya no se ve
        self.assertIn("no lo declara", problemas[0] + problemas[1])

    def test_una_dependencia_declarada_que_ya_no_se_ve_es_un_problema(self):
        raiz = self.proyecto({"src/nucleo/base.py": "X = 1\n", "src/api/rutas.py": "import os\n"})
        problemas = pa.guardia(pa.leer_config(raiz), raiz, ["src/nucleo/base.py", "src/api/rutas.py"])
        self.assertEqual(len(problemas), 1)
        self.assertIn("ningún archivo suyo lo importa", problemas[0])

    def test_una_referencia_aceptada_se_respeta_y_una_inexistente_se_denuncia(self):
        raiz = self.proyecto({"src/nucleo/base.py": "import rutas\n", "src/api/rutas.py": "import os\nimport base\n"},
                             referencias_aceptadas={"src/nucleo/base.py": "carga el modulo por nombre", "src/fantasma.py": "ya no está"})
        problemas = pa.guardia(pa.leer_config(raiz), raiz, ["src/nucleo/base.py", "src/api/rutas.py"])
        self.assertEqual(len(problemas), 1)
        self.assertIn("src/fantasma.py", problemas[0])

    def test_un_paquete_se_reconoce_por_el_nombre_de_su_carpeta(self):
        raiz = self.proyecto({"src/nucleo/motor/__init__.py": "", "src/api/rutas.py": "from motor import arrancar\n"})
        archivos = ["src/nucleo/motor/__init__.py", "src/api/rutas.py"]
        self.assertEqual(pa.guardia(pa.leer_config(raiz), raiz, archivos), [])

    def test_un_archivo_con_sintaxis_rota_no_detiene_la_guardia(self):
        raiz = self.proyecto({"src/nucleo/base.py": "def (:\n", "src/api/rutas.py": "import base\n"})
        self.assertEqual(pa.guardia(pa.leer_config(raiz), raiz, ["src/nucleo/base.py", "src/api/rutas.py"]), [])


class Orden(unittest.TestCase):
    def repositorio(self, orden_api=PASA):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        raiz = Path(d.name)
        for ruta, texto in {"src/nucleo/a.py": "A = 1\n", "src/api/b.py": "B = 1\n", "docs/x.md": "x\n"}.items():
            (raiz / ruta).parent.mkdir(parents=True, exist_ok=True)
            (raiz / ruta).write_text(texto, encoding="utf-8")
        cfg = {"grupos": {"nucleo": {"codigo": ["src/nucleo/"], "orden": PASA},
                          "api": {"codigo": ["src/api/"], "orden": orden_api, "depende_de": ["nucleo"]}},
               "sin_pruebas": ["docs/"]}
        (raiz / pa.ARCHIVO).write_text(json.dumps(cfg), encoding="utf-8")
        for orden in (["init", "-q", "-b", "main"], ["add", "-A"],
                      ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base"]):
            subprocess.run(["git", "-C", str(raiz), *orden], check=True, capture_output=True)
        return raiz

    def ejecutar(self, raiz, *args):
        r = subprocess.run([sys.executable, "-I", str(Path(pa.__file__)), "--raiz", str(raiz), *args], capture_output=True)
        return r.returncode, r.stdout.decode("utf-8")

    def test_lista_solo_los_grupos_afectados_con_lf(self):
        raiz = self.repositorio()
        (raiz / "src/api/b.py").write_text("B = 2\n", encoding="utf-8")
        codigo, salida = self.ejecutar(raiz, "--local", "--base", "HEAD")
        self.assertEqual((codigo, salida), (0, "api\n"))

    def test_un_cambio_en_el_nucleo_lista_tambien_al_dependiente(self):
        raiz = self.repositorio()
        (raiz / "src/nucleo/a.py").write_text("A = 2\n", encoding="utf-8")
        self.assertEqual(self.ejecutar(raiz, "--local", "--base", "HEAD")[1], "nucleo\napi\n")

    def test_un_archivo_nuevo_sin_seguimiento_cuenta(self):
        raiz = self.repositorio()
        (raiz / "src/api/nuevo.py").write_text("C = 1\n", encoding="utf-8")
        self.assertEqual(self.ejecutar(raiz, "--local", "--base", "HEAD")[1], "api\n")

    def test_solo_documentos_no_lista_nada(self):
        raiz = self.repositorio()
        (raiz / "docs/x.md").write_text("y\n", encoding="utf-8")
        self.assertEqual(self.ejecutar(raiz, "--local", "--base", "HEAD"), (0, ""))

    def test_correr_pasa_y_falla_segun_la_orden(self):
        raiz = self.repositorio(FALLA)
        (raiz / "src/nucleo/a.py").write_text("A = 2\n", encoding="utf-8")
        codigo, salida = self.ejecutar(raiz, "--local", "--base", "HEAD", "--correr")
        self.assertEqual(codigo, 1)
        self.assertIn("FALLA", salida)
        self.assertIn("ok   ", salida)
        self.assertIn("1 de 2 pasaron", salida)

    def clon_con_rama_principal(self, rama):
        """Un clon cuyo remoto tiene `rama` como principal, sin pasar --base."""
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        origen = self.repositorio()
        subprocess.run(["git", "-C", str(origen), "branch", "-m", rama], check=True, capture_output=True)
        clon = Path(d.name) / "clon"
        subprocess.run(["git", "clone", "-q", str(origen), str(clon)], check=True, capture_output=True)
        return clon

    def test_sin_base_usa_la_rama_principal_del_remoto_aunque_no_sea_main(self):
        for rama in ("master", "main"):
            with self.subTest(rama=rama):
                clon = self.clon_con_rama_principal(rama)
                (clon / "src/api/b.py").write_text("B = 2\n", encoding="utf-8")
                codigo, salida = self.ejecutar(clon, "--local")
                self.assertEqual((codigo, salida), (0, "api\n"))

    def test_sin_base_dice_por_stderr_contra_que_rama_comparo(self):
        clon = self.clon_con_rama_principal("master")
        r = subprocess.run([sys.executable, "-I", str(Path(pa.__file__)), "--raiz", str(clon), "--local"], capture_output=True)
        self.assertIn("origin/master", r.stderr.decode("utf-8"))

    def test_la_rama_principal_se_deduce_sin_origin_head(self):
        clon = self.clon_con_rama_principal("master")
        subprocess.run(["git", "-C", str(clon), "remote", "set-head", "origin", "-d"], check=True, capture_output=True)
        self.assertEqual(pa.rama_principal(clon), "origin/master")

    def test_todo_corre_los_dos_grupos_y_explicar_dice_por_que(self):
        raiz = self.repositorio()
        self.assertEqual(self.ejecutar(raiz, "--todo")[1], "nucleo\napi\n")
        codigo, salida = self.ejecutar(raiz, "--todo", "--explicar")
        self.assertEqual(codigo, 0)
        self.assertIn("Corre todo: --todo", salida)

    def test_sin_git_corre_todo(self):
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d)
            (raiz / pa.ARCHIVO).write_text(json.dumps({"grupos": {"g": {"codigo": ["a/"], "orden": PASA}}}), encoding="utf-8")
            self.assertEqual(self.ejecutar(raiz, "--local"), (0, "g\n"))

    def test_una_configuracion_rota_sale_con_2(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.ejecutar(Path(d))[0], 2)

    def test_sin_el_archivo_no_corre_nada_y_dice_que_falta(self):
        with tempfile.TemporaryDirectory() as d:
            for modo in (["--todo", "--correr"], ["--local", "--correr"]):
                with self.subTest(modo=modo):
                    r = subprocess.run([sys.executable, "-I", str(Path(pa.__file__)), "--raiz", d, *modo], capture_output=True)
                    self.assertEqual(r.returncode, 2)
                    self.assertIn("no hay pruebas.json", r.stdout.decode("utf-8"))
                    self.assertNotIn("pasaron", r.stdout.decode("utf-8"))

    def test_la_guardia_dice_que_no_hay_nada_que_comprobar_sin_codigo_python(self):
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d)
            (raiz / "src").mkdir()
            (raiz / "src/a.ps1").write_text("Write-Output 1\n", encoding="utf-8")
            (raiz / pa.ARCHIVO).write_text(json.dumps({"grupos": {"g": {"codigo": ["src/"], "orden": PASA}}}), encoding="utf-8")
            codigo, salida = self.ejecutar(raiz, "--guardia")
            self.assertEqual(codigo, 0)
            self.assertIn("nada que comprobar", salida)
            self.assertNotIn("coincide", salida)

    def test_la_guardia_con_python_sigue_diciendo_que_coincide(self):
        raiz = self.repositorio()
        (raiz / "src/api/b.py").write_text("import a\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(raiz), "add", "-A"], check=True, capture_output=True)
        codigo, salida = self.ejecutar(raiz, "--guardia")
        self.assertEqual(codigo, 0)
        self.assertIn("coincide", salida)

    def test_la_guardia_sale_con_1_si_hay_problemas(self):
        raiz = self.repositorio()
        (raiz / "src/nucleo/a.py").write_text("import b\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(raiz), "add", "-A"], check=True, capture_output=True)
        self.assertEqual(self.ejecutar(raiz, "--guardia")[0], 1)


if __name__ == "__main__":
    unittest.main()
