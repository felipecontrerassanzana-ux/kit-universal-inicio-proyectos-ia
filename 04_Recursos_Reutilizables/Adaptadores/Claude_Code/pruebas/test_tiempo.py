"""Pruebas del cálculo de horas con registros de sesión sintéticos."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import tiempo_por_proyecto as tp  # noqa: E402

UTC = timezone.utc


def evento(hora: str, carpeta: str | None = None) -> str:
    dato = {"timestamp": hora, "type": "user"}
    if carpeta:
        dato["cwd"] = carpeta
    return json.dumps(dato)


class PruebasTiempo(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.registros = Path(self._tmp.name) / "projects"
        self.base = str(Path(self._tmp.name) / "trabajo")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def sesion(self, carpeta_registro: str, nombre: str, lineas: list[str]) -> None:
        destino = self.registros / carpeta_registro
        destino.mkdir(parents=True, exist_ok=True)
        (destino / f"{nombre}.jsonl").write_text("\n".join(lineas) + "\n", encoding="utf-8")

    def registrar_mudanza(self, antes: str, despues: str, estado: str = "COMPLETA", borrado: bool = True) -> Path:
        carpeta = Path(self._tmp.name) / "mudanzas"
        (carpeta / "20261104-120000").mkdir(parents=True, exist_ok=True)
        (carpeta / "20261104-120000" / "resultado.json").write_text(json.dumps(
            {"estado": estado, "original_borrado": borrado, "antes": antes, "despues": despues}), encoding="utf-8")
        return carpeta

    def reunir(self, alias=None, **opciones):
        base = {"umbral": timedelta(minutes=15), "zona": UTC, "desde": None, "hasta": None, "filtro": "", "excluir": []}
        base.update(opciones)
        return tp.reunir(self.registros, base["umbral"], base["zona"], base["desde"], base["hasta"],
                         base["filtro"], base["excluir"], alias)

    def test_no_cuenta_silencios_largos(self) -> None:
        proyecto = self.base + "/Alfa"
        self.sesion("alfa", "s1", [
            evento("2026-10-13T10:00:00.000Z", proyecto),
            evento("2026-10-13T10:10:00.000Z"),
            evento("2026-10-13T12:00:00.000Z"),  # silencio de 1 h 50 min: no cuenta
            evento("2026-10-13T12:05:00.000Z"),
            "línea que no es JSON",
        ])
        datos = self.reunir()
        self.assertEqual(len(datos), 1)
        unico = next(iter(datos.values()))
        self.assertEqual(unico["nombre"], "Alfa")
        self.assertEqual(unico["dias"][date(2026, 10, 13)], timedelta(minutes=15))

    def test_suma_sesiones_del_mismo_proyecto_y_separa_dias(self) -> None:
        proyecto = self.base + "/Alfa"
        self.sesion("alfa", "s1", [evento("2026-10-12T23:55:00Z", proyecto), evento("2026-10-13T00:05:00Z")])
        self.sesion("ALFA-otra-forma", "s2", [evento("2026-10-13T09:00:00Z", proyecto), evento("2026-10-13T09:07:00Z")])
        datos = self.reunir()
        self.assertEqual(len(datos), 1)
        unico = next(iter(datos.values()))
        self.assertEqual(unico["sesiones"], 2)
        # El tramo que cruza la medianoche se asigna al día en que empezó.
        self.assertEqual(unico["dias"][date(2026, 10, 12)], timedelta(minutes=10))
        self.assertEqual(unico["dias"][date(2026, 10, 13)], timedelta(minutes=7))

    def test_filtros_de_carpeta_fecha_y_exclusion(self) -> None:
        self.sesion("alfa", "s1", [evento("2026-10-10T10:00:00Z", self.base + "/Alfa"), evento("2026-10-10T10:05:00Z")])
        self.sesion("beta", "s2", [evento("2026-10-13T10:00:00Z", self.base + "/Beta"), evento("2026-10-13T10:05:00Z")])
        self.sesion("fuera", "s3", [evento("2026-10-13T10:00:00Z", str(Path(self._tmp.name) / "otro" / "Gama")),
                                    evento("2026-10-13T10:05:00Z")])
        self.assertEqual(len(self.reunir()), 3)
        self.assertEqual(sorted(p["nombre"] for p in self.reunir(filtro=self.base).values()), ["Alfa", "Beta"])
        self.assertEqual([p["nombre"] for p in self.reunir(filtro=self.base, desde=date(2026, 10, 12)).values()], ["Beta"])
        self.assertEqual(sorted(p["nombre"] for p in self.reunir(excluir=["Beta"]).values()), ["Alfa", "Gama"])

    def test_zona_horaria_cambia_el_dia(self) -> None:
        self.sesion("alfa", "s1", [evento("2026-10-13T01:00:00Z", self.base + "/Alfa"), evento("2026-10-13T01:10:00Z")])
        chile = timezone(timedelta(hours=-3))
        dias = next(iter(self.reunir(zona=chile).values()))["dias"]
        self.assertEqual(list(dias), [date(2026, 10, 12)])

    def test_periodos_y_formato(self) -> None:
        self.assertEqual(tp.clave_periodo(date(2026, 10, 13), "semana"), "2026-S42")
        self.assertEqual(tp.clave_periodo(date(2026, 10, 13), "mes"), "2026-10")
        self.assertEqual(tp.en_horas(timedelta(minutes=125)), "2:05")

    def test_informe_y_csv(self) -> None:
        self.sesion("alfa", "s1", [evento("2026-10-13T10:00:00Z", self.base + "/Alfa"), evento("2026-10-13T10:12:00Z")])
        salida_csv = Path(self._tmp.name) / "horas.csv"
        texto = io.StringIO()
        with contextlib.redirect_stdout(texto):
            codigo = tp.main(["--registros", str(self.registros), "--csv", str(salida_csv)])
        self.assertEqual(codigo, 0)
        self.assertIn("Alfa", texto.getvalue())
        self.assertIn("0:12", texto.getvalue())
        self.assertIn(",Alfa,12,", salida_csv.read_text(encoding="utf-8-sig"))

    def test_sesion_copiada_por_una_mudanza_cuenta_una_vez(self) -> None:
        lineas = [evento("2026-10-13T10:00:00Z", self.base + "/Alfa"), evento("2026-10-13T10:10:00Z")]
        self.sesion("vieja", "s1", lineas)
        self.sesion("nueva", "s1", lineas)
        datos = self.reunir()
        unico = next(iter(datos.values()))
        self.assertEqual(unico["sesiones"], 1)
        self.assertEqual(tp.en_horas(sum(unico["dias"].values(), timedelta())), "0:10")

    def test_entre_copias_vale_la_mas_grande(self) -> None:
        self.sesion("vieja", "s1", [evento("2026-10-13T10:00:00Z", self.base + "/Alfa"), evento("2026-10-13T10:05:00Z")])
        self.sesion("nueva", "s1", [evento("2026-10-13T10:00:00Z", self.base + "/Alfa"), evento("2026-10-13T10:05:00Z"),
                                    evento("2026-10-13T10:12:00Z")])
        unico = next(iter(self.reunir().values()))
        self.assertEqual(tp.en_horas(sum(unico["dias"].values(), timedelta())), "0:12")

    def test_sesiones_anteriores_a_la_mudanza_se_cuentan_en_la_carpeta_nueva(self) -> None:
        viejo, nuevo = self.base + "/Antes", self.base + "/Ahora"
        self.sesion("vieja", "s1", [evento("2026-10-13T10:00:00Z", viejo + "/Alfa"), evento("2026-10-13T10:10:00Z")])
        self.sesion("nueva", "s2", [evento("2026-11-01T10:00:00Z", nuevo + "/Alfa"), evento("2026-11-01T10:10:00Z")])
        alias = tp.leer_alias([self.registrar_mudanza(viejo, nuevo)])
        datos = self.reunir(alias=alias)
        self.assertEqual(len(datos), 1)
        self.assertEqual(next(iter(datos.values()))["sesiones"], 2)
        self.assertEqual(len(self.reunir()), 2)  # sin el registro de la mudanza quedan separadas

    def test_alias_solo_de_mudanzas_completas_y_con_original_borrado(self) -> None:
        self.assertEqual(tp.leer_alias([self.registrar_mudanza("A", "B", estado="INCOMPLETA")]), [])
        self.assertEqual(tp.leer_alias([self.registrar_mudanza("A", "B", borrado=False)]), [])
        self.assertEqual(tp.leer_alias([Path(self._tmp.name) / "no-existe"]), [])
        self.assertEqual(tp.aplicar_alias(self.base + "/Otro", [("A", "B")]), self.base + "/Otro")

    def test_registros_inexistentes(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tp.main(["--registros", str(Path(self._tmp.name) / "nada")]), 2)


if __name__ == "__main__":
    unittest.main()
