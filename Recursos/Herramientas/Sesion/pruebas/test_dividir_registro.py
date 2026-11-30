"""Pruebas de la división de registros con carpetas temporales sintéticas."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dividir_registro as dr  # noqa: E402

PREAMBULO = "# Registro de prueba\n\nLo que fue vigente. [Memoria](MEMORIA.md) y [guía](Guias/guia.md).\n\n"


def entrada(n: int, extra: str = "") -> str:
    return f"## MK-{n:03d} — Título número {n}\n\n" + ("palabra " * 120).strip() + f" fin {n}.\n\n{extra}"


def registro(cantidad: int = 6, extra: dict[int, str] | None = None) -> str:
    extra = extra or {}
    # el más reciente primero
    return PREAMBULO + "".join(entrada(n, extra.get(n, "")) for n in range(cantidad, 0, -1))


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        self.archivo = self.raiz / "REG.md"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def escribir(self, texto: str) -> None:
        self.archivo.write_bytes(texto.encode("utf-8"))

    def dividir(self, orden: str = "reciente-primero", **kw) -> list[str]:
        opciones = dict(carpeta_nombre=None, nivel=2, tramo_kb=1, simular=False, forzar=True, ajustar=False,
                        raiz=self.raiz, excluir=None)
        opciones.update(kw)
        return dr.dividir(self.archivo, orden, **opciones)

    def tramos(self) -> dict[str, str]:
        return {p.name: p.read_text(encoding="utf-8") for p in sorted((self.raiz / "REG_tramos").glob("*.md"))}


class PruebasDivision(Base):
    def test_enlaces_con_angulos_espacios_y_ancla_se_conservan_al_dividir(self) -> None:
        self.escribir(registro(extra={2: '[plan](<02 Diseño/Plan.md#sec>)\n'}))
        origen = self.raiz / 'Ver registro.md'
        origen.write_text('[caso](<REG.md#mk-002--título-número-2>)', encoding='utf-8')
        self.dividir(ajustar=True)
        textos = '\n'.join(self.tramos().values())
        self.assertIn('[plan](<../02 Diseño/Plan.md#sec>)', textos)
        entrante = origen.read_text(encoding='utf-8')
        self.assertIn('(<REG_tramos/', entrante)
        self.assertIn('#mk-002--título-número-2>)', entrante)

    def test_cada_entrada_queda_una_sola_vez_con_el_mismo_texto(self) -> None:
        original = registro()
        self.escribir(original)
        self.dividir()
        tramos = "\n".join(self.tramos().values())
        for n in range(1, 7):
            self.assertEqual(tramos.count(entrada(n).rstrip()), 1, n)
        self.assertGreater(len(self.tramos()), 1)

    def test_el_original_queda_como_indice_con_una_linea_por_entrada(self) -> None:
        self.escribir(registro())
        self.dividir()
        indice = self.archivo.read_text(encoding="utf-8")
        self.assertTrue(indice.startswith("# Registro de prueba"))
        for n in range(1, 7):
            self.assertIn(f"- MK-{n:03d} — Título número {n}", indice)
        self.assertNotIn("palabra palabra", indice)
        for nombre in self.tramos():
            self.assertIn(f"(REG_tramos/{nombre})", indice)

    def test_nombres_con_el_orden_reciente_primero(self) -> None:
        self.escribir(registro())
        self.dividir()
        nombres = sorted(self.tramos())
        recientes = [n for n in nombres if n.endswith("_y_siguientes.md")]
        self.assertEqual(len(recientes), 1)
        # el tramo más reciente contiene la entrada más nueva y se nombra por su primera entrada cronológica
        contenido = self.tramos()[recientes[0]]
        self.assertIn("MK-006", contenido)
        primera = min(int(x) for x in __import__("re").findall(r"## MK-(\d{3})", contenido))
        self.assertEqual(recientes[0], f"MK-{primera:03d}_y_siguientes.md")

    def test_nombres_con_el_orden_antiguo_primero(self) -> None:
        self.escribir(PREAMBULO + "".join(entrada(n) for n in range(1, 7)))
        self.dividir("antiguo-primero", tramo_kb=2)
        nombres = sorted(self.tramos())
        self.assertEqual(nombres, ["MK-001_a_MK-002.md", "MK-003_a_MK-004.md", "MK-005_y_siguientes.md"])
        self.assertTrue(any(n.endswith("_y_siguientes.md") for n in nombres))
        self.assertIn("MK-006", self.tramos()[[n for n in nombres if n.endswith("_y_siguientes.md")][0]])

    def test_los_enlaces_relativos_suman_un_nivel_y_los_de_ancla_cambian_de_tramo(self) -> None:
        extra = {6: "Ver [guía](Guias/guia.md) y [la 1](#mk-001--título-número-1) y [esta](#mk-006--título-número-6).\n\n"}
        self.escribir(registro(extra=extra))
        self.dividir()
        tramo_de_6 = next(t for t in self.tramos().values() if "## MK-006" in t)
        self.assertIn("[guía](../Guias/guia.md)", tramo_de_6)
        self.assertIn("(#mk-006--título-número-6)", tramo_de_6)  # mismo tramo: se queda como ancla
        self.assertRegex(tramo_de_6, r"\[la 1\]\(MK-001[^)]*\.md#mk-001--título-número-1\)")  # otro tramo

    def test_los_enlaces_en_bloques_de_codigo_no_se_tocan(self) -> None:
        extra = {6: "```\n[guía](Guias/guia.md)\n```\n\n"}
        self.escribir(registro(extra=extra))
        self.dividir()
        tramo_de_6 = next(t for t in self.tramos().values() if "## MK-006" in t)
        self.assertIn("```\n[guía](Guias/guia.md)\n```", tramo_de_6)

    def test_un_encabezado_dentro_de_un_bloque_de_codigo_no_abre_una_entrada(self) -> None:
        self.escribir(registro(extra={3: "```\n## No es una entrada\n```\n\n"}))
        self.dividir()
        self.assertNotIn("- No es una entrada", self.archivo.read_text(encoding="utf-8"))
        self.assertIn("## No es una entrada", "\n".join(self.tramos().values()))

    def test_conserva_los_saltos_de_linea_crlf(self) -> None:
        self.escribir(registro().replace("\n", "\r\n"))
        self.dividir()
        for ruta in [self.archivo, *(self.raiz / "REG_tramos").glob("*.md")]:
            crudo = ruta.read_bytes()
            self.assertEqual(crudo.count(b"\n"), crudo.count(b"\r\n"), ruta.name)

    def test_una_verificacion_fallida_deja_el_original_intacto_y_borra_lo_creado(self) -> None:
        original = registro()
        self.escribir(original)
        with mock.patch.object(dr, "verificar_lectura", return_value=["algo no coincide"]):
            with self.assertRaises(dr.ErrorDeUso):
                self.dividir()
        self.assertEqual(self.archivo.read_text(encoding="utf-8"), original)
        self.assertFalse((self.raiz / "REG_tramos").exists())

    def test_la_verificacion_detecta_un_tramo_alterado(self) -> None:
        self.escribir(registro())
        real = dr.verificar_lectura

        def alterando(grupos, nombres, destino, prefijo, anclas, salto):
            primero = destino / nombres[0]
            primero.write_text(primero.read_text(encoding="utf-8").replace("palabra", "PALABRA", 1), encoding="utf-8")
            return real(grupos, nombres, destino, prefijo, anclas, salto)

        with mock.patch.object(dr, "verificar_lectura", side_effect=alterando):
            with self.assertRaises(dr.ErrorDeUso):
                self.dividir()
        self.assertFalse((self.raiz / "REG_tramos").exists())

    def test_encabezados_repetidos_conservan_su_ancla_en_su_tramo(self) -> None:
        extra = {n: "### Detalle\n\nTexto.\n\n" for n in range(1, 7)}
        extra[6] += "Ver [detalle de la 2](#detalle-4) y [el de la 6](#detalle).\n\n"
        self.escribir(registro(extra=extra))
        self.dividir()
        indice = "\n".join(self.tramos().values())
        self.assertRegex(indice, r"\[detalle de la 2\]\(MK-[^)]*\.md#detalle(-\d+)?\)")


class PruebasLimites(Base):
    def test_rechaza_un_archivo_chico_sin_forzar(self) -> None:
        self.escribir(registro())
        with self.assertRaises(dr.ErrorDeUso):
            self.dividir(forzar=False)

    def test_rechaza_una_carpeta_con_contenido_y_acepta_una_vacia(self) -> None:
        self.escribir(registro())
        (self.raiz / "REG_tramos").mkdir()
        (self.raiz / "REG_tramos" / "x.md").write_text("x", encoding="utf-8")
        with self.assertRaises(dr.ErrorDeUso):
            self.dividir()
        (self.raiz / "REG_tramos" / "x.md").unlink()
        self.dividir()

    def test_rechaza_bom_y_archivo_sin_entradas(self) -> None:
        self.archivo.write_bytes(b"\xef\xbb\xbf" + registro().encode("utf-8"))
        with self.assertRaises(dr.ErrorDeUso):
            self.dividir()
        self.escribir("# Solo título\n\nTexto sin entradas.\n")
        with self.assertRaises(dr.ErrorDeUso):
            self.dividir()

    def test_simular_no_escribe_nada(self) -> None:
        original = registro()
        self.escribir(original)
        informe = self.dividir(simular=True)
        self.assertIn("Simulado", informe[0])
        self.assertEqual(self.archivo.read_text(encoding="utf-8"), original)
        self.assertFalse((self.raiz / "REG_tramos").exists())

    def test_identificadores_repetidos_se_rechazan(self) -> None:
        self.escribir(PREAMBULO + entrada(1) + entrada(1) + entrada(1))
        with self.assertRaises(dr.ErrorDeUso):
            self.dividir(tramo_kb=1)


class PruebasEnlacesEntrantes(Base):
    def setUp(self) -> None:
        super().setUp()
        self.escribir(registro())
        self.otro = self.raiz / "Docs" / "otro.md"
        self.otro.parent.mkdir()
        self.otro.write_text("Ver [la 2](../REG.md#mk-002--título-número-2) y [el índice](../REG.md).\n", encoding="utf-8")

    def test_sin_ajustar_solo_informa(self) -> None:
        antes = self.otro.read_text(encoding="utf-8")
        informe = "\n".join(self.dividir())
        self.assertIn("1 enlaces con ancla", informe)
        self.assertEqual(self.otro.read_text(encoding="utf-8"), antes)

    def test_ajustando_reescribe_el_enlace_al_tramo_y_deja_el_del_indice(self) -> None:
        self.dividir(ajustar=True)
        texto = self.otro.read_text(encoding="utf-8")
        self.assertRegex(texto, r"\[la 2\]\(\.\./REG_tramos/MK-[^)]*\.md#mk-002--título-número-2\)")
        self.assertIn("[el índice](../REG.md)", texto)
        destino = texto.split("](")[1].split("#")[0]
        self.assertTrue((self.otro.parent / destino).exists())

    def test_un_documento_excluido_no_se_reescribe(self) -> None:
        antes = self.otro.read_text(encoding="utf-8")
        self.dividir(ajustar=True, excluir={self.otro.resolve()})
        self.assertEqual(self.otro.read_text(encoding="utf-8"), antes)


if __name__ == "__main__":
    unittest.main()
