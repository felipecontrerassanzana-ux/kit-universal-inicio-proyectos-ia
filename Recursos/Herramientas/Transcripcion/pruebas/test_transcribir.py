"""Pruebas de la transcripción sin motor real: el formato, la reunión de entradas y los códigos de salida."""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import motor_faster_whisper as motor  # noqa: E402
import transcribir as t  # noqa: E402


def resultado(segmentos):
    return {"archivo": "nota.opus", "sha256": "ab" * 32, "modelo": "small", "idioma": "es", "probabilidad_idioma": 0.98,
            "duracion": 3725.0, "fecha": "2026-11-12", "aviso": motor.AVISO, "segmentos": segmentos}


def seg(texto, confianza="alta", inicio=0.0, fin=2.0):
    return {"inicio": inicio, "fin": fin, "texto": texto, "confianza": confianza}


class Formato(unittest.TestCase):
    def test_hora(self):
        self.assertEqual(motor.hora(0), "00:00:00")
        self.assertEqual(motor.hora(3725.9), "01:02:05")
        self.assertEqual(motor.hora(-4), "00:00:00")

    def test_confianza_por_cada_umbral(self):
        self.assertEqual(motor.confianza(-0.3, 1.2, 0.01), "alta")
        self.assertEqual(motor.confianza(-1.5, 1.2, 0.01), "baja")
        self.assertEqual(motor.confianza(-0.3, 3.0, 0.01), "baja")
        self.assertEqual(motor.confianza(-0.3, 1.2, 0.9), "baja")

    def test_el_texto_lleva_aviso_huella_y_marca_los_tramos_dudosos(self):
        txt = motor.texto_de(resultado([seg("Hola"), seg("mmm", "baja", 2.0, 4.0)]))
        self.assertTrue(txt.startswith(motor.AVISO))
        self.assertIn("SHA-256 del original: " + "ab" * 32, txt)
        self.assertIn("Tramos de baja confianza: 1 de 2", txt)
        self.assertIn("[00:00:00 – 00:00:02] Hola\n", txt)
        self.assertIn("[00:00:02 – 00:00:04] mmm  [BAJA CONFIANZA: revisar con el audio]", txt)

    def test_sin_voz_lo_dice(self):
        self.assertIn("(sin voz detectada)", motor.texto_de(resultado([])))

    def test_no_pisa_una_transcripcion_anterior(self):
        with tempfile.TemporaryDirectory() as d:
            carpeta = Path(d)
            (carpeta / "nota.txt").write_text("x", encoding="utf-8")
            (carpeta / "nota-2.txt").write_text("x", encoding="utf-8")
            self.assertEqual(motor.nombre_libre(carpeta, "nota", ".txt").name, "nota-3.txt")
            self.assertEqual(motor.nombre_libre(carpeta, "otra", ".txt").name, "otra.txt")

    def test_un_json_previo_tambien_reserva_el_nombre_del_par(self):
        with tempfile.TemporaryDirectory() as d:
            carpeta = Path(d)
            original = carpeta / "nota.json"
            original.write_text("evidencia", encoding="utf-8")
            self.assertEqual(motor.nombre_libre(carpeta, "nota", ".txt").name, "nota-2.txt")
            self.assertEqual(original.read_text(encoding="utf-8"), "evidencia")

    def test_dispositivo_cpu_usa_enteros_de_8_bits(self):
        self.assertEqual(motor.dispositivo_y_tipo("cpu"), ("cpu", "int8"))
        self.assertEqual(motor.dispositivo_y_tipo("cuda"), ("cuda", "float16"))

    def test_la_huella_es_la_del_contenido(self):
        with tempfile.TemporaryDirectory() as d:
            ruta = Path(d) / "a.opus"
            ruta.write_bytes(b"abc")
            self.assertEqual(motor.huella(ruta), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")

    def test_el_json_se_puede_serializar_con_tildes(self):
        texto = json.dumps(resultado([seg("mañana")]), ensure_ascii=False)
        self.assertIn("mañana", texto)


class Entradas(unittest.TestCase):
    def arbol(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        raiz = Path(d.name)
        (raiz / "sub").mkdir()
        for nombre in ("b.opus", "a.OGG", "nota.txt", "sub/c.mp3"):
            (raiz / nombre).write_bytes(b"x")
        return raiz

    def test_una_carpeta_aporta_solo_audio_y_video_ordenado(self):
        raiz = self.arbol()
        archivos, avisos = t.reunir_entradas([str(raiz)], recursivo=False)
        self.assertEqual([a.name for a in archivos], ["a.OGG", "b.opus"])
        self.assertEqual(avisos, [])

    def test_recursivo_entra_en_las_subcarpetas(self):
        raiz = self.arbol()
        archivos, _ = t.reunir_entradas([str(raiz)], recursivo=True)
        self.assertEqual(sorted(a.name for a in archivos), ["a.OGG", "b.opus", "c.mp3"])

    def test_un_archivo_raro_se_intenta_pero_se_avisa(self):
        raiz = self.arbol()
        archivos, avisos = t.reunir_entradas([str(raiz / "nota.txt")], recursivo=False)
        self.assertEqual(len(archivos), 1)
        self.assertIn("extensión poco habitual", avisos[0])

    def test_lo_que_no_existe_se_avisa(self):
        archivos, avisos = t.reunir_entradas(["no-existe.opus"], recursivo=False)
        self.assertEqual(archivos, [])
        self.assertIn("no existe", avisos[0])


class Ordenes(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.raiz = Path(d.name)
        parche = mock.patch.dict(os.environ, {"KIT_TRANSCRIPCION_DIR": str(self.raiz / "entorno")})
        parche.start()
        self.addCleanup(parche.stop)

    def salida(self, funcion, *args, **kw):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            codigo = funcion(*args, **kw)
        return codigo, buffer.getvalue()

    def test_la_carpeta_del_entorno_se_puede_cambiar(self):
        self.assertEqual(t.carpeta_del_entorno(), self.raiz / "entorno")
        self.assertEqual(t.python_del_entorno().parent.parent.name, "venv")

    def test_estado_sin_entorno_dice_como_instalar(self):
        codigo, texto = self.salida(t.cmd_estado)
        self.assertEqual(codigo, 1)
        self.assertIn("TRANSCRIPCION: FALTA", texto)
        self.assertIn("instalar", texto)

    def test_estado_con_motor_dice_version(self):
        with mock.patch.object(t, "version_del_motor", return_value="1.2.1"):
            codigo, texto = self.salida(t.cmd_estado)
        self.assertEqual(codigo, 0)
        self.assertIn("TRANSCRIPCION: LISTO (faster-whisper 1.2.1", texto)

    def test_simular_no_escribe_ni_ejecuta(self):
        llamadas = []
        codigo, texto = self.salida(t.cmd_instalar, sys.executable, True, llamadas.append)
        self.assertEqual(codigo, 0)
        self.assertEqual(llamadas, [])
        self.assertFalse((self.raiz / "entorno").exists())
        self.assertIn("SIMULADO", texto)

    def test_instalar_que_falla_lo_dice_y_no_deja_creer_que_sirve(self):
        codigo, texto = self.salida(t.cmd_instalar, sys.executable, False, lambda orden: 1)
        self.assertEqual(codigo, 1)
        self.assertIn("FALLO", texto)

    def test_instalar_con_el_motor_ya_puesto_no_repite(self):
        llamadas = []
        with mock.patch.object(t, "version_del_motor", return_value="1.2.1"):
            codigo, texto = self.salida(t.cmd_instalar, sys.executable, False, llamadas.append)
        self.assertEqual((codigo, llamadas), (0, []))
        self.assertIn("YA_INSTALADO", texto)

    def test_transcribir_sin_motor_sale_con_3_sin_ejecutar(self):
        llamadas = []
        codigo, texto = self.salida(t.cmd_transcribir, ["a.opus"], "s", "", "small", "auto", False, llamadas.append)
        self.assertEqual((codigo, llamadas), (3, []))
        self.assertIn("NO_INSTALADO", texto)

    def test_transcribir_sin_archivos_sale_con_2(self):
        with mock.patch.object(t, "version_del_motor", return_value="1.2.1"):
            codigo, texto = self.salida(t.cmd_transcribir, ["no-existe.opus"], "s", "", "small", "auto", False, lambda o: 0)
        self.assertEqual(codigo, 2)
        self.assertIn("SIN_ARCHIVOS", texto)

    def test_transcribir_arma_la_orden_del_motor_con_el_entorno_propio(self):
        audio = self.raiz / "nota.opus"
        audio.write_bytes(b"x")
        ordenes = []
        with mock.patch.object(t, "version_del_motor", return_value="1.2.1"):
            codigo, _ = self.salida(t.cmd_transcribir, [str(audio)], "salida", "es", "tiny", "cpu", False,
                                    lambda o: ordenes.append(o) or 0)
        self.assertEqual(codigo, 0)
        orden = ordenes[0]
        self.assertEqual(orden[0], str(t.python_del_entorno()))
        self.assertTrue(orden[1].endswith("motor_faster_whisper.py"))
        self.assertIn(str(audio), orden)
        self.assertEqual(orden[orden.index("--modelo") + 1], "tiny")
        self.assertEqual(orden[orden.index("--idioma") + 1], "es")
        self.assertEqual(orden[orden.index("--modelos") + 1], str(self.raiz / "entorno" / "modelos"))

    def test_una_entrada_que_no_existe_no_detiene_a_las_demas_pero_sale_con_1(self):
        audio = self.raiz / "nota.opus"
        audio.write_bytes(b"x")
        ordenes = []
        with mock.patch.object(t, "version_del_motor", return_value="1.2.1"):
            codigo, texto = self.salida(t.cmd_transcribir, [str(audio), str(self.raiz / "falta.ogg")], "s", "", "small", "auto",
                                        False, lambda o: ordenes.append(o) or 0)
        self.assertEqual(codigo, 1)
        self.assertIn("AVISO: no existe", texto)
        self.assertIn(str(audio), ordenes[0])
        self.assertNotIn(str(self.raiz / "falta.ogg"), ordenes[0])


class FlujoMotor(unittest.TestCase):
    def test_archivo_malo_no_detiene_los_demas_y_los_originales_quedan_intactos(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d)
            malo, bueno = raiz / "malo.opus", raiz / "bueno.opus"
            malo.write_bytes(b"malo")
            bueno.write_bytes(b"bueno")
            salida = raiz / "salida"
            salida.mkdir()
            (salida / "bueno.json").write_text("anterior", encoding="utf-8")
            def transcribir(modelo, nombre, ruta, idioma):
                if ruta == malo:
                    raise ValueError("formato inválido")
                return resultado([seg("prueba")])
            falso = SimpleNamespace(WhisperModel=lambda *args, **kw: object())
            with mock.patch.dict(sys.modules, {"faster_whisper": falso}), mock.patch.object(motor, "transcribir_archivo", transcribir):
                with redirect_stdout(io.StringIO()):
                    codigo = motor.main([str(malo), str(bueno), "--salida", str(salida), "--modelos", str(raiz / "modelos"), "--dispositivo", "cpu"])
            self.assertEqual(codigo, 1)
            self.assertEqual(malo.read_bytes(), b"malo")
            self.assertEqual(bueno.read_bytes(), b"bueno")
            self.assertEqual((salida / "bueno.json").read_text(encoding="utf-8"), "anterior")
            self.assertTrue((salida / "bueno-2.txt").is_file())
            self.assertEqual(json.loads((salida / "bueno-2.json").read_text(encoding="utf-8"))["segmentos"][0]["texto"], "prueba")


class Versiones(unittest.TestCase):
    def test_av_queda_por_debajo_de_la_19(self):
        """Con `av` 19 faster-whisper falla con TypeError (`metadata_errors`); si alguien suelta el tope, que lo vea."""
        self.assertIn("av>=11,<19", t.PAQUETES)

    def test_el_motor_no_importa_faster_whisper_al_cargarse(self):
        self.assertNotIn("faster_whisper", sys.modules)


if __name__ == "__main__":
    unittest.main()
