"""Pruebas de ubicación, lectura para retomar y verificación de cierre, con carpetas y repositorios temporales."""

from __future__ import annotations

import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import estado_proyecto as ep  # noqa: E402
import sesion  # noqa: E402

HOY = date(2026, 11, 3)
ESTADO = "Estado: EN_EJECUCION desde 2026-01-01 · decisión D-001. Detalle en la memoria.\n"


def memoria(fecha: str = "2026-11-03", extra: str = "") -> str:
    return f"# Memoria\n\n## Estado vigente — {fecha}\n\nTodo en orden.\n{extra}\n## Historia\n\nAntes.\n"


@unittest.skipUnless(shutil.which("git"), "requiere Git")
class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name).resolve()
        self.registro = self.base / "home" / "proyectos.json"
        self.proyecto = self.base / "A" / "Mi proyecto"
        self.proyecto.mkdir(parents=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def git(self, *args: str, carpeta: Path | None = None) -> None:
        subprocess.run(["git", "-C", str(carpeta or self.proyecto), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       check=True, capture_output=True)

    def escribir(self, ruta: str, texto: str, carpeta: Path | None = None) -> None:
        destino = (carpeta or self.proyecto) / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, encoding="utf-8", newline="")

    def proyecto_con_git(self, memoria_texto: str | None = None) -> None:
        self.escribir("AGENTS.md", ESTADO + "\nReglas.\n")
        self.escribir("Documentos/MEMORIA_PERSISTENTE.md", memoria_texto if memoria_texto is not None else memoria())
        self.escribir("Documentos/BITACORA_SESIONES.md",
                      "| Fecha | Cierre | Qué se hizo |\n|---|---|---|\n| 2026-11-03 | 10:00 | Trabajo. |\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")

    def estado_de(self, carpeta: Path, registrar: bool = False) -> str:
        return ep.informe_ubicacion(carpeta, self.registro, registrar, HOY)[0]


class PruebasUbicacion(Base):
    def test_un_proyecto_que_el_equipo_no_conocia_es_nuevo_y_registrarlo_lo_deja_igual(self) -> None:
        self.proyecto_con_git()
        self.assertEqual(self.estado_de(self.proyecto), "UBICACION: NUEVA")
        self.assertFalse(self.registro.exists())
        self.assertEqual(self.estado_de(self.proyecto, registrar=True), "UBICACION: NUEVA")
        self.assertEqual(self.estado_de(self.proyecto), "UBICACION: IGUAL")
        datos = json.loads(self.registro.read_text(encoding="utf-8"))
        self.assertEqual(len(datos["proyectos"]), 1)

    def test_un_proyecto_movido_se_detecta_con_su_ruta_anterior(self) -> None:
        self.proyecto_con_git()
        self.estado_de(self.proyecto, registrar=True)
        nuevo = self.base / "B" / "Mi proyecto"
        nuevo.parent.mkdir()
        shutil.move(str(self.proyecto), str(nuevo))
        lineas = ep.informe_ubicacion(nuevo, self.registro, False, HOY)
        self.assertEqual(lineas[0], "UBICACION: MOVIDA")
        self.assertIn(f"antes: {self.proyecto}", lineas)
        self.assertTrue(any("mover_proyecto.py" in l for l in lineas))
        self.assertEqual(self.estado_de(nuevo), "UBICACION: MOVIDA")  # el registro no cambia solo
        self.assertEqual(self.estado_de(nuevo, registrar=True), "UBICACION: MOVIDA")
        self.assertEqual(self.estado_de(nuevo), "UBICACION: IGUAL")
        rutas = next(iter(json.loads(self.registro.read_text(encoding="utf-8"))["proyectos"].values()))["rutas"]
        self.assertEqual(len(rutas), 1)

    def test_un_proyecto_movido_se_audita_en_solo_lectura_y_dice_si_quedan_restos(self) -> None:
        self.proyecto_con_git()
        self.estado_de(self.proyecto, registrar=True)
        nuevo = self.base / "B" / "Mi proyecto"
        nuevo.parent.mkdir()
        shutil.move(str(self.proyecto), str(nuevo))
        limpias = ep.informe_ubicacion(nuevo, self.registro, False, HOY)
        self.assertTrue(any(l.startswith("restos: ninguno") for l in limpias), limpias)
        (nuevo / "notas.md").write_text(f"El proyecto estaba en {self.proyecto} y sigue citándolo.\n", encoding="utf-8")
        antes_de_auditar = (nuevo / "notas.md").read_bytes()
        con_restos = ep.informe_ubicacion(nuevo, self.registro, False, HOY)
        self.assertTrue(any(l.startswith("restos: 1 referencias a la carpeta anterior sin resolver") for l in con_restos), con_restos)
        self.assertTrue(any("notas.md:1" in l for l in con_restos), con_restos)
        self.assertEqual((nuevo / "notas.md").read_bytes(), antes_de_auditar)  # solo lectura

    def test_una_copia_con_la_original_en_pie_no_es_un_movimiento(self) -> None:
        self.proyecto_con_git()
        self.estado_de(self.proyecto, registrar=True)
        copia = self.base / "C" / "Mi proyecto"
        copia.parent.mkdir()
        shutil.copytree(self.proyecto, copia)
        lineas = ep.informe_ubicacion(copia, self.registro, False, HOY)
        self.assertEqual(lineas[0], "UBICACION: COPIA")
        ep.informe_ubicacion(copia, self.registro, True, HOY)
        datos = next(iter(json.loads(self.registro.read_text(encoding="utf-8"))["proyectos"].values()))
        self.assertEqual(len(datos["rutas"]), 2)
        self.assertEqual(self.estado_de(self.proyecto), "UBICACION: IGUAL")

    def test_la_identidad_sobrevive_a_nuevos_commits(self) -> None:
        self.proyecto_con_git()
        self.estado_de(self.proyecto, registrar=True)
        self.escribir("nuevo.md", "x\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "otro")
        self.assertEqual(self.estado_de(self.proyecto), "UBICACION: IGUAL")

    def test_sin_git_o_sin_commits_no_hay_identidad(self) -> None:
        self.escribir("AGENTS.md", ESTADO)
        self.assertEqual(self.estado_de(self.proyecto), "UBICACION: SIN_IDENTIDAD")
        self.git("init", "-q")
        self.assertEqual(self.estado_de(self.proyecto), "UBICACION: SIN_IDENTIDAD")

    def test_desde_una_subcarpeta_usa_la_raiz_del_repositorio(self) -> None:
        self.proyecto_con_git()
        lineas = ep.informe_ubicacion(self.proyecto / "Documentos", self.registro, False, HOY)
        self.assertIn(f"ahora: {self.proyecto}", lineas)
        self.assertTrue(any("no es la raíz" in l for l in lineas))

    def test_un_registro_dañado_no_se_sobrescribe(self) -> None:
        self.proyecto_con_git()
        self.registro.parent.mkdir(parents=True)
        self.registro.write_text("{no es json", encoding="utf-8")
        with self.assertRaises(ep.ErrorDeUso):
            self.estado_de(self.proyecto, registrar=True)
        self.assertEqual(self.registro.read_text(encoding="utf-8"), "{no es json")

    def test_la_ruta_no_se_escribe_dentro_del_proyecto(self) -> None:
        self.proyecto_con_git()
        self.estado_de(self.proyecto, registrar=True)
        for ruta in self.proyecto.rglob("*"):
            if ruta.is_file() and ".git" not in ruta.parts:
                self.assertNotIn(str(self.proyecto), ruta.read_text(encoding="utf-8", errors="ignore"))


class PruebasRetomar(Base):
    def test_lista_las_marcas_de_lo_no_comprobado_y_los_datos_vencidos(self) -> None:
        extra = ("- Precio del plan: 100 [vence 2026-11-01]\n- Plazo del proveedor: 30 días [vence 2026-12-01]\n- La API acepta lotes [INFERIDO]\n"
                 "- Migración de datos [INCOMPLETO] [PREVISTO]\n- Fecha rara [vence pronto]\n- Línea sin marcas\n")
        self.proyecto_con_git(memoria(extra=extra))
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("## Marcas de lo no comprobado en el estado vigente", texto)
        self.assertIn("- VENCIDO el 2026-11-01: Precio del plan: 100", texto)
        self.assertIn("- vence el 2026-12-01: Plazo del proveedor: 30 días", texto)
        self.assertIn("- INFERIDO: La API acepta lotes", texto)
        self.assertIn("- INCOMPLETO, PREVISTO: Migración de datos", texto)
        self.assertIn("FECHA MAL ESCRITA («pronto»)", texto)
        self.assertNotIn("Línea sin marcas", texto.split("## Marcas de lo no comprobado")[1].split("## Git")[0])

    def test_quien_verifico_un_dato_no_es_un_pendiente(self) -> None:
        extra = ("- Contrato firmado [verificó: persona]\n"
                 "- La API acepta lotes [verificó: IA] [INFERIDO]\n- Cifra de ventas [verificó: IA]\n")
        self.proyecto_con_git(memoria(extra=extra))
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        seccion = texto.split("## Marcas de lo no comprobado")[1].split("## Git")[0]
        self.assertIn("- INFERIDO: La API acepta lotes", seccion)
        self.assertNotIn("Contrato firmado", seccion)
        self.assertNotIn("Cifra de ventas", seccion)

    def test_sin_marcas_no_agrega_la_seccion(self) -> None:
        self.proyecto_con_git()
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertNotIn("Marcas de lo no comprobado", texto)

    def test_las_marcas_de_la_historia_no_cuentan_solo_las_del_estado_vigente(self) -> None:
        self.proyecto_con_git("# Memoria\n\n## Estado vigente — 2026-11-03\n\nTodo en orden.\n\n## Historia\n\nAntes [INFERIDO].\n")
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertNotIn("Marcas de lo no comprobado", texto)

    def test_trae_ubicacion_estado_git_y_tamanos(self) -> None:
        self.proyecto_con_git()
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        for titulo in ("## Ubicación", "## Estado", "## Estado vigente (tal como está escrito)", "## Git", "## Documentos y tamaños"):
            self.assertIn(titulo, texto)
        self.assertIn("Línea de estado: Estado: EN_EJECUCION", texto)
        self.assertIn("Todo en orden.", texto)
        self.assertIn("Cambios sin guardar: 0", texto)
        self.assertIn("base", texto)
        self.assertIn("| 2026-11-03 | 10:00 | Trabajo. |", texto)

    def test_un_proyecto_pausado_se_marca_y_el_bloqueo_se_detecta(self) -> None:
        self.proyecto_con_git(memoria("2026-11-03", "El proyecto está PAUSADO.\n"))
        self.escribir("AGENTS.md", "Estado: PAUSADO desde 2026-11-01 · decisión D-009.\n")
        self.escribir(".claude/settings.json", '{"permissions": {"deny": ["Edit(**)"]}}\n')
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("PAUSADO: no se retoma", texto)
        self.assertIn("bloqueo de escritura", texto)
        self.assertNotIn("DISCREPANCIA", texto)

    def test_detecta_una_posible_discrepancia_entre_la_linea_y_la_memoria(self) -> None:
        self.proyecto_con_git(memoria("2026-11-03", "El proyecto está PAUSADO.\n"))
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("POSIBLE DISCREPANCIA (heurística): la línea dice EN_EJECUCION", texto)

    def test_cambios_sin_guardar_y_commits_por_subir(self) -> None:
        self.proyecto_con_git()
        remoto = self.base / "remoto.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True, capture_output=True)
        self.git("remote", "add", "origin", str(remoto))
        rama = subprocess.run(["git", "-C", str(self.proyecto), "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, check=True).stdout.decode().strip()
        self.git("push", "-q", "-u", "origin", rama)
        self.escribir("a.md", "x\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "local")
        self.escribir("b.md", "sin guardar\n")
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("Cambios sin guardar: 1", texto)
        self.assertIn("1 commits por subir", texto)
        self.assertIn("sin hacer `git fetch`", texto)

    def fechar(self, ruta: str, dias_antes: int) -> None:
        marca = datetime(HOY.year, HOY.month, HOY.day, 12).timestamp() - dias_antes * 86400
        os.utime(self.proyecto / ruta, (marca, marca))

    def test_la_retoma_dice_hace_cuantos_dias_hay_cambios_sin_guardar(self) -> None:
        self.proyecto_con_git()
        self.escribir("Documentos/MEMORIA_PERSISTENTE.md", memoria(extra="cambio\n"))  # modificado: primera línea de status con espacio inicial
        self.escribir("nuevo.md", "x\n")
        self.fechar("Documentos/MEMORIA_PERSISTENTE.md", 40)
        self.fechar("nuevo.md", 2)
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("el más antiguo es de hace 40 días", texto)
        self.assertIn("Conviene guardarlos", texto)

    def test_cambios_recientes_no_llevan_el_consejo_y_los_borrados_se_cuentan_aparte(self) -> None:
        self.proyecto_con_git()
        self.escribir("nuevo.md", "x\n")
        self.fechar("nuevo.md", 1)
        (self.proyecto / "Documentos" / "BITACORA_SESIONES.md").unlink()
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("el más antiguo es de hace 1 días; 1 borrados no tienen fecha.", texto)
        self.assertNotIn("Conviene guardarlos", texto)

    def test_sin_cambios_no_habla_de_antiguedad(self) -> None:
        self.proyecto_con_git()
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertNotIn("Antigüedad", texto)

    def test_sin_memoria_ni_git_lo_dice(self) -> None:
        self.escribir("AGENTS.md", ESTADO)
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("Memoria persistente: no se encontró", texto)
        self.assertIn("No es un repositorio Git", texto)

    def test_avisa_los_documentos_grandes_y_los_registros_historicos(self) -> None:
        self.proyecto_con_git()
        self.escribir("Documentos/MEMORIA_HISTORIA.md", "linea\n" * 12000)
        self.escribir("Documentos/informe.md", "x" * 1)
        texto = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("registro histórico de más de 60 KB: no se lee entero", texto)

    def test_solo_lee_no_escribe_nada(self) -> None:
        self.proyecto_con_git()

        def huellas() -> dict[str, str]:
            return {p.relative_to(self.base).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in self.base.rglob("*") if p.is_file() and ".git" not in p.parts}
        antes = huellas()
        ep.informe_retomar(self.proyecto, self.registro, HOY)
        self.assertEqual(huellas(), antes)
        self.assertFalse(self.registro.exists())


class PruebasCierre(Base):
    def test_no_acredita_la_linea_de_hoy_desde_una_copia_historica(self) -> None:
        self.proyecto_con_git()
        (self.proyecto / "Documentos" / "BITACORA_SESIONES.md").unlink()
        self.escribir("Historico/BITACORA_SESIONES.md", "| 2026-11-03 | 10:00 | Copia. |\n")
        self.escribir("Documentos/05 Decisiones/BITACORA_SESIONES.md", "| 2026-11-02 | 10:00 | Antes. |\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "copias de prueba")
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertFalse(completo)
        self.assertIn("falta: la bitácora no tiene la línea de esta sesión (hoy)", lineas)

    def test_memoria_declarada_prevalece_sobre_nombres_de_carpeta(self) -> None:
        self.escribir("AGENTS.md", "Estado: EN_EJECUCION. Detalle en `Archivo/MEMORIA_PERSISTENTE.md`.\n")
        self.escribir("Archivo/MEMORIA_PERSISTENTE.md", memoria())
        self.escribir("Archivo/BITACORA_SESIONES.md", "| 2026-11-03 | 10:00 | Vigente declarada. |\n")
        self.assertEqual(ep.ubicar_memoria(self.proyecto), self.proyecto / "Archivo" / "MEMORIA_PERSISTENTE.md")
        self.assertEqual(ep.ubicar_bitacora(self.proyecto), self.proyecto / "Archivo" / "BITACORA_SESIONES.md")

    def test_memoria_descubierta_no_sale_de_una_copia_historica(self) -> None:
        self.escribir("Historico/MEMORIA_PERSISTENTE.md", memoria())
        self.escribir("Documentos/estado/MEMORIA_PERSISTENTE.md", memoria())
        self.assertEqual(ep.ubicar_memoria(self.proyecto), self.proyecto / "Documentos" / "estado" / "MEMORIA_PERSISTENTE.md")

    def test_un_cierre_completo(self) -> None:
        self.proyecto_con_git()
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertTrue(completo)
        self.assertEqual(lineas[0], "CIERRE: COMPLETO")

    def test_faltan_la_fecha_en_la_memoria_y_la_linea_de_bitacora(self) -> None:
        self.proyecto_con_git(memoria("2026-11-01"))
        self.escribir("Documentos/BITACORA_SESIONES.md", "| Fecha | Cierre | Qué se hizo |\n|---|---|---|\n| 2026-11-01 | 10:00 | Antes. |\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "ajuste")
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertFalse(completo)
        texto = "\n".join(lineas)
        self.assertIn("no lleva la fecha de hoy (2026-11-03)", texto)
        self.assertIn("la bitácora no tiene la línea de esta sesión", texto)

    def test_cambios_sin_guardar_y_commits_sin_subir(self) -> None:
        self.proyecto_con_git()
        remoto = self.base / "remoto.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True, capture_output=True)
        self.git("remote", "add", "origin", str(remoto))
        rama = subprocess.run(["git", "-C", str(self.proyecto), "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, check=True).stdout.decode().strip()
        self.git("push", "-q", "-u", "origin", rama)
        self.assertTrue(ep.informe_cierre(self.proyecto, HOY)[1])
        self.escribir("a.md", "x\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "local")
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertFalse(completo)
        self.assertIn("falta: hay 1 commits sin subir al remoto", lineas)
        self.escribir("b.md", "x\n")
        self.assertIn("falta: hay 1 cambios sin guardar en Git", ep.informe_cierre(self.proyecto, HOY)[0])

    def test_estado_vigente_demasiado_grande(self) -> None:
        self.proyecto_con_git(memoria("2026-11-03", "linea\n" * 2000))
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertFalse(completo)
        self.assertTrue(any("debería caber" in l for l in lineas))


class PruebasOrdenes(Base):
    def correr(self, *argumentos: str) -> tuple[int, str]:
        salida, error = io.StringIO(), io.StringIO()
        with redirect_stdout(salida), redirect_stderr(error):
            codigo = sesion.main(list(argumentos))
        return codigo, salida.getvalue() + error.getvalue()

    def test_cierre_sale_con_1_si_falta_algo_y_con_0_si_esta_completo(self) -> None:
        self.proyecto_con_git(memoria("2026-01-01"))
        codigo, texto = self.correr("cierre", "--proyecto", str(self.proyecto))
        self.assertEqual(codigo, 1)
        self.assertIn("CIERRE: INCOMPLETO", texto)

    def test_ubicacion_y_retomar_por_la_orden(self) -> None:
        self.proyecto_con_git()
        codigo, texto = self.correr("ubicacion", "--proyecto", str(self.proyecto), "--registro", str(self.registro), "--registrar")
        self.assertEqual(codigo, 0)
        self.assertIn("UBICACION: NUEVA", texto)
        codigo, texto = self.correr("retomar", "--proyecto", str(self.proyecto), "--registro", str(self.registro))
        self.assertEqual(codigo, 0)
        self.assertIn("UBICACION: IGUAL", texto)

    def test_indices_de_carpeta_en_la_retoma_y_en_el_cierre(self) -> None:
        """RK-170: la retoma calla sin índices o con ellos en orden; con diferencias da su bloque, y el cierre avisa sin fallar por ellas."""
        self.proyecto_con_git()
        retomar = ("retomar", "--proyecto", str(self.proyecto), "--registro", str(self.registro))
        self.assertNotIn("Índices de carpeta", self.correr(*retomar)[1])
        self.escribir("docs/a.md", "x\n")
        self.escribir("docs/INDICE.md", "[A](a.md)\n")
        self.assertNotIn("Índices de carpeta", self.correr(*retomar)[1])
        self.escribir("docs/nuevo.md", "x\n")
        texto = self.correr(*retomar)[1]
        self.assertIn("## Índices de carpeta", texto)
        self.assertIn("INDICES: DIFERENCIAS (1 sin fila", texto)
        self.assertIn("docs/INDICE.md: nuevo.md", texto)
        texto = self.correr("cierre", "--proyecto", str(self.proyecto))[1]
        self.assertIn("aviso: INDICES: DIFERENCIAS", texto)
        self.assertNotIn("falta: INDICES", texto)

    def test_carpeta_inexistente_y_registro_dañado_salen_con_2(self) -> None:
        self.assertEqual(self.correr("retomar", "--proyecto", str(self.base / "no_existe"))[0], 2)
        self.proyecto_con_git()
        self.registro.parent.mkdir(parents=True)
        self.registro.write_text("[]", encoding="utf-8")
        self.assertEqual(self.correr("ubicacion", "--proyecto", str(self.proyecto), "--registro", str(self.registro))[0], 2)


class PruebasCierreEnCurso(Base):
    def setUp(self) -> None:
        super().setUp()
        self.marcas = self.base / "home" / "cierres"

    def correr(self, *argumentos: str) -> tuple[int, str]:
        return PruebasOrdenes.correr(self, *argumentos)  # type: ignore[arg-type]

    def test_un_cierre_interrumpido_se_ve_al_retomar_con_lo_que_falta(self) -> None:
        self.proyecto_con_git(memoria("2026-11-01"))
        codigo, texto = self.correr("cierre", "--iniciar", "--proyecto", str(self.proyecto), "--marcas", str(self.marcas))
        self.assertEqual(codigo, 0)
        self.assertIn("CIERRE: EN_CURSO", texto)
        informe = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY, self.marcas))
        self.assertIn("CIERRE_INTERRUMPIDO", informe)
        self.assertIn("falta: el estado vigente de la memoria no lleva la fecha de hoy", informe)

    def test_un_cierre_completo_retira_la_marca_y_retomar_no_avisa(self) -> None:
        # `sesion.py cierre` usa la fecha real: el proyecto tiene que llevar la de hoy, no la fija HOY de las demás pruebas
        hoy = date.today().isoformat()
        self.proyecto_con_git(memoria(hoy))
        self.escribir("Documentos/BITACORA_SESIONES.md",
                      f"| Fecha | Cierre | Qué se hizo |\n|---|---|---|\n| {hoy} | 10:00 | Trabajo. |\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "con la fecha de hoy")
        self.correr("cierre", "--iniciar", "--proyecto", str(self.proyecto), "--marcas", str(self.marcas))
        self.assertEqual(len(list(self.marcas.glob("*.json"))), 1)
        codigo, texto = self.correr("cierre", "--proyecto", str(self.proyecto), "--marcas", str(self.marcas))
        self.assertEqual(codigo, 0)
        self.assertIn("se retiró la marca", texto)
        self.assertEqual(list(self.marcas.glob("*.json")), [])
        self.assertNotIn("CIERRE_INTERRUMPIDO", "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY, self.marcas)))

    def test_un_cierre_incompleto_conserva_la_marca_y_la_hora_del_primer_intento(self) -> None:
        self.proyecto_con_git(memoria("2026-11-01"))
        primero = ep.poner_marca(self.proyecto, self.marcas, datetime(2026, 11, 3, 9, 0, 0))
        segundo = ep.poner_marca(self.proyecto, self.marcas, datetime(2026, 11, 3, 18, 0, 0))
        self.assertEqual(primero, segundo)
        self.assertEqual(self.correr("cierre", "--proyecto", str(self.proyecto), "--marcas", str(self.marcas))[0], 1)
        self.assertEqual(len(list(self.marcas.glob("*.json"))), 1)

    def test_un_cierre_verificado_con_pendientes_dice_pendiente_y_no_interrumpido(self) -> None:
        self.proyecto_con_git(memoria("2026-11-01"))
        self.correr("cierre", "--iniciar", "--proyecto", str(self.proyecto), "--marcas", str(self.marcas))
        codigo, texto = self.correr("cierre", "--proyecto", str(self.proyecto), "--marcas", str(self.marcas))
        self.assertEqual(codigo, 1)
        self.assertIn("CIERRE_PENDIENTE", texto)
        informe = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY, self.marcas))
        self.assertIn("CIERRE_PENDIENTE", informe)
        self.assertNotIn("CIERRE_INTERRUMPIDO", informe)
        self.assertIn("falta: el estado vigente de la memoria no lleva la fecha de hoy", informe)

    def test_sin_cambios_no_exige_la_fecha_y_el_tamano_previo_es_aviso(self) -> None:
        self.proyecto_con_git(memoria("2026-11-01", extra="x" * (ep.TOPE_ESTADO + 1000)))
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertFalse(completo)
        lineas, completo = ep.informe_cierre(self.proyecto, HOY, sin_cambios=True)
        self.assertTrue(completo, lineas)
        self.assertTrue(any(l.startswith("aviso: el estado vigente pesa") for l in lineas))
        self.assertTrue(any("sin cambios materiales" in l for l in lineas))

    def test_una_bitacora_en_lista_cuenta_para_el_cierre(self) -> None:
        self.proyecto_con_git()
        self.escribir("Documentos/BITACORA_SESIONES.md", "# Bitácora\n\n- 2026-11-03 10:00 — Trabajo.\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "lista")
        lineas, completo = ep.informe_cierre(self.proyecto, HOY)
        self.assertTrue(completo, lineas)

    def test_una_marca_ilegible_se_avisa_y_no_se_ignora(self) -> None:
        self.proyecto_con_git()
        ep.poner_marca(self.proyecto, self.marcas, datetime(2026, 11, 3, 9, 0, 0))
        ep.archivo_de_marca(self.proyecto, self.marcas).write_text("no es json", encoding="utf-8")
        informe = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY, self.marcas))
        self.assertIn("CIERRE_INTERRUMPIDO: la marca del cierre no se puede leer", informe)

    def test_la_marca_no_se_escribe_dentro_del_proyecto(self) -> None:
        self.proyecto_con_git()
        antes = sorted(p.name for p in self.proyecto.rglob("*") if ".git" not in p.parts)
        ep.poner_marca(self.proyecto, self.marcas, datetime(2026, 11, 3, 9, 0, 0))
        self.assertEqual(sorted(p.name for p in self.proyecto.rglob("*") if ".git" not in p.parts), antes)


class PruebasLecturaDeInicio(Base):
    def test_retomar_lista_lo_que_la_seccion_de_inicio_manda_leer(self) -> None:
        self.proyecto_con_git()
        self.escribir("AGENTS.md", ESTADO + "\n## Inicio de cada sesión\n\n- Leer `Documentos/MEMORIA_PERSISTENTE.md` y `ROADMAP.md`.\n- Ver `NO_EXISTE.md`.\n\n## Otra sección\n\n- No `OTRO.md`.\n")
        self.escribir("ROADMAP.md", "x" * 25000)
        informe = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("## Lectura obligatoria al retomar", informe)
        self.assertIn("- `AGENTS.md` (entero", informe)
        self.assertIn("- `Documentos/MEMORIA_PERSISTENTE.md` (estado vigente", informe)
        self.assertIn("- `ROADMAP.md` (entero · 24.4 KB)", informe)
        self.assertNotIn("NO_EXISTE", informe)
        self.assertNotIn("OTRO.md", informe)
        self.assertIn("sesion.py cobertura retomar", informe)

    def test_sin_seccion_de_inicio_quedan_las_lecturas_del_manifiesto(self) -> None:
        self.proyecto_con_git()
        informe = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("- `AGENTS.md` (entero", informe)
        self.assertIn("(estado vigente", informe)


class PruebasLineaNoEstandar(Base):
    def test_un_valor_inventado_se_muestra_con_aviso_y_no_oculta_la_pausa(self) -> None:
        self.proyecto_con_git()
        self.escribir("AGENTS.md", "Estado: REACTIVADO EN PARTE desde 2026-11-03 · decisión D-2: solo X; el resto sigue PAUSADO por D-1.\n\nReglas.\n")
        informe = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertIn("Línea de estado: Estado: REACTIVADO EN PARTE", informe)
        self.assertIn("AVISO: la línea de estado usa un valor que no es de los cuatro del kit", informe)
        self.assertIn("menciona una PAUSA vigente", informe)


class PruebasCarpetaDeProyectos(Base):
    """La carpeta de proyectos que guarda el instalador y la comparación con la del proyecto (RK-134)."""

    def setUp(self) -> None:
        super().setUp()
        self.archivo = self.base / "home" / "carpeta_proyectos.txt"
        self.archivo.parent.mkdir(parents=True, exist_ok=True)

    def guardar(self, texto: str, bom: bool = False) -> None:
        self.archivo.write_bytes((b"\xef\xbb\xbf" if bom else b"") + texto.encode("utf-8"))

    def primera(self, raiz: Path | None) -> str:
        return ep.informe_carpeta_proyectos(raiz, self.archivo)[0]

    def test_sin_archivo_esta_sin_configurar_y_dice_como_se_guarda(self) -> None:
        lineas = ep.informe_carpeta_proyectos(self.proyecto, self.archivo)
        self.assertEqual(lineas[0], "CARPETA_DE_PROYECTOS: SIN_CONFIGURAR")
        self.assertIn("instalador", lineas[1])

    def test_un_archivo_vacio_cuenta_como_sin_configurar(self) -> None:
        self.guardar("  \n")
        self.assertEqual(self.primera(self.proyecto), "CARPETA_DE_PROYECTOS: SIN_CONFIGURAR")

    def test_la_carpeta_guardada_que_ya_no_existe_es_inexistente(self) -> None:
        self.guardar(str(self.base / "se-borro") + "\n")
        lineas = ep.informe_carpeta_proyectos(self.proyecto, self.archivo)
        self.assertEqual(lineas[0], "CARPETA_DE_PROYECTOS: INEXISTENTE")
        self.assertIn(str(self.base / "se-borro"), lineas[1])

    def test_un_proyecto_dentro_de_la_carpeta_aunque_este_en_una_subcarpeta(self) -> None:
        self.guardar(str(self.base / "A") + "\n")
        self.assertEqual(self.primera(self.proyecto), "CARPETA_DE_PROYECTOS: DENTRO")
        hondo = self.proyecto / "docs" / "x"
        hondo.mkdir(parents=True)
        self.assertEqual(self.primera(hondo), "CARPETA_DE_PROYECTOS: DENTRO")

    def test_un_proyecto_fuera_de_la_carpeta_se_avisa_sin_ser_un_error(self) -> None:
        otra = self.base / "B"
        otra.mkdir()
        self.guardar(str(otra) + "\n")
        lineas = ep.informe_carpeta_proyectos(self.proyecto, self.archivo)
        self.assertEqual(lineas[0], "CARPETA_DE_PROYECTOS: FUERA")
        self.assertIn("no es un error", "\n".join(lineas))

    def test_la_carpeta_misma_y_una_vecina_de_nombre_parecido_no_cuentan_como_dentro(self) -> None:
        self.guardar(str(self.proyecto) + "\n")
        self.assertEqual(self.primera(self.proyecto), "CARPETA_DE_PROYECTOS: FUERA")
        vecina = self.base / "A" / "Mi proyecto 2"
        vecina.mkdir()
        self.assertEqual(self.primera(vecina), "CARPETA_DE_PROYECTOS: FUERA")

    def test_sin_proyecto_dice_cual_es_la_carpeta_guardada(self) -> None:
        self.guardar(str(self.base / "A") + "\n")
        self.assertEqual(ep.informe_carpeta_proyectos(None, self.archivo), ["CARPETA_DE_PROYECTOS: GUARDADA", f"carpeta: {self.base / 'A'}"])

    @unittest.skipUnless(os.name == "nt", "las mayúsculas solo se ignoran en Windows")
    def test_ignora_las_mayusculas_en_windows(self) -> None:
        self.guardar(str(self.base / "A").upper() + "\n")
        self.assertEqual(self.primera(self.proyecto), "CARPETA_DE_PROYECTOS: DENTRO")

    def test_lee_rutas_con_tildes_y_espacios_y_un_bom(self) -> None:
        carpeta = self.base / "Mis proyectos ñandú"
        (carpeta / "p").mkdir(parents=True)
        self.guardar(str(carpeta) + "\n", bom=True)
        self.assertEqual(self.primera(carpeta / "p"), "CARPETA_DE_PROYECTOS: DENTRO")

    def test_retomar_la_trae_en_la_ubicacion_solo_si_se_le_da_el_archivo(self) -> None:
        self.proyecto_con_git()
        self.guardar(str(self.base / "A") + "\n")
        sin = "\n".join(ep.informe_retomar(self.proyecto, self.registro, HOY))
        self.assertNotIn("CARPETA_DE_PROYECTOS", sin)
        con = ep.informe_retomar(self.proyecto, self.registro, HOY, archivo_carpeta=self.archivo)
        ubicacion = "\n".join(con).split("## Ubicación")[1].split("## ")[0]
        self.assertIn("- CARPETA_DE_PROYECTOS: DENTRO", ubicacion)

    def test_la_orden_carpeta_de_sesion_py_con_y_sin_proyecto(self) -> None:
        self.guardar(str(self.base / "A") + "\n")
        for proyecto, esperado in ((self.proyecto, "DENTRO"), (self.base / "no-existe", "GUARDADA")):
            salida = io.StringIO()
            with redirect_stdout(salida):
                codigo = sesion.main(["carpeta", "--proyecto", str(proyecto), "--carpeta-proyectos", str(self.archivo)])
            self.assertEqual(codigo, 0)
            self.assertTrue(salida.getvalue().startswith(f"CARPETA_DE_PROYECTOS: {esperado}"), salida.getvalue())


if __name__ == "__main__":
    unittest.main()
