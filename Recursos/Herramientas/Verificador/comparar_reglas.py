"""Lo mecánico de una adopción: qué reglas del proyecto ya están al día con el kit y qué cambió en el kit desde la versión que declara.

Compara, línea por línea y por parecido de palabras, el `AGENTS.md` del proyecto con el bloque de la plantilla breve
vigente del kit (`04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md`), y extrae del CHANGELOG del kit solo
las entradas entre la versión que declara la memoria del proyecto y la vigente. Así `/kit-adoptar` lee lo que
cambió, y no los componentes 04 y 05 ni el CHANGELOG enteros.

Uso:

    python comparar_reglas.py [RUTA_DEL_PROYECTO] [--kit RUTA_DEL_KIT] [--desde VERSION] [--sin-changelog]

Solo lee. El parecido es una heurística: «igual» y «cambiada» son pistas para que la IA lea esas líneas, no un
veredicto. Las reglas propias del proyecto que no se parecen a ninguna del kit se listan aparte: se conservan.
Sale con 0, o con 2 si falta el proyecto, el kit o su plantilla.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import reconocer_proyecto as rp  # noqa: E402

PLANTILLA = Path("04_Recursos_Reutilizables") / "Plantillas" / "11_AGENTS_BREVE.md"
VERSION_EN_ENCABEZADO = re.compile(r"^## .*?(?:\[|\bv)(\d+\.\d+\.\d+)\b")
IGUAL, PARECIDA = 0.8, 0.45
MINIMO_PALABRAS = 6
VACIAS = set("a al como con de del el en es la las lo los no o para por que se si sin su sus un una y ya".split())


class ErrorDeUso(Exception):
    pass


def palabras(linea: str) -> set[str]:
    sin_tildes = "".join(c for c in unicodedata.normalize("NFKD", linea.lower()) if not unicodedata.combining(c))
    return {w for w in re.findall(r"[a-z0-9]+", sin_tildes) if w not in VACIAS and len(w) > 1}


def parecido(a: set[str], b: set[str]) -> float:
    return len(a & b) / max(len(a | b), 1)


def reglas_de(texto: str) -> list[tuple[str, str]]:
    """(sección, línea) de cada regla: viñetas y líneas de texto con contenido, fuera de los encabezados."""
    seccion, salida = "(inicio)", []
    for linea in texto.replace("\r\n", "\n").split("\n"):
        s = linea.strip()
        if s.startswith("#"):
            seccion = s.lstrip("#").strip()
            continue
        if s.startswith("```") or not s:
            continue
        s = re.sub(r"^[-*]\s+", "", s)
        if len(palabras(s)) >= MINIMO_PALABRAS:
            salida.append((seccion, s))
    return salida


def bloque_de_la_plantilla(kit: Path) -> str:
    archivo = kit / PLANTILLA
    if not archivo.is_file():
        raise ErrorDeUso(f"no está la plantilla breve del kit: {archivo}")
    m = re.search(r"```text\n(.*?)\n```", archivo.read_text(encoding="utf-8").replace("\r\n", "\n"), re.S)
    if not m:
        raise ErrorDeUso("la plantilla breve no tiene su bloque «```text»")
    return m.group(1)


def comparar(proyecto: str, plantilla: str) -> tuple[list, list, list, list]:
    del_kit = reglas_de(plantilla)
    propias = reglas_de(proyecto)
    conjuntos = [palabras(l) for _, l in propias]
    usadas: set[int] = set()
    iguales, cambiadas, faltan = [], [], []
    for seccion, regla in del_kit:
        p = palabras(regla)
        puntajes = [(parecido(p, c), i) for i, c in enumerate(conjuntos)]
        mejor, i = max(puntajes, default=(0.0, -1))
        if mejor >= IGUAL:
            iguales.append((seccion, regla))
            usadas.add(i)
        elif mejor >= PARECIDA:
            cambiadas.append((seccion, regla, propias[i][1], mejor))
            usadas.add(i)
        else:
            faltan.append((seccion, regla))
    solo_del_proyecto = [propias[i] for i in range(len(propias)) if i not in usadas]
    return iguales, cambiadas, faltan, solo_del_proyecto


def como_tupla(version: str) -> tuple[int, ...]:
    return tuple(int(x) for x in version.split("."))


def entradas_entre(kit: Path, desde: str, hasta: str) -> list[str]:
    """Las entradas de los CHANGELOG del kit con versión mayor que `desde` y hasta `hasta`, más «Sin publicar»."""
    salida = []
    # El CHANGELOG anterior vive en `Documentos/` desde que se ordenó la raíz del kit; en un kit más antiguo estaba en la raíz.
    for nombre in ("CHANGELOG.md", "Documentos/CHANGELOG_ANTERIOR.md", "CHANGELOG_ANTERIOR.md"):
        archivo = kit / nombre
        if not archivo.is_file():
            continue
        lineas = archivo.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
        actual: list[str] | None = None
        for linea in lineas + ["## fin"]:
            if linea.startswith("## "):
                if actual:
                    salida.append("\n".join(actual).rstrip())
                m = VERSION_EN_ENCABEZADO.match(linea)
                vale = (m and como_tupla(desde) < como_tupla(m.group(1)) <= como_tupla(hasta)) or linea.startswith("## [Sin publicar]")
                actual = [linea] if vale else None
            elif actual is not None:
                actual.append(linea)
    return salida


def recortar(texto: str, largo: int = 160) -> str:
    return texto if len(texto) <= largo else texto[:largo - 1] + "…"


def informe(raiz: Path, kit: Path, desde: str | None, con_changelog: bool) -> list[str]:
    reglas = raiz / "AGENTS.md"
    if not reglas.is_file():
        raise ErrorDeUso(f"el proyecto no tiene AGENTS.md: {reglas}")
    vigente = rp.version_vigente(kit)
    if desde is None:
        memoria = rp.vp.ubicar_memoria(raiz, rp.archivos_del_proyecto(raiz)[0])
        if memoria:
            desde = rp.version_declarada(rp.vp.leer(memoria))
    iguales, cambiadas, faltan, propias = comparar(rp.vp.leer(reglas), bloque_de_la_plantilla(kit))
    total = len(iguales) + len(cambiadas) + len(faltan)
    lineas = [f"# Comparación de reglas de «{raiz.name}» con el kit {vigente or '(versión desconocida)'}", "",
              "Generada por código y en solo lectura. El parecido entre líneas es una heurística: confirmar leyendo.", "",
              f"- Versión del kit que declara la memoria: {desde or 'no declara'}.",
              f"- Reglas de la plantilla breve vigente: {total}. Iguales o casi: {len(iguales)}. Parecidas, con cambios: {len(cambiadas)}. Sin equivalente en el proyecto: {len(faltan)}.",
              f"- Líneas del proyecto que no se parecen a ninguna regla del kit (propias, se conservan): {len(propias)}.", ""]
    if cambiadas:
        lineas += ["## Parecidas, con cambios", "", "Comparar cada par y proponer la redacción vigente sin perder lo propio del proyecto.", ""]
        for seccion, regla, suya, p in cambiadas:
            lineas += [f"- [{seccion}] {p:.0%}", f"  - kit: {recortar(regla)}", f"  - proyecto: {recortar(suya)}"]
        lineas.append("")
    if faltan:
        lineas += ["## Sin equivalente en el proyecto", "", "Reglas del kit que el proyecto no parece tener; proponerlas.", ""]
        lineas += [f"- [{s}] {recortar(r)}" for s, r in faltan] + [""]
    if propias:
        lineas += ["## Propias del proyecto", ""] + [f"- [{s}] {recortar(r, 120)}" for s, r in propias[:40]]
        lineas += ([f"- (+{len(propias) - 40} más)"] if len(propias) > 40 else []) + [""]
    if con_changelog:
        if not desde or not vigente:
            lineas += ["## Cambios del kit", "", "Sin versión declarada o vigente: no se extrae el CHANGELOG (caso (b) de la adopción: contrastar con los componentes vigentes).", ""]
        elif como_tupla(desde) >= como_tupla(vigente):
            lineas += ["## Cambios del kit", "", f"El proyecto declara {desde}, igual o posterior a la vigente {vigente}: nada que adoptar por versión.", ""]
        else:
            entradas = entradas_entre(kit, desde, vigente)
            peso = sum(len(e.encode("utf-8")) for e in entradas)
            lineas += [f"## Cambios del kit entre {desde} y {vigente}", "",
                       f"{len(entradas)} entradas, {rp.kb(peso)}, de los CHANGELOG del kit, sin cambios en su texto.", ""] + entradas + [""]
    return lineas


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("ruta", nargs="?", type=Path, default=Path.cwd(), help="carpeta del proyecto")
    a.add_argument("--kit", type=Path, help="carpeta del kit; sin ella, la de ~/.kit-universal/ruta.txt")
    a.add_argument("--desde", help="versión del kit desde la que comparar, si la memoria no la declara")
    a.add_argument("--sin-changelog", action="store_true", help="no extraer los cambios del kit")
    args = a.parse_args(argumentos)
    kit = args.kit
    if kit is None and rp.ARCHIVO_RUTA.is_file():
        kit = Path(rp.ARCHIVO_RUTA.read_text(encoding="utf-8").strip())
    try:
        if kit is None or not kit.is_dir():
            raise ErrorDeUso("no se sabe dónde está el kit: use --kit")
        lineas = informe(args.ruta.resolve(), kit.resolve(), args.desde, not args.sin_changelog)
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print("\n".join(lineas).rstrip() + "\n", end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
