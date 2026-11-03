"""Verifica, sin IA y solo en lectura, que un proyecto cumple lo mecánico del kit.

Uso:

    python verificar_proyecto.py [RUTA_DEL_PROYECTO] [--estricto]

Comprobaciones (cada hallazgo es ERROR o AVISO):
  reglas     AGENTS.md existe, lleva la línea de estado al comienzo y pesa menos
             de 32 KiB (el tope con que Codex lo lee); CLAUDE.md, si existe,
             importa AGENTS.md
  marcadores las reglas no dejan sin resolver el marcador de la ruta del kit
  memoria    existe MEMORIA_PERSISTENTE.md y su estado vigente cabe en unos 4 KB
  registros  ningún registro histórico (historia, decisiones, changelog,
             bitácora) pasa de unos 60 KB sin dividirse (regla 8 del ahorro de
             contexto)
  secretos   no hay claves, tokens ni contraseñas escritas en archivos de texto;
             el hallazgo dice archivo y línea, nunca el valor
  enlaces    los enlaces relativos de los .md apuntan a archivos que existen
             (no comprueba anclas)

Sale con 0 si no hay ERROR, con 1 si hay alguno (con --estricto, también si hay
AVISO) y con 2 si la ruta no es una carpeta. No escribe nada.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

TOPE_AGENTS = 32 * 1024  # bytes que Codex lee de las reglas del proyecto
TOPE_ESTADO = 4 * 1024  # «unos 4 KB», componente 04
TOPE_REGISTRO = 60 * 1024  # «unos 60 KB», regla 8 de AHORRO_DE_CONTEXTO.md
TOPE_ESCANEO = 1024 * 1024  # no se leen archivos de texto de más de 1 MB
LINEAS_DE_ESTADO = 10  # la línea de estado va «al comienzo»

EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".mypy_cache", ".pytest_cache"}
SUFIJOS_DE_TEXTO = {".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".env", ".csv"}
# Carpetas que guardan cortes congelados o copias: sus enlaces apuntan a donde estaban los archivos
# y se rompen por diseño, así que no se tratan como errores. Se reconocen por el nombre.
CARPETA_HISTORICA = re.compile(r"(?i)hist[oó]ric|historial|archiv|congelad|obsolet|_old\b|^old$|preconsolid")
NOMBRES_DE_REGISTRO = ("HISTORIA", "DECISIONES", "CHANGELOG", "BITACORA", "BITÁCORA")

LINEA_DE_ESTADO = re.compile(r"^Estado:\s*(EN_EJECUCION|PAUSADO|TERMINADO|POR_CONFIRMAR)\b")
MARCADOR_DE_RUTA = "[RUTA_DEL_KIT]"
ENLACE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
ENCABEZADO = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")

SECRETOS = (
    ("clave privada", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("clave de acceso de AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token de GitHub", re.compile(r"\b(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,})\b")),
    ("clave de API", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}")),
    ("token de Slack", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
)
ASIGNACION = re.compile(
    r"(?i)\b(?:password|passwd|contraseña|clave|token|secret|api[_-]?key)\b[\"']?\s*[:=]\s*[\"']?([^\s\"',;]{8,})"
)


class Hallazgo:
    def __init__(self, nivel: str, categoria: str, donde: str, mensaje: str) -> None:
        self.nivel = nivel
        self.categoria = categoria
        self.donde = donde
        self.mensaje = mensaje

    def __str__(self) -> str:
        return f"{self.nivel} {self.categoria}: {self.donde} {self.mensaje}"


def archivos(raiz: Path) -> list[Path]:
    """Todos los archivos del proyecto, sin carpetas excluidas ni enlaces simbólicos."""
    resultado = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if d not in EXCLUIDAS)
        for nombre in sorted(nombres):
            ruta = Path(carpeta) / nombre
            if ruta.is_file() and not ruta.is_symlink():
                resultado.append(ruta)
    return resultado


def es_texto(ruta: Path) -> bool:
    return ruta.suffix.lower() in SUFIJOS_DE_TEXTO or ruta.name.startswith(".env")


def leer(ruta: Path) -> str:
    return ruta.read_text(encoding="utf-8", errors="replace")


def rel(raiz: Path, ruta: Path) -> str:
    return ruta.relative_to(raiz).as_posix()


def es_historica(raiz: Path, ruta: Path) -> bool:
    """True si el archivo está dentro de una carpeta que por su nombre guarda historia o copias."""
    return any(CARPETA_HISTORICA.search(parte) for parte in ruta.relative_to(raiz).parts[:-1])


def sin_bloques(texto: str) -> list[tuple[int, str]]:
    """Líneas con su número, sin los bloques de código."""
    resultado = []
    en_bloque = False
    for n, linea in enumerate(texto.split("\n"), 1):
        if linea.lstrip().startswith(("```", "~~~")):
            en_bloque = not en_bloque
            continue
        if not en_bloque:
            resultado.append((n, linea))
    return resultado


def comprobar_reglas(raiz: Path) -> list[Hallazgo]:
    reglas = raiz / "AGENTS.md"
    if not reglas.is_file():
        return [Hallazgo("ERROR", "reglas", "AGENTS.md", "no existe: el proyecto no sigue el kit o falta su archivo de reglas")]
    hallazgos = []
    if reglas.stat().st_size > TOPE_AGENTS:
        hallazgos.append(Hallazgo("ERROR", "reglas", "AGENTS.md",
                                  f"pesa {reglas.stat().st_size} bytes y Codex lee solo {TOPE_AGENTS}"))
    primeras = [l for l in leer(reglas).split("\n") if l.strip()][:LINEAS_DE_ESTADO]
    if not any(LINEA_DE_ESTADO.match(l) for l in primeras):
        hallazgos.append(Hallazgo("ERROR", "reglas", "AGENTS.md",
                                  f"no lleva la línea de estado («Estado: EN_EJECUCION|PAUSADO|TERMINADO|POR_CONFIRMAR …») en las primeras {LINEAS_DE_ESTADO} líneas"))
    respaldo = raiz / "CLAUDE.md"
    if respaldo.is_file() and "@AGENTS.md" not in leer(respaldo):
        hallazgos.append(Hallazgo("AVISO", "reglas", "CLAUDE.md", "existe y no importa AGENTS.md con «@AGENTS.md»"))
    return hallazgos


def comprobar_marcadores(raiz: Path) -> list[Hallazgo]:
    hallazgos = []
    for nombre in ("AGENTS.md", "CLAUDE.md", "INICIO_PROYECTO.md"):
        ruta = raiz / nombre
        if not ruta.is_file():
            continue
        for n, linea in enumerate(leer(ruta).split("\n"), 1):
            if MARCADOR_DE_RUTA in linea:
                hallazgos.append(Hallazgo("ERROR", "marcadores", f"{nombre}:{n}",
                                          "deja sin resolver la ruta del kit; /kit-adoptar propone reemplazarla"))
    return hallazgos


def estado_vigente(texto: str) -> str | None:
    """El apartado «Estado vigente»: del encabezado al siguiente de su mismo nivel o superior."""
    lineas = texto.split("\n")
    for i, linea in enumerate(lineas):
        m = ENCABEZADO.match(linea)
        if m and "estado vigente" in m.group(2).lower():
            nivel = len(m.group(1))
            fin = len(lineas)
            for j in range(i + 1, len(lineas)):
                s = ENCABEZADO.match(lineas[j])
                if s and len(s.group(1)) <= nivel:
                    fin = j
                    break
            return "\n".join(lineas[i:fin])
    return None


def comprobar_memoria(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    memorias = sorted((p for p in todos if p.name == "MEMORIA_PERSISTENTE.md"), key=lambda p: len(p.parts))
    if not memorias:
        return [Hallazgo("AVISO", "memoria", "MEMORIA_PERSISTENTE.md", "no se encontró en el proyecto")]
    memoria = memorias[0]
    apartado = estado_vigente(leer(memoria))
    donde = rel(raiz, memoria)
    if apartado is None:
        return [Hallazgo("AVISO", "memoria", donde, "no tiene un apartado «Estado vigente»")]
    tamano = len(apartado.encode("utf-8"))
    if tamano > TOPE_ESTADO:
        return [Hallazgo("AVISO", "memoria", donde,
                         f"el estado vigente pesa {tamano} bytes y debería caber en unos {TOPE_ESTADO}; lo fechado va a la historia")]
    return []


def comprobar_registros(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    hallazgos = []
    for ruta in todos:
        nombre = ruta.name.upper()
        if ruta.suffix.lower() == ".md" and any(clave in nombre for clave in NOMBRES_DE_REGISTRO):
            tamano = ruta.stat().st_size
            if tamano > TOPE_REGISTRO:
                hallazgos.append(Hallazgo("AVISO", "registros", rel(raiz, ruta),
                                          f"pesa {tamano // 1024} KB; pasa de unos 60 KB y conviene dividirlo en índice y tramos (regla 8)"))
    return hallazgos


def valor_sospechoso(valor: str) -> bool:
    if valor[0] in "<[{$%(" or valor.lower().startswith(("http", "ver ", "xxx")):
        return False
    return any(c.isdigit() for c in valor) and any(c.isalpha() for c in valor)


def comprobar_secretos(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    hallazgos = []
    for ruta in todos:
        if not es_texto(ruta) or ruta.stat().st_size > TOPE_ESCANEO:
            continue
        for n, linea in enumerate(leer(ruta).split("\n"), 1):
            tipo = next((nombre for nombre, patron in SECRETOS if patron.search(linea)), None)
            if tipo is None:
                m = ASIGNACION.search(linea)
                if m and valor_sospechoso(m.group(1)):
                    tipo = "valor asignado a una clave, token o contraseña"
            if tipo:
                hallazgos.append(Hallazgo("ERROR", "secretos", f"{rel(raiz, ruta)}:{n}",
                                          f"parece haber {tipo}; no se muestra el valor"))
    return hallazgos


def comprobar_enlaces(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    """Un hallazgo por documento con enlaces rotos; AVISO si está en una carpeta histórica."""
    hallazgos = []
    for ruta in todos:
        if ruta.suffix.lower() != ".md" or ruta.stat().st_size > TOPE_ESCANEO:
            continue
        rotos = []
        for n, linea in sin_bloques(leer(ruta)):
            for objetivo in ENLACE.findall(re.sub(r"`[^`]*`", "", linea)):
                objetivo = objetivo.strip("<>")
                if re.match(r"^[a-z][a-z0-9+.-]*:", objetivo, re.IGNORECASE) or objetivo.startswith(("#", "/")):
                    continue
                destino = unquote(objetivo.partition("#")[0])
                if destino and not (ruta.parent / destino).exists():
                    rotos.append((n, objetivo))
        if rotos:
            n, objetivo = rotos[0]
            mensaje = (f"apunta a «{objetivo}», que no existe" if len(rotos) == 1
                       else f"tiene {len(rotos)} enlaces rotos; el primero apunta a «{objetivo}»")
            historica = es_historica(raiz, ruta)
            hallazgos.append(Hallazgo("AVISO" if historica else "ERROR", "enlaces", f"{rel(raiz, ruta)}:{n}",
                                      mensaje + (" (carpeta histórica: un corte congelado, no se toca)" if historica else "")))
    return hallazgos


def verificar(raiz: Path) -> list[Hallazgo]:
    todos = archivos(raiz)
    return (comprobar_reglas(raiz) + comprobar_marcadores(raiz) + comprobar_memoria(raiz, todos)
            + comprobar_registros(raiz, todos) + comprobar_secretos(raiz, todos)
            + comprobar_enlaces(raiz, todos))


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    analizador.add_argument("ruta", nargs="?", type=Path, default=Path.cwd(), help="carpeta del proyecto")
    analizador.add_argument("--estricto", action="store_true", help="salir con 1 también si solo hay avisos")
    args = analizador.parse_args()
    raiz = args.ruta.resolve()
    if not raiz.is_dir():
        print(f"{raiz} no es una carpeta", file=sys.stderr)
        return 2
    hallazgos = verificar(raiz)
    for hallazgo in hallazgos:
        print(hallazgo)
    errores = sum(h.nivel == "ERROR" for h in hallazgos)
    avisos = len(hallazgos) - errores
    print(f"{errores} error(es) y {avisos} aviso(s) en {raiz.name}.")
    if errores or (args.estricto and avisos):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
