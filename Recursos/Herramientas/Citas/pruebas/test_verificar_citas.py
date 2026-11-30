"""Pruebas de la verificación de citas con fuentes y entradas sintéticas."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import verificar_citas as vc  # noqa: E402

FUENTE = "El puerto PoE+ entrega hasta 30 W por puerto.\nLa garantía cubre   dos años\ny es “transferible” según la política — vigente."


def entrada(**cambios):
    base = {"pregunta": "¿Cuánta potencia?", "afirmacion": "Entrega 30 W", "fuente": "f.txt",
            "cita": "\"entrega hasta 30 W por puerto\"", "fecha": "2026-11-08", "confianza": "alta"}
    base.update(cambios)
    return base


class Base(unittest.TestCase):
    def carpeta(self, fuente: str | bytes = FUENTE, nombre: str = "f.txt") -> Path:
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        raiz = Path(d.name)
        if fuente is not None:
            (raiz / nombre).write_bytes(fuente if isinstance(fuente, bytes) else fuente.encode("utf-8"))
        return raiz

    def estados(self, entradas, raiz):
        return [r.estado for r in vc.verificar(entradas, raiz)]


class Normalizacion(unittest.TestCase):
    def test_unifica_comillas_guiones_espacios_y_mayusculas(self):
        self.assertEqual(vc.normalizar("  “Hola”\u00a0 MUNDO — fin\n"), vc.normalizar('"hola" mundo - fin'))

    def test_las_comillas_de_cualquier_tipo_no_cuentan_ni_en_la_fuente_ni_en_la_cita(self):
        self.assertEqual(vc.normalizar("it’s “done”"), "its done")

    def test_quita_caracteres_invisibles_y_compone_tildes(self):
        self.assertEqual(vc.normalizar("garan\u00adtía"), vc.normalizar("garantía"))
        self.assertEqual(vc.normalizar("ca\u0301mara"), vc.normalizar("cámara"))

    def test_las_frases_son_las_de_entre_comillas_o_la_cita_entera(self):
        self.assertEqual(vc.frases_de('Sección 2: “uno dos” y «tres cuatro»'), ["uno dos", "tres cuatro"])
        self.assertEqual(vc.frases_de("sin comillas aquí"), ["sin comillas aquí"])
        self.assertEqual(vc.frases_de("   "), [])


class Verificacion(Base):
    def test_una_cita_que_aparece_queda_verificada(self):
        self.assertEqual(self.estados([entrada()], self.carpeta()), [vc.VERIFICADA])

    def test_aparece_aunque_cambien_espacios_saltos_mayusculas_y_comillas(self):
        raiz = self.carpeta()
        citas = [entrada(cita='"LA GARANTÍA CUBRE DOS AÑOS Y ES TRANSFERIBLE"'),
                 entrada(cita='"según la política - vigente"')]
        self.assertEqual(self.estados(citas, raiz), [vc.VERIFICADA, vc.VERIFICADA])

    def test_una_frase_que_no_esta_es_ausente_y_se_nombra(self):
        resultado = vc.verificar([entrada(cita='"entrega hasta 60 W por puerto"')], self.carpeta())[0]
        self.assertEqual(resultado.estado, vc.FRASE_AUSENTE)
        self.assertIn("60 W", resultado.detalle[0])

    def test_con_dos_frases_basta_que_una_falte(self):
        cita = '"entrega hasta 30 W" y "no existe esto en la página"'
        resultado = vc.verificar([entrada(cita=cita)], self.carpeta())[0]
        self.assertEqual(resultado.estado, vc.FRASE_AUSENTE)
        self.assertEqual(len(resultado.detalle), 1)

    def test_una_cita_sin_comillas_se_busca_entera(self):
        self.assertEqual(self.estados([entrada(cita="entrega hasta 30 W por puerto")], self.carpeta()), [vc.VERIFICADA])
        self.assertEqual(self.estados([entrada(cita="entrega hasta 31 W por puerto")], self.carpeta()), [vc.FRASE_AUSENTE])

    def test_fuente_inexistente_o_vacia_es_sin_leer(self):
        self.assertEqual(self.estados([entrada(fuente="otra.txt")], self.carpeta()), [vc.FUENTE_SIN_LEER])
        self.assertEqual(self.estados([entrada()], self.carpeta("  \n ")), [vc.FUENTE_SIN_LEER])

    def test_una_fuente_con_bytes_invalidos_se_lee_igual(self):
        raiz = self.carpeta(b"antes \xff\xfe entrega hasta 30 W por puerto despu\xc3\xa9s")
        self.assertEqual(self.estados([entrada()], raiz), [vc.VERIFICADA])

    def test_la_fuente_con_bom_se_lee(self):
        raiz = self.carpeta("\ufeffentrega hasta 30 W por puerto")
        self.assertEqual(self.estados([entrada()], raiz), [vc.VERIFICADA])

    def test_campos_faltantes_o_confianza_invalida_es_incompleta(self):
        raiz = self.carpeta()
        for cambio in ({"fecha": ""}, {"cita": "  "}, {"confianza": "segura"}):
            with self.subTest(cambio=cambio):
                self.assertEqual(self.estados([entrada(**cambio)], raiz), [vc.INCOMPLETA])
        sin_campo = entrada()
        del sin_campo["pregunta"]
        self.assertEqual(self.estados([sin_campo, "no es un objeto"], raiz), [vc.INCOMPLETA, vc.INCOMPLETA])

    def test_una_frase_corta_se_avisa_aunque_aparezca(self):
        resultado = vc.verificar([entrada(cita='"30 W"')], self.carpeta())[0]
        self.assertEqual(resultado.estado, vc.VERIFICADA)
        self.assertTrue(resultado.avisos)

    def test_la_confianza_no_distingue_mayusculas(self):
        self.assertEqual(self.estados([entrada(confianza="Alta")], self.carpeta()), [vc.VERIFICADA])


class Orden(Base):
    def ejecutar(self, *args):
        r = subprocess.run([sys.executable, "-I", str(Path(vc.__file__)), *map(str, args)], capture_output=True)
        return r.returncode, r.stdout.decode("utf-8")

    def archivo(self, raiz: Path, contenido) -> Path:
        ruta = raiz / "citas.json"
        ruta.write_text(json.dumps(contenido, ensure_ascii=False), encoding="utf-8")
        return ruta

    def test_todo_verificado_sale_con_0_y_cuenta(self):
        raiz = self.carpeta()
        codigo, salida = self.ejecutar(self.archivo(raiz, [entrada()]))
        self.assertEqual(codigo, 0)
        self.assertIn("1 de 1 entradas verificadas.", salida)

    def test_con_una_no_verificada_sale_con_1_y_dice_cual(self):
        raiz = self.carpeta()
        codigo, salida = self.ejecutar(self.archivo(raiz, {"entradas": [entrada(), entrada(cita='"inventada por la IA"')]}))
        self.assertEqual(codigo, 1)
        self.assertIn("1 de 2 entradas verificadas.", salida)
        self.assertIn("FRASE_AUSENTE", salida)
        self.assertIn("inventada por la IA", salida)

    def test_el_acento_se_imprime_en_utf8(self):
        raiz = self.carpeta()
        _, salida = self.ejecutar(self.archivo(raiz, [entrada(afirmacion="Garantía de dos años", cita='"no está aquí"')]))
        self.assertIn("Garantía de dos años", salida)

    def test_fuentes_cambia_la_carpeta_de_las_rutas(self):
        raiz = self.carpeta()
        otra = self.carpeta(nombre="f.txt")
        (raiz / "f.txt").unlink()
        codigo, _ = self.ejecutar(self.archivo(raiz, [entrada()]), "--fuentes", otra)
        self.assertEqual(codigo, 0)

    def test_un_archivo_roto_o_vacio_sale_con_2(self):
        raiz = self.carpeta()
        roto = raiz / "roto.json"
        roto.write_text("{no es json", encoding="utf-8")
        self.assertEqual(self.ejecutar(roto)[0], 2)
        self.assertEqual(self.ejecutar(self.archivo(raiz, []))[0], 2)
        self.assertEqual(self.ejecutar(raiz / "no_existe.json")[0], 2)


if __name__ == "__main__":
    unittest.main()
