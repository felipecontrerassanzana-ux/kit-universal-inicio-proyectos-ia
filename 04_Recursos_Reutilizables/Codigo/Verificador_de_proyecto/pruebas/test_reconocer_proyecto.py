"""Pruebas del reconocimiento previo de un proyecto con carpetas temporales sintéticas."""

from __future__ import annotations

import hashlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import reconocer_proyecto as rp  # noqa: E402

ESTADO = "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-001. Detalle en la memoria.\n"


def escribir(raiz: Path, ruta: str, texto: str) -> None:
    destino = raiz / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")


def memoria(version: str | None) -> str:
    declara = f"- Versión del kit adoptada: {version}.\n" if version else ""
    return f"# Memoria\n\n## Estado vigente\n\n{declara}Todo en orden.\n\n## Historia\n\nAntes.\n"


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name) / "proyecto"
        self.raiz.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def proyecto(self, version: str | None = "3.5.0") -> None:
        escribir(self.raiz, "AGENTS.md", ESTADO + "\nReglas.\n")
        escribir(self.raiz, "CLAUDE.md", "@AGENTS.md\n")
        escribir(self.raiz, "Documentos/MEMORIA_PERSISTENTE.md", memoria(version))


class PruebasInforme(Base):
    def test_el_informe_tiene_sus_secciones_y_lo_que_dice_el_proyecto(self) -> None:
        self.proyecto()
        texto = rp.informe(self.raiz, "3.10.1")
        for titulo in ("## Resumen", "## Git", "## Archivos del kit", "## Documentos", "## Hallazgos mecánicos"):
            self.assertIn(titulo, texto)
        self.assertIn("Estado: EN_EJECUCION desde 2026-01-01", texto)
        self.assertIn("importa AGENTS.md", texto)
        self.assertIn("`Documentos/MEMORIA_PERSISTENTE.md`", texto)
        self.assertIn("heurística", texto)

    def test_situacion_a_sin_nada_del_kit(self) -> None:
        escribir(self.raiz, "notas.md", "# Notas\n")
        self.assertIn("(a) no tiene entrada, reglas ni memoria persistente", rp.informe(self.raiz, "3.10.1"))

    def test_version_declarada_acepta_kit_universal_y_prefiere_la_linea_de_estado(self) -> None:
        self.assertEqual(rp.version_declarada("Estado: EN_EJECUCION · Kit Universal 3.10.0\n"), "3.10.0")
        texto = "# M\n\n- D-063 kit 3.5.0\n- Estado: EN_EJECUCION; Kit Universal 3.10.0\n"
        self.assertEqual(rp.version_declarada(texto), "3.10.0")
        self.assertEqual(rp.version_declarada("- D-063 kit 3.5.0\n"), "3.5.0")
        self.assertIsNone(rp.version_declarada("nada\n"))

    def test_situacion_b_sin_version_declarada(self) -> None:
        self.proyecto(version=None)
        self.assertIn("(b) tiene algo de eso, pero sin declarar la versión del kit", rp.informe(self.raiz, "3.10.1"))

    def test_situacion_c_version_anterior_y_version_al_dia(self) -> None:
        self.proyecto("3.5.0")
        self.assertIn("(c) declara la versión 3.5.0, anterior a la vigente 3.10.1", rp.informe(self.raiz, "3.10.1"))
        self.assertIn("no hay nada que adoptar por versión", rp.informe(self.raiz, "3.5.0"))
        self.assertIn("(c) declara la versión 3.5.0, anterior a la vigente 3.10.1", rp.informe(self.raiz, "3.10.1"))

    def test_las_versiones_se_comparan_como_numeros(self) -> None:
        self.proyecto("3.9.0")
        self.assertIn("(c)", rp.informe(self.raiz, "3.10.1"))
        self.assertNotIn("(c)", rp.informe(self.raiz, "3.9.0"))

    def test_sin_version_vigente_lo_dice(self) -> None:
        self.proyecto("3.5.0")
        self.assertIn("no se pudo saber la vigente", rp.informe(self.raiz, None))

    def test_el_informe_es_compacto_aunque_el_proyecto_sea_grande(self) -> None:
        self.proyecto()
        for n in range(150):
            escribir(self.raiz, f"Documentos/Tema {n // 10}/doc_{n:03d}.md",
                     "".join(f"## Sección {k} del documento {n}\n\n" + "texto " * 80 + "\n\n" for k in range(12)))
        texto = rp.informe(self.raiz, "3.10.1")
        self.assertLess(len(texto.encode("utf-8")), 12 * 1024)
        self.assertIn("(+", texto)

    def test_secretos_rutas_absolutas_copias_y_documentos_sin_enlazar(self) -> None:
        self.proyecto()
        valor = "ghp_" + "a1B2c3D4" * 4 + "e5F6"
        escribir(self.raiz, "notas.md", f"clave {valor}\nVer C:\\Users\\Alguien\\Documents\\x.txt\n")
        escribir(self.raiz, "Informe final_final.md", "# Informe\n")
        escribir(self.raiz, "Documentos/suelto.md", "# Suelto\n")
        texto = rp.informe(self.raiz, "3.10.1")
        self.assertNotIn(valor, texto)
        self.assertIn("ERROR secretos: notas.md:1", texto)
        self.assertIn("`notas.md:2`", texto)
        self.assertIn("`Informe final_final.md`", texto)
        self.assertIn("`Documentos/suelto.md`", texto)

    def test_un_documento_enlazado_no_se_marca_como_sin_enlazar(self) -> None:
        self.proyecto()
        escribir(self.raiz, "README.md", "[detalle](Documentos/detalle.md)\n")
        escribir(self.raiz, "Documentos/detalle.md", "# Detalle\n")
        self.assertNotIn("`Documentos/detalle.md`", rp.informe(self.raiz, "3.10.1").split("que ningún otro enlaza")[-1])

    def test_las_carpetas_historicas_no_se_esquematizan_ni_cuentan_como_vigentes(self) -> None:
        self.proyecto("3.5.0")
        # una copia de la memoria dentro de una carpeta histórica, más cercana a la raíz, no debe elegirse
        escribir(self.raiz, "Historico/MEMORIA_PERSISTENTE.md", memoria("1.0.0"))
        escribir(self.raiz, "Historico/corte/enorme.md", "# Corte\n\n" + "texto " * 600)
        texto = rp.informe(self.raiz, "3.10.1")
        self.assertIn("declara la versión 3.5.0", texto)
        self.assertNotIn("1.0.0", texto)
        self.assertIn("carpetas cuyo nombre indica historia o copias", texto)
        self.assertNotIn("Historico/corte/enorme.md", texto.split("## Documentos")[1].split("## Hallazgos")[0])

    def test_solo_lee_no_escribe_nada(self) -> None:
        self.proyecto()
        escribir(self.raiz, "x.md", "# X\n")

        def huellas() -> dict[str, str]:
            return {p.relative_to(self.raiz).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in self.raiz.rglob("*") if p.is_file()}
        antes = huellas()
        rp.informe(self.raiz, "3.10.1")
        self.assertEqual(huellas(), antes)


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class PruebasGit(Base):
    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.raiz), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       check=True, capture_output=True)

    def test_resume_la_rama_el_ultimo_commit_y_oculta_credenciales_del_remoto(self) -> None:
        self.proyecto()
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "primer commit de prueba")
        self.git("remote", "add", "origin", "https://usuario:secreto123@ejemplo.org/x/y.git")
        texto = rp.informe(self.raiz, "3.10.1")
        self.assertIn("primer commit de prueba", texto)
        self.assertIn("ejemplo.org/x/y.git", texto)
        self.assertNotIn("secreto123", texto)
        self.assertIn("Cambios sin guardar: 0", texto)

    def test_no_cuenta_ni_lee_lo_que_git_ignora(self) -> None:
        self.proyecto()
        escribir(self.raiz, ".gitignore", "salidas/\n")
        for n in range(5):
            escribir(self.raiz, f"salidas/log_{n}.md", "# basura\n")
        self.git("init", "-q")
        texto = rp.informe(self.raiz, "3.10.1")
        self.assertIn("que Git ignora", texto)
        self.assertNotIn("salidas/log_", texto)

    def test_sin_git_lo_dice(self) -> None:
        self.proyecto()
        self.assertIn("No es un repositorio Git", rp.informe(self.raiz, "3.10.1"))


class PruebasOrden(Base):
    def test_la_salida_dentro_del_proyecto_se_rechaza_y_fuera_se_escribe(self) -> None:
        self.proyecto()
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(rp.main([str(self.raiz), "--salida", str(self.raiz / "informe.md")]), 2)
            self.assertFalse((self.raiz / "informe.md").exists())
            fuera = self.raiz.parent / "informe.md"
            self.assertEqual(rp.main([str(self.raiz), "--salida", str(fuera)]), 0)
        self.assertIn("# Reconocimiento de «proyecto»", fuera.read_text(encoding="utf-8"))

    def test_carpeta_inexistente_sale_con_2(self) -> None:
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(rp.main([str(self.raiz / "no_existe")]), 2)


class PruebasCarpeta(Base):
    def test_un_proyecto(self) -> None:
        self.proyecto()
        self.assertIn("\nCARPETA: UN_PROYECTO\n", rp.informe(self.raiz, None))

    def test_carpeta_que_contiene_el_kit_no_se_reconoce(self) -> None:
        for ruta in ("Kit/01_Inicio_Universal/a.md", "Kit/04_Recursos_Reutilizables/b.md"):
            escribir(self.raiz, ruta, "x\n")
        texto = rp.informe(self.raiz, None)
        self.assertIn("CARPETA: CONTIENE_EL_KIT", texto)
        self.assertNotIn("## Resumen", texto)

    def test_carpeta_que_agrupa_proyectos(self) -> None:
        escribir(self.raiz, "Uno/AGENTS.md", ESTADO)
        escribir(self.raiz, "Dos/CLAUDE.md", "@AGENTS.md\n")
        escribir(self.raiz, "Notas/a.md", "x\n")
        texto = rp.informe(self.raiz, None)
        self.assertIn("CARPETA: AGRUPA_PROYECTOS", texto)
        self.assertIn("Dos, Uno", texto)

    def test_una_sola_subcarpeta_con_reglas_es_un_proyecto(self) -> None:
        self.proyecto()
        escribir(self.raiz, "Modulo/AGENTS.md", ESTADO)
        self.assertIn("CARPETA: UN_PROYECTO", rp.informe(self.raiz, None))

    def test_tablero_lista_cada_proyecto_y_omite_el_kit_y_las_carpetas_sueltas(self) -> None:
        escribir(self.raiz, "Uno/AGENTS.md", ESTADO)
        escribir(self.raiz, "Uno/Documentos/MEMORIA_PERSISTENTE.md", memoria("3.19.0"))
        escribir(self.raiz, "Dos/CLAUDE.md", "@AGENTS.md\n")
        escribir(self.raiz, "Dos/Documentos/MEMORIA_PERSISTENTE.md", memoria("3.0.0"))
        escribir(self.raiz, "Notas/a.md", "x\n")
        escribir(self.raiz, "Kit/01_Inicio_Universal/a.md", "x\n")
        escribir(self.raiz, "Kit/04_Recursos_Reutilizables/b.md", "x\n")
        texto = rp.tablero(self.raiz, "3.19.0") or ""
        self.assertIn("| Uno | EN_EJECUCION | 3.19.0 |", texto)
        self.assertIn("| Dos | sin línea de estado | 3.0.0 (atrasada) |", texto)
        self.assertNotIn("| Kit |", texto)
        self.assertNotIn("| Notas |", texto)
        self.assertIn("Notas", texto.split("no se tomaron por proyectos")[1])

    def test_tablero_sin_proyectos_devuelve_none(self) -> None:
        escribir(self.raiz, "Notas/a.md", "x\n")
        self.assertIsNone(rp.tablero(self.raiz, None))

    def test_tablero_cuenta_cambios_sin_guardar_y_el_bloqueo(self) -> None:
        escribir(self.raiz, "Uno/AGENTS.md", ESTADO)
        escribir(self.raiz, "Uno/.claude/settings.json", '{"permissions": {"deny": ["Edit(**)"]}}')
        subprocess.run(["git", "-C", str(self.raiz / "Uno"), "init", "-q"], check=True)
        texto = rp.tablero(self.raiz, None) or ""
        fila = next(l for l in texto.split("\n") if l.startswith("| Uno |"))
        self.assertIn("2 sin guardar, el más viejo de hace 0 d", fila)
        self.assertIn("| sí |", fila)

    def test_tablero_sin_git_ni_bloqueo(self) -> None:
        escribir(self.raiz, "Uno/AGENTS.md", ESTADO)
        fila = next(l for l in (rp.tablero(self.raiz, None) or "").split("\n") if l.startswith("| Uno |"))
        self.assertIn("| sin Git | no |", fila)

    def test_contenedor_por_linea_de_comandos(self) -> None:
        escribir(self.raiz, "Uno/AGENTS.md", ESTADO)
        salida = io.StringIO()
        with redirect_stdout(salida):
            codigo = rp.main([str(self.raiz), "--contenedor"])
        self.assertEqual(codigo, 0)
        self.assertIn("# Tablero de proyectos", salida.getvalue())
        errores = io.StringIO()
        with redirect_stderr(errores):
            self.assertEqual(rp.main([str(self.raiz / "Uno" / "vacia-no-existe"), "--contenedor"]), 2)
        (self.raiz / "Vacia").mkdir()
        with redirect_stderr(errores):
            self.assertEqual(rp.main([str(self.raiz / "Vacia"), "--contenedor"]), 2)


class PruebasMemoriaYVersionDeclarada(Base):
    """RK-128: la memoria con otro nombre y la versión escrita con dos puntos o énfasis."""

    def test_la_version_se_reconoce_con_dos_puntos_enfasis_y_espacios(self) -> None:
        for texto in ("Kit: 3.3.2", "Kit Universal: 3.3.2", "**Kit:** 3.3.2", "**Kit**: 3.3.2", "kit 3.5.0", "Kit v3.5.0",
                      "Kit — 3.5.0", "Versión del kit: 3.3.2"):
            esperada = texto.split()[-1].lstrip("v")
            self.assertEqual(rp.version_declarada(texto), esperada, texto)

    def test_la_version_no_se_toma_de_un_nombre_de_archivo_ni_de_otra_palabra(self) -> None:
        for texto in ("kit-3.19.0.zip", "toolkit 2.1.0", "Kit de herramientas", "kit_3.1.0"):
            self.assertIsNone(rp.version_declarada(texto), texto)

    def test_el_tablero_muestra_la_version_de_una_memoria_con_otro_nombre(self) -> None:
        carpeta = self.raiz / "Contenedor" / "Uno"
        escribir(carpeta, "AGENTS.md", "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-1. Detalle en `ESTADO.md`.\n\nReglas.\n")
        escribir(carpeta, "ESTADO.md", "# Estado\n\n## Estado vigente\n\nKit: 3.19.0\n")
        fila = rp.fila_de_proyecto(carpeta, "3.19.0")
        self.assertEqual(fila[2], "3.19.0")


if __name__ == "__main__":
    unittest.main()
