"""Pruebas del verificador de proyecto con carpetas temporales sintéticas."""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import verificar_proyecto as vp  # noqa: E402

ESTADO = "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-001. Detalle en la memoria.\n"
MEMORIA = "# Memoria\n\n## Estado vigente\n\nTodo en orden.\n\n## Historia\n\nAntes.\n"


def escribir(raiz: Path, ruta: str, texto: str) -> None:
    destino = raiz / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")


def proyecto_sano(raiz: Path) -> None:
    escribir(raiz, "AGENTS.md", ESTADO + "\nReglas.\n")
    escribir(raiz, "CLAUDE.md", "@AGENTS.md\n")
    escribir(raiz, "Documentos/MEMORIA_PERSISTENTE.md", MEMORIA)


def categorias(hallazgos: list[vp.Hallazgo]) -> list[str]:
    return sorted(f"{h.nivel}:{h.categoria}" for h in hallazgos)


class PruebasVerificador(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        proyecto_sano(self.raiz)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_proyecto_sano_no_da_hallazgos(self) -> None:
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_sin_agents(self) -> None:
        (self.raiz / "AGENTS.md").unlink()
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["ERROR:reglas"])

    def test_sin_linea_de_estado(self) -> None:
        escribir(self.raiz, "AGENTS.md", "# Reglas\n\nSolo reglas.\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["ERROR:reglas"])

    def test_linea_de_estado_con_encabezado_antes(self) -> None:
        escribir(self.raiz, "AGENTS.md", "# Reglas\n\n" + ESTADO)
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_agents_sobre_el_tope_de_codex(self) -> None:
        escribir(self.raiz, "AGENTS.md", ESTADO + "x" * vp.TOPE_AGENTS)
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["ERROR:reglas"])

    def test_claude_sin_importar_agents(self) -> None:
        escribir(self.raiz, "CLAUDE.md", "Otras cosas.\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["AVISO:reglas"])

    def test_marcador_de_ruta_sin_resolver(self) -> None:
        escribir(self.raiz, "AGENTS.md", ESTADO + "Detalle: [RUTA_DEL_KIT]/x.md\n")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["ERROR:marcadores"])
        self.assertIn("AGENTS.md:2", hallazgos[0].donde)

    def test_un_dato_vencido_o_con_fecha_mal_escrita_se_avisa(self) -> None:
        hoy = date(2026, 11, 3)
        escribir(self.raiz, "Documentos/MEMORIA_PERSISTENTE.md",
                 "# Memoria\n\n## Estado vigente\n\n- Precio [vence 2026-11-01]\n- Plazo [vence 2026-12-01]\n- Cifra [vence mañana]\n- Algo [INFERIDO]\n\n## Historia\n\n- Viejo [vence 2020-01-01]\n")
        hallazgos = vp.verificar(self.raiz, hoy)
        self.assertEqual(categorias(hallazgos), ["AVISO:vigencia", "AVISO:vigencia"])
        mensajes = " | ".join(h.mensaje for h in hallazgos)
        self.assertIn("venció el 2026-11-01", mensajes)
        self.assertIn("«[vence mañana]» no es una fecha", mensajes)
        self.assertNotIn("2020", mensajes)  # la historia no cuenta
        self.assertNotIn("2026-12-01", mensajes)

    def test_un_documento_con_otra_version_que_la_memoria_se_avisa(self) -> None:
        escribir(self.raiz, "Documentos/MEMORIA_PERSISTENTE.md",
                 "# Memoria\n\n## Estado vigente — 2026-11-04, versión 0.14.0\n\n- Todo al día.\n\n## Historia\n\n- Versión 0.1.0 inicial\n")
        escribir(self.raiz, "README.md", "# Proyecto\n\nVersión: 0.13.0\n")
        escribir(self.raiz, "ROADMAP.md", "# Hoja\n\nVersión actual 0.14.0\n")
        escribir(self.raiz, "Documentos/GUIA_X.md", "Versión: 0.9.0\n")  # fuera de la raíz: no cuenta
        hallazgos = vp.comprobar_versiones(self.raiz, vp.archivos(self.raiz))
        self.assertEqual(categorias(hallazgos), ["AVISO:versiones"])
        self.assertEqual(hallazgos[0].donde, "README.md")
        self.assertIn("0.13.0", hallazgos[0].mensaje)
        self.assertIn("0.14.0", hallazgos[0].mensaje)

    def test_sin_version_en_la_memoria_no_hay_hallazgos_de_versiones(self) -> None:
        escribir(self.raiz, "README.md", "Versión: 9.9.9\n")
        self.assertEqual(vp.comprobar_versiones(self.raiz, vp.archivos(self.raiz)), [])

    def test_sin_marcas_de_vencimiento_no_hay_hallazgos_de_vigencia(self) -> None:
        self.assertEqual(vp.comprobar_vigencia(self.raiz, vp.archivos(self.raiz)), [])

    def test_memoria_ausente_y_sin_estado_vigente(self) -> None:
        (self.raiz / "Documentos/MEMORIA_PERSISTENTE.md").unlink()
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["AVISO:memoria"])
        escribir(self.raiz, "MEMORIA_PERSISTENTE.md", "# Memoria\n\nSin apartado.\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["AVISO:memoria"])

    def test_estado_vigente_demasiado_grande(self) -> None:
        escribir(self.raiz, "Documentos/MEMORIA_PERSISTENTE.md",
                 "## Estado vigente\n\n" + "linea\n" * 2000 + "\n## Historia\n\nAntes.\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["AVISO:memoria"])

    def test_estado_vigente_grande_pero_historia_fuera_del_apartado(self) -> None:
        escribir(self.raiz, "Documentos/MEMORIA_PERSISTENTE.md",
                 "## Estado vigente\n\nBreve.\n\n## Historia\n\n" + "linea\n" * 5000)
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_registro_historico_grande(self) -> None:
        escribir(self.raiz, "Documentos/MEMORIA_HISTORIA.md", "linea\n" * 36000)  # 216 KB, sobre el umbral de 200 KB
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["AVISO:registros"])
        self.assertIn("MEMORIA_HISTORIA.md", hallazgos[0].donde)

    def test_un_registro_de_190_kb_no_se_avisa_bajo_el_umbral_de_200_kb(self) -> None:
        escribir(self.raiz, "Documentos/MEMORIA.md", "linea\n" * 32000)  # unos 188 KiB, como los registros de 190 KB que hay en uso
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_un_registro_de_100_kb_no_se_avisa_porque_dividirlo_no_ahorra(self) -> None:
        escribir(self.raiz, "Documentos/MEMORIA_HISTORIA.md", "linea\n" * 17000)  # unos 100 KB
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_secreto_se_informa_sin_mostrar_el_valor(self) -> None:
        valor = "ghp_" + "a1B2c3D4" * 4 + "e5F6"
        escribir(self.raiz, "notas.md", f"Mi token es {valor}\n")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["ERROR:secretos"])
        self.assertNotIn(valor, str(hallazgos[0]))
        self.assertIn("notas.md:1", hallazgos[0].donde)

    def test_contrasena_asignada_y_marcador_de_lugar(self) -> None:
        escribir(self.raiz, "config.yaml", "password: " + "Tr0ub4dor" + "9xQ\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["ERROR:secretos"])
        escribir(self.raiz, "config.yaml", "password: <la guarda el gestor>\nclave: ver el gestor\n")
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_enlace_roto_y_enlaces_validos(self) -> None:
        escribir(self.raiz, "README.md", "[bien](AGENTS.md#reglas) [web](https://x.org) [roto](no_existe.md)\n")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["ERROR:enlaces"])
        self.assertIn("README.md:1", hallazgos[0].donde)

    def test_bloques_de_codigo_y_carpetas_excluidas_se_ignoran(self) -> None:
        escribir(self.raiz, "README.md", "```\n[roto](no.md)\n```\n")
        escribir(self.raiz, "node_modules/x/LEEME.md", "[roto](no.md)\npassword: Tr0ub4dor9xQ\n")
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_solo_lee_no_escribe_nada(self) -> None:
        def huellas() -> dict[str, str]:
            return {p.relative_to(self.raiz).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in self.raiz.rglob("*") if p.is_file()}
        antes = huellas()
        vp.verificar(self.raiz)
        self.assertEqual(huellas(), antes)

    def test_enlaces_rotos_en_una_carpeta_historica_son_un_aviso(self) -> None:
        escribir(self.raiz, "07-historico/corte/informe.md", "[roto](../x.md)\n")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["AVISO:enlaces"])
        self.assertIn("corte congelado", hallazgos[0].mensaje)

    def test_varios_enlaces_rotos_de_un_documento_dan_un_solo_hallazgo(self) -> None:
        escribir(self.raiz, "README.md", "[a](a.md) [b](b.md)\n\n[c](c.md)\n")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["ERROR:enlaces"])
        self.assertIn("tiene 3 enlaces rotos", hallazgos[0].mensaje)
        self.assertIn("README.md:1", hallazgos[0].donde)

    def test_enlace_con_angulos_espacios_y_parentesis_se_comprueba(self) -> None:
        # Fallo observado (C-59): un destino entre ángulos con espacios y paréntesis no se contaba como roto.
        escribir(self.raiz, "README.md", "[roto](<Informe 2026 (borrador B).pdf>) [bien](<Otro informe (v2).md>)\n")
        escribir(self.raiz, "Otro informe (v2).md", "x\n")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["ERROR:enlaces"])
        self.assertIn("Informe 2026 (borrador B).pdf", hallazgos[0].mensaje)
        self.assertIn("que no existe", hallazgos[0].mensaje)

    def test_un_enlace_que_empieza_con_barra_no_es_relativo_y_se_ignora(self) -> None:
        escribir(self.raiz, "README.md", "[sitio](/assets/logo.png)\n")
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_los_secretos_en_una_carpeta_historica_siguen_siendo_error(self) -> None:
        valor = "ghp_" + "a1B2c3D4" * 4 + "e5F6"
        escribir(self.raiz, "Historico/nota.md", f"token {valor}\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["ERROR:secretos"])

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.raiz), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       check=True, capture_output=True)

    @unittest.skipUnless(shutil.which("git"), "requiere Git")
    def test_una_carpeta_de_credenciales_versionada_se_avisa(self) -> None:
        escribir(self.raiz, "99_Credenciales_Privadas/accesos.txt", "usuario y notas\n")
        escribir(self.raiz, "99_Credenciales_Privadas/otro.txt", "más\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(categorias(hallazgos), ["AVISO:credenciales"])
        self.assertEqual(hallazgos[0].donde, "99_Credenciales_Privadas")
        self.assertIn("versionado en Git (2 archivos)", hallazgos[0].mensaje)

    @unittest.skipUnless(shutil.which("git"), "requiere Git")
    def test_credenciales_ni_ignoradas_ni_versionadas_se_avisan(self) -> None:
        escribir(self.raiz, "secretos/notas.txt", "x\n")
        escribir(self.raiz, ".env", "A=1\n")
        self.git("init", "-q")
        hallazgos = vp.verificar(self.raiz)
        self.assertEqual(sorted(h.donde for h in hallazgos), [".env", "secretos"])
        self.assertTrue(all("no lo ignora" in h.mensaje for h in hallazgos))

    @unittest.skipUnless(shutil.which("git"), "requiere Git")
    def test_lo_ignorado_no_da_aviso_aunque_este_versionado_antes(self) -> None:
        escribir(self.raiz, ".gitignore", "99_Credenciales_Privadas/\n.env\n*.pem\n")
        escribir(self.raiz, "99_Credenciales_Privadas/accesos.txt", "x\n")
        escribir(self.raiz, ".env", "A=1\n")
        escribir(self.raiz, "claves/servidor.pem", "x\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("add", "-f", ".env")
        self.git("commit", "-q", "-m", "base")
        donde = sorted(h.donde for h in vp.comprobar_credenciales(self.raiz))
        # .env está ignorado pero versionado a la fuerza: se avisa; la carpeta ignorada y el .pem ignorado, no
        self.assertEqual(donde, [".env"])

    @unittest.skipUnless(shutil.which("git"), "requiere Git")
    def test_nombres_que_no_son_credenciales_ni_ejemplos_no_dan_aviso(self) -> None:
        escribir(self.raiz, "secretaria/acta.txt", "x\n")  # «secretaria» no es «secreto»
        escribir(self.raiz, ".env.example", "A=\n")
        escribir(self.raiz, "docs/guia_de_tokens.md", "x\n")  # documentación
        escribir(self.raiz, "herramientas/escanear_secretos.py", "x\n")  # código
        self.git("init", "-q")
        self.assertEqual(vp.comprobar_credenciales(self.raiz), [])

    def test_sin_git_no_comprueba_credenciales(self) -> None:
        escribir(self.raiz, "99_Credenciales_Privadas/accesos.txt", "x\n")
        self.assertEqual(vp.comprobar_credenciales(self.raiz), [])

    def escribir_bytes(self, ruta: str, datos: bytes) -> None:
        destino = self.raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(datos)

    def test_saltos_de_linea_mezclados_dan_aviso(self) -> None:
        self.escribir_bytes("docs/notas.md", b"uno\r\ndos\ntres\r\n")
        hallazgos = vp.comprobar_bytes(self.raiz, vp.archivos(self.raiz))
        self.assertEqual(categorias(hallazgos), ["AVISO:bytes"])
        self.assertIn("2 CRLF y 1 LF", hallazgos[0].mensaje)

    def test_un_solo_estilo_de_saltos_no_da_aviso(self) -> None:
        self.escribir_bytes("docs/a.md", b"uno\r\ndos\r\n")
        self.escribir_bytes("docs/b.md", b"uno\ndos\n")
        self.assertEqual(vp.comprobar_bytes(self.raiz, vp.archivos(self.raiz)), [])

    def test_ps1_con_tildes_sin_bom_da_aviso_y_con_bom_no(self) -> None:
        self.escribir_bytes("scripts/sin.ps1", "Write-Host 'acción'\r\n".encode("utf-8"))
        self.escribir_bytes("scripts/con.ps1", b"\xef\xbb\xbf" + "Write-Host 'acción'\r\n".encode("utf-8"))
        self.escribir_bytes("scripts/ascii.ps1", b"Write-Host 'hola'\r\n")
        hallazgos = vp.comprobar_bytes(self.raiz, vp.archivos(self.raiz))
        self.assertEqual([h.donde for h in hallazgos], ["scripts/sin.ps1"])

    def test_cmd_con_lf_o_con_tildes_da_aviso(self) -> None:
        self.escribir_bytes("lanzar.cmd", b"@echo off\necho hola\n")
        self.escribir_bytes("tilde.bat", "@echo off\r\necho acción\r\n".encode("utf-8"))
        self.escribir_bytes("bueno.cmd", b"@echo off\r\necho hola\r\n")
        hallazgos = vp.comprobar_bytes(self.raiz, vp.archivos(self.raiz))
        self.assertEqual(sorted(h.donde for h in hallazgos), ["lanzar.cmd", "tilde.bat"])

    def test_bytes_no_mira_carpetas_historicas_ni_binarios(self) -> None:
        self.escribir_bytes("historico/nota.md", b"uno\r\ndos\n")
        self.escribir_bytes("imagen.png", b"\x89PNG\r\n\x1a\n\n\r\n\n")
        self.assertEqual(vp.comprobar_bytes(self.raiz, vp.archivos(self.raiz)), [])

    def test_verificar_incluye_los_bytes(self) -> None:
        self.escribir_bytes("docs/notas.md", b"uno\r\ndos\n")
        self.assertIn("AVISO:bytes", categorias(vp.verificar(self.raiz)))


class PruebasUbicarMemoria(unittest.TestCase):
    """RK-128: la memoria que nombra la línea de estado vale aunque no se llame MEMORIA_PERSISTENTE.md."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        escribir(self.raiz, "AGENTS.md", "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-1. Detalle en `docs/ESTADO.md`.\n\nReglas.\n")
        escribir(self.raiz, "CLAUDE.md", "@AGENTS.md\n")
        escribir(self.raiz, "docs/ESTADO.md", MEMORIA)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_halla_la_memoria_que_nombra_la_linea_de_estado(self) -> None:
        self.assertEqual(vp.ubicar_memoria(self.raiz, vp.archivos(self.raiz)), self.raiz / "docs/ESTADO.md")
        self.assertEqual(vp.verificar(self.raiz), [])

    def test_revisa_el_tamano_de_la_memoria_con_otro_nombre(self) -> None:
        escribir(self.raiz, "docs/ESTADO.md", "## Estado vigente\n\n" + "linea\n" * 2000 + "\n## Historia\n\nAntes.\n")
        self.assertEqual(categorias(vp.verificar(self.raiz)), ["AVISO:memoria"])

    def test_la_linea_de_estado_gana_sobre_una_memoria_con_el_nombre_fijo(self) -> None:
        escribir(self.raiz, "MEMORIA_PERSISTENTE.md", "# Otra\n")
        self.assertEqual(vp.ubicar_memoria(self.raiz, vp.archivos(self.raiz)), self.raiz / "docs/ESTADO.md")

    def test_si_la_ruta_nombrada_no_existe_cae_al_nombre_fijo(self) -> None:
        (self.raiz / "docs/ESTADO.md").unlink()
        escribir(self.raiz, "Documentos/MEMORIA_PERSISTENTE.md", MEMORIA)
        self.assertEqual(vp.ubicar_memoria(self.raiz, vp.archivos(self.raiz)), self.raiz / "Documentos/MEMORIA_PERSISTENTE.md")

    def test_una_copia_en_carpeta_historica_no_cuenta(self) -> None:
        (self.raiz / "docs/ESTADO.md").unlink()
        escribir(self.raiz, "Historico/MEMORIA_PERSISTENTE.md", MEMORIA)
        self.assertIsNone(vp.ubicar_memoria(self.raiz, vp.archivos(self.raiz)))

    def test_verificar_acepta_los_archivos_ya_recorridos(self) -> None:
        todos = vp.archivos(self.raiz)
        self.assertEqual(categorias(vp.verificar(self.raiz, todos=todos)), categorias(vp.verificar(self.raiz)))


if __name__ == "__main__":
    unittest.main()


class TandaDos(unittest.TestCase):
    def test_secretos_en_codigo_y_pruebas_siguen_siendo_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            for nombre in ("app.py", "pruebas/test_app.py"):
                escribir(raiz, nombre, "token = '" + "ghp_" + "a1" * 20 + "'\n")
            hallazgos = vp.comprobar_secretos(raiz, list(raiz.rglob("*.py")))
            self.assertEqual(len(hallazgos), 2)
            self.assertTrue(all(h.nivel == "ERROR" for h in hallazgos))

    def test_imagen_rota(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            escribir(raiz, "README.md", "![captura](falta.png)")
            self.assertTrue(vp.comprobar_enlaces(raiz, [raiz / "README.md"]))


class CredencialesIgnoradas(unittest.TestCase):
    def test_local_ignorado_y_versionado_incluso_ignorado(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            subprocess.run(["git", "init", "-q", str(raiz)], check=True, capture_output=True)
            escribir(raiz, ".gitignore", ".env\n")
            escribir(raiz, ".env", "token = '" + "ghp_" + "a1" * 20 + "'")
            self.assertEqual(vp.comprobar_secretos(raiz, [raiz / ".env"]), [])
            subprocess.run(["git", "-C", str(raiz), "add", "-f", ".env"], check=True, capture_output=True)
            self.assertTrue(vp.comprobar_secretos(raiz, [raiz / ".env"]))
