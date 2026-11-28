"""Pruebas de la herramienta de unidades del mantenimiento, con un kit sintético en una carpeta temporal."""

from __future__ import annotations

import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import comprobar_kit as ck  # noqa: E402
import unidad as un  # noqa: E402

ARCHIVOS = {
    "README.md": "**Versión metodológica: 1.0.0 · 2026-01-01 · algo**\n\n- **Versión 1.0.0, del 2026-01-01.**\n",
    "MANUAL_USUARIO.md": "Versión del kit 1.0.0 · 2026-01-01. Texto del manual.\n",
    "CHANGELOG.md": "# Cambios\n\n## [Sin publicar]\n\n## [1.0.0] - 2026-01-01\n\n### Agregado\n\n- Algo.\n",
    "Mantenimiento/REGISTRO_MEJORAS_KIT.md": (
        "# Registro\n\n## [MK-001 a MK-002](Registro_mejoras/MK-001_a_MK-002.md)\n\n- MK-001 — uno · 2026-01-01\n\n"
        "## [Desde MK-003](Registro_mejoras/MK-003_y_siguientes.md)\n\n- MK-003 — tres · 2026-01-02\n"),
    "Mantenimiento/Registro_mejoras/MK-001_a_MK-002.md": "# Tramo\n\n## MK-001 — uno · 2026-01-01\n\ntexto\n",
    "Mantenimiento/Registro_mejoras/MK-003_y_siguientes.md": "# Tramo\n\nIntro.\n\n## MK-003 — tres · 2026-01-02\n\ntexto\n",
    "Mantenimiento/MEMORIA_PERSISTENTE_KIT.md": "# Memoria\n\n## Estado vigente\n\n- Versión: kit 1.0.0 en `main` (MK-003). Nada sin publicar. Detalle en la [historia](MEMORIA_HISTORIA_KIT.md).\n",
    "Mantenimiento/BITACORA_SESIONES.md": "# Bitácora\n\n| Fecha | Cierre | Qué se hizo |\n|---|---|---|\n| 2026-01-02 | 10:00 | Trabajo inicial |\n",
    "Mantenimiento/MEMORIA_HISTORIA_KIT.md": (
        "# Historia\n\n## Cómo se usa\n\n- Texto.\n\n## [2026-01-02 en adelante](Historia_memoria/2026-01-02_y_siguientes.md)\n\n- 2026-01-02 · Primera\n"),
    "Mantenimiento/Historia_memoria/2026-01-02_y_siguientes.md": "# Tramo\n\nIntro.\n\n## 2026-01-02 · Primera\n\nTexto.\n",
    "Mantenimiento/ROADMAP_KIT.md": "# Roadmap\n\n| ID | Mejora |\n|---|---|\n| RK-1 | Primera |\n| RK-2 | Segunda |\n",
    "Mantenimiento/ROADMAP_CERRADAS.md": "# Cerradas\n\n| ID | Qué pasó |\n|---|---|\n| RK-0 | Vieja |\n",
}


def datos(**cambios) -> dict:
    base = {"mk": "MK-004", "titulo": "una unidad", "problema": "p | con barra", "regla": "r", "brecha": "b", "cambio": "c", "archivos": "a",
            "nota": "Por indicación de Felipe. Comprobado: todo."}
    base.update(cambios)
    return base


class Base(unittest.TestCase):
    crlf = False

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        for ruta, texto in ARCHIVOS.items():
            destino = self.raiz / ruta
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes((texto.replace("\n", "\r\n") if self.crlf else texto).encode("utf-8"))

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def leer(self, ruta: str) -> str:
        return (self.raiz / ruta).read_bytes().decode("utf-8").replace("\r\n", "\n")

    def registrar(self, simular: bool = False, **cambios) -> list[str]:
        return un.aplicar(self.raiz, un.plan_registrar(self.raiz, datos(**cambios)), simular)

    def huellas(self) -> dict[str, bytes]:
        return {p.relative_to(self.raiz).as_posix(): p.read_bytes() for p in self.raiz.rglob("*") if p.is_file()}


class PruebasRegistrar(Base):
    def test_tramo_111_prevalece_sobre_099_sin_orden_lexicografico(self) -> None:
        indice = self.raiz / 'Mantenimiento/REGISTRO_MEJORAS_KIT.md'
        for numero in ('099', '111'):
            (indice.parent / f'Registro_mejoras/MK-{numero}_y_siguientes.md').write_text('# Tramo\n', encoding='utf-8')
        indice.write_text('## [Nuevo](Registro_mejoras/MK-111_y_siguientes.md)\n\n'
                          '## [Viejo](Registro_mejoras/MK-099_y_siguientes.md)\n', encoding='utf-8')
        self.assertEqual(un.tramo_reciente(un.Texto(indice), indice.parent)[0].name, 'MK-111_y_siguientes.md')

    def test_rotacion_abre_tramos_vacios_sin_tocar_los_anteriores(self) -> None:
        anteriores = {p: p.read_bytes() for p in (self.raiz / 'Mantenimiento').rglob('*_y_siguientes.md')}
        for indice, carpeta, nombre in [('REGISTRO_MEJORAS_KIT.md', 'Registro_mejoras', 'MK-004_y_siguientes.md'),
                                         ('MEMORIA_HISTORIA_KIT.md', 'Historia_memoria', '2026-02-03_y_siguientes.md')]:
            p = self.raiz / 'Mantenimiento' / indice
            with p.open('a', encoding='utf-8') as f:
                f.write(f'\n## [Nuevo]({carpeta}/{nombre})\n\n')
            (p.parent / carpeta / nombre).write_text('# Tramo\n\nIntro.\n', encoding='utf-8')
        self.registrar(historia={'titulo': 'Rotación', 'texto': 'Cambio', 'vigente': 'Corte anterior'})
        for p, contenido in anteriores.items():
            self.assertEqual(p.read_bytes(), contenido)
        self.assertIn('## MK-004', self.leer('Mantenimiento/Registro_mejoras/MK-004_y_siguientes.md'))
        self.assertEqual(ck.comprobar(self.raiz), [])

    def test_tres_consumidores_eligen_tramo_activo_con_preambulo_y_orden(self) -> None:
        import escribir_estado as ee

        indice = self.raiz / 'Mantenimiento/MEMORIA_HISTORIA_KIT.md'
        base = indice.parent
        viejo = base / 'Historia_memoria/2026-01-02_y_siguientes.md'
        nuevo = base / 'Historia_memoria/2026-11-28_y_siguientes.md'
        nuevo.write_text('# Tramo\n\n## 2026-11-28 · Actual\n', encoding='utf-8')
        anterior = f'## [Viejo](Historia_memoria/{viejo.name})\n\n- 2026-01-02 · Primera\n'
        actual = f'## [Actual](<Historia_memoria/{nuevo.name}>)\n\n- 2026-11-28 · Actual\n'
        for secciones in (actual + anterior, anterior + actual):
            indice.write_text(f'# Historia\n\n[ejemplo](Historia_memoria/{viejo.name})\n\n' + secciones, encoding='utf-8')
            self.assertEqual(un.tramo_reciente(un.Texto(indice), base)[0], nuevo.resolve())
            self.assertEqual(ee.tramo_mas_reciente(indice, indice.read_text(encoding='utf-8')), nuevo.resolve())
            self.assertEqual(ck.comprobar_indices(self.raiz), [])
        nuevo.unlink()
        with self.assertRaises(un.ErrorDeUso):
            un.tramo_reciente(un.Texto(indice), base)

    def test_el_kit_sintetico_empieza_coherente(self) -> None:
        self.assertEqual(ck.comprobar(self.raiz), [])

    def test_ids(self) -> None:
        self.assertEqual(un.comando_ids(self.raiz), ["siguiente mejora: MK-4", "siguiente roadmap: RK-3"])

    def test_registro_e_indice(self) -> None:
        self.registrar(rk="RK-2")
        tramo = self.leer("Mantenimiento/Registro_mejoras/MK-003_y_siguientes.md")
        self.assertLess(tramo.index("## MK-004 — una unidad · "), tramo.index("## MK-003"))
        self.assertIn("| p \\| con barra | r | b | c | a |", tramo)
        self.assertIn("Por indicación de Felipe. Comprobado: todo.", tramo)
        indice = self.leer("Mantenimiento/REGISTRO_MEJORAS_KIT.md")
        desde = indice.split("## [Desde MK-003]")[1]
        self.assertTrue(desde.split("\n")[2].startswith("- MK-004 — una unidad · "))
        self.assertIn(" · RK-2", desde.split("\n")[2])

    def test_changelog_crea_las_secciones_en_su_orden(self) -> None:
        self.registrar(changelog=[{"tipo": "Corregido", "linea": "Se corrige algo."}])
        self.registrar(mk="MK-005", changelog=[{"tipo": "Agregado", "linea": "Se agrega algo"}])
        self.registrar(mk="MK-006", changelog=[{"tipo": "Cambiado", "linea": "Se cambia algo"}])
        texto = self.leer("CHANGELOG.md")
        sin_publicar = texto.split("## [Sin publicar]")[1].split("## [1.0.0]")[0]
        self.assertLess(sin_publicar.index("### Agregado"), sin_publicar.index("### Cambiado"))
        self.assertLess(sin_publicar.index("### Cambiado"), sin_publicar.index("### Corregido"))
        self.assertIn("- Se corrige algo ([MK-004](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).", sin_publicar)
        self.assertNotIn(".." , sin_publicar.replace("...", ""))

    def test_una_linea_que_ya_trae_su_enlace_no_lo_repite(self) -> None:
        self.registrar(changelog=[{"tipo": "Cambiado", "linea": "Algo (RK-1) ([MK-004](Mantenimiento/REGISTRO_MEJORAS_KIT.md))."}])
        texto = self.leer("CHANGELOG.md")
        self.assertIn("- Algo (RK-1) ([MK-004](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).\n", texto)
        self.assertEqual(texto.count("[MK-004]"), 1)

    def test_dos_lineas_del_mismo_tipo_la_mas_nueva_va_primero(self) -> None:
        self.registrar(changelog=[{"tipo": "Agregado", "linea": "Primera"}])
        self.registrar(mk="MK-005", changelog=[{"tipo": "Agregado", "linea": "Segunda"}])
        texto = self.leer("CHANGELOG.md")
        self.assertLess(texto.index("- Segunda"), texto.index("- Primera"))

    def test_memoria_con_vineta_de_sin_publicar_o_sin_ninguna_frase_fija(self) -> None:
        ruta = self.raiz / "Mantenimiento/MEMORIA_PERSISTENTE_KIT.md"
        ruta.write_text("# Memoria\n\n## Estado vigente\n\n- Versión: kit 1.0.0.\n- Sin publicar: MK-003, algo.\n- Otra cosa.\n", encoding="utf-8")
        self.registrar(memoria="MK-004, nuevo")
        self.assertIn("- Sin publicar: MK-003, algo; MK-004, nuevo.\n- Otra cosa.", self.leer("Mantenimiento/MEMORIA_PERSISTENTE_KIT.md"))
        ruta.write_text("# Memoria\n\n## Estado vigente\n\n- Versión: kit 1.0.0.\n- Otra cosa.\n", encoding="utf-8")
        self.registrar(mk="MK-005", memoria="MK-005, otro")
        self.assertIn("- Versión: kit 1.0.0.\n- Sin publicar: MK-005, otro.\n- Otra cosa.", self.leer("Mantenimiento/MEMORIA_PERSISTENTE_KIT.md"))

    def test_memoria_bitacora_historia_y_roadmap(self) -> None:
        self.registrar(
            memoria="MK-004, algo nuevo", bitacora="algo hecho",
            historia={"titulo": "Una unidad", "texto": "Se hizo algo.", "vigente": "lo anterior."},
            roadmap={"cerrar": [{"rk": "RK-1", "texto": "Aplicada en MK-004."}], "agregar": ["| RK-3 | Tercera |"]})
        memoria = self.leer("Mantenimiento/MEMORIA_PERSISTENTE_KIT.md")
        self.assertIn("Sin publicar: MK-004, algo nuevo. Detalle", memoria)
        self.registrar(mk="MK-005", memoria="MK-005, otra cosa")
        self.assertIn("Sin publicar: MK-004, algo nuevo; MK-005, otra cosa. Detalle", self.leer("Mantenimiento/MEMORIA_PERSISTENTE_KIT.md"))
        self.assertIn("| 2026-01-02 | 10:00 | Trabajo inicial; algo hecho |", self.leer("Mantenimiento/BITACORA_SESIONES.md"))
        tramo = self.leer("Mantenimiento/Historia_memoria/2026-01-02_y_siguientes.md")
        self.assertLess(tramo.index("· Una unidad"), tramo.index("· Primera"))
        self.assertIn("Estado que dejó de ser vigente: lo anterior.", tramo)
        indice = self.leer("Mantenimiento/MEMORIA_HISTORIA_KIT.md").split("## [2026-01-02 en adelante]")[1]
        self.assertTrue(indice.split("\n")[2].endswith("· Una unidad"))
        roadmap = self.leer("Mantenimiento/ROADMAP_KIT.md")
        self.assertNotIn("| RK-1 |", roadmap)
        self.assertLess(roadmap.index("| RK-2 |"), roadmap.index("| RK-3 |"))
        cerradas = self.leer("Mantenimiento/ROADMAP_CERRADAS.md")
        self.assertLess(cerradas.index("| RK-1 | Aplicada en MK-004. |"), cerradas.index("| RK-0 |"))
        self.assertEqual(ck.comprobar(self.raiz), [])

    def test_simular_no_escribe_nada(self) -> None:
        antes = self.huellas()
        informe = self.registrar(simular=True, changelog=[{"tipo": "Agregado", "linea": "x"}])
        self.assertIn("Se escribirían", informe[0])
        self.assertEqual(self.huellas(), antes)

    def test_validaciones_y_nada_a_medias(self) -> None:
        antes = self.huellas()
        for malos in ({"titulo": ""}, {"mk": "mk4"}, {"mk": "MK-003"}, {"rk": "R-1"},
                      {"changelog": [{"tipo": "Inventado", "linea": "x"}]},
                      {"roadmap": {"cerrar": [{"rk": "RK-99", "texto": "x"}]}},
                      {"historia": {"titulo": "x"}}):
            with self.assertRaises(un.ErrorDeUso, msg=str(malos)):
                self.registrar(**malos)
            self.assertEqual(self.huellas(), antes, msg=str(malos))

    def test_si_el_comprobador_halla_un_problema_nuevo_se_restaura_todo(self) -> None:
        antes = self.huellas()
        with self.assertRaises(un.ErrorDeUso) as contexto:
            self.registrar(changelog=[{"tipo": "Agregado", "linea": "Ver [roto](no_existe.md)"}])
        self.assertIn("se restauró todo", str(contexto.exception))
        self.assertEqual(self.huellas(), antes)


class PruebasConCRLF(Base):
    crlf = True

    def test_conserva_los_saltos_de_linea_crlf_en_todos_los_archivos(self) -> None:
        self.registrar(changelog=[{"tipo": "Agregado", "linea": "Algo"}], memoria="x", bitacora="y",
                       historia={"titulo": "T", "texto": "t", "vigente": "v"})
        for ruta in self.huellas():
            crudo = (self.raiz / ruta).read_bytes()
            self.assertEqual(crudo.count(b"\n"), crudo.count(b"\r\n"), ruta)


class PruebasPublicar(Base):
    def test_publicar_concilia_kit_en_cabecera_sin_reescribir_cuerpo_historico(self) -> None:
        self.registrar(changelog=[{'tipo': 'Corregido', 'linea': 'Cabeceras'}])
        p = self.raiz / '03_Modulos_Especializados/Iniciador.md'
        p.parent.mkdir(parents=True)
        p.write_text('# Iniciador\n\nAlineado con kit 1.0.0.\n' + '\n' * 10 + 'Antecedente: kit 1.0.0.\n', encoding='utf-8')
        self.publicar()
        texto = p.read_text(encoding='utf-8')
        self.assertIn('Alineado con kit 1.0.1.', texto)
        self.assertIn('Antecedente: kit 1.0.0.', texto)

    def publicar(self, version: str = "1.0.1", simular: bool = False) -> tuple[list[str], list[str]]:
        cambios, avisos = un.plan_publicar(self.raiz, version, "se corrige algo", "Todo comprobado.", un.ADOPCION_POR_DEFECTO, "2026-02-03")
        return un.aplicar(self.raiz, cambios, simular), avisos

    def test_convierte_sin_publicar_en_la_version_y_actualiza_los_documentos(self) -> None:
        self.registrar(changelog=[{"tipo": "Agregado", "linea": "Algo nuevo"}])
        self.publicar()
        texto = self.leer("CHANGELOG.md")
        self.assertIn("## [Sin publicar]\n\n## [1.0.1] - 2026-02-03\n\nPor qué PARCHE: se corrige algo\n\n### Agregado", texto)
        self.assertIn("### Para adoptarla", texto)
        self.assertIn("### Comprobación\n\nTodo comprobado.", texto)
        self.assertLess(texto.index("## [1.0.1]"), texto.index("## [1.0.0]"))
        self.assertIn("Versión metodológica: 1.0.1 · 2026-02-03", self.leer("README.md"))
        self.assertIn("**Versión 1.0.1, del 2026-02-03.**", self.leer("README.md"))
        self.assertIn("Versión del kit 1.0.1 · 2026-02-03", self.leer("MANUAL_USUARIO.md"))
        self.assertIn("kit 1.0.1 en `main`", self.leer("Mantenimiento/MEMORIA_PERSISTENTE_KIT.md"))
        self.assertEqual(ck.comprobar(self.raiz), [])

    def test_el_tipo_sale_de_la_version(self) -> None:
        self.assertEqual(un.tipo_de_cambio("1.0.0", "1.0.1"), "PARCHE")
        self.assertEqual(un.tipo_de_cambio("1.0.5", "1.1.0"), "MENOR")
        self.assertEqual(un.tipo_de_cambio("1.9.9", "2.0.0"), "MAYOR")
        with self.assertRaises(un.ErrorDeUso):
            un.tipo_de_cambio("1.0.0", "1.0.0")
        with self.assertRaises(un.ErrorDeUso):
            un.tipo_de_cambio("1.10.0", "1.9.0")

    def test_sin_nada_que_publicar_o_con_version_mal_escrita(self) -> None:
        with self.assertRaises(un.ErrorDeUso):
            self.publicar()
        with self.assertRaises(un.ErrorDeUso):
            self.publicar("1.0")

    def test_avisa_de_un_documento_que_cita_la_version_y_no_se_pudo_cambiar(self) -> None:
        self.registrar(changelog=[{"tipo": "Agregado", "linea": "Algo"}])
        (self.raiz / "OTRO.md").write_text("\n" * 10 + "Este documento dice kit 1.0.0 de otra forma.\n", encoding="utf-8")
        _, avisos = self.publicar()
        self.assertTrue(any("OTRO.md" in a for a in avisos))

    def test_simular_no_escribe_nada(self) -> None:
        self.registrar(changelog=[{"tipo": "Agregado", "linea": "Algo"}])
        antes = self.huellas()
        self.publicar(simular=True)
        self.assertEqual(self.huellas(), antes)


class PruebasIndices(Base):
    def test_agrega_al_indice_lo_que_falta_y_no_toca_lo_que_esta(self) -> None:
        ruta = self.raiz / "Mantenimiento/Historia_memoria/2026-01-02_y_siguientes.md"
        ruta.write_text(ruta.read_text(encoding="utf-8") + "\n## 2026-01-03 · Nueva\n\nTexto.\n", encoding="utf-8")
        cambios, informe = un.plan_indices(self.raiz)
        un.aplicar(self.raiz, cambios, False)
        indice = self.leer("Mantenimiento/MEMORIA_HISTORIA_KIT.md")
        self.assertIn("- 2026-01-03 · Nueva\n", indice)
        self.assertEqual(indice.count("- 2026-01-02 · Primera"), 1)
        self.assertIn("1 entradas", informe[0])
        self.assertEqual(un.plan_indices(self.raiz)[0], [])


class PruebasOrdenes(Base):
    def correr(self, *argumentos: str) -> tuple[int, str]:
        salida, error = io.StringIO(), io.StringIO()
        with redirect_stdout(salida), redirect_stderr(error):
            codigo = un.main(["--raiz", str(self.raiz), *argumentos])
        return codigo, salida.getvalue() + error.getvalue()

    def test_registrar_desde_un_json_y_error_con_codigo_2(self) -> None:
        archivo = self.raiz / "datos.json"
        archivo.write_text(json.dumps(datos()), encoding="utf-8")
        codigo, texto = self.correr("registrar", str(archivo))
        self.assertEqual(codigo, 0, texto)
        self.assertIn("Comprobador de coherencia: 0 problemas", texto)
        codigo, texto = self.correr("registrar", str(archivo))  # MK-004 ya existe
        self.assertEqual(codigo, 2)
        self.assertIn("ya está en el registro", texto)
        self.assertEqual(self.correr("registrar", str(self.raiz / "no_existe.json"))[0], 2)

    def test_ids_por_la_orden(self) -> None:
        codigo, texto = self.correr("ids")
        self.assertEqual(codigo, 0)
        self.assertIn("MK-4", texto)


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class PruebasEtiquetar(Base):
    """`etiquetar` (RK-133, DK-051): la etiqueta de la versión publicada, solo sobre main limpio e igual al remoto."""

    def setUp(self) -> None:
        super().setUp()
        self.remoto = self.raiz.parent / (self.raiz.name + "-remoto.git")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remoto)], check=True, capture_output=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.raiz)], check=True, capture_output=True)
        # `etiquetar` crea una etiqueta anotada y Git pide una identidad; el equipo de pruebas puede no tener una global.
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@t")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "uno")
        self.git("remote", "add", "origin", str(self.remoto))
        self.git("push", "-q", "origin", "main")

    def tearDown(self) -> None:
        super().tearDown()
        shutil.rmtree(self.remoto, ignore_errors=True)

    def git(self, *args: str) -> str:
        r = subprocess.run(["git", "-C", str(self.raiz), "-c", "user.name=t", "-c", "user.email=t@t", *args], check=True, capture_output=True)
        return r.stdout.decode("utf-8").strip()

    def correr(self, *argumentos: str) -> tuple[int, str]:
        salida, error = io.StringIO(), io.StringIO()
        with redirect_stdout(salida), redirect_stderr(error):
            codigo = un.main(["--raiz", str(self.raiz), "etiquetar", *argumentos])
        return codigo, salida.getvalue() + error.getvalue()

    def test_crea_la_etiqueta_anotada_de_la_version_y_dice_que_falta_subirla(self) -> None:
        codigo, texto = self.correr()
        self.assertEqual(codigo, 0, texto)
        self.assertIn("Puesta la etiqueta v1.0.0", texto)
        self.assertIn("git push origin v1.0.0", texto)
        self.assertEqual(self.git("tag", "--list"), "v1.0.0")
        self.assertEqual(self.git("cat-file", "-t", "v1.0.0"), "tag")
        self.assertEqual(subprocess.run(["git", "-C", str(self.remoto), "tag", "--list"], capture_output=True).stdout.strip(), b"")

    def test_con_empujar_la_sube_al_remoto(self) -> None:
        codigo, texto = self.correr("--empujar")
        self.assertEqual(codigo, 0, texto)
        self.assertEqual(subprocess.run(["git", "-C", str(self.remoto), "tag", "--list"], capture_output=True).stdout.strip(), b"v1.0.0")

    def test_simular_no_crea_nada(self) -> None:
        codigo, texto = self.correr("--simular")
        self.assertEqual(codigo, 0, texto)
        self.assertIn("Se pondría la etiqueta v1.0.0", texto)
        self.assertEqual(self.git("tag", "--list"), "")

    def test_no_repite_una_etiqueta_que_ya_existe(self) -> None:
        self.assertEqual(self.correr()[0], 0)
        codigo, texto = self.correr()
        self.assertEqual(codigo, 2)
        self.assertIn("ya existe", texto)

    def test_exige_que_la_version_este_publicada_en_el_changelog(self) -> None:
        (self.raiz / "README.md").write_text(ARCHIVOS["README.md"].replace("1.0.0", "1.1.0", 1), encoding="utf-8")
        self.git("commit", "-q", "-am", "dos")
        self.git("push", "-q", "origin", "main")
        codigo, texto = self.correr()
        self.assertEqual(codigo, 2)
        self.assertIn("publica antes la versión", texto)

    def test_solo_en_main_limpio_y_al_dia_con_el_remoto(self) -> None:
        (self.raiz / "suelto.txt").write_text("x", encoding="utf-8")
        codigo, texto = self.correr()
        self.assertEqual((codigo, "cambios sin guardar" in texto), (2, True))
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "local")  # main por delante del remoto
        codigo, texto = self.correr()
        self.assertEqual((codigo, "origin/main" in texto), (2, True))
        self.git("push", "-q", "origin", "main")
        self.git("checkout", "-q", "-b", "trabajo")
        codigo, texto = self.correr()
        self.assertEqual((codigo, "rama principal" in texto), (2, True))
        self.assertEqual(self.git("tag", "--list"), "")


if __name__ == "__main__":
    unittest.main()
