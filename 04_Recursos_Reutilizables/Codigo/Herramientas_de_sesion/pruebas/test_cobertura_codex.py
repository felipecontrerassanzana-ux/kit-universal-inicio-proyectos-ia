"""Regresiones de entrega real: truncamiento, rangos y aislamiento de clientes."""
import json
import io
import os
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cobertura as cb  # noqa: E402
import sesion  # noqa: E402
import lecturas_shell as shell  # noqa: E402


class Codex(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)
        self.archivo = self.raiz / "Documento con tildes.md"
        self.archivo.write_text("# Título\n\n" + "".join(f"línea {i}\n" for i in range(1, 21)), encoding="utf-8")
        self.registro = self.raiz / "rollout-actual.jsonl"
        self.requeridos = [cb.Requisito(self.archivo, self.archivo.name, "entero")]
        self.eventos = [{"type": "session_meta", "payload": {"id": "actual", "cwd": str(self.raiz), "source": "vscode"}}]
        self.env = patch.dict(os.environ, {"CODEX_THREAD_ID": "actual"})
        self.env.start()
        self.addCleanup(self.env.stop)

    def llamada(self, cmd=None, output=None, codigo=0, envolver=True, entrada=None, workdir=None):
        cid = f"llamada-{len(self.eventos)}"
        args = {"cmd": cmd or f'Get-Content -LiteralPath "{self.archivo}" -Raw'}
        if workdir is not None:
            args["workdir"] = str(workdir)
        llamada = {"type": "custom_tool_call" if envolver else "function_call", "name": "exec" if envolver else "exec_command", "call_id": cid}
        llamada["input" if envolver else "arguments"] = entrada or (
            f'text(await tools.exec_command({json.dumps(args)}));' if envolver else json.dumps(args))
        datos = {"exit_code": codigo, "output": self.archivo.read_text(encoding="utf-8") if output is None else output}
        resultado = {"type": "custom_tool_call_output" if envolver else "function_call_output", "call_id": cid,
                     "output": [{"type": "input_text", "text": "Script completed\nOutput:\n"},
                                {"type": "input_text", "text": json.dumps(datos)}] if envolver else json.dumps(datos)}
        self.eventos += [{"type": "response_item", "payload": llamada}, {"type": "response_item", "payload": resultado}]

    def evaluar(self, app="codex"):
        self.registro.write_text("\n".join(json.dumps(e) for e in self.eventos), encoding="utf-8")
        with patch.object(cb, "requisitos", return_value=self.requeridos):
            return cb.evaluar(self.raiz, "retomar", self.registro, aplicacion=app)

    def test_completa_ambos_formatos_sin_tokens(self):
        for envolver in (True, False):
            with self.subTest(envolver=envolver):
                self.eventos = self.eventos[:1]
                self.llamada(envolver=envolver)
                self.assertEqual(self.evaluar()[1], 0)

    def test_rangos_y_huecos_reales(self):
        lineas = self.archivo.read_text(encoding="utf-8").splitlines()
        self.llamada(cmd=f'Get-Content "{self.archivo}" | Select-Object -First 5', output="\n".join(lineas[:5]))
        self.assertEqual(self.evaluar()[1], 1)
        self.llamada(cmd=f'Get-Content "{self.archivo}" | Select-Object -Skip 6', output="\n".join(lineas[6:]))
        informe, codigo = self.evaluar()
        self.assertEqual(codigo, 1)
        self.assertIn("6-6", "\n".join(informe))
        self.llamada(cmd=f'Get-Content "{self.archivo}" | Select-Object -Skip 5 -First 1', output=lineas[5])
        self.assertEqual(self.evaluar()[1], 0)

    def test_omitido_busqueda_fallido_pendiente_y_salida_sin_metadatos(self):
        for caso in ("omitido", "busqueda", "fallido", "pendiente", "proyeccion", "recorte", "recorte-agregado", "cambio"):
            with self.subTest(caso=caso):
                self.eventos = self.eventos[:1]
                if caso != "omitido":
                    self.llamada(cmd=f'rg Título "{self.archivo}"' if caso == "busqueda" else None,
                                 codigo=1 if caso == "fallido" else 0,
                                 entrada='text((await tools.exec_command({"cmd":"x"})).output);' if caso == "proyeccion" else None,
                                 output="Warning: truncated output" if caso == "recorte" else "texto distinto" if caso == "cambio" else None)
                    if caso == "pendiente":
                        self.eventos.pop()
                    if caso == "recorte-agregado":
                        self.eventos[-1]["payload"]["output"][0]["text"] = "Warning: truncated output"
                self.assertEqual(self.evaluar()[1], 1)

    def test_desde_invocacion_sin_confundir_skill_cargado(self):
        self.llamada()
        self.eventos.append({"type": "response_item", "payload": {"type": "message", "role": "user", "content": [
            {"type": "input_text", "text": "[$kit-retomar](ruta/SKILL.md)"}]}})
        self.assertEqual(self.evaluar()[1], 1)
        self.llamada()
        self.eventos.append({"type": "response_item", "payload": {"type": "message", "role": "user", "content": [
            {"type": "input_text", "text": "<skill>\n<name>kit-retomar</name>\ntexto $kit-retomar"}]}})
        self.assertEqual(self.evaluar()[1], 0)

    def test_sesion_ajena_opencode_y_claude_importado(self):
        self.llamada()
        self.eventos[0]["payload"]["id"] = "otra"
        self.assertEqual(self.evaluar()[1], 3)
        self.eventos[0]["payload"]["id"] = "actual"
        self.assertEqual(self.evaluar("opencode")[1], 3)
        (self.raiz / "CLAUDE.md").write_text("@" + self.archivo.name, encoding="utf-8")
        self.eventos = self.eventos[:1]
        self.assertEqual(self.evaluar()[1], 1)

    def test_workdir_y_nombres_iguales_no_se_confunden(self):
        otra = self.raiz / "Otra"
        otra.mkdir()
        (otra / self.archivo.name).write_text(self.archivo.read_text(encoding="utf-8"), encoding="utf-8")
        self.llamada(cmd=f'Get-Content "{self.archivo.name}" -Raw', workdir=otra)
        self.assertEqual(self.evaluar()[1], 1)
        self.llamada(cmd=f'Get-Content "{self.archivo.name}" -Raw', workdir=self.raiz)
        self.assertEqual(self.evaluar()[1], 0)

    def test_json_corrupto_y_call_id_ambiguo_no_acreditan(self):
        self.llamada()
        self.eventos.append(self.eventos[-1])
        self.assertEqual(self.evaluar()[1], 1)
        self.registro.write_text('{roto}\n', encoding="utf-8")
        with patch.object(cb, "requisitos", return_value=self.requeridos):
            self.assertEqual(cb.evaluar(self.raiz, "retomar", self.registro, aplicacion="codex")[1], 3)

    def test_entrada_sesion_y_guarda_iniciar(self):
        self.llamada()
        self.evaluar()
        with patch.object(sesion.Path, "home", return_value=self.raiz), patch.object(sesion, "registro_codex", return_value=self.registro), \
                patch.object(cb, "requisitos", return_value=self.requeridos), redirect_stdout(io.StringIO()):
            self.assertEqual(sesion.main(["cobertura", "retomar", "--proyecto", str(self.raiz), "--aplicacion", "codex"]), 0)
        marcador = self.raiz / "00_INICIADOR_PARA_ORQUESTADOR.md"
        marcador.parent.mkdir(parents=True, exist_ok=True)
        marcador.touch()
        self.assertEqual(cb.evaluar(self.raiz, "iniciar", self.registro, aplicacion="codex")[1], 2)

    def test_variantes_shell_no_inventan_entero(self):
        for lectura, rango in ((f'Get-Content -TotalCount 5 "{self.archivo}"', (1, 5)),
                               (f'Get-Content -Tail 2 "{self.archivo}"', (21, 22)),
                               (f'cat "{self.archivo}" | head -n 5', (1, 5)),
                               (f"sed -n '2,4p' \"{self.archivo}\"", (2, 4))):
            p = shell.plan(lectura, self.raiz)
            self.assertEqual((p.desde, p.hasta), rango)
        for lectura in (f'Get-Content "{self.archivo}" -Raw | Select-Object -First 1',
                        f'$f="{self.archivo}"; Get-Content $f', f'cat "{self.archivo}"; exit 0',
                        f'Get-Content "{self.archivo}" | Select-String Título'):
            with self.assertRaises(ValueError):
                shell.plan(lectura, self.raiz)

    def test_leer_seccion_del_kit_y_raw_con_salto_de_powershell(self):
        helper = Path(shell.ls.__file__).resolve()
        self.llamada(cmd=f'python -I "{helper}" "{self.archivo}" "Título"',
                     output=f'<!-- {self.archivo.name}: 1 sección(es) de 1 KB -->\n' + self.archivo.read_text(encoding="utf-8").rstrip() + '\n')
        self.assertEqual(self.evaluar()[1], 0)
        self.eventos = self.eventos[:1]
        self.llamada(output=self.archivo.read_text(encoding="utf-8") + '\n')
        self.assertEqual(self.evaluar()[1], 0)

    def test_esquemas_incompatibles_sin_identidad_y_archivo_vacio(self):
        self.eventos.append({"type": "response_item", "payload": {"type": "message", "role": "user", "content": None}})
        self.assertEqual(self.evaluar()[1], 3)
        self.eventos.pop()
        self.llamada()
        with patch.dict(os.environ, {"CODEX_THREAD_ID": "", "CODEX_SESSION_ID": ""}):
            self.assertEqual(self.evaluar()[1], 3)
        self.eventos = self.eventos[:1]
        self.archivo.write_text("", encoding="utf-8")
        self.llamada(cmd=f'Get-Content "{self.archivo}"', output="")
        self.assertEqual(self.evaluar()[1], 0)

    def test_resultado_anticipado_truncado_o_envoltorio_pendiente(self):
        for caso in ("orden", "truncated", "envoltorio"):
            with self.subTest(caso=caso):
                self.eventos = self.eventos[:1]
                self.llamada()
                if caso == "orden":
                    self.eventos[-2:] = reversed(self.eventos[-2:])
                elif caso == "truncated":
                    datos = json.loads(self.eventos[-1]["payload"]["output"][1]["text"])
                    datos["truncated"] = True
                    self.eventos[-1]["payload"]["output"][1]["text"] = json.dumps(datos)
                else:
                    self.eventos[-1]["payload"]["output"][0]["text"] = "Script running with cell ID uno"
                self.assertEqual(self.evaluar()[1], 1)


if __name__ == "__main__":
    unittest.main()
