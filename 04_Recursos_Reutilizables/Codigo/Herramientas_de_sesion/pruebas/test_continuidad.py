"""Regresiones RK-184: no acreditar una sesión con evidencia de otra."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sesion  # noqa: E402
import cobertura  # noqa: E402
import entorno  # noqa: E402


class Continuidad(unittest.TestCase):
    def test_retomar_propaga_sin_red_y_conserva_el_valor_predeterminado(self):
        with tempfile.TemporaryDirectory() as tmp:
            for opciones, esperado in (([], False), (["--sin-red"], True)):
                with patch.object(sesion.estado_proyecto, "informe_retomar", return_value=[]), \
                        patch.object(sesion.estado_kit, "informe", return_value=[]) as informe, \
                        patch.object(sesion.entorno, "informe", return_value=[]), \
                        patch.object(sesion, "declarados_en_la_memoria", return_value=[]), \
                        patch.object(sesion.indices, "lineas_para_sesion", return_value=[]), \
                        redirect_stdout(io.StringIO()):
                    self.assertEqual(sesion.main(["retomar", "--proyecto", tmp, *opciones]), 0)
                informe.assert_called_once_with(sin_red=esperado)

    def test_codex_no_usa_registro_de_claude_aunque_se_indique(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            registro = raiz / "claude.jsonl"
            registro.write_text(json.dumps({"cwd": str(raiz)}), encoding="utf-8")
            with patch.object(sesion.subprocess, "run") as correr:
                self.assertIsNone(sesion.registro_actual(raiz, "codex", registro))
                correr.assert_not_called()
            self.assertEqual(sesion.consumo_de_la_sesion(raiz, "codex", registro)[0], "CONSUMO: SIN_DATOS")
            with redirect_stdout(io.StringIO()) as salida:
                codigo = sesion.main(["cobertura", "retomar", "--proyecto", tmp,
                                      "--aplicacion", "codex", "--sesion", str(registro)])
            self.assertEqual(codigo, 3)
            self.assertIn("SIN_REGISTRO", salida.getvalue())

    def test_dos_sesiones_en_una_carpeta_no_se_eligen_por_fecha(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp) / "proyecto"
            registros = Path(tmp) / "registros"
            clave = cobertura.re.sub(r"[^A-Za-z0-9]", "-", str(raiz)).lower()
            carpeta = registros / clave
            carpeta.mkdir(parents=True)
            for nombre in ("una", "otra"):
                (carpeta / (nombre + ".jsonl")).write_text("{}", encoding="utf-8")
            self.assertIsNone(cobertura.ubicar_registro(raiz, registros))
            self.assertEqual(cobertura.ubicar_registro(raiz, registros, "una"), carpeta / "una.jsonl")

    def test_registro_sin_carpeta_o_de_otro_proyecto_se_rechaza(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            registro = raiz / "sesion.jsonl"
            for evento in ({}, {"cwd": str(raiz / "otro")}):
                registro.write_text(json.dumps(evento), encoding="utf-8")
                self.assertIsNone(sesion.registro_actual(raiz, "claude-code", registro))

    def test_registro_sin_acceso_no_impide_el_cierre_documental(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            registro = raiz / "sesion.jsonl"
            registro.write_text("{}", encoding="utf-8")
            with patch.object(cobertura, "eventos_de", side_effect=PermissionError("denegado")):
                self.assertIsNone(sesion.registro_actual(raiz, "claude-code", registro))
                self.assertEqual(sesion.consumo_de_la_sesion(raiz, "claude-code", registro)[0], "CONSUMO: SIN_DATOS")

    def test_codex_actual_prevalece_sobre_declaracion_claude(self):
        with patch.dict(os.environ, {"CODEX_THREAD_ID": "actual"}):
            self.assertEqual(sesion.aplicacion_actual("claude-code"), "codex")

    def test_fetch_denegado_no_recomienda_iniciar_sesion(self):
        import estado_kit
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / ".git").mkdir()
            (raiz / "README.md").write_text("Versión metodológica: 3.25.1", encoding="utf-8")
            def git(carpeta, *args, **kwargs):
                return (128, "", "cannot open .git/FETCH_HEAD: Permission denied") if args[0] == "fetch" else (0, "origin", "")
            with patch.object(estado_kit, "git", git):
                informe = "\n".join(estado_kit.informe(raiz, inicio=raiz))
            self.assertIn("KIT_GITHUB: SIN_COMPROBAR", informe)
            self.assertNotIn("Iniciar sesión", informe)

    def test_acceso_denegado_no_es_ausencia(self):
        def correr(orden, segundos):
            return (1, b"Access denied")
        self.assertIn("SIN_COMPROBAR", entorno.wsl(correr, lambda _: "wsl", True)[0])
        lineas = entorno.gh(correr, lambda _: "gh")
        self.assertIn("sesión sin comprobar", lineas[0])
        informe = entorno.cruzar_requisitos(["wsl", "gh-sesion"], lineas + ["WSL: SIN_COMPROBAR"])
        self.assertTrue(informe[0].startswith("REQUISITOS: SIN_COMPROBAR"))
        self.assertFalse(any(l.startswith("falta:") for l in informe))





class MargenPreventivo(unittest.TestCase):
    def test_recorrido_desde_apertura_y_ultimo_retomar_con_compactacion(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            foto = {"sesion": "hilo", "aplicacion": "codex", "fecha": "primera", "ventanas": {},
                    "entrada_acumulada": 100000, "ultimo_contexto_observado": 90000}
            with patch.object(sesion, "BASE_SESIONES", raiz / "bases"), patch.object(sesion, "instantanea_consumo", return_value=foto):
                sesion.registrar_base_en_retomar(raiz, "codex")
                inicial = sesion.diagnosticar_margen_cierre(raiz, "codex")
                self.assertFalse(any(l.startswith("recorrido_ultimo_tramo:") for l in inicial))
                foto.update(fecha="segunda", entrada_acumulada=300000, ultimo_contexto_observado=120000)
                sesion.registrar_base_en_retomar(raiz, "codex")
                foto.update(entrada_acumulada=350000, ultimo_contexto_observado=40000)
                lineas = sesion.diagnosticar_margen_cierre(raiz, "codex")
                hilo = next(l for l in lineas if l.startswith("recorrido_hilo:"))
                tramo = next(l for l in lineas if l.startswith("recorrido_ultimo_tramo:"))
                self.assertIn("90000 -> 40000", hilo)
                self.assertIn("+250000 tokens", hilo)
                self.assertIn("120000 -> 40000", tramo)
                self.assertIn("+50000 tokens", tramo)
                foto["entrada_acumulada"] = 1
                lineas = sesion.diagnosticar_margen_cierre(raiz, "codex")
                self.assertEqual(sum("diferencia no comparable" in l for l in lineas), 2)

    def test_base_ilegible_no_impide_el_diagnostico(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            foto = {"sesion": "hilo", "aplicacion": "codex", "ventanas": {},
                    "entrada_acumulada": 100, "ultimo_contexto_observado": 150000}
            with patch.object(sesion, "BASE_SESIONES", raiz), patch.object(sesion, "instantanea_consumo", return_value=foto):
                for contenido in ("{roto}", "null", "[]", '{"ultimo_retomar": null}'):
                    with self.subTest(contenido=contenido):
                        sesion.ruta_base(raiz, foto).write_text(contenido, encoding="utf-8")
                        lineas = sesion.diagnosticar_margen_cierre(raiz, "codex")
                        self.assertEqual(lineas[0], "MARGEN_CIERRE: ATENCION")
                        self.assertFalse(any(l.startswith("recorrido_") for l in lineas))

    def test_base_inmutable_y_danada_no_se_pisa(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            foto = {"sesion": "hilo", "aplicacion": "codex", "fecha": "primera", "ventanas": {},
                    "entrada_acumulada": 100, "ultimo_contexto_observado": 100}
            with patch.object(sesion, "BASE_SESIONES", raiz / "bases"), patch.object(sesion, "instantanea_consumo", return_value=foto):
                sesion.registrar_base_en_retomar(raiz, "codex")
                ruta = sesion.ruta_base(raiz, foto)
                foto["fecha"] = "segunda"
                sesion.registrar_base_en_retomar(raiz, "codex")
                d = json.loads(ruta.read_text(encoding="utf-8"))
                self.assertEqual(d["apertura_hilo"]["fecha"], "primera")
                self.assertEqual(d["ultimo_retomar"]["fecha"], "segunda")
                ruta.write_bytes(b"{roto}")
                self.assertIn("SIN_GUARDAR", " ".join(sesion.registrar_base_en_retomar(raiz, "codex")))
                self.assertEqual(ruta.read_bytes(), b"{roto}")

    def test_cuota_directa_sin_avisos_y_ventanas_independientes(self):
        foto = {"sesion": "hilo", "aplicacion": "codex", "ultimo_contexto_observado": 120000,
                "ventanas": {"secondary": {"used_percent": 94, "resets_at": 9999999999, "window_minutes": 10080}}}
        with tempfile.TemporaryDirectory() as tmp, patch.object(sesion, "instantanea_consumo", return_value=foto):
            lineas = sesion.diagnosticar_margen_cierre(Path(tmp), "codex")
            self.assertEqual(lineas[0], "MARGEN_CIERRE: CRITICO")
            self.assertIn("secondary 94%", " ".join(lineas))


if __name__ == "__main__":
    unittest.main()
