"""Pruebas de verificar_paquete.py sobre un paquete sintético en carpeta temporal."""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import verificar_paquete as vp  # noqa: E402

FUENTES = {"README.md": "# Proyecto\nTexto uno.\n", "docs/notas.md": "# Notas\nTexto dos.\n"}
TECNICOS = {"src/app.py": "print('hola')\n"}


def sha(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def bloque(ruta: str, texto: str, huella: str | None = None, tamano: int | None = None) -> str:
    return (
        f"## Fuente: `{ruta}`\n\n- Tamaño: {tamano if tamano is not None else len(texto.encode('utf-8'))} bytes\n"
        f"- SHA-256: `{huella or sha(texto)}`\n\n```text\n{texto}```\n\n"
    )


def ejecutar(*argumentos: str) -> tuple[int, str]:
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        codigo = vp.main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasPaquete(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        for ruta, texto in {**FUENTES, **TECNICOS}.items():
            destino = self.raiz / ruta
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(texto, encoding="utf-8", newline="")
        self.paquete = self.raiz / "MIGRACION_IA"
        (self.paquete / "tramos").mkdir(parents=True)
        self.escribir_paquete()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def escribir_paquete(self, manifiesto: dict | None = None, bloques: dict | None = None) -> None:
        m = manifiesto or {
            "project": "demo",
            "generated_at": "2026-01-01T00:00:00",
            "package_files": ["00_INICIO.md"],
            "sources": [{"path": r, "bytes": len(t.encode()), "sha256": sha(t)} for r, t in FUENTES.items()],
            "technical_inventory": list(TECNICOS),
            "excluded": [".git"],
        }
        (self.paquete / "00_INICIO.md").write_text("# Inicio\n", encoding="utf-8")
        (self.paquete / "MANIFIESTO_MIGRACION.json").write_text(json.dumps(m), encoding="utf-8")
        textos = bloques if bloques is not None else {r: bloque(r, t) for r, t in FUENTES.items()}
        (self.paquete / "tramos" / "E001.md").write_text("# Tramo\n\n" + "".join(textos.values()), encoding="utf-8", newline="")

    def correr(self, *extra: str) -> tuple[int, str]:
        return ejecutar(str(self.paquete), "--solo", "paquete", "--solo", "vigencia", "--solo", "cobertura", *extra)

    def test_paquete_integro_y_vivo_sin_diferencias_pero_corte_sin_sello(self) -> None:
        codigo, salida = ejecutar(str(self.paquete))
        self.assertEqual(codigo, 3, salida)
        self.assertIn("CORTE: NO_COMPROBADO", salida)
        self.assertIn("PAQUETE: SIN_DIFERENCIAS", salida)
        self.assertIn("VIGENCIA: SIN_DIFERENCIAS", salida)
        self.assertIn("COBERTURA: SIN_DIFERENCIAS", salida)
        self.assertIn("RESULTADO: INCOMPLETO", salida)
        self.assertNotIn("MIGRACION_OK", salida)

    def test_con_huella_registrada_del_corte_todo_sin_diferencias(self) -> None:
        huella = hashlib.sha256((self.paquete / "MANIFIESTO_MIGRACION.json").read_bytes()).hexdigest()
        codigo, salida = ejecutar(str(self.paquete), "--huella-manifiesto", huella)
        self.assertEqual(codigo, 0, salida)
        self.assertIn("RESULTADO: TODAS_LAS_DIMENSIONES_SIN_DIFERENCIAS", salida)

    def test_corte_reescrito_detectado_por_huella_externa(self) -> None:
        huella = hashlib.sha256((self.paquete / "MANIFIESTO_MIGRACION.json").read_bytes()).hexdigest()
        manifiesto = json.loads((self.paquete / "MANIFIESTO_MIGRACION.json").read_text(encoding="utf-8"))
        manifiesto["generated_at"] = "2026-02-02T00:00:00"
        (self.paquete / "MANIFIESTO_MIGRACION.json").write_text(json.dumps(manifiesto), encoding="utf-8")
        codigo, salida = ejecutar(str(self.paquete), "--huella-manifiesto", huella)
        self.assertEqual(codigo, 1)
        self.assertIn("CORTE: DIFERENCIAS", salida)

    def test_paquete_intacto_pero_antiguo(self) -> None:
        (self.raiz / "README.md").write_text("# Proyecto\nTexto cambiado.\n", encoding="utf-8", newline="")
        codigo, salida = self.correr()
        self.assertEqual(codigo, 1)
        self.assertIn("PAQUETE: SIN_DIFERENCIAS", salida)
        self.assertIn("VIGENCIA: DIFERENCIAS", salida)
        self.assertIn("la fuente viva cambió desde el corte: README.md", salida)

    def test_contenido_del_paquete_alterado(self) -> None:
        bloques = {r: bloque(r, t) for r, t in FUENTES.items()}
        bloques["README.md"] = bloque("README.md", "# Proyecto\nTexto alterado.\n", huella=sha(FUENTES["README.md"]), tamano=len(FUENTES["README.md"].encode()))
        self.escribir_paquete(bloques=bloques)
        codigo, salida = self.correr()
        self.assertEqual(codigo, 1)
        self.assertIn("PAQUETE: DIFERENCIAS", salida)
        self.assertIn("1 de 2 textos incrustados no tienen la huella que declaran", salida)
        self.assertIn("VIGENCIA: SIN_DIFERENCIAS", salida)

    def test_archivo_tecnico_ausente(self) -> None:
        (self.raiz / "src" / "app.py").unlink()
        codigo, salida = self.correr()
        self.assertEqual(codigo, 1)
        self.assertIn("COBERTURA: DIFERENCIAS", salida)
        self.assertIn("el archivo técnico del inventario no existe: src/app.py", salida)

    def test_huellas_del_manifiesto_recalculadas_con_paquete_sin_renovar(self) -> None:
        nuevo = "# Proyecto\nTexto nuevo.\n"
        (self.raiz / "README.md").write_text(nuevo, encoding="utf-8", newline="")
        manifiesto = json.loads((self.paquete / "MANIFIESTO_MIGRACION.json").read_text(encoding="utf-8"))
        manifiesto["sources"][0] = {"path": "README.md", "bytes": len(nuevo.encode()), "sha256": sha(nuevo)}
        self.escribir_paquete(manifiesto=manifiesto)
        codigo, salida = self.correr()
        self.assertEqual(codigo, 1)
        self.assertIn("VIGENCIA: SIN_DIFERENCIAS", salida)
        self.assertIn("PAQUETE: DIFERENCIAS", salida)
        self.assertIn("la huella declarada en el paquete no es la del manifiesto: README.md", salida)

    def test_control_sin_ejecutar_no_cuenta_como_ok(self) -> None:
        codigo, salida = ejecutar(str(self.paquete), "--solo", "vigencia")
        self.assertEqual(codigo, 3)
        self.assertIn("PAQUETE: NO_EJECUTADO", salida)
        self.assertIn("RESULTADO: INCOMPLETO", salida)

    def test_formato_de_paquete_desconocido(self) -> None:
        self.escribir_paquete(bloques={})
        codigo, salida = self.correr()
        self.assertIn("PAQUETE: NO_COMPROBADO", salida)
        self.assertEqual(codigo, 3)  # sin diferencias, pero incompleto: no se puede declarar OK
        self.assertNotIn("TODAS_LAS_DIMENSIONES", salida)

    def test_archivo_vivo_sin_lugar_en_el_manifiesto(self) -> None:
        (self.raiz / "suelto.md").write_text("x", encoding="utf-8")
        codigo, salida = self.correr()
        self.assertEqual(codigo, 1)
        self.assertIn("1 archivos vivos no son fuente", salida)

    def test_errores_de_uso(self) -> None:
        self.assertEqual(ejecutar(str(self.raiz / "no_existe"))[0], 2)
        self.assertEqual(ejecutar(str(self.paquete), "--huella-manifiesto", "xyz")[0], 2)

    def test_manifiesto_ausente(self) -> None:
        (self.paquete / "MANIFIESTO_MIGRACION.json").unlink()
        codigo, salida = ejecutar(str(self.paquete))
        self.assertEqual(codigo, 3)
        self.assertIn("no existe MANIFIESTO_MIGRACION.json", salida)

    def test_solo_lee(self) -> None:
        antes = {p: p.read_bytes() for p in self.raiz.rglob("*") if p.is_file()}
        ejecutar(str(self.paquete))
        despues = {p: p.read_bytes() for p in self.raiz.rglob("*") if p.is_file()}
        self.assertEqual(antes, despues)


if __name__ == "__main__":
    unittest.main()
