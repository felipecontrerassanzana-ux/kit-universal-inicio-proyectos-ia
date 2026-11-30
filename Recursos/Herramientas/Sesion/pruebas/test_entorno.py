"""Pruebas del inventario del entorno (RK-159), con un ejecutor falso y salidas reales tomadas de un equipo con Windows 11."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import entorno as en  # noqa: E402

# Lo que imprimió `wsl.exe -l -v` el 2026-11-09, sin WSL_UTF8 (UTF-16) y con títulos en inglés en un Windows en español.
LISTA_WSL = ("  NAME              STATE           VERSION\r\n"
             "* Ubuntu            Stopped         2\r\n"
             "  docker-desktop    Stopped         2\r\n")


def ejecutor(respuestas: dict[str, tuple[int, bytes] | None]):
    """Devuelve la respuesta cuya clave es el comienzo de la orden; una orden sin respuesta falla como si no estuviera."""
    vistas: list[str] = []

    def correr(orden: list[str], segundos: int) -> tuple[int, bytes] | None:
        texto = " ".join(orden)
        vistas.append(texto)
        for clave, respuesta in respuestas.items():
            if texto.startswith(clave) or (clave.startswith("-m ") and f" {clave}" in texto):
                return respuesta
        return None

    correr.vistas = vistas  # type: ignore[attr-defined]
    return correr


def hallar_todos(nombre: str) -> str:
    return f"C:/bin/{nombre}"


def hallar_ninguno(nombre: str) -> None:
    return None


class PruebasWsl(unittest.TestCase):
    def test_utf16_y_utf8_dan_lo_mismo_y_se_ignora_docker_desktop(self) -> None:
        for crudo in (LISTA_WSL.encode("utf-16-le"), LISTA_WSL.encode("utf-8")):
            lineas = en.wsl(ejecutor({"wsl.exe": (0, crudo)}), hallar_todos, True)
            self.assertEqual(lineas[0], "WSL: Ubuntu (predeterminada, Stopped, WSL 2)")
            self.assertNotIn("docker", "\n".join(lineas))

    def test_se_lee_por_columnas_aunque_los_titulos_esten_en_otro_idioma(self) -> None:
        texto = "  NOMBRE   ESTADO   VERSIÓN\r\n  Debian   Running  2\r\n* Ubuntu-24.04   Stopped  1\r\n"
        distros = en.distribuciones_wsl(texto)
        self.assertEqual(distros, [("Debian", "Running", "2", False), ("Ubuntu-24.04", "Stopped", "1", True)])

    def test_sin_distribuciones_sin_wsl_sin_respuesta_y_fuera_de_windows(self) -> None:
        sin = "Windows Subsystem for Linux has no installed distributions.\r\n".encode("utf-16-le")
        self.assertTrue(en.wsl(ejecutor({"wsl.exe": (1, sin)}), hallar_todos, True)[0].startswith("WSL: SIN_DISTRIBUCIONES (Windows Subsystem"))
        solo_docker = "  NAME STATE VERSION\r\n  docker-desktop Stopped 2\r\n".encode("utf-16-le")
        self.assertTrue(en.wsl(ejecutor({"wsl.exe": (0, solo_docker)}), hallar_todos, True)[0].startswith("WSL: SIN_DISTRIBUCIONES"))
        self.assertEqual(en.wsl(ejecutor({}), hallar_ninguno, True), ["WSL: FALTA"])
        self.assertEqual(en.wsl(ejecutor({"wsl.exe": None}), hallar_todos, True), ["WSL: SIN_RESPUESTA (no respondió a tiempo)"])
        self.assertEqual(en.wsl(ejecutor({}), hallar_todos, False), [])

    def test_no_arranca_ninguna_distribucion(self) -> None:
        correr = ejecutor({"wsl.exe": (0, LISTA_WSL.encode("utf-16-le"))})
        en.wsl(correr, hallar_todos, True)
        self.assertEqual(correr.vistas, ["wsl.exe --list --verbose"])  # type: ignore[attr-defined]


class PruebasHerramientas(unittest.TestCase):
    def test_gh_con_y_sin_sesion(self) -> None:
        version = (0, b"gh version 2.102.0 (2026-09-30)\nhttps://github.com/cli/cli/releases/tag/v2.102.0\n")
        self.assertEqual(en.gh(ejecutor({"gh --version": version, "gh auth": (0, b"")}), hallar_todos), ["GH: 2.102.0, con sesión"])
        self.assertEqual(en.gh(ejecutor({"gh --version": version, "gh auth": (1, b"")}), hallar_todos), ["GH: 2.102.0, sesión sin comprobar"])
        self.assertEqual(en.gh(ejecutor({"gh --version": version, "gh auth": None}), hallar_todos), ["GH: 2.102.0, sesión sin comprobar"])
        self.assertTrue(en.gh(ejecutor({}), hallar_ninguno)[0].startswith("GH: FALTA"))

    def test_git(self) -> None:
        self.assertEqual(en.git(ejecutor({"git --version": (0, b"git version 2.55.0.windows.3\n")}), hallar_todos), ["GIT: 2.55.0"])
        self.assertEqual(en.git(ejecutor({}), hallar_ninguno), ["GIT: FALTA (requisito del kit)"])

    def test_powershell_7_y_5_con_y_sin_psscriptanalyzer(self) -> None:
        correr = ejecutor({"pwsh": (0, b"7.6.9|1.25.0\r\n"), "powershell.exe": (0, b"5.1.26100.9444|\r\n")})
        self.assertEqual(en.powershell(correr, hallar_todos, True),
                         ["POWERSHELL_7: 7.6.9", "POWERSHELL_5: 5.1.26100.9444",
                          "PSSCRIPTANALYZER: 1.25.0 en POWERSHELL_7, falta en POWERSHELL_5"])

    def test_powershell_fuera_de_windows_y_sin_ninguna(self) -> None:
        self.assertEqual(en.powershell(ejecutor({"pwsh": (0, b"7.6.9|1.25.0\n")}), hallar_todos, False),
                         ["POWERSHELL_7: 7.6.9", "PSSCRIPTANALYZER: 1.25.0 en POWERSHELL_7"])
        self.assertEqual(en.powershell(ejecutor({}), hallar_ninguno, True), ["POWERSHELL_7: FALTA", "POWERSHELL_5: FALTA"])

    def test_pymupdf_dice_la_version_o_como_instalarlo(self) -> None:
        self.assertEqual(en.pymupdf(ejecutor({"": (0, b"1.28.2\n")})), ["PYMUPDF: 1.28.2"])
        faltante = en.pymupdf(ejecutor({"": (1, b"ModuleNotFoundError: No module named 'pymupdf'\n")}))
        self.assertEqual(faltante, ["PYMUPDF: FALTA (`python -m pip install pymupdf`)"])
        self.assertEqual(en.pymupdf(ejecutor({})), faltante)

    def test_pillow_sale_de_la_lista_unica_de_modulos_y_se_cruza_como_requisito(self) -> None:
        self.assertEqual([m["paquete"] for m in en.modulos_requeridos()], ["pymupdf", "pillow"])
        self.assertEqual(en.modulo_python(ejecutor({"": (0, b"12.3.0\n")}), "PIL", "pillow"), ["PILLOW: 12.3.0"])
        self.assertEqual(en.modulo_python(ejecutor({}), "PIL", "pillow"), ["PILLOW: FALTA (`python -m pip install pillow`)"])
        self.assertTrue(any(l.startswith("falta: pillow") for l in en.cruzar_requisitos(["pillow"], ENTORNO + ["PILLOW: FALTA"])))
        self.assertEqual(en.cruzar_requisitos(["pillow"], ENTORNO + ["PILLOW: 12.3.0"])[0], "REQUISITOS: EN_ORDEN (declarados: pillow)")

    def test_transcripcion_pregunta_al_python_de_su_entorno_propio(self) -> None:
        carpeta = Path("C:/x/transcripcion")
        correr = ejecutor({"": (0, b"1.2.1\n")})
        linea = en.transcripcion(correr, True, carpeta)[0]
        self.assertTrue(linea.startswith("TRANSCRIPCION: faster-whisper 1.2.1 (entorno propio en "), linea)
        self.assertTrue(correr.vistas[0].startswith(str(carpeta / "venv" / "Scripts/python.exe")), correr.vistas)
        en.transcripcion(correr, False, carpeta)
        self.assertTrue(correr.vistas[1].startswith(str(carpeta / "venv" / "bin/python")), correr.vistas)
        for sin_motor in (ejecutor({}), ejecutor({"": (1, b"PackageNotFoundError: faster-whisper\n")})):
            falta = en.transcripcion(sin_motor, True, carpeta)[0]
            self.assertTrue(falta.startswith("TRANSCRIPCION: FALTA (opcional"), falta)
            self.assertIn("transcribir.py instalar", falta)

    def test_transcripcion_no_confunde_denegacion_o_timeout_con_ausencia(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            carpeta = Path(d)
            python = carpeta / "venv" / "Scripts/python.exe"
            python.parent.mkdir(parents=True)
            python.write_bytes(b"x")
            for respuesta in ((126, b"access denied"), None, (1, b"unexpected error")):
                linea = en.transcripcion(lambda *args: respuesta, True, carpeta)[0]
                self.assertIn("SIN_COMPROBAR", linea)
                self.assertIn("REQUISITOS: SIN_COMPROBAR", en.cruzar_requisitos(["transcripcion"], [linea])[0])

    def test_la_carpeta_de_transcripcion_es_la_de_la_herramienta(self) -> None:
        """La regla está escrita dos veces (aquí y en `transcribir.py`): si una cambia sin la otra, la detección miente."""
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Transcripcion"))
        import transcribir

        anterior = en.os.environ.pop("KIT_TRANSCRIPCION_DIR", None)
        try:
            self.assertEqual(en.carpeta_de_transcripcion(), transcribir.carpeta_del_entorno())
            en.os.environ["KIT_TRANSCRIPCION_DIR"] = "C:/otra"
            self.assertEqual(en.carpeta_de_transcripcion(), transcribir.carpeta_del_entorno())
            self.assertEqual(en.carpeta_de_transcripcion(), Path("C:/otra"))
        finally:
            en.os.environ.pop("KIT_TRANSCRIPCION_DIR", None)
            if anterior is not None:
                en.os.environ["KIT_TRANSCRIPCION_DIR"] = anterior

    def test_transcripcion_se_cruza_como_requisito(self) -> None:
        con = ENTORNO + ["TRANSCRIPCION: faster-whisper 1.2.1 (entorno propio en x)"]
        self.assertEqual(en.cruzar_requisitos(["transcripcion"], con)[0], "REQUISITOS: EN_ORDEN (declarados: transcripcion)")
        sin = en.cruzar_requisitos(["transcripcion"], ENTORNO + ["TRANSCRIPCION: FALTA (opcional)"])
        self.assertEqual(sin[0], "REQUISITOS: FALTAN (declarados: transcripcion)")
        self.assertTrue(sin[1].startswith("falta: transcripcion (TRANSCRIPCION: FALTA"), sin)

    def test_ruff_distingue_el_modulo_del_path(self) -> None:
        distintas = ejecutor({"-m ruff": (0, b"ruff 0.17.4\n"), "ruff --version": (0, b"ruff 0.16.1\n")})
        self.assertIn("versiones distintas", en.ruff(distintas, hallar_todos)[0])
        iguales = ejecutor({"-m ruff": (0, b"ruff 0.17.4\n"), "ruff --version": (0, b"ruff 0.17.4\n")})
        self.assertEqual(en.ruff(iguales, hallar_todos), ["RUFF: 0.17.4 (`python -m ruff`)"])
        solo_path = ejecutor({"-m ruff": (1, b"No module named ruff\n"), "ruff --version": (0, b"ruff 0.16.1\n")})
        self.assertEqual(en.ruff(solo_path, hallar_todos), ["RUFF: 0.16.1 (`ruff` del PATH)"])
        self.assertEqual(en.ruff(ejecutor({"-m ruff": (1, b"")}), hallar_ninguno), ["RUFF: FALTA"])

    def test_python_lista_las_otras_versiones_de_py(self) -> None:
        salida = b" -V:3.14 *        C:\\Python314\\python.exe\r\n -V:3.12          C:\\Python312\\python.exe\r\n -V:3.9 C:\\x\r\n"
        linea = en.python(ejecutor({"py -0p": (0, salida)}), hallar_todos, True)[0]
        self.assertTrue(linea.startswith("PYTHON: "))
        actual = ".".join(en.platform.python_version_tuple()[:2])
        self.assertNotIn(f"{actual},", linea.split("otras con `py`: ")[-1] + ",")
        self.assertIn("3.12", linea)


class PruebasInforme(unittest.TestCase):
    def test_orden_fijo_y_nota_final_sin_nada_instalado(self) -> None:
        lineas = en.informe(ejecutor({}), hallar_ninguno, True)
        claves = [l.split(":")[0] for l in lineas]
        self.assertEqual(claves, ["SISTEMA", "WSL", "PYTHON", "GIT", "GH", "POWERSHELL_7", "POWERSHELL_5", "RUFF", "PYMUPDF", "PILLOW", "TRANSCRIPCION", "nota"])

    def test_el_equipo_real_no_falla(self) -> None:
        lineas = en.informe()
        self.assertTrue(lineas[0].startswith("SISTEMA: "))
        self.assertTrue(any(l.startswith("PYTHON: ") for l in lineas))
        self.assertTrue(lineas[-1].startswith("nota: "))


ENTORNO = ["SISTEMA: Windows 11", "WSL: Ubuntu (predeterminada, Stopped, WSL 2)", "PYTHON: 3.14.5 (con pip, x)", "GIT: 2.55.0",
           "GH: 2.102.0, sin sesión", "POWERSHELL_7: 7.6.9", "POWERSHELL_5: 5.1.1",
           "PSSCRIPTANALYZER: 1.25.0 en POWERSHELL_7, falta en POWERSHELL_5", "RUFF: FALTA", "PYMUPDF: FALTA (`python -m pip install pymupdf`)"]


class PruebasRequisitos(unittest.TestCase):
    """RK-162: lo que el proyecto declara frente a lo que el equipo tiene."""

    def test_lee_la_linea_con_o_sin_vineta_y_comillas(self) -> None:
        for texto in ("- requiere: WSL, `gh-sesion`; powershell-5.1.", "intro\n  * Requiere: wsl , gh-sesion ,powershell-5.1\nfin"):
            self.assertEqual(en.requisitos_declarados(texto), ["wsl", "gh-sesion", "powershell-5.1"])
        self.assertEqual(en.requisitos_declarados("sin la línea\nrequerimos: wsl"), [])

    def test_un_parentesis_explicativo_no_es_un_requisito(self) -> None:
        texto = "- requiere: wsl, ruff (RK-162: `sesion.py retomar` cruza esta línea con el entorno)."
        self.assertEqual(en.requisitos_declarados(texto), ["wsl", "ruff"])

    def test_pymupdf_se_cruza_como_requisito(self) -> None:
        self.assertTrue(any(l.startswith("falta: pymupdf") for l in en.cruzar_requisitos(["pymupdf"], ENTORNO)))
        con = ENTORNO[:-1] + ["PYMUPDF: 1.28.2"]
        self.assertEqual(en.cruzar_requisitos(["pymupdf"], con)[0], "REQUISITOS: EN_ORDEN (declarados: pymupdf)")

    def test_avisa_de_lo_que_falta_y_de_lo_desconocido(self) -> None:
        lineas = en.cruzar_requisitos(["wsl", "gh-sesion", "psscriptanalyzer", "ruff", "docker"], ENTORNO)
        self.assertTrue(lineas[0].startswith("REQUISITOS: FALTAN"))
        self.assertTrue(any(l.startswith("falta: gh-sesion (GH: 2.102.0, sin sesión)") for l in lineas))
        self.assertTrue(any(l.startswith("falta: psscriptanalyzer") for l in lineas))
        self.assertTrue(any(l.startswith("falta: ruff (RUFF: FALTA)") for l in lineas))
        self.assertFalse(any(l.startswith("falta: wsl") for l in lineas))
        self.assertTrue(any(l.startswith("desconocido: «docker»") for l in lineas))

    def test_todo_en_orden_y_wsl_sin_distribuciones(self) -> None:
        self.assertEqual(en.cruzar_requisitos(["wsl", "git", "powershell-7"], ENTORNO)[0],
                         "REQUISITOS: EN_ORDEN (declarados: wsl, git, powershell-7)")
        sin = [l for l in ENTORNO if not l.startswith("WSL")] + ["WSL: SIN_DISTRIBUCIONES (x)"]
        self.assertTrue(en.cruzar_requisitos(["wsl"], sin)[0].startswith("REQUISITOS: FALTAN"))
        self.assertTrue(en.cruzar_requisitos(["wsl"], [])[1].startswith("falta: wsl (no aparece"))


if __name__ == "__main__":
    unittest.main()
