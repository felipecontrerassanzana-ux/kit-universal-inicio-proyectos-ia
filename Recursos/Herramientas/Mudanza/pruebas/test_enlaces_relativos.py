"""Pruebas de los enlaces relativos que una mudanza rompe, con árboles temporales (sin Git)."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import enlaces_relativos as er  # noqa: E402


class Base(unittest.TestCase):
    """Como la mudanza real: `Proyectos IA/ChatGPT/<proyectos>` pasa a `Proyectos IA/<proyectos>`; `Vecino` ya estaba en `Proyectos IA`."""

    def setUp(self) -> None:
        self.base = Path(tempfile.mkdtemp()).resolve()
        self.raiz = self.base / "Proyectos IA"
        self.contenedora = self.raiz / "ChatGPT"
        self.pares = [(str(self.contenedora), str(self.raiz))]
        for ruta in (self.contenedora / "Web Tecno", self.contenedora / "Kit", self.raiz / "Vecino" / "docs" / "entradas"):
            ruta.mkdir(parents=True)
        (self.contenedora / "Web Tecno" / "INICIO.md").write_text("inicio\n", encoding="utf-8")
        (self.contenedora / "Web Tecno" / "docs").mkdir()
        (self.contenedora / "Web Tecno" / "docs" / "nota.md").write_text("nota\n", encoding="utf-8")
        (self.contenedora / "Kit" / "README.md").write_text("kit\n", encoding="utf-8")
        (self.raiz / "Vecino" / "README.md").write_text("vecino\n", encoding="utf-8")
        self.entrada = self.raiz / "Vecino" / "docs" / "entradas" / "X.md"

    def tearDown(self) -> None:
        shutil.rmtree(self.base, ignore_errors=True)

    def del_vecino(self, texto: str, sueltas: bool = True) -> tuple[str, list[tuple[str, str]]]:
        """Reescribe `texto` como si estuviera en un archivo del vecino, que no se mueve."""
        return er.reescribir(texto, self.entrada, self.entrada, self.pares, sueltas)


class PruebasElDescarteRapidoDeTextosSinReferencias(unittest.TestCase):
    """RK-111: un texto sin ninguna marca de referencia no se recorre con la expresión larga, y las demás formas siguen reconociéndose."""

    def referencias(self, texto: str) -> list[str]:
        return [r for _, _, r in er.referencias(texto, True)]

    def test_un_texto_sin_marcas_no_tiene_referencias(self) -> None:
        self.assertEqual(self.referencias("solo prosa, sin enlaces ni rutas\n" * 3), [])

    def test_cada_forma_con_su_marca_se_sigue_reconociendo(self) -> None:
        self.assertEqual(self.referencias("[a](../x.md)"), ["../x.md"])
        self.assertEqual(self.referencias("ver ./y.md hoy"), ["./y.md"])
        self.assertEqual(self.referencias("ver ..\\z.md hoy"), ["..\\z.md"])
        self.assertEqual(self.referencias('<A HREF="w/v.html">'), ["w/v.html"])
        self.assertEqual(self.referencias("<img SRC='i/p.png'>"), ["i/p.png"])


class PruebasUnVecinoQueApuntaAlgoQueSeFue(Base):
    def test_el_enlace_con_espacio_codificado_del_caso_real_llega_al_sitio_nuevo(self) -> None:
        nuevo, cambios = self.del_vecino("Recorrido: [INICIO](../../../ChatGPT/Web%20Tecno/INICIO.md) y guía.")
        self.assertEqual(nuevo, "Recorrido: [INICIO](../../../Web%20Tecno/INICIO.md) y guía.")
        self.assertEqual(cambios, [("../../../ChatGPT/Web%20Tecno/INICIO.md", "../../../Web%20Tecno/INICIO.md")])

    def test_el_enlace_nuevo_resuelve_a_un_archivo_que_existe_una_vez_hecha_la_mudanza(self) -> None:
        # Se hace la mudanza de verdad: el destino existe y el origen ya no.
        for hijo in list(self.contenedora.iterdir()):
            shutil.move(str(hijo), str(self.raiz / hijo.name))
        self.contenedora.rmdir()
        nuevo, _ = self.del_vecino("[a](../../../ChatGPT/Kit/README.md) [b](../../../ChatGPT/Web%20Tecno/docs/nota.md#parte)")
        self.assertEqual(nuevo, "[a](../../../Kit/README.md) [b](../../../Web%20Tecno/docs/nota.md#parte)")
        for destino in ("../../../Kit/README.md", "../../../Web Tecno/docs/nota.md"):
            self.assertTrue((self.entrada.parent / destino).is_file(), destino)

    def test_un_enlace_con_espacios_entre_angulos_conserva_los_espacios(self) -> None:
        nuevo, _ = self.del_vecino("[x](<../../../ChatGPT/Web Tecno/INICIO.md>)")
        self.assertEqual(nuevo, "[x](<../../../Web Tecno/INICIO.md>)")

    def test_html_href_y_src(self) -> None:
        nuevo, cambios = self.del_vecino('<a href="../../../ChatGPT/Kit/README.md">k</a> <img src=\'../../../ChatGPT/Kit/README.md\'>')
        self.assertEqual(nuevo, '<a href="../../../Kit/README.md">k</a> <img src=\'../../../Kit/README.md\'>')
        self.assertEqual(len(cambios), 2)

    def test_la_ruta_suelta_en_un_texto_se_reescribe_y_el_punto_final_de_la_frase_no_se_pierde(self) -> None:
        nuevo, _ = self.del_vecino("Mira ../../../ChatGPT/Kit/README.md.")
        self.assertEqual(nuevo, "Mira ../../../Kit/README.md.")

    def test_la_ruta_suelta_no_se_toca_donde_no_se_pide(self) -> None:
        texto = 'ruta = "../../../ChatGPT/Kit/README.md"\n'
        self.assertEqual(self.del_vecino(texto, sueltas=False), (texto, []))

    def test_barras_invertidas_se_conservan(self) -> None:
        nuevo, _ = self.del_vecino("ver ..\\..\\..\\ChatGPT\\Kit\\README.md ahora")
        self.assertEqual(nuevo, "ver ..\\..\\..\\Kit\\README.md ahora")

    def test_la_barra_final_y_la_consulta_se_conservan(self) -> None:
        nuevo, _ = self.del_vecino("[d](../../../ChatGPT/Web%20Tecno/docs/?v=2)")
        self.assertEqual(nuevo, "[d](../../../Web%20Tecno/docs/?v=2)")

    def test_lo_que_no_es_una_ruta_relativa_no_se_toca(self) -> None:
        texto = ("[web](https://ejemplo.cl/ChatGPT/x) [ancla](#parte) [abs](C:/Users/x/ChatGPT/y) [raiz](/ChatGPT/z) "
                 "[var](${DIR}/ChatGPT) [mail](mailto:a@b.cl)")
        self.assertEqual(self.del_vecino(texto), (texto, []))

    def test_un_destino_que_no_existe_ni_antes_ni_despues_no_se_inventa(self) -> None:
        texto = "[ejemplo](../../../ChatGPT/Inexistente/README.md)"
        self.assertEqual(self.del_vecino(texto), (texto, []))

    def test_lo_que_apunta_a_algo_que_no_se_movio_queda_igual(self) -> None:
        texto = "[v](../../README.md) [mismo](./X.md)"
        (self.entrada.parent / "X.md").write_text("x", encoding="utf-8")
        self.assertEqual(self.del_vecino(texto), (texto, []))

    def test_es_idempotente(self) -> None:
        for hijo in list(self.contenedora.iterdir()):
            shutil.move(str(hijo), str(self.raiz / hijo.name))
        self.contenedora.rmdir()
        una, _ = self.del_vecino("[a](../../../ChatGPT/Kit/README.md)")
        dos, cambios = self.del_vecino(una)
        self.assertEqual(una, dos)
        self.assertEqual(cambios, [])


class PruebasUnArchivoQueSeMueve(Base):
    def test_el_enlace_hacia_afuera_se_recalcula_porque_la_profundidad_cambia(self) -> None:
        # Antes: ChatGPT/Web Tecno/docs/nota.md -> ../../../Vecino/README.md (tres niveles hasta Proyectos IA).
        archivo_antes = self.contenedora / "Web Tecno" / "docs" / "nota.md"
        archivo_despues = self.raiz / "Web Tecno" / "docs" / "nota.md"
        nuevo, cambios = er.reescribir("[v](../../../Vecino/README.md)", archivo_antes, archivo_despues, self.pares, True)
        self.assertEqual(nuevo, "[v](../../Vecino/README.md)")
        self.assertEqual(len(cambios), 1)

    def test_el_enlace_entre_dos_archivos_que_se_mueven_juntos_no_cambia(self) -> None:
        archivo_antes = self.contenedora / "Web Tecno" / "docs" / "nota.md"
        archivo_despues = self.raiz / "Web Tecno" / "docs" / "nota.md"
        texto = "[i](../INICIO.md) [k](../../Kit/README.md)"
        self.assertEqual(er.reescribir(texto, archivo_antes, archivo_despues, self.pares, True), (texto, []))

    def test_ubicaciones_desde_la_copia_recupera_donde_estaba_el_archivo(self) -> None:
        en_la_copia = self.raiz / "Web Tecno" / "docs" / "nota.md"
        antes, despues = er.ubicaciones(en_la_copia, "despues", self.pares)
        self.assertEqual((antes, despues), (self.contenedora / "Web Tecno" / "docs" / "nota.md", en_la_copia))
        self.assertEqual(er.ubicaciones(self.entrada, "fija", self.pares), (self.entrada, self.entrada))

    def test_se_reconoce_lo_roto_por_la_mudanza_aunque_el_original_ya_no_exista(self) -> None:
        for hijo in list(self.contenedora.iterdir()):
            shutil.move(str(hijo), str(self.raiz / hijo.name))
        self.contenedora.rmdir()
        rotas = er.rotas_por_la_mudanza("linea\n[a](../../../ChatGPT/Kit/README.md)\n[b](../../../Kit/README.md)", self.entrada, self.entrada, self.pares, True)
        self.assertEqual(rotas, [(2, "../../../ChatGPT/Kit/README.md")])


if __name__ == "__main__":
    unittest.main()
