"""Pruebas del barrido de restos de la ruta antigua: dentro de la mudanza copiando y como orden suelta sobre una mudanza ya hecha."""

from __future__ import annotations

import io
import re
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import mover_carpeta as mc  # noqa: E402
import mover_proyecto as mp  # noqa: E402
import mudanza_verificada as mv  # noqa: E402
import restos_de_ruta as rr  # noqa: E402
from mover_carpeta import ErrorDeUso  # noqa: E402
from test_enlaces_relativos import Base as BaseArbol  # noqa: E402
from test_mudanza_verificada import BaseCopia  # noqa: E402


class PruebasLaMudanzaNoSeDaPorCompletaConRestos(BaseCopia):
    def anadir(self, carpeta: Path, relativa: str, contenido: str | bytes) -> Path:
        destino = carpeta / relativa
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(contenido if isinstance(contenido, bytes) else contenido.encode("utf-8"))
        for orden in (["add", "-A"], ["commit", "-q", "-m", f"agrega {relativa}"]):
            subprocess.run(["git", "-C", str(carpeta), "-c", "user.name=t", "-c", "user.email=t@t", *orden], check=True, capture_output=True)
        return destino

    def restos(self) -> list[dict]:
        return json.loads((self.ultimo_registro() / "restos.json").read_text(encoding="utf-8"))

    def test_el_enlace_relativo_de_un_vecino_hacia_lo_que_se_fue_se_reescribe_y_la_mudanza_queda_completa(self) -> None:
        self.anadir(self.vecino, "docs/x.md", "Ver [el kit](../../ChatGPT/Kit/AGENTS.md) y [A](../../ChatGPT/Proyecto%20A/AGENTS.md).\n")
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        escrito = (self.vecino / "docs" / "x.md").read_text(encoding="utf-8")
        self.assertEqual(escrito, "Ver [el kit](../../Kit/AGENTS.md) y [A](../../Proyecto%20A/AGENTS.md).\n")
        self.assertTrue((self.vecino / "docs" / "../../Kit/AGENTS.md").resolve().is_file())
        self.assertEqual(self.resultado()["estado"], "COMPLETA")
        self.assertEqual(self.restos(), [])
        self.assertIn("Barrido de restos de la ruta antigua: ninguno.", "\n".join(informe))

    def test_el_enlace_de_un_proyecto_movido_hacia_afuera_se_recalcula_solo_en_la_copia(self) -> None:
        # En ChatGPT/Proyecto A/docs, tres niveles arriba es Proyectos IA; ya en Proyectos IA son dos.
        self.anadir(self.a, "docs/y.md", "[v](../../../Vecino/AGENTS.md) [k](../../Kit/AGENTS.md)\n")
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertEqual((self.raiz / "Proyecto A" / "docs" / "y.md").read_text(encoding="utf-8"), "[v](../../Vecino/AGENTS.md) [k](../../Kit/AGENTS.md)\n")
        self.assertEqual((self.a / "docs" / "y.md").read_text(encoding="utf-8"), "[v](../../../Vecino/AGENTS.md) [k](../../Kit/AGENTS.md)\n")
        self.assertEqual(self.restos(), [])

    def test_un_enlace_que_el_barrido_no_pudo_arreglar_deja_la_mudanza_incompleta_y_el_original_sin_borrar(self) -> None:
        # Un enlace a un archivo que existe en el original pero que no se copió: no hay a dónde apuntarlo.
        self.anadir(self.vecino, "docs/z.md", "[roto](../../ChatGPT/Kit/AGENTS.md)\n")
        original = mv.mp.planear
        def sin_enlaces(*args, **kwargs):  # noqa: E306
            plan = original(*args, **kwargs)
            plan.cambios = {r: v for r, v in plan.cambios.items() if r.name != "z.md"}  # simula una reescritura que no llegó
            return plan
        from unittest import mock
        with mock.patch.object(mv.mp, "planear", side_effect=sin_enlaces):
            informe, codigo = self.copiar()
        self.assertEqual(codigo, 1)
        self.assertEqual(self.resultado()["estado"], "INCOMPLETA")
        clases = [r["clase"] for r in self.restos()]
        self.assertIn("enlace_roto", clases)
        self.assertIn("sin resolver", "\n".join(informe))
        with self.assertRaises(ErrorDeUso):
            mv.borrar_original(self.ultimo_registro(), aplicar=True)
        self.assertTrue(self.contenedora.is_dir())

    def test_una_ruta_absoluta_ambigua_bloquea_y_se_dice_donde_esta(self) -> None:
        self.anadir(self.vecino, "notas.md", f"Mira {self.contenedora} nuevo para el detalle\n")
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 1)
        self.assertEqual(self.resultado()["estado"], "INCOMPLETA")
        bloquea = [r for r in self.restos() if r["clase"] == "ruta_absoluta_sin_reescribir"]
        self.assertEqual([(r["proyecto"], r["archivo"], r["linea"]) for r in bloquea], [("Vecino", "notas.md", 1)])
        self.assertIn("Vecino/notas.md:1", "\n".join(informe))

    def test_lo_historico_y_lo_que_git_ignora_se_informan_pero_no_bloquean(self) -> None:
        self.anadir(self.a, "docs/historico/corte.md", f"Ruta de entonces: {self.kit}\\x.md\n")
        self.anadir(self.a, ".gitignore", "salidas/\n")
        ignorado = self.a / "salidas" / "log.txt"
        ignorado.parent.mkdir()
        ignorado.write_text(f"corrió en {self.kit}\\bin\n", encoding="utf-8")
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertEqual(self.resultado()["estado"], "COMPLETA")
        clases = sorted(r["clase"] for r in self.restos())
        self.assertEqual(clases, ["historica", "ignorada_por_git"])
        self.assertEqual((self.raiz / "Proyecto A" / "salidas" / "log.txt").read_text(encoding="utf-8"), f"corrió en {self.kit}\\bin\n")  # no se reescribe

    def test_un_registro_log_o_patch_con_la_ruta_se_informa_sin_reescribirlo_ni_bloquear(self) -> None:
        self.anadir(self.vecino, "logs/transferencia.log", f"$kit='{self.kit}'\n")
        self.anadir(self.vecino, "logs/cambio.patch", f"*** Update File: {str(self.kit).replace(chr(92), '/')}/README.md\n")
        self.anadir(self.vecino, "datos.xyz", f"ruta {self.kit}\n")  # una extensión desconocida que no es un registro sí bloquea
        informe, codigo = self.copiar()
        self.assertEqual(self.resultado()["estado"], "INCOMPLETA", informe)
        clases = sorted((r["archivo"], r["clase"]) for r in self.restos())
        self.assertEqual(clases, [("datos.xyz", "extension_desconocida"), ("logs/cambio.patch", "registro"), ("logs/transferencia.log", "registro")])
        self.assertEqual((self.vecino / "logs" / "transferencia.log").read_text(encoding="utf-8"), f"$kit='{self.kit}'\n")

    def test_un_documento_comprimido_con_la_ruta_se_informa_a_mano_y_no_bloquea(self) -> None:
        archivo = self.a / "informe.docx"
        with zipfile.ZipFile(archivo, "w") as z:
            z.writestr("word/_rels/document.xml.rels", f'<Relationship Target="file:///{str(self.kit).replace(chr(92), "/")}/x.md"/>')
        self.anadir(self.a, "dummy.txt", "x")
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertEqual([(r["archivo"], r["clase"]) for r in self.restos()], [("informe.docx", "binario_con_ruta")])


class PruebasLaPrevisionDeRestosAntesDeCopiar(BaseCopia):
    """RK-109: la comprobación dice, sin copiar nada, los restos que la mudanza dejaría."""

    anadir = PruebasLaMudanzaNoSeDaPorCompletaConRestos.anadir
    restos = PruebasLaMudanzaNoSeDaPorCompletaConRestos.restos

    def preparar_un_caso_con_de_todo(self) -> None:
        self.anadir(self.vecino, "docs/x.md", "Ver [el kit](../../ChatGPT/Kit/AGENTS.md).\n")          # se reescribe: no deja resto
        self.anadir(self.a, "docs/y.md", "[v](../../../Vecino/AGENTS.md) [k](../../Kit/AGENTS.md)\n")  # se recalcula: no deja resto
        self.anadir(self.vecino, "notas.md", f"Mira {self.contenedora} nuevo para el detalle\n")         # ambigua: bloquea
        self.anadir(self.vecino, "datos.xyz", f"ruta {self.kit}\n")                                      # extensión desconocida: bloquea
        self.anadir(self.vecino, "logs/t.log", f"$kit='{self.kit}'\n")                                  # registro: se informa
        self.anadir(self.a, "docs/historico/corte.md", f"Ruta de entonces: {self.kit}\\x.md\n")        # histórica: se informa

    def clave(self, restos: list[dict]) -> list[tuple[str, str, int, str]]:
        return sorted((r["proyecto"], r["archivo"], r["linea"], r["clase"]) for r in restos)

    def test_lo_previsto_antes_de_copiar_es_lo_que_deja_la_mudanza(self) -> None:
        self.preparar_un_caso_con_de_todo()
        informe, codigo = self.correr(modo="copiar", comprobar_uso=True)
        texto = "\n".join(informe)
        self.assertIn("Previsión de restos de la ruta antigua tras copiar", texto)
        self.assertEqual(codigo, 0)
        self.assertTrue(informe[-1].startswith("LISTO_PARA_MOVER: NO (la mudanza dejaría 2 referencias a la ruta antigua sin resolver"), informe[-1])
        self.assertIn("[ruta_absoluta_sin_reescribir] Vecino/notas.md:1", texto)
        self.assertIn("[extension_desconocida] Vecino/datos.xyz:1", texto)
        previstos = rr.buscar([(c, d) for _, c, d in mc.carpetas_a_reescribir(mc.plan_de_movimiento(Path(self.antes), Path(self.despues), True), Path(self.antes), Path(self.despues), False)],
                              [(self.antes, self.despues)], False, prever=True, base=(self.antes, self.despues))
        self.copiar()
        self.assertEqual(self.clave(previstos), self.clave(self.restos()))
        self.assertEqual(len(previstos), 4)

    def test_la_prevision_avisa_de_cada_proyecto_que_revisa(self) -> None:
        avisos: list[str] = []
        self.correr(modo="copiar", comprobar_uso=True, avance=avisos.append)
        self.assertEqual(sorted(avisos), ["Kit", "Proyecto A", "Proyecto B", "Vecino"])

    def test_la_prevision_no_escribe_nada(self) -> None:
        self.preparar_un_caso_con_de_todo()
        antes_del_arbol = {str(p.relative_to(self.base)): p.read_bytes() for p in self.base.rglob("*") if p.is_file() and ".git" not in p.parts}
        self.correr(modo="copiar", comprobar_uso=True)
        self.assertEqual({str(p.relative_to(self.base)): p.read_bytes() for p in self.base.rglob("*") if p.is_file() and ".git" not in p.parts}, antes_del_arbol)

    def test_sin_restos_la_comprobacion_sigue_diciendo_que_esta_lista(self) -> None:
        self.anadir(self.vecino, "docs/x.md", "Ver [el kit](../../ChatGPT/Kit/AGENTS.md).\n")
        informe, _ = self.correr(modo="copiar", comprobar_uso=True)
        self.assertIn("Barrido de restos de la ruta antigua: ninguno.", "\n".join(informe))
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")


class PruebasRevisarYRepararLasRutasDeUnaMudanzaDesdeSuRegistro(BaseCopia):
    """RK-112: lo que hace la pestaña «Mover carpeta» del instalador con el registro de una mudanza ya hecha."""

    anadir = PruebasLaMudanzaNoSeDaPorCompletaConRestos.anadir

    def mudanza_con_un_enlace_sin_reescribir(self) -> None:
        self.anadir(self.vecino, "docs/z.md", "[roto](../../ChatGPT/Kit/AGENTS.md)\n")
        original = mv.mp.planear

        def sin_enlaces(*args, **kwargs):
            plan = original(*args, **kwargs)
            plan.cambios = {r: v for r, v in plan.cambios.items() if r.name != "z.md"}  # una reescritura que no llegó
            return plan
        from unittest import mock
        with mock.patch.object(mv.mp, "planear", side_effect=sin_enlaces):
            _, codigo = self.copiar()
        self.assertEqual(codigo, 1)
        self.assertEqual(self.resultado()["estado"], "INCOMPLETA")

    def test_revisar_solo_lee_y_dice_que_quedan_restos(self) -> None:
        self.mudanza_con_un_enlace_sin_reescribir()
        antes = (self.vecino / "docs" / "z.md").read_bytes()
        informe, codigo = mc.revisar_restos(self.ultimo_registro(), False, self.home)
        self.assertEqual(codigo, 0)
        self.assertEqual(informe[-1], "REVISION_DE_RUTAS: CON_RESTOS")
        self.assertIn("solo lectura", informe[0])
        self.assertIn("[enlace_roto] Vecino/docs/z.md:1", "\n".join(informe))
        self.assertEqual((self.vecino / "docs" / "z.md").read_bytes(), antes)

    def test_reparar_reescribe_con_respaldo_y_deja_la_mudanza_sin_restos(self) -> None:
        self.mudanza_con_un_enlace_sin_reescribir()
        informe, _ = mc.revisar_restos(self.ultimo_registro(), True, self.home)
        self.assertEqual(informe[-1], "REVISION_DE_RUTAS: CON_RESTOS")  # el vecino quedó con la reescritura de la mudanza sin guardar en Git
        self.assertIn("tiene cambios sin guardar en Git; no se toca", "\n".join(informe))
        self.assertEqual((self.vecino / "docs" / "z.md").read_text(encoding="utf-8"), "[roto](../../ChatGPT/Kit/AGENTS.md)\n")
        informe, _ = mc.revisar_restos(self.ultimo_registro(), True, self.home, forzar=True)
        self.assertEqual(informe[-1], "REVISION_DE_RUTAS: SIN_RESTOS", informe)
        self.assertEqual((self.vecino / "docs" / "z.md").read_text(encoding="utf-8"), "[roto](../../Kit/AGENTS.md)\n")
        respaldos = list((self.home / ".kit-universal" / "respaldos").glob("*/restos/Vecino/docs/z.md"))
        self.assertEqual(len(respaldos), 1)
        self.assertEqual(respaldos[0].read_text(encoding="utf-8"), "[roto](../../ChatGPT/Kit/AGENTS.md)\n")

    def test_una_mudanza_limpia_dice_sin_restos_y_un_registro_que_no_es_falla(self) -> None:
        _, codigo = self.copiar()
        self.assertEqual(codigo, 0)
        informe, _ = mc.revisar_restos(self.ultimo_registro(), False, self.home)
        self.assertEqual(informe[-1], "REVISION_DE_RUTAS: SIN_RESTOS")
        with self.assertRaises(ErrorDeUso):
            mc.revisar_restos(self.base, False, self.home)

    def test_la_orden_de_linea_de_comandos_lo_hace_y_sale_con_2_si_el_registro_no_sirve(self) -> None:
        self.copiar()
        with redirect_stdout(io.StringIO()) as salida:
            self.assertEqual(mc.main(["--revisar-restos", str(self.ultimo_registro())]), 0)
        self.assertIn("REVISION_DE_RUTAS: SIN_RESTOS", salida.getvalue())
        with redirect_stderr(io.StringIO()):
            self.assertEqual(mc.main(["--revisar-restos", str(self.base)]), 2)

    def test_la_revision_cuenta_los_proyectos_mientras_barre(self) -> None:
        self.copiar()
        lineas: list[str] = []
        informe, _ = mc.revisar_restos(self.ultimo_registro(), False, self.home, avance=lineas.append)
        proyectos = int(re.search(r"\((\d+) proyectos revisados", informe[0]).group(1))
        self.assertGreater(proyectos, 0)
        self.assertEqual(len(lineas), proyectos)
        self.assertTrue(lineas[0].startswith(f"Revisando 1 de {proyectos}: "), lineas)
        self.assertTrue(lineas[-1].startswith(f"Revisando {proyectos} de {proyectos}: "), lineas)
        with redirect_stdout(io.StringIO()) as salida:
            mc.main(["--revisar-restos", str(self.ultimo_registro())])
        self.assertIn(f"Revisando 1 de {proyectos}: ", salida.getvalue())


class PruebasLaOrdenSueltaSobreUnaMudanzaYaHecha(BaseArbol):
    def hacer_la_mudanza(self) -> None:
        for hijo in list(self.contenedora.iterdir()):
            shutil.move(str(hijo), str(self.raiz / hijo.name))
        self.contenedora.rmdir()

    def correr(self, *argumentos: str) -> tuple[int, str]:
        salida, error = io.StringIO(), io.StringIO()
        with redirect_stdout(salida), redirect_stderr(error):
            codigo = rr.main([str(self.contenedora), str(self.raiz), str(self.raiz), *argumentos])
        return codigo, salida.getvalue() + error.getvalue()

    def test_audita_en_solo_lectura_y_dice_que_hay_un_enlace_roto(self) -> None:
        self.entrada.write_text("[i](../../../ChatGPT/Web%20Tecno/INICIO.md)\n", encoding="utf-8")
        self.hacer_la_mudanza()
        antes = self.entrada.read_bytes()
        salida_json = self.base / "restos.json"
        codigo, texto = self.correr("--json", str(salida_json))
        self.assertEqual(codigo, 1, texto)
        self.assertIn("1 enlace_roto", texto)
        self.assertIn("Vecino/docs/entradas/X.md:1", texto)
        self.assertEqual(json.loads(salida_json.read_text(encoding="utf-8"))[0]["clase"], "enlace_roto")
        self.assertEqual(self.entrada.read_bytes(), antes)

    def test_un_enlace_que_ya_estaba_roto_antes_de_la_mudanza_no_se_cuenta(self) -> None:
        self.entrada.write_text("[nunca existio](../../../ChatGPT/Web%20Tecno/no-existe.md) [local](sources/nada.md#parte)\n", encoding="utf-8")
        self.hacer_la_mudanza()
        codigo, texto = self.correr()
        self.assertEqual(codigo, 0, texto)
        self.assertIn("ninguno", texto)

    def test_repara_con_respaldo_y_despues_no_queda_nada(self) -> None:
        self.entrada.write_text("[i](../../../ChatGPT/Web%20Tecno/INICIO.md) y [k](../../../ChatGPT/Kit/README.md)\n", encoding="utf-8")
        self.hacer_la_mudanza()
        respaldo = self.base / "respaldo"
        codigo, texto = self.correr("--reparar", "--respaldo", str(respaldo))
        self.assertEqual(codigo, 0, texto)
        self.assertEqual(self.entrada.read_text(encoding="utf-8"), "[i](../../../Web%20Tecno/INICIO.md) y [k](../../../Kit/README.md)\n")
        self.assertIn("ninguno", texto)
        self.assertEqual((respaldo / "Vecino" / "docs" / "entradas" / "X.md").read_text(encoding="utf-8"),
                         "[i](../../../ChatGPT/Web%20Tecno/INICIO.md) y [k](../../../ChatGPT/Kit/README.md)\n")

    def test_un_proyecto_con_cambios_sin_guardar_no_se_toca_salvo_forzar(self) -> None:
        self.entrada.write_text("[k](../../../ChatGPT/Kit/README.md)\n", encoding="utf-8")
        carpeta = self.raiz / "Vecino"
        for orden in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "base"]):
            subprocess.run(["git", "-C", str(carpeta), "-c", "user.name=t", "-c", "user.email=t@t", *orden], check=True, capture_output=True)
        (carpeta / "README.md").write_text("cambio sin guardar\n", encoding="utf-8")
        self.hacer_la_mudanza()
        codigo, texto = self.correr("--reparar", "--respaldo", str(self.base / "r1"))
        self.assertEqual(codigo, 1, texto)
        self.assertIn("cambios sin guardar", texto)
        self.assertIn("ChatGPT", self.entrada.read_text(encoding="utf-8"))
        codigo, texto = self.correr("--reparar", "--forzar", "--respaldo", str(self.base / "r2"))
        self.assertEqual(codigo, 0, texto)
        self.assertEqual(self.entrada.read_text(encoding="utf-8"), "[k](../../../Kit/README.md)\n")

    def test_con_el_registro_de_la_mudanza_tambien_se_recalculan_los_enlaces_de_los_proyectos_movidos(self) -> None:
        nota = self.contenedora / "Web Tecno" / "docs" / "nota.md"
        nota.write_text("[v](../../../Vecino/README.md)\n", encoding="utf-8")
        self.hacer_la_mudanza()
        registro = self.base / "resultado.json"
        registro.write_text(json.dumps({"elementos": [{"origen": str(self.contenedora / n), "destino": str(self.raiz / n)} for n in ("Web Tecno", "Kit")]}), encoding="utf-8")
        codigo, texto = self.correr("--registro", str(registro), "--reparar", "--respaldo", str(self.base / "r"))
        self.assertEqual(codigo, 0, texto)
        self.assertEqual((self.raiz / "Web Tecno" / "docs" / "nota.md").read_text(encoding="utf-8"), "[v](../../Vecino/README.md)\n")

    def test_solo_repara_las_subcarpetas_pedidas_y_un_nombre_que_no_existe_se_rechaza(self) -> None:
        self.entrada.write_text("[k](../../../ChatGPT/Kit/README.md)\n", encoding="utf-8")
        otro = self.raiz / "Otro" / "docs"
        otro.mkdir(parents=True)
        (otro / "y.md").write_text("[k](../../ChatGPT/Kit/README.md)\n", encoding="utf-8")
        self.hacer_la_mudanza()
        codigo, texto = self.correr("--solo", "Vecino", "--reparar", "--respaldo", str(self.base / "r"))
        self.assertEqual(codigo, 0, texto)
        self.assertIn("../../../Kit/README.md", self.entrada.read_text(encoding="utf-8"))
        self.assertIn("ChatGPT", (otro / "y.md").read_text(encoding="utf-8"))  # no se pidió: no se tocó
        codigo, texto = self.correr("--solo", "NoExiste")
        self.assertEqual(codigo, 2, texto)

    def test_una_carpeta_que_no_existe_sale_con_2(self) -> None:
        salida, error = io.StringIO(), io.StringIO()
        with redirect_stdout(salida), redirect_stderr(error):
            codigo = rr.main([str(self.contenedora), str(self.raiz), str(self.base / "no existe")])
        self.assertEqual(codigo, 2)

    def test_cuando_la_ruta_nueva_contiene_a_la_antigua_no_cuenta_la_nueva_como_resto(self) -> None:
        patron_antiguo = rr.patron_de_la_ruta([(str(self.raiz), str(self.raiz / "Proyectos"))])
        patron_nuevo = rr.patron_de_la_ruta([(str(self.raiz), str(self.raiz / "Proyectos"))], True)
        s = os.sep
        self.assertTrue(rr.menciona_la_antigua(f"en {self.raiz}{s}Otro", patron_antiguo, patron_nuevo))
        self.assertFalse(rr.menciona_la_antigua(f"en {self.raiz}{s}Proyectos{s}Kit", patron_antiguo, patron_nuevo))

    def test_cuando_la_ruta_nueva_es_la_madre_de_la_antigua_la_antigua_si_cuenta(self) -> None:
        s = os.sep
        pares = [(str(self.contenedora), str(self.raiz))]  # el caso real: ChatGPT sube a Proyectos IA
        antigua, nueva = rr.patron_de_la_ruta(pares), rr.patron_de_la_ruta(pares, True)
        self.assertTrue(rr.menciona_la_antigua(f"en {self.contenedora}{s}Kit nuevo", antigua, nueva))
        self.assertFalse(rr.menciona_la_antigua(f"en {self.raiz}{s}Kit", antigua, nueva))


if __name__ == "__main__":
    unittest.main()
