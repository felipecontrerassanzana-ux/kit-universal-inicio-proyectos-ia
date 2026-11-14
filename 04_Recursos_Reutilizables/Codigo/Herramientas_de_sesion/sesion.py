"""Herramientas mecánicas del cierre de una sesión, para no gastar a la IA en ellas.

Uso:

    python sesion.py bitacora "Lo que se hizo en la sesión." [--proyecto RUTA] [--simular]
    python sesion.py ubicacion [--proyecto RUTA] [--registrar]
    python sesion.py retomar   [--proyecto RUTA]
    python sesion.py carpeta   [--proyecto RUTA]
    python sesion.py preparar-cierre [--proyecto RUTA] [--sin-cambios]
    python sesion.py cierre    [--proyecto RUTA] [--iniciar] [--sin-cambios] [--consumo]
    python sesion.py estado NUEVO.md [--titulo "frase"] [--historia RUTA] [--proyecto RUTA] [--simular] [--forzar]
    python sesion.py bloqueo   [--colocar] [--proyecto RUTA] [--simular]
    python sesion.py cobertura {retomar,recibir,revisar,adoptar,iniciar} [--proyecto RUTA] [--sesion REGISTRO.jsonl] [--kit RUTA]

ubicacion  dice si el proyecto cambió de lugar desde la última vez que este equipo lo vio
           (NUEVA, IGUAL, COPIA, MOVIDA o SIN_IDENTIDAD) y, con --registrar, guarda su
           ubicación actual en ~/.kit-universal/proyectos.json. Ver estado_proyecto.py.
retomar    lectura mecánica para abrir una sesión, en solo lectura: ubicación, línea de
           estado, estado vigente, Git, tamaños de los documentos, versión del kit y el
           entorno del equipo (WSL, Python, Git, gh, PowerShell, ruff). Ver entorno.py. Si el
           proyecto tiene INDICE.md y alguno no coincide con su carpeta, lo dice en unas líneas
           (`Indices_de_carpeta/indices.py`); si no tiene o están en orden, calla.
carpeta   dice dónde está la carpeta de proyectos del equipo, que el instalador guarda en
           ~/.kit-universal/carpeta_proyectos.txt (SIN_CONFIGURAR, INEXISTENTE, GUARDADA) y,
           si el proyecto existe, si está dentro (DENTRO o FUERA). `retomar` trae lo mismo.
preparar-cierre  el comienzo mecánico de un cierre en una sola llamada (RK-120): pone la marca de cierre
           en curso (salvo con --sin-cambios) y muestra `git status -sb` y `git diff --stat`, en solo lectura.
cierre     verifica el cierre: estado vigente con la fecha de hoy, línea de bitácora de hoy,
           Git sin cambios y sin commits por subir. Sale con 1 si falta algo. Las diferencias de
           los índices de carpeta salen como «aviso:» y no lo hacen incompleto. Con --iniciar
           no verifica: pone la marca de cierre en curso (fuera del proyecto, en
           ~/.kit-universal/cierres/); un cierre completo la retira, y si la sesión muere a
           medias, `retomar` la ve y avisa CIERRE_INTERRUMPIDO con lo que falta. Con --consumo,
           si el cierre sale COMPLETO, agrega las líneas de consumo de la sesión
           (`consumo_por_proyecto.py --actual`); si no se pueden medir, lo dice y no falla.

estado     pone en la memoria el estado vigente que la IA redactó en NUEVO.md y pasa el
           anterior, sin cambiar su texto, a la historia de la memoria con la fecha de hoy:
           al principio del tramo más reciente y del índice si la historia está dividida,
           en su orden si es un archivo, o en la sección «Historia» si va en la misma memoria.
           Rechaza un estado de más de unos 10 KB. Comprueba lo escrito y, si algo no
           coincide, deja los archivos como estaban. Ver escribir_estado.py.
bloqueo    dice si el proyecto tiene la regla de escritura de la pausa; con --colocar la copia
           como .claude/settings.json o la fusiona en el existente, conservando lo que tenga.
           No la retira: eso lo hace la persona al reactivar.

cobertura  compara lo que el comando exige leer (manifiesto `lecturas.json` y sección de inicio de
           AGENTS.md) con lo que la sesión abrió según el registro de Claude Code. COMPLETA sale con 0,
           INCOMPLETA con 1 y la lista de lo que falta, SIN_REGISTRO con 3. Ver cobertura.py.

bitacora   agrega una línea a BITACORA_SESIONES.md con la fecha y la hora de cierre
           leídas del reloj del equipo; nunca se escriben a mano ni se reciben por
           parámetro, porque una hora inventada fue un fallo observado. Si el
           archivo no existe, lo crea junto a MEMORIA_PERSISTENTE.md (o en la raíz
           del proyecto). Conserva los saltos de línea que ya tiene y no toca nada
           más que esa línea nueva al final.

Sale con 0 si escribió (o simuló), y con 2 si no pudo: texto vacío, carpeta
inexistente o un archivo que no termina en una tabla de bitácora.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "Indices_de_carpeta"))

import cobertura  # noqa: E402
import indices  # noqa: E402
import entorno  # noqa: E402
import escribir_estado  # noqa: E402
import estado_kit  # noqa: E402
import estado_proyecto  # noqa: E402

NOMBRE = "BITACORA_SESIONES.md"
CONSUMO = Path(__file__).resolve().parents[2] / "Adaptadores" / "Claude_Code" / "consumo_por_proyecto.py"
EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
ENCABEZADO = (
    "# Bitácora de sesiones\n"
    "\n"
    "Una línea por sesión de trabajo: fecha, hora de cierre y qué se hizo. La duración no se anota.\n"
    "\n"
    "| Fecha | Cierre | Qué se hizo |\n"
    "|---|---|---|\n"
)


class ErrorDeUso(Exception):
    pass


def buscar(raiz: Path, nombre: str) -> Path | None:
    """El archivo con ese nombre más cercano a la raíz del proyecto."""
    encontrados = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = [d for d in subcarpetas if d not in EXCLUIDAS]
        if nombre in nombres:
            encontrados.append(Path(carpeta) / nombre)
    return min(encontrados, key=lambda p: len(p.parts), default=None)


def declarados_en_la_memoria(raiz: Path) -> list[str]:
    """Los requisitos que el proyecto declara con `requiere: …` en el estado vigente de su memoria (RK-162)."""
    raiz, _ = estado_proyecto.raiz_del_proyecto(raiz)
    memoria = estado_proyecto.ubicar_memoria(raiz)
    if not memoria:
        return []
    estado = estado_proyecto.estado_vigente(estado_proyecto.leer(memoria))
    return entorno.requisitos_declarados(estado) if estado else []


def ubicar_bitacora(raiz: Path) -> Path:
    existente = buscar(raiz, NOMBRE)
    if existente:
        return existente
    memoria = estado_proyecto.ubicar_memoria(raiz)
    return (memoria.parent if memoria else raiz) / NOMBRE


def limpiar(texto: str) -> str:
    """Una sola línea, sin saltos y con las barras verticales escapadas para no romper la tabla."""
    una_linea = " ".join(texto.split())
    if not una_linea:
        raise ErrorDeUso("el texto de la bitácora está vacío")
    return una_linea.replace("|", "\\|")


def ya_registrada(archivo: Path, texto: str, ahora: datetime) -> bool:
    """Si la bitácora ya tiene hoy una línea con este mismo texto (un cierre repetido no la duplica)."""
    if not archivo.exists():
        return False
    hoy, limpio = f"{ahora:%Y-%m-%d}", limpiar(texto)
    for l in archivo.read_text(encoding="utf-8").splitlines():
        if l.startswith(f"| {hoy} |") and l.rstrip().endswith(f" | {limpio} |"):
            return True
        m = estado_proyecto.LINEA_DE_BITACORA_EN_LISTA.match(l)
        if m and m.group(1) == hoy and l.rstrip().endswith(" ".join(texto.split())):
            return True
    return False


def agregar(archivo: Path, texto: str, ahora: datetime, simular: bool = False) -> str:
    """Agrega la línea de esta sesión, en el formato que ya usa el archivo (tabla o lista), y devuelve la línea."""
    texto = limpiar(texto)
    linea = f"| {ahora:%Y-%m-%d} | {ahora:%H:%M} | {texto} |"
    if archivo.exists():
        crudo = archivo.read_bytes()
        salto = "\r\n" if b"\r\n" in crudo else "\n"
        contenido = crudo.decode("utf-8")
        ultimas = [l for l in contenido.splitlines() if l.strip()]
        if ultimas and estado_proyecto.LINEA_DE_BITACORA_EN_LISTA.match(ultimas[-1]):
            # Bitácora escrita como lista («- AAAA-MM-DD HH:MM — texto»): se sigue su formato, sin escapar barras.
            linea = f"- {ahora:%Y-%m-%d} {ahora:%H:%M} — {texto.replace(chr(92) + '|', '|')}"
        elif not ultimas or not ultimas[-1].lstrip().startswith("|"):
            raise ErrorDeUso(f"{archivo.name} no termina en una tabla ni en una lista de bitácora; no se tocó")
        if not contenido.endswith(("\n", "\r")):
            contenido += salto
        nuevo = contenido + linea + salto
    else:
        salto = "\n"
        nuevo = ENCABEZADO + linea + "\n"
    if not simular:
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_bytes(nuevo.encode("utf-8"))
    return linea


def preparar_cierre(raiz: Path, marcas: Path, ahora: datetime, sin_cambios: bool) -> list[str]:
    """Lo mecánico con que empieza un cierre: la marca de cierre en curso y lo que Git ve cambiado. Solo escribe la marca."""
    lineas = []
    if sin_cambios:
        lineas.append("MARCA: no se pone (sesión sin cambios materiales)")
    else:
        raiz_marca, _ = estado_proyecto.raiz_del_proyecto(raiz)
        inicio = estado_proyecto.poner_marca(raiz_marca, marcas, ahora)
        lineas.append(f"MARCA: cierre en curso desde {inicio.replace('T', ' ')}; se retira sola cuando `cierre` da COMPLETO")
    if (estado_proyecto.git(raiz, "rev-parse", "--is-inside-work-tree") or "") != "true":
        lineas.append("GIT: no es un repositorio Git (requisito del kit)")
        return lineas
    lineas += ["GIT: git status -sb", estado_proyecto.git(raiz, "status", "-sb") or "(sin salida)",
               "GIT: git diff --stat", estado_proyecto.git(raiz, "diff", "--stat") or "(sin cambios en archivos seguidos)"]
    return lineas


def aplicacion_actual(explicita: str | None = None) -> str:
    """La declaración del adaptador y señales de esta ejecución; nunca registros antiguos ni el modelo."""
    if os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID"):
        return "codex"  # Una señal actual de Codex impide seleccionar registros de Claude.
    return explicita or ("claude-code" if os.environ.get("CLAUDECODE") == "1" else "desconocida")


def registro_actual(raiz: Path, aplicacion: str, registro: Path | None) -> Path | None:
    """Solo el registro declarado por la sesión Claude actual y perteneciente a esta carpeta."""
    if aplicacion != "claude-code" or registro is None or not registro.is_file():
        return None
    try:
        eventos = cobertura.eventos_de(registro)
    except OSError:
        return None
    carpetas = {cobertura.normal(e["cwd"]) for e in eventos if isinstance(e.get("cwd"), str)}
    return registro.resolve() if carpetas == {cobertura.normal(raiz)} else None


def consumo_de_la_sesion(raiz: Path, aplicacion: str = "desconocida", registro: Path | None = None) -> list[str]:
    """Consumo del registro actual explícito y compatible; sin identificación no se mide."""
    if aplicacion == "codex":
        medidor = CONSUMO.parent.parent / "Codex" / "consumo_sesion.py"
        orden = [sys.executable, "-I", str(medidor), "--proyecto", str(raiz),
                 "--avisos-dir", str(Path.home() / ".kit-universal" / "avisos-codex")]
        if registro is not None:
            orden.append(str(registro))
        try:
            resultado = subprocess.run(orden, capture_output=True, timeout=30)
            texto = resultado.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n").strip()
            return ["CONSUMO: CODEX" if resultado.returncode == 0 else "CONSUMO: SIN_DATOS", texto]
        except (OSError, subprocess.TimeoutExpired) as error:
            return ["CONSUMO: SIN_DATOS", str(error)]
    registro = registro_actual(raiz, aplicacion, registro)
    if registro is None:
        return ["CONSUMO: SIN_DATOS", "nota: no hay un registro identificado de esta sesión; no se usa el más reciente de otra sesión o aplicación"]
    if not CONSUMO.is_file():
        return ["CONSUMO: SIN_DATOS", f"nota: no está {CONSUMO.name} junto a esta herramienta"]
    try:
        salida = subprocess.run([sys.executable, "-I", str(CONSUMO), "--registro-actual", str(registro), "--actual", str(raiz)], capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as error:
        return ["CONSUMO: SIN_DATOS", f"nota: no se pudo medir ({error})"]
    texto = salida.stdout.decode("utf-8", errors="replace").strip()
    if salida.returncode != 0 or not texto:
        return ["CONSUMO: SIN_DATOS", "nota: la medición falló o no devolvió nada"]
    return texto.splitlines()


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = analizador.add_subparsers(dest="orden", required=True)
    b = sub.add_parser("bitacora", help="agrega la línea de esta sesión a la bitácora")
    b.add_argument("texto", help="qué se hizo en la sesión, en una frase")
    b.add_argument("--proyecto", type=Path, default=Path.cwd(), help="carpeta del proyecto")
    b.add_argument("--simular", action="store_true", help="mostrar la línea sin escribirla")
    for nombre, ayuda in (("ubicacion", "dice si el proyecto cambió de lugar desde la última vez que el equipo lo vio"),
                          ("retomar", "lectura mecánica para abrir una sesión: ubicación, estado, Git y tamaños"),
                          ("preparar-cierre", "pone la marca de cierre en curso y muestra lo que Git ve cambiado"),
                          ("cierre", "verifica que el cierre de la sesión está completo")):
        o = sub.add_parser(nombre, help=ayuda)
        o.add_argument("--proyecto", type=Path, default=Path.cwd(), help="carpeta del proyecto")
        o.add_argument("--registro", type=Path, default=estado_proyecto.REGISTRO, help="archivo del registro de ubicaciones del equipo")
        o.add_argument("--marcas", type=Path, default=estado_proyecto.MARCAS, help="carpeta de las marcas de cierre en curso del equipo")
        o.add_argument("--carpeta-proyectos", type=Path, default=estado_proyecto.CARPETA_PROYECTOS,
                       help="archivo donde el instalador guarda la carpeta de proyectos del equipo")
        if nombre == "preparar-cierre":
            o.add_argument("--sin-cambios", action="store_true", help="la sesión no tuvo cambios materiales: no se pone la marca")
        if nombre == "cierre":
            o.add_argument("--consumo", action="store_true", help="si el cierre sale COMPLETO, agregar las líneas de consumo de la sesión")
            o.add_argument("--rama-a-proposito", metavar="MOTIVO",
                           help="solo en el kit: acepta cerrar con el kit fuera de su rama principal y deja el motivo en el informe")
            o.add_argument("--iniciar", action="store_true", help="poner la marca de cierre en curso en vez de verificar")
            o.add_argument("--sin-cambios", action="store_true",
                           help="la sesión no tuvo cambios materiales: no exige que el estado vigente lleve la fecha de hoy")
        if nombre == "ubicacion":
            o.add_argument("--registrar", action="store_true", help="guardar la ubicación actual en el registro del equipo")
    p = sub.add_parser("carpeta", help="dice dónde está la carpeta de proyectos del equipo y si el proyecto está dentro")
    p.add_argument("--proyecto", type=Path, default=Path.cwd(), help="carpeta del proyecto, si se quiere saber si está dentro")
    p.add_argument("--carpeta-proyectos", type=Path, default=estado_proyecto.CARPETA_PROYECTOS,
                   help="archivo donde el instalador guarda la carpeta de proyectos del equipo")
    e = sub.add_parser("estado", help="reemplaza el estado vigente de la memoria y pasa el anterior a su historia")
    e.add_argument("nuevo", type=Path, help="archivo con el estado vigente nuevo, encabezado incluido")
    e.add_argument("--titulo", help="título de la entrada de historia (por defecto, «Estado vigente anterior (fecha)»)")
    e.add_argument("--historia", type=Path, help="archivo de historia, si no es el que la memoria enlaza")
    e.add_argument("--forzar", action="store_true", help="aceptar un estado de más de unos 10 KB")
    k = sub.add_parser("bloqueo", help="dice si está el bloqueo de escritura de la pausa y, con --colocar, lo coloca")
    k.add_argument("--colocar", action="store_true", help="copiar o fusionar la regla en .claude/settings.json")
    for o in (e, k):
        o.add_argument("--proyecto", type=Path, default=Path.cwd(), help="carpeta del proyecto")
        o.add_argument("--simular", action="store_true", help="mostrar el resultado sin escribir")
    c = sub.add_parser("cobertura", help="dice si la sesión leyó lo que el comando exige leer")
    c.add_argument("comando", choices=cobertura.COMANDOS, help="comando del kit cuya lectura se comprueba")
    c.add_argument("--proyecto", type=Path, default=Path.cwd(), help="carpeta del proyecto")
    c.add_argument("--sesion", type=Path, help="registro de la sesión Claude actual, identificado por el adaptador; nunca se elige el más reciente")
    c.add_argument("--kit", type=Path, default=cobertura.KIT, help="carpeta del kit")
    for parser in (c, sub.choices["cierre"]):
        parser.add_argument("--aplicacion", choices=("claude-code", "codex", "opencode", "desconocida"),
                            help="aplicación de esta ejecución; no se deduce de los registros ni del modelo")
    sub.choices["cierre"].add_argument("--sesion", type=Path, help="registro de la sesión Claude actual, identificado por el adaptador")
    medidor = sub.add_parser("consumo", help="consulta consumo de la sesión identificada sin cerrar")
    medidor.add_argument("--proyecto", type=Path, default=Path.cwd())
    medidor.add_argument("--aplicacion", choices=("codex", "claude-code", "opencode", "desconocida"))
    medidor.add_argument("--sesion", type=Path)
    sub.choices["retomar"].add_argument("--sin-red", action="store_true",
                                       help="omitir la consulta remota de actualizaciones del kit")
    args = analizador.parse_args(argumentos)
    raiz = args.proyecto.resolve()
    if args.orden == "consumo":
        print("\n".join(consumo_de_la_sesion(raiz, aplicacion_actual(args.aplicacion), args.sesion)))
        return 0
    if args.orden == "carpeta":
        # Sin un proyecto existente (kit-iniciar corre antes de que exista su carpeta) solo dice cuál es la carpeta guardada.
        proyecto = estado_proyecto.raiz_del_proyecto(raiz)[0] if raiz.is_dir() else None
        print("\n".join(estado_proyecto.informe_carpeta_proyectos(proyecto, args.carpeta_proyectos)))
        return 0
    if args.orden == "cobertura":
        try:
            if not raiz.is_dir():
                raise ErrorDeUso(f"{raiz} no es una carpeta")
            raiz, _ = estado_proyecto.raiz_del_proyecto(raiz)
            registro = registro_actual(raiz, aplicacion_actual(args.aplicacion), args.sesion)
            lineas, codigo = cobertura.evaluar(raiz, args.comando, registro, args.kit.resolve())
        except (ErrorDeUso, cobertura.ErrorDeUso, OSError, ValueError) as error:
            print(f"Error: {error}", file=sys.stderr)
            return 2
        print("\n".join(lineas))
        return codigo
    if args.orden in ("estado", "bloqueo"):
        try:
            if not raiz.is_dir():
                raise ErrorDeUso(f"{raiz} no es una carpeta")
            raiz, _ = estado_proyecto.raiz_del_proyecto(raiz)
            if args.orden == "estado":
                if not args.nuevo.is_file():
                    raise ErrorDeUso(f"no existe {args.nuevo}")
                historia = args.historia.resolve() if args.historia else None
                lineas = escribir_estado.reemplazar_estado(raiz, args.nuevo, args.titulo, datetime.now().date(),
                                                           historia, args.forzar, args.simular)
            elif args.colocar:
                lineas = escribir_estado.colocar_bloqueo(raiz, args.simular)
            else:
                puesto, detalle = escribir_estado.estado_del_bloqueo(raiz)
                lineas = [f"BLOQUEO: {'PUESTO' if puesto else 'SIN_BLOQUEO'}", f"nota: {detalle}"]
        except (ErrorDeUso, escribir_estado.ErrorDeEscritura, OSError, UnicodeDecodeError) as error:
            print(f"Error: {error}", file=sys.stderr)
            return 2
        print("\n".join(lineas))
        return 0
    if args.orden != "bitacora":
        try:
            if not raiz.is_dir():
                raise ErrorDeUso(f"{raiz} no es una carpeta")
            hoy = datetime.now().date()
            if args.orden == "ubicacion":
                lineas = estado_proyecto.informe_ubicacion(raiz, args.registro, args.registrar, hoy)
            elif args.orden == "retomar":
                lineas = estado_proyecto.informe_retomar(raiz, args.registro, hoy, args.marcas, args.carpeta_proyectos)
                lineas += ["", "## Versión del kit y sus actualizaciones", "", *estado_kit.informe(sin_red=args.sin_red)]
                lineas_entorno = entorno.informe()
                lineas += ["", "## Entorno disponible", "", *lineas_entorno]
                declarados = declarados_en_la_memoria(raiz)
                if declarados:
                    lineas += ["", "## Requisitos del proyecto frente al entorno", "", *entorno.cruzar_requisitos(declarados, lineas_entorno)]
                de_los_indices = indices.lineas_para_sesion(estado_proyecto.raiz_del_proyecto(raiz)[0])
                if de_los_indices:
                    lineas += ["", "## Índices de carpeta", "", *de_los_indices]
            elif args.orden == "preparar-cierre":
                lineas = preparar_cierre(raiz, args.marcas, datetime.now(), args.sin_cambios)
            elif args.iniciar:
                raiz_marca, _ = estado_proyecto.raiz_del_proyecto(raiz)
                inicio = estado_proyecto.poner_marca(raiz_marca, args.marcas, datetime.now())
                lineas, completo = [f"CIERRE: EN_CURSO desde {inicio.replace('T', ' ')}", "La marca se retira sola cuando `cierre` da COMPLETO."], True
            else:
                lineas, completo = estado_proyecto.informe_cierre(raiz, hoy, args.sin_cambios)
                raiz_marca, _ = estado_proyecto.raiz_del_proyecto(raiz)
                rama = estado_kit.aviso_de_rama(raiz_marca, args.rama_a_proposito or "")
                lineas += rama
                completo = completo and not any(l.startswith("falta:") for l in rama)
                # Los índices de carpeta avisan y no hacen incompleto el cierre (RK-170): la herramienta es nueva.
                lineas += [f"aviso: {l.strip()}" for l in indices.lineas_para_sesion(raiz_marca)]
                if completo and estado_proyecto.retirar_marca(raiz_marca, args.marcas):
                    lineas.append("ok: se retiró la marca de cierre en curso")
                elif not completo and estado_proyecto.anotar_pendientes(
                        raiz_marca, args.marcas, datetime.now(), [l[len("falta: "):] for l in lineas if l.startswith("falta: ")]):
                    lineas.append("La marca queda con estos pendientes: la próxima retoma dirá CIERRE_PENDIENTE, no interrumpido.")
                if completo and args.consumo:
                    lineas += consumo_de_la_sesion(raiz, aplicacion_actual(args.aplicacion), args.sesion)
        except (ErrorDeUso, estado_proyecto.ErrorDeUso) as error:
            print(f"Error: {error}", file=sys.stderr)
            return 2
        print("\n".join(lineas))
        return 0 if args.orden != "cierre" or completo else 1
    try:
        if not raiz.is_dir():
            raise ErrorDeUso(f"{raiz} no es una carpeta")
        archivo = ubicar_bitacora(raiz)
        ahora = datetime.now()
        if ya_registrada(archivo, args.texto, ahora):
            print(f"La bitácora ya tiene hoy una línea con ese texto en {archivo.relative_to(raiz).as_posix()}; no se agregó otra.")
            return 0
        linea = agregar(archivo, args.texto, ahora, args.simular)
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print(("Simulado, no se escribió en " if args.simular else "Agregado a ") + archivo.relative_to(raiz).as_posix() + ":")
    print(linea)
    return 0


if __name__ == "__main__":
    sys.exit(main())
