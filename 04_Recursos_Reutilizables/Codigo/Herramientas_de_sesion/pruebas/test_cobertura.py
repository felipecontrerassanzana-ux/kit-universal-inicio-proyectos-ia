"""Pruebas del verificador de cobertura de lectura, con proyectos y registros de sesión sintéticos."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cobertura as cb  # noqa: E402
import sesion  # noqa: E402

AGENTS = (
    "# Reglas\n\n"
    "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-1. Detalle en `docs/MEMORIA_PERSISTENTE.md`.\n\n"
    "## Inicio de cada sesión\n\n"
    "- Leer el estado vigente de `docs/MEMORIA_PERSISTENTE.md`.\n"
    "- Leer `docs/ROADMAP.md` y el resumen de `docs/CASOS.md`.\n"
    "- Para el porqué, consultar `docs/HISTORIA.md`; no hace falta leerlo en cada sesión.\n\n"
    "## Otra sección\n\n"
    "- Ver `docs/OTRO.md`.\n"
)
MEMORIA = "# Memoria\n\n## Estado vigente — 2026-11-03\n\nTodo.\nSigue esto.\n\n## Historia\n\nAntes.\n"
ROADMAP = "# Roadmap\n\n" + "".join(f"- punto {i}\n" for i in range(1, 41))
CASOS = "# Casos\n\n## Resumen\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n## C-01\n\nDetalle largo.\n"


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name).resolve() / "Proyecto"
        for ruta, texto in (("AGENTS.md", AGENTS), ("docs/MEMORIA_PERSISTENTE.md", MEMORIA), ("docs/ROADMAP.md", ROADMAP),
                            ("docs/CASOS.md", CASOS), ("docs/HISTORIA.md", "# H\n\nx\n"), ("docs/OTRO.md", "# O\n")):
            destino = self.raiz / ruta
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(texto, encoding="utf-8")
        self.registro = Path(self._tmp.name) / "sesion.jsonl"
        self.eventos: list[dict] = [{"cwd": str(self.raiz)}]
        self.n = 0

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def usuario(self, texto: str) -> None:
        self.eventos.append({"type": "user", "message": {"role": "user", "content": texto}})

    def herramienta(self, nombre: str, entrada: dict, error: bool = False) -> None:
        self.n += 1
        ident = f"t{self.n}"
        self.eventos.append({"type": "assistant", "message": {"content": [{"type": "tool_use", "id": ident, "name": nombre, "input": entrada}]}})
        self.eventos.append({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": ident, "is_error": error}]}})

    def leer(self, ruta: str, **extra) -> None:
        self.herramienta("Read", {"file_path": str(self.raiz / ruta), **extra})

    def evaluar(self, comando: str = "retomar") -> tuple[list[str], int]:
        self.registro.write_text("\n".join(json.dumps(e) for e in self.eventos) + "\n", encoding="utf-8")
        return cb.evaluar(self.raiz, comando, self.registro)


class Requisitos(Base):
    def test_la_lista_junta_manifiesto_y_seccion_de_inicio_con_sus_modos(self) -> None:
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "retomar")}
        self.assertEqual(lista["AGENTS.md"].modo, "entero")
        self.assertEqual(lista["docs/MEMORIA_PERSISTENTE.md"].modo, "estado_vigente")
        self.assertEqual(lista["docs/ROADMAP.md"].modo, "entero")
        self.assertEqual((lista["docs/CASOS.md"].modo, lista["docs/CASOS.md"].seccion), ("seccion", "Resumen"))
        self.assertFalse(lista["docs/HISTORIA.md"].obligatorio)
        self.assertNotIn("docs/OTRO.md", lista)
        self.assertEqual(sum(1 for r in cb.requisitos(self.raiz, "retomar") if r.archivo.name == "MEMORIA_PERSISTENTE.md"), 1)

    def test_un_registro_historico_grande_se_busca_y_no_se_exige_entero(self) -> None:
        (self.raiz / "docs/DECISIONES.md").write_text("x\n" * 40000, encoding="utf-8")
        with (self.raiz / "AGENTS.md").open("a", encoding="utf-8") as f:
            f.write("")
        texto = AGENTS.replace("- Leer `docs/ROADMAP.md`", "- Leer `docs/DECISIONES.md` y `docs/ROADMAP.md`")
        (self.raiz / "AGENTS.md").write_text(texto, encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "retomar")}
        self.assertEqual(lista["docs/DECISIONES.md"].modo, "busqueda")

    def test_el_orden_de_arranque_de_inicio_proyecto_con_enlaces_y_clausulas(self) -> None:
        (self.raiz / "docs/DECISIONES.md").write_text("# D\n", encoding="utf-8")
        (self.raiz / "docs/aportes").mkdir()
        (self.raiz / "docs/aportes/README.md").write_text("# A\n", encoding="utf-8")
        (self.raiz / "docs/aportes/REGISTRO.md").write_text("# R\n", encoding="utf-8")
        (self.raiz / "docs/OTRO2.md").write_text("# O2\n", encoding="utf-8")
        (self.raiz / "INICIO_PROYECTO.md").write_text(
            "# Inicio y reanudación\n\nAplicación: carga AGENTS.md; CLAUDE.md lo importa.\n\n## Orden de arranque\n\n"
            "1. Leer el estado vigente de la [memoria](docs/MEMORIA_PERSISTENTE.md). La [historia](docs/HISTORIA.md), solo si hace falta.\n"
            "2. Buscar en el índice de [decisiones](docs/DECISIONES.md) las que cite el estado.\n"
            "3. Revisar los aportes: docs/aportes/README.md y REGISTRO.md.\n"
            "4. Según la tarea: [roadmap](docs/ROADMAP.md), [otro](<docs/OTRO.md>).\n"
            "5. [docs/OTRO2.md](docs/OTRO2.md): para ubicar cualquier otro documento. No hace falta leerlo entero.\n\n## Referencias\n\nVer [casos](docs/CASOS.md).\n",
            encoding="utf-8")
        (self.raiz / "AGENTS.md").write_text("# Reglas\n\nSin sección de inicio.\n", encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "retomar")}
        self.assertEqual(lista["INICIO_PROYECTO.md"].modo, "entero")
        self.assertEqual(lista["docs/MEMORIA_PERSISTENTE.md"].modo, "estado_vigente")
        self.assertTrue(lista["docs/MEMORIA_PERSISTENTE.md"].obligatorio)
        self.assertFalse(lista["docs/HISTORIA.md"].obligatorio)
        self.assertEqual(lista["docs/DECISIONES.md"].modo, "busqueda")
        self.assertTrue(lista["docs/aportes/README.md"].obligatorio)
        self.assertTrue(lista["docs/aportes/REGISTRO.md"].obligatorio)
        self.assertFalse(lista["docs/ROADMAP.md"].obligatorio)
        self.assertFalse(lista["docs/OTRO.md"].obligatorio)
        self.assertFalse(lista["docs/OTRO2.md"].obligatorio)
        self.assertNotIn("docs/CASOS.md", lista)
        self.assertNotIn("CLAUDE.md", lista)

    def test_enlaces_con_espacios_entre_angulos(self) -> None:
        (self.raiz / "Documentos/05 Decisiones").mkdir(parents=True)
        (self.raiz / "Documentos/05 Decisiones/DECISIONES.md").write_text("# D\n", encoding="utf-8")
        (self.raiz / "Documentos/05 Decisiones/HISTORIA.md").write_text("# H\n", encoding="utf-8")
        (self.raiz / "INICIO_PROYECTO.md").write_text(
            "# Inicio\n\n## Orden de lectura\n\n"
            "1. [Decisiones](<Documentos/05 Decisiones/DECISIONES.md>) y [roadmap](docs/ROADMAP.md).\n\n"
            "Consulta, no en cada sesión: [historia](<Documentos/05 Decisiones/HISTORIA.md>).\n", encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "retomar")}
        self.assertTrue(lista["Documentos/05 Decisiones/DECISIONES.md"].obligatorio)
        self.assertTrue(lista["docs/ROADMAP.md"].obligatorio)
        self.assertFalse(lista["Documentos/05 Decisiones/HISTORIA.md"].obligatorio)

    def test_encabezado_instruccion_inicial_con_lista_numerada_exige_cada_documento(self) -> None:
        # Caso real: «## Instrucción inicial…» no contiene «inicio» y la lista numerada no empieza con «Leer»;
        # antes la cobertura exigía solo el manifiesto y daba COMPLETA con documentos del inicio sin abrir.
        (self.raiz / "docs/ARQ.md").write_text("# A\n", encoding="utf-8")
        (self.raiz / "docs/APRENDIZAJES.md").write_text("# P\n", encoding="utf-8")
        (self.raiz / "docs/EXTRA.md").write_text("# E\n", encoding="utf-8")
        (self.raiz / "INICIO_PROYECTO.md").write_text(
            "# Iniciador\n\n## Identidad\n\n- Ver `docs/OTRO.md`.\n\n## Instrucción inicial para cualquier IA\n\n"
            "Antes de proponer cambios, lee íntegramente:\n\n1. `AGENTS.md`.\n2. `docs/ARQ.md`.\n"
            "3. `docs/APRENDIZAJES.md`.\n4. `docs/EXTRA.md`, cuando la tarea lo pida.\n\n## Regla de autorización\n\nVer `docs/AJENO.md`.\n",
            encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "recibir")}
        self.assertTrue(lista["docs/ARQ.md"].obligatorio)
        self.assertTrue(lista["docs/APRENDIZAJES.md"].obligatorio)
        self.assertFalse(lista["docs/EXTRA.md"].obligatorio)
        self.assertNotIn("docs/OTRO.md", lista)
        self.assertNotIn("docs/AJENO.md", lista)

    def test_una_carpeta_citada_en_la_lista_de_lectura_exige_sus_documentos(self) -> None:
        # «Los tres documentos de `docs/gob/`» (caso C-36): la lista cita la carpeta y no cada archivo.
        for nombre in ("A", "B", "C"):
            (self.raiz / "docs/gob").mkdir(exist_ok=True)
            (self.raiz / f"docs/gob/{nombre}.md").write_text("# x\n", encoding="utf-8")
        (self.raiz / "docs/entrega").mkdir()
        (self.raiz / "docs/entrega/LEEME.md").write_text("# L\n", encoding="utf-8")
        (self.raiz / "docs/enorme").mkdir()
        for i in range(cb.TOPE_CARPETA + 1):
            (self.raiz / f"docs/enorme/N{i}.md").write_text("# n\n", encoding="utf-8")
        (self.raiz / "INICIO_PROYECTO.md").write_text(
            "# Inicio\n\nLa entrega se conserva en `docs/entrega/`.\n\n## Orden de lectura\n\n"
            "1. Los tres documentos de `docs/gob/`, incluida la norma.\n2. Todo lo de `docs/enorme/`.\n"
            "3. Según la tarea: [otros](docs/entrega/).\n", encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "recibir")}
        for nombre in ("A", "B", "C"):
            self.assertTrue(lista[f"docs/gob/{nombre}.md"].obligatorio)
            self.assertEqual(lista[f"docs/gob/{nombre}.md"].modo, "entero")
        self.assertNotIn("docs/entrega/LEEME.md", {n for n, r in lista.items() if r.obligatorio})  # descripción y condicionada
        self.assertFalse(any(n.startswith("docs/enorme/") for n in lista))  # pasa el tope: es un registro, no una lista

    def test_agents_sin_seccion_de_inicio_toma_las_lineas_que_mandan_leer(self) -> None:
        (self.raiz / "AGENTS.md").write_text(
            "# Instrucciones\n\nLeer README.md, fuentes y `docs/ROADMAP.md` antes de modificar.\n\nAlcance: no comprar. Ver `docs/OTRO.md`.\n",
            encoding="utf-8")
        (self.raiz / "README.md").write_text("# R\n", encoding="utf-8")
        nombres = {r.nombre for r in cb.requisitos(self.raiz, "retomar")}
        self.assertIn("README.md", nombres)
        self.assertIn("docs/ROADMAP.md", nombres)
        self.assertNotIn("docs/OTRO.md", nombres)

    def test_lectura_condicionada_a_la_tarea_es_consulta(self) -> None:
        texto = AGENTS.replace("- Para el porqué, consultar `docs/HISTORIA.md`; no hace falta leerlo en cada sesión.",
                               "Lea `docs/ROADMAP.md`. Si el cambio toca diseño, lea también `docs/HISTORIA.md`.")
        (self.raiz / "AGENTS.md").write_text(texto, encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "retomar")}
        self.assertTrue(lista["docs/ROADMAP.md"].obligatorio)
        self.assertFalse(lista["docs/HISTORIA.md"].obligatorio)

    def test_comando_desconocido(self) -> None:
        with self.assertRaises(cb.ErrorDeUso):
            cb.requisitos(self.raiz, "pausar")


class Evaluacion(Base):
    def test_powershell_parcial_y_lectura_pendiente_no_acreditan_entero(self):
        self.usuario("/kit-retomar")
        for ruta in ("AGENTS.md", "docs/MEMORIA_PERSISTENTE.md", "docs/CASOS.md"):
            self.leer(ruta)
        self.herramienta("PowerShell", {"command": f'Get-Content "{self.raiz / "docs/ROADMAP.md"}" | Select-Object -First 5'})
        self.assertEqual(self.evaluar()[1], 1)
        self.leer("docs/ROADMAP.md")
        self.eventos.pop()  # llamada sin resultado
        self.assertEqual(self.evaluar()[1], 1)

    def test_lectura_completa(self) -> None:
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.leer("AGENTS.md")
        self.leer("docs/MEMORIA_PERSISTENTE.md", offset=1, limit=8)
        self.leer("docs/ROADMAP.md")
        self.leer("docs/CASOS.md", offset=3, limit=6)
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 0, lineas)
        self.assertEqual(lineas[0], "COBERTURA: COMPLETA (retomar)")
        self.assertTrue(any("consulta sin leer" in l and "HISTORIA" in l for l in lineas))

    def test_lectura_parcial_dice_que_lineas_faltan(self) -> None:
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.leer("AGENTS.md")
        self.leer("docs/MEMORIA_PERSISTENTE.md")
        self.leer("docs/CASOS.md")
        self.leer("docs/ROADMAP.md", offset=1, limit=20)
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 1)
        falta = next(l for l in lineas if l.startswith("falta:"))
        self.assertIn("ROADMAP", falta)
        self.assertIn("21-42", falta)

    def test_una_busqueda_no_es_lectura_y_una_lectura_fallida_no_cuenta(self) -> None:
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.leer("AGENTS.md")
        self.leer("docs/MEMORIA_PERSISTENTE.md")
        self.leer("docs/CASOS.md")
        self.herramienta("Grep", {"pattern": "punto", "path": str(self.raiz / "docs/ROADMAP.md")})
        self.herramienta("Read", {"file_path": str(self.raiz / "docs/ROADMAP.md")}, error=True)
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 1)
        self.assertTrue(any(l.startswith("falta:") and "ROADMAP" in l for l in lineas))

    def test_lo_leido_antes_del_comando_no_cuenta(self) -> None:
        self.leer("docs/ROADMAP.md")
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.leer("AGENTS.md")
        self.leer("docs/MEMORIA_PERSISTENTE.md")
        self.leer("docs/CASOS.md")
        self.assertEqual(self.evaluar()[1], 1)

    def test_bash_cat_sed_y_leer_seccion_cuentan_y_retomar_muestra_el_estado(self) -> None:
        self.usuario("/kit-retomar")
        self.herramienta("Bash", {"command": "cd x && cat AGENTS.md"})
        self.herramienta("Bash", {"command": "python sesion.py retomar"})
        self.herramienta("Bash", {"command": "sed -n '1,30p' docs/ROADMAP.md; sed -n '31,42p' docs/ROADMAP.md"})
        self.herramienta("Bash", {"command": f'python leer_seccion.py "{self.raiz / "docs/CASOS.md"}" "Resumen"'})
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 0, lineas)
        self.assertTrue(any("mostrado entero por `sesion.py retomar`" in l for l in lineas))

    def test_leer_seccion_con_variables_de_shell_y_bucle_cuenta(self) -> None:
        # Fallo observado en una adopción real: la sesión llamó a la herramienta con `L=...; python "$L" "$F" "$s"`
        # y un bucle `for`; la cobertura no resolvía las variables y pedía leer de nuevo lo ya leído.
        self.usuario("/kit-retomar")
        self.herramienta("Bash", {"command": "cd x && cat AGENTS.md"})
        self.herramienta("Bash", {"command": "sed -n '1,42p' docs/ROADMAP.md"})
        self.herramienta("Bash", {"command": "python sesion.py retomar"})
        orden = f'L=leer_seccion.py; F="{self.raiz}/docs/CASOS.md"; for s in "Otra" "Resumen"; do python "$L" "$F" "$s"; done'
        self.herramienta("Bash", {"command": orden})
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 0, lineas)

    def test_expandir_variables_no_inventa_lo_que_no_conoce(self) -> None:
        self.assertEqual(cb.expandir_variables('python "$X" y'), 'python "$X" y')
        self.assertIn('python a.py "Uno"', cb.expandir_variables('A=a.py; for t in "Uno" "Dos"; do python $A "$t"; done'))
        self.assertIn('python a.py "Dos"', cb.expandir_variables('A=a.py; for t in "Uno" "Dos"; do python $A "$t"; done'))

    def test_agents_importado_por_claude_md_cuenta_como_cargado(self) -> None:
        (self.raiz / "CLAUDE.md").write_text("@AGENTS.md\n\nOtra cosa.\n", encoding="utf-8")
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.leer("docs/MEMORIA_PERSISTENTE.md")
        self.leer("docs/ROADMAP.md")
        self.leer("docs/CASOS.md")
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 0, lineas)
        self.assertTrue(any("lo carga Claude Code" in l for l in lineas))

    def test_una_memoria_con_otro_nombre_es_aviso_y_no_falta(self) -> None:
        (self.raiz / "docs/MEMORIA_PERSISTENTE.md").rename(self.raiz / "docs/ESTADO.md")
        (self.raiz / "AGENTS.md").write_text("# Reglas propias\n\nSin línea de estado del kit.\n", encoding="utf-8")
        self.usuario("<command-name>/kit-adoptar</command-name>")
        self.leer("AGENTS.md")
        for r in cb.requisitos(self.raiz, "adoptar"):
            if r.archivo.is_file():
                self.herramienta("Read", {"file_path": str(r.archivo)})
        lineas, codigo = self.evaluar("adoptar")
        self.assertEqual(codigo, 0, lineas)
        self.assertTrue(any(l.startswith("aviso: no se ubicó la memoria") for l in lineas))

    def test_memoria_sin_estado_vigente_se_exige_entera_y_pertinente_es_consulta(self) -> None:
        (self.raiz / "docs/MEMORIA_PERSISTENTE.md").write_text("# Memoria\n\n## Identidad y corte\n\nA.\n\n## Próxima acción\n\nB.\n", encoding="utf-8")
        texto = AGENTS.replace("- Para el porqué, consultar `docs/HISTORIA.md`; no hace falta leerlo en cada sesión.",
                               "- `docs/HISTORIA.md`: fundamentos, cuando sean pertinentes.")
        (self.raiz / "AGENTS.md").write_text(texto, encoding="utf-8")
        lista = {r.nombre: r for r in cb.requisitos(self.raiz, "retomar")}
        self.assertFalse(lista["docs/HISTORIA.md"].obligatorio)
        memoria = lista["docs/MEMORIA_PERSISTENTE.md"]
        self.assertIn("no tiene apartado", cb.describir(memoria))
        self.assertEqual(cb.rango_requerido(memoria), (1, 9))
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.herramienta("Bash", {"command": "python sesion.py retomar"})
        self.leer("AGENTS.md")
        self.leer("docs/ROADMAP.md")
        self.leer("docs/CASOS.md")
        lineas, codigo = self.evaluar()
        self.assertEqual(codigo, 1)  # retomar no muestra una memoria sin apartado: hay que leerla
        self.leer("docs/MEMORIA_PERSISTENTE.md")
        self.assertEqual(self.evaluar()[1], 0)

    def test_sin_registro_lista_lo_que_hay_que_leer(self) -> None:
        lineas, codigo = cb.evaluar(self.raiz, "retomar", None)
        self.assertEqual(codigo, 3)
        self.assertEqual(lineas[0], "COBERTURA: SIN_REGISTRO")
        self.assertTrue(any("ROADMAP" in l for l in lineas))

    def test_adoptar_exige_el_bloque_de_reglas_del_kit(self) -> None:
        nombres = [r.nombre for r in cb.requisitos(self.raiz, "adoptar")]
        self.assertIn("kit: 01_Inicio_Universal/05_AGENTS_PLANTILLA.md", nombres)
        for r in cb.requisitos(self.raiz, "adoptar") + cb.requisitos(self.raiz, "iniciar"):
            if r.nombre.startswith("kit: "):
                self.assertTrue(r.archivo.is_file(), r.nombre)
                if r.modo == "seccion":
                    self.assertIsNotNone(cb.rango_requerido(r), r.seccion)

    def test_recibir_y_revisar_exigen_el_minimo_de_arrancar_en_el_proyecto(self) -> None:
        for comando in ("recibir", "revisar"):
            lista = {r.nombre: r for r in cb.requisitos(self.raiz, comando)}
            self.assertEqual(lista["AGENTS.md"].modo, "entero", comando)
            self.assertEqual(lista["docs/MEMORIA_PERSISTENTE.md"].modo, "estado_vigente", comando)
            self.assertTrue(lista["docs/ROADMAP.md"].obligatorio, comando)
            self.assertFalse(lista["docs/HISTORIA.md"].obligatorio, comando)
            self.usuario(f"<command-name>/kit-{comando}</command-name>")
            self.leer("AGENTS.md")
            self.leer("docs/MEMORIA_PERSISTENTE.md")
            self.leer("docs/CASOS.md")
            lineas, codigo = self.evaluar(comando)
            self.assertEqual(codigo, 1, comando)
            self.assertEqual(lineas[0], f"COBERTURA: INCOMPLETA ({comando})")
            self.assertTrue(any(l.startswith("falta:") and "ROADMAP" in l for l in lineas), comando)
            self.leer("docs/ROADMAP.md")
            lineas, codigo = self.evaluar(comando)
            self.assertEqual(codigo, 0, lineas)
            self.assertEqual(lineas[0], f"COBERTURA: COMPLETA ({comando})")
            self.eventos.clear()

    def test_recibir_y_revisar_no_exigen_un_agents_que_el_proyecto_no_tiene(self) -> None:
        (self.raiz / "AGENTS.md").unlink()
        for comando in ("recibir", "revisar"):
            nombres = [r.nombre for r in cb.requisitos(self.raiz, comando)]
            self.assertNotIn("AGENTS.md", nombres, comando)
            self.usuario(f"<command-name>/kit-{comando}</command-name>")
            self.leer("docs/MEMORIA_PERSISTENTE.md")
            lineas, codigo = self.evaluar(comando)
            self.assertEqual(codigo, 0, lineas)
            self.eventos.clear()
        self.assertIn("AGENTS.md", [r.nombre for r in cb.requisitos(self.raiz, "retomar")])

    def test_la_orden(self) -> None:
        self.usuario("<command-name>/kit-retomar</command-name>")
        self.registro.write_text("\n".join(json.dumps(e) for e in self.eventos), encoding="utf-8")
        salida = io.StringIO()
        with patch.object(sesion, "aplicacion_actual", return_value="claude-code"), redirect_stdout(salida), redirect_stderr(io.StringIO()):
            codigo = sesion.main(["cobertura", "retomar", "--proyecto", str(self.raiz), "--sesion", str(self.registro), "--aplicacion", "claude-code"])
        self.assertEqual(codigo, 1)
        self.assertIn("COBERTURA: INCOMPLETA", salida.getvalue())


class Ubicacion(unittest.TestCase):
    def test_ubica_el_registro_mas_reciente_de_la_carpeta(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            registros = Path(tmp) / "projects"
            raiz = Path(tmp) / "Mi Proyecto"
            carpeta = registros / ("".join(c if c.isalnum() else "-" for c in str(raiz)).upper())
            carpeta.mkdir(parents=True)
            (carpeta / "a.jsonl").write_text("{}", encoding="utf-8")
            self.assertIsNone(cb.ubicar_registro(raiz, registros))
            self.assertEqual(cb.ubicar_registro(raiz, registros, "a"), carpeta / "a.jsonl")
            self.assertIsNone(cb.ubicar_registro(Path(tmp) / "Otro", registros))



class RaizFutura(Base):
    def test_iniciar_rechaza_raiz_del_kit_con_iniciador_nuevo(self):
        marcador = self.raiz / "Inicio/INICIADOR.md"
        marcador.parent.mkdir(); marcador.write_text("# iniciador", encoding="utf-8")
        lineas, codigo = cb.evaluar(self.raiz, "iniciar", None)
        self.assertNotEqual(codigo, 0)
        self.assertTrue(any("kit" in linea.lower() for linea in lineas))

if __name__ == "__main__":
    unittest.main()
