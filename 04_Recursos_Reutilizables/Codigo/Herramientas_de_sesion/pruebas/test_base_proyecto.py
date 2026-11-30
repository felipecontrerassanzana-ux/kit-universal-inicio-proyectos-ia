"""Base aprobada y bandeja en proyectos sintéticos, sin escribir en proyectos usuarios."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import base_proyecto as b  # noqa: E402
import cobertura as cb  # noqa: E402


def plan():
    return dict(nombre="Prueba", responsable="Responsable", fecha="2026-11-28", estado="EN_EJECUCION",
                decision="D-1", modalidad="git", bandeja="Documentos/00 Aportes del usuario",
                ruta_memoria="MEMORIA_PERSISTENTE.md", memoria="# Memoria\n\n## Estado vigente — 2026-11-28\n\nPlan aprobado.",
                protocolo_pausa="Pendiente de definir", changelog="documental", claude=False,
                fuentes={k: "Pendiente de definir" for k in ("Alcance y orientación", "Memoria persistente",
                         "Decisiones", "Código o configuración", "Pruebas y evidencia")})


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name) / "Proyecto"

    def test_simula_sin_crear_y_aplica_sin_campos_de_plantilla(self):
        b.crear(plan(), self.raiz)
        self.assertFalse(self.raiz.exists())
        b.crear(plan(), self.raiz, True)
        texto = (self.raiz / "AGENTS.md").read_text(encoding="utf-8")
        self.assertNotIn("[definir]", texto)
        self.assertIn("decisión D-1", texto)
        self.assertFalse((self.raiz / "CLAUDE.md").exists())

    def test_existente_no_se_pisa_ni_deja_creaciones_parciales(self):
        self.raiz.mkdir()
        (self.raiz / "AGENTS.md").write_bytes(b"propio")
        with self.assertRaises(ValueError):
            b.crear(plan(), self.raiz, True)
        self.assertEqual(list(self.raiz.iterdir()), [self.raiz / "AGENTS.md"])
        self.assertEqual((self.raiz / "AGENTS.md").read_bytes(), b"propio")

    def test_externo_exige_respaldo_y_genera_excepciones_y_claude(self):
        d = plan() | {"modalidad": "externo", "claude": True, "changelog": "software"}
        with self.assertRaises(ValueError):
            b.crear(d, self.raiz, True)
        d["respaldo"] = "Disco externo declarado"
        b.crear(d, self.raiz, True)
        self.assertIn("REGISTRO_APORTES.md", (self.raiz / ".gitignore").read_text())
        self.assertEqual((self.raiz / "CLAUDE.md").read_text(), "@AGENTS.md\n")

    def test_rechaza_traversal_colisiones_y_el_propio_kit(self):
        for ruta in ("../fuera", "C:/fuera", "docs/*", "/absoluta"):
            with self.assertRaises(ValueError):
                b.crear(plan() | {"bandeja": ruta}, self.raiz, True)
        with self.assertRaises(ValueError):
            b.crear(plan() | {"carpetas": ["AGENTS.md/sub"]}, self.raiz, True)
        with self.assertRaises(ValueError):
            b.crear(plan(), b.KIT, True)
        self.assertFalse(self.raiz.exists())

    def test_plan_invalido_y_memoria_superpuesta_no_escriben(self):
        for d in ([], plan() | {"ruta_memoria": "AGENTS.md"}, plan() | {"ruta_memoria": plan()["bandeja"] + "/README.md"}):
            with self.assertRaises(ValueError):
                b.crear(d, self.raiz, True)
        self.assertFalse(self.raiz.exists())

    def test_inventario_detecta_respaldo_ausente_alterado_e_intacto(self):
        self.raiz.mkdir()
        audio = self.raiz / "original.opus"
        audio.write_bytes(b"original")
        respaldo = Path(self.tmp.name) / "respaldo"
        respaldo.mkdir()
        for contenido, esperado in ((None, False), (b"otro", False), (b"original", True)):
            if contenido:
                (respaldo / audio.name).write_bytes(contenido)
            fila = b.inventario(self.raiz, "2026-11-28", "externo", respaldo)[0]
            self.assertEqual(fila["respaldo_verificado"], esperado)
            self.assertEqual(fila["bytes"], 8)
            self.assertEqual(len(fila["sha256"]), 64)
        self.assertEqual(audio.read_bytes(), b"original")

    def test_git_preserva_bytes_y_solo_excluye_originales_en_modalidad_externa(self):
        import subprocess
        d = plan() | {"modalidad": "externo", "respaldo": "Disco declarado"}
        b.crear(d, self.raiz, True)
        def git(*args):
            return subprocess.run(["git", "-C", str(self.raiz), *args], capture_output=True, check=False)
        self.assertEqual(git("init").returncode, 0)
        git("config", "core.autocrlf", "true")
        bandeja = self.raiz / d["bandeja"]
        (bandeja / "original.txt").write_bytes(b"linea\n")
        self.assertEqual(git("check-ignore", "--", d["bandeja"] + "/original.txt").returncode, 0)
        self.assertEqual(git("check-ignore", "--", d["bandeja"] + "/README.md").returncode, 1)
        self.assertEqual(git("check-ignore", "--", d["bandeja"] + "/REGISTRO_APORTES.md").returncode, 1)
        ruta = d["bandeja"] + "/original.txt"
        self.assertIn(b"text: unset", git("check-attr", "text", "--", ruta).stdout)
        self.assertEqual(git("hash-object", "--no-filters", ruta).stdout, git("hash-object", "--path=" + ruta, ruta).stdout)

    def test_adopcion_selecciona_ausentes_sin_modificar_reglas_existentes(self):
        self.raiz.mkdir()
        (self.raiz / "AGENTS.md").write_bytes(b"reglas propias")
        b.crear(plan() | {"claude": True, "solo": ["CLAUDE.md"]}, self.raiz, True)
        self.assertEqual((self.raiz / "AGENTS.md").read_bytes(), b"reglas propias")
        self.assertFalse((self.raiz / "MEMORIA_PERSISTENTE.md").exists())
        with self.assertRaises(ValueError):
            b.crear(plan() | {"solo": ["no-generado"]}, self.raiz, True)

    def test_cobertura_identifica_proyecto_y_rechaza_iniciar_en_kit(self):
        self.raiz.mkdir()
        marcador = self.raiz / "00_INICIADOR_PARA_ORQUESTADOR.md"
        marcador.parent.mkdir(parents=True, exist_ok=True)
        marcador.touch()
        salida, codigo = cb.evaluar(self.raiz, "iniciar", None)
        self.assertEqual(codigo, 2)
        self.assertIn(str(self.raiz.resolve()), salida[0])
        (self.raiz / "00_INICIADOR_PARA_ORQUESTADOR.md").unlink()
        salida, codigo = cb.evaluar(self.raiz, "retomar", None)
        self.assertEqual(codigo, 3)
        self.assertIn(f"proyecto_evaluado: {self.raiz.resolve()}", salida)


if __name__ == "__main__":
    unittest.main()
