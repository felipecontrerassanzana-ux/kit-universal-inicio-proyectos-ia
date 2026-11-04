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


if __name__ == "__main__":
    unittest.main()
