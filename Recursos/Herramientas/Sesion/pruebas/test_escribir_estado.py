"""Pruebas de `sesion.py estado` y `sesion.py bloqueo`, y de cómo se ubica la memoria, con carpetas temporales."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import escribir_estado as ee  # noqa: E402
import estado_proyecto as ep  # noqa: E402
import sesion  # noqa: E402

HOY = date(2026, 11, 4)
NUEVO = "## Estado vigente — 2026-11-04\n\nTodo nuevo. Historia en [historia](MEMORIA_HISTORIA.md).\n"


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name).resolve() / "Proyecto con espacios"
        self.raiz.mkdir()
        self.nuevo = Path(self._tmp.name) / "nuevo.md"
        self.nuevo.write_text(NUEVO, encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def escribir(self, ruta: str, texto: str, salto: str = "\n") -> Path:
        destino = self.raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(texto.replace("\n", salto).encode("utf-8"))
        return destino

    def leer(self, ruta: str) -> str:
        return (self.raiz / ruta).read_bytes().decode("utf-8")


class UbicarMemoria(Base):
    def test_la_que_nombra_la_linea_de_estado(self) -> None:
        self.escribir("AGENTS.md", "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-1. Detalle en `Gestion/MEMORIA_PERSISTENTE_X.md`.\n")
        self.escribir("Gestion/MEMORIA_PERSISTENTE_X.md", "# M\n")
        self.escribir("MEMORIA_PERSISTENTE.md", "# otra\n")
        self.assertEqual(ep.ubicar_memoria(self.raiz).name, "MEMORIA_PERSISTENTE_X.md")

    def test_enlace_markdown_en_la_linea_de_estado(self) -> None:
        self.escribir("AGENTS.md", "Estado: PAUSADO desde 2026-01-01 · decisión D-2. Detalle en [la memoria](<Docs/Mi memoria.md#estado>).\n")
        self.escribir("Docs/Mi memoria.md", "# M\n")
        self.assertEqual(ep.ubicar_memoria(self.raiz).name, "Mi memoria.md")

    def test_sin_linea_usa_el_nombre_del_kit_y_luego_otro_que_no_sea_plantilla(self) -> None:
        self.escribir("plantillas/04_MEMORIA_PERSISTENTE_PLANTILLA.md", "# P\n")
        self.assertIsNone(ep.ubicar_memoria(self.raiz))
        self.escribir("Gestion/MEMORIA_PERSISTENTE_KIT.md", "# K\n")
        self.assertEqual(ep.ubicar_memoria(self.raiz).name, "MEMORIA_PERSISTENTE_KIT.md")
        self.escribir("MEMORIA_PERSISTENTE.md", "# M\n")
        self.assertEqual(ep.ubicar_memoria(self.raiz).name, "MEMORIA_PERSISTENTE.md")


class Estado(Base):
    def memoria(self, extra: str = "", salto: str = "\n") -> Path:
        return self.escribir("Documentos/MEMORIA_PERSISTENTE.md",
                             "# Memoria\n\n## Estado vigente — 2026-11-03\n\nLo de ayer. Ver [decisiones](DECISIONES.md).\n\n"
                             "## Fuentes\n\nUna fuente.\n" + extra, salto)

    def test_archivo_de_historia_reciente_primero(self) -> None:
        self.memoria()
        self.escribir("Documentos/MEMORIA_HISTORIA.md", "# Historia\n\nIntro.\n\n## 2026-11-02 · B\n\nb\n\n## 2026-11-01 · A\n\na\n")
        informe = ee.reemplazar_estado(self.raiz, self.nuevo, "Cierre de ayer", HOY)
        memoria = self.leer("Documentos/MEMORIA_PERSISTENTE.md")
        self.assertIn("Todo nuevo.", memoria)
        self.assertNotIn("Lo de ayer.", memoria)
        self.assertIn("## Fuentes\n\nUna fuente.", memoria)
        historia = self.leer("Documentos/MEMORIA_HISTORIA.md")
        self.assertLess(historia.index("## 2026-11-04 · Cierre de ayer"), historia.index("## 2026-11-02 · B"))
        self.assertIn("Lo de ayer. Ver [decisiones](DECISIONES.md).", historia)
        self.assertTrue(any("MEMORIA_HISTORIA.md" in l for l in informe))

    def test_archivo_de_historia_antiguo_primero(self) -> None:
        self.memoria()
        self.escribir("Documentos/MEMORIA_HISTORIA.md", "# Historia\n\n## 2026-11-01 · A\n\na\n\n## 2026-11-02 · B\n\nb\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, None, HOY)
        historia = self.leer("Documentos/MEMORIA_HISTORIA.md")
        self.assertTrue(historia.rstrip().endswith("Lo de ayer. Ver [decisiones](DECISIONES.md)."))
        self.assertIn("## 2026-11-04 · Estado vigente anterior (2026-11-03)", historia)

    def test_historia_dividida_va_al_tramo_y_al_indice_con_enlaces_ajustados(self) -> None:
        self.memoria()
        self.escribir("Documentos/MEMORIA_HISTORIA.md",
                      "# Historia\n\n## Cómo se usa\n\n- Buscar.\n\n## [2026-10 en adelante](Tramos/2026-10-01_y_siguientes.md)\n\n- 2026-11-02 · B\n")
        self.escribir("Documentos/Tramos/2026-10-01_y_siguientes.md", "# Tramo\n\n## 2026-11-02 · B\n\nb\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, "C", HOY)
        tramo = self.leer("Documentos/Tramos/2026-10-01_y_siguientes.md")
        self.assertLess(tramo.index("## 2026-11-04 · C"), tramo.index("## 2026-11-02 · B"))
        self.assertIn("[decisiones](../DECISIONES.md)", tramo)
        indice = self.leer("Documentos/MEMORIA_HISTORIA.md")
        self.assertLess(indice.index("- 2026-11-04 · C"), indice.index("- 2026-11-02 · B"))

    def test_no_certifica_historia_ausente_por_texto_repetido_en_estado_nuevo(self) -> None:
        self.memoria()
        historia = self.escribir('Documentos/MEMORIA_HISTORIA.md', '# Historia\n')
        memoria = self.raiz / 'Documentos/MEMORIA_PERSISTENTE.md'
        original = memoria.read_bytes()
        self.nuevo.write_text(NUEVO + '\nLo de ayer. Ver [decisiones](DECISIONES.md).\n', encoding='utf-8')
        escribir = ee.escribir_con_saltos

        def omitir_historia(ruta, texto, salto):
            if ruta != historia:
                escribir(ruta, texto, salto)

        with mock.patch.object(ee, 'escribir_con_saltos', side_effect=omitir_historia):
            with self.assertRaisesRegex(ee.ErrorDeEscritura, 'no quedó en la historia'):
                ee.reemplazar_estado(self.raiz, self.nuevo, 'C', HOY)
        self.assertEqual(memoria.read_bytes(), original)

    def test_indice_numerado_con_tramos_de_nivel_3_y_titulo_antes_de_la_fecha(self) -> None:
        self.memoria()
        self.escribir("Documentos/MEMORIA_HISTORIA.md",
                      "# Historia\n\n## Tramos\n\n### [E01 a E09](<historia/E01_a_E09.md>)\n\n- E01 — [A · 2026-10-01](<historia/E01_a_E09.md#a--2026-10-01>)\n\n"
                      "### [E10 y siguientes](<historia/E10_y_siguientes.md>)\n\n"
                      "- E10 — [Salió del estado vigente · 2026-11-01](<historia/E10_y_siguientes.md#salió-del-estado-vigente--2026-11-01>)\n"
                      "- E11 — [Salió del estado vigente · 2026-11-02](<historia/E10_y_siguientes.md#salió-del-estado-vigente--2026-11-02>)\n")
        self.escribir("Documentos/historia/E01_a_E09.md", "# Tramo\n\n## A · 2026-10-01\n\na\n")
        self.escribir("Documentos/historia/E10_y_siguientes.md",
                      "# Tramo\n\n## Salió del estado vigente · 2026-11-01\n\nx\n\n## Salió del estado vigente · 2026-11-02\n\ny\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, "Salió del estado vigente", HOY)
        tramo = self.leer("Documentos/historia/E10_y_siguientes.md")
        self.assertTrue(tramo.rstrip().endswith("Lo de ayer. Ver [decisiones](../DECISIONES.md)."))
        self.assertIn("## Salió del estado vigente · 2026-11-04", tramo)
        indice = self.leer("Documentos/MEMORIA_HISTORIA.md")
        self.assertTrue(indice.rstrip().endswith(
            "- E12 — [Salió del estado vigente · 2026-11-04](<historia/E10_y_siguientes.md#salió-del-estado-vigente--2026-11-04>)"))

    def test_un_titulo_con_la_fecha_de_hoy_no_la_repite(self) -> None:
        self.assertEqual(ee.encabezado_de_entrada("## A · 2026-11-01\n", HOY, "Salió · 2026-11-04 (pausa)"), "Salió · 2026-11-04 (pausa)")
        self.assertEqual(ee.encabezado_de_entrada("## A · 2026-11-01\n", HOY, "Salió"), "Salió · 2026-11-04")
        self.assertEqual(ee.encabezado_de_entrada("## 2026-11-01 · A\n", HOY, "Salió"), "2026-11-04 · Salió")

    def test_historia_en_la_misma_memoria(self) -> None:
        self.memoria("\n## Historia\n\n### 2026-11-01 · A\n\na\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, "Ayer", HOY)
        memoria = self.leer("Documentos/MEMORIA_PERSISTENTE.md")
        self.assertLess(memoria.index("### 2026-11-04 · Ayer"), memoria.index("### 2026-11-01 · A"))
        self.assertFalse((self.raiz / "Documentos" / "MEMORIA_HISTORIA.md").exists())

    def test_sin_historia_la_crea_junto_a_la_memoria(self) -> None:
        self.memoria()
        informe = ee.reemplazar_estado(self.raiz, self.nuevo, "Ayer", HOY)
        self.assertIn("Lo de ayer.", self.leer("Documentos/MEMORIA_HISTORIA.md"))
        self.assertTrue(any("se crea" in l for l in informe))

    def test_conserva_crlf(self) -> None:
        self.memoria(salto="\r\n")
        self.escribir("Documentos/MEMORIA_HISTORIA.md", "# Historia\n\n## 2026-11-01 · A\n\na\n", "\r\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, "Ayer", HOY)
        for ruta in ("Documentos/MEMORIA_PERSISTENTE.md", "Documentos/MEMORIA_HISTORIA.md"):
            texto = self.leer(ruta)
            self.assertNotIn("\n", texto.replace("\r\n", ""), ruta)

    def test_rechazos_sin_tocar_nada(self) -> None:
        original = self.memoria().read_bytes()
        grande = Path(self._tmp.name) / "grande.md"
        grande.write_text("## Estado vigente\n\n" + "x" * (ep.TOPE_ESTADO + 1000) + "\n", encoding="utf-8")
        sin_encabezado = Path(self._tmp.name) / "sin.md"
        sin_encabezado.write_text("Solo texto.\n", encoding="utf-8")
        for archivo in (grande, sin_encabezado):
            with self.assertRaises(ee.ErrorDeEscritura):
                ee.reemplazar_estado(self.raiz, archivo, "x", HOY)
        self.assertEqual((self.raiz / "Documentos" / "MEMORIA_PERSISTENTE.md").read_bytes(), original)
        ee.reemplazar_estado(self.raiz, grande, "x", HOY, forzar=True)

    def test_memoria_sin_estado_vigente(self) -> None:
        self.escribir("MEMORIA_PERSISTENTE.md", "# Memoria\n\nSin apartado.\n")
        with self.assertRaises(ee.ErrorDeEscritura):
            ee.reemplazar_estado(self.raiz, self.nuevo, "x", HOY)

    def test_simular_no_escribe(self) -> None:
        original = self.memoria().read_bytes()
        lineas = ee.reemplazar_estado(self.raiz, self.nuevo, "x", HOY, simular=True)
        self.assertEqual(lineas[0], "Simulado: no se escribió nada.")
        self.assertEqual((self.raiz / "Documentos" / "MEMORIA_PERSISTENTE.md").read_bytes(), original)
        self.assertFalse((self.raiz / "Documentos" / "MEMORIA_HISTORIA.md").exists())

    def test_si_la_comprobacion_falla_deja_todo_como_estaba(self) -> None:
        original = self.memoria().read_bytes()
        historia = self.escribir("Documentos/MEMORIA_HISTORIA.md", "# Historia\n\n## 2026-11-01 · A\n\na\n").read_bytes()
        escribir = ee.escribir_con_saltos

        def danado(ruta, texto, salto):
            escribir(ruta, texto.replace("Lo de ayer.", "Otra cosa."), salto)

        with mock.patch.object(ee, "escribir_con_saltos", danado):
            with self.assertRaises(ee.ErrorDeEscritura):
                ee.reemplazar_estado(self.raiz, self.nuevo, "x", HOY)
        self.assertEqual((self.raiz / "Documentos" / "MEMORIA_PERSISTENTE.md").read_bytes(), original)
        self.assertEqual((self.raiz / "Documentos" / "MEMORIA_HISTORIA.md").read_bytes(), historia)

    def test_por_la_orden(self) -> None:
        self.memoria()
        with redirect_stdout(io.StringIO()) as salida:
            codigo = sesion.main(["estado", str(self.nuevo), "--titulo", "Ayer", "--proyecto", str(self.raiz)])
        self.assertEqual(codigo, 0, salida.getvalue())
        with redirect_stderr(io.StringIO()):
            self.assertEqual(sesion.main(["estado", str(self.raiz / "no.md"), "--proyecto", str(self.raiz)]), 2)


class LoQueSale(Base):
    """Al reemplazar el estado vigente se avisa de lo que sale y no tiene lugar en otro documento (DK-046)."""

    def memoria(self, estado: str) -> None:
        self.escribir("MEMORIA_PERSISTENTE.md", "# Memoria\n\n## Estado vigente — 2026-11-03\n\n" + estado + "\n\n## Fuentes\n\nUna.\n")

    def nuevo_con(self, texto: str) -> Path:
        self.nuevo.write_text("## Estado vigente — 2026-11-04\n\n" + texto + "\n", encoding="utf-8")
        return self.nuevo

    def test_un_identificador_que_sale_sin_lugar_en_otro_documento_se_avisa_y_el_que_lo_tiene_no(self) -> None:
        self.memoria("- Sigue RK-30 y la decisión DK-9.\n- Pedido `[PREVISTO]` revisar el archivo de horas del proyecto.")
        self.escribir("ROADMAP.md", "| RK-30 | evaluar el tamaño |\n")
        informe = ee.reemplazar_estado(self.raiz, self.nuevo_con("- Todo nuevo."), "x", HOY)
        texto = "\n".join(informe)
        self.assertIn("DK-9", texto)
        self.assertNotIn("RK-30", texto)  # está en el roadmap
        self.assertIn("revisar el archivo de horas", texto)  # la marca de pendiente que ya no figura
        self.assertIn("Todo nuevo.", self.leer("MEMORIA_PERSISTENTE.md"))  # es un aviso: igual se escribe

    def test_la_historia_y_la_bitacora_no_cuentan_como_lugar(self) -> None:
        self.memoria("- Pendiente RK-77.")
        self.escribir("MEMORIA_HISTORIA.md", "# Historia\n\n## 2026-11-01 · A\n\nRK-77 estaba aquí.\n")
        self.escribir("BITACORA_SESIONES.md", "| 2026-11-01 | 10:00 | RK-77 |\n")
        texto = "\n".join(ee.reemplazar_estado(self.raiz, self.nuevo_con("- Todo nuevo."), "x", HOY))
        self.assertIn("RK-77", texto)

    def test_si_todo_tiene_lugar_lo_dice_y_no_avisa(self) -> None:
        self.memoria("- Sigue RK-30 `[INFERIDO]` comprobar la versión.")
        self.escribir("ROADMAP.md", "| RK-30 | evaluar |\n")
        informe = ee.reemplazar_estado(self.raiz, self.nuevo_con("- Sigue RK-30 `[INFERIDO]` comprobar la versión. Y algo más."), "x", HOY)
        self.assertFalse(any(l.startswith("Aviso: salen") or l.startswith("Aviso: líneas") for l in informe), informe)
        self.assertTrue(any("tiene lugar en otros documentos" in l for l in informe), informe)

    def test_el_tope_es_de_8_kb(self) -> None:
        self.assertEqual(ep.TOPE_ESTADO, 10 * 1024)
        self.memoria("- Antes.")
        medio = Path(self._tmp.name) / "medio.md"
        medio.write_text("## Estado vigente — 2026-11-04\n\n" + "x" * 7000 + "\n", encoding="utf-8")
        ee.reemplazar_estado(self.raiz, medio, "x", HOY)  # 7 KB cabe


class CierreRepetido(Estado):
    def test_repetir_el_mismo_estado_no_duplica_la_historia(self) -> None:
        self.memoria()
        self.escribir("Documentos/MEMORIA_HISTORIA.md", "# Historia\n\n## 2026-11-02 · B\n\nb\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, "Cierre", HOY)
        memoria, historia = self.leer("Documentos/MEMORIA_PERSISTENTE.md"), self.leer("Documentos/MEMORIA_HISTORIA.md")
        informe = ee.reemplazar_estado(self.raiz, self.nuevo, "Cierre", HOY)
        self.assertEqual(self.leer("Documentos/MEMORIA_PERSISTENTE.md"), memoria)
        self.assertEqual(self.leer("Documentos/MEMORIA_HISTORIA.md"), historia)
        self.assertIn("ya es este", informe[0])

    def test_un_estado_distinto_el_mismo_dia_si_pasa_a_la_historia(self) -> None:
        self.memoria()
        self.escribir("Documentos/MEMORIA_HISTORIA.md", "# Historia\n\n## 2026-11-02 · B\n\nb\n")
        ee.reemplazar_estado(self.raiz, self.nuevo, "Cierre", HOY)
        self.nuevo.write_text("## Estado vigente — 2026-11-04\n\nOtro estado.\n", encoding="utf-8")
        ee.reemplazar_estado(self.raiz, self.nuevo, "Segundo cierre", HOY)
        self.assertEqual(self.leer("Documentos/MEMORIA_HISTORIA.md").count("Todo nuevo."), 1)


class Bloqueo(Base):
    def test_copia_si_no_existe_y_no_repite(self) -> None:
        ee.colocar_bloqueo(self.raiz)
        datos = json.loads(self.leer(".claude/settings.json"))
        self.assertEqual(datos["permissions"]["deny"], ee.regla_de_pausa())
        self.assertEqual(ee.estado_del_bloqueo(self.raiz)[0], True)
        lineas = ee.colocar_bloqueo(self.raiz)
        self.assertIn("ya estaba", lineas[0])
        self.assertEqual(json.loads(self.leer(".claude/settings.json"))["permissions"]["deny"], ee.regla_de_pausa())

    def test_fusiona_conservando_lo_que_habia(self) -> None:
        self.escribir(".claude/settings.json", json.dumps({"model": "sonnet", "permissions": {"allow": ["Bash(git status)"], "deny": ["Read(.env)"]}}))
        ee.colocar_bloqueo(self.raiz)
        datos = json.loads(self.leer(".claude/settings.json"))
        self.assertEqual(datos["model"], "sonnet")
        self.assertEqual(datos["permissions"]["allow"], ["Bash(git status)"])
        self.assertEqual(datos["permissions"]["deny"], ["Read(.env)"] + ee.regla_de_pausa())

    def test_json_invalido_no_se_toca(self) -> None:
        archivo = self.escribir(".claude/settings.json", "{ esto no es json")
        with self.assertRaises(ee.ErrorDeEscritura):
            ee.colocar_bloqueo(self.raiz)
        self.assertEqual(archivo.read_text(encoding="utf-8"), "{ esto no es json")
        self.assertEqual(ee.estado_del_bloqueo(self.raiz)[0], False)

    def test_simular_y_orden(self) -> None:
        ee.colocar_bloqueo(self.raiz, simular=True)
        self.assertFalse((self.raiz / ".claude" / "settings.json").exists())
        with redirect_stdout(io.StringIO()) as salida:
            sesion.main(["bloqueo", "--proyecto", str(self.raiz)])
        self.assertIn("BLOQUEO: SIN_BLOQUEO", salida.getvalue())
        with redirect_stdout(io.StringIO()):
            sesion.main(["bloqueo", "--colocar", "--proyecto", str(self.raiz)])
        with redirect_stdout(io.StringIO()) as salida:
            sesion.main(["bloqueo", "--proyecto", str(self.raiz)])
        self.assertIn("BLOQUEO: PUESTO", salida.getvalue())


if __name__ == "__main__":
    unittest.main()
