"""Copia un proyecto real con Git a una carpeta de prueba, con fidelidad, y deja la copia lista para borrarse.

Es una herramienta del mantenimiento (DK-037): las pruebas de los comandos se hacen en copias hechas fuera del
proyecto original, nunca en el original. Uso, desde la raíz del repositorio del kit:

    python -I Mantenimiento/Banco_de_pruebas/copiar_proyecto.py copiar ORIGEN DESTINO [--excluir RUTA ...] [--sin-git]
    python -I Mantenimiento/Banco_de_pruebas/copiar_proyecto.py limpiar DESTINO

copiar   clona ORIGEN en DESTINO (rutas largas de Windows, sin enlaces duros y sin remoto, para que un `git push`
         no llegue al original) y reproduce lo que el clon no trae: los cambios del índice y del árbol de trabajo,
         los archivos sin versionar que `.gitignore` no cubre y los borrados, con la fecha de modificación de cada
         archivo (de ella sale la antigüedad que informa `sesion.py retomar`). Quita de la copia las carpetas y los
         archivos con nombre de credenciales, más lo que diga `--excluir`. Respalda `~/.kit-universal/`, porque
         los comandos pueden escribir ahí. Compara el estado de Git de la copia con el del original y dice si
         coincide. Junto a DESTINO deja `DESTINO.copia.json` (de dónde viene y dónde está el respaldo).
limpiar  deshace lo que la copia tocó fuera de ella: restaura `~/.kit-universal/` desde el respaldo, borra los
         registros de las sesiones de Claude Code abiertas en la copia, la copia y sus archivos auxiliares. Solo
         actúa sobre una carpeta que `copiar` creó (la reconoce por `DESTINO.copia.json`).

--sin-git copia a propósito un proyecto que no tiene Git (por ejemplo, para observar `/kit-recibir` en uno que llega sin
         repositorio): copia simple de los archivos con su fecha, sin crear un repositorio en la copia, y compara las listas de
         archivos y tamaños. Sin esta opción, un origen sin Git se rechaza.

DESTINO debe no existir o estar vacío, y quedar fuera del original y de este repositorio. Sale con 0 si todo
salió bien y con 2 si no pudo o si la copia no coincide con el original.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from datetime import datetime
from pathlib import Path

RAIZ_DEL_KIT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ_DEL_KIT / "04_Recursos_Reutilizables" / "Codigo" / "Verificador_de_proyecto"))

import verificar_proyecto  # noqa: E402  (la misma definición de «nombre de credenciales» que usa el verificador)

HOME_DEL_KIT = Path.home() / ".kit-universal"
REGISTROS_DE_CLAUDE = Path.home() / ".claude" / "projects"
SEPARADOR_NUL = chr(0)


class ErrorDeUso(Exception):
    pass


def larga(ruta: Path) -> str:
    """Ruta absoluta con el prefijo que Windows pide para pasar de 260 caracteres."""
    absoluta = os.path.abspath(ruta)
    if os.name == "nt" and not absoluta.startswith("\\\\?\\"):
        absoluta = "\\\\?\\" + absoluta
    return absoluta


def git(carpeta: Path, *args: str, entrada: bytes | None = None, comprobar: bool = True) -> bytes:
    resultado = subprocess.run(["git", "-C", str(carpeta), "-c", "core.longpaths=true", *args],
                               input=entrada, capture_output=True)
    if comprobar and resultado.returncode != 0:
        raise ErrorDeUso(f"git {' '.join(args[:3])} falló: {resultado.stderr.decode('utf-8', 'replace').strip()[:300]}")
    return resultado.stdout


def rutas(salida: bytes) -> list[str]:
    return [r for r in salida.decode("utf-8", "replace").split(SEPARADOR_NUL) if r]


def borrar_arbol(ruta: Path) -> None:
    """Borra una carpeta aunque tenga archivos de solo lectura (los de `.git`) o rutas largas."""
    def quitar_solo_lectura(funcion, camino, *_):
        os.chmod(camino, stat.S_IWRITE)
        funcion(camino)
    if os.path.lexists(larga(ruta)):
        shutil.rmtree(larga(ruta), onexc=quitar_solo_lectura)


def auxiliar(destino: Path, sufijo: str) -> Path:
    return destino.parent / (destino.name + sufijo)


def clave_de_registros(destino: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(destino)).lower()


def es_repositorio(carpeta: Path) -> bool:
    return git(carpeta, "rev-parse", "--is-inside-work-tree", comprobar=False).strip() == b"true"


def comprobar_ubicaciones(origen: Path, destino: Path, sin_git: bool = False) -> None:
    if not origen.is_dir():
        raise ErrorDeUso(f"{origen} no es una carpeta")
    if sin_git:
        # Una copia sin Git es a propósito, para observar cómo un comando recibe un proyecto que viene sin repositorio.
        if es_repositorio(origen):
            raise ErrorDeUso(f"{origen} está dentro de un repositorio Git: copia sin --sin-git")
    else:
        if not es_repositorio(origen):
            raise ErrorDeUso(f"{origen} no es un repositorio Git (para copiar a propósito un proyecto sin Git, usa --sin-git)")
        if Path(git(origen, "rev-parse", "--show-toplevel").decode().strip()).resolve() != origen.resolve():
            raise ErrorDeUso(f"{origen} no es la raíz del repositorio: copia la raíz del proyecto")
        if not git(origen, "rev-parse", "--verify", "-q", "HEAD", comprobar=False).strip():
            raise ErrorDeUso(f"{origen} no tiene commits")
    for protegido, nombre in ((origen, "el original"), (RAIZ_DEL_KIT, "el repositorio del kit")):
        if destino.resolve() == protegido.resolve() or protegido.resolve() in destino.resolve().parents:
            raise ErrorDeUso(f"el destino queda dentro de {nombre}: una copia de prueba va fuera de él")
    if destino.exists() and any(destino.iterdir()):
        raise ErrorDeUso(f"{destino} ya existe y no está vacío")


def clonar(origen: Path, destino: Path) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    resultado = subprocess.run(["git", "-c", "core.longpaths=true", "clone", "--quiet", "--no-hardlinks", str(origen), str(destino)],
                               capture_output=True)
    if resultado.returncode != 0:
        raise ErrorDeUso(f"el clon falló: {resultado.stderr.decode('utf-8', 'replace').strip()[:300]}")
    git(destino, "config", "core.longpaths", "true")
    # Sin remoto: un `git push` desde la copia no puede llegar al original ni a GitHub.
    for remoto in git(destino, "remote").decode().split():
        git(destino, "remote", "remove", remoto)


def copiar_archivo(origen: Path, destino: Path) -> None:
    os.makedirs(larga(destino.parent), exist_ok=True)
    if os.path.lexists(larga(destino)):
        os.chmod(larga(destino), stat.S_IWRITE)
    shutil.copy2(larga(origen), larga(destino))  # copy2 conserva la fecha de modificación


def copiar_sin_git(origen: Path, destino: Path) -> int:
    """Copia simple, archivo por archivo y con su fecha, de un proyecto que no tiene Git; devuelve cuántos archivos."""
    n = 0
    raiz = Path(larga(origen))
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas.sort()
        relativa = Path(carpeta).relative_to(raiz)
        os.makedirs(larga(destino / relativa), exist_ok=True)
        for nombre in sorted(nombres):
            copiar_archivo(Path(carpeta) / nombre, destino / relativa / nombre)
            n += 1
    return n


def archivos_con_tamano(carpeta: Path, quitados: list[str]) -> set[tuple[str, int]]:
    """(ruta relativa, tamaño) de cada archivo, sin lo que se quitó a propósito."""
    resultado = set()
    raiz = Path(larga(carpeta))
    for actual, _, nombres in os.walk(raiz):
        for nombre in nombres:
            ruta = (Path(actual) / nombre).relative_to(raiz).as_posix()
            if not any(ruta == q or ruta.startswith(q.rstrip("/") + "/") for q in quitados):
                resultado.add((ruta, os.path.getsize(Path(actual) / nombre)))
    return resultado


def reproducir_cambios(origen: Path, destino: Path) -> dict[str, int]:
    """Lo que el clon no trae: índice, árbol de trabajo, archivos sin versionar y borrados."""
    cuenta = {"indice": 0, "modificados": 0, "sin_versionar": 0, "borrados": 0}
    preparado = git(origen, "diff", "--cached", "--binary")
    if preparado.strip():
        git(destino, "apply", "--cached", "--binary", "-", entrada=preparado)
        cuenta["indice"] = len(rutas(git(origen, "diff", "--cached", "--name-only", "-z")))
    cambiados = set(rutas(git(origen, "diff", "--name-only", "-z", "HEAD")))
    nuevos = set(rutas(git(origen, "ls-files", "--others", "--exclude-standard", "-z")))
    for ruta in sorted(cambiados | nuevos):
        fuente = origen / ruta
        if os.path.lexists(larga(fuente)):
            copiar_archivo(fuente, destino / ruta)
            cuenta["sin_versionar" if ruta in nuevos else "modificados"] += 1
        else:
            if os.path.lexists(larga(destino / ruta)):
                os.chmod(larga(destino / ruta), stat.S_IWRITE)
                os.remove(larga(destino / ruta))
            cuenta["borrados"] += 1
    return cuenta


def quitar_sensibles(destino: Path, extra: list[str]) -> list[str]:
    """Quita de la copia lo que lleva nombre de credenciales y lo que pidió la persona; devuelve lo quitado."""
    quitados = []
    raiz = Path(larga(destino))  # con el prefijo de rutas largas, también al recorrer
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if d != ".git")
        for d in list(subcarpetas):
            if verificar_proyecto.es_nombre_de_credenciales(d, True):
                subcarpetas.remove(d)
                borrar_arbol(Path(carpeta) / d)
                quitados.append((Path(carpeta) / d).relative_to(raiz).as_posix())
        for nombre in nombres:
            if verificar_proyecto.es_nombre_de_credenciales(nombre, False):
                os.chmod(Path(carpeta) / nombre, stat.S_IWRITE)
                os.remove(Path(carpeta) / nombre)
                quitados.append((Path(carpeta) / nombre).relative_to(raiz).as_posix())
    for ruta in extra:
        objetivo = destino / ruta
        if os.path.isdir(larga(objetivo)):
            borrar_arbol(objetivo)
            quitados.append(ruta)
        elif os.path.lexists(larga(objetivo)):
            os.chmod(larga(objetivo), stat.S_IWRITE)
            os.remove(larga(objetivo))
            quitados.append(ruta)
    return sorted(set(quitados))


def estado(carpeta: Path) -> set[str]:
    return {e.decode("utf-8", "replace") for e in git(carpeta, "status", "--porcelain=v1", "-z", "--untracked-files=all").split(b"\x00") if e}


def diferencias(origen: Path, destino: Path, quitados: list[str]) -> list[str]:
    """Líneas de `git status` que difieren, sin contar lo que se quitó a propósito."""
    def propio(linea: str) -> bool:
        ruta = linea[3:]
        return any(ruta == q or ruta.startswith(q.rstrip("/") + "/") for q in quitados)
    a = {l for l in estado(origen) if not propio(l)}
    b = {l for l in estado(destino) if not propio(l)}
    return [f"solo en el original: {l}" for l in sorted(a - b)] + [f"solo en la copia: {l}" for l in sorted(b - a)]


def resumen_de_quitados(quitados: list[str], maximo: int = 5) -> str:
    if not quitados:
        return "nada"
    return ", ".join(quitados[:maximo]) + (f" (+{len(quitados) - maximo} más; la lista completa está en la marca)" if len(quitados) > maximo else "")


def respaldar(home: Path, respaldo: Path) -> bool:
    """Copia `~/.kit-universal/` al respaldo; devuelve si existía."""
    if not home.is_dir():
        return False
    shutil.copytree(home, respaldo)
    return True


def restaurar(home: Path, respaldo: Path, existia: bool) -> None:
    if home.exists():
        shutil.rmtree(home)
    if existia and respaldo.is_dir():
        shutil.copytree(respaldo, home)


def copiar(origen: Path, destino: Path, excluir: list[str], home: Path = HOME_DEL_KIT, sin_git: bool = False) -> list[str]:
    origen, destino = origen.resolve(), destino.resolve()
    comprobar_ubicaciones(origen, destino, sin_git)
    respaldo = auxiliar(destino, ".respaldo-kit-universal")
    existia = respaldar(home, respaldo)
    if sin_git:
        archivos = copiar_sin_git(origen, destino)
    else:
        clonar(origen, destino)
        cuenta = reproducir_cambios(origen, destino)
    quitados = quitar_sensibles(destino, excluir)
    marca = {"origen": str(origen), "destino": str(destino), "fecha": datetime.now().isoformat(timespec="seconds"),
             "home": str(home), "respaldo": str(respaldo), "home_existia": existia, "quitados": quitados, "sin_git": sin_git}
    auxiliar(destino, ".copia.json").write_text(json.dumps(marca, ensure_ascii=False, indent=2), encoding="utf-8")
    if sin_git:
        del_origen, de_la_copia = archivos_con_tamano(origen, quitados), archivos_con_tamano(destino, quitados)
        dif = [f"solo en el original: {r} ({t} bytes)" for r, t in sorted(del_origen - de_la_copia)] \
            + [f"solo en la copia: {r} ({t} bytes)" for r, t in sorted(de_la_copia - del_origen)]
        reproducido = f"copia simple de {archivos} archivos, con su fecha de modificación (el proyecto no tiene Git y la copia tampoco)"
        remoto = "remoto: ninguno (no hay Git)"
    else:
        dif = diferencias(origen, destino, quitados)
        reproducido = (f"{cuenta['indice']} del índice, {cuenta['modificados']} modificados, "
                       f"{cuenta['sin_versionar']} sin versionar, {cuenta['borrados']} borrados")
        remoto = "remoto: ninguno (un git push no llega al original)"
    salida = [f"COPIA: {'FIEL' if not dif else 'CON_DIFERENCIAS'}",
              f"origen: {origen}", f"destino: {destino}",
              f"reproducido: {reproducido}",
              f"quitado por nombre de credenciales o por --excluir: {resumen_de_quitados(quitados)}",
              remoto,
              f"respaldo de ~/.kit-universal: {respaldo if existia else 'no existía; limpiar lo borrará si el comando lo crea'}"]
    salida += [f"diferencia: {d}" for d in dif[:20]] + ([f"(+{len(dif) - 20} más)"] if len(dif) > 20 else [])
    return salida


def limpiar(destino: Path, registros: Path = REGISTROS_DE_CLAUDE) -> list[str]:
    destino = destino.resolve()
    archivo = auxiliar(destino, ".copia.json")
    if not archivo.is_file():
        raise ErrorDeUso(f"{destino} no tiene {archivo.name}: solo se limpia una carpeta que `copiar` creó")
    marca = json.loads(archivo.read_text(encoding="utf-8"))
    if Path(marca["destino"]).resolve() != destino:
        raise ErrorDeUso(f"{archivo.name} es de otra carpeta ({marca['destino']})")
    salida = []
    restaurar(Path(marca["home"]), Path(marca["respaldo"]), marca["home_existia"])
    salida.append("restaurado ~/.kit-universal desde el respaldo" if marca["home_existia"] else "~/.kit-universal no existía antes: quitado")
    clave = clave_de_registros(destino)
    sesiones = [c for c in registros.glob("*") if c.is_dir() and c.name.lower() == clave] if registros.is_dir() else []
    for carpeta in sesiones:
        shutil.rmtree(carpeta)
    salida.append(f"borrados los registros de sesión de la copia: {len(sesiones)} carpeta(s)")
    borrar_arbol(destino)
    borrar_arbol(Path(marca["respaldo"]))
    archivo.unlink()
    for extra in destino.parent.glob(destino.name + ".informe-prueba*"):
        extra.unlink()
    salida.append("borrada la copia, el respaldo y los archivos auxiliares")
    return salida


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ordenes = analizador.add_subparsers(dest="orden", required=True)
    c = ordenes.add_parser("copiar", help="copia un proyecto con Git")
    c.add_argument("origen", type=Path)
    c.add_argument("destino", type=Path)
    c.add_argument("--excluir", nargs="*", default=[], metavar="RUTA", help="rutas de la copia que se quitan además de las de credenciales")
    c.add_argument("--sin-git", action="store_true", help="copia a propósito un proyecto que no tiene Git (para observar cómo un comando lo recibe)")
    c.add_argument("--home", type=Path, default=HOME_DEL_KIT, help=argparse.SUPPRESS)
    li = ordenes.add_parser("limpiar", help="deshace la copia y lo que tocó fuera de ella")
    li.add_argument("destino", type=Path)
    li.add_argument("--registros", type=Path, default=REGISTROS_DE_CLAUDE, help=argparse.SUPPRESS)
    args = analizador.parse_args(argv)
    try:
        if args.orden == "copiar":
            lineas = copiar(args.origen, args.destino, args.excluir, args.home, args.sin_git)
            print("\n".join(lineas))
            return 0 if lineas[0] == "COPIA: FIEL" else 2
        print("\n".join(limpiar(args.destino, args.registros)))
        return 0
    except ErrorDeUso as error:
        print(f"No se pudo: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
