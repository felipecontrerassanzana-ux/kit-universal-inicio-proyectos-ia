"""Pruebas del lanzador de pruebas sin intervención, con un `claude` falso que no llama a ninguna API."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import copiar_proyecto as cp  # noqa: E402
import lanzar_prueba as lp  # noqa: E402

CLAUDE_FALSO = textwrap.dedent('''
    import json, os, sys
    registro = os.environ["CLAUDE_FALSO_REGISTRO"]
    with open(registro, "a", encoding="utf-8") as f:
        f.write(json.dumps({"args": sys.argv[1:], "cwd": os.getcwd(), "pathconv": os.environ.get("MSYS_NO_PATHCONV")}) + "\\n")
    if "--resume" in sys.argv:
        print(json.dumps({"session_id": "abc", "total_cost_usd": 0.05, "result": os.environ["CLAUDE_FALSO_RESPUESTA"], "is_error": False}))
    else:
        print(json.dumps({"session_id": "abc", "total_cost_usd": 0.25, "num_turns": 7, "result": "listo", "is_error": os.environ.get("CLAUDE_FALSO_ERROR") == "1"}))
''')

PREGUNTAS = [
    {"pregunta": "¿Cuál es la versión?", "esperado": ["3.12.0"]},
    {"pregunta": "¿Quién conduce?", "esperado": ["Claude", "Felipe"]},
]


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.base = Path(tempfile.mkdtemp()).resolve()
        self.copia = self.base / "copia"
        self.copia.mkdir()
        cp.auxiliar(self.copia, ".copia.json").write_text(json.dumps({"destino": str(self.copia)}), encoding="utf-8")
        self.falso = self.base / "claude_falso.py"
        self.falso.write_text(CLAUDE_FALSO, encoding="utf-8")
        self.bitacora = self.base / "llamadas.jsonl"
        self.claude = [sys.executable, str(self.falso)]
        patcher = mock.patch.dict("os.environ", {"CLAUDE_FALSO_REGISTRO": str(self.bitacora), "CLAUDE_FALSO_RESPUESTA": "", "CLAUDE_FALSO_ERROR": "0"})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(cp.borrar_arbol, self.base)

    def llamadas(self) -> list[dict]:
        return [json.loads(l) for l in self.bitacora.read_text(encoding="utf-8").splitlines()]

    def lanzar(self, preguntas=None, escribe=False, cobertura=("COBERTURA: COMPLETA (retomar)", True), comando="kit-retomar"):
        with mock.patch.object(lp, "cobertura", return_value=cobertura):
            return lp.lanzar(self.copia, comando, "claude-sonnet-5-5", preguntas, escribe, 80, 3.0, claude=self.claude, registros=self.base / "reg")


class PruebasCalificar(unittest.TestCase):
    def test_normaliza_tildes_y_mayusculas(self) -> None:
        self.assertEqual(lp.normal("  Versión   ÚNICA "), " version unica ")

    def test_separa_respuestas_numeradas_de_varias_formas(self) -> None:
        texto = "1. Versión 3.12.0\n2) Claude y Felipe\n   con más texto\n**3.** otra"
        self.assertEqual([r.strip() for r in lp.separar_respuestas(texto, 4)],
                         ["Versión 3.12.0", "Claude y Felipe\n   con más texto", "otra", ""])

    def test_una_respuesta_es_correcta_si_contiene_todo_lo_esperado(self) -> None:
        notas = lp.calificar("1. la version es 3.12.0\n2. conduce CLAUDE", PREGUNTAS)
        self.assertEqual([n["correcta"] for n in notas], [True, False])
        self.assertEqual(notas[1]["faltan"], ["Felipe"])

    def test_una_pregunta_sin_respuesta_falla(self) -> None:
        self.assertEqual([n["correcta"] for n in lp.calificar("1. 3.12.0", PREGUNTAS)], [True, False])

    def test_las_ordenes_son_de_solo_lectura_salvo_que_se_pida_escribir(self) -> None:
        lectura = lp.orden_de_lectura(["claude"], "kit-retomar", "m", False, 80, 3.0)
        self.assertEqual(lectura[:3], ["claude", "-p", "/kit-retomar"])
        self.assertIn("Edit,Write,NotebookEdit", lectura)
        self.assertIn("dontAsk", lectura)
        escribe = lp.orden_de_lectura(["claude"], "kit-cierre", "m", True, 80, 3.0)
        self.assertNotIn("--disallowedTools", escribe)
        permitidas = escribe[escribe.index("--allowedTools") + 1]
        self.assertTrue("Edit" in permitidas and "Write" in permitidas)  # en dontAsk, sin permitirlas se negarían
        self.assertNotIn("Write", lectura[lectura.index("--allowedTools") + 1])
        con_texto = lp.orden_de_lectura(["claude"], "kit-informe", "m", True, 80, 3.0, "para la gerencia")
        self.assertEqual(con_texto[2], "/kit-informe para la gerencia")
        preguntas = lp.orden_de_preguntas(["claude"], "abc", "texto", "m", 3.0)
        self.assertEqual(preguntas[preguntas.index("--resume") + 1], "abc")
        self.assertTrue(all(h in preguntas[preguntas.index("--disallowedTools") + 1] for h in ("Read", "Bash", "Write")))

    def test_cargar_preguntas_valida_el_formato(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            malo = Path(tmp) / "malo.json"
            malo.write_text('[{"pregunta": "x"}]', encoding="utf-8")
            with self.assertRaises(lp.ErrorDeUso):
                lp.cargar_preguntas(malo)
            bueno = Path(tmp) / "bueno.json"
            bueno.write_text(json.dumps(PREGUNTAS), encoding="utf-8")
            self.assertEqual(lp.cargar_preguntas(bueno), PREGUNTAS)
            with self.assertRaises(lp.ErrorDeUso):
                lp.cargar_preguntas(Path(tmp) / "no_existe.json")


class PruebasLanzar(Base):
    def test_una_prueba_correcta_suma_el_costo_y_guarda_el_informe(self) -> None:
        with mock.patch.dict("os.environ", {"CLAUDE_FALSO_RESPUESTA": "1. 3.12.0\n2. Claude, con Felipe"}):
            salida, correcta = self.lanzar(PREGUNTAS)
        self.assertTrue(correcta, salida)
        self.assertEqual(salida[0], "PRUEBA: CORRECTA")
        self.assertIn("PREGUNTAS DE CONTROL: 2 de 2", salida)
        self.assertIn("costo estimado: 0.30 USD (lectura 0.25)", salida)
        informe = json.loads(cp.auxiliar(self.copia, ".informe-prueba.json").read_text(encoding="utf-8"))
        self.assertEqual((informe["sesion"], informe["costo_total_usd"], informe["turnos"]), ("abc", 0.3, 7))

    def test_corre_dentro_de_la_copia_con_la_variable_que_protege_la_barra(self) -> None:
        with mock.patch.dict("os.environ", {"CLAUDE_FALSO_RESPUESTA": "1. 3.12.0\n2. Claude Felipe"}):
            self.lanzar(PREGUNTAS)
        primera, segunda = self.llamadas()
        self.assertEqual(Path(primera["cwd"]).resolve(), self.copia)
        self.assertEqual(primera["pathconv"], "1")
        self.assertIn("/kit-retomar", primera["args"])
        self.assertIn("--resume", segunda["args"])

    def test_una_respuesta_equivocada_deja_la_prueba_con_fallos(self) -> None:
        with mock.patch.dict("os.environ", {"CLAUDE_FALSO_RESPUESTA": "1. otra versión\n2. Claude y Felipe"}):
            salida, correcta = self.lanzar(PREGUNTAS)
        self.assertFalse(correcta)
        self.assertEqual(salida[0], "PRUEBA: CON_FALLOS")
        self.assertIn("PREGUNTAS DE CONTROL: 1 de 2", salida)

    def test_una_cobertura_incompleta_deja_la_prueba_con_fallos(self) -> None:
        salida, correcta = self.lanzar(cobertura=("COBERTURA: INCOMPLETA (retomar)", False))
        self.assertFalse(correcta)
        self.assertIn("COBERTURA: INCOMPLETA (retomar)", salida)

    def test_sin_preguntas_no_hace_la_segunda_llamada(self) -> None:
        salida, correcta = self.lanzar()
        self.assertTrue(correcta)
        self.assertEqual(len(self.llamadas()), 1)

    def test_una_sesion_con_error_no_es_correcta(self) -> None:
        with mock.patch.dict("os.environ", {"CLAUDE_FALSO_ERROR": "1"}):
            salida, correcta = self.lanzar()
        self.assertFalse(correcta)
        self.assertIn("la sesión terminó con error", "\n".join(salida))

    def test_un_comando_sin_lectura_comprobada_no_pide_cobertura(self) -> None:
        self.assertIsNone(lp.cobertura("kit-cierre", self.copia, None))

    def test_sin_registro_de_sesion_lo_dice(self) -> None:
        texto, completa = lp.cobertura("kit-retomar", self.copia, None)
        self.assertFalse(completa)
        self.assertIn("SIN_REGISTRO", texto)

    def test_ubica_el_registro_por_el_identificador_de_la_sesion(self) -> None:
        carpeta = self.base / "reg" / "alguna-carpeta"
        carpeta.mkdir(parents=True)
        (carpeta / "abc.jsonl").write_text("{}", encoding="utf-8")
        self.assertEqual(lp.ubicar_registro("abc", self.base / "reg"), carpeta / "abc.jsonl")
        self.assertIsNone(lp.ubicar_registro("otra", self.base / "reg"))

    def test_no_prueba_en_una_carpeta_que_no_es_una_copia(self) -> None:
        with self.assertRaises(lp.ErrorDeUso):
            lp.lanzar(self.base, "kit-retomar", "m", None, False, 80, 3.0, claude=self.claude)
        self.assertFalse(self.bitacora.exists())

    def test_una_salida_que_no_es_json_se_informa(self) -> None:
        roto = self.base / "roto.py"
        roto.write_text("print('esto no es json')", encoding="utf-8")
        with self.assertRaises(lp.ErrorDeUso):
            lp.ejecutar([sys.executable, str(roto)], self.copia)

    def test_la_orden_sale_con_2_si_no_puede_y_con_0_o_1_si_corre(self) -> None:
        self.assertEqual(lp.main([str(self.base), "--comando", "kit-retomar"]), 2)
        with mock.patch.object(lp, "cobertura", return_value=("COBERTURA: COMPLETA (retomar)", True)), \
                mock.patch.object(lp.shutil, "which", return_value=None), \
                mock.patch.object(lp, "ejecutar", side_effect=lp.ErrorDeUso("sin claude")):
            self.assertEqual(lp.main([str(self.copia), "--comando", "kit-retomar"]), 2)





class IdentidadDelBanco(unittest.TestCase):
    def test_cobertura_claude_aisla_identidad_codex(self):
        with mock.patch.dict(lp.os.environ, {"CODEX_THREAD_ID": "otro", "CLAUDECODE": "1"}), mock.patch.object(lp.subprocess, "run") as run:
            run.return_value.stdout = b"COBERTURA: COMPLETA"
            lp.cobertura("kit-retomar", Path("copia"), Path("actual.jsonl"))
            self.assertIn("claude-code", run.call_args.args[0])
            self.assertNotIn("CODEX_THREAD_ID", run.call_args.kwargs["env"])
            self.assertNotIn("CLAUDECODE", run.call_args.kwargs["env"])


if __name__ == "__main__":
    unittest.main()
