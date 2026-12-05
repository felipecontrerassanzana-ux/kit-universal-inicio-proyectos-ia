"""Verifica un paquete de traspaso por dimensiones separadas, sin un OK global.

Un paquete de traspaso (carpeta con un manifiesto JSON, documentos de paquete y
tramos con las fuentes incrustadas) se contrasta en cuatro dimensiones que no se
sustituyen entre sí:

- CORTE: el manifiesto es legible, completo y sus archivos de paquete existen.
- PAQUETE: el texto incrustado de cada fuente coincide con la huella que declara
  y con la del manifiesto, y cada fuente del manifiesto está incrustada una vez.
- VIGENCIA: las fuentes vivas del proyecto siguen teniendo la huella del corte.
- COBERTURA: el inventario técnico existe y no hay archivos vivos sin lugar en el
  manifiesto.

Solo lee. No ejecuta nada del proyecto. Reutiliza el recorrido de
inventario_traspaso.py. Requiere Python 3.9 o posterior, sin dependencias.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import inventario_traspaso as inv  # noqa: E402

DIMENSIONES = ("corte", "paquete", "vigencia", "cobertura")
OK = "SIN_DIFERENCIAS"
DIFERENCIAS = "DIFERENCIAS"
NO_COMPROBADO = "NO_COMPROBADO"
NO_EJECUTADO = "NO_EJECUTADO"
SHA = re.compile(r"^[0-9a-f]{64}$")
ENCABEZADO = re.compile(r"^## Fuente: `(.+)`\s*$")
TAMANO = re.compile(r"(\d+)\s*bytes")
HUELLA = re.compile(r"`([0-9a-fA-F]{64})`")
APERTURA = re.compile(r"^(`{3,})text\s*$")
MAXIMO_LISTADO = 8


class Dimension:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.estado = OK
        self.detalle: list[str] = []
        self.nota: list[str] = []

    def diferencia(self, texto: str) -> None:
        self.estado = DIFERENCIAS
        self.detalle.append(texto)

    def sin_comprobar(self, texto: str) -> None:
        if self.estado == OK:
            self.estado = NO_COMPROBADO
        self.nota.append(texto)


def _sha(datos: bytes) -> str:
    return hashlib.sha256(datos).hexdigest()


def cargar_manifiesto(carpeta: Path, nombre: str) -> tuple[dict | None, str]:
    ruta = carpeta / nombre
    if not ruta.is_file():
        return None, f"no existe {nombre} en {carpeta}"
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return None, f"manifiesto ilegible: {error}"
    if not isinstance(datos, dict):
        return None, "el manifiesto no es un objeto JSON"
    return datos, ""


def comprobar_corte(carpeta: Path, manifiesto: dict, ruta_manifiesto: Path, huella_esperada: str | None) -> Dimension:
    d = Dimension("corte")
    for clave in ("project", "generated_at", "package_files", "sources"):
        if clave not in manifiesto:
            d.diferencia(f"el manifiesto no trae «{clave}»")
    for faltante in manifiesto.get("package_files", []):
        if not (carpeta / faltante).is_file():
            d.diferencia(f"falta el archivo de paquete {faltante}")
    for fuente in manifiesto.get("sources", []):
        if not isinstance(fuente, dict) or not fuente.get("path") or not SHA.match(str(fuente.get("sha256", ""))):
            d.diferencia(f"entrada de fuente mal formada: {fuente!r}"[:160])
            continue
        if not isinstance(fuente.get("bytes"), int):
            d.diferencia(f"la fuente {fuente['path']} no declara bytes")
    actual = _sha(ruta_manifiesto.read_bytes())
    if huella_esperada is None:
        d.sin_comprobar(
            "inmutabilidad del corte: el manifiesto no trae sello propio y no se dio --huella-manifiesto; "
            f"no se puede probar que no se reescribió. Huella actual: {actual}; generado: {manifiesto.get('generated_at', '?')}"
        )
    elif actual.lower() != huella_esperada.lower():
        d.diferencia(f"la huella del manifiesto ({actual}) no coincide con la registrada ({huella_esperada.lower()}): el corte se reescribió")
    return d


def _bloques(texto: str) -> list[dict]:
    lineas = texto.split("\n")
    bloques: list[dict] = []
    i = 0
    while i < len(lineas):
        m = ENCABEZADO.match(lineas[i])
        if not m:
            i += 1
            continue
        bloque = {"path": m.group(1), "tamano": None, "huella": None, "contenido": None}
        j = i + 1
        while j < len(lineas) and not APERTURA.match(lineas[j]) and not ENCABEZADO.match(lineas[j]):
            t = TAMANO.search(lineas[j])
            h = HUELLA.search(lineas[j])
            if t:
                bloque["tamano"] = int(t.group(1))
            if h:
                bloque["huella"] = h.group(1).lower()
            j += 1
        if j < len(lineas) and APERTURA.match(lineas[j]):
            valla = APERTURA.match(lineas[j]).group(1)
            k = j + 1
            cuerpo = []
            while k < len(lineas) and lineas[k].rstrip(chr(13)) != valla:
                cuerpo.append(lineas[k])
                k += 1
            if k < len(lineas):
                bloque["contenido"] = "\n".join(cuerpo)
                j = k
        bloques.append(bloque)
        i = max(j, i + 1)
    return bloques


def comprobar_paquete(carpeta: Path, manifiesto: dict) -> Dimension:
    d = Dimension("paquete")
    encontrados: dict[str, list[dict]] = {}
    for archivo in sorted(carpeta.rglob("*.md")):
        try:
            texto = archivo.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for bloque in _bloques(texto):
            bloque["archivo"] = archivo.relative_to(carpeta).as_posix()
            encontrados.setdefault(bloque["path"], []).append(bloque)
    if not encontrados:
        d.sin_comprobar("no se reconoció ningún bloque «## Fuente: `ruta`» con su texto incrustado: formato de paquete desconocido")
        return d
    declaradas = {f["path"]: f for f in manifiesto.get("sources", []) if isinstance(f, dict) and "path" in f}
    for ruta in sorted(set(declaradas) - set(encontrados)):
        d.diferencia(f"fuente del manifiesto sin texto incrustado: {ruta}")
    for ruta in sorted(set(encontrados) - set(declaradas)):
        d.diferencia(f"texto incrustado de una fuente que el manifiesto no declara: {ruta}")
    distintos = []
    for ruta, lista in sorted(encontrados.items()):
        if len(lista) > 1:
            d.diferencia(f"fuente incrustada {len(lista)} veces: {ruta}")
        for bloque in lista:
            if bloque["contenido"] is None:
                d.diferencia(f"bloque sin texto cerrado: {ruta} en {bloque['archivo']}")
                continue
            esperado = declaradas.get(ruta)
            if esperado and bloque["huella"] != esperado.get("sha256"):
                d.diferencia(f"la huella declarada en el paquete no es la del manifiesto: {ruta} ({bloque['archivo']})")
            if esperado and bloque["tamano"] != esperado.get("bytes"):
                d.diferencia(f"el tamaño declarado en el paquete no es el del manifiesto: {ruta} ({bloque['archivo']})")
            datos = bloque["contenido"].encode("utf-8")
            # El paquete escribe el texto y un salto final antes de cerrar la valla.
            if bloque["huella"] not in (_sha(datos), _sha(datos + b"\n")):
                distintos.append(f"{ruta} (incrustado {len(datos)} bytes, declarado {bloque['tamano']})")
    if distintos:
        d.diferencia(
            f"{len(distintos)} de {sum(len(v) for v in encontrados.values())} textos incrustados no tienen la huella que declaran; "
            "pueden ser adaptaciones (enlaces, saltos de línea) o alteraciones, y esta herramienta no las distingue sin una regla declarada"
        )
        d.detalle.extend("  · " + x for x in distintos[:MAXIMO_LISTADO])
        if len(distintos) > MAXIMO_LISTADO:
            d.detalle.append(f"  · y {len(distintos) - MAXIMO_LISTADO} más")
    return d


def comprobar_vigencia(raiz: Path, manifiesto: dict) -> Dimension:
    d = Dimension("vigencia")
    for fuente in manifiesto.get("sources", []):
        if not isinstance(fuente, dict) or "path" not in fuente:
            continue
        ruta = raiz / fuente["path"]
        if not ruta.is_file():
            d.diferencia(f"la fuente viva ya no existe: {fuente['path']}")
        elif _sha(ruta.read_bytes()) != fuente.get("sha256"):
            d.diferencia(f"la fuente viva cambió desde el corte: {fuente['path']}")
    return d


def comprobar_cobertura(raiz: Path, carpeta: Path, manifiesto: dict) -> Dimension:
    d = Dimension("cobertura")
    tecnico = [r for r in manifiesto.get("technical_inventory", []) if isinstance(r, str)]
    if "technical_inventory" not in manifiesto:
        d.sin_comprobar("el manifiesto no declara technical_inventory")
    for ruta in tecnico:
        if not (raiz / ruta).is_file():
            d.diferencia(f"el archivo técnico del inventario no existe: {ruta}")
    if tecnico:
        d.nota.append(
            f"{len(tecnico)} archivos técnicos: el manifiesto solo guarda su ruta, así que se comprueba su existencia y no su contenido"
        )
    excluidos = [e for e in manifiesto.get("excluded", []) if isinstance(e, str)]
    try:
        excluidos.append(carpeta.resolve().relative_to(raiz.resolve()).as_posix())
    except ValueError:
        pass
    filas, _ = inv.recorrer(raiz, excluidos)
    cubiertos = {f["path"] for f in manifiesto.get("sources", []) if isinstance(f, dict) and "path" in f} | set(tecnico)
    sin_lugar = [f["ruta"] for f in filas if f["ruta"] not in cubiertos]
    if sin_lugar:
        d.diferencia(f"{len(sin_lugar)} archivos vivos no son fuente, ni inventario técnico, ni exclusión declarada")
        d.detalle.extend("  · " + r for r in sin_lugar[:MAXIMO_LISTADO])
        if len(sin_lugar) > MAXIMO_LISTADO:
            d.detalle.append(f"  · y {len(sin_lugar) - MAXIMO_LISTADO} más")
    return d


def verificar(carpeta: Path, raiz: Path, nombre_manifiesto: str, huella: str | None, solo: list[str]) -> tuple[list[Dimension], str]:
    manifiesto, error = cargar_manifiesto(carpeta, nombre_manifiesto)
    resultados: list[Dimension] = []
    if manifiesto is None:
        for nombre in DIMENSIONES:
            d = Dimension(nombre)
            d.estado = NO_COMPROBADO
            d.nota.append(error)
            resultados.append(d)
        return resultados, error
    funciones = {
        "corte": lambda: comprobar_corte(carpeta, manifiesto, carpeta / nombre_manifiesto, huella),
        "paquete": lambda: comprobar_paquete(carpeta, manifiesto),
        "vigencia": lambda: comprobar_vigencia(raiz, manifiesto),
        "cobertura": lambda: comprobar_cobertura(raiz, carpeta, manifiesto),
    }
    for nombre in DIMENSIONES:
        if solo and nombre not in solo:
            d = Dimension(nombre)
            d.estado = NO_EJECUTADO
            resultados.append(d)
        else:
            resultados.append(funciones[nombre]())
    return resultados, ""


def resumen(resultados: list[Dimension]) -> tuple[str, int]:
    if any(d.estado == DIFERENCIAS for d in resultados):
        return "CON_DIFERENCIAS", 1
    if all(d.estado == OK for d in resultados):
        return "TODAS_LAS_DIMENSIONES_SIN_DIFERENCIAS", 0
    return "INCOMPLETO", 3


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verifica un paquete de traspaso por dimensiones separadas.")
    parser.add_argument("paquete", help="Carpeta del paquete (la que contiene el manifiesto).")
    parser.add_argument("--raiz", help="Raíz del proyecto vivo. Por defecto, la carpeta que contiene el paquete.")
    parser.add_argument("--manifiesto", default="MANIFIESTO_MIGRACION.json", help="Nombre del manifiesto dentro del paquete.")
    parser.add_argument("--huella-manifiesto", metavar="SHA256", help="Huella del manifiesto registrada fuera de él, para probar que el corte no se reescribió.")
    parser.add_argument("--solo", action="append", choices=DIMENSIONES, help="Ejecutar solo esa dimensión; se puede repetir. Las demás quedan NO_EJECUTADO.")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    carpeta = Path(args.paquete)
    if not carpeta.is_dir():
        print(f"ERROR: no existe la carpeta {carpeta}", file=sys.stderr)
        return 2
    if args.huella_manifiesto and not SHA.match(args.huella_manifiesto.lower()):
        print("ERROR: --huella-manifiesto debe ser un SHA-256 de 64 caracteres hexadecimales", file=sys.stderr)
        return 2
    raiz = Path(args.raiz) if args.raiz else carpeta.resolve().parent
    resultados, error = verificar(carpeta, raiz, args.manifiesto, args.huella_manifiesto, args.solo or [])
    for d in resultados:
        print(f"{d.nombre.upper()}: {d.estado}")
        for linea in d.detalle:
            print(f"  - {linea}" if not linea.startswith("  ") else linea)
        for linea in d.nota:
            print(f"  · límite: {linea}")
    veredicto, codigo = resumen(resultados)
    print(f"RESULTADO: {veredicto}")
    print("Ninguna dimensión acredita lectura, comprensión, vigencia de autorizaciones ni aceptación.")
    return codigo


if __name__ == "__main__":
    raise SystemExit(main())
