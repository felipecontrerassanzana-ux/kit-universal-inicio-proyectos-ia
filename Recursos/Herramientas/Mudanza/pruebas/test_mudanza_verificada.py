"""Pruebas de la mudanza copiando y verificando, y del borrado del original, con árboles y un equipo falso temporales."""

from __future__ import annotations

import collections
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import copia_verificada as cv  # noqa: E402
import mover_carpeta as mc  # noqa: E402
import mudanza_verificada as mv  # noqa: E402
from test_mover_carpeta import Base  # noqa: E402


class BaseCopia(Base):
    def copiar(self, **opciones):
        return self.correr(aplicar=True, modo="copiar", **opciones)

    def ultimo_registro(self) -> Path:
        return sorted((self.base / "registros").iterdir())[-1]

    def resultado(self) -> dict:
        return json.loads((self.ultimo_registro() / "resultado.json").read_text(encoding="utf-8"))

    def hacer_fallar_la_copia(self):
        """Una copia que corrompe un byte de un archivo, sin que el copiador se entere."""
        original = cv.copiar_elemento

        def corrupta(origen, destino, registro=None):
            como = original(origen, destino, registro)
            if origen.name == "Proyecto A":
                f = destino / "AGENTS.md"
                datos = bytearray(f.read_bytes())
                datos[0] ^= 1
                mtime = f.stat().st_mtime_ns
                f.write_bytes(bytes(datos))
                os.utime(f, ns=(mtime, mtime))
            return como
        return mock.patch.object(cv, "copiar_elemento", side_effect=corrupta)

    def contenido_del_original(self) -> dict[str, bytes]:
        return {str(p.relative_to(self.contenedora)): p.read_bytes() for p in self.contenedora.rglob("*") if p.is_file()}


class PruebasMudanzaCompleta(BaseCopia):
    def test_copia_verifica_reescribe_solo_la_copia_y_deja_el_original_intacto(self) -> None:
        original = self.contenido_del_original()
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        texto = "\n".join(informe)
        self.assertIn("MUDANZA COMPLETA Y VERIFICADA", texto)
        self.assertIn("Idéntica:", texto)
        self.assertEqual(self.contenido_del_original(), original)  # el original, intacto
        nuevo_kit = str(self.raiz / "Kit")
        self.assertEqual((self.raiz / "Proyecto A" / "AGENTS.md").read_text(encoding="utf-8"),
                         f"Ruta: {self.raiz / 'Proyecto A'}\nKit: {nuevo_kit}\n")
        self.assertIn(str(self.kit), (self.a / "AGENTS.md").read_text(encoding="utf-8"))  # el original sigue con la ruta antigua
        self.assertEqual(self.vecino.joinpath("AGENTS.md").read_text(encoding="utf-8"), f"Usa el kit en {nuevo_kit}\n")
        self.assertEqual(self.reinstalaciones, [nuevo_kit.replace("\\", "/")])
        self.assertTrue(self.contenedora.is_dir())

    def test_el_registro_dice_todo(self) -> None:
        self.copiar()
        r = self.ultimo_registro()
        for nombre in ("informe.txt", "resultado.json", "verificacion.json", "verificacion-final.json", "reescrituras.jsonl", "reescrituras-vecinos.jsonl"):
            self.assertTrue((r / nombre).is_file(), nombre)
        manifiestos = sorted(p.name for p in (r / "manifiestos").iterdir())
        self.assertIn("origen-00-Kit.jsonl", manifiestos)
        self.assertTrue(any(n.startswith("copia-tras-reescribir-") for n in manifiestos))
        resultado = self.resultado()
        self.assertEqual((resultado["estado"], resultado["original_borrado"], resultado["modo"]), ("COMPLETA", False, "copiar"))
        reescrituras = [json.loads(l) for l in (r / "reescrituras.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(sorted(x["ruta"] for x in reescrituras), ["Kit/AGENTS.md", "Proyecto A/AGENTS.md", "Proyecto B/notas.md"])
        self.assertTrue(all(x["sha256_antes"] and x["sha256_despues"] and x["sha256_antes"] != x["sha256_despues"] for x in reescrituras))
        vecinos = [json.loads(l) for l in (r / "reescrituras-vecinos.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([v["vecino"] for v in vecinos], ["Vecino"])
        self.assertTrue((r / "vecinos-antes" / "Vecino" / "AGENTS.md").is_file())  # el respaldo del original del vecino
        self.assertIn("REGISTRO:", (r / "informe.txt").read_text(encoding="utf-8"))

    def test_el_historial_de_claude_se_copia_y_el_original_queda(self) -> None:
        self.copiar()
        nueva = self.home / ".claude" / "projects" / mc.codificar_claude(str(self.raiz / "Proyecto A"))
        self.assertEqual((nueva / "memory" / "feedback.md").read_text(encoding="utf-8"), "preferencia\n")
        self.assertTrue((self.claude / "memory" / "feedback.md").is_file())
        self.assertEqual(len(self.resultado()["claude"]), 1)

    def test_el_equipo_se_actualiza_y_queda_el_respaldo_de_lo_anterior(self) -> None:
        antes_ruta = (self.home / ".kit-universal" / "ruta.txt").read_text(encoding="utf-8")
        self.copiar()
        self.assertEqual((self.home / ".kit-universal" / "ruta.txt").read_text(encoding="utf-8").strip(), str(self.raiz / "Kit").replace("\\", "/"))
        self.assertEqual((self.ultimo_registro() / "equipo" / "ruta.txt.antes").read_text(encoding="utf-8"), antes_ruta)
        registro = json.loads((self.home / ".kit-universal" / "proyectos.json").read_text(encoding="utf-8"))
        self.assertEqual(registro["proyectos"]["abc"]["rutas"], [str(self.raiz / "Proyecto A")])

    def test_renombrar_una_carpeta_copiandola_tambien_se_verifica(self) -> None:
        nuevo = self.raiz / "Proyectos"
        informe, codigo = self.correr(despues=str(nuevo), aplicar=True, modo="copiar")
        self.assertEqual(codigo, 0, informe)
        self.assertEqual((nuevo / "Proyecto A" / "AGENTS.md").read_text(encoding="utf-8"), f"Ruta: {nuevo / 'Proyecto A'}\nKit: {nuevo / 'Kit'}\n")
        self.assertTrue(self.contenedora.is_dir())
        self.assertEqual(self.resultado()["estado"], "COMPLETA")

    def test_la_simulacion_dice_que_copia_y_cuanto_pesa_y_no_escribe(self) -> None:
        informe, _ = self.correr(modo="copiar", comprobar_uso=True)
        texto = "\n".join(informe)
        self.assertIn("Modo copiar: se copian", texto)
        self.assertIn("el original no se toca", texto)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")
        self.assertFalse((self.base / "registros").exists())

    def test_sin_espacio_en_el_disco_no_esta_listo_y_no_se_copia_nada(self) -> None:
        pocos = collections.namedtuple("uso", "total used free")(100, 99, 1)
        with mock.patch.object(mc.shutil, "disk_usage", return_value=pocos), mock.patch.object(mv.shutil, "disk_usage", return_value=pocos):
            informe, _ = self.correr(modo="copiar", comprobar_uso=True)
            self.assertEqual(informe[-1], "LISTO_PARA_MOVER: NO (no hay espacio en el disco para la copia)")
            informe, codigo = self.copiar()
        self.assertEqual(codigo, 1)
        self.assertIn("MUDANZA FALLIDA: no hay espacio", "\n".join(informe))
        self.assertFalse((self.raiz / "Kit").exists())

    @unittest.skipUnless(os.name == "nt", "las uniones son de Windows")
    def test_una_union_a_una_carpeta_de_afuera_se_conserva_y_no_se_duplica(self) -> None:
        afuera = self.base / "cache"
        afuera.mkdir()
        (afuera / "enorme.bin").write_bytes(b"no debe duplicarse")
        subprocess.run(["cmd", "/c", "mklink", "/J", str(self.a / "node_modules"), str(afuera)], check=True, capture_output=True)
        try:
            informe, codigo = self.copiar(forzar=True)  # la unión es una carpeta nueva sin versionar: el proyecto queda con cambios sin guardar
            self.assertEqual(codigo, 0, informe)
            copia = self.raiz / "Proyecto A" / "node_modules"
            self.assertTrue(cv.es_enlace(os.lstat(copia)))
            self.assertFalse((self.raiz / "Proyecto A" / "node_modules" / "enorme.bin").exists() and not (afuera / "enorme.bin").exists())
            self.assertTrue((afuera / "enorme.bin").exists())
        finally:
            os.rmdir(self.a / "node_modules")


class PruebasFallosYReversibilidad(BaseCopia):
    def test_una_copia_corrupta_se_detecta_se_quita_y_no_toca_nada_mas(self) -> None:
        original = self.contenido_del_original()
        ruta_txt = (self.home / ".kit-universal" / "ruta.txt").read_text(encoding="utf-8")
        vecino = self.vecino.joinpath("AGENTS.md").read_bytes()
        with self.hacer_fallar_la_copia():
            informe, codigo = self.copiar()
        texto = "\n".join(informe)
        self.assertEqual(codigo, 1)
        self.assertIn("MUDANZA FALLIDA: la copia no es idéntica al origen", texto)
        self.assertIn("Proyecto A/AGENTS.md: difiere el contenido (SHA-256)", texto)
        self.assertEqual(self.contenido_del_original(), original)
        for nombre in ("Kit", "Proyecto A", "Proyecto B"):
            self.assertFalse((self.raiz / nombre).exists(), f"{nombre}: la copia debía quitarse")
        self.assertEqual((self.home / ".kit-universal" / "ruta.txt").read_text(encoding="utf-8"), ruta_txt)
        self.assertEqual(self.vecino.joinpath("AGENTS.md").read_bytes(), vecino)
        self.assertEqual(self.reinstalaciones, [])
        self.assertEqual(self.resultado()["estado"], "FALLIDA")
        dif = json.loads((self.ultimo_registro() / "verificacion.json").read_text(encoding="utf-8"))["diferencias"]
        self.assertEqual([d["ruta"] for d in dif], ["Proyecto A/AGENTS.md"])

    def test_un_elemento_que_no_se_puede_leer_detiene_todo_antes_de_copiar(self) -> None:
        original_hash = cv.hash_de

        def hash_roto(ruta):
            if ruta.endswith("notas.md"):
                raise PermissionError(13, "Acceso denegado")
            return original_hash(ruta)
        with mock.patch.object(cv, "hash_de", side_effect=hash_roto):
            informe, codigo = self.copiar()
        self.assertEqual(codigo, 1)
        self.assertIn("no se pudieron leer", "\n".join(informe))
        self.assertFalse((self.raiz / "Kit").exists())

    def test_si_tras_reescribir_la_copia_difiere_en_algo_mas_se_quita_y_los_vecinos_quedan_como_estaban(self) -> None:
        vecino = self.vecino.joinpath("AGENTS.md").read_bytes()
        original = cv.comparar
        llamadas = []

        def comparar(o, d, reescritos=None):
            llamadas.append(1)
            if len(llamadas) == 2:
                return [{"ruta": "Proyecto A/otro.md", "motivo": "sobra en la copia"}]
            return original(o, d, reescritos)
        with mock.patch.object(cv, "comparar", side_effect=comparar):
            informe, codigo = self.copiar()
        self.assertEqual(codigo, 1)
        self.assertIn("tras reescribir, la copia difiere del origen en algo más que lo reescrito", "\n".join(informe))
        self.assertFalse((self.raiz / "Kit").exists())
        self.assertEqual(self.vecino.joinpath("AGENTS.md").read_bytes(), vecino)

    def test_un_destino_que_ya_existia_no_se_toca_aunque_la_mudanza_falle(self) -> None:
        (self.raiz / "Previo").mkdir()
        (self.raiz / "Previo" / "dato.txt").write_text("mio\n", encoding="utf-8")
        with self.hacer_fallar_la_copia():
            self.copiar()
        self.assertEqual((self.raiz / "Previo" / "dato.txt").read_text(encoding="utf-8"), "mio\n")


class PruebasBorrarOriginal(BaseCopia):
    def preparar(self) -> Path:
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        return self.ultimo_registro()

    def test_comprobar_antes_de_borrar_no_borra_y_dice_que_se_puede(self) -> None:
        r = self.preparar()
        informe, codigo = mv.borrar_original(r, aplicar=False)
        self.assertEqual(codigo, 0)
        self.assertIn("BORRADO_VERIFICADO: SI", "\n".join(informe))
        self.assertTrue(self.contenedora.is_dir())
        self.assertFalse(self.resultado()["original_borrado"])

    def test_borra_el_original_y_la_carpeta_contenedora_vacia_y_lo_registra(self) -> None:
        r = self.preparar()
        informe, codigo = mv.borrar_original(r, aplicar=True)
        self.assertEqual(codigo, 0, informe)
        self.assertIn("ORIGINAL BORRADO", "\n".join(informe))
        self.assertFalse(self.contenedora.exists())
        for nombre in ("Kit", "Proyecto A", "Proyecto B"):
            self.assertTrue((self.raiz / nombre).is_dir(), nombre)
        resultado = self.resultado()
        self.assertTrue(resultado["original_borrado"])
        self.assertEqual(resultado["borrado"]["fallos"], [])
        with self.assertRaises(mc.ErrorDeUso):
            mv.borrar_original(r, aplicar=True)

    def test_si_el_original_cambio_despues_de_copiar_no_se_borra(self) -> None:
        r = self.preparar()
        (self.b / "notas.md").write_text("cambio hecho en el original después de copiar\n", encoding="utf-8")
        informe, codigo = mv.borrar_original(r, aplicar=True)
        self.assertEqual(codigo, 1)
        self.assertIn("NO SE BORRA", "\n".join(informe))
        self.assertIn("borrarlo perdería esos cambios", "\n".join(informe))
        self.assertTrue((self.b / "notas.md").exists())

    def test_si_falta_algo_en_la_copia_no_se_borra(self) -> None:
        r = self.preparar()
        (self.raiz / "Proyecto B" / "notas.md").unlink()
        informe, codigo = mv.borrar_original(r, aplicar=True)
        self.assertEqual(codigo, 1)
        self.assertIn("no están en la copia", "\n".join(informe))
        self.assertTrue((self.b / "notas.md").exists())

    def test_lo_que_se_editó_en_la_ubicacion_nueva_no_impide_borrar_el_original(self) -> None:
        r = self.preparar()
        (self.raiz / "Proyecto B" / "notas.md").write_text("trabajo nuevo en la ubicación nueva\n", encoding="utf-8")
        informe, codigo = mv.borrar_original(r, aplicar=True)
        self.assertEqual(codigo, 0, informe)
        self.assertEqual((self.raiz / "Proyecto B" / "notas.md").read_text(encoding="utf-8"), "trabajo nuevo en la ubicación nueva\n")

    def test_una_mudanza_que_no_esta_completa_no_permite_borrar(self) -> None:
        with self.hacer_fallar_la_copia():
            self.copiar()
        with self.assertRaises(mc.ErrorDeUso):
            mv.borrar_original(self.ultimo_registro(), aplicar=True)

    def test_la_orden_borra_con_aplicar_y_solo_comprueba_sin_el(self) -> None:
        r = self.preparar()
        with mock.patch("sys.stdout"):
            self.assertEqual(mc.main(["--borrar-original", str(r)]), 0)
        self.assertTrue(self.contenedora.exists())
        with mock.patch("sys.stdout"):
            self.assertEqual(mc.main(["--borrar-original", str(r), "--aplicar"]), 0)
        self.assertFalse(self.contenedora.exists())


class PruebasUsoAlCopiar(BaseCopia):
    """Copiar no toca el original: la carpeta de origen o un proyecto «en uso» no impide copiar; borrar el original sí lo exige libre."""

    def bloquear(self, *nombres: str):
        original = os.rename

        def rename(origen, destino, *a, **k):
            if Path(origen).name in nombres:
                raise PermissionError(13, "Acceso denegado", str(origen))
            return original(origen, destino, *a, **k)
        return mock.patch.object(mc.os, "rename", side_effect=rename)

    def test_la_carpeta_de_origen_en_uso_no_impide_comprobar_ni_copiar(self) -> None:
        # el caso real: el instalador, VS Code o una sesión de Claude tienen la carpeta de origen como carpeta de trabajo
        with self.bloquear("ChatGPT"):
            informe, _ = self.correr(modo="copiar", comprobar_uso=True)
            self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI", informe)
            informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertTrue((self.raiz / "Proyecto A").is_dir())

    @unittest.skipUnless(os.name == "nt", "el bloqueo por carpeta en uso es de Windows")
    def test_en_windows_un_programa_con_la_carpeta_de_origen_de_trabajo_no_impide_copiar_pero_si_borrar(self) -> None:
        # lo observado el 2026-11-04: el instalador corría desde dentro de la carpeta de origen y la comprobación decía NO
        proceso = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)"], cwd=self.contenedora)
        try:
            informe, _ = self.correr(modo="copiar", comprobar_uso=True)
            self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI", informe)
            informe, codigo = self.copiar()
            self.assertEqual(codigo, 0, informe)
            r = self.ultimo_registro()
            informe, codigo = mv.borrar_original(r, aplicar=False)
            self.assertEqual(codigo, 0, informe)  # la carpeta de origen misma no cuenta: solo importan los elementos que se borran
        finally:
            proceso.kill()
            proceso.wait()

    def test_un_proyecto_en_uso_se_avisa_pero_se_puede_copiar(self) -> None:
        with self.bloquear("Proyecto A"):
            informe, _ = self.correr(modo="copiar", comprobar_uso=True)
            self.assertIn("En uso (se puede copiar igual; para borrar el original después habrá que cerrarlas): Proyecto A", "\n".join(informe))
            self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")
            informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertIn("En uso (no impide copiar", (self.ultimo_registro() / "informe.txt").read_text(encoding="utf-8"))

    def test_mover_sigue_exigiendo_todo_libre_incluida_la_carpeta_de_origen(self) -> None:
        with self.bloquear("ChatGPT"):
            informe, _ = self.correr(modo="mover", comprobar_uso=True)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: NO (hay carpetas en uso)")

    def test_borrar_el_original_con_algo_en_uso_no_borra_nada_y_lo_dice(self) -> None:
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        r = self.ultimo_registro()
        with self.bloquear("Proyecto B"):
            informe, codigo = mv.borrar_original(r, aplicar=True)
            self.assertEqual(codigo, 1)
            texto = "\n".join(informe)
            self.assertIn("NO SE BORRA: estas carpetas están en uso", texto)
            self.assertIn("Proyecto B", texto)
            self.assertIn("BORRADO_VERIFICADO: NO", texto)
            for nombre in ("Kit", "Proyecto A", "Proyecto B"):
                self.assertTrue((self.contenedora / nombre).is_dir(), f"{nombre} no debía borrarse")
            informe, codigo = mv.borrar_original(r, aplicar=False)
            self.assertEqual(codigo, 1)
        informe, codigo = mv.borrar_original(r, aplicar=True)
        self.assertEqual(codigo, 0, informe)
        self.assertFalse(self.contenedora.exists())

    def test_si_la_carpeta_vacia_de_origen_no_se_puede_quitar_se_avisa_y_el_borrado_cuenta_como_hecho(self) -> None:
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        r = self.ultimo_registro()
        rmdir = os.rmdir

        def rmdir_selectivo(ruta, *a, **k):
            if str(ruta).rstrip("\\/").endswith("ChatGPT"):
                raise PermissionError(13, "Acceso denegado", str(ruta))
            return rmdir(ruta, *a, **k)
        with mock.patch.object(mv.os, "rmdir", side_effect=rmdir_selectivo):
            informe, codigo = mv.borrar_original(r, aplicar=True)
        self.assertEqual(codigo, 0, informe)
        self.assertIn("no se pudo quitar", "\n".join(informe))
        self.assertTrue(self.resultado()["original_borrado"])


class PruebasSeleccion(BaseCopia):
    """RK-105: llevar solo algunos elementos de la carpeta; los demás se quedan y sus referencias a lo que se fue se reescriben."""

    def setUp(self) -> None:
        super().setUp()
        # B se queda y menciona al Kit (que se va) y a sí mismo (que no); A se va y menciona a B (que se queda)
        (self.b / "notas.md").write_text(f"Kit: {self.kit}\nYo: {self.b}\n", encoding="utf-8", newline="")
        (self.a / "AGENTS.md").write_text(f"Ruta: {self.a}\nKit: {self.kit}\nOtro: {self.b}\n", encoding="utf-8", newline="")
        for orden in (["add", "-A"], ["commit", "-q", "-m", "refs"]):
            subprocess.run(["git", "-C", str(self.a), "-c", "user.name=t", "-c", "user.email=t@t", *orden], check=True, capture_output=True)
        self.hermano = self.home / ".claude" / "projects" / (mc.codificar_claude(str(self.a)) + "-2")  # «Proyecto A 2» se codifica casi igual
        self.hermano.mkdir(parents=True)
        (self.hermano / "x.jsonl").write_text("otro proyecto\n", encoding="utf-8")

    def solo(self, *nombres: str, **opciones):
        return self.correr(aplicar=True, modo="copiar", solo=list(nombres), **opciones)

    def test_copia_solo_lo_elegido_y_reescribe_por_elemento(self) -> None:
        informe, codigo = self.solo("Kit", "Proyecto A")
        self.assertEqual(codigo, 0, informe)
        self.assertTrue((self.raiz / "Kit").is_dir() and (self.raiz / "Proyecto A").is_dir())
        self.assertFalse((self.raiz / "Proyecto B").exists(), "lo que no se eligió no se copia")
        nuevo_kit = str(self.raiz / "Kit")
        # lo copiado: lo que se fue se reescribe; la referencia a lo que se queda sigue donde está
        self.assertEqual((self.raiz / "Proyecto A" / "AGENTS.md").read_text(encoding="utf-8"),
                         f"Ruta: {self.raiz / 'Proyecto A'}\nKit: {nuevo_kit}\nOtro: {self.b}\n")
        # lo que se queda: se reescribe en su sitio solo lo que apunta a lo que se fue, con respaldo
        self.assertEqual((self.b / "notas.md").read_text(encoding="utf-8"), f"Kit: {nuevo_kit}\nYo: {self.b}\n")
        self.assertTrue((self.ultimo_registro() / "vecinos-antes" / "Proyecto B" / "notas.md").is_file())
        self.assertIn("Proyecto B: 1 apariciones", "\n".join(informe))
        self.assertEqual((self.home / ".kit-universal" / "ruta.txt").read_text(encoding="utf-8").strip(), nuevo_kit.replace("\\", "/"))
        registro = json.loads((self.home / ".kit-universal" / "proyectos.json").read_text(encoding="utf-8"))
        self.assertEqual(registro["proyectos"]["abc"]["rutas"], [str(self.raiz / "Proyecto A")])
        self.assertEqual(self.vecino.joinpath("AGENTS.md").read_text(encoding="utf-8"), f"Usa el kit en {nuevo_kit}\n")

    def test_el_historial_de_claude_es_solo_el_del_elemento_y_no_el_de_un_nombre_parecido(self) -> None:
        self.solo("Proyecto A")
        nueva = self.home / ".claude" / "projects" / mc.codificar_claude(str(self.raiz / "Proyecto A"))
        self.assertTrue((nueva / "memory" / "feedback.md").is_file())
        self.assertFalse((self.home / ".claude" / "projects" / (mc.codificar_claude(str(self.raiz / "Proyecto A")) + "-2")).exists(),
                         "el historial de «Proyecto A 2» no era de lo que se movió")
        self.assertEqual(len(self.resultado()["claude"]), 1)

    def test_borrar_el_original_borra_solo_lo_copiado_y_deja_la_carpeta_con_lo_que_se_queda(self) -> None:
        informe, codigo = self.solo("Kit", "Proyecto A")
        self.assertEqual(codigo, 0, informe)
        informe, codigo = mv.borrar_original(self.ultimo_registro(), aplicar=True)
        self.assertEqual(codigo, 0, informe)
        self.assertFalse((self.contenedora / "Kit").exists() or (self.contenedora / "Proyecto A").exists())
        self.assertTrue((self.b / "notas.md").is_file(), "lo que se queda no se toca")
        self.assertTrue(self.contenedora.is_dir(), "la carpeta de origen sigue: no quedó vacía")
        self.assertIn("ORIGINAL BORRADO", "\n".join(informe))

    def test_el_destino_se_crea_si_no_existe_y_la_carpeta_de_origen_en_uso_no_importa(self) -> None:
        nuevo = self.raiz / "Seleccion"
        informe, codigo = self.correr(despues=str(nuevo), aplicar=True, modo="copiar", solo=["Proyecto B"])
        self.assertEqual(codigo, 0, informe)
        self.assertTrue((nuevo / "Proyecto B" / "notas.md").is_file())
        self.assertTrue((self.b / "notas.md").is_file())

    def test_mover_solo_lo_elegido_deja_lo_demas_y_no_quita_la_carpeta(self) -> None:
        informe, codigo = self.correr(aplicar=True, modo="mover", solo=["Kit"])
        self.assertEqual(codigo, 0, informe)
        self.assertTrue((self.raiz / "Kit").is_dir())
        self.assertFalse((self.contenedora / "Kit").exists())
        self.assertTrue((self.a / "AGENTS.md").is_file() and (self.b / "notas.md").is_file())
        self.assertIn(str(self.raiz / "Kit"), (self.a / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertEqual(self.reinstalaciones, [str(self.raiz / "Kit").replace("\\", "/")])

    def test_un_nombre_que_no_existe_o_que_ya_esta_en_el_destino_se_rechaza_sin_tocar_nada(self) -> None:
        with self.assertRaises(mc.ErrorDeUso) as e:
            self.solo("Kit", "NoExiste")
        self.assertIn("NoExiste", str(e.exception))
        (self.raiz / "Kit").mkdir()
        with self.assertRaises(mc.ErrorDeUso) as e:
            self.solo("Kit")
        self.assertIn("ya existen en el destino", str(e.exception))
        self.assertTrue((self.contenedora / "Kit").is_dir())
        self.assertFalse((self.base / "registros").exists())

    def test_la_simulacion_dice_que_se_lleva_y_que_se_queda_y_no_escribe(self) -> None:
        informe, _ = self.correr(modo="copiar", comprobar_uso=True, solo=["Proyecto A"])
        texto = "\n".join(informe)
        self.assertIn("Solo estos elementos: Proyecto A. Se quedan en el origen, como vecinos: Kit, Proyecto B.", texto)
        self.assertEqual(informe[-1], "LISTO_PARA_MOVER: SI")
        self.assertFalse((self.raiz / "Proyecto A").exists())

    def test_los_cmd_del_escritorio_siguen_la_ruta_del_kit_pero_la_carpeta_de_origen_sigue_siendo_raiz_y_exclusion(self) -> None:
        escritorio = self.home / "Desktop" / "Proyectos IA"
        escritorio.mkdir(parents=True)
        (escritorio / "Actualizar accesos.cmd").write_text(
            f"x -Raices '{self.contenedora}','{self.raiz}' -Destino '.' -Excluir 'ChatGPT','Claude'\n", encoding="utf-8", newline="")
        self.solo("Kit")
        texto = (escritorio / "Actualizar accesos.cmd").read_text(encoding="utf-8")
        self.assertIn(f"-Raices '{self.contenedora}','{self.raiz}'", texto)  # la carpeta de origen sigue existiendo
        self.assertIn("-Excluir 'ChatGPT','Claude'", texto)

    def test_listar_dice_nombre_peso_estado_de_git_y_choques(self) -> None:
        (self.contenedora / "suelto.txt").write_text("hola\n", encoding="utf-8")
        (self.a / "pendiente.md").write_text("sin guardar\n", encoding="utf-8")
        (self.raiz / "Kit").mkdir()
        elementos = {e["nombre"]: e for e in mc.listar_elementos(self.contenedora, self.raiz)}
        self.assertEqual(sorted(elementos), ["Kit", "Proyecto A", "Proyecto B", "suelto.txt"])
        self.assertEqual(elementos["Proyecto A"]["git"], "cambios sin guardar")
        self.assertEqual(elementos["Kit"]["git"], "al día")
        self.assertEqual(elementos["Proyecto B"]["git"], "sin Git")
        self.assertEqual((elementos["suelto.txt"]["tipo"], elementos["suelto.txt"]["git"]), ("archivo", "archivo"))
        self.assertTrue(elementos["Kit"]["choca"] and not elementos["Proyecto B"]["choca"])
        self.assertGreater(elementos["Proyecto A"]["bytes"], 0)

    def test_la_orden_lista_en_json(self) -> None:
        import io
        from contextlib import redirect_stdout
        salida = io.StringIO()
        with redirect_stdout(salida):
            self.assertEqual(mc.main([str(self.contenedora), "--listar-json"]), 0)
        self.assertEqual([e["nombre"] for e in json.loads(salida.getvalue())], ["Kit", "Proyecto A", "Proyecto B"])


class PruebasArchivosDeClaudeDelEquipo(BaseCopia):
    def escribir_claude_json(self, claves: list[str], extra: dict | None = None) -> Path:
        datos = {"numStartups": 3, "projects": {c: {"allowedTools": [], "hasTrustDialogAccepted": True} for c in claves}}
        datos.update(extra or {})
        ruta = self.home / ".claude.json"
        ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        return ruta

    def test_la_mudanza_reescribe_el_claude_md_y_las_claves_de_claude_json_con_respaldo(self) -> None:
        (self.home / ".claude" / "CLAUDE.md").write_text(f"- Kit en `{str(self.kit).replace(chr(92), '/')}`.\n", encoding="utf-8")
        a = str(self.a).replace("\\", "/")
        minuscula = lambda r: r[0].lower() + r[1:] if r[1:2] == ":" else r  # la unidad en minúscula, como la escribe VS Code en Windows
        ruta = self.escribir_claude_json([minuscula(a), "d:/otro/proyecto"])
        original = ruta.read_bytes()
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        nuevo = json.loads(ruta.read_text(encoding="utf-8"))
        self.assertEqual(nuevo["numStartups"], 3)
        esperada = str(self.raiz / "Proyecto A").replace("\\", "/")
        self.assertIn(minuscula(esperada), nuevo["projects"])
        self.assertIn("d:/otro/proyecto", nuevo["projects"])
        self.assertEqual(len(nuevo["projects"]), 2)
        self.assertTrue(nuevo["projects"][minuscula(esperada)]["hasTrustDialogAccepted"])
        self.assertIn(str(self.raiz / "Kit").replace("\\", "/"), (self.home / ".claude" / "CLAUDE.md").read_text(encoding="utf-8"))
        respaldo = self.ultimo_registro() / "equipo" / "claude"
        self.assertEqual((respaldo / ".claude.json").read_bytes(), original)
        self.assertTrue((respaldo / "CLAUDE.md").is_file())
        self.assertIn("1 claves de proyecto pasan a la ruta nueva", "\n".join(informe))
        self.assertFalse(list(self.home.glob("*.kit-nuevo")))

    def test_una_clave_de_destino_que_ya_existe_no_se_pisa(self) -> None:
        a = str(self.a).replace("\\", "/")
        destino = str(self.raiz / "Proyecto A").replace("\\", "/")
        ruta = self.escribir_claude_json([a, destino])
        informe, _ = self.copiar()
        self.assertIn("Ya existía la clave de destino y no se pisó", "\n".join(informe))
        self.assertEqual(sorted(json.loads(ruta.read_text(encoding="utf-8"))["projects"]), sorted([a, destino]))

    def test_si_claude_json_cambia_mientras_se_reescribe_no_se_escribe(self) -> None:
        a = str(self.a).replace("\\", "/")
        ruta = self.escribir_claude_json([a])
        # Claude Code lo reescribe después de que la herramienta lo leyó y antes de que escriba: se simula en la validación del resultado
        cargar = json.loads
        llamadas: list[int] = []

        def cargar_y_cambiar(texto, *a_, **k_):
            llamadas.append(1)
            if len(llamadas) == 2:
                ruta.write_bytes(ruta.read_bytes() + b" ")
            return cargar(texto, *a_, **k_)
        with mock.patch.object(mc.json, "loads", side_effect=cargar_y_cambiar):
            informe, _ = self.copiar()
        self.assertIn("cambió mientras se reescribía", "\n".join(informe))
        self.assertIn(a, json.loads(ruta.read_text(encoding="utf-8"))["projects"])
        self.assertFalse(list(self.home.glob("*.kit-nuevo")))

    def test_un_claude_json_ilegible_no_rompe_la_mudanza(self) -> None:
        (self.home / ".claude.json").write_text("{ no es json", encoding="utf-8")
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertEqual((self.home / ".claude.json").read_text(encoding="utf-8"), "{ no es json")

    def test_la_simulacion_lo_menciona_y_no_lo_toca(self) -> None:
        a = str(self.a).replace("\\", "/")
        ruta = self.escribir_claude_json([a])
        antes = ruta.read_bytes()
        informe, _ = self.correr(modo="copiar", comprobar_uso=True)
        self.assertIn("1 claves de proyecto pasan a la ruta nueva", "\n".join(informe))
        self.assertEqual(ruta.read_bytes(), antes)


class PruebasArchivosDeAyudaDelEscritorio(BaseCopia):
    def preparar_escritorio(self, excluir: str = "'ChatGPT','Claude'") -> Path:
        escritorio = self.home / "Desktop" / "Proyectos IA"
        escritorio.mkdir(parents=True)
        accesos = (f"@echo off\r\npowershell.exe -Command \"& '{self.kit}\\04\\accesos_directos.ps1' "
                   f"-Raices '{self.contenedora}','{self.raiz}{os.sep}' -Destino '%~dp0.' -Excluir {excluir}\"\r\npause\r\n")
        horas = f"@echo off\r\npython \"{self.kit}\\04\\tiempo_por_proyecto.py\" --dias 30 %*\r\npause\r\n"
        (escritorio / "Actualizar accesos.cmd").write_bytes(accesos.encode("utf-8"))
        (escritorio / "Horas por proyecto.cmd").write_bytes(horas.encode("utf-8"))
        return escritorio

    def test_la_mudanza_reescribe_los_dos_archivos_y_deja_respaldo(self) -> None:
        escritorio = self.preparar_escritorio()
        original = (escritorio / "Actualizar accesos.cmd").read_bytes()
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        nuevo_kit = str(self.raiz / "Kit")
        accesos = (escritorio / "Actualizar accesos.cmd").read_bytes().decode("utf-8")  # en bytes: read_text convertiría los saltos de línea
        self.assertIn(f"'{nuevo_kit}\\04\\accesos_directos.ps1'", accesos)
        self.assertEqual(accesos.count("-Raices"), 1)
        self.assertIn(f"-Raices '{self.raiz}' -Destino", accesos)  # la raíz repetida se quitó
        self.assertIn("-Excluir 'Claude'", accesos)  # la carpeta que ya no existe dejó de excluirse
        self.assertNotIn("ChatGPT", accesos)
        self.assertIn("\r\n", accesos)  # se conservan los saltos de línea
        self.assertIn(f"python \"{nuevo_kit}\\04\\tiempo_por_proyecto.py\"", (escritorio / "Horas por proyecto.cmd").read_text(encoding="utf-8"))
        self.assertEqual((self.ultimo_registro() / "equipo" / "escritorio" / "Actualizar accesos.cmd").read_bytes(), original)
        self.assertIn("Archivos de ayuda del escritorio", "\n".join(informe))

    def test_si_solo_se_excluia_la_carpeta_movida_se_quita_toda_la_exclusion(self) -> None:
        escritorio = self.preparar_escritorio(excluir="'ChatGPT'")
        self.copiar()
        accesos = (escritorio / "Actualizar accesos.cmd").read_text(encoding="utf-8")
        self.assertNotIn("-Excluir", accesos)
        self.assertIn("-Destino '%~dp0.'\"", accesos)

    def test_la_simulacion_los_menciona_y_no_los_toca(self) -> None:
        escritorio = self.preparar_escritorio()
        antes = {p.name: p.read_bytes() for p in escritorio.iterdir()}
        informe, _ = self.correr(modo="copiar", comprobar_uso=True)
        self.assertIn("Actualizar accesos.cmd", "\n".join(informe))
        self.assertEqual({p.name: p.read_bytes() for p in escritorio.iterdir()}, antes)

    def test_mover_tambien_los_reescribe(self) -> None:
        escritorio = self.preparar_escritorio()
        informe, codigo = self.correr(aplicar=True, modo="mover")
        self.assertEqual(codigo, 0, informe)
        accesos = (escritorio / "Actualizar accesos.cmd").read_text(encoding="utf-8")
        self.assertEqual(accesos.count("-Raices"), 1)
        self.assertNotIn("ChatGPT", accesos)
        self.assertTrue(any((self.home / ".kit-universal" / "respaldos").rglob("Actualizar accesos.cmd")))

    def test_sin_carpeta_de_accesos_no_hace_nada(self) -> None:
        informe, codigo = self.copiar()
        self.assertEqual(codigo, 0, informe)
        self.assertNotIn("Archivos de ayuda del escritorio", "\n".join(informe))

    def test_un_archivo_que_no_menciona_la_ruta_no_se_toca(self) -> None:
        escritorio = self.home / "Desktop" / "Proyectos IA"
        escritorio.mkdir(parents=True)
        (escritorio / "Horas por proyecto.cmd").write_bytes(b"@echo off\r\npython \"C:\\otro\\lugar.py\"\r\n")
        self.copiar()
        self.assertEqual((escritorio / "Horas por proyecto.cmd").read_bytes(), b"@echo off\r\npython \"C:\\otro\\lugar.py\"\r\n")


if __name__ == "__main__":
    unittest.main()
