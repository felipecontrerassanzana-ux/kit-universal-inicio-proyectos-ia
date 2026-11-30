"""Comprueba lecturas de una sesión identificada de Claude Code o Codex.

Lo usa `sesion.py cobertura` (y `sesion.py retomar`, para mostrar la lista). La lista sale del manifiesto
`lecturas.json`, junto a este archivo, y de la sección de inicio del `AGENTS.md` del proyecto. Lo leído sale del
registro que Claude Code guarda de cada sesión en `~/.claude/projects/<carpeta>/<sesión>.jsonl`: las llamadas a la
herramienta Read (exactas: archivo, desde qué línea y cuántas) y, como pista, las órdenes de Bash que muestran un
archivo (`cat`, `sed -n 'a,bp'`, `head`, `leer_seccion.py`). Una búsqueda (`grep`, Grep) no cuenta como lectura.

Codex usa un adaptador de identidad y eventos, separado del consumo: solo resultados atribuibles,
exitosos y sin recortes cuyo texto coincida con el archivo vigente. OpenCode conserva declaración manual.
La herramienta no lee por la IA ni decide qué importa: dice qué falta para que la IA lo lea. Solo lee. Sin registro
compatible, responde SIN_REGISTRO y la cobertura se declara a mano.
El formato del registro es interno de Claude Code y puede cambiar entre versiones; si cambia, esto deja de ver
lecturas y lo dirá como faltas, no como lecturas inventadas.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from dataclasses import dataclass, field
from pathlib import Path

import estado_proyecto as ep
import leer_seccion as ls
import lecturas_shell

KIT = Path(__file__).resolve().parents[3]
MANIFIESTO = Path(__file__).resolve().with_name("lecturas.json")
REGISTROS = Path.home() / ".claude" / "projects"
LIMITE_READ = 2000  # líneas que entrega Read sin límite explícito
OPCIONAL = re.compile(r"consult|no hace falta|no en cada sesi[oó]n|solo si|si hace falta|seg[uú]n la tarea|cuando (la tarea|el encargo)"
                      r"|cuando sean? pertinentes?|si es pertinente|cuando corresponda|si corresponde"
                      r"|\bsi (el cambio|la tarea|el trabajo|el encargo) (toca|lo requiere|lo pide)", re.IGNORECASE)
RUTA_MD = re.compile(r"`([^`\n]+?\.md)`|(?<![\w/.`\\-])([\w][\w./\\-]*\.md)(?![\w`])")
REGISTRO_HISTORICO = re.compile(r"DECISIONES|BITACORA|CHANGELOG|HISTORIA", re.IGNORECASE)
CARPETA_MD = re.compile(r"`([^`\n]+?/)`|\]\((?:<([^>\n]+/)>|([^)\s]+/))\)")
TOPE_CARPETA = 15  # documentos .md que una carpeta citada puede tener para exigirse entera
COMANDOS = ("retomar", "recibir", "revisar", "adoptar", "iniciar")


class ErrorDeUso(Exception):
    pass


@dataclass
class Requisito:
    archivo: Path
    nombre: str
    modo: str  # entero | seccion | estado_vigente | busqueda
    seccion: str | None = None
    obligatorio: bool = True
    origen: str = ""


@dataclass
class Lecturas:
    rangos: dict[str, list[tuple[int, int]]] = field(default_factory=dict)
    busquedas: set[str] = field(default_factory=set)
    sin_rango: set[str] = field(default_factory=set)
    estado_por_retomar: bool = False
    avisos: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- qué hay que leer

def manifiesto() -> dict:
    return json.loads(MANIFIESTO.read_text(encoding="utf-8"))


def nombre_relativo(archivo: Path, raiz: Path, kit: Path) -> str:
    for base, prefijo in ((raiz, ""), (kit, "kit: ")):
        try:
            return prefijo + archivo.resolve().relative_to(base.resolve()).as_posix()
        except ValueError:
            continue
    return archivo.as_posix()


# Enlace Markdown; una ruta con espacios va entre ángulos, como manda el kit: [texto](<carpeta con espacios/X.md>).
ENLACE_MD = re.compile(r"\[([^\]]*)\]\((?:<([^>\n]+)>|([^)\s]+))\)")
# Dónde declara un proyecto su orden de arranque: archivo y encabezados que lo contienen.
FUENTES_DE_ARRANQUE = (("AGENTS.md", r"inicio|comienz|retom"), ("INICIO_PROYECTO.md", r"inicio|inicial|arranque|orden|retom|reanud"))
CARGADOS_POR_LA_APLICACION = ("agents.md", "claude.md")


def lineas_de_arranque(texto: str, patron: str) -> list[str]:
    """Las líneas bajo los encabezados que declaran el arranque. Si ningún encabezado lo declara, las líneas
    que mandan leer («Lee…», «Leer…»), como en un AGENTS.md anterior al kit sin sección de inicio."""
    salida, en_seccion, hubo_seccion = [], False, False
    for linea in texto.split("\n"):
        m = ep.ENCABEZADO.match(linea)
        if m:
            en_seccion = bool(re.search(patron, m.group(2), re.IGNORECASE))
            hubo_seccion = hubo_seccion or en_seccion
            continue
        if en_seccion:
            salida.append(linea)
    if not hubo_seccion:
        salida = [l for l in texto.split("\n") if re.match(r"^\s*(?:[-*]\s+|\d+\.\s+)?Lee(r)?\b", l)]
    return salida


def de_la_carpeta(clausula: str, raiz: Path, nombre: str, obligatorio: bool, salida: list[Requisito]) -> None:
    """«Los tres documentos de `docs/00-gobierno/`», en un elemento de la lista de lectura: la carpeta citada manda leer lo que tiene. Con más de
    TOPE_CARPETA documentos no se exige entera (sería un registro, no una lista de lectura)."""
    for carpeta in CARPETA_MD.finditer(clausula):
        ruta = (carpeta.group(1) or carpeta.group(2) or carpeta.group(3)).strip().replace("\\", "/")
        directorio = raiz / ruta
        if not directorio.is_dir():
            continue
        contenido = sorted(directorio.glob("*.md"))
        if not contenido or len(contenido) > TOPE_CARPETA:
            continue
        for archivo in contenido:
            if archivo.name.lower() in CARGADOS_POR_LA_APLICACION or any(r.archivo == archivo for r in salida):
                continue
            salida.append(Requisito(archivo, nombre_relativo(archivo, raiz, raiz), "entero", None, obligatorio, nombre))


def de_la_seccion_de_inicio(raiz: Path) -> list[Requisito]:
    """Lo que cita el orden de arranque del proyecto (sección de inicio de AGENTS.md y de INICIO_PROYECTO.md),
    con su modo y si es de consulta. Cada cláusula se evalúa por separado: «Leer X. La historia, solo si hace
    falta» deja X obligatorio y la historia de consulta."""
    salida = []
    for nombre, patron in FUENTES_DE_ARRANQUE:
        fuente = raiz / nombre
        if not fuente.is_file():
            continue
        for linea in lineas_de_arranque(ep.leer(fuente), patron):
            es_item = bool(re.match(r"\s*(?:\d+\.|[-*])\s", linea))
            linea = ENLACE_MD.sub(lambda m: f"{m.group(1)} `{m.group(2) or m.group(3)}`", linea)
            previo: Path | None = None
            de_la_clausula_anterior: list[Requisito] = []
            for clausula in re.split(r"(?<=[.;])\s+", linea):
                obligatorio = not OPCIONAL.search(clausula)
                if es_item:
                    de_la_carpeta(clausula, raiz, nombre, obligatorio, salida)
                if not RUTA_MD.search(clausula):
                    # «X: para ubicar otros. No hace falta leerlo entero.»: la aclaración sin ruta va con lo anterior.
                    if not obligatorio:
                        for r in de_la_clausula_anterior:
                            r.obligatorio = False
                    continue
                de_la_clausula_anterior = []
                anterior = 0
                for r in RUTA_MD.finditer(clausula):
                    ruta = (r.group(1) or r.group(2)).strip().replace("\\", "/").split("#", 1)[0]
                    antes = clausula[anterior:r.start()].lower()
                    anterior = r.end()
                    archivo = raiz / ruta
                    if not archivo.is_file() and previo is not None and "/" not in ruta:
                        archivo = previo.parent / ruta  # «carpeta/README.md y REGISTRO.md»: mismo lugar
                        ruta = nombre_relativo(archivo, raiz, raiz)
                    if not archivo.is_file() or archivo.name.lower() in CARGADOS_POR_LA_APLICACION:
                        continue
                    previo = archivo
                    if re.search(r"resumen de(l)?\s*$", antes):
                        modo, seccion = "seccion", "Resumen"
                    elif re.search(r"estado vigente de(l)?\s*(la memoria\s*)?$", antes):
                        modo, seccion = "estado_vigente", None
                    elif re.search(r"\bbusca", clausula[:r.start()].lower()):
                        modo, seccion = "busqueda", None
                    else:
                        modo, seccion = "entero", None
                    requisito = Requisito(archivo, ruta, modo, seccion, obligatorio, nombre)
                    salida.append(requisito)
                    de_la_clausula_anterior.append(requisito)
    return salida


def requisitos(raiz: Path, comando: str, kit: Path = KIT) -> list[Requisito]:
    if comando not in COMANDOS:
        raise ErrorDeUso(f"comando desconocido: {comando} (son {', '.join(COMANDOS)})")
    entrada = manifiesto()[comando]
    lista: list[Requisito] = []
    for item in entrada.get("proyecto", []):
        archivo = ep.ubicar_memoria(raiz) if item.get("memoria") else raiz / item["ruta"]
        if archivo is None:
            # Un proyecto que aún no sigue el kit puede llamar a su memoria de otro modo (ESTADO.md, MEMORIA.md…):
            # no se inventa una falta; se pide declararla.
            lista.append(Requisito(raiz / "MEMORIA_PERSISTENTE.md", "memoria persistente", item["modo"], None, True, "sin_ubicar"))
            continue
        if item.get("si_existe") and not archivo.is_file():
            continue
        lista.append(Requisito(archivo, nombre_relativo(archivo, raiz, kit), item["modo"], item.get("seccion"), True, "manifiesto"))
    for item in entrada.get("kit", []):
        archivo = kit / item["ruta"]
        lista.append(Requisito(archivo, "kit: " + item["ruta"], item["modo"], item.get("seccion"), True, "manifiesto"))
    if entrada.get("seccion_de_inicio"):
        memoria = ep.ubicar_memoria(raiz)
        for r in de_la_seccion_de_inicio(raiz):
            # De la memoria se lee su estado vigente (componente 04); su historia es de consulta.
            if memoria and normal(r.archivo) == normal(memoria) and r.modo == "entero":
                r.modo = "estado_vigente"
            lista.append(r)
    # Sin duplicados; si un archivo se pide entero, sus secciones sobran. Lo obligatorio gana a la consulta.
    unicos: dict[tuple[str, str, str | None], Requisito] = {}
    for r in lista:
        clave = (normal(r.archivo), r.modo, r.seccion)
        if clave in unicos:
            unicos[clave].obligatorio = unicos[clave].obligatorio or r.obligatorio
        else:
            unicos[clave] = r
    enteros = {k[0] for k, r in unicos.items() if r.modo == "entero"}
    final = [r for k, r in unicos.items() if r.modo == "entero" or k[0] not in enteros]
    for r in final:
        if (r.modo == "entero" and r.archivo.is_file() and r.archivo.stat().st_size > ep.TOPE_REGISTRO
                and REGISTRO_HISTORICO.search(r.archivo.name)):
            r.modo = "busqueda"
    return final


def describir(r: Requisito) -> str:
    if r.origen == "sin_ubicar":
        return "memoria persistente: no se ubicó por su nombre ni por la línea de estado; identifícala y lee su corte vigente"
    sin_apartado = r.modo == "estado_vigente" and r.archivo.is_file() and ep.estado_vigente(ep.leer(r.archivo)) is None
    modo = {"entero": "entero", "seccion": f"sección «{r.seccion}»",
            "estado_vigente": "entera: no tiene apartado «Estado vigente»" if sin_apartado else "estado vigente",
            "busqueda": "buscar en él lo que se necesita, no leerlo entero"}[r.modo]
    peso = f" · {ep.kb(r.archivo.stat().st_size)}" if r.archivo.is_file() else " · NO EXISTE"
    return f"`{r.nombre}` ({modo}{peso})" + ("" if r.obligatorio else " · consulta, no obligatorio")


# ---------------------------------------------------------------- qué se leyó

def normal(ruta: Path | str) -> str:
    texto = str(ruta).strip().strip("'\"").replace("\\", "/")
    texto = re.sub(r"^/([a-zA-Z])/", r"\1:/", texto)
    return os.path.normcase(texto).replace("\\", "/").lower()


def ubicar_registro(raiz: Path, registros: Path = REGISTROS, sesion_id: str | None = None) -> Path | None:
    """Utilitario de búsqueda exacta por identificador, sin llamadores productivos.

    No descubre la sesión actual: una carpeta y su fecha no la identifican."""
    if not sesion_id or Path(sesion_id).name != sesion_id or sesion_id in (".", ".."):
        return None
    clave = re.sub(r"[^A-Za-z0-9]", "-", str(raiz)).lower()
    if not registros.is_dir():
        return None
    archivos = [a for d in registros.iterdir() if d.is_dir() and d.name.lower() == clave for a in d.glob("*.jsonl")]
    return next((a for a in archivos if a.stem == sesion_id), None)


def eventos_de(archivo: Path) -> list[dict]:
    salida = []
    for linea in archivo.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            evento = json.loads(linea)
        except ValueError:
            continue
        if isinstance(evento, dict):
            salida.append(evento)
    return salida


def texto_de(evento: dict) -> str:
    contenido = (evento.get("message") or {}).get("content")
    if isinstance(contenido, str):
        return contenido
    if isinstance(contenido, list):
        return " ".join(b.get("text", "") for b in contenido if isinstance(b, dict) and b.get("type") == "text")
    return ""


def desde_el_comando(eventos: list[dict], comando: str) -> list[dict]:
    """Los eventos desde la última vez que se invocó el comando; si no se invocó, todos."""
    etiqueta, escrito = f"<command-name>/kit-{comando}</command-name>", f"/kit-{comando}"
    for i in range(len(eventos) - 1, -1, -1):
        if eventos[i].get("type") != "user":
            continue
        texto = texto_de(eventos[i])
        if etiqueta in texto or texto.lstrip().startswith(escrito):
            return eventos[i:]
    return eventos


def herramientas(eventos: list[dict]) -> list[tuple[str, dict]]:
    """(nombre, entrada) de cada llamada a una herramienta que no terminó en error."""
    errores, terminadas = set(), set()
    for e in eventos:
        contenido = (e.get("message") or {}).get("content")
        if isinstance(contenido, list):
            for b in contenido:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    terminadas.add(b.get("tool_use_id"))
                    if b.get("is_error"):
                        errores.add(b.get("tool_use_id"))
    salida = []
    for e in eventos:
        contenido = (e.get("message") or {}).get("content")
        if e.get("type") != "assistant" or not isinstance(contenido, list):
            continue
        for b in contenido:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("id") in terminadas and b.get("id") not in errores:
                salida.append((b.get("name", ""), b.get("input") or {}))
    return salida


ASIGNACION = re.compile(r"(?:^|[;&\n])[ \t]*([A-Za-z_]\w*)=(\"[^\"\n]*\"|'[^'\n]*'|[^\s;&|\"']*)")
BUCLE_FOR = re.compile(r"\bfor[ \t]+([A-Za-z_]\w*)[ \t]+in[ \t]+(.+?)[ \t]*;[ \t]*do[ \t]+(.*?)[ \t]*;[ \t]*done\b", re.DOTALL)
VALOR_LISTA = re.compile(r"\"[^\"]*\"|'[^']*'|[^\s\"']+")


def _sin_comillas(valor: str) -> str:
    return valor[1:-1] if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'" else valor


def _sustituir(texto: str, variables: dict[str, str]) -> str:
    for nombre, valor in variables.items():
        texto = re.sub(r"\$\{" + re.escape(nombre) + r"\}|\$" + re.escape(nombre) + r"(?!\w)", lambda _m, v=valor: v, texto)
    return texto


def expandir_variables(orden: str) -> str:
    """Una orden de shell con variables simples (`L=ruta; python "$L" ...`) o un bucle `for s in a b; do ...; done`,
    escrita con los valores a la vista, para reconocer qué archivo lee. No ejecuta nada ni entiende `$(...)`."""
    variables: dict[str, str] = {}
    for m in ASIGNACION.finditer(orden):
        variables[m.group(1)] = _sustituir(_sin_comillas(m.group(2)), variables)
    texto = _sustituir(orden, variables)

    def desplegar(m: re.Match[str]) -> str:
        valores = [_sin_comillas(v) for v in VALOR_LISTA.findall(m.group(2))]
        return " ; ".join(_sustituir(m.group(3), {m.group(1): v}) for v in valores)

    return BUCLE_FOR.sub(desplegar, texto)


def segmentos(orden: str) -> list[list[str]]:
    partes = []
    for trozo in re.split(r"&&|\|\||;|\||\n", expandir_variables(orden)):
        try:
            fichas = shlex.split(trozo, posix=True)
        except ValueError:
            fichas = trozo.split()
        if fichas:
            partes.append(fichas)
    return partes


def lecturas(eventos: list[dict], requeridos: list[Requisito]) -> Lecturas:
    resultado = Lecturas()

    def archivo_de(token: str) -> Requisito | None:
        t = normal(token)
        if not t.endswith(".md"):
            return None
        t_rel = re.sub(r"^(\./|\.\./)+", "", t)
        for r in requeridos:
            a = normal(r.archivo.resolve())
            if t == a or ("/" in t_rel and a.endswith("/" + t_rel)) or (t_rel == a.rsplit("/", 1)[-1] and t_rel != "readme.md"):
                return r
        return None

    def anotar(r: Requisito, desde: int, hasta: int) -> None:
        resultado.rangos.setdefault(normal(r.archivo), []).append((desde, hasta))

    for nombre, entrada in herramientas(eventos):
        if nombre == "Read":
            r = archivo_de(str(entrada.get("file_path", "")))
            if r:
                desde = max(int(entrada.get("offset") or 1), 1)
                anotar(r, desde, desde + int(entrada.get("limit") or LIMITE_READ) - 1)
        elif nombre == "Grep":
            r = archivo_de(str(entrada.get("path", "")))
            if r:
                resultado.busquedas.add(normal(r.archivo))
        elif nombre == "Bash" or nombre == "PowerShell":
            orden = str(entrada.get("command", ""))
            # No partir una tubería y acreditar su primer comando como lectura entera.
            # Las variantes no reconocidas quedan sin acreditar, con aviso explícito.
            if "|" in orden or re.search(r"(?i)\bget-content\b", orden):
                try:
                    # Las pruebas Claude históricas usan rutas relativas al proyecto;
                    # aquí se resuelve solo frente a cada requisito, sin ejecutar el shell.
                    directorio = next((r.archivo.parent for r in requeridos if r.archivo.name.lower() == "agents.md"), Path.cwd())
                    p = lecturas_shell.plan(orden, directorio)
                    r = next((r for r in requeridos if normal(r.archivo.resolve()) == normal(p.archivo)), None)
                    if r and p.hasta >= p.desde:
                        anotar(r, p.desde, p.hasta)
                except (OSError, ValueError, ls.ErrorDeUso) as error:
                    resultado.avisos.append(f"lectura shell no acreditada: {error}")
                continue
            for fichas in segmentos(orden):
                programa = Path(fichas[0]).name.lower()
                argumentos = [f for f in fichas[1:] if not f.startswith("-")]
                if programa in ("cat", "type", "get-content"):
                    for f in argumentos:
                        r = archivo_de(f)
                        if r:
                            anotar(r, 1, 10 ** 9)
                elif programa == "sed":
                    rango = next((re.match(r"^(\d+),(\d+)p$", f) for f in fichas if re.match(r"^(\d+),(\d+)p$", f)), None)
                    for f in argumentos:
                        r = archivo_de(f)
                        if r and rango:
                            anotar(r, int(rango.group(1)), int(rango.group(2)))
                        elif r:
                            resultado.sin_rango.add(normal(r.archivo))
                elif programa == "head":
                    n = next((int(re.sub(r"\D", "", f)) for i, f in enumerate(fichas) if re.match(r"^-n?\d+$", f)), None)
                    if n is None and "-n" in fichas:
                        k = fichas.index("-n")
                        n = int(fichas[k + 1]) if k + 1 < len(fichas) and fichas[k + 1].isdigit() else None
                    for f in argumentos:
                        r = archivo_de(f)
                        if r:
                            anotar(r, 1, n or 10)
                elif programa in ("grep", "rg", "select-string"):
                    for f in argumentos:
                        r = archivo_de(f)
                        if r:
                            resultado.busquedas.add(normal(r.archivo))
                elif programa.startswith("python"):
                    guion = next((f for f in fichas[1:] if f.endswith(".py")), "")
                    resto = fichas[fichas.index(guion) + 1:] if guion else []
                    if guion.endswith("leer_seccion.py") and resto and "--listar" not in resto:
                        r = archivo_de(resto[0])
                        if r and r.archivo.is_file():
                            lineas = ep.leer(r.archivo).replace("\r\n", "\n").split("\n")
                            lista = ls.encabezados(lineas)
                            for titulo in resto[1:]:
                                try:
                                    k = ls.buscar(lista, titulo)
                                except ls.ErrorDeUso:
                                    continue
                                anotar(r, lista[k][0] + 1, ls.fin_de(lineas, lista, k))
                    elif guion.endswith("sesion.py") and resto[:1] == ["retomar"]:
                        resultado.estado_por_retomar = True
    return resultado


def lecturas_codex(raiz: Path, comando: str, registro: Path, requeridos: list[Requisito]) -> Lecturas:
    sys.path.insert(0, str(KIT / "04_Recursos_Reutilizables/Adaptadores/Codex"))
    import sesion_codex
    import cobertura_codex
    identidad = os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID")
    eventos = sesion_codex.validar(registro, identidad, raiz)
    ejecuciones, avisos = cobertura_codex.ejecuciones(eventos, comando)
    resultado = Lecturas(avisos=avisos)
    for ejecucion in ejecuciones:
        try:
            workdir = ejecucion.get("workdir", str(raiz))
            if not isinstance(workdir, str):
                raise ValueError("directorio de ejecución incompatible")
            directorio = Path(workdir)
            if not directorio.is_absolute():
                directorio = raiz / directorio
            p = lecturas_shell.plan(ejecucion["cmd"], directorio)
            r = next((r for r in requeridos if sesion_codex.normal(r.archivo.resolve()) == sesion_codex.normal(p.archivo)), None)
            if r and not lecturas_shell.contenido_entregado(p, ejecucion["output"]):
                raise ValueError("el texto entregado no coincide con el rango vigente; posible recorte o cambio posterior")
            if r and p.hasta >= p.desde:
                resultado.rangos.setdefault(normal(r.archivo), []).append((p.desde, p.hasta))
        except (OSError, ValueError, ls.ErrorDeUso) as error:
            resultado.avisos.append(f"lectura shell no acreditada: {error}")
    return resultado


# ---------------------------------------------------------------- comparación

def cargado_por_la_aplicacion(raiz: Path, archivo: Path) -> bool:
    """Si Claude Code ya lo tiene en contexto: el `CLAUDE.md` de la raíz lo importa con una línea `@ruta`."""
    claude = raiz / "CLAUDE.md"
    if not claude.is_file():
        return False
    for linea in ep.leer(claude).split("\n"):
        m = re.match(r"^\s*@(\S+\.md)\s*$", linea)
        if m and normal((raiz / m.group(1)).resolve()) == normal(archivo.resolve()):
            return True
    return False


def rango_requerido(r: Requisito) -> tuple[int, int] | None:
    lineas = ep.leer(r.archivo).replace("\r\n", "\n").split("\n")
    total = len(lineas) - (1 if lineas and lineas[-1] == "" else 0)
    if r.modo == "entero":
        return 1, max(total, 1)
    if r.modo == "seccion":
        lista = ls.encabezados(lineas)
        k = ls.buscar(lista, r.seccion or "")
        fin = ls.fin_de(lineas, lista, k)
        while fin > lista[k][0] + 1 and not lineas[fin - 1].strip():
            fin -= 1
        return lista[k][0] + 1, fin
    if r.modo == "estado_vigente":
        for i, linea in enumerate(lineas):
            m = ep.ENCABEZADO.match(linea)
            if m and "estado vigente" in m.group(2).lower():
                nivel, fin = len(m.group(1)), len(lineas)
                for j in range(i + 1, len(lineas)):
                    s = ep.ENCABEZADO.match(lineas[j])
                    if s and len(s.group(1)) <= nivel:
                        fin = j
                        break
                while fin > i + 1 and not lineas[fin - 1].strip():
                    fin -= 1
                return i + 1, fin
        # Memoria anterior al formato del kit, sin apartado «Estado vigente»: el corte es toda la memoria.
        return 1, max(total, 1)
    return None


def faltantes(necesario: tuple[int, int], leidos: list[tuple[int, int]]) -> list[tuple[int, int]]:
    desde, hasta = necesario
    huecos, cursor = [], desde
    for a, b in sorted(leidos):
        if b < cursor:
            continue
        if a > hasta:
            break
        if a > cursor:
            huecos.append((cursor, min(a - 1, hasta)))
        cursor = max(cursor, b + 1)
        if cursor > hasta:
            break
    if cursor <= hasta:
        huecos.append((cursor, hasta))
    return huecos


def evaluar(raiz: Path, comando: str, registro: Path | None, kit: Path = KIT,
            aplicacion: str = "claude-code", motivo: str | None = None) -> tuple[list[str], int]:
    """(líneas del informe, código): 0 completa, 1 incompleta, 3 sin registro."""
    if comando == "iniciar" and any(p.is_file() for p in (raiz / "00_INICIADOR_PARA_ORQUESTADOR.md", raiz / "Inicio/INICIADOR.md")):
        return [f"proyecto_evaluado: {raiz.resolve()}", "Error: iniciar se evalúa desde el proyecto, nunca desde el kit"], 2
    lista = requisitos(raiz, comando, kit)
    if aplicacion not in ("claude-code", "codex"):
        registro, motivo = None, "Aplicación sin lector compatible; declara lectura manual"
    if registro is None or not registro.is_file():
        return (["COBERTURA: SIN_REGISTRO", f"proyecto_evaluado: {raiz.resolve()}",
                 *([f"motivo: {motivo}"] if motivo else []),
                 "nota: no hay registro identificado de esta sesión compatible con la comprobación; declara a mano qué leíste entero, qué en parte y qué no. No se seleccionan registros antiguos por carpeta o fecha.",
                 "Lo que hay que leer:"] + [f"- {describir(r)}" for r in lista]), 3
    if aplicacion == "codex":
        try:
            leido = lecturas_codex(raiz, comando, registro, lista)
        except (OSError, ValueError) as error:
            return evaluar(raiz, comando, None, kit, aplicacion, str(error))
    else:
        leido = lecturas(desde_el_comando(eventos_de(registro), comando), lista)
    hechos, faltas, consultas, avisos = [], [], [], []
    for r in lista:
        etiqueta = describir(r)
        if r.origen == "sin_ubicar":
            avisos.append("no se ubicó la memoria persistente por código (ni la que nombra la línea de estado ni "
                          "`MEMORIA_PERSISTENTE.md`); si el proyecto la llama de otro modo, declara en el informe qué leíste de ella")
            continue
        if not r.archivo.is_file():
            (faltas if r.obligatorio else consultas).append(f"{etiqueta}: el archivo no existe")
            continue
        clave = normal(r.archivo)
        if aplicacion == "claude-code" and r.modo == "entero" and cargado_por_la_aplicacion(raiz, r.archivo):
            hechos.append(etiqueta + ": lo carga Claude Code al abrir la sesión (`CLAUDE.md` lo importa)")
            continue
        if r.modo == "busqueda":
            ok = clave in leido.busquedas or clave in leido.rangos
            (hechos if ok else (faltas if r.obligatorio else consultas)).append(etiqueta + ("" if ok else ": sin búsqueda ni lectura"))
            continue
        if r.modo == "estado_vigente" and leido.estado_por_retomar:
            texto_estado = ep.estado_vigente(ep.leer(r.archivo))
            if texto_estado is not None and len(texto_estado.encode("utf-8")) <= ep.MOSTRAR_ESTADO:
                hechos.append(etiqueta + ": mostrado entero por `sesion.py retomar`")
                continue
        try:
            necesario = rango_requerido(r)
        except (ErrorDeUso, ls.ErrorDeUso) as error:
            faltas.append(f"{etiqueta}: {error}")
            continue
        huecos = faltantes(necesario, leido.rangos.get(clave, []))
        if not huecos:
            hechos.append(etiqueta)
            continue
        total = necesario[1] - necesario[0] + 1
        sin_leer = sum(b - a + 1 for a, b in huecos)
        detalle = f"faltan {sin_leer} de {total} líneas ({', '.join(f'{a}-{b}' for a, b in huecos[:6])}{'…' if len(huecos) > 6 else ''})"
        if clave in leido.sin_rango:
            detalle += "; hubo una lectura con `sed` sin rango de líneas, que no se puede contar"
        (faltas if r.obligatorio else consultas).append(f"{etiqueta}: {detalle}")
    completa = not faltas
    salida = [f"COBERTURA: {'COMPLETA' if completa else 'INCOMPLETA'} ({comando})", f"proyecto_evaluado: {raiz.resolve()}", f"registro: {registro}"]
    salida += ([f"ok: {h}" for h in hechos] + [f"falta: {f}" for f in faltas] + [f"consulta sin leer: {c}" for c in consultas]
               + [f"aviso: {a}" for a in avisos + leido.avisos])
    if not completa:
        salida.append("Lee lo que falta, entero o desde la línea que indica con una lectura verificable, y vuelve a ejecutar esta orden antes de informar.")
    return salida, 0 if completa else 1
