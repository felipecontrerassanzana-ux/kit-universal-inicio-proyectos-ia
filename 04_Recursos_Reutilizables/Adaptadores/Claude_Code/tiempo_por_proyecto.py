"""Horas de trabajo con Claude Code por proyecto, a partir de sus registros de sesión.

Claude Code guarda cada conversación en la carpeta del usuario, separada por
carpeta de proyecto, y cada evento lleva su hora. Este script suma el tiempo con
actividad: los silencios más largos que el umbral no se cuentan.

Solo lee esos registros y muestra tiempos; no lee ni muestra el contenido de las
conversaciones. El único archivo que escribe es el CSV indicado en --csv.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone, tzinfo
from pathlib import Path

UMBRAL_MINUTOS = 15


def leer_sesion(archivo: Path) -> tuple[str, list[datetime]]:
    """Devuelve la carpeta de trabajo de la sesión y las horas de sus eventos."""
    carpeta = ""
    horas: list[datetime] = []
    with archivo.open("r", encoding="utf-8", errors="replace") as f:
        for linea in f:
            try:
                evento = json.loads(linea)
            except ValueError:
                continue
            if not isinstance(evento, dict):
                continue
            if not carpeta and isinstance(evento.get("cwd"), str):
                carpeta = evento["cwd"]
            marca = evento.get("timestamp")
            if isinstance(marca, str):
                try:
                    horas.append(datetime.fromisoformat(marca.replace("Z", "+00:00")))
                except ValueError:
                    continue
    horas.sort()
    return carpeta, horas


def elegir_copias(archivos: list[Path]) -> list[Path]:
    """Una sola copia por sesión. La mudanza de carpetas copia el historial a la carpeta
    nueva con el mismo nombre de archivo; contar ambas duplica horas y tokens. Entre
    copias vale la más grande, porque una sesión seguida tras la mudanza solo crece en la nueva."""
    elegidas: dict[str, Path] = {}
    for archivo in archivos:
        previa = elegidas.get(archivo.stem)
        if previa is None or archivo.stat().st_size > previa.stat().st_size:
            elegidas[archivo.stem] = archivo
    return sorted(elegidas.values())


def carpetas_de_mudanzas() -> list[Path]:
    """Dónde deja el kit el registro de cada mudanza de carpetas."""
    candidatas = [Path(os.environ["LOCALAPPDATA"]) / "KitUniversal" / "mudanzas"] if os.environ.get("LOCALAPPDATA") else []
    candidatas.append(Path.home() / ".kit-universal" / "mudanzas")
    return [c for c in candidatas if c.is_dir()]


def leer_alias(carpetas: list[Path]) -> list[tuple[str, str]]:
    """Pares (carpeta antigua, carpeta nueva) de las mudanzas completas cuyo original se borró.
    Las sesiones anteriores guardan en `cwd` la ruta vieja; con el par se cuentan en la nueva."""
    pares: list[tuple[str, str]] = []
    for carpeta in carpetas:
        for archivo in sorted(carpeta.glob("*/resultado.json")):
            try:
                dato = json.loads(archivo.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if (isinstance(dato, dict) and dato.get("estado") == "COMPLETA" and dato.get("original_borrado") is True
                    and isinstance(dato.get("antes"), str) and isinstance(dato.get("despues"), str)):
                pares.append((dato["antes"], dato["despues"]))
    return pares


def aplicar_alias(carpeta: str, alias: list[tuple[str, str]]) -> str:
    """Cambia el prefijo de una ruta antigua por el de la nueva; si no hay mudanza, la deja igual."""
    normal = os.path.normcase(os.path.normpath(carpeta))
    for antes, despues in alias:
        prefijo = os.path.normcase(os.path.normpath(antes))
        if normal == prefijo:
            return despues
        if normal.startswith(prefijo + os.sep):
            return str(Path(despues) / os.path.normpath(carpeta)[len(os.path.normpath(antes)) + 1:])
    return carpeta


def tramos_activos(horas: list[datetime], umbral: timedelta) -> list[tuple[datetime, timedelta]]:
    """Intervalos entre eventos consecutivos que no superan el umbral."""
    tramos = []
    for anterior, siguiente in zip(horas, horas[1:]):
        pausa = siguiente - anterior
        if timedelta(0) < pausa <= umbral:
            tramos.append((anterior, pausa))
    return tramos


def clave_periodo(dia: date, agrupar: str) -> str:
    if agrupar == "semana":
        anio, semana, _ = dia.isocalendar()
        return f"{anio}-S{semana:02d}"
    if agrupar == "mes":
        return f"{dia.year}-{dia.month:02d}"
    return dia.isoformat()


def reunir(raiz_registros: Path, umbral: timedelta, zona: tzinfo | None,
           desde: date | None, hasta: date | None, filtro: str, excluir: list[str],
           alias: list[tuple[str, str]] | None = None) -> dict:
    """Agrupa el tiempo activo por proyecto y día.

    Resultado: {carpeta: {"nombre", "sesiones", "dias": {date: timedelta}}}.
    """
    proyectos: dict[str, dict] = {}
    filtro_n = os.path.normcase(os.path.normpath(filtro)) if filtro else ""
    for archivo in elegir_copias(sorted(raiz_registros.glob("*/*.jsonl"))):
        carpeta, horas = leer_sesion(archivo)
        if not horas:
            continue
        if not carpeta:
            carpeta = archivo.parent.name
        carpeta = aplicar_alias(carpeta, alias or [])
        normal = os.path.normcase(os.path.normpath(carpeta))
        if filtro_n and not (normal == filtro_n or normal.startswith(filtro_n + os.sep)):
            continue
        if any(os.path.normcase(texto) in normal for texto in excluir):
            continue
        dias: dict[date, timedelta] = defaultdict(timedelta)
        for inicio, duracion in tramos_activos(horas, umbral):
            dia = inicio.astimezone(zona).date()
            if (desde and dia < desde) or (hasta and dia > hasta):
                continue
            dias[dia] += duracion
        if not dias:
            continue
        proyecto = proyectos.setdefault(normal, {
            "nombre": Path(carpeta).name or carpeta, "ruta": carpeta, "sesiones": 0,
            "dias": defaultdict(timedelta),
        })
        proyecto["sesiones"] += 1
        for dia, duracion in dias.items():
            proyecto["dias"][dia] += duracion
    return proyectos


def en_horas(duracion: timedelta) -> str:
    minutos = int(round(duracion.total_seconds() / 60))
    return f"{minutos // 60}:{minutos % 60:02d}"


def informar(proyectos: dict, agrupar: str, umbral_minutos: int) -> None:
    if not proyectos:
        print("No hay actividad registrada con esos criterios.")
        return
    filas = sorted(proyectos.values(), key=lambda p: sum(p["dias"].values(), timedelta()), reverse=True)
    ancho = max(len(p["nombre"]) for p in filas + [{"nombre": "Proyecto"}])
    total = timedelta()

    print(f"{'Proyecto':<{ancho}}  {'Horas':>7}  {'Días':>4}  {'Sesiones':>8}  Último día")
    print(f"{'-' * ancho}  {'-' * 7}  {'-' * 4}  {'-' * 8}  ----------")
    for p in filas:
        suma = sum(p["dias"].values(), timedelta())
        total += suma
        print(f"{p['nombre']:<{ancho}}  {en_horas(suma):>7}  {len(p['dias']):>4}  {p['sesiones']:>8}  {max(p['dias'])}")
    print(f"{'Total':<{ancho}}  {en_horas(total):>7}")

    periodos: dict[str, dict[str, timedelta]] = defaultdict(lambda: defaultdict(timedelta))
    for p in filas:
        for dia, duracion in p["dias"].items():
            periodos[clave_periodo(dia, agrupar)][p["nombre"]] += duracion
    print(f"\nPor {agrupar}:")
    for periodo in sorted(periodos):
        suma = sum(periodos[periodo].values(), timedelta())
        print(f"  {periodo}  {en_horas(suma):>6}")
        for nombre, duracion in sorted(periodos[periodo].items(), key=lambda par: par[1], reverse=True):
            print(f"      {en_horas(duracion):>6}  {nombre}")

    print(f"\nHoras:minutos con actividad en Claude Code. No cuenta silencios de más de {umbral_minutos} minutos,")
    print("ni el trabajo hecho fuera de la conversación o con otras aplicaciones.")


def guardar_csv(proyectos: dict, salida: Path) -> None:
    with salida.open("w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["fecha", "proyecto", "minutos", "ruta"])
        filas = []
        for p in proyectos.values():
            for dia, duracion in p["dias"].items():
                filas.append([dia.isoformat(), p["nombre"], int(round(duracion.total_seconds() / 60)), p["ruta"]])
        escritor.writerows(sorted(filas))
    print(f"CSV escrito en {salida}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Horas de trabajo con Claude Code por proyecto.")
    parser.add_argument("--registros", default=str(Path.home() / ".claude" / "projects"),
                        help="Carpeta de registros de Claude Code. Por defecto, la del usuario.")
    parser.add_argument("--raiz", default="", help="Contar solo proyectos dentro de esta carpeta.")
    parser.add_argument("--excluir", action="append", default=[], metavar="TEXTO",
                        help="Omitir proyectos cuya ruta contenga este texto; repetible.")
    parser.add_argument("--desde", type=date.fromisoformat, metavar="AAAA-MM-DD")
    parser.add_argument("--hasta", type=date.fromisoformat, metavar="AAAA-MM-DD")
    parser.add_argument("--dias", type=int, metavar="N", help="Solo los últimos N días, incluido hoy.")
    parser.add_argument("--por", choices=["dia", "semana", "mes"], default="dia", help="Desglose por período.")
    parser.add_argument("--umbral", type=int, default=UMBRAL_MINUTOS, metavar="MIN",
                        help=f"Silencio máximo, en minutos, que aún cuenta como trabajo. Por defecto {UMBRAL_MINUTOS}.")
    parser.add_argument("--csv", metavar="ARCHIVO", help="Guardar además el detalle por día en un CSV.")
    parser.add_argument("--mudanzas", action="append", default=None, metavar="CARPETA",
                        help="Registro de mudanzas del kit, para contar bajo la carpeta nueva las sesiones "
                             "anteriores a una mudanza; repetible. Por defecto, el del usuario.")
    args = parser.parse_args(argv)

    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            # Con la salida redirigida, Windows usa la página de códigos local y daña los acentos.
            if not flujo.isatty() and (flujo.encoding or "").lower().replace("-", "") != "utf8":
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")

    registros = Path(args.registros).expanduser()
    if not registros.is_dir():
        print(f"Error: no existe la carpeta de registros {registros}", file=sys.stderr)
        return 2
    desde = args.desde
    if args.dias:
        desde = date.today() - timedelta(days=args.dias - 1)

    alias = leer_alias([Path(m) for m in args.mudanzas] if args.mudanzas is not None else carpetas_de_mudanzas())
    proyectos = reunir(registros, timedelta(minutes=args.umbral), None, desde, args.hasta, args.raiz, args.excluir, alias)
    informar(proyectos, args.por, args.umbral)
    if args.csv and proyectos:
        guardar_csv(proyectos, Path(args.csv))
    return 0


if __name__ == "__main__":
    sys.exit(main())
