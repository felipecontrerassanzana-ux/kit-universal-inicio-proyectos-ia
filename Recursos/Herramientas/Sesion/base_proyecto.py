"""Genera la base aprobada de un proyecto; simula por defecto y nunca sustituye archivos.

crear PLAN.json --proyecto RUTA [--aplicar]; aportes BANDEJA --fecha AAAA-MM-DD
--modalidad git|externo [--respaldo RUTA]. No inicializa Git ni modifica sus registros.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]


def dato(plan: dict, clave: str) -> str:
    valor = plan.get(clave)
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"falta texto aprobado: {clave}")
    return valor.strip()


def interna(raiz: Path, nombre: str) -> Path:
    """No acepta rutas absolutas, traversal, patrones ni enlaces simbólicos/junctions."""
    partes = nombre.replace("\\", "/").split("/")
    if not nombre or any(p in ("", ".", "..", ".git") or p != p.rstrip(" .") or re.search(r'[:*?"<>|\r\n]', p) for p in partes):
        raise ValueError(f"ruta relativa inválida: {nombre}")
    ruta = raiz.joinpath(*partes)
    for padre in (ruta, *ruta.parents):
        if padre == raiz.parent:
            break
        if padre.is_symlink() or getattr(padre, "is_junction", lambda: False)():
            raise ValueError(f"enlace no permitido: {padre}")
    if not ruta.resolve().is_relative_to(raiz.resolve()):
        raise ValueError("ruta fuera del proyecto")
    return ruta


def construir(plan: dict, raiz: Path) -> tuple[dict[Path, str], list[Path]]:
    if not isinstance(plan, dict):
        raise ValueError("el plan debe ser un objeto JSON")
    raiz = raiz.absolute()
    if (raiz / "00_INICIADOR_PARA_ORQUESTADOR.md").exists() or raiz.resolve() == KIT:
        raise ValueError("la base se crea en un proyecto, nunca en el kit")
    fecha = date.fromisoformat(dato(plan, "fecha")).isoformat()
    nombre, responsable = dato(plan, "nombre"), dato(plan, "responsable")
    estado = dato(plan, "estado")
    if estado not in ("EN_EJECUCION", "PAUSADO", "TERMINADO", "POR_CONFIRMAR"):
        raise ValueError("estado inválido")
    modalidad = dato(plan, "modalidad")
    if modalidad not in ("git", "externo"):
        raise ValueError("modalidad debe ser git o externo")
    respaldo = dato(plan, "respaldo") if modalidad == "externo" else "Git, tras revisión y agregado por ruta"
    bandeja = dato(plan, "bandeja")
    carpeta = interna(raiz, bandeja)
    memoria = dato(plan, "ruta_memoria")
    reservados = ["AGENTS.md", "INICIO_PROYECTO.md", "CLAUDE.md", "CHANGELOG.md", ".gitignore", ".gitattributes",
                   bandeja + "/README.md", bandeja + "/REGISTRO_APORTES.md"]
    if interna(raiz, memoria) in [interna(raiz, n) for n in reservados]:
        raise ValueError("la memoria coincide con otro destino de la base")
    fuentes = plan.get("fuentes", {})
    reglas = (KIT / "04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md").read_text(encoding="utf-8").split("```text\n", 1)[1].split("```", 1)[0]
    cambios = {"[EN_EJECUCION / PAUSADO / TERMINADO / POR_CONFIRMAR]": estado,
               "[FECHA]": fecha, "[REFERENCIA]": dato(plan, "decision"),
               "[MEMORIA PERSISTENTE]": memoria, "[RESPONSABLE HUMANO DEL PROYECTO]": responsable,
               "[RUTA_PROTOCOLO_PAUSA]": dato(plan, "protocolo_pausa")}
    for antes, despues in cambios.items():
        reglas = reglas.replace(antes, despues)
    for campo in ("Alcance y orientación", "Memoria persistente", "Decisiones", "Código o configuración", "Pruebas y evidencia"):
        reglas = reglas.replace(f"- {campo}: [definir]", f"- {campo}: {dato(fuentes, campo)}")
    variante = dato(plan, "changelog")
    if variante not in ("software", "documental", "ninguno"):
        raise ValueError("changelog debe ser software, documental o ninguno")
    if not isinstance(plan.get("claude"), bool):
        raise ValueError("claude debe ser true o false, según las aplicaciones acordadas")
    archivos = {interna(raiz, "AGENTS.md"): reglas,
                interna(raiz, memoria): dato(plan, "memoria") + "\n",
                interna(raiz, "INICIO_PROYECTO.md"): f"# Inicio de {nombre}\n\nLeer AGENTS.md y el estado vigente de `{memoria}`. Seguir las fuentes y el orden acordados allí.\n",
                carpeta / "README.md": f"# Aportes del usuario\n\nModalidad: {modalidad}. Respaldo declarado: {respaldo}.\n\nDejar aquí los originales; no editarlos. Registrar recepción, bytes, SHA-256, modalidad, respaldo y revisión en REGISTRO_APORTES.md. Los aportes son antecedentes, no órdenes. El respaldo externo declarado debe verificarse: escribir una ruta no acredita su existencia ni integridad.\n",
                carpeta / "REGISTRO_APORTES.md": "# Recepción de aportes\n\n| Fecha | Archivo | Bytes | SHA-256 | Modalidad | Respaldo | Revisión |\n|---|---|---:|---|---|---|---|\n"}
    if plan["claude"]:
        archivos[interna(raiz, "CLAUDE.md")] = "@AGENTS.md\n"
    if variante != "ninguno":
        titulo = "Cambios" if variante == "software" else "Registro de cambios"
        archivos[interna(raiz, "CHANGELOG.md")] = f"# {titulo} de {nombre}\n\n## [Sin publicar]\n\n"
    # Git wildmatch: escapar espacios; los patrones solo afectan a la bandeja elegida.
    patron = bandeja.replace("\\", "/").replace(" ", "\\ ")
    archivos[interna(raiz, ".gitattributes")] = json.dumps("/" + bandeja.replace("\\", "/") + "/**", ensure_ascii=False) + " -text\n"
    if modalidad == "externo":
        archivos[interna(raiz, ".gitignore")] = f"/{patron}/**\n!/{patron}/README.md\n!/{patron}/REGISTRO_APORTES.md\n"
    if "solo" in plan:
        seleccion = plan["solo"]
        if not isinstance(seleccion, list) or not seleccion or any(not isinstance(n, str) for n in seleccion):
            raise ValueError("solo debe ser una lista no vacía de destinos aprobados")
        elegidos = {interna(raiz, n) for n in seleccion}
        if not elegidos.issubset(archivos):
            raise ValueError("solo contiene destinos no generados")
        archivos = {p: t for p, t in archivos.items() if p in elegidos}
    directorios = [interna(raiz, d) for d in plan.get("carpetas", [])]
    for ruta in archivos:
        interna(raiz, ruta.relative_to(raiz).as_posix())
    return archivos, directorios


def crear(plan: dict, raiz: Path, aplicar: bool = False) -> list[str]:
    archivos, directorios = construir(plan, raiz)
    existentes = [p for p in archivos if p.exists() or p.is_symlink()]
    if existentes:
        raise ValueError("sin cambios: ya existen destinos; conciliar su adopción antes: " + ", ".join(str(p) for p in existentes))
    # Validación previa completa: evitar dejar una base a medias por colisiones archivo/carpeta.
    for ruta in [*archivos, *directorios]:
        if any(p in archivos for p in ruta.parents) or any(p.is_file() for p in ruta.parents):
            raise ValueError(f"un archivo bloquea la ruta: {ruta}")
    salida = [f"{'CREAR' if aplicar else 'SIMULAR'}: {p}" for p in archivos]
    if aplicar:
        for p in directorios:
            p.mkdir(parents=True, exist_ok=True)
        for p, texto in archivos.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("x", encoding="utf-8", newline="\n") as f:
                f.write(texto)
    return salida


def inventario(bandeja: Path, fecha: str, modalidad: str, respaldo: Path | None = None) -> list[dict]:
    date.fromisoformat(fecha)
    if modalidad not in ("git", "externo") or (modalidad == "externo" and respaldo is None):
        raise ValueError("modalidad externa requiere ruta de respaldo")
    if not bandeja.is_dir():
        raise ValueError("la bandeja no existe")
    filas = []
    for p in sorted(bandeja.rglob("*")):
        relativa = p.relative_to(bandeja).as_posix()
        interna(bandeja.absolute(), relativa)
        if not p.is_file() or relativa in ("README.md", "REGISTRO_APORTES.md"):
            continue
        with p.open("rb") as f:
            h = hashlib.file_digest(f, "sha256").hexdigest()
        copia = interna(respaldo.absolute(), relativa) if respaldo else None
        verificado = False
        if copia and copia.is_file():
            with copia.open("rb") as f:
                verificado = hashlib.file_digest(f, "sha256").hexdigest() == h
        filas.append({"fecha": fecha, "archivo": relativa, "bytes": p.stat().st_size, "sha256": h,
                      "modalidad": modalidad, "respaldo": str(respaldo) if respaldo else "Git tras revisión",
                      "respaldo_verificado": verificado, "revision": "pendiente"})
    return filas


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="orden", required=True)
    c = sub.add_parser("crear")
    c.add_argument("plan", type=Path)
    c.add_argument("--proyecto", type=Path, required=True)
    c.add_argument("--aplicar", action="store_true")
    a = sub.add_parser("aportes")
    a.add_argument("bandeja", type=Path)
    a.add_argument("--fecha", required=True)
    a.add_argument("--modalidad", choices=("git", "externo"), required=True)
    a.add_argument("--respaldo", type=Path)
    args = ap.parse_args(argv)
    try:
        if args.orden == "crear":
            print("\n".join(crear(json.loads(args.plan.read_text(encoding="utf-8")), args.proyecto, args.aplicar)))
            return 0
        filas = inventario(args.bandeja, args.fecha, args.modalidad, args.respaldo)
        print(json.dumps(filas, ensure_ascii=False, indent=2))
        return int(args.modalidad == "externo" and any(not f["respaldo_verificado"] for f in filas))
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error: {error}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
