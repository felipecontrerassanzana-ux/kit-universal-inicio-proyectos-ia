"""Dice qué pruebas de un proyecto protegen lo que cambió y, si se pide, las corre (RK-144).

Sirve a cualquier proyecto con código y pruebas, sin dependencias externas. El proyecto declara en `pruebas.json`, en su
raíz, qué código protege cada grupo de pruebas; la herramienta compara los archivos cambiados con esa declaración y elige
los grupos que corresponden. Uso, desde la raíz del proyecto:

    python pruebas_por_alcance.py [--raiz CARPETA] [--base REF | --local | --todo] [--correr | --explicar]
    python pruebas_por_alcance.py --guardia [--raiz CARPETA]

Sin --correr imprime los nombres de los grupos que corresponden (uno por línea; nada si no toca ninguno). Con --correr
ejecuta la orden de cada grupo desde la raíz y termina en 1 si alguna falla. --explicar imprime qué corre y por qué.
--base compara con un commit (lo que cambió de REF a HEAD); --local compara el árbol de trabajo, con lo no guardado y lo
nuevo, contra la rama principal del remoto (`origin/HEAD`, o `origin/main` u `origin/master`) o contra --base; --todo corre todo sin mirar qué cambió; usarlo solo si el riesgo o la aceptación exige ese alcance,
no por publicar o entregar.

Cómo se elige:

- Un archivo bajo `codigo` de un grupo hace correr ese grupo y los que dependen de él (`depende_de`), también de forma
  transitiva. Un archivo bajo `pruebas` de un grupo hace correr solo ese grupo.
- Un archivo bajo `sin_pruebas` (documentación, por ejemplo) no corre nada.
- Corre todo si cambia `pruebas.json` o algo de `siempre_todo` (la configuración de las pruebas, las dependencias), si
  cambia un archivo que no es de ningún grupo ni está en `sin_pruebas`, o si Git no puede decir qué cambió: ante la duda
  no se omite nada.

`--guardia` impide que lo declarado envejezca en silencio: en los grupos con código Python, falla si un archivo importa
código de otro grupo sin que `depende_de` lo declare, o si una dependencia declarada ya no se ve en el código. Solo lee
Python; en otros lenguajes `depende_de` es solo declaración y no se comprueba. Una importación que no es una dependencia
se justifica en `referencias_aceptadas` (archivo: por qué).

Formato de `pruebas.json`:

    {
      "grupos": {
        "nucleo": {"codigo": ["src/nucleo/"], "pruebas": ["pruebas/nucleo/"], "orden": ["python", "-m", "unittest", "discover", "-s", "pruebas/nucleo"]},
        "api": {"codigo": ["src/api/"], "pruebas": ["pruebas/api/"], "orden": ["python", "-m", "unittest", "discover", "-s", "pruebas/api"], "depende_de": ["nucleo"]}
      },
      "siempre_todo": ["requirements.txt", "pyproject.toml"],
      "sin_pruebas": ["docs/", "README.md"],
      "referencias_aceptadas": {}
    }

Las rutas son relativas a la raíz y con `/`; una que termina en `/` es una carpeta, y si no, un archivo. En `orden`, un
primer elemento `python` se reemplaza por el intérprete que corre esta herramienta.
"""

from __future__ import annotations

import argparse
import ast
import json
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

ARCHIVO = "pruebas.json"


class ErrorDeUso(Exception):
    """La configuración o la ruta no sirven: se sale con 2."""


# --- La declaración --------------------------------------------------------------------------------------------------

@dataclass
class Grupo:
    nombre: str
    codigo: tuple[str, ...]
    pruebas: tuple[str, ...]
    orden: tuple[str, ...]
    depende_de: tuple[str, ...] = ()


@dataclass
class Config:
    grupos: dict[str, Grupo]
    siempre_todo: tuple[str, ...] = ()
    sin_pruebas: tuple[str, ...] = ()
    referencias_aceptadas: dict[str, str] = field(default_factory=dict)


def _lista(valor: object, donde: str) -> tuple[str, ...]:
    if not isinstance(valor, list) or not all(isinstance(x, str) and x for x in valor):
        raise ErrorDeUso(f"{donde} debe ser una lista de textos no vacíos")
    return tuple(valor)


def leer_config(raiz: Path) -> Config:
    ruta = raiz / ARCHIVO
    if not ruta.is_file():
        raise ErrorDeUso(
            f"no hay {ARCHIVO} en {raiz}: el proyecto aún no declara qué pruebas protegen qué código. "
            "Sin ese archivo la herramienta no corre nada; crea el archivo o corre las pruebas con la orden propia del proyecto"
        )
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8-sig"))
    except OSError as error:
        raise ErrorDeUso(f"no se pudo leer {ruta}: {error}") from error
    except ValueError as error:
        raise ErrorDeUso(f"{ruta} no es JSON válido: {error}") from error
    if not isinstance(datos, dict) or not isinstance(datos.get("grupos"), dict) or not datos["grupos"]:
        raise ErrorDeUso(f"{ARCHIVO} debe traer «grupos» con al menos un grupo")
    grupos: dict[str, Grupo] = {}
    for nombre, g in datos["grupos"].items():
        if not isinstance(g, dict):
            raise ErrorDeUso(f"el grupo «{nombre}» debe ser un objeto")
        grupos[nombre] = Grupo(nombre, _lista(g.get("codigo", []), f"{nombre}.codigo"), _lista(g.get("pruebas", []), f"{nombre}.pruebas"),
                               _lista(g.get("orden", []), f"{nombre}.orden"), _lista(g.get("depende_de", []), f"{nombre}.depende_de"))
        if not grupos[nombre].orden:
            raise ErrorDeUso(f"el grupo «{nombre}» no tiene «orden»: qué se ejecuta")
        if not grupos[nombre].codigo:
            raise ErrorDeUso(f"el grupo «{nombre}» no tiene «codigo»: qué protege")
    for g in grupos.values():
        for d in g.depende_de:
            if d not in grupos:
                raise ErrorDeUso(f"el grupo «{g.nombre}» depende de «{d}», que no existe")
            if d == g.nombre:
                raise ErrorDeUso(f"el grupo «{g.nombre}» depende de sí mismo")
    aceptadas = datos.get("referencias_aceptadas", {})
    if not isinstance(aceptadas, dict):
        raise ErrorDeUso("«referencias_aceptadas» debe ser un objeto archivo: por qué")
    return Config(grupos, _lista(datos.get("siempre_todo", []), "siempre_todo"), _lista(datos.get("sin_pruebas", []), "sin_pruebas"), dict(aceptadas))


def _cubre(prefijo: str, ruta: str) -> bool:
    return ruta.startswith(prefijo) if prefijo.endswith("/") else ruta == prefijo


def _bajo(prefijos: tuple[str, ...], ruta: str) -> bool:
    return any(_cubre(p, ruta) for p in prefijos)


# --- Qué corre -------------------------------------------------------------------------------------------------------

def seleccionar(cfg: Config, cambiados: list[str] | None, todo: str = "") -> tuple[dict[str, list[str]], str]:
    """(grupo -> motivos, motivo de correr todo o ''). Con motivo de todo, todos los grupos corren."""
    if not todo and cambiados is None:
        todo = "Git no dio la diferencia: ante la duda se corre todo"
    for ruta in cambiados or []:
        if todo:
            break
        if ruta == ARCHIVO or _bajo(cfg.siempre_todo, ruta):
            todo = f"cambió la configuración de las pruebas o de las dependencias (`{ruta}`)"
        elif _bajo(cfg.sin_pruebas, ruta):
            continue
        elif not any(_bajo(g.codigo, ruta) or _bajo(g.pruebas, ruta) for g in cfg.grupos.values()):
            todo = f"`{ruta}` no pertenece a ningún grupo ni figura en «sin_pruebas»"
    if todo:
        return {n: [todo] for n in cfg.grupos}, todo
    elegidos: dict[str, list[str]] = {}
    cambio_el_codigo: dict[str, str] = {}  # grupo -> primer motivo
    for ruta in cambiados or []:
        if _bajo(cfg.sin_pruebas, ruta):
            continue
        for g in cfg.grupos.values():
            if _bajo(g.codigo, ruta):
                elegidos.setdefault(g.nombre, []).append(f"cambió `{ruta}`")
                cambio_el_codigo.setdefault(g.nombre, f"cambió `{ruta}`")
            elif _bajo(g.pruebas, ruta):
                elegidos.setdefault(g.nombre, []).append(f"cambió su prueba `{ruta}`")
    crece = True
    while crece:  # los que dependen de un grupo cuyo código cambió, de forma transitiva
        crece = False
        for g in cfg.grupos.values():
            for d in g.depende_de:
                if d in cambio_el_codigo and g.nombre not in cambio_el_codigo:
                    cambio_el_codigo[g.nombre] = f"depende de «{d}», que cambió"
                    elegidos.setdefault(g.nombre, []).append(f"depende de «{d}», cuyo código cambió ({cambio_el_codigo[d]})")
                    crece = True
    return {n: list(dict.fromkeys(m)) for n, m in elegidos.items()}, ""


def explicar(cfg: Config, elegidos: dict[str, list[str]], motivo: str, cambiados: list[str] | None) -> str:
    lineas = []
    if cambiados is not None and not motivo:
        lineas.append(f"Archivos cambiados: {len(cambiados)}.")
    if not elegidos:
        lineas.append("No corre nada: ningún cambio toca el código ni las pruebas de un grupo.")
    elif motivo:
        lineas.append(f"Corre todo: {motivo}.")
        lineas += [f"- {n}" for n in elegidos]
    else:
        lineas += [f"- {n}: " + "; ".join(m) for n, m in elegidos.items()]
    return "\n".join(lineas) + "\n"


# --- Qué cambió ------------------------------------------------------------------------------------------------------

def _git(raiz: Path, *args: str) -> list[str] | None:
    try:
        salida = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return [linea.strip() for linea in salida.decode("utf-8", "replace").splitlines() if linea.strip()]


def rama_principal(raiz: Path) -> str:
    """La rama principal del remoto: `origin/HEAD` si existe; si no, `origin/main` u `origin/master`; si no, `origin/main`."""
    cabeza = _git(raiz, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if cabeza:
        return cabeza[0]
    for candidata in ("origin/main", "origin/master"):
        if _git(raiz, "rev-parse", "--verify", "--quiet", f"refs/remotes/{candidata}"):
            return candidata
    return "origin/main"


def archivos_cambiados(base: str, raiz: Path) -> list[str] | None:
    """Lo que cambió de `base` a HEAD."""
    return _git(raiz, "-c", "core.quotepath=false", "diff", "--name-only", base, "HEAD")


def archivos_cambiados_en_el_equipo(base: str, raiz: Path) -> list[str] | None:
    """Lo que cambió desde que la rama salió de `base`, con lo no guardado y lo nuevo sin seguimiento."""
    desde = _git(raiz, "merge-base", base, "HEAD")
    if not desde:
        return None
    seguidos = _git(raiz, "-c", "core.quotepath=false", "diff", "--name-only", desde[0])
    nuevos = _git(raiz, "-c", "core.quotepath=false", "ls-files", "--others", "--exclude-standard")
    if seguidos is None or nuevos is None:
        return None
    return sorted(set(seguidos) | set(nuevos))


# --- Correr ----------------------------------------------------------------------------------------------------------

def correr(cfg: Config, nombres: list[str], raiz: Path, escribir=print) -> tuple[bool, list[tuple[str, bool, float]]]:
    """Corre la orden de cada grupo desde la raíz; devuelve (todos pasaron, [(grupo, pasó, segundos)])."""
    resultados = []
    for nombre in nombres:
        orden = [sys.executable if i == 0 and p == "python" else p for i, p in enumerate(cfg.grupos[nombre].orden)]
        inicio = time.monotonic()
        try:
            r = subprocess.run(orden, cwd=raiz, capture_output=True)
            salida, codigo = (r.stdout + r.stderr).decode("utf-8", "replace"), r.returncode
        except OSError as error:
            salida, codigo = f"no se pudo ejecutar: {error}", 127
        segundos = time.monotonic() - inicio
        resultados.append((nombre, codigo == 0, segundos))
        escribir(f"{'ok   ' if codigo == 0 else 'FALLA'} {segundos:6.1f} s  {nombre}")
        if codigo != 0:
            escribir("\n".join("      " + linea for linea in salida.rstrip().splitlines()[-40:]))
    return all(p for _, p, _ in resultados), resultados


# --- La guardia ------------------------------------------------------------------------------------------------------

def _nombres_importables(archivos: list[str]) -> dict[str, set[str]]:
    """Nombre de módulo -> archivos .py que lo definen: el nombre del archivo, o el de su carpeta si es `__init__.py`."""
    nombres: dict[str, set[str]] = {}
    for a in archivos:
        if not a.endswith(".py"):
            continue
        partes = a.split("/")
        nombre = partes[-2] if partes[-1] == "__init__.py" and len(partes) > 1 else partes[-1][:-3]
        nombres.setdefault(nombre, set()).add(a)
    return nombres


def _importados(texto: str) -> set[str]:
    modulos: set[str] = set()
    try:
        arbol = ast.parse(texto)
    except SyntaxError:
        return modulos
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Import):
            for n in nodo.names:
                modulos.update(n.name.split("."))
        elif isinstance(nodo, ast.ImportFrom) and not nodo.level and nodo.module:
            modulos.update(nodo.module.split("."))
            modulos.update(n.name for n in nodo.names)
    return modulos


def _archivos_del_proyecto(raiz: Path) -> list[str]:
    return _git(raiz, "-c", "core.quotepath=false", "ls-files") or sorted(
        p.relative_to(raiz).as_posix() for p in raiz.rglob("*.py") if ".git" not in p.parts)


def hay_codigo_python(cfg: Config, raiz: Path, archivos: list[str] | None = None) -> bool:
    """Si algún grupo tiene código Python: sin él la guardia no examina nada."""
    if archivos is None:
        archivos = _archivos_del_proyecto(raiz)
    return any(a.endswith(".py") and _bajo(g.codigo, a) for g in cfg.grupos.values() for a in archivos)


def guardia(cfg: Config, raiz: Path, archivos: list[str] | None = None) -> list[str]:
    """Problemas de lo declarado frente al código Python; vacío si todo coincide."""
    if archivos is None:
        archivos = _archivos_del_proyecto(raiz)
    de_grupo = {n: [a for a in archivos if a.endswith(".py") and _bajo(g.codigo, a)] for n, g in cfg.grupos.items()}
    definidos = _nombres_importables([a for lista in de_grupo.values() for a in lista])
    dueno = {a: n for n, lista in de_grupo.items() for a in lista}
    vistas: dict[str, set[str]] = {n: set() for n in cfg.grupos}
    problemas = []
    for nombre, lista in de_grupo.items():
        for a in lista:
            for modulo in _importados((raiz / a).read_text(encoding="utf-8-sig", errors="replace")):
                otros = {dueno[f] for f in definidos.get(modulo, ()) if dueno[f] != nombre}
                for otro in sorted(otros):
                    vistas[nombre].add(otro)
                    if otro not in cfg.grupos[nombre].depende_de and a not in cfg.referencias_aceptadas:
                        problemas.append(f"`{a}` (grupo «{nombre}») importa `{modulo}`, que es del grupo «{otro}», y no lo declara en `depende_de`; "
                                         "decláralo o justifícalo en `referencias_aceptadas`")
    for nombre, g in cfg.grupos.items():
        if not de_grupo[nombre]:
            continue
        for d in g.depende_de:
            if d not in vistas[nombre] and de_grupo[d]:
                problemas.append(f"el grupo «{nombre}» declara depender de «{d}», pero ningún archivo suyo lo importa: quita la dependencia o, si es "
                                 "de otro tipo (datos, ejecución), déjala y justifícala en `referencias_aceptadas`")
    for a in cfg.referencias_aceptadas:
        if a not in archivos:
            problemas.append(f"`referencias_aceptadas` nombra `{a}`, que no existe")
    return sorted(set(problemas))


# --- Orden -----------------------------------------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--raiz", default=".", help="raíz del proyecto, donde está pruebas.json (por omisión, la carpeta actual)")
    ap.add_argument("--base", default="", help="commit contra el que se compara (lo que cambió de BASE a HEAD; con --local, por omisión la rama principal del remoto: origin/HEAD, o origin/main u origin/master)")
    modo = ap.add_mutually_exclusive_group()
    modo.add_argument("--local", action="store_true", help="comparar el árbol de trabajo, con lo no guardado y lo nuevo")
    modo.add_argument("--todo", action="store_true", help="correr todos los grupos sin mirar qué cambió (requiere justificación del alcance)")
    ap.add_argument("--correr", action="store_true", help="correr los grupos elegidos, no solo listarlos")
    ap.add_argument("--explicar", action="store_true", help="imprimir qué corre y por qué, en vez de la lista de grupos")
    ap.add_argument("--guardia", action="store_true", help="comprobar que `depende_de` coincide con las importaciones del código Python")
    args = ap.parse_args(argv)
    raiz = Path(args.raiz).resolve()

    def escribir(texto: str) -> None:
        sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
        sys.stdout.flush()

    try:
        cfg = leer_config(raiz)
    except ErrorDeUso as error:
        escribir(f"error: {error}")
        return 2
    if args.guardia:
        problemas = guardia(cfg, raiz)
        if problemas:
            escribir("\n".join(problemas))
        elif hay_codigo_python(cfg, raiz):
            escribir("guardia: lo declarado coincide con el código Python")
        else:
            escribir("guardia: nada que comprobar, ningún grupo tiene código Python; `depende_de` queda como declaración sin vigilar")
        return 1 if problemas else 0
    if args.todo:
        cambiados, todo = None, "--todo: se pidió correr todo"
    else:
        todo = ""
        if args.local:
            base = args.base or rama_principal(raiz)
            if not args.base:
                sys.stderr.buffer.write(f"base: se compara con {base} (la rama principal del remoto; --base la cambia)\n".encode("utf-8"))
                sys.stderr.flush()
            cambiados = archivos_cambiados_en_el_equipo(base, raiz)
        else:
            cambiados = archivos_cambiados(args.base, raiz) if args.base else None
    elegidos, motivo = seleccionar(cfg, cambiados, todo)
    if args.explicar and not args.correr:
        escribir(explicar(cfg, elegidos, motivo, cambiados))
        return 0
    if args.correr:
        escribir(explicar(cfg, elegidos, motivo, cambiados))
        bien, resultados = correr(cfg, list(elegidos), raiz, escribir)
        if resultados:
            escribir(f"\n{sum(p for _, p, _ in resultados)} de {len(resultados)} pasaron, en {sum(s for _, _, s in resultados):.1f} s.")
        return 0 if bien else 1
    # Se escribe en binario con "\n": en Windows, print() terminaría la línea en "\r\n" y el "\r" se pegaría al nombre cuando bash lo lee.
    sys.stdout.buffer.write("".join(n + "\n" for n in elegidos).encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
