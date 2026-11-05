"""Tokens consumidos con Claude Code por proyecto, por sesión y por comando del kit.

Claude Code guarda cada conversación en la carpeta del usuario, y cada respuesta
del modelo lleva su consumo: tokens de entrada, de caché y de salida. Este script
los suma. «Contexto» es lo que el modelo leyó en una respuesta (entrada, más la
caché escrita y la leída); crece con la conversación porque cada respuesta vuelve
a leer todo lo anterior. «Entrada procesada» es la suma del contexto de todas las
respuestas: es lo que una conversación larga multiplica.

Solo lee esos registros. Del contenido de las conversaciones toma únicamente el
nombre de los comandos invocados (`/kit-...` y `/clear`) y muestra solo los del kit. El
único archivo que escribe es el CSV indicado en --csv.

No calcula precios ni lo que descuenta el plan: la caché leída cuesta menos que la
entrada nueva, y la relación cambia con el modelo y el plan.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import statistics
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

COMANDO = re.compile(r"<command-name>/?([\w:.-]+)</command-name>")
LARGA_MIL = 150


@dataclass
class Tramo:
    """Lo consumido desde que se invocó un comando hasta el siguiente."""
    comando: str
    respuestas: int = 0
    entrada: int = 0
    salida: int = 0
    contexto_inicial: int = 0
    contexto_final: int = 0
    primer_turno: int | None = None   # contexto al entregar la primera respuesta a la persona
    entrada_primer_turno: int | None = None


@dataclass
class Sesion:
    archivo: Path
    carpeta: str = ""
    inicio: datetime | None = None
    fin: datetime | None = None
    modelos: set = field(default_factory=set)
    respuestas: int = 0
    entrada: int = 0
    salida: int = 0
    contexto_inicial: int = 0
    contexto_maximo: int = 0
    subagentes: int = 0
    entrada_subagentes: int = 0
    salida_subagentes: int = 0
    tramos: list = field(default_factory=list)

    @property
    def comandos(self) -> list[str]:
        return [t.comando for t in self.tramos if t.comando.startswith("kit-")]


def contexto(uso: dict) -> int:
    return sum(int(uso.get(k) or 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))


def leer_eventos(archivo: Path):
    with archivo.open("r", encoding="utf-8", errors="replace") as f:
        for linea in f:
            try:
                evento = json.loads(linea)
            except ValueError:
                continue
            if isinstance(evento, dict):
                yield linea, evento


def escribio_la_persona(evento: dict, contenido) -> bool:
    """Un mensaje que la persona escribió, no la salida de una herramienta ni un texto
    que la aplicación agrega (el de un comando, avisos)."""
    if evento.get("isMeta"):
        return False
    if isinstance(contenido, str):
        return bool(contenido.strip()) and not contenido.lstrip().startswith(("<local-command", "<command-"))
    if isinstance(contenido, list):
        tipos = {b.get("type") for b in contenido if isinstance(b, dict)}
        return "text" in tipos and "tool_result" not in tipos
    return False


def respuestas_unicas(eventos) -> list[tuple[str, dict, str | None, dict]]:
    """Una entrada por respuesta del modelo, en orden. El registro repite una misma
    respuesta en varias líneas (una por bloque de contenido); vale la última."""
    orden: list[str] = []
    datos: dict[str, tuple] = {}
    for posicion, (linea, evento) in enumerate(eventos):
        if evento.get("type") == "user":
            # Solo lo que escribió la persona: un comando invocado llega como texto plano.
            # El mismo nombre dentro de la salida de una herramienta no cuenta.
            contenido = (evento.get("message") or {}).get("content") if isinstance(evento.get("message"), dict) else None
            encontrado = COMANDO.search(contenido) if isinstance(contenido, str) else None
            if encontrado:
                clave = f"cmd-{posicion}"
                orden.append(clave)
                datos[clave] = ("comando", encontrado.group(1), evento.get("timestamp"), evento)
            elif escribio_la_persona(evento, contenido):
                clave = f"per-{posicion}"
                orden.append(clave)
                datos[clave] = ("persona", None, evento.get("timestamp"), evento)
            continue
        mensaje = evento.get("message")
        if not isinstance(mensaje, dict) or not isinstance(mensaje.get("usage"), dict):
            continue
        clave = mensaje.get("id") or evento.get("requestId") or f"r-{posicion}"
        if clave not in datos:
            orden.append(clave)
        datos[clave] = ("respuesta", mensaje, evento.get("timestamp"), evento)
    return [datos[c] for c in orden]


def marca(texto: str | None) -> datetime | None:
    if not isinstance(texto, str):
        return None
    try:
        return datetime.fromisoformat(texto.replace("Z", "+00:00"))
    except ValueError:
        return None


def leer_sesion(archivo: Path) -> Sesion:
    sesion = Sesion(archivo)
    eventos = list(leer_eventos(archivo))
    for _, evento in eventos:
        if isinstance(evento.get("cwd"), str):
            sesion.carpeta = evento["cwd"]
            break
    actual = Tramo("")
    for tipo, valor, hora, _ in respuestas_unicas(eventos):
        momento = marca(hora)
        if momento:
            sesion.inicio = min(sesion.inicio, momento) if sesion.inicio else momento
            sesion.fin = max(sesion.fin, momento) if sesion.fin else momento
        if tipo == "comando":
            # Un comando del kit o `/clear` abren un tramo; `/model`, `/context` y los demás no.
            if not (valor.startswith("kit-") or valor == "clear"):
                continue
            if actual.respuestas or actual.comando:
                sesion.tramos.append(actual)
            actual = Tramo(valor)
            continue
        if tipo == "persona":
            if actual.respuestas and actual.primer_turno is None:
                actual.primer_turno = actual.contexto_final
                actual.entrada_primer_turno = actual.entrada
            continue
        uso = valor["usage"]
        leido = contexto(uso)
        escrito = int(uso.get("output_tokens") or 0)
        if isinstance(valor.get("model"), str) and not valor["model"].startswith("<"):
            sesion.modelos.add(valor["model"])
        if not sesion.respuestas:
            sesion.contexto_inicial = leido
        sesion.respuestas += 1
        sesion.entrada += leido
        sesion.salida += escrito
        sesion.contexto_maximo = max(sesion.contexto_maximo, leido)
        if not actual.respuestas:
            actual.contexto_inicial = leido
        actual.respuestas += 1
        actual.entrada += leido
        actual.salida += escrito
        actual.contexto_final = leido
    if actual.respuestas or actual.comando:
        sesion.tramos.append(actual)
    carpeta_sub = archivo.with_suffix("") / "subagents"
    if carpeta_sub.is_dir():
        for sub in sorted(carpeta_sub.glob("*.jsonl")):
            sesion.subagentes += 1
            for tipo, valor, _, _ in respuestas_unicas(list(leer_eventos(sub))):
                # Solo las respuestas del subagente: sus mensajes de entrada no son de la persona.
                if tipo == "respuesta":
                    sesion.entrada_subagentes += contexto(valor["usage"])
                    sesion.salida_subagentes += int(valor["usage"].get("output_tokens") or 0)
    return sesion


def reunir(registros: Path, filtro: str, excluir: list[str], desde: date | None, hasta: date | None,
           alias: list[tuple[str, str]] | None = None) -> list[Sesion]:
    filtro_n = os.path.normcase(os.path.normpath(filtro)) if filtro else ""
    sesiones = []
    for archivo in elegir_copias(sorted(registros.glob("*/*.jsonl"))):
        sesion = leer_sesion(archivo)
        if not sesion.respuestas or not sesion.inicio:
            continue
        carpeta = aplicar_alias(sesion.carpeta or archivo.parent.name, alias or [])
        normal = os.path.normcase(os.path.normpath(carpeta))
        if filtro_n and not (normal == filtro_n or normal.startswith(filtro_n + os.sep)):
            continue
        if any(os.path.normcase(t) in normal for t in excluir):
            continue
        dia = sesion.inicio.astimezone().date()
        if (desde and dia < desde) or (hasta and dia > hasta):
            continue
        sesion.carpeta = carpeta
        sesiones.append(sesion)
    return sorted(sesiones, key=lambda s: s.inicio)


def elegir_copias(archivos: list[Path]) -> list[Path]:
    """Una sola copia por sesión. La mudanza de carpetas copia el historial a la carpeta
    nueva con el mismo nombre de archivo; contar ambas duplica horas y tokens. Entre
    copias vale la más grande, porque una sesión seguida tras la mudanza solo crece en la nueva."""
    elegidas: dict[str, Path] = {}
    for archivo in archivos:
        previa = elegidas.get(archivo.stem)
        if previa is None or archivo.stat().st_size > previa.stat().st_size:
            elegidas[archivo.stem] = archivo
    return sorted(elegidas.values())


def carpetas_de_mudanzas() -> list[Path]:
    """Dónde deja el kit el registro de cada mudanza de carpetas."""
    candidatas = [Path(os.environ["LOCALAPPDATA"]) / "KitUniversal" / "mudanzas"] if os.environ.get("LOCALAPPDATA") else []
    candidatas.append(Path.home() / ".kit-universal" / "mudanzas")
    return [c for c in candidatas if c.is_dir()]


def leer_alias(carpetas: list[Path]) -> list[tuple[str, str]]:
    """Pares (carpeta antigua, carpeta nueva) de las mudanzas completas cuyo original se borró.
    Las sesiones anteriores guardan en `cwd` la ruta vieja; con el par se cuentan en la nueva."""
    pares: list[tuple[str, str]] = []
    for carpeta in carpetas:
        for archivo in sorted(carpeta.glob("*/resultado.json")):
            try:
                dato = json.loads(archivo.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if (isinstance(dato, dict) and dato.get("estado") == "COMPLETA" and dato.get("original_borrado") is True
                    and isinstance(dato.get("antes"), str) and isinstance(dato.get("despues"), str)):
                pares.append((dato["antes"], dato["despues"]))
    return pares


def aplicar_alias(carpeta: str, alias: list[tuple[str, str]]) -> str:
    """Cambia el prefijo de una ruta antigua por el de la nueva; si no hay mudanza, la deja igual."""
    normal = os.path.normcase(os.path.normpath(carpeta))
    for antes, despues in alias:
        prefijo = os.path.normcase(os.path.normpath(antes))
        if normal == prefijo:
            return despues
        if normal.startswith(prefijo + os.sep):
            return str(Path(despues) / os.path.normpath(carpeta)[len(os.path.normpath(antes)) + 1:])
    return carpeta


def mil(n: float) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f} M"
    return f"{n / 1000:.0f}k" if n >= 1000 else str(int(n))


def nombre(carpeta: str) -> str:
    return Path(carpeta).name or carpeta


def informar(sesiones: list[Sesion], detalle: bool, larga_mil: int) -> list[str]:
    if not sesiones:
        return ["No hay sesiones con consumo registrado con esos criterios."]
    lineas = ["# Consumo de tokens con Claude Code", ""]
    proyectos: dict[str, list[Sesion]] = {}
    for s in sesiones:
        proyectos.setdefault(os.path.normcase(os.path.normpath(s.carpeta)), []).append(s)
    lineas += ["## Por proyecto", "",
               "| Proyecto | Sesiones | Respuestas | Entrada procesada | Salida | Contexto inicial (mediana) | Contexto máximo | Sesiones largas |",
               "|---|---|---|---|---|---|---|---|"]
    filas = sorted(proyectos.values(), key=lambda g: sum(s.entrada + s.entrada_subagentes for s in g), reverse=True)
    for grupo in filas:
        largas = sum(1 for s in grupo if s.contexto_maximo >= larga_mil * 1000)
        lineas.append(
            f"| {nombre(grupo[0].carpeta)} | {len(grupo)} | {sum(s.respuestas for s in grupo)} "
            f"| {mil(sum(s.entrada + s.entrada_subagentes for s in grupo))} | {mil(sum(s.salida + s.salida_subagentes for s in grupo))} "
            f"| {mil(statistics.median(s.contexto_inicial for s in grupo))} | {mil(max(s.contexto_maximo for s in grupo))} | {largas} |")

    tramos: dict[str, list[Tramo]] = {}
    for s in sesiones:
        for t in s.tramos:
            if t.comando.startswith("kit-") and t.respuestas:
                tramos.setdefault(t.comando, []).append(t)
    if tramos:
        lineas += ["", "## Por comando del kit", "",
                   "Medianas. El tramo va desde que se invoca el comando hasta el comando siguiente (también `/clear`) o el fin de la sesión, e incluye el trabajo que siguió en esa conversación. Lo que sumó el comando es cuánto creció el contexto desde su primera respuesta hasta la que entregó antes del siguiente mensaje de la persona: es lo que leyó para cumplirlo. Si la aplicación compactó la conversación en medio, la cifra sale baja.", "",
                   "| Comando | Veces | Contexto al empezar | Lo que sumó hasta su primera respuesta | Entrada procesada hasta ahí | Tramo completo: respuestas | Tramo completo: entrada procesada | Contexto al terminar el tramo |",
                   "|---|---|---|---|---|---|---|---|"]
        for comando in sorted(tramos):
            g = tramos[comando]
            med = lambda f: statistics.median(f(t) for t in g)
            primeros = [t for t in g if t.primer_turno is not None]
            primer = mil(statistics.median(max(0, t.primer_turno - t.contexto_inicial) for t in primeros)) if primeros else "—"
            hasta = mil(statistics.median(t.entrada_primer_turno for t in primeros)) if primeros else "—"
            lineas.append(f"| `/{comando}` | {len(g)} | {mil(med(lambda t: t.contexto_inicial))} | {primer} | {hasta} "
                          f"| {med(lambda t: t.respuestas):.0f} | {mil(med(lambda t: t.entrada))} | {mil(med(lambda t: t.contexto_final))} |")

    if detalle:
        lineas += ["", "## Por sesión", "",
                   "| Inicio | Proyecto | Comandos | Modelo | Respuestas | Contexto inicial | Contexto máximo | Entrada procesada | Salida | Subagentes |",
                   "|---|---|---|---|---|---|---|---|---|---|"]
        for s in sesiones:
            sub = f"{s.subagentes} ({mil(s.entrada_subagentes)})" if s.subagentes else "—"
            modelos = ", ".join(sorted(m.replace("claude-", "") for m in s.modelos)) or "—"
            marca_larga = " ⚠" if s.contexto_maximo >= larga_mil * 1000 else ""
            lineas.append(f"| {s.inicio.astimezone():%Y-%m-%d %H:%M} | {nombre(s.carpeta)} | {' '.join('/' + c for c in s.comandos) or '—'} "
                          f"| {modelos} | {s.respuestas} | {mil(s.contexto_inicial)} | {mil(s.contexto_maximo)}{marca_larga} "
                          f"| {mil(s.entrada)} | {mil(s.salida)} | {sub} |")
    lineas += ["",
               f"Una sesión es larga si su contexto llega a {larga_mil}k tokens. La entrada procesada incluye la caché, "
               "que cuesta menos que la entrada nueva; no es lo que descuenta el plan, sino cuánto se leyó."]
    return lineas


def informar_actual(sesiones: list[Sesion], carpeta: str, larga_mil: int) -> list[str]:
    """Resumen corto de la sesión más reciente del proyecto, para el cierre: cuánto pesa ya la conversación."""
    propia = os.path.normcase(os.path.normpath(carpeta))
    del_proyecto = [s for s in sesiones if os.path.normcase(os.path.normpath(s.carpeta)) == propia]
    if not del_proyecto:
        return ["CONSUMO: SIN_DATOS", f"nota: no hay sesiones de Claude Code registradas para {carpeta}"]
    s = max(del_proyecto, key=lambda x: x.fin or x.inicio)
    ultimo = s.tramos[-1] if s.tramos else None
    ahora = ultimo.contexto_final if ultimo and ultimo.respuestas else s.contexto_maximo
    estado = "LARGA" if ahora >= larga_mil * 1000 else "EN_RANGO"
    lineas = [f"CONSUMO: {estado}",
              f"sesión: empezó {s.inicio.astimezone():%Y-%m-%d %H:%M}, {s.respuestas} respuestas, modelo {', '.join(sorted(m.replace('claude-', '') for m in s.modelos)) or '—'}",
              f"contexto ahora: {mil(ahora)} tokens (máximo {mil(s.contexto_maximo)}; al empezar {mil(s.contexto_inicial)})",
              f"entrada procesada en la sesión: {mil(s.entrada)}" + (f"; subagentes: {mil(s.entrada_subagentes)}" if s.subagentes else "")]
    lineas.append(f"proyecto entero: {len(del_proyecto)} sesiones, {sum(x.respuestas for x in del_proyecto)} respuestas, "
                  f"entrada procesada {mil(sum(x.entrada for x in del_proyecto))}, salida {mil(sum(x.salida for x in del_proyecto))}")
    if s.comandos:
        lineas.append("comandos del kit: " + " ".join("/" + c for c in s.comandos))
    if estado == "LARGA":
        lineas.append(f"nota: pasó de {larga_mil}k de contexto; cada mensaje más relee todo eso. Conviene seguir en una conversación nueva (`/clear`).")
    else:
        lineas.append("nota: la conversación todavía es corta; igual conviene `/clear` al cambiar de tarea.")
    return lineas


def guardar_csv(sesiones: list[Sesion], salida: Path) -> None:
    with salida.open("w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["inicio", "proyecto", "comandos", "modelos", "respuestas", "contexto_inicial",
                           "contexto_maximo", "entrada_procesada", "salida", "subagentes", "entrada_subagentes", "ruta"])
        for s in sesiones:
            escritor.writerow([s.inicio.astimezone().isoformat(timespec="minutes"), nombre(s.carpeta), " ".join(s.comandos),
                               " ".join(sorted(s.modelos)), s.respuestas, s.contexto_inicial, s.contexto_maximo,
                               s.entrada, s.salida, s.subagentes, s.entrada_subagentes, s.carpeta])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Tokens consumidos con Claude Code por proyecto, sesión y comando del kit.")
    parser.add_argument("--registros", default=str(Path.home() / ".claude" / "projects"),
                        help="Carpeta de registros de Claude Code. Por defecto, la del usuario.")
    parser.add_argument("--raiz", default="", help="Contar solo proyectos dentro de esta carpeta (o esa misma).")
    parser.add_argument("--excluir", action="append", default=[], metavar="TEXTO",
                        help="Omitir proyectos cuya ruta contenga este texto; repetible.")
    parser.add_argument("--desde", type=date.fromisoformat, metavar="AAAA-MM-DD")
    parser.add_argument("--hasta", type=date.fromisoformat, metavar="AAAA-MM-DD")
    parser.add_argument("--dias", type=int, metavar="N", help="Solo los últimos N días, incluido hoy.")
    parser.add_argument("--sesiones", action="store_true", help="Mostrar además cada sesión.")
    parser.add_argument("--larga", type=int, default=LARGA_MIL, metavar="MIL",
                        help=f"Miles de tokens de contexto desde los que una sesión cuenta como larga. Por defecto {LARGA_MIL}.")
    parser.add_argument("--csv", metavar="ARCHIVO", help="Guardar además el detalle por sesión en un CSV.")
    parser.add_argument("--mudanzas", action="append", default=None, metavar="CARPETA",
                        help="Registro de mudanzas del kit, para contar bajo la carpeta nueva las sesiones "
                             "anteriores a una mudanza; repetible. Por defecto, el del usuario.")
    parser.add_argument("--actual", nargs="?", const=".", metavar="CARPETA",
                        help="Solo la sesión más reciente del proyecto de esa carpeta (por defecto, la actual), en pocas líneas.")
    args = parser.parse_args(argv)

    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            if not flujo.isatty() and (flujo.encoding or "").lower().replace("-", "") != "utf8":
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")

    registros = Path(args.registros).expanduser()
    if not registros.is_dir():
        print(f"Error: no existe la carpeta de registros {registros}", file=sys.stderr)
        return 2
    desde = args.desde
    if args.dias:
        desde = date.today() - timedelta(days=args.dias - 1)
    alias = leer_alias([Path(m) for m in args.mudanzas] if args.mudanzas is not None else carpetas_de_mudanzas())
    if args.actual:
        carpeta = str(Path(args.actual).resolve())
        print("\n".join(informar_actual(reunir(registros, carpeta, [], desde, args.hasta, alias), carpeta, args.larga)))
        return 0
    sesiones = reunir(registros, args.raiz, args.excluir, desde, args.hasta, alias)
    print("\n".join(informar(sesiones, args.sesiones, args.larga)))
    if args.csv and sesiones:
        guardar_csv(sesiones, Path(args.csv))
        print(f"\nCSV escrito en {args.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
