"""Pruebas del comprobador de coherencia con repositorios del kit sintéticos."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import comprobar_kit as ck  # noqa: E402


def escribir(raiz: Path, ruta: str, texto: str) -> None:
    destino = raiz / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")


def kit_minimo(raiz: Path) -> None:
    escribir(raiz, "README.md", "**Versión metodológica: 1.2.3 · fecha**\n\n- **Versión 1.2.3, del 2026-01-01.**\n")
    escribir(raiz, "CHANGELOG.md", "# Cambios\n\n## [Sin publicar]\n\n## [1.2.3] - 2026-01-01\n")
    escribir(raiz, "04_Recursos_Reutilizables/Plantillas/11_X.md", "Metodología sin ruta.\n")


class PruebasEnlaces(unittest.TestCase):
    def test_picture_local_multilinea_y_ejemplos_excluidos(self) -> None:
        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            escribir(raiz, 'ok.svg', '<svg/>')
            escribir(raiz, 'a.md', '<picture>\n<source\n srcset="ok.svg 1x, falta.svg 2x">\n<img src="ok.svg">\n</picture>\n'
                     '```html\n<img src="ejemplo.svg">\n```\n`<img src="otro.svg">`\n<img src="data:image/png;base64,AA">\n')
            problemas = ck.comprobar_enlaces(raiz)
            self.assertEqual(len(problemas), 1)
            self.assertIn('falta.svg', problemas[0])

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        kit_minimo(self.raiz)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_kit_coherente_no_da_problemas(self) -> None:
        escribir(self.raiz, "a.md", "# Título\n\nVer [b](b.md#sección-uno) y [ancla](#título).\n")
        escribir(self.raiz, "b.md", "## Sección uno\n")
        self.assertEqual(ck.comprobar(self.raiz), [])

    def test_enlace_a_archivo_inexistente(self) -> None:
        escribir(self.raiz, "a.md", "[roto](no_existe.md)\n")
        problemas = ck.comprobar_enlaces(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("a.md:1", problemas[0])

    def test_ancla_inexistente(self) -> None:
        escribir(self.raiz, "a.md", "[x](b.md#no-hay)\n")
        escribir(self.raiz, "b.md", "## Hay\n")
        self.assertEqual(len(ck.comprobar_enlaces(self.raiz)), 1)

    def test_ancla_de_encabezado_con_codigo_en_linea(self) -> None:
        escribir(self.raiz, "a.md", "[x](b.md#mk-092--clear-equivale--2026)\n")
        escribir(self.raiz, "b.md", "## MK-092 — `/clear` equivale — 2026\n")
        self.assertEqual(ck.comprobar_enlaces(self.raiz), [])

    def test_encabezados_repetidos_numeran_sus_anclas(self) -> None:
        escribir(self.raiz, "a.md", "[x](b.md#igual-1)\n")
        escribir(self.raiz, "b.md", "## Igual\n\n## Igual\n")
        self.assertEqual(ck.comprobar_enlaces(self.raiz), [])

    def test_enlaces_externos_y_bloques_de_codigo_se_ignoran(self) -> None:
        escribir(self.raiz, "a.md", "[web](https://ejemplo.org/x)\n\n```\n[roto](no.md)\n```\n\n`[roto](no.md)`\n")
        self.assertEqual(ck.comprobar_enlaces(self.raiz), [])

    def test_enlace_a_carpeta_existente(self) -> None:
        escribir(self.raiz, "a.md", "[c](carpeta/)\n")
        (self.raiz / "carpeta").mkdir()
        self.assertEqual(ck.comprobar_enlaces(self.raiz), [])


class PruebasVersionMarcadoresIndices(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        kit_minimo(self.raiz)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_version_desconciliada_en_las_dos_menciones(self) -> None:
        escribir(self.raiz, "README.md", "**Versión metodológica: 1.2.2 · f**\n\n- **Versión 1.2.1, del 2026-01-01.**\n")
        problemas = ck.comprobar_version(self.raiz)
        self.assertEqual(len(problemas), 2)
        self.assertIn("1.2.2", problemas[0])

    def test_cabecera_de_version_desfasada_fuera_del_readme(self) -> None:
        escribir(self.raiz, "README.md", "**Versión metodológica: 1.2.3 · f**\n\n- **Versión 1.2.3, del 2026-01-01.**\n")
        escribir(self.raiz, "MANUAL_USUARIO.md", "Versión del kit 1.2.0 · 2026-01-01. Texto.\n")
        escribir(self.raiz, "03_Modulos_Especializados/M/README.md", "Módulo · referencia kit 1.2.0; no se comprueba.\n")
        escribir(self.raiz, "Mantenimiento/NOTA.md", "referencia kit 0.0.1\n")
        problemas = ck.comprobar_version(self.raiz)
        self.assertEqual(len(problemas), 2)
        self.assertTrue(any("MANUAL_USUARIO.md dice kit 1.2.0" in p for p in problemas))

    def test_marcador_de_ruta_en_plantilla(self) -> None:
        escribir(self.raiz, "04_Recursos_Reutilizables/Plantillas/11_X.md", "uno\nDetalle: [RUTA_DEL_KIT]/x.md\n")
        problemas = ck.comprobar_marcadores(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("11_X.md:2", problemas[0])

    def test_tramo_sin_enlazar_desde_el_indice(self) -> None:
        escribir(self.raiz, "Mantenimiento/MEMORIA_HISTORIA_KIT.md", "[t1](Historia_memoria/t1.md)\n")
        escribir(self.raiz, "Mantenimiento/Historia_memoria/t1.md", "## a\n")
        escribir(self.raiz, "Mantenimiento/Historia_memoria/t2.md", "## b\n")
        problemas = ck.comprobar_indices(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("t2.md", problemas[0])

    def test_entrada_del_tramo_reciente_sin_linea_en_el_indice(self) -> None:
        escribir(self.raiz, "Mantenimiento/MEMORIA_HISTORIA_KIT.md",
                 "## [t](Historia_memoria/t_y_siguientes.md)\n\n- 2026-01-01 · Primera\n")
        escribir(self.raiz, "Mantenimiento/Historia_memoria/t_y_siguientes.md",
                 "# Tramo\n\n## 2026-01-02 · Nueva\n\n## 2026-01-01 · Primera\n")
        problemas = ck.comprobar_indices(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("2026-01-02 · Nueva", problemas[0])

    def test_indices_completos(self) -> None:
        escribir(self.raiz, "Mantenimiento/MEMORIA_HISTORIA_KIT.md",
                 "[t1](Historia_memoria/t1.md)\n[t2](Historia_memoria/t2.md)\n")
        escribir(self.raiz, "Mantenimiento/Historia_memoria/t1.md", "## a\n")
        escribir(self.raiz, "Mantenimiento/Historia_memoria/t2.md", "## b\n")
        self.assertEqual(ck.comprobar_indices(self.raiz), [])

    def test_casos_divididos_controlan_indice_y_no_repeticiones(self) -> None:
        frase = "Esta frase suficientemente larga se repite en casos históricos por diseño y debe quedar excluida del detector."
        escribir(self.raiz, "Mantenimiento/CASOS_DE_TRASPASO.md",
                 "## [Casos](Casos_de_traspaso/C-73_y_siguientes.md)\n\n- C-80 · Nuevo\n")
        escribir(self.raiz, "Mantenimiento/Casos_de_traspaso/C-73_y_siguientes.md", "## C-80 · Nuevo\n\n" + frase)
        escribir(self.raiz, "Otro.md", frase)
        self.assertEqual(ck.comprobar_indices(self.raiz), [])
        self.assertEqual(ck.avisar_repeticiones(self.raiz), [])
        escribir(self.raiz, "Mantenimiento/Casos_de_traspaso/C-73_y_siguientes.md", "## C-81 · Falta\n")
        self.assertTrue(any("C-81" in p for p in ck.comprobar_indices(self.raiz)))
        escribir(self.raiz, "Mantenimiento/Casos_de_traspaso/C-82.md", "## Otro\n")
        self.assertTrue(any("C-82.md" in p for p in ck.comprobar_indices(self.raiz)))

    def test_raiz_sin_lista_en_agents_no_comprueba_nada(self) -> None:
        escribir(self.raiz, "SUELTO.md", "x\n")
        self.assertEqual(ck.comprobar_raiz(self.raiz), [])

    def test_raiz_avisa_de_un_archivo_que_no_esta_en_la_lista(self) -> None:
        escribir(self.raiz, "AGENTS.md", "- Raíz del kit: `README.md`, `AGENTS.md`, `Con espacio.cmd`.\n")
        escribir(self.raiz, "Con espacio.cmd", "x\n")
        self.assertEqual(ck.comprobar_raiz(self.raiz), [
            "raiz: `CHANGELOG.md` está en la raíz y no figura en la lista «Raíz del kit» de AGENTS.md; muévelo a una carpeta o agrégalo a la lista"])
        escribir(self.raiz, "AGENTS.md", "- Raíz del kit: `README.md`, `AGENTS.md`, `CHANGELOG.md`, `Con espacio.cmd`.\n")
        self.assertEqual(ck.comprobar_raiz(self.raiz), [])

    def test_comando_inexistente_y_comando_sin_mencionar(self) -> None:
        carpeta = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{carpeta}/kit-uno/SKILL.md", "x\n")
        escribir(self.raiz, f"{carpeta}/kit-dos/SKILL.md", "x\n")
        escribir(self.raiz, "README.md", "linea uno\n\n`/kit-uno` y `/kit-fantasma`; en OpenCode, `@kit-dos`.\n")
        escribir(self.raiz, "MANUAL_USUARIO.md", "`/kit-uno` y `/kit-dos`.\n")
        problemas = ck.comprobar_comandos(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("README.md:3", problemas[0])
        self.assertIn("kit-fantasma", problemas[0])

    def test_comando_ausente_de_un_documento(self) -> None:
        carpeta = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{carpeta}/kit-uno/SKILL.md", "x\n")
        escribir(self.raiz, "README.md", "`/kit-uno`\n")
        escribir(self.raiz, "MANUAL_USUARIO.md", "sin comandos\n")
        problemas = ck.comprobar_comandos(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("MANUAL_USUARIO.md no menciona", problemas[0])

    def test_comandos_neutrales_y_prefijos_de_las_tres_aplicaciones(self) -> None:
        carpeta = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{carpeta}/kit-uno/SKILL.md", "x\n")
        for prefijo in ("", "/", "$", "@"):
            with self.subTest(prefijo=prefijo):
                for documento in ("README.md", "MANUAL_USUARIO.md"):
                    escribir(self.raiz, documento, f"`{prefijo}kit-uno`\n")
                self.assertEqual(ck.comprobar_comandos(self.raiz), [])

    def test_comandos_inexistentes_neutrales_y_codex_no_se_omiten(self) -> None:
        carpeta = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{carpeta}/kit-uno/SKILL.md", "x\n")
        escribir(self.raiz, "MANUAL_USUARIO.md", "`/kit-uno`\n")
        for prefijo in ("", "$"):
            with self.subTest(prefijo=prefijo):
                escribir(self.raiz, "README.md", f"`/kit-uno` y `{prefijo}kit-fantasma`\n")
                problemas = ck.comprobar_comandos(self.raiz)
                self.assertEqual(len(problemas), 1)
                self.assertIn("nombra «kit-fantasma», que no existe", problemas[0])

    def test_una_ruta_o_un_nombre_parcial_no_acreditan_un_comando(self) -> None:
        carpeta = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{carpeta}/kit-uno/SKILL.md", "x\n")
        escribir(self.raiz, "MANUAL_USUARIO.md", "`/kit-uno`\n")
        escribir(self.raiz, "README.md", "`carpeta/kit-uno` y `otro-kit-uno`\n")
        self.assertEqual(ck.comprobar_comandos(self.raiz), ["comandos: README.md no menciona «kit-uno»"])

    def _skill(self, carpeta: str, cabecera: str, cuerpo: str = "texto\n") -> None:
        base = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{base}/{carpeta}/SKILL.md", f"---\n{cabecera}\n---\n{cuerpo}")

    def test_skill_valida(self) -> None:
        self._skill("kit-uno", 'name: kit-uno\ndescription: "Hace algo útil."\nargument-hint: "[x]"')
        self.assertEqual(ck.comprobar_skills(self.raiz), [])

    def test_skill_con_nombre_distinto_a_su_carpeta_o_mal_formado(self) -> None:
        self._skill("kit-uno", "name: kit-dos\ndescription: Algo.")
        self.assertEqual(len(ck.comprobar_skills(self.raiz)), 1)
        self._skill("Kit_Uno", "name: Kit_Uno\ndescription: Algo.")
        problemas = ck.comprobar_skills(self.raiz)
        self.assertEqual(len(problemas), 2)  # el primero sigue mal; el segundo coincide con su carpeta pero no cumple a-z
        self.assertTrue(any("Kit_Uno" in x and "a-z" in x for x in problemas))

    def test_skill_sin_descripcion_o_con_descripcion_demasiado_larga(self) -> None:
        self._skill("kit-uno", "name: kit-uno")
        self.assertEqual(len(ck.comprobar_skills(self.raiz)), 1)
        self._skill("kit-uno", "name: kit-uno\ndescription: " + "a" * 1025)
        self.assertEqual(len(ck.comprobar_skills(self.raiz)), 1)

    def test_skill_demasiado_larga_o_sin_encabezado(self) -> None:
        self._skill("kit-uno", "name: kit-uno\ndescription: Algo.", "línea\n" * 500)
        self.assertEqual(len(ck.comprobar_skills(self.raiz)), 1)
        base = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
        escribir(self.raiz, f"{base}/kit-uno/SKILL.md", "sin encabezado\n")
        problemas = ck.comprobar_skills(self.raiz)
        self.assertEqual(len(problemas), 4)  # sin encabezado, name vacío distinto de la carpeta, name mal formado y sin descripción
        self.assertTrue(any("encabezado" in x for x in problemas))


class PruebasRepeticiones(unittest.TestCase):
    FRASE = "Esta frase es lo bastante larga para contarse como repetida entre dos documentos del kit."

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        kit_minimo(self.raiz)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_frase_larga_repetida_entre_dos_documentos(self) -> None:
        escribir(self.raiz, "a.md", f"- **{self.FRASE}**\n")
        escribir(self.raiz, "b.md", f"{self.FRASE}\nOtra cosa.\n")
        avisos = ck.avisar_repeticiones(self.raiz)
        self.assertEqual(len(avisos), 1)
        self.assertIn("a.md y b.md comparten 1 frase", avisos[0])

    def test_frases_cortas_bloques_y_registros_historicos_se_ignoran(self) -> None:
        contenido = "Frase corta.\n```\n" + self.FRASE + "\n```\n"
        escribir(self.raiz, "a.md", contenido)
        escribir(self.raiz, "b.md", contenido)
        escribir(self.raiz, "Mantenimiento/Registro_mejoras/t.md", self.FRASE + "\n")
        escribir(self.raiz, "c.md", self.FRASE + "\n")
        self.assertEqual(ck.avisar_repeticiones(self.raiz), [])

    def test_el_aviso_no_entra_en_los_problemas(self) -> None:
        escribir(self.raiz, "a.md", self.FRASE + "\n")
        escribir(self.raiz, "b.md", self.FRASE + "\n")
        self.assertEqual(ck.comprobar(self.raiz), [])


class PruebasAnalisis(unittest.TestCase):
    """El análisis estático local avisa cuando falta una herramienta y lee la versión fijada del flujo."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        escribir(self.raiz, ck.FLUJO, "pip install ruff==9.9.9\nInstall-Module PSScriptAnalyzer -RequiredVersion 8.8.8 -Scope CurrentUser\n")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_lee_las_versiones_fijadas_del_flujo(self) -> None:
        self.assertEqual(ck.version_fijada(self.raiz, ck.RUFF_FIJADO), "9.9.9")
        self.assertEqual(ck.version_fijada(self.raiz, ck.PSA_FIJADO), "8.8.8")
        self.assertIsNone(ck.version_fijada(self.raiz / "otra", ck.RUFF_FIJADO))

    def test_sin_ruff_es_un_problema_con_el_comando_para_instalarlo(self) -> None:
        fallo = subprocess.CompletedProcess([], 1, "", "No module named ruff")
        with mock.patch.object(ck.subprocess, "run", return_value=fallo), mock.patch.object(ck.shutil, "which", return_value=None):
            problemas, avisos = ck.analizar_python(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("falta ruff", problemas[0])
        self.assertIn("ruff==9.9.9", problemas[0])
        self.assertEqual(avisos, [])

    def test_ruff_con_otra_version_avisa_y_no_falla(self) -> None:
        respuestas = [subprocess.CompletedProcess([], 0, "ruff 1.0.0\n", ""), subprocess.CompletedProcess([], 0, "All checks passed!\n", "")]
        with mock.patch.object(ck.subprocess, "run", side_effect=respuestas):
            problemas, avisos = ck.analizar_python(self.raiz)
        self.assertEqual(problemas, [])
        self.assertIn("1.0.0", avisos[0])
        self.assertIn("9.9.9", avisos[0])

    def test_hallazgos_de_ruff_son_problemas(self) -> None:
        respuestas = [subprocess.CompletedProcess([], 0, "ruff 9.9.9\n", ""),
                      subprocess.CompletedProcess([], 1, "a.py:1:8: F401 [*] `os` imported but unused\nFound 1 error.\n", "")]
        with mock.patch.object(ck.subprocess, "run", side_effect=respuestas):
            problemas, _ = ck.analizar_python(self.raiz)
        self.assertEqual(problemas, ["analisis: ruff a.py:1:8: F401 [*] `os` imported but unused"])

    def test_powershell_sin_la_configuracion_no_se_analiza(self) -> None:
        self.assertEqual(ck.analizar_powershell(self.raiz), ([], []))

    def test_sin_psscriptanalyzer_es_un_problema_con_el_comando_para_instalarlo(self) -> None:
        escribir(self.raiz, ck.CONFIG_POWERSHELL, "@{}\n")
        sin_modulo = subprocess.CompletedProcess([], 0, "FALTA\n", "")
        with mock.patch.object(ck.subprocess, "run", return_value=sin_modulo), mock.patch.object(ck.shutil, "which", return_value="pwsh"):
            problemas, _ = ck.analizar_powershell(self.raiz)
        self.assertEqual(len(problemas), 1)
        self.assertIn("falta PSScriptAnalyzer", problemas[0])
        self.assertIn("-RequiredVersion 8.8.8", problemas[0])

    def test_sin_powershell_es_un_problema(self) -> None:
        escribir(self.raiz, ck.CONFIG_POWERSHELL, "@{}\n")
        with mock.patch.object(ck.shutil, "which", return_value=None):
            problemas, _ = ck.analizar_powershell(self.raiz)
        self.assertIn("falta PowerShell", problemas[0])

    def test_hallazgos_y_version_distinta_de_psscriptanalyzer(self) -> None:
        escribir(self.raiz, ck.CONFIG_POWERSHELL, "@{}\n")
        salida = "VERSION|1.0.0\nHALLAZGO|a.ps1|3|PSUseApprovedVerbs|Verbo no aprobado\n"
        with mock.patch.object(ck.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, salida, "")), \
                mock.patch.object(ck.shutil, "which", return_value="pwsh"):
            problemas, avisos = ck.analizar_powershell(self.raiz)
        self.assertEqual(problemas, ["analisis: a.ps1:3 PSUseApprovedVerbs: Verbo no aprobado"])
        self.assertIn("1.0.0", avisos[0])

    def test_comprobar_no_corre_el_analisis(self) -> None:
        kit_minimo(self.raiz)
        with mock.patch.object(ck, "analizar", side_effect=AssertionError("no debe correr")):
            self.assertEqual(ck.comprobar(self.raiz), [])


if __name__ == "__main__":
    unittest.main()
