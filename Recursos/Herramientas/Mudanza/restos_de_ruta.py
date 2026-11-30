"""Barrido de lo que una mudanza de carpetas deja apuntando a la ruta antigua, y reparación de lo que se puede arreglar.

Una mudanza no se da por completa mientras quede una referencia a la ruta antigua sin resolver. Este módulo recorre TODOS los
archivos de los proyectos (también los que Git ignora, que la reescritura no toca) y clasifica cada hallazgo:

  Bloquean (la mudanza queda INCOMPLETA y no se puede borrar el original):
    enlace_roto                    un enlace o ruta relativa que apuntaba a algo que se movió y ya no llega.
    ruta_absoluta_sin_reescribir   la ruta antigua, absoluta, en un texto que se debía reescribir y no se reescribió (ambigua).
    extension_desconocida          la ruta antigua en un texto con una extensión que la herramienta no reconoce.
  Se informan, no bloquean (no son un error de la mudanza):
    historica                      en una carpeta de cortes congelados: describe lo que pasó y no se reescribe.
    registro                       en un `.log`, `.patch` o `.diff`: es el registro de algo que ocurrió con esa ruta; reescribirlo
                                   falsearía lo que pasó.
    ignorada_por_git               en un archivo que Git ignora (salidas, registros): se regenera o es un registro.
    binario_con_ruta               dentro de un documento comprimido (.docx, .xlsx, .pptx, .odt, .zip): hay que corregirlo a mano.

El resultado de una mudanza queda en `restos.json` de su registro.

Orden suelta, para auditar una mudanza ya hecha (en solo lectura) o repararla:

    python restos_de_ruta.py ANTES DESPUES CARPETA [CARPETA ...] [--registro RESULTADO.json] [--reparar]
                             [--respaldo CARPETA] [--forzar] [--incluir-historicas] [--json ARCHIVO] [--solo NOMBRE ...]

  ANTES, DESPUES  las rutas de la mudanza (la carpeta que se movió y adónde).
  CARPETA         una carpeta que agrupa proyectos (cada subcarpeta se revisa); se puede repetir.
  --registro      el `resultado.json` de la mudanza: dice qué elementos se movieron, para recalcular también los enlaces de
                  esos proyectos hacia afuera. Sin él, todo se trata como proyectos que no se movieron.
  --solo          revisa (y repara) solo las subcarpetas con esos nombres; sin esta opción, todas.
  --reparar       reescribe lo reescribible, con respaldo del original; no toca un proyecto con cambios sin guardar en Git
                  salvo --forzar.
Sale con 0 si no queda ningún resto que bloquee, con 1 si queda alguno y con 2 si no pudo empezar.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))

import enlaces_relativos as er  # noqa: E402
import mover_proyecto as mp  # noqa: E402

BLOQUEANTES = ("enlace_roto", "ruta_absoluta_sin_reescribir", "extension_desconocida")
INFORMATIVAS = ("historica", "registro", "ignorada_por_git", "binario_con_ruta")
SUFIJOS_DE_REGISTRO = {".log", ".patch", ".diff"}
SUFIJOS_COMPRIMIDOS = {".docx", ".xlsx", ".pptx", ".odt", ".ods", ".odp", ".zip"}
TOPE_COMPRIMIDO = 50 * 1024 * 1024
TOPE_MIEMBRO = 20 * 1024 * 1024
LIMITE_LINEAS = 25


def todos_los_archivos(raiz: Path) -> list[Path]:
    """Todos los archivos de la carpeta, también los que Git ignora, sin entrar en enlaces ni en carpetas de dependencias."""
    resultado = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if d not in mp.EXCLUIDAS and not mp.es_enlace_o_union(os.path.join(carpeta, d)))
        resultado += [Path(carpeta) / n for n in sorted(nombres) if not mp.es_enlace_o_union(os.path.join(carpeta, n))]
    return resultado


def patron_de_la_ruta(pares: list[tuple[str, str]], destinos: bool = False) -> re.Pattern[str]:
    """La ruta antigua (o, con `destinos`, la nueva) en cualquiera de sus formas, con o sin lo que venga después."""
    formas = {f for par in pares for f in mp.variantes(os.path.normpath(par[1] if destinos else par[0]))}
    return re.compile("|".join(re.escape(f) for f in sorted(formas, key=len, reverse=True)), re.IGNORECASE)


def menciona_la_antigua(linea: str, antigua: re.Pattern[str], nueva: re.Pattern[str]) -> bool:
    """Si la línea tiene la ruta antigua.

    Una ruta puede contener a la otra: si la nueva es la madre de la antigua (se sube una carpeta), toda ruta antigua empieza
    como la nueva; si la antigua es la madre, toda ruta nueva empieza como la antigua. En cada posición manda la más larga.
    """
    largo_de_la_nueva = {m.start(): m.end() - m.start() for m in nueva.finditer(linea)}
    return any(largo_de_la_nueva.get(m.start(), 0) <= m.end() - m.start() for m in antigua.finditer(linea))


def _mencion_en_comprimido(ruta: Path, patron: re.Pattern[str]) -> bool:
    try:
        if ruta.stat().st_size > TOPE_COMPRIMIDO:
            return False
        with zipfile.ZipFile(ruta) as z:
            for miembro in z.infolist():
                if miembro.file_size > TOPE_MIEMBRO or miembro.is_dir():
                    continue
                try:
                    texto = z.read(miembro).decode("utf-8", errors="ignore")
                except (OSError, RuntimeError, zipfile.BadZipFile):
                    continue
                if patron.search(texto):
                    return True
    except (OSError, zipfile.BadZipFile):
        return False
    return False


def buscar(carpetas: list[tuple[Path, str]], pares: list[tuple[str, str]], incluir_historicas: bool = False,
           prever: bool = False, base: tuple[str, str] | None = None,
           avance: Callable[[str], None] | None = None) -> list[dict]:
    """Los restos de la ruta antigua en cada carpeta `(raiz, donde)`; `donde` como en `mover_proyecto.planear`.

    Con `prever`, las carpetas a mover siguen en su sitio (`donde` es «antes»): se calcula lo que la reescritura haría y se busca
    en ese texto, y las referencias relativas se juzgan como si la copia ya existiera. Sirve para saber, antes de copiar, qué
    restos dejaría la mudanza. No escribe nada. `base` es (ANTES, DESPUES) de toda la mudanza; sin ella, el primer par."""
    patron = patron_de_la_ruta(pares)
    patron_nuevo = patron_de_la_ruta(pares, True)
    existe = er.existe_tras_la_mudanza(pares) if prever else None
    restos: list[dict] = []
    for raiz, donde in carpetas:
        if avance:
            avance(raiz.name)
        con_git = set(mp.archivos_del_proyecto(raiz))
        reescritos = mp.planear(raiz, *(base or pares[0]), incluir_historicas, pares, donde).cambios if prever else {}
        for ruta in todos_los_archivos(raiz):
            relativa = ruta.relative_to(raiz).as_posix()

            def anotar(clase: str, linea: int, texto: str) -> None:
                restos.append({"proyecto": raiz.name, "archivo": relativa, "linea": linea, "clase": clase, "texto": texto.strip()[:140]})

            def clase_de(base: str) -> str:
                if not incluir_historicas and mp.es_historica(raiz, ruta):
                    return "historica"
                if ruta not in con_git:
                    return "ignorada_por_git"
                return base

            if ruta.suffix.lower() in SUFIJOS_COMPRIMIDOS:
                if _mencion_en_comprimido(ruta, patron):
                    anotar("binario_con_ruta", 0, "la ruta antigua aparece dentro del documento")
                continue
            texto = mp.leer_texto(ruta)
            if texto is None or "\0" in texto[:4096]:
                continue
            if ruta in reescritos:
                texto = reescritos[ruta][0]
            candidato = mp.es_candidato(ruta)
            for numero, linea in enumerate(texto.split("\n"), 1):
                if menciona_la_antigua(linea, patron, patron_nuevo):
                    anotar(clase_de("ruta_absoluta_sin_reescribir" if candidato else "registro" if ruta.suffix.lower() in SUFIJOS_DE_REGISTRO else "extension_desconocida"), numero, linea)
            if candidato:
                antes, ahora = er.ubicaciones(ruta, donde, pares)
                for numero, referencia in er.rotas_por_la_mudanza(texto, ahora if prever else ruta, antes, pares,
                                                                  ruta.suffix.lower() in er.SUFIJOS_CON_RUTAS_SUELTAS, existe):
                    anotar(clase_de("enlace_roto"), numero, referencia)
    return restos


def bloqueantes(restos: list[dict]) -> list[dict]:
    return [r for r in restos if r["clase"] in BLOQUEANTES]


def resumen(restos: list[dict]) -> list[str]:
    """Las líneas del informe: cuántos hay de cada clase y los primeros que bloquean."""
    if not restos:
        return ["Barrido de restos de la ruta antigua: ninguno."]
    lineas = ["Barrido de restos de la ruta antigua: " + ", ".join(
        f"{sum(1 for r in restos if r['clase'] == c)} {c}" for c in BLOQUEANTES + INFORMATIVAS if any(r["clase"] == c for r in restos)) + "."]
    bloquean = bloqueantes(restos)
    for r in bloquean[:LIMITE_LINEAS]:
        lineas.append(f"  [{r['clase']}] {r['proyecto']}/{r['archivo']}:{r['linea']}  {r['texto']}")
    if len(bloquean) > LIMITE_LINEAS:
        lineas.append(f"  (+{len(bloquean) - LIMITE_LINEAS} más; están todos en restos.json)")
    return lineas


def carpetas_de(agrupadoras: list[Path], movidos: set[str], solo: list[str] | None = None) -> list[tuple[Path, str]]:
    """Cada subcarpeta de las carpetas que agrupan proyectos, marcada como movida («despues») si está en `movidos`."""
    resultado = []
    for agrupadora in agrupadoras:
        if not agrupadora.is_dir():
            raise mp.ErrorDeUso(f"{agrupadora} no es una carpeta")
        for p in sorted(x for x in agrupadora.iterdir() if x.is_dir() and x.name not in mp.EXCLUIDAS):
            if solo is None or p.name in solo:
                resultado.append((p, "despues" if er.clave(str(p)) in movidos else "fija"))
    if solo is not None and (faltan := [n for n in solo if n not in {p.name for p, _ in resultado}]):
        raise mp.ErrorDeUso("no hay ninguna subcarpeta con ese nombre: " + ", ".join(faltan))
    return resultado


def reparar(carpetas: list[tuple[Path, str]], antes: str, despues: str, pares: list[tuple[str, str]], respaldo: Path,
            historicas: bool, forzar: bool) -> list[str]:
    informe = []
    for raiz, donde in carpetas:
        if not forzar and (mp.git(raiz, "status", "--porcelain") or "").strip():
            informe.append(f"  {raiz.name}: tiene cambios sin guardar en Git; no se toca (guárdalos o usa --forzar)")
            continue
        plan = mp.planear(raiz, antes, despues, historicas, pares, donde)
        for ruta, (nuevo, _) in plan.cambios.items():
            destino = respaldo / raiz.name / ruta.relative_to(raiz)
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(ruta.read_bytes())
            ruta.write_bytes(nuevo.encode("utf-8"))
        if plan.cambios:
            informe.append(f"  {raiz.name}: {sum(n for _, n in plan.cambios.values())} apariciones reescritas en {len(plan.cambios)} archivos (respaldo en {respaldo / raiz.name})")
    return informe or ["  Nada que reescribir."]


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("antes")
    a.add_argument("despues")
    a.add_argument("carpetas", nargs="+", type=Path)
    a.add_argument("--registro", type=Path)
    a.add_argument("--reparar", action="store_true")
    a.add_argument("--respaldo", type=Path)
    a.add_argument("--forzar", action="store_true")
    a.add_argument("--incluir-historicas", action="store_true")
    a.add_argument("--json", type=Path)
    a.add_argument("--solo", nargs="+")
    args = a.parse_args(argumentos)
    try:
        antes, despues = os.path.normpath(args.antes), os.path.normpath(args.despues)
        pares = [(antes, despues)]
        movidos: set[str] = set()
        if args.registro:
            resultado = json.loads(args.registro.read_text(encoding="utf-8"))
            pares = [(e["origen"], e["destino"]) for e in resultado.get("elementos", [])] or pares
            movidos = {er.clave(e["destino"]) for e in resultado.get("elementos", [])}
        carpetas = carpetas_de(args.carpetas, movidos, args.solo)
    except (mp.ErrorDeUso, OSError, ValueError, KeyError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    salida: list[str] = []
    if args.reparar:
        from datetime import datetime
        respaldo = args.respaldo or Path.home() / ".kit-universal" / "respaldos" / datetime.now().strftime("%Y%m%d-%H%M%S") / "restos"
        salida.append("Reparación:")
        salida += reparar(carpetas, antes, despues, pares, respaldo, args.incluir_historicas, args.forzar)
    restos = buscar(carpetas, pares, args.incluir_historicas)
    if args.json:
        args.json.write_text(json.dumps(restos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    salida += resumen(restos)
    print("\n".join(salida))
    return 1 if bloqueantes(restos) else 0


if __name__ == "__main__":
    sys.exit(main())
