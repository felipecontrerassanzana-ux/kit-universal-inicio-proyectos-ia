"""Migración interna por plan persistido. Solo biblioteca estándar; no decide nombres ni publica.

planificar genera un inventario Git con huellas y contenido final. aplicar consume ese mismo
plan, guarda una transacción fuera del árbol y deja renombres staged y contenido unstaged.
recuperar restaura una transacción interrumpida; nunca usa reset --hard ni limpia archivos ajenos.
"""
from __future__ import annotations

import argparse
import ast
import base64
import hashlib
import json
import os
import posixpath
import re
import stat
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit


def git(raiz: Path, *args: str) -> bytes:
    r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=False)
    if r.returncode:
        raise ValueError(r.stderr.decode("utf-8", errors="replace").strip())
    return r.stdout


def huella(datos: bytes) -> str:
    return hashlib.sha256(datos).hexdigest()


def serializar(objeto: dict) -> bytes:
    return json.dumps(objeto, ensure_ascii=False, sort_keys=True, indent=2).encode("utf-8")


def atomico(ruta: Path, datos: bytes) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_name(ruta.name + ".nuevo")
    with temporal.open("xb") as f:
        f.write(datos)
        f.flush()
        os.fsync(f.fileno())
    try:
        os.replace(temporal, ruta)
    finally:
        temporal.unlink(missing_ok=True)


def relativa(valor: str) -> str:
    p = PurePosixPath(valor)
    if not valor or "\\" in valor or ":" in valor or p.is_absolute() or any(x in ("..", ".git") for x in p.parts):
        raise ValueError(f"Ruta no relativa segura: {valor}")
    if p.as_posix() != valor or valor == ".":
        raise ValueError(f"Ruta no normalizada: {valor}")
    return valor


def dentro(raiz: Path, nombre: str) -> Path:
    p = raiz / relativa(nombre)
    p.resolve().relative_to(raiz)
    for q in (p, *p.parents):
        if q == raiz:
            break
        if q.is_symlink() or (hasattr(q, "is_junction") and q.is_junction()):
            raise ValueError(f"Enlace o junction no admitido: {q}")
    return p


def externo(raiz: Path, ruta: Path) -> Path:
    ruta = ruta.resolve()
    if ruta == raiz or raiz in ruta.parents:
        raise ValueError("El reporte/transacción debe quedar fuera del repositorio")
    return ruta


def inventario(raiz: Path) -> list[dict]:
    if git(raiz, "rev-parse", "--show-toplevel").decode().strip().replace("\\", "/").casefold() != raiz.as_posix().casefold():
        raise ValueError("La raíz debe ser la raíz real del repositorio")
    if git(raiz, "status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Hay cambios versionados o staged; confirme o guarde antes de planificar/aplicar")
    salida = []
    for registro in git(raiz, "ls-files", "--stage", "-z").split(b"\0"):
        if not registro:
            continue
        meta, nombre = registro.decode("utf-8").split("\t", 1)
        modo, _blob, etapa = meta.split()
        if etapa != "0" or modo not in ("100644", "100755"):
            raise ValueError(f"Índice no regular o sin fusionar: {nombre}")
        ruta = dentro(raiz, nombre)
        salida.append({"ruta": nombre, "sha256": huella(ruta.read_bytes()), "modo": modo})
    return salida


def mapa_validado(mapa: dict) -> list[dict]:
    reglas = mapa["movimientos"]
    origenes, destinos = set(), set()
    for r in reglas:
        a, b = relativa(r["origen"]), relativa(r["destino"])
        if a.casefold() in origenes or b.casefold() in destinos:
            raise ValueError("Origen o destino duplicado")
        origenes.add(a.casefold())
        destinos.add(b.casefold())
        if a.casefold() == b.casefold():
            raise ValueError("Renombre solo de mayúsculas requiere un plan separado")
    return sorted(reglas, key=lambda r: len(r["origen"]), reverse=True)


def traducir(nombre: str, reglas: list[dict]) -> str:
    for r in reglas:
        a = r["origen"]
        if nombre == a or nombre.startswith(a + "/"):
            return r["destino"] + nombre[len(a):]
    return nombre


def prefijo(nombre: str, lista: list[str]) -> bool:
    return any(nombre == x or nombre.startswith(x.rstrip("/") + "/") for x in lista)


def enlace(url: str, origen: str, destino: str, reglas: list[dict]) -> str:
    if not url or url.startswith(("#", "/")) or urlsplit(url).scheme:
        return url
    m = re.match(r"([^?#]*)(.*)", url)
    ruta, cola = m.groups()
    objetivo = posixpath.normpath(posixpath.join(posixpath.dirname(origen), unquote(ruta)))
    nuevo = traducir(objetivo, reglas)
    if nuevo == objetivo and origen == destino:
        return url
    resultado = posixpath.relpath(nuevo, posixpath.dirname(destino) or ".")
    if "%" in ruta:
        resultado = quote(resultado, safe="/._-~")
    return resultado + cola


def enlaces_linea(texto: str, origen: str, destino: str, reglas: list[dict]) -> str:
    # Los destinos Markdown se reconocen equilibrando paréntesis; los títulos se conservan.
    posiciones, i = [], 0
    while True:
        inicio = texto.find("](", i)
        if inicio < 0:
            break
        a = inicio + 2
        if a < len(texto) and texto[a] == "<":
            b = texto.find(">", a + 1)
            if b < 0:
                break
            posiciones.append((a + 1, b)); i = b + 1
        else:
            b, nivel = a, 0
            while b < len(texto):
                c = texto[b]
                if c == "(" and (b == 0 or texto[b-1] != "\\"):
                    nivel += 1
                if c == ")":
                    if nivel == 0:
                        break
                    nivel -= 1
                if c.isspace() and nivel == 0:
                    break
                b += 1
            posiciones.append((a, b)); i = max(b, a + 1)
    for a, b in reversed(posiciones):
        texto = texto[:a] + enlace(texto[a:b], origen, destino, reglas) + texto[b:]
    referencia = re.match(r"(\s*\[[^\]]+\]:\s*)(<[^>]*>|\S+)", texto)
    if referencia:
        valor = referencia[2]; angulos = valor.startswith("<")
        nuevo = enlace(valor[1:-1] if angulos else valor, origen, destino, reglas)
        texto = texto[:referencia.start(2)] + (f"<{nuevo}>" if angulos else nuevo) + texto[referencia.end(2):]
    def html(m):
        atributo, comilla, valor = m.groups()
        if atributo.lower().startswith("srcset"):
            valor = re.sub(r"(^|,)(\s*)(\S+)", lambda n: n[1]+n[2]+enlace(n[3], origen, destino, reglas), valor)
        else:
            valor = enlace(valor, origen, destino, reglas)
        return atributo + comilla + valor + comilla
    return re.sub(r'''((?:href|src|srcset)\s*=\s*)(["'])(.*?)\2''', html, texto, flags=re.I)


def enlaces_historicos(texto: str, origen: str, destino: str, reglas: list[dict]) -> str:
    salida, cerca = [], None
    for linea in texto.splitlines(keepends=True):
        marca = re.match(r"^\s{0,3}(`{3,}|~{3,})", linea)
        if marca:
            if cerca is None:
                cerca = marca[1]
            elif marca[1][0] == cerca[0] and len(marca[1]) >= len(cerca):
                cerca = None
            salida.append(linea); continue
        if cerca:
            salida.append(linea); continue
        partes = re.split(r"(`+[^`]*`+)", linea)
        salida.append("".join(p if p.startswith("`") else enlaces_linea(p, origen, destino, reglas) for p in partes))
    return "".join(salida)


def contenido(datos: bytes, origen: str, destino: str, reglas: list[dict], mapa: dict) -> bytes:
    if prefijo(origen, mapa.get("congelados", []) + mapa.get("solo_lectura", [])):
        return datos
    try:
        texto = datos.decode("utf-8")
    except UnicodeError:
        return datos
    if "\0" in texto:
        return datos
    if prefijo(origen, mapa.get("solo_enlaces_historicos", [])):
        return enlaces_historicos(texto, origen, destino, reglas).encode("utf-8")
    protegidos = {}
    for item in mapa.get("literales_compatibles", []):
        if item["ruta"] == origen:
            literal = item["literal"]
            if not item.get("motivo") or literal not in texto:
                raise ValueError(f"Literal de compatibilidad sin motivo o ausente: {origen}")
            token = "__MIGRACION_LITERAL_" + huella(literal.encode()) + "__"
            if token in texto:
                raise ValueError("Colisión con marcador de compatibilidad")
            texto = texto.replace(literal, token)
            protegidos[token] = literal
    # Sustitución única de literales; las rutas relativas documentales se recalculan primero.
    if origen.lower().endswith((".md", ".html", ".rst", ".txt")):
        texto = enlaces_historicos(texto, origen, destino, reglas)
    pares = {}
    for r in reglas + mapa.get("reemplazos_literales_extra", []):
        for separador in ("/", "\\", "\\\\"):
            pares.setdefault(r["origen"].replace("/", separador), r["destino"].replace("/", separador))
    if pares:
        patron = "|".join(re.escape(x) for x in sorted(pares, key=len, reverse=True))
        texto = re.sub(patron, lambda m: pares[m[0]], texto)
    for ajuste in mapa.get("ajustes_por_archivo", []):
        if ajuste["ruta"] == origen:
            if not ajuste.get("motivo") or texto.count(ajuste["antes"]) != ajuste["veces"]:
                raise ValueError(f"Ajuste no coincide con el archivo esperado: {origen}: {ajuste['antes']}")
            texto = texto.replace(ajuste["antes"], ajuste["despues"])
    for token, literal in protegidos.items():
        texto = texto.replace(token, literal)
    if origen.endswith(".py"):
        ast.parse(texto.lstrip("\ufeff"), filename=destino)
    return texto.encode("utf-8")


def planificar(raiz: Path, mapa: dict) -> dict:
    raiz = raiz.resolve(); reglas = mapa_validado(mapa); archivos = inventario(raiz)
    conocidos = {f["ruta"] for f in archivos}
    for r in reglas:
        if not prefijo(r["origen"], list(conocidos)) and not any(prefijo(f, [r["origen"]]) for f in conocidos):
            raise ValueError(f"Origen sin archivos Git: {r['origen']}")
    destinos = [traducir(f["ruta"], reglas) for f in archivos]
    if len({x.casefold() for x in destinos}) != len(destinos):
        raise ValueError("Colisión de destinos en el inventario")
    for f, dest in zip(archivos, destinos):
        objetivo = dentro(raiz, dest)
        if dest != f["ruta"] and objetivo.exists():
            raise ValueError(f"Destino ocupado: {dest}")
    restos = []
    for flags in (("--others", "--exclude-standard"), ("--others", "--ignored", "--exclude-standard")):
        for p in git(raiz, "ls-files", "-z", *flags).decode("utf-8").split("\0"):
            if p and traducir(p, reglas) != p:
                restos.append(p)
    cambios, avisos = [], []
    for f, dest in zip(archivos, destinos):
        datos = dentro(raiz, f["ruta"]).read_bytes()
        nuevos = contenido(datos, f["ruta"], dest, reglas, mapa)
        if not prefijo(f["ruta"], mapa.get("solo_enlaces_historicos", []) + mapa.get("congelados", []) + mapa.get("solo_lectura", [])):
            revisar = nuevos.decode("utf-8", errors="replace")
            for item in mapa.get("literales_compatibles", []):
                if item["ruta"] == f["ruta"]:
                    revisar = revisar.replace(item["literal"], "_LITERAL_COMPATIBLE_")
            segmentos = mapa.get("segmentos_dinamicos_a_vigilar", []) + mapa.get("subcadenas_dinamicas_a_vigilar", [])
            for numero, linea in enumerate(revisar.splitlines(), 1):
                for segmento in segmentos:
                    izquierda = r"(?<![\w.])" if segmento[:1].isalnum() else ""
                    derecha = r"(?!\w)" if segmento[-1:].isalnum() else ""
                    if re.search(izquierda + re.escape(segmento) + derecha, linea):
                        avisos.append({"ruta": dest, "linea": numero, "segmento": segmento})
        if dest != f["ruta"] or nuevos != datos:
            cambios.append({**f, "destino": dest, "datos": base64.b64encode(nuevos).decode("ascii"), "nuevo_sha256": huella(nuevos)})
    plan = {"formato": 1, "raiz": str(raiz), "head": git(raiz, "rev-parse", "HEAD").decode().strip(),
            "inventario": archivos, "mapa": mapa, "cambios": cambios, "restos": sorted(set(restos)), "avisos": avisos}
    plan["firma"] = huella(serializar(plan))
    return plan


def validar_plan(plan: dict) -> Path:
    copia = dict(plan); firma = copia.pop("firma")
    if huella(serializar(copia)) != firma or plan["formato"] != 1:
        raise ValueError("Plan alterado o incompatible")
    raiz = Path(plan["raiz"]).resolve()
    if plan["restos"]:
        raise ValueError("Hay restos ignorados/no seguidos bajo carpetas movidas; resolverlos explícitamente")
    if plan["avisos"]:
        raise ValueError("Hay segmentos dinámicos pendientes; ajustar el mapa antes de aplicar")
    if planificar(raiz, plan["mapa"]) != plan:
        raise ValueError("El árbol, HEAD, inventario o contenido cambió desde el plan")
    return raiz


def recuperar(transaccion: Path) -> None:
    archivo = transaccion / "transaccion.json"
    t = json.loads(archivo.read_text(encoding="utf-8")); raiz = Path(t["raiz"]).resolve()
    if t["fase"] == "recuperada":
        return
    if t["fase"] == "completa":
        raise ValueError("Transacción completa: no se revierte trabajo posterior automáticamente")
    if git(raiz, "rev-parse", "HEAD").decode().strip() != t["head"]:
        raise ValueError("HEAD cambió tras la interrupción; no se restaura el índice")
    # Validar todos los archivos antes de recuperar uno: un conflicto no causa recuperación parcial.
    for f in t["archivos"]:
        a, b = dentro(raiz, f["ruta"]), dentro(raiz, f["destino"])
        actual = b if a != b and b.exists() else a
        if (a != b and a.exists() and b.exists()) or not actual.is_file():
            raise ValueError("Recuperación en conflicto: falta archivo o existen ambas rutas")
        if huella(actual.read_bytes()) not in (f["sha256"], f["nuevo_sha256"]):
            raise ValueError("Recuperación detenida: archivo cambiado por otro proceso")
        for ruta in {a, b}:
            pendiente = ruta.with_name(ruta.name + ".nuevo")
            if pendiente.exists():
                if huella(pendiente.read_bytes()) not in (f["sha256"], f["nuevo_sha256"]):
                    raise ValueError("Temporal de escritura en conflicto; no se elimina")
                pendiente.unlink()
    for f in reversed(t["archivos"]):
        a, b = dentro(raiz, f["ruta"]), dentro(raiz, f["destino"])
        if a != b and b.exists():
            if a.exists():
                raise ValueError("Recuperación en conflicto: existen origen y destino")
            a.parent.mkdir(parents=True, exist_ok=True); os.replace(b, a)
        if not a.exists():
            raise ValueError("Recuperación en conflicto: falta el archivo")
        if huella(a.read_bytes()) not in (f["sha256"], f["nuevo_sha256"]):
            raise ValueError("Recuperación detenida: archivo cambiado por otro proceso")
        atomico(a, base64.b64decode(f["original"])); os.chmod(a, f["permisos"])
    indice = Path(t["indice_ruta"])
    esperado = Path(git(raiz, "rev-parse", "--git-path", "index").decode().strip())
    esperado = esperado if esperado.is_absolute() else raiz / esperado
    if indice.resolve() != esperado.resolve():
        raise ValueError("Índice ajeno en la transacción")
    atomico(indice, base64.b64decode(t["indice"]))
    for nombre in sorted(t["directorios"], key=len, reverse=True):
        try:
            dentro(raiz, nombre).rmdir()
        except OSError:
            pass  # solo directorios vacíos creados por esta transacción
    t["fase"] = "recuperada"; atomico(archivo, serializar(t))


def aplicar(plan: dict, transaccion: Path, evento=lambda _paso: None) -> None:
    raiz = validar_plan(plan); transaccion = externo(raiz, transaccion)
    if transaccion.exists():
        raise ValueError("La transacción ya existe; recuperar o elegir otra carpeta")
    indice = Path(git(raiz, "rev-parse", "--git-path", "index").decode().strip())
    indice = indice if indice.is_absolute() else raiz / indice
    archivos, dirs = [], set()
    for f in plan["cambios"]:
        ruta = dentro(raiz, f["ruta"])
        for nombre in (f["ruta"], f["destino"]):
            p = dentro(raiz, nombre)
            if p.with_name(p.name + ".nuevo").exists():
                raise ValueError("Ya existe un temporal de escritura; no se modifica")
        archivos.append({**f, "original": base64.b64encode(ruta.read_bytes()).decode("ascii"), "permisos": stat.S_IMODE(ruta.stat().st_mode)})
        p = dentro(raiz, f["destino"]).parent
        while p != raiz and not p.exists():
            dirs.add(p.relative_to(raiz).as_posix()); p = p.parent
    t = {"raiz": str(raiz), "head": plan["head"], "fase": "aplicando", "archivos": archivos, "directorios": sorted(dirs),
         "indice_ruta": str(indice), "indice": base64.b64encode(indice.read_bytes()).decode("ascii")}
    transaccion.mkdir(exist_ok=False, parents=True)
    atomico(transaccion / "transaccion.json", serializar(t))
    try:
        for f in archivos:
            if f["ruta"] != f["destino"]:
                dentro(raiz, f["destino"]).parent.mkdir(parents=True, exist_ok=True)
                git(raiz, "mv", "--", f["ruta"], f["destino"])
                evento("movimiento")
        for f in archivos:
            evento("antes_escritura")
            destino = dentro(raiz, f["destino"])
            atomico(destino, base64.b64decode(f["datos"]))
            os.chmod(destino, f["permisos"])
            evento("escritura")
        t["fase"] = "completa"; atomico(transaccion / "transaccion.json", serializar(t))
    except Exception:
        recuperar(transaccion)
        raise


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="orden", required=True)
    a = sub.add_parser("planificar"); a.add_argument("mapa", type=Path); a.add_argument("--raiz", type=Path, required=True); a.add_argument("--salida", type=Path, required=True)
    a = sub.add_parser("aplicar"); a.add_argument("plan", type=Path); a.add_argument("--transaccion", type=Path, required=True)
    a = sub.add_parser("recuperar"); a.add_argument("transaccion", type=Path)
    args = p.parse_args(argv)
    try:
        if args.orden == "planificar":
            plan = planificar(args.raiz, json.loads(args.mapa.read_text(encoding="utf-8")))
            atomico(externo(args.raiz.resolve(), args.salida), serializar(plan))
            print(f"Plan: {len(plan['cambios'])} archivos; restos: {len(plan['restos'])}; segmentos pendientes: {len(plan['avisos'])}")
        elif args.orden == "aplicar":
            aplicar(json.loads(args.plan.read_text(encoding="utf-8")), args.transaccion)
            print("Aplicada; renombres en índice y contenido actualizado sin agregar. No crea commits.")
        else:
            recuperar(args.transaccion); print("Transacción recuperada.")
        return 0
    except (ValueError, OSError, KeyError, SyntaxError) as e:
        print(f"ERROR: {e}"); return 2


if __name__ == "__main__":
    raise SystemExit(main())
