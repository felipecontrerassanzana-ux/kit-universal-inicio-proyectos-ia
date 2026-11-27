"""Pruebas de la comparación del kit con GitHub y con los comandos instalados, con repositorios locales temporales."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import estado_kit as ek  # noqa: E402


def readme(version: str) -> str:
    return f"# Kit\n\n**Versión metodológica: {version} · 2026-11-06 · Repositorio privado.**\n"


def comando(version: str) -> str:
    return f"---\nname: kit-x\n---\n<!-- kit-universal:adaptador-claude-code -->\n<!-- kit-universal:version {version} -->\n"


def git(carpeta: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(carpeta), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                   check=True, capture_output=True)


class PruebasVersion(unittest.TestCase):
    def test_detecta_los_comandos_en_la_carpeta_propia_de_opencode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            casa = Path(tmp)
            carpeta = casa / ".config" / "opencode" / "skills" / "kit-retomar"
            carpeta.mkdir(parents=True)
            (carpeta / "SKILL.md").write_text(comando("3.26.1"), encoding="utf-8")
            self.assertEqual(ek.comandos_instalados(casa), {str(carpeta.parent): ["3.26.1"]})

    def test_lee_la_version_del_encabezado(self) -> None:
        self.assertEqual(ek.version_de(readme("3.19.1")), "3.19.1")

    def test_sin_version_devuelve_vacio(self) -> None:
        self.assertEqual(ek.version_de("# Nada\n"), "")


class PruebasAcceso(unittest.TestCase):
    def test_sin_red_no_invoca_git_y_conserva_comandos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "README.md").write_text(readme("3.25.1"), encoding="utf-8")
            with mock.patch.object(ek, "git", side_effect=AssertionError("no debe invocar Git")):
                texto = "\n".join(ek.informe(raiz, inicio=raiz, sin_red=True))
            self.assertIn("KIT_GITHUB: SIN_COMPROBAR", texto)
            self.assertIn("--sin-red", texto)
            self.assertIn("COMANDOS: SIN_INSTALAR", texto)

    def test_los_mensajes_de_autenticacion_se_distinguen_de_la_red(self) -> None:
        for texto in ("remote: Repository not found.", "fatal: Authentication failed for 'https://github.com/x/y/'",
                      "fatal: could not read Username for 'https://github.com': terminal prompts disabled",
                      "fatal: unable to access 'https://github.com/x/y/': The requested URL returned error: 403"):
            self.assertTrue(ek.AUTENTICACION.search(texto), texto)
        for texto in ("fatal: unable to access 'https://github.com/x/y/': Could not resolve host: github.com", "tiempo agotado"):
            self.assertFalse(ek.AUTENTICACION.search(texto), texto)


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class PruebasInforme(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name).resolve()
        self.casa = self.base / "casa"
        self.casa.mkdir()
        self.remoto = self.base / "remoto.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remoto)], check=True, capture_output=True)
        self.kit = self.base / "kit"
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.kit)], check=True, capture_output=True)
        (self.kit / "README.md").write_text(readme("3.19.1"), encoding="utf-8")
        git(self.kit, "add", "-A")
        git(self.kit, "commit", "-q", "-m", "uno")
        git(self.kit, "remote", "add", "origin", str(self.remoto))
        git(self.kit, "push", "-q", "origin", "main")
        git(self.kit, "remote", "set-head", "origin", "main")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def texto(self) -> str:
        return "\n".join(ek.informe(self.kit, 20, self.casa))

    def test_al_dia(self) -> None:
        self.assertIn("KIT_GITHUB: AL_DIA (versión 3.19.1)", self.texto())

    def test_atrasado_dice_la_version_de_github(self) -> None:
        otra = self.base / "otra"
        subprocess.run(["git", "clone", "-q", str(self.remoto), str(otra)], check=True, capture_output=True)
        (otra / "README.md").write_text(readme("3.20.0"), encoding="utf-8")
        git(otra, "commit", "-q", "-am", "dos")
        git(otra, "push", "-q", "origin", "main")
        texto = self.texto()
        self.assertIn("KIT_GITHUB: ATRASADO (1 commits; GitHub tiene la versión 3.20.0, esta copia la 3.19.1)", texto)
        self.assertIn("Actualizar el kit", texto)

    def publicar_otra_version(self, version: str, etiqueta: str | None, rama: str = "main") -> None:
        """Otro equipo sube un commit con la versión y, si se da, su etiqueta."""
        otra = self.base / f"otra-{version}"
        subprocess.run(["git", "clone", "-q", str(self.remoto), str(otra)], check=True, capture_output=True)
        if rama != "main":
            git(otra, "checkout", "-q", "-b", rama)
        (otra / "README.md").write_text(readme(version), encoding="utf-8")
        git(otra, "commit", "-q", "-am", f"v{version}")
        if etiqueta:
            git(otra, "tag", etiqueta)
        git(otra, "push", "-q", "origin", rama, *(["--tags"] if etiqueta else []))

    def test_con_etiquetas_el_trabajo_posterior_a_la_ultima_no_cuenta_como_atraso(self) -> None:
        git(self.kit, "tag", "v3.19.1")
        git(self.kit, "push", "-q", "origin", "v3.19.1")
        self.publicar_otra_version("3.20.0", None)  # main avanza, pero sin publicar
        self.assertIn("KIT_GITHUB: AL_DIA (versión 3.19.1)", self.texto())

    def test_con_etiquetas_una_publicada_nueva_si_atrasa_y_dice_cual(self) -> None:
        git(self.kit, "tag", "v3.19.1")
        git(self.kit, "push", "-q", "origin", "v3.19.1")
        self.publicar_otra_version("3.19.2", "v3.19.2")
        self.assertIn("KIT_GITHUB: ATRASADO (1 commits; la última versión publicada es la 3.19.2 (v3.19.2), esta copia la 3.19.1)", self.texto())

    def test_la_ultima_etiqueta_se_ordena_por_version_y_no_por_texto(self) -> None:
        self.publicar_otra_version("3.9.0", "v3.9.0")
        self.publicar_otra_version("3.19.2", "v3.19.2")
        self.assertIn("la última versión publicada es la 3.19.2 (v3.19.2)", self.texto())

    def test_una_etiqueta_que_no_esta_en_la_rama_principal_se_ignora(self) -> None:
        self.publicar_otra_version("3.99.0", "v3.99.0", rama="prueba")
        self.assertIn("KIT_GITHUB: AL_DIA (versión 3.19.1)", self.texto())

    def test_en_otra_rama_no_compara(self) -> None:
        git(self.kit, "checkout", "-q", "-b", "trabajo")
        self.assertIn("KIT_GITHUB: RAMA_DISTINTA", self.texto())

    def test_aviso_de_rama_en_el_cierre_del_kit(self) -> None:
        (self.kit / "Mantenimiento").mkdir()
        (self.kit / "Mantenimiento" / "MEMORIA_PERSISTENTE_KIT.md").write_text("# Memoria\n", encoding="utf-8")
        git(self.kit, "add", "-A")
        git(self.kit, "commit", "-q", "-m", "memoria")
        self.assertEqual(ek.aviso_de_rama(self.kit), [])
        git(self.kit, "checkout", "-q", "-b", "trabajo")
        (self.kit / "x.txt").write_text("x", encoding="utf-8")
        git(self.kit, "add", "-A")
        git(self.kit, "commit", "-q", "-m", "x")
        aviso = ek.aviso_de_rama(self.kit)
        self.assertEqual(len(aviso), 1)
        self.assertTrue(aviso[0].startswith("falta: el kit queda en la rama `trabajo`, con 1 commits sin integrar en `main`"))
        self.assertIn("RAMA_DISTINTA", aviso[0])
        a_proposito = ek.aviso_de_rama(self.kit, "faltan pruebas")
        self.assertTrue(a_proposito[0].startswith("aviso: el kit queda en la rama `trabajo`"))
        self.assertIn("a propósito: faltan pruebas", a_proposito[0])
        git(self.kit, "checkout", "-q", "main")
        self.assertEqual(ek.aviso_de_rama(self.kit), [])

    def test_aviso_de_rama_no_dice_nada_fuera_del_kit(self) -> None:
        git(self.kit, "checkout", "-q", "-b", "trabajo")
        self.assertEqual(ek.aviso_de_rama(self.kit), [])

    def test_sin_git(self) -> None:
        copia = self.base / "copia"
        copia.mkdir()
        (copia / "README.md").write_text(readme("3.19.1"), encoding="utf-8")
        self.assertIn("KIT_GITHUB: SIN_GIT", "\n".join(ek.informe(copia, 20, self.casa)))

    def test_sin_remoto(self) -> None:
        git(self.kit, "remote", "remove", "origin")
        self.assertIn("KIT_GITHUB: SIN_REMOTO", self.texto())

    def test_remoto_inalcanzable_es_sin_red_y_no_falla(self) -> None:
        git(self.kit, "remote", "set-url", "origin", str(self.base / "no-existe.git"))
        self.assertIn("KIT_GITHUB: SIN_RED", self.texto())

    def test_sin_acceso_cuando_github_rechaza_las_credenciales(self) -> None:
        real = ek.git

        def falso(kit: Path, *args: str, segundos: int = 12) -> tuple[int, str, str]:
            if args[:1] == ("fetch",):
                return 128, "", "remote: Repository not found.\nfatal: repository 'https://github.com/x/y/' not found"
            return real(kit, *args, segundos=segundos)

        with mock.patch.object(ek, "git", falso):
            texto = self.texto()
        self.assertIn("KIT_GITHUB: SIN_ACCESO", texto)
        self.assertIn("Conectar con GitHub", texto)

    def test_comandos_sin_instalar_al_dia_y_atrasados(self) -> None:
        self.assertIn("COMANDOS: SIN_INSTALAR", self.texto())
        carpeta = self.casa / ".claude" / "skills" / "kit-retomar"
        carpeta.mkdir(parents=True)
        (carpeta / "SKILL.md").write_text(comando("3.19.1"), encoding="utf-8")
        self.assertIn("COMANDOS: AL_DIA (1 en la versión 3.19.1", self.texto())
        (carpeta / "SKILL.md").write_text(comando("3.19.0"), encoding="utf-8")
        self.assertIn("COMANDOS: ATRASADOS (1 en 3.19.0; el kit local está en 3.19.1", self.texto())

    def test_un_comando_ajeno_al_kit_no_cuenta(self) -> None:
        carpeta = self.casa / ".agents" / "skills" / "kit-otro"
        carpeta.mkdir(parents=True)
        (carpeta / "SKILL.md").write_text("---\nname: kit-otro\n---\n<!-- kit-universal:version 1.0.0 -->\n", encoding="utf-8")
        self.assertIn("COMANDOS: SIN_INSTALAR", self.texto())


if __name__ == "__main__":
    unittest.main()
