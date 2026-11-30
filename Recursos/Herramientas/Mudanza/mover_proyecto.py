"""Mueve un proyecto de carpeta y rehace por código las rutas absolutas escritas en sus archivos.

Mover una carpeta de proyecto no rompe sus enlaces relativos ni su vínculo con el kit, pero sí
las rutas absolutas del equipo que haya escritas en sus archivos. Esta herramienta las
encuentra y las reescribe, en simulación primero. Uso:

    python mover_proyecto.py ANTES DESPUES [--mover] [--aplicar] [--buscar-en CARPETA]
                             [--incluir-historicas] [--forzar] [--proyecto RUTA]

  ANTES, DESPUES  la ruta absoluta actual y la nueva de la carpeta del proyecto.
  --mover         además mueve la carpeta de ANTES a DESPUES (que no debe existir). Solo con
                  --aplicar. Sin esta opción se supone que la carpeta ya se movió, o que se
                  moverá aparte; se revisa la que exista.
  --aplicar       escribe los cambios. Sin esta opción solo muestra qué haría.
  --buscar-en     carpeta con otros proyectos donde buscar, solo para informar, referencias a
                  la ruta antigua. Nunca se escribe en ellos. Se puede repetir.
  --incluir-historicas  reescribe también las carpetas cuyo nombre indica historia o copias
                  (por defecto se dejan intactas: son cortes congelados).
  --forzar        aplica aunque el proyecto tenga cambios sin guardar en Git.
  --proyecto      carpeta donde buscar las rutas, si no es DESPUES ni ANTES.

Qué reescribe: la ruta antigua en sus formas con `\\`, con `/`, con `\\\\` (JSON) y codificada
en un enlace, sin distinguir mayúsculas, solo cuando va seguida de un separador o del final de
una cadena. Una aparición seguida de un espacio y una palabra es ambigua (puede ser el
nombre de otra carpeta) y solo se informa. Conserva los saltos de línea y el BOM de cada
archivo, no toca los binarios ni lo que Git ignora, y exige que Git no tenga cambios sin
guardar, para que la diferencia sea solo esta.

Lo que no está en los archivos y la herramienta solo informa: el historial de Claude Code, que
se guarda por ruta, los accesos directos y las ventanas recientes de VS Code.

Sale con 0 si terminó, con 1 si algo falló al escribir y con 2 si no pudo empezar.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))  # con `python -I`, la carpeta del script no está en la ruta de importación

import enlaces_relativos as er  # noqa: E402

EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
SUFIJOS = {".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".env", ".csv", ".py", ".ps1", ".psm1", ".psd1",
           ".cmd", ".bat", ".sh", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".html", ".css", ".xml", ".code-workspace",
           ".svg", ".rst", ".tex", ".sql", ".php", ".rb", ".go", ".java", ".c", ".h", ".cpp", ".rs", ".vue", ".properties", ".conf"}
TOPE_ARCHIVO = 5 * 1024 * 1024
LIMITE_LINEAS = 30
CARPETA_HISTORICA = re.compile(r"(?i)hist[oó]ric|historial|archiv|congelad|obsolet|_old\b|^old$|preconsolid")
# Después de la ruta debe venir un separador, el cierre de una cadena o un signo de puntuación.
# Un espacio seguido de una palabra puede ser el nombre de otra carpeta y se trata como ambiguo.
SEGUIDA_DE = r"(?=[\\/\"'`)\]}>,;:]|\.(?!\w)|\s*$|\s(?!\w))"


class ErrorDeUso(Exception):
    pass


def normalizar(ruta: str) -> str:
    """La ruta tal como la escribió quien llama, sin barra final y con separadores del sistema."""
    return os.path.normpath(ruta)


NOMBRES_DE_FORMA = ("con \\\\", "con \\", "con /", "codificada")


def variantes(ruta: str) -> list[str]:
    """Las cuatro formas en que una ruta absoluta suele estar escrita, en un orden fijo: con `\\\\`, con `\\`, con `/` y codificada."""
    barras = ruta.replace("\\", "/")
    return [ruta.replace("\\", "\\\\"), ruta, barras, quote(barras, safe="/:")]


def transformaciones(antes: str, despues: str) -> list[tuple[re.Pattern[str], str, str]]:
    """Pares (expresión, reemplazo, nombre de la forma) que llevan cada forma de la ruta antigua a la misma de la nueva.

    Si dos formas de la antigua son iguales (una ruta sin espacios), solo se busca una vez.
    """
    resultado = []
    vistas: set[str] = set()
    for nombre, forma_antes, forma_despues in zip(NOMBRES_DE_FORMA, variantes(antes), variantes(despues)):
        if forma_antes in vistas:
            continue
        vistas.add(forma_antes)
        if nombre.startswith("con \\") and "\\" not in forma_antes:
            nombre = "con /"  # una ruta de macOS o Linux no lleva barras invertidas: la primera forma es la de `/`
        resultado.append((re.compile(re.escape(forma_antes) + SEGUIDA_DE, re.IGNORECASE | re.MULTILINE), forma_despues, nombre))
    return resultado


def ambiguas(antes: str) -> re.Pattern[str]:
    """Apariciones de la ruta antigua seguidas de un espacio y una palabra."""
    formas = "|".join(re.escape(f) for f in dict.fromkeys(variantes(antes)))
    return re.compile(r"(?:" + formas + r")(?= \w)", re.IGNORECASE)


def es_historica(raiz: Path, ruta: Path) -> bool:
    return any(CARPETA_HISTORICA.search(parte) for parte in ruta.relative_to(raiz).parts[:-1])


def git(raiz: Path, *args: str) -> str | None:
    try:
        salida = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True, timeout=30).stdout
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None
    return salida.decode("utf-8", errors="replace")


def es_enlace_o_union(ruta: str) -> bool:
    """Un enlace simbólico o una unión de Windows: apunta a otra parte y nunca se entra en él (podría estar fuera del proyecto)."""
    try:
        st = os.lstat(ruta)
    except OSError:
        return False
    return os.path.islink(ruta) or bool(getattr(st, "st_file_attributes", 0) & 0x400)


def archivos_del_proyecto(raiz: Path) -> list[Path]:
    """Los archivos del proyecto: según Git si lo hay (registrados y nuevos no ignorados), o todos."""
    if (git(raiz, "rev-parse", "--is-inside-work-tree") or "").strip() == "true":
        listado = git(raiz, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
        if listado is not None:
            return sorted(p for p in (raiz / r for r in listado.split("\0") if r) if p.is_file() and not p.is_symlink())
    resultado = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = sorted(d for d in subcarpetas if d not in EXCLUIDAS and not es_enlace_o_union(os.path.join(carpeta, d)))
        resultado += [Path(carpeta) / n for n in sorted(nombres) if not es_enlace_o_union(os.path.join(carpeta, n))]
    return resultado


def es_candidato(ruta: Path) -> bool:
    return ruta.suffix.lower() in SUFIJOS or ruta.name.startswith(".env")


def leer_texto(ruta: Path) -> str | None:
    """El texto del archivo, o None si es binario, ilegible o demasiado grande."""
    try:
        if ruta.stat().st_size > TOPE_ARCHIVO:
            return None
        return ruta.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None


class Plan:
    def __init__(self) -> None:
        self.cambios: dict[Path, tuple[str, int]] = {}  # archivo -> (texto nuevo, apariciones)
        self.formas: dict[str, int] = {}
        self.ambiguas: dict[Path, int] = {}
        self.historicas: dict[Path, int] = {}
        self.no_texto = 0
        self.no_reconocidas: dict[Path, int] = {}  # texto con la ruta antigua y una extensión que no está en SUFIJOS


def reglas_de(antes: str, despues: str, pares: list[tuple[str, str]] | None = None) -> list[tuple[re.Pattern[str], str, str]]:
    """Las transformaciones de ANTES a DESPUES o, si se mueven solo algunos elementos de una carpeta, las de cada par (origen, destino)."""
    resultado = []
    for a, d in pares or [(antes, despues)]:
        resultado += transformaciones(a, d)
    return resultado


def ambiguas_de(antes: str, pares: list[tuple[str, str]] | None = None) -> re.Pattern[str]:
    formas = "|".join(re.escape(f) for a, _ in (pares or [(antes, "")]) for f in dict.fromkeys(variantes(a)))
    return re.compile(r"(?:" + formas + r")(?= \w)", re.IGNORECASE)


def planear(raiz: Path, antes: str, despues: str, incluir_historicas: bool, pares: list[tuple[str, str]] | None = None,
            donde: str = "fija") -> Plan:
    """Lo que hay que reescribir en `raiz`. `donde`: «antes» si sus archivos siguen en su ubicación vieja, «despues» si ya están
    en la nueva, «fija» si no se mueven (un proyecto vecino): de eso depende cómo se recalculan los enlaces relativos."""
    plan = Plan()
    pares_efectivos = pares or [(antes, despues)]
    reglas = reglas_de(antes, despues, pares)
    dudosa = ambiguas_de(antes, pares)
    for ruta in archivos_del_proyecto(raiz):
        if not es_candidato(ruta):
            texto = leer_texto(ruta)
            if texto and "\0" not in texto[:4096]:
                menciones = len(dudosa.findall(texto)) + sum(len(patron.findall(texto)) for patron, _, _ in reglas)
                if menciones:
                    plan.no_reconocidas[ruta] = menciones
            continue
        texto = leer_texto(ruta)
        if texto is None:
            plan.no_texto += 1
            continue
        nuevo, total = texto, 0
        formas_del_archivo: dict[str, int] = {}
        for patron, reemplazo, nombre in reglas:
            nuevo, n = patron.subn(lambda _m, r=reemplazo: r, nuevo)
            if n:
                total += n
                formas_del_archivo[nombre] = n
        nuevo, enlaces = er.reescribir(nuevo, *er.ubicaciones(ruta, donde, pares_efectivos), pares_efectivos,
                                       ruta.suffix.lower() in er.SUFIJOS_CON_RUTAS_SUELTAS)
        if enlaces:
            total += len(enlaces)
            formas_del_archivo["enlace relativo"] = len(enlaces)
        dudas = len(dudosa.findall(texto))
        if dudas:
            plan.ambiguas[ruta] = dudas
        if not total:
            continue
        if not incluir_historicas and es_historica(raiz, ruta):
            plan.historicas[ruta] = total
            continue
        plan.cambios[ruta] = (nuevo, total)
        for nombre, n in formas_del_archivo.items():
            plan.formas[nombre] = plan.formas.get(nombre, 0) + n
    return plan


def codificar_claude(ruta: str) -> str:
    """Cómo guarda Claude Code el historial de una carpeta: cada carácter no alfanumérico pasa a «-».

    Es una convención observada, no documentada.
    """
    return re.sub(r"[^A-Za-z0-9]", "-", ruta)


def lo_que_queda_fuera(antes: str, despues: str, home: Path) -> list[str]:
    lineas = ["Lo que está fuera de los archivos y esta herramienta no toca:"]
    proyectos = home / ".claude" / "projects"
    nombre = codificar_claude(antes)
    existentes = [d for d in (proyectos / nombre, proyectos / (nombre[:1].lower() + nombre[1:])) if d.is_dir()]
    if existentes:
        n = sum(1 for _ in existentes[0].iterdir())
        lineas.append(f"- Historial de Claude Code: existe `{existentes[0]}` ({n} archivos) y queda asociado a la ruta antigua; en la nueva la "
                      "conversación empieza de cero. La continuidad del proyecto está en sus archivos, no ahí.")
    else:
        lineas.append("- Historial de Claude Code: no se encontró uno asociado a la ruta antigua.")
    lineas.append("- Accesos directos: si el proyecto tiene uno en el escritorio, hay que regenerarlo (adaptador de Claude Code, `accesos_directos.ps1`).")
    lineas.append("- Ventanas recientes de VS Code y permisos de confianza de las aplicaciones: apuntan a la ruta antigua; se vuelve a abrir la carpeta.")
    return lineas


def buscar_en_otros(carpetas: list[Path], antes: str, excluir: Path) -> list[str]:
    patron = re.compile("|".join(re.escape(f) for f in dict.fromkeys(variantes(antes))), re.IGNORECASE)
    lineas = []
    for carpeta in carpetas:
        if not carpeta.is_dir():
            raise ErrorDeUso(f"{carpeta} no es una carpeta")
        for proyecto in sorted(p for p in carpeta.iterdir() if p.is_dir() and p.name not in EXCLUIDAS):
            if proyecto.resolve() == excluir.resolve():
                continue
            n = 0
            for ruta in archivos_del_proyecto(proyecto):
                texto = leer_texto(ruta) if es_candidato(ruta) else None
                if texto:
                    n += len(patron.findall(texto))
            if n:
                lineas.append(f"- `{proyecto.name}`: {n} referencias a la ruta antigua (no se tocan; se revisa en su propia sesión)")
    return ["Otros proyectos que mencionan la ruta antigua:"] + lineas if lineas else ["Ningún otro proyecto revisado menciona la ruta antigua."]


def mover(antes: Path, despues: Path) -> None:
    if not antes.is_dir():
        raise ErrorDeUso(f"{antes} no existe o no es una carpeta")
    if despues.exists():
        raise ErrorDeUso(f"{despues} ya existe")
    if not despues.parent.is_dir():
        raise ErrorDeUso(f"la carpeta {despues.parent} no existe")
    if despues == antes or antes in despues.parents:
        raise ErrorDeUso("el destino no puede estar dentro del origen")
    try:
        shutil.move(str(antes), str(despues))
    except OSError as error:
        raise ErrorDeUso(f"no se pudo mover la carpeta (¿hay una ventana o un programa usándola?): {error}") from error


def ejecutar(antes: str, despues: str, hacer_mover: bool, aplicar: bool, incluir_historicas: bool, forzar: bool,
             buscar: list[Path], proyecto: Path | None, home: Path) -> tuple[list[str], int]:
    antes, despues = normalizar(antes), normalizar(despues)
    if not (os.path.isabs(antes) and os.path.isabs(despues)):
        raise ErrorDeUso("ANTES y DESPUES deben ser rutas absolutas")
    if antes.lower() == despues.lower():
        raise ErrorDeUso("ANTES y DESPUES son la misma ruta")
    if hacer_mover and not aplicar:
        raise ErrorDeUso("--mover solo se usa con --aplicar")
    raiz = proyecto or (Path(despues) if Path(despues).is_dir() else Path(antes))
    if not raiz.is_dir():
        raise ErrorDeUso(f"no existe ninguna de las dos carpetas ({antes}, {despues}); use --proyecto")
    if aplicar and not forzar and (git(raiz, "status", "--porcelain") or "").strip():
        raise ErrorDeUso("el proyecto tiene cambios sin guardar en Git; guárdelos antes (o use --forzar)")
    donde = "despues" if er.clave(str(raiz)).startswith(er.clave(despues)) else "antes" if er.clave(str(raiz)).startswith(er.clave(antes)) else "fija"
    plan = planear(raiz, antes, despues, incluir_historicas, None, donde)
    informe = [("Simulación: no se escribió nada. " if not aplicar else "") + f"Proyecto revisado: {raiz}"]
    total = sum(n for _, n in plan.cambios.values())
    informe.append(f"{total} apariciones de la ruta antigua en {len(plan.cambios)} archivos"
                   + (" (" + ", ".join(f"{n} {f}" for f, n in plan.formas.items()) + ")" if plan.formas else "") + ".")
    for ruta, (_, n) in list(plan.cambios.items())[:LIMITE_LINEAS]:
        informe.append(f"  {ruta.relative_to(raiz).as_posix()}: {n}")
    if len(plan.cambios) > LIMITE_LINEAS:
        informe.append(f"  (+{len(plan.cambios) - LIMITE_LINEAS} archivos más)")
    if plan.historicas:
        informe.append(f"{sum(plan.historicas.values())} apariciones en {len(plan.historicas)} archivos de carpetas históricas no se tocan (cortes congelados; --incluir-historicas las reescribe).")
    if plan.ambiguas:
        informe.append(f"{sum(plan.ambiguas.values())} apariciones seguidas de un espacio y una palabra son ambiguas y no se reescriben; revíselas a mano:")
        informe += [f"  {r.relative_to(raiz).as_posix()}: {n}" for r, n in list(plan.ambiguas.items())[:LIMITE_LINEAS]]
    if plan.no_reconocidas:
        informe.append(f"{sum(plan.no_reconocidas.values())} apariciones en {len(plan.no_reconocidas)} archivos de texto con una extensión que la herramienta no reconoce no se reescriben; revíselos a mano:")
        informe += [f"  {r.relative_to(raiz).as_posix()}: {n}" for r, n in list(plan.no_reconocidas.items())[:LIMITE_LINEAS]]
    if plan.no_texto:
        informe.append(f"{plan.no_texto} archivos de texto no se pudieron leer como UTF-8 o pesan más de 5 MB y no se revisaron.")
    fallos = 0
    if aplicar:
        if hacer_mover:
            mover(Path(antes), Path(despues))
            informe.append(f"Carpeta movida: {antes} -> {despues}")
            raiz_nueva = Path(despues)
            plan.cambios = {raiz_nueva / r.relative_to(raiz): v for r, v in plan.cambios.items()}
        for ruta, (nuevo, _) in plan.cambios.items():
            try:
                ruta.write_bytes(nuevo.encode("utf-8"))
            except OSError as error:
                fallos += 1
                informe.append(f"No se pudo escribir {ruta}: {error}")
        informe.append(f"Reescritos {len(plan.cambios) - fallos} archivos." + (f" Fallaron {fallos}." if fallos else ""))
    informe += lo_que_queda_fuera(antes, despues, home)
    if buscar:
        informe += buscar_en_otros(buscar, antes, raiz)
    return informe, 1 if fallos else 0


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("antes")
    a.add_argument("despues")
    a.add_argument("--mover", action="store_true")
    a.add_argument("--aplicar", action="store_true")
    a.add_argument("--buscar-en", action="append", default=[], type=Path)
    a.add_argument("--incluir-historicas", action="store_true")
    a.add_argument("--forzar", action="store_true")
    a.add_argument("--proyecto", type=Path)
    args = a.parse_args(argumentos)
    try:
        informe, codigo = ejecutar(args.antes, args.despues, args.mover, args.aplicar, args.incluir_historicas, args.forzar,
                                   args.buscar_en, args.proyecto, Path.home())
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print("\n".join(informe))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
