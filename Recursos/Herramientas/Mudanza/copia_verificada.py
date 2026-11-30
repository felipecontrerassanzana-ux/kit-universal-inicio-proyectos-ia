"""Copia un árbol de carpetas y prueba, archivo por archivo, que la copia es idéntica; y borra un árbol con cuidado.

Lo usa `mover_carpeta.py`. La verificación no depende de quien copió: recorre los dos lados por su cuenta y compara, de cada
elemento, el tipo, el tamaño, la fecha de modificación, los atributos y el SHA-256 del contenido. Un enlace o una unión se
compara por su destino y no se sigue, para no duplicar lo que está fuera del árbol. Cualquier diferencia, o cualquier elemento
que no se pueda leer, cuenta como fallo: aquí no hay «casi igual».

Lo que no se copia ni se compara: los permisos de acceso (ACL), los flujos de datos alternativos, la fecha de creación y los
propietarios. Se dice así en la documentación de la herramienta.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import subprocess
import time
from pathlib import Path
from typing import Callable, Iterator

TROZO = 1024 * 1024
ES_WINDOWS = os.name == "nt"
ATRIBUTO_SOLO_LECTURA = 0x1
ATRIBUTO_OCULTO = 0x2
ATRIBUTO_SISTEMA = 0x4
ATRIBUTO_REPARSE = 0x400
TAG_UNION = 0xA0000003
MASCARA_ATRIBUTOS = ATRIBUTO_SOLO_LECTURA | ATRIBUTO_OCULTO | ATRIBUTO_SISTEMA
CODIGO_ROBOCOPY_FALLO = 8  # robocopy sale con una máscara: de 8 en adelante hubo errores


class ErrorDeCopia(Exception):
    pass


def larga(ruta: Path | str) -> str:
    """Ruta absoluta con el prefijo que Windows pide para pasar de 260 caracteres."""
    absoluta = os.path.abspath(str(ruta))
    if ES_WINDOWS and not absoluta.startswith("\\\\?\\"):
        absoluta = "\\\\?\\UNC\\" + absoluta[2:] if absoluta.startswith("\\\\") else "\\\\?\\" + absoluta
    return absoluta


def es_enlace(st: os.stat_result) -> bool:
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st, "st_file_attributes", 0) & ATRIBUTO_REPARSE)


def atributos(st: os.stat_result) -> int:
    if ES_WINDOWS:
        return getattr(st, "st_file_attributes", 0) & MASCARA_ATRIBUTOS
    return 0 if st.st_mode & stat.S_IWUSR else ATRIBUTO_SOLO_LECTURA


def hash_de(ruta: str) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for trozo in iter(lambda: f.read(TROZO), b""):
            h.update(trozo)
    return h.hexdigest()


def recorrer(raiz: str) -> Iterator[tuple[str, str, os.stat_result | None, OSError | None]]:
    """(ruta relativa con «/», ruta real, stat sin seguir enlaces, error) de todo lo que hay bajo `raiz`, sin seguir enlaces."""
    pila = [("", raiz)]
    while pila:
        rel, ruta = pila.pop()
        try:
            with os.scandir(ruta) as it:
                entradas = sorted(it, key=lambda e: e.name)
        except OSError as error:
            yield rel, ruta, None, error
            continue
        for e in entradas:
            relativa = f"{rel}/{e.name}" if rel else e.name
            try:
                st = e.stat(follow_symlinks=False)
            except OSError as error:
                yield relativa, e.path, None, error
                continue
            yield relativa, e.path, st, None
            if stat.S_ISDIR(st.st_mode) and not es_enlace(st):
                pila.append((relativa, e.path))


def entrada_de(ruta_relativa: str, ruta: str, st: os.stat_result | None, error: OSError | None, con_hash: bool = True) -> dict:
    if st is None:
        return {"ruta": ruta_relativa, "tipo": "ilegible", "error": str(error)}
    if es_enlace(st):
        try:
            destino = os.readlink(ruta)
        except OSError as e:
            destino = f"?{e}"
        return {"ruta": ruta_relativa, "tipo": "enlace", "destino": destino, "union": getattr(st, "st_reparse_tag", 0) == TAG_UNION}
    if stat.S_ISDIR(st.st_mode):
        return {"ruta": ruta_relativa, "tipo": "carpeta", "mtime_ns": st.st_mtime_ns, "atributos": atributos(st)}
    entrada = {"ruta": ruta_relativa, "tipo": "archivo", "tam": st.st_size, "mtime_ns": st.st_mtime_ns, "atributos": atributos(st)}
    if con_hash:
        try:
            entrada["sha256"] = hash_de(ruta)
        except OSError as e:
            return {"ruta": ruta_relativa, "tipo": "ilegible", "error": str(e)}
    return entrada


def manifiesto(elemento: Path, prefijo: str, salida: Path | None = None, progreso: Callable[[str], None] | None = None,
               con_hash: bool = True) -> dict[str, dict]:
    """Todo lo que hay en `elemento` (él mismo y, si es una carpeta, su contenido), con la ruta relativa que empieza por `prefijo`."""
    resultado: dict[str, dict] = {}
    archivo = open(salida, "w", encoding="utf-8", newline="\n") if salida else None
    contados, ultimo_aviso = 0, time.monotonic()
    try:
        raiz = larga(elemento)
        st = os.lstat(raiz)
        propia = entrada_de(prefijo, raiz, st, None, con_hash)
        resultado[prefijo] = propia
        if archivo:
            archivo.write(json.dumps(propia, ensure_ascii=False) + "\n")
        if stat.S_ISDIR(st.st_mode) and not es_enlace(st):
            for relativa, ruta, st_hijo, error in recorrer(raiz):
                entrada = entrada_de(f"{prefijo}/{relativa}", ruta, st_hijo, error, con_hash)
                resultado[entrada["ruta"]] = entrada
                if archivo:
                    archivo.write(json.dumps(entrada, ensure_ascii=False) + "\n")
                contados += 1
                if progreso and time.monotonic() - ultimo_aviso > 20:
                    progreso(f"    … {contados} elementos recorridos en {prefijo}")
                    ultimo_aviso = time.monotonic()
    finally:
        if archivo:
            archivo.close()
    return resultado


def comparar(origen: dict[str, dict], destino: dict[str, dict], reescritos: dict[str, str] | None = None) -> list[dict]:
    """Las diferencias entre dos manifiestos. `reescritos` dice, de los archivos que se reescribieron a propósito, el hash que deben tener."""
    reescritos = reescritos or {}
    diferencias = []
    for ruta, eo in origen.items():
        ed = destino.get(ruta)
        if eo["tipo"] == "ilegible" or (ed and ed["tipo"] == "ilegible"):
            diferencias.append({"ruta": ruta, "motivo": "no se pudo leer", "origen": eo.get("error"), "copia": (ed or {}).get("error")})
        elif ed is None:
            diferencias.append({"ruta": ruta, "motivo": "falta en la copia"})
        elif eo["tipo"] != ed["tipo"]:
            diferencias.append({"ruta": ruta, "motivo": "no es del mismo tipo", "origen": eo["tipo"], "copia": ed["tipo"]})
        elif eo["tipo"] == "archivo":
            if ruta in reescritos:
                if ed.get("sha256") != reescritos[ruta]:
                    diferencias.append({"ruta": ruta, "motivo": "lo reescrito no tiene el contenido esperado"})
                continue
            for campo, motivo in (("tam", "difiere el tamaño"), ("sha256", "difiere el contenido (SHA-256)"),
                                  ("mtime_ns", "difiere la fecha de modificación"), ("atributos", "difieren los atributos")):
                if eo.get(campo) != ed.get(campo):
                    diferencias.append({"ruta": ruta, "motivo": motivo, "origen": eo.get(campo), "copia": ed.get(campo)})
        elif eo["tipo"] == "enlace":
            if eo.get("destino") != ed.get("destino") or eo.get("union") != ed.get("union"):
                diferencias.append({"ruta": ruta, "motivo": "el enlace no apunta a lo mismo", "origen": eo.get("destino"), "copia": ed.get("destino")})
        elif eo.get("atributos") != ed.get("atributos"):
            diferencias.append({"ruta": ruta, "motivo": "difieren los atributos de la carpeta", "origen": eo.get("atributos"), "copia": ed.get("atributos")})
    for ruta in destino:
        if ruta not in origen:
            diferencias.append({"ruta": ruta, "motivo": "sobra en la copia"})
    return diferencias


def _copiar_atributos_windows(origen: str, destino: str) -> None:
    import ctypes
    kernel = ctypes.windll.kernel32
    kernel.GetFileAttributesW.restype = ctypes.c_uint32
    valor = kernel.GetFileAttributesW(origen)
    if valor != 0xFFFFFFFF:
        kernel.SetFileAttributesW(destino, valor & (MASCARA_ATRIBUTOS | 0x20))


def copiar_elemento(origen: Path, destino: Path, registro: Path | None = None) -> str:
    """Copia un archivo o una carpeta entera. Devuelve una línea que dice cómo. Falla con ErrorDeCopia."""
    if not origen.is_dir() or es_enlace(os.lstat(larga(origen))):
        os.makedirs(larga(destino.parent), exist_ok=True)
        if es_enlace(os.lstat(larga(origen))):
            raise ErrorDeCopia(f"{origen} es un enlace: no se copia como si fuera un archivo")
        shutil.copy2(larga(origen), larga(destino))
        if ES_WINDOWS:
            _copiar_atributos_windows(larga(origen), larga(destino))
        return "archivo copiado"
    if ES_WINDOWS and shutil.which("robocopy"):
        # /E: todo, también las carpetas vacías. /COPY:DAT /DCOPY:DAT: datos, atributos y fechas de archivos y carpetas.
        # /SL /SJ: los enlaces simbólicos y las uniones se copian como enlaces, sin seguirlos. /R /W: reintentos cortos.
        orden = ["robocopy", str(origen), str(destino), "/E", "/COPY:DAT", "/DCOPY:DAT", "/SL", "/SJ", "/R:2", "/W:1", "/NP"]
        if registro:
            orden.append(f"/UNILOG:{registro}")
        resultado = subprocess.run(orden, capture_output=True)
        if resultado.returncode >= CODIGO_ROBOCOPY_FALLO:
            raise ErrorDeCopia(f"robocopy terminó con el código {resultado.returncode} copiando {origen}")
        return f"robocopy, código {resultado.returncode}"
    try:
        shutil.copytree(larga(origen), larga(destino), symlinks=True, copy_function=shutil.copy2)
    except (OSError, shutil.Error) as error:
        raise ErrorDeCopia(f"no se pudo copiar {origen}: {error}") from error
    return "copytree"


def _quitar_escritura_prohibida(ruta: str, es_carpeta: bool = False) -> None:
    """Permite borrar algo de solo lectura. Una carpeta conserva el permiso de entrar (en macOS y Linux, 0600 se lo quitaría)."""
    try:
        os.chmod(ruta, stat.S_IRWXU if es_carpeta else stat.S_IWRITE | stat.S_IREAD)
    except OSError:
        pass


def borrar_arbol(raiz: Path, fallos: list[str] | None = None) -> int:
    """Borra un árbol sin seguir enlaces (un enlace se quita, no se entra en él) y con archivos de solo lectura. Devuelve cuántos elementos borró."""
    fallos = fallos if fallos is not None else []
    base = larga(raiz)
    borrados = 0

    def borrar(ruta: str) -> None:
        nonlocal borrados
        try:
            st = os.lstat(ruta)
        except OSError as error:
            fallos.append(f"{ruta}: {error}")
            return
        if es_enlace(st):
            try:
                os.unlink(ruta) if not stat.S_ISDIR(st.st_mode) else os.rmdir(ruta)
                borrados += 1
            except OSError:
                try:
                    os.rmdir(ruta)
                    borrados += 1
                except OSError as error:
                    fallos.append(f"{ruta}: {error}")
        elif stat.S_ISDIR(st.st_mode):
            try:
                with os.scandir(ruta) as it:
                    hijos = [e.path for e in it]
            except OSError as error:
                fallos.append(f"{ruta}: {error}")
                return
            for hijo in hijos:
                borrar(hijo)
            try:
                _quitar_escritura_prohibida(ruta, es_carpeta=True)
                os.rmdir(ruta)
                borrados += 1
            except OSError as error:
                fallos.append(f"{ruta}: {error}")
        else:
            try:
                _quitar_escritura_prohibida(ruta)
                os.unlink(ruta)
                borrados += 1
            except OSError as error:
                fallos.append(f"{ruta}: {error}")

    borrar(base)
    return borrados


def tamano_y_cuenta(elementos: list[Path]) -> tuple[int, int, int]:
    """(archivos, carpetas, bytes) sin leer el contenido; los enlaces no se siguen."""
    archivos = carpetas = total = 0
    for elemento in elementos:
        raiz = larga(elemento)
        st = os.lstat(raiz)
        if stat.S_ISDIR(st.st_mode) and not es_enlace(st):
            carpetas += 1
            for _, _, hijo, _ in recorrer(raiz):
                if hijo is None or es_enlace(hijo):
                    continue
                if stat.S_ISDIR(hijo.st_mode):
                    carpetas += 1
                else:
                    archivos += 1
                    total += hijo.st_size
        elif not es_enlace(st):
            archivos += 1
            total += st.st_size
    return archivos, carpetas, total
