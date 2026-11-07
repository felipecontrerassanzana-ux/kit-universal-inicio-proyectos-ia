"""Pruebas de la herramienta que decide qué parte del flujo de GitHub corre según lo que cambió (DK-053)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import alcance_del_flujo as af  # noqa: E402

CARPETAS = [
    "04_Recursos_Reutilizables/Adaptadores/Claude_Code/pruebas",
    "04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/pruebas",
    "04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas",
    "04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto/pruebas",
    "Mantenimiento/Herramientas/pruebas",
]
MUDANZA = ["04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas"]
SESION = ["04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/pruebas", "04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto/pruebas"]
DEMAS = ["04_Recursos_Reutilizables/Adaptadores/Claude_Code/pruebas", "Mantenimiento/Herramientas/pruebas"]


def decidir(grupo: str, cambiados, todo: bool = False) -> list[str]:
    return af.decidir(grupo, cambiados, todo, CARPETAS)


class PruebasElAlcanceSegunLoQueCambio(unittest.TestCase):
    def test_solo_documentos_no_corre_pruebas_ni_analisis(self) -> None:
        cambiados = ["README.md", "Mantenimiento/ROADMAP_KIT.md", "CHANGELOG.md"]
        for grupo in ("mudanza", "sesion", "demas"):
            self.assertEqual(decidir(grupo, cambiados), [], grupo)
        self.assertEqual(decidir("analisis", cambiados), ["no"])

    def test_un_documento_dentro_de_los_recursos_si_corre_las_pruebas_menos_la_mudanza(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills/kit-retomar/SKILL.md"]
        self.assertEqual(decidir("mudanza", cambiados), [])
        self.assertEqual(decidir("sesion", cambiados), SESION)
        self.assertEqual(decidir("demas", cambiados), DEMAS)
        self.assertEqual(decidir("analisis", cambiados), ["no"])

    def test_un_cambio_de_codigo_ajeno_a_la_mudanza_no_corre_la_mudanza(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/sesion.py"]
        self.assertEqual(decidir("mudanza", cambiados), [])
        self.assertEqual(decidir("sesion", cambiados), SESION)
        self.assertEqual(decidir("demas", cambiados), DEMAS)
        self.assertEqual(decidir("analisis", cambiados), ["si"])

    def test_un_cambio_en_el_codigo_de_la_mudanza_la_corre(self) -> None:
        cambiados = ["04_Recursos_Reutilizables/Codigo/Mover_proyecto/restos_de_ruta.py"]
        self.assertEqual(decidir("mudanza", cambiados), MUDANZA)
        cambiados = ["04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas/test_copia_verificada.py"]
        self.assertEqual(decidir("mudanza", cambiados), MUDANZA)

    def test_todo_corre_todo(self) -> None:
        self.assertEqual(decidir("mudanza", ["README.md"], todo=True), MUDANZA)
        self.assertEqual(decidir("sesion", ["README.md"], todo=True), SESION)
        self.assertEqual(decidir("demas", ["README.md"], todo=True), DEMAS)
        self.assertEqual(decidir("analisis", ["README.md"], todo=True), ["si"])

    def test_cambiar_el_flujo_corre_todo(self) -> None:
        for archivo in (".github/workflows/comprobar.yml", "Mantenimiento/Herramientas/alcance_del_flujo.py", "Mantenimiento/Herramientas/comprobar_kit.py"):
            self.assertEqual(decidir("mudanza", [archivo]), MUDANZA, archivo)
            self.assertEqual(decidir("analisis", [archivo]), ["si"], archivo)

    def test_sin_saber_que_cambio_se_corre_todo(self) -> None:
        self.assertEqual(decidir("mudanza", None), MUDANZA)
        self.assertEqual(decidir("demas", None), DEMAS)
        self.assertEqual(decidir("analisis", None), ["si"])

    def test_una_diferencia_vacia_no_corre_nada(self) -> None:
        self.assertEqual(decidir("demas", []), [])
        self.assertEqual(decidir("analisis", []), ["no"])

    def test_un_archivo_que_no_es_documento_ni_codigo_conocido_corre_las_pruebas(self) -> None:
        cambiados = ["03_Modulos_Especializados/datos.json"]
        self.assertEqual(decidir("sesion", cambiados), SESION)
        self.assertEqual(decidir("mudanza", cambiados), [])

    def test_un_grupo_desconocido_falla(self) -> None:
        with self.assertRaises(ValueError):
            decidir("otro", ["a.py"])

    def test_un_documento_mezclado_con_codigo_ya_no_es_solo_documentacion(self) -> None:
        self.assertFalse(af.es_solo_documentacion(["README.md", "x.py"]))
        self.assertTrue(af.es_solo_documentacion(["README.md", "docs/a.png"]))
        self.assertFalse(af.es_solo_documentacion([]))

    def test_las_carpetas_de_pruebas_se_descubren_y_toda_carpeta_cae_en_un_grupo(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            raiz = Path(t)
            for ruta in ("Nueva/pruebas", "04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas"):
                (raiz / ruta).mkdir(parents=True)
                (raiz / ruta / "test_x.py").write_text("", encoding="utf-8")
            carpetas = af.carpetas_de_pruebas(raiz)
            self.assertEqual(carpetas, ["04_Recursos_Reutilizables/Codigo/Mover_proyecto/pruebas", "Nueva/pruebas"])
            reunidas = sorted(c for g in ("mudanza", "sesion", "demas") for c in af.decidir(g, None, True, carpetas))
            self.assertEqual(reunidas, carpetas)  # una carpeta nueva con pruebas entra sola en `demas`

    def test_en_este_repositorio_cada_carpeta_de_pruebas_cae_en_un_solo_grupo(self) -> None:
        carpetas = af.carpetas_de_pruebas(af.RAIZ)
        self.assertGreaterEqual(len(carpetas), 8)
        reunidas = [c for g in ("mudanza", "sesion", "demas") for c in af.decidir(g, None, True, carpetas)]
        self.assertEqual(sorted(reunidas), carpetas)
        self.assertEqual(len(reunidas), len(set(reunidas)))


if __name__ == "__main__":
    unittest.main()
