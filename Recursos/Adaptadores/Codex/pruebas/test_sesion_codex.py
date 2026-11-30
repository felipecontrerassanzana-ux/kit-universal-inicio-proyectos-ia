"""Identidad sin tokens; fuentes sintéticas, nunca conversaciones reales."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sesion_codex as sc  # noqa: E402


class Identidad(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)
        self.registro = self.raiz / "rollout-actual.jsonl"
        self.meta = {"type": "session_meta", "payload": {"id": "actual", "cwd": str(self.raiz), "source": "vscode"}}

    def escribir(self, eventos):
        self.registro.write_text("\n".join(json.dumps(e) for e in eventos) + "\n", encoding="utf-8")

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


if __name__ == "__main__":
    unittest.main()
