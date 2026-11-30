"""Pruebas de la revisión de redacción con textos sintéticos."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import revision_redaccion as rr  # noqa: E402


def tipos(texto: str, **opciones) -> list[str]:
    return [h.tipo for h in rr.revisar(texto, **opciones)]


class PruebasRevision(unittest.TestCase):
    def test_texto_limpio_no_da_hallazgos(self) -> None:
        texto = "# Informe\n\nEl sistema quedó limpio. Se revisaron los archivos y la base de datos.\n"
        self.assertEqual(rr.revisar(texto), [])

    def test_palabra_repetida_en_la_misma_oracion(self) -> None:
        h = rr.revisar("Revisamos el servidor y después el servidor quedó en orden.\n")
        self.assertEqual([x.tipo for x in h], ["palabra repetida"])
        self.assertIn("servidor", h[0].detalle)

    def test_repeticion_ignora_tildes_y_mayusculas(self) -> None:
        self.assertIn("palabra repetida", tipos("Sesión larga. La Sesion terminó y la sesión siguiente empezó.\n"))

    def test_palabras_comunes_no_cuentan(self) -> None:
        self.assertEqual(tipos("Esto es para el equipo y para la gerencia, para que decidan.\n"), [])

    def test_repeticion_en_oraciones_distintas_no_cuenta(self) -> None:
        self.assertEqual(tipos("El respaldo quedó listo. El respaldo se comprobó.\n"), [])

    def test_oracion_larga(self) -> None:
        larga = " ".join(f"palabra{i}" for i in range(35)) + ".\n"
        self.assertIn("oración larga", tipos(larga))
        self.assertNotIn("oración larga", tipos(larga, max_palabras=40))

    def test_oracion_repetida_en_el_documento(self) -> None:
        texto = "## Uno\n\nSe cambiaron todas las claves del panel de control.\n\n## Dos\n\nSe cambiaron todas las claves del panel de control.\n"
        h = rr.revisar(texto)
        self.assertEqual([x.tipo for x in h], ["oración repetida"])
        self.assertEqual(h[0].linea, 7)

    def test_resumen_que_copia_el_cuerpo(self) -> None:
        texto = ("# Resumen ejecutivo\n\nEl sitio quedó limpio y con las claves renovadas en todos los servicios.\n\n"
                 "## Lo hecho\n\nTras la limpieza, el sitio quedó limpio y con las claves renovadas en todos los servicios del proveedor.\n")
        self.assertIn("resumen copiado", tipos(texto))

    def test_resumen_con_palabras_propias_no_es_copia(self) -> None:
        texto = ("# Resumen\n\nLa intrusión está resuelta y quedan dos tareas menores.\n\n"
                 "## Detalle\n\nSe eliminaron los archivos ajenos y se renovaron las credenciales.\n")
        self.assertNotIn("resumen copiado", tipos(texto))

    def test_codigo_y_tablas_se_omiten(self) -> None:
        texto = "```\nservidor servidor servidor\n```\n\n| servidor | servidor |\n|---|---|\n"
        self.assertEqual(rr.revisar(texto), [])

    def test_elementos_de_lista_son_oraciones_aparte(self) -> None:
        self.assertEqual(tipos("- Copiar los registros\n- Copiar la base\n"), [])

    def test_cabecera_yaml_se_omite(self) -> None:
        texto = "---\nname: informe informe\ndescription: informe del informe\n---\n\nEl informe está listo.\n"
        h = rr.revisar(texto)
        self.assertEqual(h, [])

    def test_main_devuelve_1_con_hallazgos_y_0_sin_ellos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            malo = Path(tmp) / "malo.md"
            malo.write_text("El informe del informe.\n", encoding="utf-8")
            bueno = Path(tmp) / "bueno.md"
            bueno.write_text("El informe está listo.\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(rr.main([str(malo)]), 1)
                self.assertEqual(rr.main([str(bueno)]), 0)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(rr.main([str(Path(tmp) / "no_existe.md")]), 2)


if __name__ == "__main__":
    unittest.main()
