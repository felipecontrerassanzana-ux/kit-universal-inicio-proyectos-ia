"""Verifica, sin IA y solo en lectura, que un proyecto cumple lo mecánico del kit.

Uso:

    python verificar_proyecto.py [RUTA_DEL_PROYECTO] [--estricto]

Comprobaciones (cada hallazgo es ERROR o AVISO):
  reglas     AGENTS.md existe, lleva la línea de estado al comienzo y pesa menos
             de 32 KiB (el tope con que Codex lo lee); CLAUDE.md, si existe,
             importa AGENTS.md
  marcadores las reglas no dejan sin resolver el marcador de la ruta del kit
  memoria    existe la memoria persistente (la que nombra la línea de estado o MEMORIA_PERSISTENTE.md) y su estado vigente cabe en unos 10 KB
  vigencia   un dato del estado vigente marcado `[vence AAAA-MM-DD]` con una fecha ya pasada, o
             con una fecha mal escrita, se avisa: hay que volver a comprobarlo
  versiones  el README, el roadmap y las guías de la raíz no declaran una versión
             («Versión: 1.2.3», «versión actual 1.2.3») distinta de la que dice
             el estado vigente de la memoria; se avisa, y la memoria vale
  registros  ningún registro histórico (historia, decisiones, changelog,
             bitácora) pasa de unos 200 KB sin dividirse (regla 8 del ahorro de
             contexto)
  secretos   no hay claves, tokens ni contraseñas escritas en archivos de texto;
             el hallazgo dice archivo y línea, nunca el valor
  credenciales  una carpeta o un archivo con nombre de credenciales (credencial,
             secreto, contraseña, token, clave, .env, llaves) debe estar ignorado
             por Git; avisa si está versionado o si Git lo subiría con `git add`
  enlaces    los enlaces relativos de los .md apuntan a archivos que existen
             (no comprueba anclas)
  bytes      un archivo de texto no mezcla saltos de línea CRLF y LF; un .ps1 con caracteres
             no ASCII lleva BOM UTF-8; un .cmd o .bat es ASCII con CRLF

Sale con 0 si no hay ERROR, con 1 si hay alguno (con --estricto, también si hay
AVISO) y con 2 si la ruta no es una carpeta. No escribe nada.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote

TOPE_AGENTS = 32 * 1024  # bytes que Codex lee de las reglas del proyecto
TOPE_ESTADO = 10 * 1024  # «unos 10 KB», componente 04 (DK-052)
TOPE_REGISTRO = 200 * 1024  # «unos 200 KB» (DK-041), regla 8 de AHORRO_DE_CONTEXTO.md
SEPARADOR_NUL = chr(0)  # separador de las salidas de git con -z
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
ENLACE = re.compile(r"!?\[[^\]]*\]\((<[^>\n]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)")
ENCABEZADO = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")

SECRETOS = (
    ("clave privada", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("clave de acceso de AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token de GitHub", re.compile(r"\b(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,})\b")),
    ("clave de API", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}")),
    ("token de Slack", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
)
# Nombre de credenciales: la palabra completa (sin letras pegadas, para no tomar «secretaría»), con guiones bajos,
# números o puntos alrededor. Los archivos de código y documentación que hablan de credenciales no cuentan.
NOMBRE_DE_CREDENCIALES = re.compile(
    r"(?i)(?<![a-zñ])(?:credenciales?|credentials?|secretos?|secrets?|contraseñas?|passwords?|tokens?|claves?)(?![a-zñ])")
LLAVE_PRIVADA = re.compile(r"(?i)(?:\.(?:pem|key|pfx|p12)|^id_(?:rsa|dsa|ecdsa|ed25519))$")
ENV_DE_EJEMPLO = re.compile(r"(?i)\.(?:example|sample|template|dist)$")
SUFIJOS_DE_CODIGO_Y_DOCUMENTACION = {".md", ".py", ".ps1", ".psm1", ".sh", ".js", ".ts", ".cmd", ".bat"}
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


RUTA_EN_LINEA = re.compile(r"[`(<]([^`()<>\n]+?\.md)(?:#[^`()<>\n]*)?[`)>]")


def ubicar_memoria(raiz: Path, todos: list[Path]) -> Path | None:
    """La memoria persistente del proyecto, como la halla `estado_proyecto.py`: primero la que nombra la línea de
    estado de AGENTS.md en «Detalle en …»; si no, el `MEMORIA_PERSISTENTE.md` vigente más cercano a la raíz
    (las carpetas históricas no cuentan). Es una copia de esa regla: este verificador no depende de las herramientas de sesión."""
    reglas = raiz / "AGENTS.md"
    if reglas.is_file():
        for linea in [l for l in leer(reglas).split("\n") if l.strip()][:LINEAS_DE_ESTADO]:
            if LINEA_DE_ESTADO.match(linea) and "Detalle en" in linea:
                for m in RUTA_EN_LINEA.finditer(linea.split("Detalle en", 1)[1]):
                    candidato = raiz / m.group(1).strip()
                    if candidato.is_file():
                        return candidato
                break
    candidatas = sorted((p for p in todos if p.name == "MEMORIA_PERSISTENTE.md" and not es_historica(raiz, p)),
                        key=lambda p: len(p.parts))
    return candidatas[0] if candidatas else None


def comprobar_memoria(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    memoria = ubicar_memoria(raiz, todos)
    if memoria is None:
        return [Hallazgo("AVISO", "memoria", "MEMORIA_PERSISTENTE.md", "no se encontró en el proyecto (ni la que nombra la línea de estado)")]
    apartado = estado_vigente(leer(memoria))
    donde = rel(raiz, memoria)
    if apartado is None:
        return [Hallazgo("AVISO", "memoria", donde, "no tiene un apartado «Estado vigente»")]
    tamano = len(apartado.encode("utf-8"))
    if tamano > TOPE_ESTADO:
        return [Hallazgo("AVISO", "memoria", donde,
                         f"el estado vigente pesa {tamano} bytes y debería caber en unos {TOPE_ESTADO}; lo fechado va a la historia")]
    return []


VENCE = re.compile(r"\[vence ([^\]]*)\]")


def comprobar_vigencia(raiz: Path, todos: list[Path], hoy: date | None = None) -> list[Hallazgo]:
    """Los datos del estado vigente que dicen cuándo caducan (`[vence AAAA-MM-DD]`): avisa los vencidos y los mal escritos."""
    memoria = ubicar_memoria(raiz, todos)
    apartado = estado_vigente(leer(memoria)) if memoria else None
    if not apartado:
        return []
    hoy = hoy or date.today()
    donde = rel(raiz, memoria)
    hallazgos = []
    for linea in apartado.split("\n"):
        for m in VENCE.finditer(linea):
            texto = m.group(1).strip()
            try:
                fecha = date.fromisoformat(texto)
            except ValueError:
                hallazgos.append(Hallazgo("AVISO", "vigencia", donde, f"«[vence {texto}]» no es una fecha AAAA-MM-DD"))
                continue
            if fecha < hoy:
                hallazgos.append(Hallazgo("AVISO", "vigencia", donde, f"un dato venció el {fecha.isoformat()} y sigue en el estado vigente: "
                                          "vuelve a comprobarlo y actualiza o quita la marca"))
    return hallazgos


VERSION_DECLARADA = re.compile(r"(?i)\bversi[oó]n(?:\s+actual)?\s*[:=]?\s*\**\s*v?(\d+\.\d+(?:\.\d+)?)\b")
DOCUMENTOS_CON_VERSION = ("README", "ROADMAP", "GUIA", "GUÍA", "RELEVO")


def versiones_en(texto: str) -> list[str]:
    return [m.group(1) for _, linea in sin_bloques(texto) for m in VERSION_DECLARADA.finditer(linea)]


def comprobar_versiones(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    """Documentos vigentes que declaran una versión distinta de la del estado vigente de la memoria.

    Solo mira el apartado «Estado vigente» (su primera declaración de versión) y
    los documentos de la raíz cuyo nombre empieza por README, ROADMAP, GUIA o RELEVO.
    Una frase como «desde la versión 1.0» en un historial de cambios también es una
    declaración: por eso es un aviso, no un error. Es una pista que se confirma leyendo.
    """
    memoria = ubicar_memoria(raiz, todos)
    apartado = estado_vigente(leer(memoria)) if memoria else None
    declaradas = versiones_en(apartado) if apartado else []
    if not declaradas:
        return []
    vigente = declaradas[0]
    hallazgos = []
    for ruta in todos:
        if ruta.parent != raiz or ruta.suffix.lower() != ".md" or not ruta.name.upper().startswith(DOCUMENTOS_CON_VERSION):
            continue
        distintas = sorted({v for v in versiones_en(leer(ruta)) if v != vigente})
        if distintas:
            hallazgos.append(Hallazgo("AVISO", "versiones", rel(raiz, ruta),
                                      f"declara la versión {', '.join(distintas)} y el estado vigente de la memoria dice {vigente}: "
                                      "confirma cuál vale y actualiza el documento atrasado"))
    return hallazgos


def comprobar_registros(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    hallazgos = []
    for ruta in todos:
        nombre = ruta.name.upper()
        if ruta.suffix.lower() == ".md" and any(clave in nombre for clave in NOMBRES_DE_REGISTRO):
            tamano = ruta.stat().st_size
            if tamano > TOPE_REGISTRO:
                hallazgos.append(Hallazgo("AVISO", "registros", rel(raiz, ruta),
                                          f"pesa {tamano // 1024} KB; pasa de unos 200 KB y conviene dividirlo en índice y tramos (regla 8)"))
    return hallazgos


def valor_sospechoso(valor: str) -> bool:
    if valor[0] in "<[{$%(" or valor.lower().startswith(("http", "ver ", "xxx")):
        return False
    return any(c.isdigit() for c in valor) and any(c.isalpha() for c in valor)


def comprobar_secretos(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    hallazgos = []
    if (git_en(raiz, "rev-parse", "--is-inside-work-tree") or b"").strip() == b"true":
        salida = git_en(raiz, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
        if salida is not None:
            permitidos = {p for p in salida.decode("utf-8", "replace").split("\0") if p}
            todos = [p for p in todos if p.relative_to(raiz).as_posix() in permitidos]
    codigo = {".py", ".ps1", ".psm1", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".sh", ".php", ".cmd", ".bat"}
    for ruta in todos:
        if not (es_texto(ruta) or ruta.suffix.lower() in codigo) or ruta.stat().st_size > TOPE_ESCANEO:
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


def es_nombre_de_credenciales(nombre: str, es_carpeta: bool) -> bool:
    if es_carpeta:
        return bool(NOMBRE_DE_CREDENCIALES.search(nombre))
    if nombre.lower().startswith(".env"):
        return not ENV_DE_EJEMPLO.search(nombre)
    if Path(nombre).suffix.lower() in SUFIJOS_DE_CODIGO_Y_DOCUMENTACION:
        return False
    return bool(LLAVE_PRIVADA.search(nombre) or NOMBRE_DE_CREDENCIALES.search(nombre))


def git_en(raiz: Path, *args: str, entrada: bytes | None = None) -> bytes | None:
    try:
        return subprocess.run(["git", "-C", str(raiz), *args], input=entrada, capture_output=True, timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return None


def comprobar_credenciales(raiz: Path) -> list[Hallazgo]:
    """Carpetas y archivos con nombre de credenciales que Git versiona o no ignora. Sin Git, no hay qué decir."""
    if (git_en(raiz, "rev-parse", "--is-inside-work-tree") or b"").strip() != b"true":
        return []
    candidatos = []  # (ruta relativa, es carpeta)
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if d not in EXCLUIDAS)
        for d in list(subcarpetas):
            if es_nombre_de_credenciales(d, True):
                candidatos.append(((Path(carpeta) / d).relative_to(raiz).as_posix(), True))
                subcarpetas.remove(d)  # un hallazgo por carpeta, no uno por cada archivo de su interior
        for nombre in sorted(nombres):
            ruta = Path(carpeta) / nombre
            if es_nombre_de_credenciales(nombre, False) and ruta.is_file() and not ruta.is_symlink():
                candidatos.append((ruta.relative_to(raiz).as_posix(), False))
    if not candidatos:
        return []
    versionados = [r for r in (git_en(raiz, "ls-files", "-z") or b"").decode("utf-8", "replace").split(SEPARADOR_NUL) if r]
    hallazgos = []
    for ruta, es_carpeta in candidatos:
        dentro = [v for v in versionados if v == ruta or v.startswith(ruta + "/")]
        tipo = "la carpeta" if es_carpeta else "el archivo"
        if dentro:
            cuantos = f" ({len(dentro)} archivos)" if es_carpeta else ""
            hallazgos.append(Hallazgo("AVISO", "credenciales", ruta,
                                      f"{tipo} lleva nombre de credenciales y está versionado en Git{cuantos}; si guarda secretos, hay que sacarlo de Git y rotarlos"))
        elif (git_en(raiz, "ls-files", "--others", "--exclude-standard", "-z", "--", ruta) or b"").strip(SEPARADOR_NUL.encode()):
            # hay archivos sin versionar que `.gitignore` no cubre: el próximo `git add -A` los subiría
            hallazgos.append(Hallazgo("AVISO", "credenciales", ruta,
                                      f"{tipo} lleva nombre de credenciales y `.gitignore` no lo ignora: un `git add -A` lo subiría"))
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


SUFIJOS_DE_SCRIPT = {".ps1", ".psm1", ".cmd", ".bat", ".py", ".sh"}
BOM_UTF8 = b"\xef\xbb\xbf"


def comprobar_bytes(raiz: Path, todos: list[Path]) -> list[Hallazgo]:
    """Codificación y saltos de línea de los archivos de texto y de los scripts, leyendo sus bytes.

    Un archivo con CRLF y LF mezclados se avisa. Un `.ps1` con caracteres que no son ASCII y sin BOM
    se avisa: Windows PowerShell 5.1 lo lee en la página de códigos del sistema y rompe las tildes.
    Un `.cmd` o `.bat` con caracteres que no son ASCII o con saltos de línea solo LF también se avisa.
    Las carpetas históricas no se miran: son cortes congelados.
    """
    hallazgos = []
    for ruta in todos:
        sufijo = ruta.suffix.lower()
        if (not es_texto(ruta) and sufijo not in SUFIJOS_DE_SCRIPT) or es_historica(raiz, ruta) or ruta.stat().st_size > TOPE_ESCANEO:
            continue
        datos = ruta.read_bytes()
        donde = rel(raiz, ruta)
        con_crlf = datos.count(b"\r\n")
        solo_lf = datos.count(b"\n") - con_crlf
        if con_crlf and solo_lf:
            hallazgos.append(Hallazgo("AVISO", "bytes", donde,
                                      f"mezcla saltos de línea: {con_crlf} CRLF y {solo_lf} LF; deja un solo estilo en todo el archivo"))
        if sufijo in (".ps1", ".psm1") and not datos.startswith(BOM_UTF8) and any(b > 127 for b in datos):
            hallazgos.append(Hallazgo("AVISO", "bytes", donde,
                                      "tiene caracteres que no son ASCII y no lleva BOM UTF-8: Windows PowerShell 5.1 los lee mal; guárdalo con BOM"))
        if sufijo in (".cmd", ".bat"):
            if any(b > 127 for b in datos):
                hallazgos.append(Hallazgo("AVISO", "bytes", donde, "tiene caracteres que no son ASCII: el intérprete de comandos de Windows los lee mal"))
            if solo_lf and not con_crlf:
                hallazgos.append(Hallazgo("AVISO", "bytes", donde, "usa saltos de línea LF; un .cmd o .bat necesita CRLF"))
    return hallazgos


def verificar(raiz: Path, hoy: date | None = None, todos: list[Path] | None = None) -> list[Hallazgo]:
    """Todos los hallazgos. `todos` evita recorrer el proyecto otra vez si quien llama ya lo recorrió."""
    if todos is None:
        todos = archivos(raiz)
    return (comprobar_reglas(raiz) + comprobar_marcadores(raiz) + comprobar_memoria(raiz, todos)
            + comprobar_vigencia(raiz, todos, hoy) + comprobar_versiones(raiz, todos) + comprobar_registros(raiz, todos) + comprobar_secretos(raiz, todos)
            + comprobar_credenciales(raiz) + comprobar_enlaces(raiz, todos) + comprobar_bytes(raiz, todos))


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
