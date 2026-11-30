"""Mueve archivos y carpetas dentro de un proyecto sin dejar enlaces rotos, a partir de una tabla de movimientos versionada.

Reordenar la documentación de un proyecto que crece se repite. Cada reorden se anota como filas de una tabla en Markdown
(«Antes → Después», con fecha y motivo) que el proyecto conserva y amplía, y esta herramienta la aplica: mueve lo pendiente
y corrige en todos los archivos, registros históricos incluidos, el destino de cada enlace a lo que se movió. Uso:

    python mover_archivos.py simular   RAIZ --tabla docs/MOVIMIENTOS.md
    python mover_archivos.py aplicar   RAIZ --tabla docs/MOVIMIENTOS.md [--forzar]
    python mover_archivos.py comprobar RAIZ [--estricto]

  simular    muestra lo que haría, sin escribir nada.
  aplicar    mueve y reescribe. Se niega, sin escribir nada, si quedaría un enlace roto que antes funcionaba.
  comprobar  lista los enlaces relativos rotos de los documentos del proyecto; con --estricto sale con 1 si hay alguno, y
             con --sueltas cuenta también las rutas `./` o `../` escritas como texto.
  --forzar   aplica aunque Git tenga cambios sin guardar (por defecto se exige que no, para que la diferencia sea solo esta).

La tabla. Cualquier tabla de Markdown del archivo cuyos encabezados incluyan «Antes» y «Después»; las rutas son relativas a
la raíz del proyecto, con `/`, y pueden ir entre comillas invertidas. Una fila mueve un archivo o una carpeta entera. El
estado de cada fila sale del disco, no se guarda: pendiente si existe «Antes» y no «Después», hecha si es al revés, en
conflicto si existen las dos y perdida si no existe ninguna. Por eso aplicar dos veces no hace nada la segunda, y las
cadenas (A → B en una fila y B → C en otra posterior) se resuelven en el orden de la tabla.

Qué corrige:
  - Enlaces relativos (`](ruta)`, `](<ruta>)`, `href`, `src` y, en documentos, rutas sueltas `./` o `../`), en todos los
    archivos de texto, también los registros históricos: cambia solo el destino del enlace, ninguna otra palabra.
  - Citas por ruta desde la raíz del proyecto (`docs/01/x.md`, como texto), solo en documentos; en otros archivos de texto
    se informan para revisar.
  - Citas por nombre suelto (`x.md`) cuando un archivo cambia de nombre: solo si el nombre lleva extensión, era único en el
    proyecto y aparece como palabra entera, y fuera de las carpetas históricas. Lo demás se informa para revisar.
Nunca reescribe la tabla de movimientos, que es la historia de dónde estuvo cada archivo.

Sale con 0 si terminó, con 1 si quedarían (o quedaron) enlaces rotos nuevos, y con 2 si no pudo empezar (uso, tabla, filas en
conflicto o perdidas, Git con cambios).
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))  # con `python -I`, la carpeta del script no está en la ruta de importación

import enlaces_relativos as er  # noqa: E402
import mover_proyecto as mp  # noqa: E402

DOCUMENTOS = er.SUFIJOS_CON_RUTAS_SUELTAS
LIMITE = 40
FILA_SEPARADORA = re.compile(r"^\|?\s*:?-{3,}")


class ErrorDeUso(Exception):
    pass


# --- La tabla ---------------------------------------------------------------------------------------------------------

@dataclass
class Fila:
    linea: int
    antes: str  # relativa a la raíz, con `/`
    despues: str
    estado: str = ""


def _celdas(linea: str) -> list[str]:
    texto = linea.strip()
    if texto.startswith("|"):
        texto = texto[1:]
    if texto.endswith("|"):
        texto = texto[:-1]
    return [c.strip() for c in texto.split("|")]


def _ruta_de_celda(celda: str, linea: int) -> str:
    ruta = celda.strip().strip("`").strip().replace("\\", "/")
    while ruta.startswith("./"):
        ruta = ruta[2:]
    ruta = ruta.rstrip("/")
    if not ruta:
        raise ErrorDeUso(f"tabla, línea {linea}: una ruta está vacía")
    if os.path.isabs(ruta) or re.match(r"^[A-Za-z]:", ruta) or ruta.startswith("/"):
        raise ErrorDeUso(f"tabla, línea {linea}: «{ruta}» es absoluta; las rutas van relativas a la raíz del proyecto")
    if ".." in ruta.split("/"):
        raise ErrorDeUso(f"tabla, línea {linea}: «{ruta}» sale de la raíz del proyecto")
    return ruta


def leer_tabla(archivo: Path) -> list[Fila]:
    """Las filas de las tablas con columnas «Antes» y «Después», en el orden del archivo."""
    try:
        lineas = archivo.read_bytes().decode("utf-8-sig").splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise ErrorDeUso(f"no se pudo leer la tabla {archivo}: {error}") from error
    filas: list[Fila] = []
    columnas: tuple[int, int] | None = None
    for n, linea in enumerate(lineas, 1):
        if not linea.lstrip().startswith("|"):
            columnas = None
            continue
        if FILA_SEPARADORA.match(linea.strip()):
            continue
        celdas = _celdas(linea)
        normales = [c.strip("*` ").lower().replace("é", "e") for c in celdas]
        if "antes" in normales and "despues" in normales:
            columnas = (normales.index("antes"), normales.index("despues"))
            continue
        if columnas is None:
            continue
        if max(columnas) >= len(celdas):
            raise ErrorDeUso(f"tabla, línea {n}: la fila tiene menos columnas que su encabezado")
        antes, despues = _ruta_de_celda(celdas[columnas[0]], n), _ruta_de_celda(celdas[columnas[1]], n)
        if antes == despues:
            raise ErrorDeUso(f"tabla, línea {n}: «Antes» y «Después» son la misma ruta")
        if despues.startswith(antes + "/"):
            raise ErrorDeUso(f"tabla, línea {n}: «{antes}» no puede ir a parar dentro de sí misma")
        filas.append(Fila(n, antes, despues))
    return filas


# --- Movimientos encadenados ------------------------------------------------------------------------------------------

def _adelante(ruta: str, pares: list[tuple[str, str]]) -> str:
    """Dónde queda RUTA tras aplicar los pares en orden (cada uno, si la alcanza)."""
    for a, d in pares:
        nueva = er.reubicar(ruta, a, d)
        if nueva is not None:
            ruta = nueva
    return os.path.normpath(ruta)


def _atras(ruta: str, pares: list[tuple[str, str]]) -> str:
    """De dónde venía RUTA antes de los pares (el inverso de `_adelante`)."""
    for a, d in reversed(pares):
        vieja = er.reubicar(ruta, d, a)
        if vieja is not None:
            ruta = vieja
    return os.path.normpath(ruta)


def existe_virtual(pares: list[tuple[str, str]], existe: Callable[[str], bool] = os.path.lexists) -> Callable[[str], bool]:
    """Si RUTA existiría tras aplicar los pares, sin mover nada: existe hoy su origen y los pares lo llevan justo ahí."""
    def resultado(ruta: str) -> bool:
        origen = _atras(ruta, pares)
        return existe(origen) and er.clave(_adelante(origen, pares)) == er.clave(ruta)
    return resultado


def clasificar(raiz: Path, filas: list[Fila]) -> list[tuple[str, str]]:
    """Pone a cada fila su estado según el disco y las filas pendientes anteriores, y da los pares absolutos pendientes."""
    pendientes: list[tuple[str, str]] = []
    for fila in filas:
        existe = existe_virtual(pendientes)
        a, d = str(raiz / fila.antes), str(raiz / fila.despues)
        hay_a, hay_d = existe(a), existe(d)
        fila.estado = {(True, False): "pendiente", (False, True): "hecha", (True, True): "conflicto"}.get((hay_a, hay_d), "perdida")
        if fila.estado == "pendiente":
            pendientes.append((os.path.normpath(a), os.path.normpath(d)))
    return pendientes


def pares_compuestos(pendientes: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Cada origen en disco con su destino final (A → B → C da A → C), los más específicos primero, para `reubicar_pares`."""
    vistos: dict[str, tuple[str, str]] = {}
    for i, (a, _) in enumerate(pendientes):
        origen = _atras(a, pendientes[:i])
        vistos.setdefault(er.clave(origen), (origen, _adelante(origen, pendientes)))
    return sorted(vistos.values(), key=lambda par: len(par[0]), reverse=True)


# --- Enlaces rotos ----------------------------------------------------------------------------------------------------

def _enlaces_rotos(texto: str, archivo: str, existe: Callable[[str], bool], sueltas: bool) -> list[tuple[int, str, str]]:
    """(línea, referencia, destino absoluto) de cada referencia relativa del texto cuyo destino no existe."""
    rotos = []
    for inicio, _, referencia in er.referencias(texto, sueltas):
        ruta, _ = er._partir(referencia)
        if not ruta:
            continue
        normal = (unquote(ruta) if "%" in ruta else ruta).replace("\\", "/")
        destino = os.path.normpath(os.path.join(os.path.dirname(archivo), normal))
        if not existe(destino):
            rotos.append((texto.count("\n", 0, inicio) + 1, referencia, destino))
    return rotos


def es_documento(ruta: Path | str) -> bool:
    return Path(ruta).suffix.lower() in DOCUMENTOS


# --- El plan ----------------------------------------------------------------------------------------------------------

@dataclass
class Plan:
    raiz: Path
    filas: list[Fila]
    pares: list[tuple[str, str]] = field(default_factory=list)  # compuestos, absolutos
    pendientes: list[tuple[str, str]] = field(default_factory=list)  # en el orden de la tabla
    textos: dict[str, tuple[str, str]] = field(default_factory=dict)  # archivo de hoy -> (texto de hoy, texto nuevo)
    enlaces: dict[str, list[tuple[str, str]]] = field(default_factory=dict)
    citas: dict[str, list[tuple[str, str]]] = field(default_factory=dict)
    para_revisar: list[str] = field(default_factory=list)
    rotos_antes: list[tuple[str, int, str]] = field(default_factory=list)
    rotos_nuevos: list[tuple[str, int, str]] = field(default_factory=list)
    claves_antes: set[tuple[str, str, str]] = field(default_factory=set)
    no_texto: int = 0

    def rel(self, ruta: str | Path) -> str:
        try:
            return Path(ruta).relative_to(self.raiz).as_posix()
        except ValueError:
            return str(ruta)

    def destino(self, ruta: str) -> str:
        return _adelante(ruta, self.pendientes)

    def anotar_rotos_de_antes(self, hoy: str, texto: str) -> None:
        for linea, referencia, destino in _enlaces_rotos(texto, hoy, os.path.lexists, True):
            self.rotos_antes.append((self.rel(hoy), linea, referencia))
            self.claves_antes |= {("texto", self.rel(hoy), referencia), ("destino", self.rel(hoy), er.clave(destino))}

    def es_nuevo(self, archivo_de_antes: str, referencia: str, destino: str) -> bool:
        """Un roto es nuevo si en el mismo archivo no había, antes, ni la misma referencia rota ni una rota hacia el mismo sitio
        (el destino se lleva a sus coordenadas de antes del reorden)."""
        origen = er.clave(_atras(destino, self.pendientes))
        return (("texto", archivo_de_antes, referencia) not in self.claves_antes
                and ("destino", archivo_de_antes, origen) not in self.claves_antes)


def _patron_de_cita(cita: str) -> re.Pattern[str]:
    """CITA como palabra entera: sin letra, cifra, `.`, `-`, `_`, `/` ni `\\` pegados, salvo el punto final de una frase."""
    return re.compile(r"(?<![\w.\-/\\])" + re.escape(cita) + r"(?![\w\-/\\]|\.\w)")


def _citas_por_ruta(plan: Plan) -> list[tuple[re.Pattern[str], str, str]]:
    """Cada ruta antigua desde la raíz (archivo o carpeta) con su ruta nueva."""
    resultado = []
    for a, d in plan.pares:
        vieja, nueva = plan.rel(a), plan.rel(d)
        resultado.append((re.compile(r"(?<![\w.\-/\\])" + re.escape(vieja) + r"(?=/|(?![\w\-\\]|\.\w))"), vieja, nueva))
    return resultado


def _citas_por_nombre(plan: Plan, archivos: list[Path]) -> tuple[list[tuple[re.Pattern[str], str, str]], list[str]]:
    """Los cambios de nombre que se pueden reescribir solos y los que se informan para revisar."""
    cuenta: dict[str, int] = {}
    for ruta in archivos:
        cuenta[ruta.name.casefold()] = cuenta.get(ruta.name.casefold(), 0) + 1
    seguras, dudosas = [], []
    for a, d in plan.pares:
        viejo, nuevo = os.path.basename(a), os.path.basename(d)
        if viejo == nuevo or not os.path.isfile(a):
            continue
        if not os.path.splitext(viejo)[1]:
            dudosas.append(f"{viejo} → {nuevo}: el nombre no lleva extensión; sus citas sueltas no se buscan")
        elif cuenta.get(viejo.casefold(), 0) > 1:
            dudosas.append(f"{viejo} → {nuevo}: hay {cuenta[viejo.casefold()]} archivos con ese nombre; sus citas sueltas no se tocan")
        else:
            seguras.append((_patron_de_cita(viejo), viejo, nuevo))
    return seguras, dudosas


def _sustituir_fuera_de_enlaces(texto: str, patron: re.Pattern[str], reemplazo: str, sueltas: bool) -> tuple[str, int]:
    """Reemplaza las citas, pero no dentro del destino de un enlace: los enlaces los corrige solo `reescribir`, que sabe desde
    dónde se resuelven. Una cita por ruta dentro de `](…)` es un enlace relativo a su archivo, no a la raíz."""
    tramos = [(i, f) for i, f, _ in er.referencias(texto, sueltas)]
    contador = 0

    def cambiar(m: re.Match[str]) -> str:
        nonlocal contador
        if any(i <= m.start() < f for i, f in tramos):
            return m.group(0)
        contador += 1
        return reemplazo
    return patron.sub(cambiar, texto), contador


def planear(raiz: Path, tabla: Path) -> Plan:
    raiz = raiz.resolve()
    tabla = (raiz / tabla).resolve() if not tabla.is_absolute() else tabla.resolve()
    if not raiz.is_dir():
        raise ErrorDeUso(f"{raiz} no es una carpeta")
    if not tabla.is_file():
        raise ErrorDeUso(f"no existe la tabla {tabla}")
    plan = Plan(raiz, leer_tabla(tabla))
    plan.pendientes = clasificar(raiz, plan.filas)
    malas = [f for f in plan.filas if f.estado in ("conflicto", "perdida")]
    if malas:
        detalle = "; ".join(f"línea {f.linea} ({f.antes} → {f.despues}): {f.estado}" for f in malas)
        raise ErrorDeUso("hay filas que no se pueden aplicar: " + detalle
                         + ". Conflicto: existen las dos rutas. Perdida: no existe ninguna. Corríjalas antes de seguir")
    plan.pares = pares_compuestos(plan.pendientes)
    archivos = mp.archivos_del_proyecto(raiz)
    por_ruta = _citas_por_ruta(plan)
    por_nombre, plan.para_revisar = _citas_por_nombre(plan, archivos)
    despues_existe = existe_virtual(plan.pendientes)
    clave_tabla = er.clave(str(tabla))
    for ruta in archivos:
        if not mp.es_candidato(ruta):
            continue
        texto = mp.leer_texto(ruta)
        if texto is None:
            plan.no_texto += 1
            continue
        hoy = str(ruta)
        documento = es_documento(ruta)
        if documento:
            plan.anotar_rotos_de_antes(hoy, texto)
        if not plan.pares or er.clave(hoy) == clave_tabla:
            continue
        queda = plan.destino(hoy)
        nuevo, enlaces = er.reescribir(texto, Path(hoy), Path(queda), plan.pares, documento)
        citas: list[tuple[str, str]] = []
        for patron, vieja, nueva in por_ruta:
            if vieja not in nuevo or not patron.search(nuevo):  # la búsqueda simple descarta casi todo y es mucho más rápida
                continue
            if documento:
                nuevo, n = _sustituir_fuera_de_enlaces(nuevo, patron, nueva, documento)
                citas += [(vieja, nueva)] * n
            else:
                plan.para_revisar.append(f"{plan.rel(hoy)}: cita la ruta `{vieja}` (no es un documento; no se toca)")
        for patron, viejo, nuevo_nombre in por_nombre:
            if viejo not in nuevo or not patron.search(nuevo):
                continue
            if documento and not mp.es_historica(raiz, ruta):
                nuevo, n = _sustituir_fuera_de_enlaces(nuevo, patron, nuevo_nombre, documento)
                citas += [(viejo, nuevo_nombre)] * n
            else:
                motivo = "carpeta histórica" if documento else "no es un documento"
                plan.para_revisar.append(f"{plan.rel(hoy)}: cita `{viejo}` por nombre ({motivo}; no se toca)")
        if nuevo != texto:
            plan.textos[hoy] = (texto, nuevo)
            if enlaces:
                plan.enlaces[hoy] = enlaces
            if citas:
                plan.citas[hoy] = citas
        if documento:
            for linea, referencia, destino in _enlaces_rotos(nuevo, queda, despues_existe, True):
                if plan.es_nuevo(plan.rel(hoy), referencia, destino):
                    plan.rotos_nuevos.append((plan.rel(queda), linea, referencia))
    return plan


# --- Aplicar ----------------------------------------------------------------------------------------------------------

def _es_git(raiz: Path) -> bool:
    return (mp.git(raiz, "rev-parse", "--is-inside-work-tree") or "").strip() == "true"


def _mover_uno(raiz: Path, a: str, d: str, con_git: bool) -> None:
    Path(d).parent.mkdir(parents=True, exist_ok=True)
    if con_git and (mp.git(raiz, "ls-files", "-z", "--", a) or "").strip("\0"):
        if mp.git(raiz, "mv", "--", a, d) is not None:
            return
    shutil.move(a, d)


def _quitar_vacias(raiz: Path, carpeta: Path) -> None:
    """Quita las carpetas que el movimiento dejó vacías, subiendo hasta la raíz sin incluirla."""
    while carpeta != raiz and raiz in carpeta.parents and carpeta.is_dir() and not any(carpeta.iterdir()):
        carpeta.rmdir()
        carpeta = carpeta.parent


def huella_de_arbol(raiz: Path) -> str:
    """Huella de las rutas y contenidos del árbol (sin `.git`), para comprobar que algo no escribió."""
    h = hashlib.sha256()
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = sorted(s for s in subcarpetas if s != ".git")
        for nombre in sorted(nombres):
            ruta = Path(carpeta) / nombre
            h.update(ruta.relative_to(raiz).as_posix().encode("utf-8") + b"\0" + ruta.read_bytes() + b"\0")
    return h.hexdigest()


def aplicar(plan: Plan) -> list[tuple[str, int, str]]:
    """Mueve, escribe y devuelve los enlaces rotos nuevos que se ven en el disco ya movido (debería ser ninguno)."""
    raiz, con_git = plan.raiz, _es_git(plan.raiz)
    for a, d in plan.pendientes:
        _mover_uno(raiz, a, d, con_git)
        _quitar_vacias(raiz, Path(a).parent)
    for hoy, (_, nuevo) in plan.textos.items():
        Path(plan.destino(hoy)).write_bytes(nuevo.encode("utf-8"))
    sorpresas = []
    for ruta in mp.archivos_del_proyecto(raiz):
        texto = mp.leer_texto(ruta) if es_documento(ruta) else None
        if texto is None:
            continue
        de_antes = plan.rel(_atras(str(ruta), plan.pendientes))
        for linea, referencia, destino in _enlaces_rotos(texto, str(ruta), os.path.lexists, True):
            if plan.es_nuevo(de_antes, referencia, destino):
                sorpresas.append((plan.rel(ruta), linea, referencia))
    return sorpresas


# --- Informe ----------------------------------------------------------------------------------------------------------

def _lista(titulo: str, lineas: list[str]) -> list[str]:
    if not lineas:
        return []
    salida = [titulo] + [f"  {x}" for x in lineas[:LIMITE]]
    if len(lineas) > LIMITE:
        salida.append(f"  (+{len(lineas) - LIMITE} más)")
    return salida


def informe(plan: Plan, simulacion: bool) -> list[str]:
    por_estado: dict[str, int] = {}
    for f in plan.filas:
        por_estado[f.estado] = por_estado.get(f.estado, 0) + 1
    salida = [("Simulación: no se escribió nada. " if simulacion else "") + f"Proyecto: {plan.raiz}",
              f"Tabla: {len(plan.filas)} filas (" + ", ".join(f"{n} {e}" for e, n in sorted(por_estado.items())) + ")."]
    salida += _lista("Movimientos pendientes, en orden:", [f"{plan.rel(a)} → {plan.rel(d)}" for a, d in plan.pendientes])
    if not plan.pendientes:
        salida.append("Nada que mover: todas las filas están hechas.")
    cambios = []
    for hoy in plan.textos:
        enlaces, citas = plan.enlaces.get(hoy, []), plan.citas.get(hoy, [])
        detalle = ", ".join(x for x in (f"{len(enlaces)} enlaces" if enlaces else "", f"{len(citas)} citas" if citas else "") if x)
        cambios.append(f"{plan.rel(plan.destino(hoy))}: {detalle}")
        cambios += [f"    {v} → {n}" for v, n in (enlaces + citas)[:5]]
    salida += _lista(f"Archivos con referencias corregidas ({len(plan.textos)}):", cambios)
    salida += _lista("Para revisar a mano:", plan.para_revisar)
    if plan.rotos_nuevos:
        salida += _lista(f"ENLACES ROTOS NUEVOS ({len(plan.rotos_nuevos)}): funcionaban y dejarían de funcionar",
                         [f"{r}:{ln}: {ref}" for r, ln, ref in plan.rotos_nuevos])
    else:
        salida.append("Enlaces rotos nuevos: ninguno.")
    if plan.rotos_antes:
        salida.append(f"Enlaces que ya estaban rotos antes (no los causa este reorden y no bloquean): {len(plan.rotos_antes)}; "
                      "se listan con `comprobar --sueltas` (esta cuenta incluye las rutas `./` y `../` escritas como texto; `comprobar` sin `--sueltas` da menos).")
    if plan.no_texto:
        salida.append(f"{plan.no_texto} archivos de texto no se pudieron leer como UTF-8 o pesan más de 5 MB y no se revisaron.")
    return salida


def _cambios_sin_guardar(raiz: Path, tabla: Path | None) -> bool:
    """Hay cambios sin guardar en Git, sin contar la propia tabla de movimientos cuando está sin registrar o sin guardar:
    se escribe antes de simular y va en el segundo commit, con los enlaces corregidos (C-59)."""
    propia = None
    if tabla is not None:
        try:
            propia = (tabla if tabla.is_absolute() else raiz / tabla).resolve().relative_to(raiz).as_posix()
        except ValueError:
            propia = None
    for linea in (mp.git(raiz, "status", "--porcelain") or "").splitlines():
        if not linea.strip():
            continue
        ruta = linea[3:].strip().strip('"')
        if propia is not None and ruta == propia and linea[:2] in ("??", " M"):
            continue
        return True
    return False


def comprobar(raiz: Path, sueltas: bool = False) -> list[tuple[str, int, str]]:
    """Enlaces relativos rotos de los documentos del proyecto. Sin SUELTAS no cuenta las rutas `./` o `../` escritas como
    texto, que en prosa suelen ser ejemplos; `aplicar` sí las cuenta, porque también las corrige."""
    raiz = raiz.resolve()
    rotos = []
    for ruta in mp.archivos_del_proyecto(raiz):
        if es_documento(ruta):
            texto = mp.leer_texto(ruta)
            if texto is not None:
                rotos += [(ruta.relative_to(raiz).as_posix(), ln, ref) for ln, ref, _ in _enlaces_rotos(texto, str(ruta), os.path.lexists, sueltas)]
    return rotos


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    a.add_argument("orden", choices=("simular", "aplicar", "comprobar"))
    a.add_argument("raiz", type=Path)
    a.add_argument("--tabla", type=Path)
    a.add_argument("--forzar", action="store_true")
    a.add_argument("--estricto", action="store_true")
    a.add_argument("--sueltas", action="store_true")
    args = a.parse_args(argumentos)
    try:
        if args.orden == "comprobar":
            rotos = comprobar(args.raiz, args.sueltas)
            print(f"Enlaces relativos rotos en los documentos: {len(rotos)}.")
            for r, ln, ref in rotos:
                print(f"  {r}:{ln}: {ref}")
            return 1 if args.estricto and rotos else 0
        if args.tabla is None:
            raise ErrorDeUso(f"{args.orden} necesita --tabla")
        raiz = args.raiz.resolve()
        if args.orden == "aplicar" and not args.forzar and _es_git(raiz) and _cambios_sin_guardar(raiz, args.tabla):
            raise ErrorDeUso("el proyecto tiene cambios sin guardar en Git; guárdelos antes (o use --forzar)")
        plan = planear(raiz, args.tabla)
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    simulacion = args.orden == "simular" or bool(plan.rotos_nuevos)
    print("\n".join(informe(plan, simulacion)))
    if plan.rotos_nuevos:
        print("No se aplicó: corrija la tabla o los enlaces de la lista y vuelva a simular." if args.orden == "aplicar" else
              "Aplicar se negaría mientras haya enlaces rotos nuevos.")
        return 1
    if args.orden == "simular" or not plan.pendientes:
        return 0
    sorpresas = aplicar(plan)
    print(f"Aplicado: {len(plan.pendientes)} movimientos y {len(plan.textos)} archivos reescritos.")
    if sorpresas:
        print("\n".join(_lista("Tras aplicar aparecieron enlaces rotos que la simulación no previó (revíselos con `git status` y `git diff`):",
                               [f"{r}:{ln}: {ref}" for r, ln, ref in sorpresas])))
        return 1
    print("Comprobado en el disco: ningún enlace roto nuevo.")
    if _es_git(plan.raiz):
        print("Para que Git siga la historia de cada archivo, guarde en dos commits: primero `git commit` (el índice tiene solo los "
              "movimientos), y después `git add -A` y otro commit con los enlaces corregidos. En uno solo, un archivo con muchos "
              "enlaces cambiados puede quedar como borrado y creado, no como movido.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
