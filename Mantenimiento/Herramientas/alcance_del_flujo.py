"""Selecciona y ejecuta las pruebas locales del mantenimiento (DK-069, RK-144).

Uso: python -I Mantenimiento/Herramientas/alcance_del_flujo.py todos --local --explicar
     python -I Mantenimiento/Herramientas/alcance_del_flujo.py todos --local --prueba RUTA[::CLASE.METODO] --correr --motivo "riesgo y cobertura"

GRUPO: documentos, mudanza, sesion, powershell, demas, todos, analisis o plan. Las pruebas de Python se ejecutan con
unittest; PowerShell se comprueba en PowerShell 7 y Windows PowerShell 5.1. Sin --correr solo muestra la selección.
--resumen ARCHIVO guarda el resumen Markdown. plan y el modo sin --local se conservan por compatibilidad con el
flujo antiguo, desactivado; no ejecutan ni autorizan acciones remotas.

--local compara el árbol de trabajo con la última corrida local en verde, por contenido; sin marca válida compara
con origin/main. --base X solo compara con esa base y no deja marca. Los cambios de .gitattributes requieren una
copia nueva local para comprobar los bytes descargados. El YAML remoto se inspecciona en local, sin ejecutarlo.

Cómo se elige, por herramienta (una carpeta con `pruebas/` que tiene `test_*.py` o `probar-*.ps1`):

- Un archivo pertenece a la herramienta más profunda que lo contiene. Si cambia su código, corren sus pruebas y las de
  las herramientas que dependen de ella (DEPENDENCIAS), también de forma transitiva. Si cambian solo sus pruebas, corren
  solo esos archivos (test_*.py o probar-*.ps1). --prueba permite concretar clase o método; --motivo es obligatorio
  al correr. Una selección explícita no deja marca verde global ni acredita cobertura de lo omitido.
- Un archivo que no es código propone solo las pruebas que lo leen con un contrato ejecutable (SKILL.md y YAML).
  Una anotación de Markdown no activa la conversión global del visor: solo si el cambio afecta formato o comportamiento
  se elige su comprobación pertinente. Los enlaces y versiones se verifican con el comprobador, sin suites por rutina.
  SIN_PRUEBAS son archivos sin pruebas propias (solo el análisis), entre ellos `.gitignore`, que no cambia lo que se
  descarga ni lo lee ninguna prueba.
- Todo corre con --todo, si cambia un archivo sin herramienta conocida o si Git no puede dar la diferencia.
  El modo antiguo sin --local conserva su selección completa para archivos que exigen una copia nueva.

DEPENDENCIAS se declara a mano, pero no puede envejecer en silencio: `referencias_entre_herramientas` encuentra en el
código las referencias en ejecución de una herramienta a otra (un `import` o una constante sin espacios que nombra su
carpeta o uno de sus archivos) y una prueba falla si alguna no está declarada o justificada en REFERENCIAS_SIN_DEPENDENCIA.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

CLAUDE_CODE = "04_Recursos_Reutilizables/Adaptadores/Claude_Code"
COMANDOS = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit"
SESION = "04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion"
INSTALADOR = "04_Recursos_Reutilizables/Codigo/Instalador_del_kit"
MUDANZA = "04_Recursos_Reutilizables/Codigo/Mover_proyecto"
NUCLEO = "04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows"
VERIFICADOR = "04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto"
INDICES = "04_Recursos_Reutilizables/Codigo/Indices_de_carpeta"
TRANSCRIPCION = "04_Recursos_Reutilizables/Codigo/Transcripcion"
BANCO = "Mantenimiento/Banco_de_pruebas"

# Herramienta que depende -> {prefijo de lo que usa: por qué}. Un prefijo que es una herramienta entera cuenta solo su
# código (no sus documentos ni sus pruebas) y se propaga: si cambia algo de lo que ella depende, también corre quien
# depende de ella. Un prefijo que es un archivo cuenta solo ese archivo.
DEPENDENCIAS: dict[str, dict[str, str]] = {
    COMANDOS: {
        "04_Recursos_Reutilizables/Adaptadores/Codex": "entorno_compat.py repara referencias de hooks.json existentes y exige sus destinos en esta copia",
    },
    "Mantenimiento/Herramientas": {SESION + "/tramos_registro.py": "unidad.py y comprobar_kit.py comparten el selector tramos_registro.py"},
    SESION: {
        MUDANZA: "estado_proyecto.py importa restos_de_ruta.py y llama a mover_proyecto.py (auditoría `restos:` de la retoma)",
        "04_Recursos_Reutilizables/Adaptadores/Codex": "sesion.py y cobertura.py usan identidad, consumo y eventos Codex",
        CLAUDE_CODE: "sesion.py ejecuta consumo_por_proyecto.py en el cierre y escribir_estado.py lee pausa.settings.json",
        INDICES: "sesion.py importa indices.py para el bloque de la retoma y el aviso del cierre (RK-170)",
        TRANSCRIPCION: "entorno.py repite la regla de la carpeta del entorno de transcribir.py y test_entorno.py las contrasta (RK-183)",
    },
    BANCO: {
        VERIFICADOR: "copiar_proyecto.py importa verificar_proyecto",
        SESION: "lanzar_prueba.py ejecuta `sesion.py cobertura`",
    },
    MUDANZA: {
        "04_Recursos_Reutilizables/Adaptadores/Codex": "mover_carpeta.py conserva y repara rutas de hooks.json del adaptador",
        COMANDOS + "/instalar.py": "mover_carpeta.py ejecuta instalar.py para reinstalar los comandos tras la mudanza",
    },
    INSTALADOR: {
        "04_Recursos_Reutilizables/Adaptadores/Codex": "documentos.ps1 muestra las guías y los modelos del adaptador Codex",
        NUCLEO: "el instalador corre sobre el motor y los módulos del núcleo recuperable",
        COMANDOS + "/instalar.py": "los pasos y el mantenimiento ejecutan instalar.py",
        CLAUDE_CODE: "el paso de accesos usa accesos_directos.ps1 y tiempo_por_proyecto.py",
        MUDANZA: "la pestaña «Mover carpeta» ejecuta mover_carpeta.py",
    },
}

HERRAMIENTAS_DEL_MANTENIMIENTO = "Mantenimiento/Herramientas"
FLUJO = ".github/workflows/"

# Entradas no ejecutables con contrato probado: herramienta -> [(prefijo, archivo de prueba o vacío para carpeta, por qué)].
# Los registros Markdown no son por sí solos un riesgo del visor. Una revisión explícita puede elegir probar-guias.ps1
# si el cambio de formato o del visor la justifica, en ambos intérpretes de PowerShell.
ARCHIVOS_QUE_LEEN_LAS_PRUEBAS: dict[str, tuple[tuple[str, str, str], ...]] = {
    COMANDOS: ((COMANDOS + "/skills/", "", "test_instalar.py instala los SKILL.md reales y comprueba su texto"),),
    HERRAMIENTAS_DEL_MANTENIMIENTO: ((FLUJO, "test_alcance_del_flujo.py", "test_alcance_del_flujo.py contrasta el flujo con las opciones y la salida "
                                                 "de esta herramienta"),),
}

# Mapa acotado auditado en RK-165. Fuera de él se conserva la selección conservadora por herramienta;
# --prueba permite precisarla tras razonar el riesgo, sin acreditar una corrida global.
PRUEBAS_POR_ARCHIVO = {
    HERRAMIENTAS_DEL_MANTENIMIENTO + "/alcance_del_flujo.py": "test_alcance_del_flujo.py",
}

# Archivos que no pertenecen a una herramienta y pertenecen a una (un lanzador en la raíz).
DE_UNA_HERRAMIENTA: dict[str, str] = {"Instalador del kit.cmd": INSTALADOR}

# Archivos sin pruebas propias: no corren pruebas (el análisis estático sí, si son código). `.gitignore` no cambia los
# archivos que se descargan ni lo lee ninguna prueba (las que usan `--exclude-standard` arman su propio `.gitignore`); si
# deja ver o esconde un archivo, ese archivo aparece en la diferencia y se elige por sí mismo.
SIN_PRUEBAS = ("LICENSE", "ruff.toml", ".gitignore", "04_Recursos_Reutilizables/Imagenes/generar_diagramas.py")

# Referencias de una herramienta a otra que no son una dependencia en ejecución: archivo -> por qué.
REFERENCIAS_SIN_DEPENDENCIA: dict[str, str] = {
    "Mantenimiento/Herramientas/alcance_del_flujo.py": "nombra las carpetas de las herramientas para clasificarlas",
    "Mantenimiento/Herramientas/pruebas/test_alcance_del_flujo.py": "usa rutas de las herramientas como datos de prueba",
    "Mantenimiento/Herramientas/comprobar_kit.py": "el comprobador de coherencia lee los comandos y la configuración del analizador "
                                                   "en el árbol real; corre siempre, en todo cambio",
    "Mantenimiento/Herramientas/pruebas/test_comprobar_kit.py": "arma la carpeta de los comandos en un árbol temporal",
}

# Nombre histórico conservado por compatibilidad. DK-069: no se ejecuta en GitHub; .gitattributes se comprueba
# en una copia nueva local y el YAML conservado se inspecciona mediante sus pruebas locales.
SOLO_EN_GITHUB = (FLUJO, ".gitattributes")
EXTENSIONES_DE_DOCUMENTO = (".md", ".png", ".svg", ".txt")
EXTENSIONES_DE_POWERSHELL = (".ps1", ".psm1", ".psd1")  # lo que mira el analizador de PowerShell (Windows); ruff corre siempre, en Linux
GRUPOS = ("documentos", "mudanza", "sesion", "powershell", "demas")
GRUPO_SESION = (SESION, VERIFICADOR)
INTERPRETES_DE_POWERSHELL = ("pwsh", "powershell.exe")


# --- Qué hay en el kit ----------------------------------------------------------------------------------------------

def carpetas_de_pruebas(raiz: Path) -> dict[str, str]:
    """Las carpetas `pruebas/` del kit -> 'python' (tienen `test_*.py`) o 'powershell' (tienen `probar-*.ps1`)."""
    tipos: dict[str, str] = {}
    for patron, tipo in (("probar-*.ps1", "powershell"), ("test_*.py", "python")):
        for p in raiz.rglob(patron):
            if ".git" not in p.parts and p.parent.name == "pruebas":
                tipos[p.parent.relative_to(raiz).as_posix()] = tipo  # si tuviera los dos, manda Python (la prueba lo impide)
    return dict(sorted(tipos.items()))


def herramienta_de_carpeta(carpeta: str) -> str:
    return carpeta.rsplit("/pruebas", 1)[0]


def herramienta_de(ruta: str, herramientas: list[str]) -> str | None:
    """La herramienta más profunda que contiene la ruta, o None."""
    if ruta in DE_UNA_HERRAMIENTA:
        return DE_UNA_HERRAMIENTA[ruta]
    candidatas = [h for h in herramientas if ruta.startswith(h + "/")]
    return max(candidatas, key=len) if candidatas else None


def es_documento(ruta: str) -> bool:
    return ruta.lower().endswith(EXTENSIONES_DE_DOCUMENTO)


def es_prueba_de(ruta: str, herramienta: str) -> bool:
    return ruta.startswith(herramienta + "/pruebas/")


def grupo_base(carpeta: str, tipo: str) -> str:
    """El grupo de una carpeta cuando la elige un cambio de código."""
    if tipo == "powershell":
        return "powershell"
    herramienta = herramienta_de_carpeta(carpeta)
    if herramienta == MUDANZA:
        return "mudanza"
    return "sesion" if herramienta in GRUPO_SESION else "demas"


# --- Qué corre -------------------------------------------------------------------------------------------------------

@dataclass
class Eleccion:
    """Por qué corre una carpeta de pruebas y qué parte: `scripts` vacío es todo; si la eligieron solo documentos,
    corre en el grupo `documentos`."""
    motivos: list[str] = field(default_factory=list)
    scripts: set[str] = field(default_factory=set)
    entera: bool = False
    por_codigo: bool = False

    def grupo(self, carpeta: str, tipo: str) -> str:
        return grupo_base(carpeta, tipo) if self.por_codigo else "documentos"


def _cubre(prefijo: str, ruta: str) -> bool:
    return ruta == prefijo or ruta.startswith(prefijo + "/")


def _lo_lee(patron: str, ruta: str) -> bool:
    return ruta.lower().endswith(".md") if patron == "*.md" else ruta.startswith(patron)


def lectores(ruta: str, herramientas: list[str]) -> list[tuple[str, str, str]]:
    """(herramienta, script o '', por qué) de cada prueba que lee este archivo que no es código."""
    return [(h, script, porque) for h, reglas in ARCHIVOS_QUE_LEEN_LAS_PRUEBAS.items() if h in herramientas
            for patron, script, porque in reglas if _lo_lee(patron, ruta)]


def solo_en_github(ruta: str) -> bool:
    return ruta.startswith(SOLO_EN_GITHUB)


def seleccionar(cambiados: list[str] | None, todo: str, carpetas: dict[str, str],
                local: bool = False) -> tuple[dict[str, Eleccion], str]:
    """(carpeta de pruebas -> Eleccion, motivo de correr todo o ''). Con motivo de todo, todas las carpetas van enteras.

    `local` es una corrida en el equipo: lo de SOLO_EN_GITHUB no hace correr todo, porque aquí no se prueba."""
    herramientas = sorted({herramienta_de_carpeta(c) for c in carpetas})
    if not todo and cambiados is None:
        todo = "Git no dio la diferencia: ante la duda se corre todo"
    for ruta in cambiados or []:
        if todo:
            break
        if solo_en_github(ruta):
            if not local:
                todo = f"cambió `{ruta}`, que solo se prueba en una copia nueva del repositorio: arrancan todos los trabajos"
        elif herramienta_de(ruta, herramientas) is None and not es_documento(ruta) and ruta not in SIN_PRUEBAS:
            todo = f"`{ruta}` no pertenece a ninguna herramienta conocida"
    if todo:
        return {c: Eleccion([todo], entera=True, por_codigo=True) for c in carpetas}, todo

    elecciones: dict[str, Eleccion] = {}  # herramienta -> Eleccion
    afectadas: dict[str, str] = {}        # herramientas cuyo código (o algo de lo que dependen) cambió -> primer motivo

    def anotar(herramienta: str, motivo: str, script: str = "", por_codigo: bool = True) -> None:
        eleccion = elecciones.setdefault(herramienta, Eleccion())
        if motivo not in eleccion.motivos:
            eleccion.motivos.append(motivo)
        if script:
            eleccion.scripts.add(script)
        else:
            eleccion.entera = True
        eleccion.por_codigo |= por_codigo

    for ruta in cambiados or []:
        duena = herramienta_de(ruta, herramientas)
        if es_documento(ruta) or solo_en_github(ruta):
            for herramienta, script, porque in lectores(ruta, herramientas):
                parte = f" `{script}`" if script else ""
                anotar(herramienta, f"cambió `{ruta}` y su prueba{parte} lo lee ({porque})", script, por_codigo=False)
            continue
        if duena is None:
            continue  # SIN_PRUEBAS: lo demás ya hizo correr todo
        if es_prueba_de(ruta, duena):
            nombre = ruta.rsplit("/", 1)[-1]
            anotar(duena, f"cambió su prueba `{ruta}`", nombre if re.fullmatch(r"(?:probar-.*\.ps1|test_.*\.py)", nombre) else "")
            continue
        anotar(duena, f"cambió `{ruta}`", PRUEBAS_POR_ARCHIVO.get(ruta, ""))
        afectadas.setdefault(duena, f"cambió `{ruta}`")
        for dependiente, usos in DEPENDENCIAS.items():
            for prefijo, porque in usos.items():
                if prefijo not in herramientas and _cubre(prefijo, ruta) and dependiente in herramientas:
                    anotar(dependiente, f"depende de `{prefijo}` ({porque}), que cambió")
                    afectadas.setdefault(dependiente, f"depende de `{prefijo}`, que cambió")
    cambio = True
    while cambio:  # dependencias de herramienta entera, transitivas
        cambio = False
        for dependiente, usos in DEPENDENCIAS.items():
            if dependiente not in herramientas:
                continue
            for prefijo, porque in usos.items():
                if prefijo in afectadas and prefijo != dependiente:
                    if dependiente not in afectadas:
                        afectadas[dependiente] = f"depende de `{prefijo}`, que cambió"
                        cambio = True
                    anotar(dependiente, f"depende de `{prefijo}` ({porque}): {afectadas[prefijo]}")
    return {c: elecciones[herramienta_de_carpeta(c)] for c in carpetas if herramienta_de_carpeta(c) in elecciones}, ""


def _motivo_todo(todo: bool | str) -> str:
    return (todo if isinstance(todo, str) else "se pidió correr todo") if todo else ""


def elegidas_del_grupo(grupo: str, cambiados: list[str] | None, todo: bool | str, carpetas: dict[str, str],
                       local: bool = False) -> tuple[dict[str, Eleccion], str]:
    if grupo not in GRUPOS + ("todos",):
        raise ValueError(f"grupo desconocido: {grupo}")
    elegidas, motivo = seleccionar(cambiados, _motivo_todo(todo), carpetas, local)
    return {c: e for c, e in sorted(elegidas.items()) if grupo == "todos" or e.grupo(c, carpetas[c]) == grupo}, motivo


def decidir(grupo: str, cambiados: list[str] | None, todo: bool | str, carpetas: dict[str, str], local: bool = False) -> list[str]:
    """Las carpetas de pruebas del grupo que corresponde correr, o ['si'] / ['no'] para el análisis."""
    if grupo == "analisis":
        corre = bool(todo) or cambiados is None or any(
            c.lower().endswith(EXTENSIONES_DE_POWERSHELL) or (solo_en_github(c) and not local) for c in cambiados)
        return ["si" if corre else "no"]
    return list(elegidas_del_grupo(grupo, cambiados, todo, carpetas, local)[0])


LINUX = "ubuntu-latest"
WINDOWS = "windows-latest"

# (nombre del trabajo, grupo, intérprete de PowerShell o "", sistema del ejecutor) en el orden en que se muestran. Las pruebas
# de Python corren en Linux, que cuenta la mitad de la cuota; los probar-*.ps1 exigen Windows (RK-156 C, MK-231).
TRABAJOS_DE_PRUEBAS = (
    ("mudanza", "mudanza", "", LINUX),
    ("sesion", "sesion", "", LINUX),
    ("demas", "demas", "", LINUX),
    ("PowerShell 7", "powershell", "pwsh", WINDOWS),
    ("Windows PowerShell 5.1", "powershell", "powershell.exe", WINDOWS),
)


def plan_del_flujo(cambiados: list[str] | None, todo: bool | str, carpetas: dict[str, str]) -> dict[str, str]:
    """Qué trabajos de pruebas arranca el flujo. Un trabajo que no corresponde no se arranca: un trabajo vacío igual cuesta
    un minuto (de Windows, que cuenta doble) por su arranque y su preparación, y la cuota gratuita de un repositorio
    privado se agotó con eso (MK-228). Devuelve `analisis` (`si`/`no`), `hay_pruebas` (`si`/`no`) y `matriz`, el JSON de
    la matriz de trabajos de pruebas, con solo los que tienen algo que correr y el `sistema` en que corre cada uno."""
    incluidos = [{"nombre": nombre, "grupo": grupo, "interprete": interprete, "sistema": sistema}
                 for nombre, grupo, interprete, sistema in TRABAJOS_DE_PRUEBAS if decidir(grupo, cambiados, todo, carpetas)]
    return {"analisis": decidir("analisis", cambiados, todo, carpetas)[0],
            "hay_pruebas": "si" if incluidos else "no",
            "matriz": json.dumps({"include": incluidos}, ensure_ascii=False, separators=(",", ":"))}


def resumen(grupo: str, cambiados: list[str] | None, todo: bool | str, carpetas: dict[str, str], titulo: str = "",
            local: bool = False) -> str:
    """Markdown con qué corre el grupo y por qué."""
    if grupo == "analisis":
        corre = decidir(grupo, cambiados, todo, carpetas, local) == ["si"]
        porque = _motivo_todo(todo) or ("cambió PowerShell" if corre else "no cambió PowerShell (`.ps1`, `.psm1`, `.psd1`)")
        return f"### Análisis estático de PowerShell\n\n{'Corre' if corre else 'No corre'}: {porque}.\n"
    elegidas, motivo = elegidas_del_grupo(grupo, cambiados, todo, carpetas, local)
    lineas = [f"### Pruebas: {titulo or grupo}", ""]
    if cambiados is not None and not motivo:
        lineas += [f"Archivos cambiados: {len(cambiados)}.", ""]
    pendientes = [c for c in cambiados or [] if c == ".gitattributes"] if local and not motivo else []
    if pendientes:
        lineas += ["Requiere copia nueva local: cambió " + ", ".join(f"`{c}`" for c in pendientes) + ", que solo se prueba en una copia "
                   "nueva del repositorio; correr todo aquí no lo prueba. El flujo remoto permanece desactivado (DK-069).", ""]
    if local and any(c.startswith(FLUJO) for c in cambiados or []):
        lineas += ["Flujo remoto desactivado (DK-069): el YAML se inspecciona con las pruebas locales, sin ejecutarlo en GitHub.", ""]
    if not elegidas:
        lineas.append("No corre nada: ningún cambio toca el código de estas herramientas ni lo que sus pruebas leen.")
    elif motivo:
        lineas += [f"Corre todo el grupo: {motivo}.", ""] + [f"- `{c}`" for c in elegidas]
    else:
        for c, e in elegidas.items():
            parte = "" if e.entera or not e.scripts else " (solo " + ", ".join(f"`{s}`" for s in sorted(e.scripts)) + ")"
            lineas.append(f"- `{c}`{parte}: " + "; ".join(e.motivos))
    return "\n".join(lineas) + "\n"


# --- Qué cambió ------------------------------------------------------------------------------------------------------

def _git(raiz: Path, *args: str) -> list[str] | None:
    try:
        salida = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return [linea.strip() for linea in salida.decode("utf-8", "replace").splitlines() if linea.strip()]


def archivos_cambiados(base: str, raiz: Path) -> list[str] | None:
    """Lo que cambió de `base` a HEAD (una solicitud de revisión en GitHub)."""
    return _git(raiz, "-c", "core.quotepath=false", "diff", "--name-only", base, "HEAD")


def archivos_cambiados_en_el_equipo(base: str, raiz: Path) -> list[str] | None:
    """Lo que cambió desde que la rama salió de `base`, con lo no guardado y lo nuevo sin seguimiento."""
    desde = _git(raiz, "merge-base", base, "HEAD")
    if not desde:
        return None
    seguidos = _git(raiz, "-c", "core.quotepath=false", "diff", "--name-only", desde[0])
    nuevos = _git(raiz, "-c", "core.quotepath=false", "ls-files", "--others", "--exclude-standard")
    if seguidos is None or nuevos is None:
        return None
    return sorted(set(seguidos) | set(nuevos))


MARCA_VERDE = "kit-flujo-local-verde"
_HEX40 = re.compile(r"[0-9a-f]{40}")


def _dir_git(raiz: Path) -> Path | None:
    salida = _git(raiz, "rev-parse", "--absolute-git-dir")
    return Path(salida[0]) if salida else None


def foto_del_arbol(raiz: Path) -> str | None:
    """Un árbol de Git con el contenido de ahora (comprometido, no guardado y nuevo, sin lo ignorado), hecho con un índice
    temporal para no tocar el del repositorio. Se compara por contenido, no por commit: comprometer lo ya probado no lo
    vuelve a marcar como cambiado."""
    carpeta = _dir_git(raiz)
    if carpeta is None:
        return None
    indice = carpeta / "kit-indice-temporal"
    entorno = {**os.environ, "GIT_INDEX_FILE": str(indice)}
    try:
        salida = b""
        for orden in (("read-tree", "HEAD"), ("add", "-A"), ("write-tree",)):
            salida = subprocess.run(["git", "-C", str(raiz), *orden], capture_output=True, check=True, timeout=120,
                                    env=entorno).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    finally:
        indice.unlink(missing_ok=True)
    foto = salida.decode("utf-8", "replace").strip()
    return foto if _HEX40.fullmatch(foto) else None


def guardar_marca_verde(raiz: Path, foto: str) -> None:
    carpeta = _dir_git(raiz)
    if carpeta is not None:
        (carpeta / MARCA_VERDE).write_bytes((foto + "\n").encode("ascii"))


def archivos_desde_la_ultima_corrida_verde(raiz: Path, ahora: str) -> list[str] | None:
    """Lo que cambió, por contenido, desde la última corrida local que salió en verde; None si no hay marca válida."""
    carpeta = _dir_git(raiz)
    marca = carpeta / MARCA_VERDE if carpeta is not None else None
    if marca is None or not marca.is_file():
        return None
    antes = marca.read_bytes().decode("ascii", "replace").strip()
    if not _HEX40.fullmatch(antes) or _git(raiz, "cat-file", "-e", antes + "^{tree}") is None:
        return None
    return _git(raiz, "-c", "core.quotepath=false", "diff-tree", "-r", "--name-only", antes, ahora)


# --- Correr ----------------------------------------------------------------------------------------------------------

def _en_github() -> bool:
    return os.environ.get("GITHUB_ACTIONS") == "true"


def ordenes(carpeta: str, tipo: str, raiz: Path, logs: Path, interpretes: tuple[str, ...] = INTERPRETES_DE_POWERSHELL,
            scripts: set[str] | None = None) -> list[tuple[str, list[str], Path]]:
    """Órdenes locales. Python admite archivo.py::Clase.metodo; sin selección explícita descubre la carpeta."""
    if tipo == "python":
        if scripts:
            lista = []
            for seleccion in sorted(scripts):
                archivo, _, caso = seleccion.partition("::")
                orden = [sys.executable, "-I", "-m", "unittest", "discover", "-s", ".", "-p", archivo, "-v"]
                if caso:
                    # El punto final fija el nombre completo; no coincide con otro método que comparta prefijo.
                    patron = f"*.{caso}" if "." in caso else f"*.{caso}.*"
                    orden += ["-k", patron]
                lista.append((f"{carpeta}/{seleccion}", orden, raiz / carpeta))
            return lista
        return [(carpeta, [sys.executable, "-I", "-m", "unittest", "discover", "-s", ".", "-v"], raiz / carpeta)]
    lista = []
    for script in sorted((raiz / carpeta).glob("probar-*.ps1")):
        if scripts and script.name not in scripts:
            continue
        parametro = "-CarpetaSalida" if re.search(r"\[string\]\$CarpetaSalida", script.read_text(encoding="utf-8-sig")) else "-CarpetaLogs"
        for interprete in interpretes:
            destino = logs / f"{script.stem}-{interprete.split('.')[0]}"
            lista.append((f"{carpeta}/{script.name} ({interprete})",
                          [interprete, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(script), parametro, str(destino)],
                          raiz))
    return lista


def seleccion_explicita(pruebas: list[str], raiz: Path, carpetas: dict[str, str]) -> dict[str, set[str]]:
    """Valida sin importar ni ejecutar pruebas; no acepta rutas ajenas ni casos inexistentes que darían cero pruebas."""
    elegidas: dict[str, set[str]] = {}
    for prueba in pruebas:
        ruta, _, caso = prueba.partition("::")
        archivo = (raiz / ruta).resolve()
        if Path(ruta).is_absolute() or not archivo.is_relative_to(raiz.resolve()) or not archivo.is_file():
            raise ValueError(f"prueba fuera del repositorio o inexistente: {ruta}")
        carpeta = archivo.parent.relative_to(raiz.resolve()).as_posix()
        tipo = carpetas.get(carpeta)
        if tipo == "python" and re.fullmatch(r"test_\w+\.py", archivo.name):
            if caso:
                if not re.fullmatch(r"\w+(?:\.test_\w+)?", caso):
                    raise ValueError(f"caso inválido: {caso}")
                clase, _, metodo = caso.partition(".")
                arbol = ast.parse(archivo.read_text(encoding="utf-8-sig"))
                clases = [n for n in arbol.body if isinstance(n, ast.ClassDef) and n.name == clase]
                metodos = [n.name for c in clases for n in c.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test")]
                if not metodos or (metodo and metodo not in metodos):
                    raise ValueError(f"clase o método de prueba inexistente: {caso}")
        elif tipo != "powershell" or caso or not re.fullmatch(r"probar-.*\.ps1", archivo.name):
            raise ValueError(f"no es una prueba seleccionable: {prueba}")
        elegidas.setdefault(carpeta, set()).add(archivo.name + (f"::{caso}" if caso else ""))
    for carpeta, casos in elegidas.items():
        elegidas[carpeta] = {caso for caso in casos if not any(
            otro != caso and (caso.startswith(otro + "::") or ("::" in otro and caso.startswith(otro + ".")))
            for otro in casos)}
    return elegidas


def correr(carpetas: list[str], tipos: dict[str, str], raiz: Path, escribir=print,
           interpretes: tuple[str, ...] = INTERPRETES_DE_POWERSHELL,
           scripts: dict[str, set[str]] | None = None) -> tuple[bool, list[tuple[str, bool, float]]]:
    """Corre las pruebas; devuelve (todas pasaron, [(nombre, pasó, segundos)])."""
    resultados = []
    with tempfile.TemporaryDirectory(prefix="pruebas-kit-") as temporal:
        for carpeta in carpetas:
            for nombre, orden, desde in ordenes(carpeta, tipos[carpeta], raiz, Path(temporal), interpretes, (scripts or {}).get(carpeta)):
                inicio = time.monotonic()
                try:
                    r = subprocess.run(orden, cwd=desde, capture_output=True)
                    salida, codigo = (r.stdout + r.stderr).decode("utf-8", "replace"), r.returncode
                    if tipos[carpeta] == "python" and re.search(r"\bRan 0 tests?\b", salida):
                        salida += "\nSelección sin pruebas ejecutadas: no acredita validación.\n"
                        codigo = 1
                except OSError as error:
                    salida, codigo = f"no se pudo ejecutar: {error}", 127
                segundos = time.monotonic() - inicio
                paso = codigo == 0
                resultados.append((nombre, paso, segundos))
                if _en_github():
                    escribir(f"::group::{nombre}")
                    escribir(salida.rstrip())
                    escribir("::endgroup::")
                    if not paso:
                        escribir(f"::error::fallaron las pruebas de {nombre}")
                escribir(f"{'ok   ' if paso else 'FALLA'} {segundos:6.1f} s  {nombre}")
                if not paso and not _en_github():
                    escribir("\n".join("      " + linea for linea in salida.rstrip().splitlines()[-40:]))
    return all(p for _, p, _ in resultados), resultados


# --- La guardia del mapa ---------------------------------------------------------------------------------------------

def referencias_entre_herramientas(raiz: Path, herramientas: list[str]) -> list[tuple[str, str, str, str]]:
    """(herramienta, herramienta a la que se refiere, archivo, valor) de cada referencia en ejecución entre herramientas.

    Cuenta un `import` de un módulo de otra herramienta, o una constante sin espacios (una ruta, no un mensaje) que
    nombra la carpeta de otra herramienta o uno de sus archivos de código o configuración. Lee Python con su árbol de
    sintaxis y PowerShell por sus cadenas entre comillas.
    """
    archivos = _git(raiz, "-c", "core.quotepath=false", "ls-files") or []
    por_nombre_de_carpeta = {h.rsplit("/", 1)[-1]: h for h in herramientas}
    archivos_de: dict[str, set[str]] = {}
    modulos: dict[str, str] = {}
    for a in archivos:
        h = herramienta_de(a, herramientas)
        if h and not es_prueba_de(a, h) and a.endswith((".py", ".ps1", ".psm1", ".json", ".xaml", ".psd1")):
            archivos_de.setdefault(a.rsplit("/", 1)[-1], set()).add(h)
            if a.endswith(".py"):
                modulos.setdefault(a.rsplit("/", 1)[-1][:-3], h)

    def objetivos(valor: str, propia: str) -> set[str]:
        if not valor or any(c.isspace() for c in valor):
            return set()
        hallados = set()
        partes = re.split(r"[\\/]", valor)
        for indice, parte in enumerate(partes):
            otra = por_nombre_de_carpeta.get(parte)
            if otra and "/" in otra and len(partes) == 1:
                otra = None  # Una palabra aislada no acredita una ruta compuesta.
            # Un nombre igual bajo un padre literal distinto no identifica esa herramienta.
            # Las referencias cortas o con padre dinámico siguen siendo conservadoras.
            if otra and "/" in otra and indice > 0:
                padre = partes[indice - 1]
                esperado = otra.rsplit("/", 2)[-2]
                if padre not in (".", "..", esperado) and not padre.startswith(("$", "{")):
                    otra = None
            if otra and otra != propia and not propia.startswith(otra + "/"):
                hallados.add(otra)
            hallados |= {h for h in archivos_de.get(parte, ()) if h != propia}
        return hallados

    referencias = set()
    for a in archivos:
        h = herramienta_de(a, herramientas)
        if not h or not a.endswith((".py", ".ps1", ".psm1")):
            continue
        texto = (raiz / a).read_text(encoding="utf-8-sig", errors="replace")
        if a.endswith(".py"):
            arbol = ast.parse(texto)
            padres = {hijo: padre for padre in ast.walk(arbol) for hijo in ast.iter_child_nodes(padre)}
            def ruta_dividida(nodo):
                if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Div):
                    return ruta_dividida(nodo.left) + "/" + ruta_dividida(nodo.right)
                return nodo.value if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str) else "{dinamico}"
            for nodo in ast.walk(arbol):
                padre = padres.get(nodo)
                if isinstance(padre, ast.BinOp) and isinstance(padre.op, ast.Div):
                    continue
                if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Div):
                    valor = ruta_dividida(nodo)
                    referencias |= {(h, o, a, valor) for o in objetivos(valor, h)}
                elif isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
                    referencias |= {(h, o, a, nodo.value) for o in objetivos(nodo.value, h)}
                elif isinstance(nodo, (ast.Import, ast.ImportFrom)):
                    nombres = [n.name for n in nodo.names] if isinstance(nodo, ast.Import) else [nodo.module or ""]
                    for nombre in nombres:
                        otra = modulos.get(nombre.split(".")[0])
                        if otra and otra != h:
                            referencias.add((h, otra, a, f"import {nombre}"))
        else:
            texto = re.sub(r"<#.*?#>", "", texto, flags=re.S)
            for m in re.finditer(r"""(['"])([^'"\r\n]*)\1""", texto):
                referencias |= {(h, o, a, m.group(2)) for o in objetivos(m.group(2), h)}
    return sorted(referencias)


def declarada(dependiente: str, objetivo: str) -> bool:
    return any(_cubre(objetivo, prefijo) for prefijo in DEPENDENCIAS.get(dependiente, {}))


# --- Orden -----------------------------------------------------------------------------------------------------------

def analizador() -> argparse.ArgumentParser:
    """Las opciones de la orden; la prueba del flujo las contrasta con las que usa el YAML."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("grupo", choices=GRUPOS + ("todos", "analisis", "plan"))
    ap.add_argument("--base", default="", help="commit contra el que se compara (con --local, por omisión origin/main)")
    ap.add_argument("--local", action="store_true", help="comparar el árbol de trabajo, con lo no guardado y lo nuevo")
    ap.add_argument("--todo", action="store_true", help="correr todo el grupo sin mirar qué cambió")
    ap.add_argument("--correr", action="store_true", help="correr las pruebas elegidas, no solo listarlas")
    ap.add_argument("--motivo", default="", help="riesgo del cambio y por qué las pruebas elegidas lo cubren; obligatorio al correr")
    ap.add_argument("--prueba", action="append", default=[], metavar="RUTA[::CLASE.METODO]",
                    help="selección razonada por archivo, clase o método (repetible; grupo todos; no deja marca global)")
    ap.add_argument("--resumen", default="", help="archivo al que agregar, en Markdown, qué corre y por qué")
    ap.add_argument("--explicar", action="store_true", help="imprimir qué corre y por qué, en vez de la lista de carpetas")
    ap.add_argument("--interprete", choices=INTERPRETES_DE_POWERSHELL, action="append",
                    help="correr los probar-*.ps1 solo en este intérprete (se puede repetir; por omisión, los dos)")
    ap.add_argument("--raiz", default=str(RAIZ))
    return ap


def main(argv: list[str] | None = None) -> int:
    ap = analizador()
    args = ap.parse_args(argv)
    if args.correr and not args.motivo.strip():
        ap.error("--correr requiere --motivo: identifica el riesgo del cambio y la comprobación que lo cubre")
    if args.prueba and (args.grupo != "todos" or args.todo):
        ap.error("--prueba se usa con el grupo todos y sin --todo")
    raiz = Path(args.raiz)
    todo: bool | str = "--todo: corrida manual o rama que publica" if args.todo else False
    foto: str | None = None
    if args.todo:
        cambiados = None
    elif args.local:
        # Una sola base (RK-160): lo último probado en verde, por contenido (RK-157); sin marca válida, la rama principal,
        # que se integró probada, y esa corrida deja la primera marca. Con --base solo se muestra la comparación con esa
        # base y nunca se deja la marca: dar por probado lo que no se corrió no lo decide quien llama.
        foto = None if args.base else foto_del_arbol(raiz)
        cambiados = archivos_desde_la_ultima_corrida_verde(raiz, foto) if foto else None
        base_usada = "la última corrida local en verde"
        if cambiados is None:
            base_usada = args.base or "origin/main"
            cambiados = archivos_cambiados_en_el_equipo(base_usada, raiz)
        cuantos = "no se pudo saber" if cambiados is None else f"{len(cambiados)} archivos distintos"
        sys.stderr.buffer.write(f"Base de la comparación: {base_usada} ({cuantos}).\n".encode("utf-8"))
        sys.stderr.flush()
    else:
        cambiados = archivos_cambiados(args.base, raiz) if args.base else None
    carpetas = carpetas_de_pruebas(raiz)
    parciales_explicitos = None
    if args.prueba:
        try:
            parciales_explicitos = seleccion_explicita(args.prueba, raiz, carpetas)
        except (ValueError, OSError, SyntaxError) as error:
            ap.error(str(error))
        foto = None  # Una selección parcial nunca acredita el árbol completo, aunque todas las elegidas pasen.
    if args.grupo == "plan":  # líneas `clave=valor`, listas para `$GITHUB_OUTPUT`
        plan = plan_del_flujo(cambiados, todo, carpetas)
        sys.stdout.buffer.write("".join(f"{k}={v}\n" for k, v in plan.items()).encode("utf-8"))
        return 0
    local = bool(args.local)
    lineas = decidir(args.grupo, cambiados, todo, carpetas, local)
    interpretes = tuple(args.interprete or INTERPRETES_DE_POWERSHELL)
    titulo = f"{args.grupo} ({', '.join(interpretes)})" if args.grupo == "powershell" and args.interprete else ""
    texto_resumen = resumen(args.grupo, cambiados, todo, carpetas, titulo, local)
    if parciales_explicitos is not None:
        lineas = sorted(parciales_explicitos)
        texto_resumen = "### Selección explícita de pruebas\n\n" + "\n".join(
            f"- `{carpeta}/{caso}`" for carpeta, casos in sorted(parciales_explicitos.items()) for caso in sorted(casos))
        texto_resumen += "\n\nNo deja marca global ni acredita las pruebas omitidas.\n"
    if args.motivo.strip():
        texto_resumen += f"\nMotivo: {args.motivo.strip()}\n"

    def agregar_al_resumen(texto: str) -> None:
        if args.resumen:
            with open(args.resumen, "a", encoding="utf-8", newline="\n") as f:
                f.write(texto + "\n")

    def escribir(texto: str) -> None:
        sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
        sys.stdout.flush()

    agregar_al_resumen(texto_resumen)
    if args.explicar and not args.correr:
        escribir(texto_resumen)
        return 0
    if args.correr and args.grupo != "analisis":
        if not args.resumen:
            escribir(texto_resumen)
        if not lineas:
            # Nada que correr también es un resultado en verde: sin marca, lo ya visto se volvería a contar cada vez.
            if foto and args.grupo == "todos":
                guardar_marca_verde(raiz, foto)
            return 0
        elegidas, _ = elegidas_del_grupo(args.grupo, cambiados, todo, carpetas, local)
        parciales = parciales_explicitos if parciales_explicitos is not None else {c: e.scripts for c, e in elegidas.items() if not e.entera}
        bien, resultados = correr(lineas, carpetas, raiz, escribir, interpretes, parciales)
        total = sum(s for _, _, s in resultados)
        cierre = f"{sum(p for _, p, _ in resultados)} de {len(resultados)} pasaron, en {total:.1f} s."
        escribir("\n" + cierre)
        agregar_al_resumen("| Prueba | Resultado | Segundos |\n|---|---|---:|\n"
                           + "".join(f"| `{n}` | {'pasó' if p else '**falló**'} | {s:.1f} |\n" for n, p, s in resultados)
                           + f"\n{cierre}\n")
        if bien and foto and args.grupo == "todos":
            guardar_marca_verde(raiz, foto)
        return 0 if bien else 1
    # Se escribe en binario con "\n": en Windows, tanto print() como sys.stdout.write() terminan la línea en "\r\n", y el "\r"
    # se pegaría al nombre de la carpeta cuando bash lo lee.
    sys.stdout.buffer.write("".join(linea + "\n" for linea in lineas).encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
