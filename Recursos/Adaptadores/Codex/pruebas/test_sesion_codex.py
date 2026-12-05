"""Identidad sin tokens; fuentes sintéticas, nunca conversaciones reales."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sesion_codex as sc  # noqa: E402


class RegistroSintetico(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)
        self.registro = self.raiz / "rollout-actual.jsonl"
        self.meta = {"type": "session_meta", "payload": {"id": "actual", "cwd": str(self.raiz), "source": "vscode"}}

    def escribir(self, eventos):
        self.registro.write_text("\n".join(json.dumps(e) for e in eventos) + "\n", encoding="utf-8")


class Identidad(RegistroSintetico):
    def test_sin_tokens_y_meta_repetida(self):
        self.escribir([self.meta, self.meta])
        self.assertEqual(len(sc.validar(self.registro, "actual", self.raiz)), 2)
        self.assertEqual(sc.localizar("actual", self.raiz), self.registro)

    def test_rechazos_identidad_proyecto_fork_cliente_y_subagente(self):
        for extra in ({"id": "otro"}, {"cwd": str(self.raiz / "otro")}, {"forked_from_id": "padre"},
                      {"source": {"subagent": "lector"}}, {"source": "desconocido"}, {"source": "cli"}):
            with self.subTest(extra=extra):
                self.escribir([self.meta, {"type": "session_meta", "payload": dict(self.meta["payload"], **extra)}])
                with self.assertRaises(ValueError):
                    sc.validar(self.registro, "actual", self.raiz)

    def test_corrupcion_interior_y_final_incompleto(self):
        self.escribir([self.meta])
        with self.registro.open("a", encoding="utf-8") as f:
            f.write('{"payload":')
        self.assertEqual(len(sc.validar(self.registro, "actual", self.raiz)), 1)
        self.registro.write_text('{roto}\n' + json.dumps(self.meta), encoding="utf-8")
        with self.assertRaises(ValueError):
            sc.validar(self.registro, "actual", self.raiz)

    def test_no_elije_duplicados_ni_rutas(self):
        self.escribir([self.meta])
        (self.raiz / "otro-actual.jsonl").write_text("{}", encoding="utf-8")
        for sid in ("actual", "../actual", None):
            with self.assertRaises(ValueError):
                sc.localizar(sid, self.raiz)

    def test_normaliza_windows_sin_ignorar_caja_posix(self):
        self.assertEqual(sc.normal("C:/Proyecto/./X"), sc.normal("/c/proyecto/X"))
        self.assertEqual(sc.normal("C:\\Proyecto\\a\\..\\X"), sc.normal("c:/proyecto/X"))


class ModeloDelTurno(RegistroSintetico):
    def inicio(self, turno):
        return {"type": "event_msg", "payload": {"type": "task_started", "turn_id": turno}}

    def contexto(self, turno, modelo="gpt-6.1-sol", **extra):
        return {"type": "turn_context", "payload": {"turn_id": turno, "cwd": str(self.raiz),
                                                    "model": modelo, "effort": "medium", **extra}}

    def fin(self, turno):
        return {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": turno}}

    def test_lee_cambio_de_modelo_del_turno_abierto_sin_tokens(self):
        self.escribir([self.meta, self.inicio("anterior"), self.contexto("anterior", "gpt-6-luna"),
                       self.fin("anterior"), self.inicio("actual"), self.contexto("actual", "gpt-6.2-sol", effort="high")])
        self.assertEqual(sc.modelo_actual(self.registro, "actual", self.raiz),
                         {"modelo": "gpt-6.2-sol", "esfuerzo": "high", "turno": "actual"})

    def test_no_reutiliza_turno_terminado_ni_contexto_anterior(self):
        for final in ([self.fin("uno")], [self.fin("uno"), self.inicio("dos")]):
            with self.subTest(final=final):
                self.escribir([self.meta, self.inicio("uno"), self.contexto("uno"), *final])
                with self.assertRaises(ValueError):
                    sc.modelo_actual(self.registro, "actual", self.raiz)

    def test_rechaza_contexto_ajeno_y_datos_incompatibles(self):
        casos = [self.contexto("otro"), self.contexto("uno", cwd=str(self.raiz / "otro")),
                 self.contexto("uno", model=None), self.contexto("uno", effort={"nivel": "high"}),
                 self.contexto("uno", cwd={"ruta": str(self.raiz)})]
        for contexto in casos:
            with self.subTest(contexto=contexto):
                self.escribir([self.meta, self.inicio("uno"), contexto])
                with self.assertRaises(ValueError):
                    sc.modelo_actual(self.registro, "actual", self.raiz)

    def test_no_toma_un_aviso_en_texto_como_modelo(self):
        self.escribir([self.meta, self.inicio("uno"), {"type": "response_item", "payload": {
            "type": "message", "role": "user", "content": [{"text": "AVISO DEL KIT: modelo inventado"}]}}])
        with self.assertRaises(ValueError):
            sc.modelo_actual(self.registro, "actual", self.raiz)

    def test_rechaza_final_incompleto_y_fin_de_turno_ajeno(self):
        self.escribir([self.meta, self.inicio("uno"), self.contexto("uno")])
        with self.registro.open("a", encoding="utf-8") as f:
            f.write('{"type":"event_msg"')
        with self.assertRaises(ValueError):
            sc.modelo_actual(self.registro, "actual", self.raiz)
        self.escribir([self.meta, self.inicio("uno"), self.contexto("uno"), self.fin("otro")])
        with self.assertRaises(ValueError):
            sc.modelo_actual(self.registro, "actual", self.raiz)


if __name__ == "__main__":
    unittest.main()
