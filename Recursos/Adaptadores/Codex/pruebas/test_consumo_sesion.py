"""Identidad, acumulados y vigencia de los avisos de cuota."""
import json
import io
from contextlib import redirect_stdout
from unittest.mock import patch
from pathlib import Path
import sys
import tempfile
import subprocess
import unittest
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import consumo_sesion as cs  # noqa: E402


class Consumo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)
        self.registro = self.raiz / "sesion.jsonl"
        self.ahora = datetime(2026, 11, 13, tzinfo=timezone.utc)
        self.meta = {"type": "session_meta", "payload": {"id": "actual", "cwd": str(self.raiz), "source": "vscode"}}
        self.uso = {"timestamp": self.ahora.isoformat(), "type": "event_msg", "payload": {
            "type": "token_count", "info": {"total_token_usage": {
                "input_tokens": 100, "cached_input_tokens": 80, "output_tokens": 20, "reasoning_output_tokens": 10}},
            "rate_limits": {"primary": {"used_percent": 90, "window_minutes": 300,
                                        "resets_at": self.ahora.timestamp() + 3600}}}}

    def ejecutar(self, eventos=None, sesion="actual", ahora=None):
        self.registro.write_text("\n".join(json.dumps(e) for e in (eventos or [self.meta, self.uso])), encoding="utf-8")
        return cs.leer(self.registro, sesion, self.raiz, ahora or self.ahora)

    def test_acumulados_repetidos_no_se_suman(self):
        resultado = self.ejecutar([self.meta, self.uso, self.uso])
        self.assertEqual(resultado["total_hilo"]["input_tokens"], 100)
        self.assertEqual(resultado["total_hilo"]["output_tokens"], 20)
        self.assertEqual(resultado["avisos"][0]["umbral"], 90)

    def test_aviso_se_reserva_una_vez_y_reinicio_habilita_otro(self):
        datos = self.ejecutar()
        carpeta = self.raiz / "avisos"
        self.assertEqual(len(cs.avisos_nuevos(datos, carpeta)), 1)
        self.assertEqual(cs.avisos_nuevos(datos, carpeta), [])
        datos["avisos"][0]["reinicio"] += 300
        self.assertEqual(len(cs.avisos_nuevos(datos, carpeta)), 1)

    def test_sesion_ajena(self):
        with self.assertRaises(ValueError):
            self.ejecutar(sesion="otra")

    def test_sin_avisos_no_intenta_crear_carpeta(self):
        datos = self.ejecutar()
        datos["avisos"] = []
        with patch.object(Path, "mkdir", side_effect=PermissionError("denegado")):
            self.assertEqual(cs.avisos_nuevos(datos, self.raiz / "avisos"), [])

    def test_reserva_denegada_conserva_contadores_y_aviso(self):
        self.ejecutar()
        salida = io.StringIO()
        with patch.object(sys, "argv", ["consumo_sesion.py", str(self.registro), "--sesion", "actual",
                                      "--proyecto", str(self.raiz), "--avisos-dir", str(self.raiz / "avisos")]), \
                patch.object(cs, "leer", return_value=self.ejecutar()), \
                patch.object(Path, "mkdir", side_effect=PermissionError("denegado")), redirect_stdout(salida):
            self.assertEqual(cs.main(), 0)
        datos = json.loads(salida.getvalue())
        self.assertEqual(datos["estado"], "DATOS")
        self.assertEqual(datos["total_hilo"]["input_tokens"], 100)
        self.assertEqual(datos["avisos"][0]["umbral"], 90)
        self.assertEqual(datos["estado_avisos"], "SIN_RESERVA")
        self.assertIn("denegado", datos["motivo_avisos"])

    def test_fork(self):
        self.meta["payload"]["forked_from_id"] = "padre"
        with self.assertRaises(ValueError):
            self.ejecutar()

    def test_guardian(self):
        self.meta["payload"]["source"] = {"subagent": {"other": "guardian"}}
        with self.assertRaises(ValueError):
            self.ejecutar()

    def test_cuota_vencida(self):
        resultado = self.ejecutar(ahora=datetime(2026, 11, 13, 0, 6, tzinfo=timezone.utc))
        self.assertFalse(resultado["cuota_vigente"])
        self.assertEqual(resultado["avisos"], [])

    def test_sin_cuota(self):
        self.uso["payload"].pop("rate_limits")
        self.assertEqual(self.ejecutar()["avisos"], [])

    def test_cache_inconsistente(self):
        self.uso["payload"]["info"]["total_token_usage"]["cached_input_tokens"] = 101
        with self.assertRaises(ValueError):
            self.ejecutar()

    def test_sin_identidad(self):
        with self.assertRaises(ValueError):
            self.ejecutar([self.uso])





class TandaDos(unittest.TestCase):
    setUp = Consumo.setUp
    ejecutar = Consumo.ejecutar

    def test_cli_aislado_encuentra_validacion_compartida(self):
        self.ejecutar()
        resultado = subprocess.run([sys.executable, "-I", str(Path(cs.__file__)), str(self.registro),
                                   "--sesion", "actual", "--proyecto", str(self.raiz)],
                                  capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(json.loads(resultado.stdout)["estado"], "DATOS")
    def test_linea_final_incompleta_y_corrupcion_interior(self):
        self.ejecutar()
        with self.registro.open("a", encoding="utf-8") as f:
            f.write('\n\n{"payload":')
        self.assertEqual(cs.leer(self.registro, "actual", self.raiz, self.ahora)["total_hilo"]["input_tokens"], 100)
        self.registro.write_text('{roto}\n' + json.dumps(self.meta), encoding="utf-8")
        with self.assertRaises(ValueError):
            cs.leer(self.registro, "actual", self.raiz, self.ahora)

    def test_prefijos_sin_rutas(self):
        p = self.raiz / "rollout-thr_abc.jsonl"
        p.touch()
        self.assertEqual(cs.localizar("thr_abc", self.raiz), p)
        for valor in ("../abc", "a/b", "a\\b", "..", ""):
            with self.assertRaises(ValueError):
                cs.localizar(valor, self.raiz)


if __name__ == "__main__":
    unittest.main()
