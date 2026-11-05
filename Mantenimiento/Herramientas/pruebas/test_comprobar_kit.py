"""Pruebas del comprobador de coherencia con repositorios del kit sintéticos."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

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
        self.assertEqual(len(problemas), 1)
        self.assertIn("MANUAL_USUARIO.md dice kit 1.2.0", problemas[0])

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
                 "[t](Historia_memoria/t_y_siguientes.md)\n\n- 2026-01-01 · Primera\n")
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


if __name__ == "__main__":
    unittest.main()
