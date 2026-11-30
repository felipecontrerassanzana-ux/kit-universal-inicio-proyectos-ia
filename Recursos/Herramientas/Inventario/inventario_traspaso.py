"""Inventario, tratamiento por archivo y comparación de carpetas para un traspaso.

Solo lee las carpetas que recibe. El único archivo que escribe es el inventario
indicado en --salida, que debe quedar fuera de la carpeta inventariada.
No copia, no mueve, no borra y no sigue enlaces simbólicos.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import csv
import fnmatch
import hashlib
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

COLUMNAS = ["ruta", "bytes", "sha256", "tratamiento", "motivo"]
TRATAMIENTOS = ("incluido", "historia", "excluido", "pendiente")
EXCLUSION_POR_DEFECTO = [".git"]
ENLACE = "ENLACE_NO_SEGUIDO"
ILEGIBLE = "ILEGIBLE"


class ErrorDeUso(Exception):
    pass


def sha256_de(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloque)
    return h.hexdigest()


def esta_excluido(relativa: str, patrones: list[str]) -> bool:
    partes = relativa.split("/")
    for patron in patrones:
        if fnmatch.fnmatchcase(relativa, patron):
            return True
        if any(fnmatch.fnmatchcase(parte, patron) for parte in partes):
            return True
    return False


def recorrer(raiz: Path, patrones: list[str]) -> tuple[list[dict], list[str]]:
    """Devuelve las filas de la carpeta y las rutas excluidas por patrón."""
    filas: list[dict] = []
    excluidas: list[str] = []
    for actual, carpetas, archivos in os.walk(raiz, followlinks=False):
        base = Path(actual)
        conservar = []
        for nombre in sorted(carpetas):
            ruta = base / nombre
            relativa = ruta.relative_to(raiz).as_posix()
            if esta_excluido(relativa, patrones):
                excluidas.append(relativa + "/")
            elif ruta.is_symlink():
                filas.append({"ruta": relativa, "bytes": "", "sha256": ENLACE})
            else:
                conservar.append(nombre)
        carpetas[:] = conservar
        for nombre in sorted(archivos):
            ruta = base / nombre
            relativa = ruta.relative_to(raiz).as_posix()
            if esta_excluido(relativa, patrones):
                excluidas.append(relativa)
                continue
            if ruta.is_symlink():
                filas.append({"ruta": relativa, "bytes": "", "sha256": ENLACE})
                continue
            try:
                filas.append({
                    "ruta": relativa,
                    "bytes": str(ruta.stat().st_size),
                    "sha256": sha256_de(ruta),
                })
            except OSError:
                filas.append({"ruta": relativa, "bytes": "", "sha256": ILEGIBLE})
    filas.sort(key=lambda fila: (fila["ruta"].lower(), fila["ruta"]))
    return filas, sorted(excluidas)


def _git(raiz: Path, *argumentos: str) -> list[str] | None:
    """Ejecuta una consulta de Git de solo lectura; None si Git no está o la carpeta no es un repositorio."""
    try:
        resultado = subprocess.run(
            ["git", "-C", str(raiz), "-c", "core.quotepath=false", *argumentos],
            capture_output=True, check=False,
        )
    except OSError:
        return None
    if resultado.returncode != 0:
        return None
    return [parte.decode("utf-8", errors="surrogateescape") for parte in resultado.stdout.split(b"\0") if parte]


def recorrer_segun_git(raiz: Path, patrones: list[str]) -> tuple[list[dict], list[str], list[str]] | None:
    """Filas de lo que Git no ignora: archivos registrados y archivos nuevos no ignorados.

    Devuelve además las rutas excluidas por patrón y las que Git ignora, agrupadas por carpeta.
    None si la carpeta no está dentro de un repositorio Git o Git no está disponible.
    """
    if _git(raiz, "rev-parse", "--is-inside-work-tree") is None:
        return None
    rutas = _git(raiz, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    ignoradas = _git(raiz, "ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--directory")
    if rutas is None or ignoradas is None:
        return None
    filas: list[dict] = []
    excluidas: list[str] = []
    for relativa in sorted(set(rutas)):
        if esta_excluido(relativa, patrones):
            excluidas.append(relativa)
            continue
        ruta = raiz / relativa
        if ruta.is_symlink():
            filas.append({"ruta": relativa, "bytes": "", "sha256": ENLACE})
            continue
        if not ruta.is_file():
            # Registrado en Git y ausente del disco, o un submódulo: no hay contenido que inventariar.
            continue
        try:
            filas.append({"ruta": relativa, "bytes": str(ruta.stat().st_size), "sha256": sha256_de(ruta)})
        except OSError:
            filas.append({"ruta": relativa, "bytes": "", "sha256": ILEGIBLE})
    filas.sort(key=lambda fila: (fila["ruta"].lower(), fila["ruta"]))
    return filas, sorted(excluidas), sorted(ignoradas)


def leer_inventario(ruta: Path) -> list[dict]:
    with ruta.open("r", encoding="utf-8-sig", newline="") as f:
        lineas = f.readlines()
    # Los comentarios solo se admiten antes de la cabecera.
    inicio = 0
    while inicio < len(lineas) and lineas[inicio].startswith("#"):
        inicio += 1
    lector = csv.DictReader(lineas[inicio:], delimiter="\t")
    if not lector.fieldnames or not {"ruta", "bytes", "sha256"} <= set(lector.fieldnames):
        raise ErrorDeUso(f"{ruta} no es un inventario: faltan las columnas ruta, bytes y sha256.")
    filas = []
    for fila in lector:
        filas.append({col: (fila.get(col) or "").strip() for col in COLUMNAS})
    return filas


def escribir_inventario(ruta: Path, filas: list[dict], comentarios: list[str]) -> None:
    with ruta.open("w", encoding="utf-8", newline="") as f:
        for comentario in comentarios:
            f.write(f"# {comentario}\n")
        escritor = csv.DictWriter(f, fieldnames=COLUMNAS, delimiter="\t", lineterminator="\n")
        escritor.writeheader()
        for fila in filas:
            escritor.writerow({col: fila.get(col, "") for col in COLUMNAS})


def cargar(origen: Path, patrones: list[str]) -> list[dict]:
    """Acepta una carpeta o un inventario .tsv ya generado."""
    if origen.is_dir():
        return recorrer(origen, patrones)[0]
    if origen.is_file():
        return leer_inventario(origen)
    raise ErrorDeUso(f"No existe: {origen}")


def cmd_inventariar(args: argparse.Namespace) -> int:
    raiz = Path(args.carpeta).resolve()
    if not raiz.is_dir():
        raise ErrorDeUso(f"No es una carpeta: {raiz}")
    salida = Path(args.salida).resolve()
    if salida == raiz or raiz in salida.parents:
        raise ErrorDeUso("--salida debe quedar fuera de la carpeta inventariada.")
    if salida.exists() and not args.sobrescribir:
        raise ErrorDeUso(f"Ya existe {salida}; use --sobrescribir para reemplazarlo.")

    patrones = EXCLUSION_POR_DEFECTO + (args.excluir or [])
    ignoradas: list[str] | None = None
    if args.segun_git:
        segun_git = recorrer_segun_git(raiz, patrones)
        if segun_git is None:
            print("Aviso: la carpeta no es un repositorio Git o Git no está disponible; se inventaría todo.")
    else:
        segun_git = None
    if segun_git is not None:
        filas, excluidas, ignoradas = segun_git
    else:
        filas, excluidas = recorrer(raiz, patrones)

    conservados = cambiados = 0
    if args.previo:
        previo = {fila["ruta"]: fila for fila in leer_inventario(Path(args.previo))}
        for fila in filas:
            anterior = previo.get(fila["ruta"])
            if anterior:
                fila["tratamiento"] = anterior["tratamiento"]
                fila["motivo"] = anterior["motivo"]
                conservados += 1
                if anterior["sha256"] != fila["sha256"]:
                    cambiados += 1

    comentarios = [
        f"origen: {raiz}",
        f"generado_utc: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}",
        f"patrones_excluidos: {', '.join(patrones)}",
        f"tratamientos_validos: {', '.join(TRATAMIENTOS)}",
    ]
    if ignoradas is not None:
        comentarios.append(f"alcance: solo lo que Git no ignora; ignorado_por_git: {', '.join(ignoradas) or 'nada'}")
    escribir_inventario(salida, filas, comentarios)

    especiales = sum(1 for fila in filas if fila["sha256"] in (ENLACE, ILEGIBLE))
    print(f"Inventario: {len(filas)} entradas en {salida}")
    print(f"Excluidas por patrón ({', '.join(patrones)}): {len(excluidas)}")
    for ruta in excluidas:
        print(f"  - {ruta}")
    if ignoradas is not None:
        print(f"Alcance: solo lo que Git no ignora. Ignorado por Git, sin inventariar: {len(ignoradas)}")
        for ruta in ignoradas:
            print(f"  - {ruta}")
    if especiales:
        print(f"Enlaces no seguidos o archivos ilegibles: {especiales} (ver columna sha256)")
    if args.previo:
        print(f"Tratamiento conservado del inventario previo: {conservados}; con contenido cambiado: {cambiados}")
    print("La columna tratamiento queda por completar; el inventario no acredita lectura ni selección.")
    return 0


def cmd_tratamiento(args: argparse.Namespace) -> int:
    filas = leer_inventario(Path(args.inventario))
    conteo = {nombre: 0 for nombre in TRATAMIENTOS}
    problemas: list[str] = []
    for fila in filas:
        tratamiento = fila["tratamiento"].lower()
        if not tratamiento:
            problemas.append(f"sin tratamiento: {fila['ruta']}")
        elif tratamiento not in TRATAMIENTOS:
            problemas.append(f"tratamiento no válido «{fila['tratamiento']}»: {fila['ruta']}")
        else:
            conteo[tratamiento] += 1
            if tratamiento == "excluido" and not fila["motivo"]:
                problemas.append(f"excluido sin motivo: {fila['ruta']}")

    print(f"Entradas: {len(filas)}")
    for nombre in TRATAMIENTOS:
        print(f"  {nombre}: {conteo[nombre]}")
    if problemas:
        print(f"Problemas: {len(problemas)}")
        for problema in problemas:
            print(f"  - {problema}")
        return 1
    if conteo["pendiente"]:
        print("Hay archivos pendientes: el conjunto no está decidido por completo.")
    print("Todas las entradas tienen tratamiento explícito.")
    return 0


def cmd_comparar(args: argparse.Namespace) -> int:
    patrones = EXCLUSION_POR_DEFECTO + (args.excluir or [])
    filas_a = cargar(Path(args.a), patrones)
    filas_b = cargar(Path(args.b), patrones)

    fuera_de_seleccion: list[str] = []
    if args.solo_incluidos:
        if not Path(args.a).is_file():
            raise ErrorDeUso("--solo-incluidos requiere que A sea un inventario con tratamiento.")
        no_incluidas = {f["ruta"] for f in filas_a if f["tratamiento"].lower() != "incluido"}
        filas_a = [f for f in filas_a if f["ruta"] not in no_incluidas]
        fuera_de_seleccion = sorted(f["ruta"] for f in filas_b if f["ruta"] in no_incluidas)
        filas_b = [f for f in filas_b if f["ruta"] not in no_incluidas]

    a = {fila["ruta"]: fila for fila in filas_a}
    b = {fila["ruta"]: fila for fila in filas_b}
    solo_a = sorted(set(a) - set(b))
    solo_b = sorted(set(b) - set(a))
    comunes = sorted(set(a) & set(b))
    distintos = [r for r in comunes if (a[r]["bytes"], a[r]["sha256"]) != (b[r]["bytes"], b[r]["sha256"])]
    # Un enlace o un archivo ilegible nunca cuenta como coincidencia comprobada.
    sin_comprobar = [r for r in comunes if r not in distintos and a[r]["sha256"] in (ENLACE, ILEGIBLE)]

    print(f"A: {args.a} ({len(a)} entradas)")
    print(f"B: {args.b} ({len(b)} entradas)")
    print(f"Idénticos por tamaño y SHA-256: {len(comunes) - len(distintos) - len(sin_comprobar)}")
    for titulo, rutas in (
        ("Solo en A", solo_a),
        ("Solo en B", solo_b),
        ("Contenido distinto", distintos),
        ("Sin comprobar (enlace o ilegible)", sin_comprobar),
        ("Presentes en B sin estar incluidos en A", fuera_de_seleccion),
    ):
        if rutas:
            print(f"{titulo}: {len(rutas)}")
            for ruta in rutas:
                print(f"  - {ruta}")

    if solo_a or solo_b or distintos or sin_comprobar or fuera_de_seleccion:
        print("RESULTADO: HAY DIFERENCIAS")
        return 1
    print("RESULTADO: SIN DIFERENCIAS (comprueba presencia y bytes; no lectura, comprensión ni aceptación)")
    return 0


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Inventario, tratamiento por archivo y comparación de carpetas para un traspaso.",
    )
    sub = parser.add_subparsers(dest="orden", required=True)

    p = sub.add_parser("inventariar", help="Lista todos los archivos de una carpeta con tamaño y SHA-256.")
    p.add_argument("carpeta")
    p.add_argument("--salida", required=True, help="Archivo .tsv a crear, fuera de la carpeta inventariada.")
    p.add_argument("--excluir", action="append", metavar="PATRON",
                   help="Patrón adicional de ruta o nombre a excluir; repetible. .git siempre se excluye.")
    p.add_argument("--segun-git", action="store_true",
                   help="En un repositorio Git, inventariar solo lo que Git no ignora: archivos registrados y nuevos no ignorados.")
    p.add_argument("--previo", metavar="TSV", help="Inventario anterior del que conservar tratamiento y motivo.")
    p.add_argument("--sobrescribir", action="store_true")
    p.set_defaults(funcion=cmd_inventariar)

    p = sub.add_parser("tratamiento", help="Comprueba que cada archivo del inventario tenga tratamiento explícito.")
    p.add_argument("inventario")
    p.set_defaults(funcion=cmd_tratamiento)

    p = sub.add_parser("comparar", help="Compara dos carpetas o inventarios por ruta, tamaño y SHA-256.")
    p.add_argument("a", help="Carpeta o inventario .tsv de referencia.")
    p.add_argument("b", help="Carpeta o inventario .tsv a contrastar.")
    p.add_argument("--excluir", action="append", metavar="PATRON")
    p.add_argument("--solo-incluidos", action="store_true",
                   help="Con A como inventario: esperar en B solo las entradas con tratamiento «incluido».")
    p.set_defaults(funcion=cmd_comparar)
    return parser


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            # Con la salida redirigida, Windows usa la página de códigos local y daña los acentos.
            if not flujo.isatty() and (flujo.encoding or "").lower().replace("-", "") != "utf8":
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")
    args = construir_parser().parse_args(argv)
    try:
        return args.funcion(args)
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
