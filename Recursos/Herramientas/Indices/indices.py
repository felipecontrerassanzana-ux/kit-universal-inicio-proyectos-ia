"""Índices de carpeta con control mecánico: contrasta cada INDICE.md con su carpeta y arma el mapa total de la documentación.

Uso:
    python indices.py comprobar [RAIZ] [--breve] [--nombre INDICE.md] [--ignorar PATRON ...]
    python indices.py sellar CARPETA [ARCHIVO ...] [--simular]
    python indices.py mapa [RAIZ] [--guardar MAPA.json] [--comparar MAPA.json] [--umbral N]

comprobar  en solo lectura, por cada INDICE.md bajo RAIZ: archivos y subcarpetas sin fila (SIN_FILA), enlaces del índice
           a lo que ya no existe (HUERFANA), archivos que cambiaron después de que se selló su descripción (VENCIDA) y
           carpetas vacías dentro de lo indexado (CARPETA_VACIA). Sale con 0 si no hay diferencias o no hay índices, 1 si
           hay diferencias y 2 si no se puede leer. Con --breve da una sola línea.
sellar     guarda en INDICE.huellas.json, junto al índice de CARPETA, la huella de cada archivo que el índice nombra:
           «su descripción vale para este contenido». Con ARCHIVO solo actualiza esos. Es la única orden que escribe en
           el proyecto, y solo ese archivo.
mapa       el mapa total que nadie escribe a mano: por archivo, ruta, tipo, tamaño, título, huella y enlaces de entrada y
           de salida. Muestra un resumen con sugerencias para reorganizar (carpetas grandes sin índice, carpetas que
           mezclan tipos, documentos que nadie enlaza). --guardar escribe el mapa en JSON como corte; --comparar dice qué
           cambió desde un corte anterior.

Una fila nombra un archivo con un enlace Markdown (también `<ruta con espacios>`), con su nombre entre comillas
invertidas o con su nombre suelto en el texto. Una fila agrupada nombra muchos con un patrón: `CONTROL_*.json`,
`v0.16-*-1440.png`, `{vista}-{ancho}.png` o `MAPA_FAMILIA_1…5.png`. Un comentario `<!-- indices: ignorar PATRON ... -->`
en el índice deja fuera lo que no se describe. Lo nombrado por un patrón no se sella: su descripción es del grupo.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from urllib.parse import unquote

NOMBRE_INDICE = "INDICE.md"
SUFIJO_HUELLAS = ".huellas.json"
IGNORADOS = ("__pycache__", "node_modules", "venv", ".venv", "Thumbs.db", "desktop.ini")
UMBRAL = 40
LIMITE_BREVE = 3

SIN_FILA = "SIN_FILA"
HUERFANA = "HUERFANA"
VENCIDA = "VENCIDA"
CARPETA_VACIA = "CARPETA_VACIA"
TIPOS = (SIN_FILA, HUERFANA, VENCIDA, CARPETA_VACIA)
NOMBRES_TIPOS = {SIN_FILA: "sin fila", HUERFANA: "huérfana", VENCIDA: "vencida", CARPETA_VACIA: "carpeta vacía"}
PLURALES = {SIN_FILA: "sin fila", HUERFANA: "huérfanas", VENCIDA: "vencidas", CARPETA_VACIA: "carpetas vacías"}

FAMILIAS = {
    "documento": (".md", ".txt", ".pdf", ".docx", ".doc", ".html", ".htm", ".odt", ".rtf"),
    "imagen": (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp", ".ico"),
    "datos": (".json", ".csv", ".xlsx", ".xls", ".yaml", ".yml", ".xml", ".toml", ".jsonl"),
    "codigo": (".py", ".ps1", ".psm1", ".js", ".ts", ".sh", ".cmd", ".bat", ".css"),
}

_CERCO = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
_ENLACE = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)")
_REFERENCIA = re.compile(r"^\s*\[[^\]]+\]:\s*(<[^>]+>|\S+)", re.M)
_CODIGO = re.compile(r"`([^`\n]+)`")
_NOMBRE_SUELTO = re.compile(r"[\w.\-{}*…]+\.[A-Za-z0-9]{1,5}\b")
_EXTENSION = re.compile(r"\.[a-z][a-z0-9]{0,4}$", re.I)
_IGNORAR = re.compile(r"<!--\s*indices:\s*ignorar\s+(.*?)-->", re.S)
_TITULO_MD = re.compile(r"^#\s+(.+?)\s*#*\s*$", re.M)
_TITULO_HTML = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)


class ErrorDeUso(Exception):
    pass


@dataclass
class Diferencia:
    tipo: str
    indice: str
    detalle: str


@dataclass
class Informe:
    raiz: Path
    indices: list[str] = field(default_factory=list)
    entradas: int = 0
    diferencias: list[Diferencia] = field(default_factory=list)


# --- Lectura de un índice --------------------------------------------------------------------------------------------

@dataclass
class Menciones:
    rutas: set[Path] = field(default_factory=set)          # destinos de enlaces locales, resueltos
    rotos: list[str] = field(default_factory=list)          # enlaces locales a lo que no existe
    nombres: set[str] = field(default_factory=set)          # nombres exactos (de código o sueltos), sin barra final
    patrones: list[re.Pattern[str]] = field(default_factory=list)
    ignorar: list[str] = field(default_factory=list)


def _destino(crudo: str) -> str | None:
    """La ruta local de un enlace, sin ángulos, ancla ni escapes; None si es externo o solo un ancla."""
    crudo = crudo.strip()
    if crudo.startswith("<") and crudo.endswith(">"):
        crudo = crudo[1:-1]
    crudo = crudo.split("#", 1)[0].split("?", 1)[0].strip()
    if not crudo or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", crudo) or crudo.startswith("//"):
        return None
    return unquote(crudo)


def es_patron(texto: str) -> bool:
    return any(c in texto for c in "*?{…") or "..." in texto


def patron_a_regex(texto: str) -> re.Pattern[str]:
    """`v0.16-*-1440.png`, `{vista}-{ancho}.png`, `MAPA_1…5.png` -> expresión que reconoce un nombre de archivo.

    `*` es cualquier texto; `{nombre}` es un tramo sin punto ni guion bajo; `1…5` (o `1...5`) es un número del rango;
    un `…` suelto es cualquier texto."""
    partes = re.split(r"(\d+(?:…|\.\.\.)\d+|\*|\?|\{[^}]*\}|…|\.\.\.)", texto)
    regex = ""
    for p in partes:
        if p == "*":
            regex += r"[^/\\]*"
        elif p == "?":
            regex += r"[^/\\]"
        elif re.fullmatch(r"\d+(?:…|\.\.\.)\d+", p):
            regex += r"\d+"
        elif p.startswith("{") and p.endswith("}"):
            regex += r"[^/\\._]+?"
        elif p in ("…", "..."):
            regex += r"[^/\\]+?"
        else:
            regex += re.escape(p)
    return re.compile(regex + r"/?", re.I)


def leer_menciones(indice: Path) -> Menciones:
    texto = indice.read_text(encoding="utf-8-sig", errors="replace")
    carpeta = indice.parent
    m = Menciones()
    for bloque in _IGNORAR.findall(texto):
        m.ignorar.extend(bloque.split())
    sin_cercos = _CERCO.sub("", texto)
    for crudo in _ENLACE.findall(sin_cercos) + _REFERENCIA.findall(sin_cercos):
        destino = _destino(crudo)
        if destino is None:
            continue
        ruta = Path(os.path.normpath(carpeta / destino))
        if ruta.exists():
            m.rutas.add(ruta)
        elif not es_patron(destino):
            m.rotos.append(destino)
    candidatos = set(_CODIGO.findall(texto)) | set(_NOMBRE_SUELTO.findall(_CODIGO.sub(" ", texto)))
    for c in candidatos:
        c = c.strip()
        for parte in c.split():
            parte = parte.strip("()[]<>,;:«»\"'")
            if not parte:
                continue
            nombre = parte.rstrip("/\\").replace("\\", "/").rsplit("/", 1)[-1]
            if not nombre:
                continue
            if es_patron(nombre):
                m.patrones.append(patron_a_regex(nombre))
            else:
                m.nombres.add(nombre.casefold())
    return m


def nombrada(entrada: Path, m: Menciones) -> tuple[bool, bool]:
    """(¿el índice la nombra?, ¿la nombra de forma individual, sellable?)."""
    for ruta in m.rutas:
        if ruta == entrada or (entrada.is_dir() and entrada in ruta.parents):
            return True, ruta == entrada
    nombre = entrada.name.casefold()
    if nombre in m.nombres:
        return True, True
    # Un nombre sin extensión cubre lo que empieza por él seguido de un separador: `PAUSA_D-026` -> `PAUSA_D-026_2026-10-06/`.
    if any(len(n) >= 4 and not _EXTENSION.search(n) and nombre.startswith(n) and nombre[len(n)] in "_-. "
           for n in m.nombres if len(n) < len(nombre)):
        return True, False
    if any(p.fullmatch(entrada.name) for p in m.patrones):
        return True, False
    return False, False


# --- Recorrido ------------------------------------------------------------------------------------------------------

def ignorado(nombre: str, extra: list[str], nombre_indice: str = NOMBRE_INDICE) -> bool:
    if nombre.startswith(".") or nombre in IGNORADOS or nombre == nombre_indice or nombre.endswith(SUFIJO_HUELLAS):
        return True
    return any(fnmatch.fnmatch(nombre, p) for p in extra)


def recorrer(raiz: Path, extra: list[str]):
    """os.walk sin las carpetas ignoradas."""
    for carpeta, subcarpetas, archivos in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if not ignorado(d, extra))
        yield Path(carpeta), subcarpetas, sorted(a for a in archivos if not ignorado(a, extra))


def buscar_indices(raiz: Path, nombre: str = NOMBRE_INDICE, extra: list[str] | None = None) -> list[Path]:
    encontrados = []
    for carpeta, subcarpetas, archivos in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if not ignorado(d, extra or []))
        if nombre in archivos:
            encontrados.append(Path(carpeta) / nombre)
    return encontrados


def huella(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()[:16]


def archivo_huellas(indice: Path) -> Path:
    return indice.with_name(indice.stem + SUFIJO_HUELLAS)


def leer_huellas(indice: Path) -> dict[str, str] | None:
    ruta = archivo_huellas(indice)
    if not ruta.is_file():
        return None
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as error:
        raise ErrorDeUso(f"no se pudo leer {ruta}: {error}") from error
    archivos = datos.get("archivos") if isinstance(datos, dict) else None
    if not isinstance(archivos, dict):
        raise ErrorDeUso(f"{ruta} no tiene el objeto «archivos»")
    return {str(k): str(v) for k, v in archivos.items()}


def _rel(ruta: Path, raiz: Path) -> str:
    try:
        return ruta.relative_to(raiz).as_posix()
    except ValueError:
        return ruta.as_posix()


# --- comprobar -------------------------------------------------------------------------------------------------------

def comprobar(raiz: Path, nombre: str = NOMBRE_INDICE, extra: list[str] | None = None) -> Informe:
    extra = list(extra or [])
    raiz = raiz.resolve()
    informe = Informe(raiz)
    vacias: set[Path] = set()
    for indice in buscar_indices(raiz, nombre, extra):
        carpeta = indice.parent
        rel = _rel(indice, raiz)
        informe.indices.append(rel)
        m = leer_menciones(indice)
        propios = extra + m.ignorar
        entradas = sorted(p for p in carpeta.iterdir() if not ignorado(p.name, propios, nombre))
        informe.entradas += len(entradas)
        sellables: set[str] = set()
        for entrada in entradas:
            nombrada_, individual = nombrada(entrada, m)
            if not nombrada_ and entrada.is_dir() and not any(entrada.iterdir()):
                continue  # sale como CARPETA_VACIA, una sola vez
            if not nombrada_:
                barra = "/" if entrada.is_dir() else ""
                informe.diferencias.append(Diferencia(SIN_FILA, rel, entrada.name + barra))
            elif individual and entrada.is_file():
                sellables.add(entrada.name)
        for roto in sorted(set(m.rotos)):
            informe.diferencias.append(Diferencia(HUERFANA, rel, roto))
        selladas = leer_huellas(indice)
        if selladas is not None:
            for nombre_archivo in sorted(sellables):
                anterior = selladas.get(nombre_archivo)
                if anterior is None:
                    informe.diferencias.append(Diferencia(VENCIDA, rel, f"{nombre_archivo} (sin sello)"))
                elif anterior != huella(carpeta / nombre_archivo):
                    informe.diferencias.append(Diferencia(VENCIDA, rel, nombre_archivo))
        for sub, subcarpetas, archivos in recorrer(carpeta, propios):
            if sub != carpeta and not subcarpetas and not archivos and not any(sub.iterdir()):
                vacias.add(sub)
    for vacia in sorted(vacias):
        informe.diferencias.append(Diferencia(CARPETA_VACIA, _rel(vacia, raiz) + "/", ""))
    return informe


def contar(informe: Informe) -> dict[str, int]:
    return {t: sum(d.tipo == t for d in informe.diferencias) for t in TIPOS}


def linea_resumen(informe: Informe) -> str:
    if not informe.indices:
        return "INDICES: SIN_INDICES"
    base = f"{len(informe.indices)} índice{'s' if len(informe.indices) != 1 else ''}, {informe.entradas} entradas"
    if not informe.diferencias:
        return f"INDICES: EN_ORDEN ({base})"
    partes = ", ".join(f"{n} {NOMBRES_TIPOS[t] if n == 1 else PLURALES[t]}" for t, n in contar(informe).items() if n)
    return f"INDICES: DIFERENCIAS ({partes}; {base})"


def detalle(informe: Informe, limite: int | None = None) -> list[str]:
    lineas: list[str] = []
    for d in informe.diferencias:
        if d.tipo == CARPETA_VACIA:
            lineas.append(f"{d.tipo:<14} {d.indice}")
        else:
            lineas.append(f"{d.tipo:<14} {d.indice}: {d.detalle}")
    if limite is not None and len(lineas) > limite:
        resto = len(lineas) - limite
        lineas = lineas[:limite] + [f"… y {resto} más"]
    return lineas


ORDEN_DETALLE = "python indices.py comprobar"


def lineas_para_sesion(raiz: Path, limite: int = LIMITE_BREVE) -> list[str]:
    """Para la retoma y el cierre: nada si no hay índices o están en orden; si no, el resumen y unas pocas líneas."""
    try:
        informe = comprobar(raiz)
    except (ErrorDeUso, OSError) as error:
        return [f"INDICES: SIN_LEER ({error})"]
    if not informe.indices or not informe.diferencias:
        return []
    ruta = Path(__file__).resolve().as_posix()
    return [linea_resumen(informe), *[f"  {l}" for l in detalle(informe, limite)],
            f"detalle y cómo corregir: python \"{ruta}\" comprobar"]


# --- sellar ----------------------------------------------------------------------------------------------------------

def sellar(carpeta: Path, solo: list[str], simular: bool, nombre: str = NOMBRE_INDICE, hoy: date | None = None) -> list[str]:
    carpeta = carpeta.resolve()
    indice = carpeta / nombre
    if not indice.is_file():
        raise ErrorDeUso(f"{carpeta} no tiene {nombre}")
    m = leer_menciones(indice)
    actuales = leer_huellas(indice) or {}
    sellables, sin_fila, por_patron = [], [], []
    for entrada in sorted(p for p in carpeta.iterdir() if p.is_file() and not ignorado(p.name, m.ignorar, nombre)):
        nombrada_, individual = nombrada(entrada, m)
        if individual:
            sellables.append(entrada.name)
        elif nombrada_:
            por_patron.append(entrada.name)
        else:
            sin_fila.append(entrada.name)
    if solo:
        desconocidos = [s for s in solo if s not in sellables]
        if desconocidos:
            raise ErrorDeUso("el índice no nombra uno por uno: " + ", ".join(desconocidos)
                             + " (un archivo de una fila agrupada o sin fila no se sella)")
        objetivo = solo
    else:
        objetivo = sellables
    nuevas = dict(actuales) if solo else {}
    for nombre_archivo in objetivo:
        nuevas[nombre_archivo] = huella(carpeta / nombre_archivo)
    nuevas = {k: v for k, v in sorted(nuevas.items()) if (carpeta / k).is_file()}
    destino = archivo_huellas(indice)
    contenido = json.dumps({"sellado": (hoy or date.today()).isoformat(), "archivos": nuevas},
                           ensure_ascii=False, indent=2) + "\n"
    if not simular:
        destino.write_bytes(contenido.encode("utf-8"))
    lineas = [f"{'Simulado, no se escribió' if simular else 'Sellado'}: {destino.name} con {len(nuevas)} archivo"
              f"{'s' if len(nuevas) != 1 else ''} ({len(objetivo)} en esta pasada)"]
    if por_patron:
        lineas.append(f"no se sellan {len(por_patron)} nombrados por un patrón: su descripción es del grupo")
    if sin_fila:
        lineas.append(f"sin fila, no se sellan: {', '.join(sin_fila)}")
    return lineas


# --- mapa ------------------------------------------------------------------------------------------------------------

def familia(extension: str) -> str:
    for nombre, extensiones in FAMILIAS.items():
        if extension.lower() in extensiones:
            return nombre
    return "otro"


def titulo(ruta: Path) -> str:
    ext = ruta.suffix.lower()
    if ext not in (".md", ".html", ".htm"):
        return ""
    try:
        with ruta.open("rb") as f:
            cabeza = f.read(8192).decode("utf-8", errors="replace")
    except OSError:
        return ""
    m = (_TITULO_MD if ext == ".md" else _TITULO_HTML).search(cabeza)
    return " ".join(m.group(1).split())[:160] if m else ""


def armar_mapa(raiz: Path, extra: list[str] | None = None) -> dict:
    raiz = raiz.resolve()
    archivos: dict[str, dict] = {}
    carpetas: dict[str, dict] = {}
    for carpeta, subcarpetas, nombres in recorrer(raiz, list(extra or [])):
        rel_carpeta = _rel(carpeta, raiz) if carpeta != raiz else "."
        indexada = NOMBRE_INDICE in os.listdir(carpeta)
        carpetas[rel_carpeta] = {"entradas": len(subcarpetas) + len(nombres), "indice": indexada,
                                 "familias": sorted({familia(Path(n).suffix) for n in nombres} - {"otro"})}
        for n in nombres:
            ruta = carpeta / n
            try:
                tam = ruta.stat().st_size
                h = huella(ruta)
            except OSError:
                continue
            salida: list[str] = []
            if ruta.suffix.lower() == ".md":
                texto = _CERCO.sub("", ruta.read_text(encoding="utf-8-sig", errors="replace"))
                for crudo in _ENLACE.findall(texto) + _REFERENCIA.findall(texto):
                    destino = _destino(crudo)
                    if destino:
                        objetivo = Path(os.path.normpath(carpeta / destino))
                        if objetivo.is_file() and raiz in objetivo.parents:
                            salida.append(_rel(objetivo, raiz))
            archivos[_rel(ruta, raiz)] = {"tipo": ruta.suffix.lower().lstrip(".") or "(sin extensión)", "bytes": tam,
                                          "titulo": titulo(ruta), "huella": h, "enlaces_salida": sorted(set(salida)),
                                          "enlaces_entrada": 0}
    for datos in archivos.values():
        for destino in datos["enlaces_salida"]:
            if destino in archivos:
                archivos[destino]["enlaces_entrada"] += 1
    return {"raiz": raiz.name, "fecha": date.today().isoformat(), "archivos": archivos, "carpetas": carpetas}


def resumen_mapa(mapa: dict, umbral: int = UMBRAL) -> list[str]:
    archivos, carpetas = mapa["archivos"], mapa["carpetas"]
    total = sum(a["bytes"] for a in archivos.values())
    lineas = [f"MAPA: {len(archivos)} archivos, {total / 1e6:.1f} MB, {len(carpetas)} carpetas, "
              f"{sum(c['indice'] for c in carpetas.values())} con {NOMBRE_INDICE}"]
    grandes = [f"{k} ({c['entradas']} entradas)" for k, c in sorted(carpetas.items()) if c["entradas"] > umbral and not c["indice"]]
    mezcla = [f"{k} ({', '.join(c['familias'])})" for k, c in sorted(carpetas.items()) if len(c["familias"]) >= 3]
    exentos = {"readme.md", NOMBRE_INDICE.casefold(), "agents.md", "claude.md", "changelog.md", "license.md"}
    sueltos = [k for k, a in sorted(archivos.items())
               if a["tipo"] == "md" and a["enlaces_entrada"] == 0 and k.rsplit("/", 1)[-1].casefold() not in exentos]
    for titulo_, lista in ((f"Carpetas de más de {umbral} entradas sin índice", grandes),
                           ("Carpetas que mezclan tres o más tipos (documento, imagen, datos, código)", mezcla),
                           ("Documentos Markdown que ningún otro enlaza", sueltos)):
        if lista:
            lineas.append(f"{titulo_}: {len(lista)}")
            lineas.extend(f"  {x}" for x in lista[:15])
            if len(lista) > 15:
                lineas.append(f"  … y {len(lista) - 15} más")
    lineas.append("Son sugerencias para reorganizar, no fallos: lo decide quien conduce el proyecto.")
    return lineas


def comparar_mapas(anterior: dict, actual: dict) -> list[str]:
    a, b = anterior.get("archivos", {}), actual["archivos"]
    nuevos = sorted(set(b) - set(a))
    quitados = sorted(set(a) - set(b))
    cambiados = sorted(k for k in set(a) & set(b) if a[k].get("huella") != b[k]["huella"])
    delta = sum(x["bytes"] for x in b.values()) - sum(x.get("bytes", 0) for x in a.values())
    lineas = [f"DESDE EL CORTE DEL {anterior.get('fecha', '?')}: {len(nuevos)} nuevos, {len(quitados)} quitados, "
              f"{len(cambiados)} cambiados, {delta / 1e6:+.1f} MB"]
    for nombre, lista in (("nuevos", nuevos), ("quitados", quitados), ("cambiados", cambiados)):
        if lista:
            lineas.append(f"{nombre}:")
            lineas.extend(f"  {x}" for x in lista[:20])
            if len(lista) > 20:
                lineas.append(f"  … y {len(lista) - 20} más")
    return lineas


# --- Entrada ---------------------------------------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    c = sub.add_parser("comprobar", help="compara cada índice con su carpeta, en solo lectura")
    c.add_argument("raiz", nargs="?", default=".", help="carpeta desde donde se buscan los índices")
    c.add_argument("--breve", action="store_true", help="una sola línea")
    s = sub.add_parser("sellar", help="guarda las huellas de lo que el índice describe uno por uno")
    s.add_argument("carpeta", help="carpeta del índice")
    s.add_argument("archivos", nargs="*", help="solo estos archivos (por omisión, todos los que el índice nombra)")
    s.add_argument("--simular", action="store_true", help="mostrar sin escribir")
    m = sub.add_parser("mapa", help="mapa total de la documentación, con sugerencias para reorganizar")
    m.add_argument("raiz", nargs="?", default=".", help="carpeta que se recorre")
    m.add_argument("--guardar", help="escribir el mapa en este archivo JSON, como corte")
    m.add_argument("--comparar", help="corte anterior con el que comparar")
    m.add_argument("--umbral", type=int, default=UMBRAL, help=f"entradas desde las que una carpeta sin índice se sugiere dividir (por omisión, {UMBRAL})")
    for o in (c, m):
        o.add_argument("--ignorar", action="append", default=[], metavar="PATRON", help="nombres que no se cuentan (se puede repetir)")
    c.add_argument("--nombre", default=NOMBRE_INDICE, help=f"nombre del archivo de índice (por omisión, {NOMBRE_INDICE})")
    s.add_argument("--nombre", default=NOMBRE_INDICE, help=f"nombre del archivo de índice (por omisión, {NOMBRE_INDICE})")
    args = ap.parse_args(argv)

    def escribir(texto: str) -> None:
        sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
        sys.stdout.flush()

    try:
        if args.orden == "comprobar":
            raiz = Path(args.raiz)
            if not raiz.is_dir():
                raise ErrorDeUso(f"{raiz} no es una carpeta")
            informe = comprobar(raiz, args.nombre, args.ignorar)
            escribir(linea_resumen(informe))
            if not args.breve and informe.diferencias:
                escribir("\n".join(detalle(informe)))
                escribir("\nCómo se corrige: SIN_FILA, agregar la fila (o un patrón, o `<!-- indices: ignorar … -->`); "
                         "HUERFANA, quitar o corregir el enlace; VENCIDA, releer el archivo, ajustar su fila y sellar "
                         "con `indices.py sellar CARPETA ARCHIVO`; CARPETA_VACIA, borrarla o decir en el índice qué irá ahí.")
            return 1 if informe.diferencias else 0
        if args.orden == "sellar":
            escribir("\n".join(sellar(Path(args.carpeta), args.archivos, args.simular, args.nombre)))
            return 0
        raiz = Path(args.raiz)
        if not raiz.is_dir():
            raise ErrorDeUso(f"{raiz} no es una carpeta")
        anterior = None
        if args.comparar:
            try:
                anterior = json.loads(Path(args.comparar).read_text(encoding="utf-8-sig"))
            except (OSError, json.JSONDecodeError) as error:
                raise ErrorDeUso(f"no se pudo leer el corte {args.comparar}: {error}") from error
        mapa = armar_mapa(raiz, args.ignorar)
        escribir("\n".join(resumen_mapa(mapa, args.umbral)))
        if anterior is not None:
            escribir("\n".join(comparar_mapas(anterior, mapa)))
        if args.guardar:
            Path(args.guardar).write_bytes((json.dumps(mapa, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
            escribir(f"Corte guardado en {args.guardar}")
        return 0
    except ErrorDeUso as error:
        escribir(f"error: {error}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
