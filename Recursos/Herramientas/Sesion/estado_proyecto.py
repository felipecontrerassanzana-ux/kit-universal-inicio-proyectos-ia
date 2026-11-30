"""Lo mecánico de abrir y cerrar una sesión: dónde está el proyecto, en qué estado quedó y si el cierre está completo.

Lo usa `sesion.py` (órdenes `ubicacion`, `retomar` y `cierre`). Solo lee el proyecto; lo único que escribe es
el registro de ubicaciones del equipo, `~/.kit-universal/proyectos.json`, y solo con `--registrar`, y la marca
de cierre en curso, `~/.kit-universal/cierres/`, que `cierre --iniciar` pone y un cierre completo retira.

Cómo sabe que un proyecto cambió de lugar: la identidad de un proyecto es la huella de su primer commit de
Git, que no cambia al mover ni al clonar la carpeta. El equipo guarda, por identidad, las carpetas donde
vio ese proyecto. Si el proyecto está ahora en una carpeta nueva y la que tenía registrada ya no existe,
se movió; si la anterior sigue existiendo, es una copia. La ruta no se guarda dentro del proyecto, porque
viajaría con él por GitHub y avisaría de un movimiento falso en cada equipo.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import date, datetime
from pathlib import Path

REGISTRO = Path.home() / ".kit-universal" / "proyectos.json"
MARCAS = Path.home() / ".kit-universal" / "cierres"
# La carpeta donde la persona tiene sus proyectos: la guarda el instalador del kit (paso 01d), junto a `ruta.txt`.
CARPETA_PROYECTOS = Path.home() / ".kit-universal" / "carpeta_proyectos.txt"
LINEA_DE_ESTADO = re.compile(r"^Estado:\s*(EN_EJECUCION|PAUSADO|TERMINADO|POR_CONFIRMAR)\b")
ENCABEZADO = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINEAS_DE_ESTADO = 10
TOPE_ESTADO = 10 * 1024
TOPE_DOCUMENTO = 20 * 1024
TOPE_REGISTRO = 60 * 1024
MOSTRAR_ESTADO = 6 * 1024
# Una bitácora puede ser una tabla («| fecha | hora | qué |») o una lista («- AAAA-MM-DD HH:MM — qué»).
LINEA_DE_BITACORA_EN_LISTA = re.compile(r"^\s*[-*] (\d{4}-\d{2}-\d{2}) \d{2}:\d{2} [—–-] ")
NOMBRES_DE_REGISTRO = (("Decisiones", "DECISIONES"), ("Bitácora", "BITACORA"), ("CHANGELOG", "CHANGELOG"), ("Historia", "HISTORIA"))
EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__"}


class ErrorDeUso(Exception):
    pass


def git(raiz: Path, *args: str, crudo: bool = False) -> str | None:
    try:
        salida = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True, timeout=30).stdout
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None
    texto = salida.decode("utf-8", errors="replace")
    return texto if crudo else texto.strip()


def antiguedad_de_cambios(raiz: Path, hoy: date) -> tuple[int, int] | None:
    """(días del cambio sin guardar más antiguo, cambios sin fecha por estar borrados) o None si no hay cambios.
    La edad sale de la fecha de modificación del archivo, no de Git: es una pista, no un dato exacto."""
    salida = git(raiz, "status", "--porcelain", "-z", crudo=True)
    if not salida:
        return None
    campos = salida.split("\0")
    fechas, borrados, i = [], 0, 0
    while i < len(campos):
        campo = campos[i]
        i += 1
        if len(campo) < 4:
            continue
        estado, ruta = campo[:2], campo[3:]
        if "R" in estado or "C" in estado:
            i += 1  # el nombre de origen de un renombrado viene en el campo siguiente
        try:
            fechas.append(date.fromtimestamp((raiz / ruta).stat().st_mtime))
        except OSError:
            borrados += 1
    if not fechas:
        return (0, borrados) if borrados else None
    return max(0, (hoy - min(fechas)).days), borrados


def raiz_del_proyecto(carpeta: Path) -> tuple[Path, bool]:
    """La raíz del repositorio de la carpeta y si la carpeta dada es esa raíz; si no hay Git, la carpeta misma."""
    superior = git(carpeta, "rev-parse", "--show-toplevel")
    if not superior:
        return carpeta.resolve(), True
    raiz = Path(superior).resolve()
    return raiz, os.path.normcase(str(raiz)) == os.path.normcase(str(carpeta.resolve()))


def identidad(raiz: Path) -> str | None:
    """Huella del primer commit del proyecto; None sin Git o sin commits."""
    salida = git(raiz, "rev-list", "--max-parents=0", "HEAD")
    return sorted(salida.split())[0] if salida else None


def misma(a: str, b: str) -> bool:
    return os.path.normcase(os.path.normpath(a)) == os.path.normcase(os.path.normpath(b))


# ---------------------------------------------------------------- ubicación

def cargar_registro(archivo: Path) -> dict:
    if not archivo.exists():
        return {"version": 1, "proyectos": {}}
    try:
        datos = json.loads(archivo.read_text(encoding="utf-8"))
        if not isinstance(datos, dict) or not isinstance(datos.get("proyectos"), dict):
            raise ValueError("estructura inesperada")
    except (OSError, ValueError) as error:
        raise ErrorDeUso(f"{archivo} no se puede leer ({error}); no se modificó") from error
    return datos


def guardar_registro(archivo: Path, datos: dict) -> None:
    archivo.parent.mkdir(parents=True, exist_ok=True)
    temporal = archivo.with_suffix(".tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    os.replace(temporal, archivo)


def evaluar_ubicacion(raiz: Path, registro: dict) -> tuple[str, str | None, list[str]]:
    """(estado, ruta anterior si se movió, rutas registradas). Estados: SIN_IDENTIDAD, NUEVA, IGUAL, MOVIDA, COPIA."""
    clave = identidad(raiz)
    if clave is None:
        return "SIN_IDENTIDAD", None, []
    rutas = list(registro["proyectos"].get(clave, {}).get("rutas", []))
    if not rutas:
        return "NUEVA", None, []
    if any(misma(r, str(raiz)) for r in rutas):
        return "IGUAL", None, rutas
    faltan = [r for r in rutas if not os.path.isdir(r)]
    if faltan:
        return "MOVIDA", faltan[-1], rutas
    return "COPIA", None, rutas


def registrar_ubicacion(archivo: Path, registro: dict, raiz: Path, hoy: date) -> None:
    clave = identidad(raiz)
    if clave is None:
        raise ErrorDeUso("el proyecto no tiene Git con commits: no hay identidad que registrar")
    entrada = registro["proyectos"].setdefault(clave, {"nombre": raiz.name, "rutas": []})
    rutas = [r for r in entrada.get("rutas", []) if os.path.isdir(r) and not misma(r, str(raiz))]
    entrada.update({"nombre": raiz.name, "rutas": rutas + [str(raiz)], "visto": hoy.isoformat()})
    guardar_registro(archivo, registro)


def comando_mover(antes: str, ahora: str) -> str | None:
    herramienta = Path(__file__).resolve().parent.parent / "Mover_proyecto" / "mover_proyecto.py"
    if not herramienta.is_file():
        return None
    return f'python "{herramienta.as_posix()}" "{antes}" "{ahora}"'


def restos_de_la_ruta_anterior(raiz: Path, antes: str) -> list[str]:
    """Auditoría de solo lectura de un proyecto movido: qué archivos suyos siguen apuntando a la carpeta anterior (RK-110).

    Usa el barrido de la mudanza (`Mover_proyecto/restos_de_ruta.py`) con el par carpeta anterior -> carpeta actual de este proyecto.
    Solo ve lo que apunta a su propia carpeta anterior; no sabe de otras carpetas que se hayan movido con él. Nunca escribe y nunca
    detiene la retoma: si no puede auditar, lo dice."""
    if not antes:
        return ["restos: no se pudo auditar (no se sabe la carpeta anterior)"]
    carpeta_herramienta = Path(__file__).resolve().parent.parent / "Mover_proyecto"
    if not (carpeta_herramienta / "restos_de_ruta.py").is_file():
        return ["restos: no se pudo auditar (falta Mover_proyecto/restos_de_ruta.py en este kit)"]
    import importlib
    import sys
    sys.path.insert(0, str(carpeta_herramienta))
    try:
        restos_de_ruta = importlib.import_module("restos_de_ruta")
        restos = restos_de_ruta.buscar([(raiz, "despues")], [(os.path.normpath(antes), os.path.normpath(str(raiz)))])
    except Exception as error:  # noqa: BLE001 - una auditoría que falla no puede tumbar la retoma
        return [f"restos: no se pudo auditar ({type(error).__name__}: {error})"]
    finally:
        try:
            sys.path.remove(str(carpeta_herramienta))
        except ValueError:
            pass
    bloquean = restos_de_ruta.bloqueantes(restos)
    if not restos:
        return ["restos: ninguno; ningún archivo del proyecto apunta a la carpeta anterior"]
    lineas = [f"restos: {len(bloquean)} referencias a la carpeta anterior sin resolver"
              + (f" y {len(restos) - len(bloquean)} que solo se informan" if len(restos) > len(bloquean) else "")
              + " (auditoría de solo lectura; reparar con `restos_de_ruta.py`, con autorización)"]
    for r in bloquean[:restos_de_ruta.LIMITE_LINEAS]:
        lineas.append(f"  [{r['clase']}] {r['archivo']}:{r['linea']}  {r['texto']}")
    if len(bloquean) > restos_de_ruta.LIMITE_LINEAS:
        lineas.append(f"  (+{len(bloquean) - restos_de_ruta.LIMITE_LINEAS} más)")
    return lineas


def informe_ubicacion(carpeta: Path, archivo_registro: Path, registrar: bool, hoy: date) -> list[str]:
    raiz, es_raiz = raiz_del_proyecto(carpeta)
    registro = cargar_registro(archivo_registro)
    estado, antes, rutas = evaluar_ubicacion(raiz, registro)
    lineas = [f"UBICACION: {estado}", f"ahora: {raiz}"]
    if not es_raiz:
        lineas.append("nota: la carpeta de trabajo no es la raíz del repositorio; se usa la raíz")
    if estado == "SIN_IDENTIDAD":
        lineas.append("nota: sin Git o sin commits no hay identidad para seguir al proyecto si se mueve (el kit pide Git)")
    elif estado == "NUEVA":
        lineas.append("nota: el equipo no había visto este proyecto" + ("; registrada su ubicación" if registrar else "; se registra con `registrar`"))
    elif estado == "IGUAL":
        lineas.append("nota: está donde el equipo lo registró")
    elif estado == "COPIA":
        lineas.append("nota: ya hay otra copia del proyecto en: " + "; ".join(rutas) + ("; registrada también esta" if registrar else ""))
    elif estado == "MOVIDA":
        lineas.append(f"antes: {antes}")
        lineas.append("nota: la carpeta registrada ya no existe: el proyecto se movió. Las rutas absolutas escritas en sus archivos pueden haber quedado "
                      "apuntando al lugar anterior." + ("; registrada la nueva ubicación" if registrar else " El registro no se actualiza hasta que se ejecute `ubicacion --registrar`."))
        lineas += restos_de_la_ruta_anterior(raiz, antes or "")
        orden = comando_mover(antes or "", str(raiz))
        if orden:
            lineas.append(f"siguiente: simular con `{orden}`; con la autorización del usuario, repetir con `--aplicar`, y después ejecutar `ubicacion --registrar`")
    if registrar and estado != "SIN_IDENTIDAD":
        registrar_ubicacion(archivo_registro, registro, raiz, hoy)
    return lineas


def carpeta_guardada(archivo: Path) -> str | None:
    """La carpeta de proyectos que el instalador dejó guardada, o None si no hay o está vacía."""
    try:
        return archivo.read_text(encoding="utf-8-sig").strip().strip('"') or None
    except (OSError, UnicodeDecodeError):
        return None


def esta_dentro(raiz: Path, carpeta: Path) -> bool:
    """Si `raiz` está dentro de `carpeta` (en una subcarpeta, a cualquier profundidad). Ignora mayúsculas en Windows."""
    a = os.path.normcase(str(raiz.resolve()))
    b = os.path.normcase(str(carpeta.resolve())).rstrip("\\/")
    return a.startswith(b + os.sep)


def informe_carpeta_proyectos(raiz: Path | None, archivo: Path) -> list[str]:
    """Dice dónde está la carpeta de proyectos del equipo y, si se da el proyecto, si está dentro de ella.

    SIN_CONFIGURAR: el instalador no la guardó. INEXISTENTE: se guardó y ya no existe. GUARDADA: existe (sin proyecto que
    comparar). DENTRO / FUERA: el proyecto está o no dentro de ella. Solo lee; no es un error que un proyecto esté fuera.
    """
    guardada = carpeta_guardada(archivo)
    if not guardada:
        return ["CARPETA_DE_PROYECTOS: SIN_CONFIGURAR",
                "nota: el instalador del kit no ha guardado la carpeta de proyectos de este equipo; se guarda al abrirlo y pulsar Instalar "
                "(campo «Carpeta de proyectos», en Inicio)"]
    carpeta = Path(guardada)
    if not carpeta.is_dir():
        return ["CARPETA_DE_PROYECTOS: INEXISTENTE", f"carpeta: {guardada}",
                "nota: la carpeta de proyectos guardada ya no existe (¿se movió o se borró?); se corrige en el instalador, campo «Carpeta de proyectos» de Inicio"]
    if raiz is None:
        return ["CARPETA_DE_PROYECTOS: GUARDADA", f"carpeta: {guardada}"]
    if esta_dentro(raiz, carpeta):
        return ["CARPETA_DE_PROYECTOS: DENTRO", f"carpeta: {guardada}"]
    return ["CARPETA_DE_PROYECTOS: FUERA", f"carpeta: {guardada}",
            f"nota: este proyecto está en {raiz}, fuera de la carpeta de proyectos del equipo; no es un error, pero los accesos del escritorio "
            "y las propuestas del kit parten de esa carpeta"]


# ---------------------------------------------------------------- lectura de la memoria y las reglas

def leer(ruta: Path) -> str:
    return ruta.read_text(encoding="utf-8", errors="replace")


CARPETAS_DE_COPIAS = {
    "historico", "histórico", "historicos", "históricos", "historial", "archivo", "archivado", "archivados",
    "congelado", "congelados", "obsoleto", "obsoletos", "old", "_old",
}


def mas_cercano(raiz: Path, patron: str, *, solo_vigentes: bool = False) -> Path | None:
    """El archivo con ese nombre más cercano a la raíz, sin carpetas excluidas."""
    encontrados = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = [d for d in subcarpetas if d not in EXCLUIDAS
                         and (not solo_vigentes or d.casefold() not in CARPETAS_DE_COPIAS)]
        encontrados += [Path(carpeta) / n for n in nombres if re.fullmatch(patron, n, re.IGNORECASE)]
    if solo_vigentes and encontrados:
        profundidad = min(len(p.parts) for p in encontrados)
        cercanos = sorted(p for p in encontrados if len(p.parts) == profundidad)
        if len(cercanos) > 1:
            raise ErrorDeUso("Registros ambiguos; no se elige ni se escribe uno por orden de carpetas: "
                             + ", ".join(p.relative_to(raiz).as_posix() for p in cercanos))
    return min(encontrados, key=lambda p: len(p.parts), default=None)


def linea_de_estado(raiz: Path) -> str | None:
    reglas = raiz / "AGENTS.md"
    if not reglas.is_file():
        return None
    primeras = [l for l in leer(reglas).split("\n") if l.strip()][:LINEAS_DE_ESTADO]
    for linea in primeras:
        if LINEA_DE_ESTADO.match(linea):
            return linea.strip()
    # Una línea «Estado:» con un valor que no es de los cuatro del kit no se da por inexistente: se devuelve y
    # `retomar` avisa, para que un estado inventado («REACTIVADO EN PARTE») no oculte una pausa.
    for linea in primeras:
        if re.match(r"^Estado:\s*\S", linea):
            return linea.strip()
    return None


RUTA_EN_LINEA = re.compile(r"[`(<]([^`()<>\n]+?\.md)(?:#[^`()<>\n]*)?[`)>]")


def ubicar_memoria(raiz: Path) -> Path | None:
    """La memoria persistente del proyecto. Primero, la que nombra la línea de estado en «Detalle en …»;
    si no, `MEMORIA_PERSISTENTE.md`; si tampoco, otro `MEMORIA_PERSISTENTE…md` que no sea una plantilla."""
    estado = linea_de_estado(raiz)
    if estado and "Detalle en" in estado:
        for m in RUTA_EN_LINEA.finditer(estado.split("Detalle en", 1)[1]):
            candidato = raiz / m.group(1).strip()
            if candidato.is_file():
                return candidato
    exacta = mas_cercano(raiz, r"MEMORIA_PERSISTENTE\.md", solo_vigentes=True)
    if exacta:
        return exacta
    return mas_cercano(raiz, r"(?!.*PLANTILLA)MEMORIA_PERSISTENTE[\w-]*\.md", solo_vigentes=True)


def ubicar_bitacora(raiz: Path) -> Path | None:
    """Prefiere la bitácora junto a la memoria vigente; el descubrimiento automático evita copias."""
    memoria = ubicar_memoria(raiz)
    if memoria:
        junto = memoria.parent / "BITACORA_SESIONES.md"
        if junto.is_file():
            return junto
    return mas_cercano(raiz, r"BITACORA_SESIONES\.md", solo_vigentes=True)


def estado_vigente(texto: str) -> str | None:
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
            return "\n".join(lineas[i:fin]).rstrip()
    return None


MARCAS_DE_CERTEZA = re.compile(r"\[(INFERIDO|INCOMPLETO|PREVISTO)\]|\[vence ([^\]]*)\]")


def marcas_de_certeza(texto_estado: str, hoy: date) -> list[str]:
    """Las líneas del estado vigente con marcas de lo no comprobado (`[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]`) o de un dato que
    caduca (`[vence AAAA-MM-DD]`), para comprobarlas al retomar. Un dato vencido, o con la fecha mal escrita, se dice."""
    resultado = []
    for linea in texto_estado.split("\n"):
        etiquetas = []
        for m in MARCAS_DE_CERTEZA.finditer(linea):
            if m.group(1):
                etiquetas.append(m.group(1))
                continue
            try:
                fecha = date.fromisoformat(m.group(2).strip())
                etiquetas.append("VENCIDO el " + fecha.isoformat() if fecha < hoy else "vence el " + fecha.isoformat())
            except ValueError:
                etiquetas.append(f"FECHA MAL ESCRITA («{m.group(2).strip()}»)")
        if etiquetas:
            resultado.append(f"- {', '.join(etiquetas)}: {linea.strip().lstrip('-* ').strip()[:200]}")
    return resultado


def kb(n: int) -> str:
    return f"{n / 1024:.1f} KB" if n >= 1024 else f"{n} B"


# ---------------------------------------------------------------- marca de cierre en curso

def archivo_de_marca(raiz: Path, carpeta: Path) -> Path:
    """Una marca por proyecto, fuera de él: dentro ensuciaría Git y viajaría por GitHub."""
    clave = identidad(raiz) or hashlib.sha1(os.path.normcase(str(raiz)).encode("utf-8")).hexdigest()
    return carpeta / f"{clave}.json"


def poner_marca(raiz: Path, carpeta: Path, ahora: datetime) -> str:
    """Anota que un cierre empezó; se conserva la hora del primer intento si ya había una."""
    archivo = archivo_de_marca(raiz, carpeta)
    inicio = (leer_marca(raiz, carpeta) or {}).get("inicio") or ahora.isoformat(timespec="seconds")
    carpeta.mkdir(parents=True, exist_ok=True)
    temporal = archivo.with_suffix(".tmp")
    temporal.write_text(json.dumps({"ruta": str(raiz), "inicio": inicio}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    os.replace(temporal, archivo)
    return inicio


def leer_marca(raiz: Path, carpeta: Path) -> dict | None:
    """La marca de cierre en curso; None si no hay; con «error» si no se puede leer (no se ignora)."""
    archivo = archivo_de_marca(raiz, carpeta)
    if not archivo.exists():
        return None
    try:
        datos = json.loads(archivo.read_text(encoding="utf-8"))
        if not isinstance(datos, dict) or not isinstance(datos.get("inicio"), str):
            raise ValueError("estructura inesperada")
        return datos
    except (OSError, ValueError) as error:
        return {"error": f"{archivo} no se puede leer ({error})"}


def anotar_pendientes(raiz: Path, carpeta: Path, ahora: datetime, faltan: list[str]) -> bool:
    """Si hay marca, anota que el cierre se verificó y quedó con pendientes conocidos: la sesión no murió a medias."""
    datos = leer_marca(raiz, carpeta)
    if not datos or "error" in datos:
        return False
    datos.update({"verificado": ahora.isoformat(timespec="seconds"), "faltan": faltan})
    archivo = archivo_de_marca(raiz, carpeta)
    temporal = archivo.with_suffix(".tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    os.replace(temporal, archivo)
    return True


def retirar_marca(raiz: Path, carpeta: Path) -> bool:
    archivo = archivo_de_marca(raiz, carpeta)
    if not archivo.exists():
        return False
    archivo.unlink()
    return True


# ---------------------------------------------------------------- retomar

def informe_retomar(carpeta: Path, archivo_registro: Path, hoy: date, marcas: Path = MARCAS, archivo_carpeta: Path | None = None) -> list[str]:
    raiz, _ = raiz_del_proyecto(carpeta)
    salida = ["# Lectura mecánica para retomar", "", "Generada por código y en solo lectura. No comprende el contenido: la IA lee y decide.", ""]
    try:
        ubicacion = informe_ubicacion(carpeta, archivo_registro, False, hoy)
    except ErrorDeUso as error:
        ubicacion = ["UBICACION: ERROR", f"nota: {error}"]
    # Sin archivo (las pruebas, que no deben leer el del equipo) no se informa de la carpeta de proyectos.
    if archivo_carpeta is not None:
        ubicacion += informe_carpeta_proyectos(raiz, archivo_carpeta)
    salida += ["## Ubicación", ""] + [f"- {l}" for l in ubicacion] + [""]

    marca = leer_marca(raiz, marcas)
    if marca:
        if "error" in marca:
            salida += ["## Cierre en curso", "", f"- CIERRE_INTERRUMPIDO: la marca del cierre no se puede leer; revisa a mano que la memoria, la bitácora y Git estén al día. {marca['error']}", ""]
        elif marca.get("verificado"):
            salida += ["## Cierre con pendientes", "",
                       f"- CIERRE_PENDIENTE: el cierre del {marca['verificado'].replace('T', ' a las ')} se verificó y quedó con pendientes conocidos "
                       "(no se interrumpió). Dilo en el informe y propón resolverlos según su dueño:",
                       *[f"  falta: {f}" for f in marca.get("faltan", [])], ""]
        else:
            pendientes, _ = informe_cierre(carpeta, hoy)
            salida += ["## Cierre en curso", "",
                       f"- CIERRE_INTERRUMPIDO: un cierre empezó el {marca['inicio'].replace('T', ' a las ')} y nunca llegó a verificarse: la sesión se cortó a medias. Dilo antes de actuar y termina lo que falte.",
                       *[f"  {l}" for l in pendientes], ""]

    import cobertura  # aquí y no arriba: cobertura importa este módulo
    try:
        lista = cobertura.requisitos(raiz, "retomar")
    except (cobertura.ErrorDeUso, OSError, ValueError) as error:
        lista, aviso = [], f"- No se pudo armar la lista: {error}. Léela del archivo de reglas y del componente 06 del kit."
    else:
        aviso = None
    salida += ["## Lectura obligatoria al retomar", "",
               "Sale del manifiesto del kit (`lecturas.json`) y de la sección de inicio de AGENTS.md. Esta salida NO sustituye "
               "la lectura: abre cada documento obligatorio en el modo que se indica y, antes de informar, ejecuta "
               "`sesion.py cobertura retomar`; solo con COBERTURA: COMPLETA se informa.", ""]
    salida += [f"- {cobertura.describir(r)}" for r in lista] + ([aviso] if aviso else []) + [""]

    estado = linea_de_estado(raiz)
    memoria = ubicar_memoria(raiz)
    salida += ["## Estado", "", f"- Línea de estado: {estado or 'no hay (AGENTS.md ausente o sin la línea)'}"]
    pausado = bool(estado and re.match(r"^Estado:\s*PAUSADO\b", estado))
    if estado and not LINEA_DE_ESTADO.match(estado):
        salida.append("- AVISO: la línea de estado usa un valor que no es de los cuatro del kit (EN_EJECUCION, PAUSADO, TERMINADO, "
                      "POR_CONFIRMAR). Léela entera: " + ("menciona una PAUSA vigente; " if "PAUSAD" in estado.upper() else "")
                      + "propón corregirla al valor del kit, con el alcance después de la decisión.")
    if pausado:
        salida.append("- **El proyecto está PAUSADO: no se retoma; `/kit-reactivar` lo levanta.**")
    ajustes = raiz / ".claude" / "settings.json"
    if ajustes.is_file() and '"deny"' in leer(ajustes):
        salida.append("- `.claude/settings.json` tiene reglas de denegación: probablemente el bloqueo de escritura de una pausa.")
    texto_estado = None
    if memoria:
        contenido = leer(memoria)
        texto_estado = estado_vigente(contenido)
        salida.append(f"- Memoria: `{memoria.relative_to(raiz).as_posix()}` ({kb(memoria.stat().st_size)}); estado vigente: "
                      + (kb(len(texto_estado.encode('utf-8'))) if texto_estado is not None else "sin apartado «Estado vigente»"))
        if texto_estado and estado:
            en_linea = re.match(r"^Estado:\s*(\w+)", estado)
            if en_linea and en_linea.group(1) == "EN_EJECUCION" and re.search(r"\bPAUSAD[OA]\b", texto_estado):
                salida.append("- POSIBLE DISCREPANCIA (heurística): la línea dice EN_EJECUCION y el estado vigente menciona una pausa.")
            if en_linea and en_linea.group(1) == "PAUSADO" and not re.search(r"\bPAUSAD[OA]\b", texto_estado):
                salida.append("- POSIBLE DISCREPANCIA (heurística): la línea dice PAUSADO y el estado vigente no la menciona.")
    else:
        salida.append("- Memoria persistente: no se encontró (ni la que nombra la línea de estado ni `MEMORIA_PERSISTENTE.md`).")
    salida.append("")
    if texto_estado:
        recortado = texto_estado.encode("utf-8")[:MOSTRAR_ESTADO].decode("utf-8", errors="ignore")
        salida += ["## Estado vigente (tal como está escrito)", "", recortado] + (["", f"(recortado a {kb(MOSTRAR_ESTADO)}; el resto está en el archivo)"] if len(texto_estado.encode("utf-8")) > MOSTRAR_ESTADO else []) + [""]

    marcadas = marcas_de_certeza(texto_estado, hoy) if texto_estado else []
    if marcadas:
        salida += ["## Marcas de lo no comprobado en el estado vigente", "",
                   "Lo marcado lo dejó escrito una sesión anterior sin haberlo comprobado, a medias, sin hacer o con fecha de vencimiento. "
                   "Compruébalo antes de apoyarte en ello y dilo en el informe; si ya se comprobó, quita la marca al cerrar.", ""] + marcadas + [""]
    salida += ["## Git", ""]
    if (git(raiz, "rev-parse", "--is-inside-work-tree") or "") != "true":
        salida += ["- No es un repositorio Git: es requisito del kit; hay que resolverlo.", ""]
    else:
        rama = git(raiz, "rev-parse", "--abbrev-ref", "HEAD") or "(sin commits)"
        cambios = [l for l in (git(raiz, "status", "--porcelain") or "").split("\n") if l]
        salida += [f"- Rama: `{rama}`. Cambios sin guardar: {len(cambios)}."]
        salida += [f"  {l}" for l in cambios[:10]] + ([f"  (+{len(cambios) - 10} más)"] if len(cambios) > 10 else [])
        edad = antiguedad_de_cambios(raiz, hoy) if cambios else None
        if edad:
            dias, borrados = edad
            sin_fecha = f"; {borrados} borrados no tienen fecha" if borrados else ""
            aviso = " Conviene guardarlos en un commit o decidir qué se descarta: el trabajo sin commit se pierde con facilidad." if dias >= 7 else ""
            salida.append(f"- Antigüedad de los cambios sin guardar (heurística, por la fecha de modificación de los archivos): el más antiguo es de hace {dias} días{sin_fecha}.{aviso}")
        contador = git(raiz, "rev-list", "--left-right", "--count", "@{u}...HEAD")
        if contador:
            detras, adelante = contador.split()
            salida.append(f"- Respecto de su remoto, sin hacer `git fetch`: {adelante} commits por subir, {detras} por traer.")
        else:
            salida.append("- Sin remoto configurado para esta rama.")
        commits = git(raiz, "log", "-5", "--format=%h · %cs · %s") or ""
        salida += ["- Últimos commits:"] + [f"  {l}" for l in commits.split("\n") if l]
        salida.append("")

    salida += ["## Documentos y tamaños", ""]
    filas = [("AGENTS.md", raiz / "AGENTS.md"), ("INICIO_PROYECTO.md", raiz / "INICIO_PROYECTO.md"), ("Memoria", memoria)]
    for etiqueta, patron in NOMBRES_DE_REGISTRO:
        filas.append((etiqueta, mas_cercano(raiz, rf".*{patron}.*\.md")))
    for etiqueta, ruta in filas:
        if ruta and ruta.is_file():
            tamano = ruta.stat().st_size
            nota = " · registro histórico de más de 60 KB: no se lee entero" if etiqueta in ("Decisiones", "Bitácora", "CHANGELOG", "Historia") and tamano > TOPE_REGISTRO \
                else (" · de más de 20 KB: se lee por secciones" if tamano > TOPE_DOCUMENTO else "")
            salida.append(f"- {etiqueta}: `{ruta.relative_to(raiz).as_posix()}` {kb(tamano)}{nota}")
    bitacora = ubicar_bitacora(raiz)
    if bitacora:
        ultimas = [l for l in leer(bitacora).split("\n") if (l.startswith("|") and not l.startswith(("| Fecha", "|---")))
                   or LINEA_DE_BITACORA_EN_LISTA.match(l)][-3:]
        salida += ["", "## Últimas líneas de la bitácora", ""] + [f"- {l[:200]}" for l in ultimas]
    return salida


# ---------------------------------------------------------------- cierre

def informe_cierre(carpeta: Path, hoy: date, sin_cambios: bool = False) -> tuple[list[str], bool]:
    """Verifica el cierre de la sesión y dice qué falta. Solo lee. Con `sin_cambios` (la sesión no tuvo cambios
    materiales y el comando manda no editar), el estado vigente no tiene que llevar la fecha de hoy y su tamaño
    previo es un aviso, no una falta de esta sesión."""
    raiz, _ = raiz_del_proyecto(carpeta)
    faltan, hechos, avisos = [], [], []
    memoria = ubicar_memoria(raiz)
    if not memoria:
        faltan.append("no se encontró la memoria persistente (ni la que nombra la línea de estado ni `MEMORIA_PERSISTENTE.md`)")
    else:
        texto_estado = estado_vigente(leer(memoria))
        if texto_estado is None:
            faltan.append("la memoria no tiene un apartado «Estado vigente»")
        elif sin_cambios:
            hechos.append("sesión sin cambios materiales: el estado vigente no se reescribe")
        elif hoy.isoformat() not in texto_estado:
            faltan.append(f"el estado vigente de la memoria no lleva la fecha de hoy ({hoy.isoformat()})")
        else:
            hechos.append("el estado vigente de la memoria lleva la fecha de hoy")
        if texto_estado is not None and len(texto_estado.encode("utf-8")) > TOPE_ESTADO:
            (avisos if sin_cambios else faltan).append(
                f"el estado vigente pesa {len(texto_estado.encode('utf-8'))} bytes y debería caber en unos {TOPE_ESTADO}")
    bitacora = ubicar_bitacora(raiz)
    if not bitacora:
        faltan.append("no hay `BITACORA_SESIONES.md`")
    elif not any(l.startswith(f"| {hoy.isoformat()} |") or ((m := LINEA_DE_BITACORA_EN_LISTA.match(l)) and m.group(1) == hoy.isoformat())
                 for l in leer(bitacora).split("\n")):
        faltan.append("la bitácora no tiene la línea de esta sesión (hoy)")
    else:
        hechos.append("la bitácora tiene la línea de hoy")
    if (git(raiz, "rev-parse", "--is-inside-work-tree") or "") != "true":
        faltan.append("no es un repositorio Git (requisito del kit)")
    else:
        cambios = [l for l in (git(raiz, "status", "--porcelain") or "").split("\n") if l]
        if cambios:
            faltan.append(f"hay {len(cambios)} cambios sin guardar en Git")
        else:
            hechos.append("Git no tiene cambios sin guardar")
        contador = git(raiz, "rev-list", "--left-right", "--count", "@{u}...HEAD")
        if contador is None:
            hechos.append("la rama no tiene remoto configurado (no hay nada que subir)")
        else:
            adelante = int(contador.split()[1])
            (faltan if adelante else hechos).append(f"hay {adelante} commits sin subir al remoto" if adelante else "no hay commits sin subir al remoto")
    completo = not faltan
    lineas = [f"CIERRE: {'COMPLETO' if completo else 'INCOMPLETO'}"]
    lineas += [f"ok: {h}" for h in hechos] + [f"falta: {f}" for f in faltan] + [f"aviso: {a}" for a in avisos]
    return lineas, completo
