"""Gramática acotada de lecturas literales. No ejecuta comandos ni expande variables."""
from __future__ import annotations

import re
import shlex
from dataclasses import dataclass
from pathlib import Path

import leer_seccion as ls


@dataclass
class Plan:
    archivo: Path
    desde: int = 1
    hasta: int = 10 ** 9
    seccion: bool = False
    raw: bool = False


def fichas(orden: str) -> list[str]:
    if any(c in orden for c in ("$", "`", "\x00")):
        raise ValueError("variables, sustituciones o escapes no soportados")
    lexer = shlex.shlex(orden, posix=True, punctuation_chars="|;&\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.escape = ""
    lexer.commenters = ""
    salida = list(lexer)
    if any(any(c in f for c in (";", "&", "\n")) for f in salida):
        raise ValueError("una lectura por ejecución; sin secuencias ni cambios de directorio")
    return salida


def ruta(valor: str, directorio: Path) -> Path:
    if any(c in valor for c in "*?[]"):
        raise ValueError("rutas con patrones no soportadas")
    valor = re.sub(r"^/([a-zA-Z])/", r"\1:/", valor)
    p = Path(valor)
    return (p if p.is_absolute() else directorio / p).resolve()


def plan(orden: str, directorio: Path) -> Plan:
    tokens = fichas(orden)
    if not tokens or tokens.count("|") > 1:
        raise ValueError("lectura literal no reconocida")
    k = tokens.index("|") if "|" in tokens else len(tokens)
    base, filtro = tokens[:k], tokens[k + 1:]
    programa = base[0].lower()
    if programa == "sed" and len(base) == 4 and base[1] == "-n" and not filtro:
        m = re.fullmatch(r"(\d+),(\d+)p", base[2])
        if m and 0 < int(m[1]) <= int(m[2]):
            return Plan(ruta(base[3], directorio), int(m[1]), int(m[2]))
        raise ValueError("rango sed no reconocido")
    if programa in ("python", "python.exe", "python3") and not filtro:
        args = base[1:]
        if args[:1] == ["-I"]:
            args = args[1:]
        if len(args) == 3 and ruta(args[0], directorio) == Path(ls.__file__).resolve():
            p = ruta(args[1], directorio)
            lineas = p.read_text(encoding="utf-8-sig").split("\n")
            lista = ls.encabezados(lineas)
            k = ls.buscar(lista, args[2])
            return Plan(p, lista[k][0] + 1, ls.fin_de(lineas, lista, k), True)
        raise ValueError("Python solo acredita leer_seccion.py del kit con una sección literal")
    raw, limite, cola = False, None, None
    archivos = []
    i = 1
    while i < len(base):
        t = base[i]
        opcion = t.lower()
        if opcion == "-raw" and programa == "get-content":
            raw = True
        elif opcion in ("-path", "-literalpath") and programa == "get-content":
            i += 1
            if i >= len(base):
                raise ValueError("falta ruta")
            archivos.append(base[i])
        elif opcion in ("-totalcount", "-first", "-head", "-tail", "-n"):
            i += 1
            if i >= len(base) or not base[i].isdigit():
                raise ValueError("rango no literal")
            numero = int(base[i])
            if numero <= 0:
                raise ValueError("rango vacío")
            if opcion == "-tail" or programa == "tail":
                cola = numero
            else:
                limite = numero
        elif opcion == "-encoding" and programa == "get-content":
            i += 1
            if i >= len(base) or base[i].lower() not in ("utf8", "utf8bom", "utf8nobom"):
                raise ValueError("codificación no soportada")
        elif t.startswith("-"):
            raise ValueError("opción no soportada")
        else:
            archivos.append(t)
        i += 1
    if programa not in ("get-content", "cat", "type", "head", "tail") or len(archivos) != 1:
        raise ValueError("lectura literal no reconocida")
    if raw and (filtro or limite or cola):
        raise ValueError("Raw combinado con recorte no acredita líneas")
    if limite and cola:
        raise ValueError("rangos incompatibles")
    p = ruta(archivos[0], directorio)
    if not p.is_file():
        raise ValueError("el archivo leído ya no existe")
    total = max(1, len(p.read_text(encoding="utf-8-sig").splitlines()))
    if programa == "head" and limite is None:
        limite = 10
    if programa == "tail" and cola is None:
        cola = 10
    desde, hasta = (max(1, total - cola + 1), total) if cola else (1, min(total, limite) if limite else total)
    if filtro:
        if filtro[0].lower() not in ("select-object", "head", "tail"):
            raise ValueError("filtro no soportado")
        skip, first = 0, None
        if filtro[0].lower() in ("head", "tail"):
            if len(filtro) != 3 or filtro[1] != "-n" or not filtro[2].isdigit():
                raise ValueError("filtro no literal")
            n = int(filtro[2])
            if filtro[0].lower() == "tail":
                desde = max(desde, hasta - n + 1)
            else:
                first = n
        else:
            vistos = set()
            for j in range(1, len(filtro), 2):
                if j + 1 >= len(filtro) or not filtro[j + 1].isdigit():
                    raise ValueError("filtro no literal")
                op = filtro[j].lower()
                if op not in ("-skip", "-first") or op in vistos:
                    raise ValueError("filtro no soportado")
                vistos.add(op)
                if op == "-skip":
                    skip = int(filtro[j + 1])
                else:
                    first = int(filtro[j + 1])
        desde += skip
        if first is not None:
            hasta = min(hasta, desde + first - 1)
    return Plan(p, desde, hasta, raw=raw)


def contenido_entregado(lectura: Plan, output: str) -> bool:
    """Contrasta el rango con los bytes vigentes decodificados, salvo saltos de línea."""
    texto = lectura.archivo.read_text(encoding="utf-8-sig")
    if lectura.raw:
        entregado = output.replace("\r\n", "\n")
        return entregado in (texto, texto + "\n")
    esperado = texto.splitlines()[lectura.desde - 1:lectura.hasta]
    # Get-Content puede añadir un salto al final, pero no puede perder líneas vacías.
    recibido = output.replace("\r\n", "\n").splitlines()
    if lectura.seccion:
        if not recibido or not recibido[0].startswith(f"<!-- {lectura.archivo.name}: 1 sección(es) de "):
            return False
        recibido = recibido[1:]
        while esperado and not esperado[-1].strip():
            esperado.pop()
    return recibido == esperado and (lectura.hasta >= lectura.desde or not texto)
