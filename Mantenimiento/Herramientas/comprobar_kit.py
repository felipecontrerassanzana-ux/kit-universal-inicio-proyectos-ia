"""Comprueba la coherencia del kit: enlaces, versión, marcadores e índices.

Es una herramienta del mantenimiento, no de los proyectos. Solo lee: no
modifica nada. Uso, desde la raíz del repositorio:

    python -I Mantenimiento/Herramientas/comprobar_kit.py [--raiz RUTA]

Comprobaciones:
  enlaces     cada enlace relativo de un .md apunta a un archivo que existe y,
              si lleva ancla, a un encabezado que existe (cálculo de anclas
              como el de GitHub: se aproxima, no es idéntico en todos los casos)
  version     el README y el CHANGELOG dicen la misma versión
  marcadores  las plantillas no escriben la ruta del kit (`[RUTA_DEL_KIT]`),
              según la regla de la 3.5.0
  indices     cada índice de registro dividido enlaza todos los tramos de su
              carpeta
  raiz        cada archivo de la raíz figura en la lista «Raíz del kit» de
              AGENTS.md (RK-151); sin esa lista no se comprueba
  comandos    el README y el manual solo nombran comandos que existen, y cada
              comando existente aparece en los dos
  skills      cada comando cumple lo que la especificación Agent Skills pide de
              un SKILL.md: name igual a su carpeta y bien formado, description
              de 1 a 1024 caracteres y menos de 500 líneas

Análisis estático (analisis): además de lo anterior, corre en local lo mismo que
el flujo de GitHub, ruff sobre los .py y PSScriptAnalyzer sobre los .ps1 y .psm1,
con las versiones que fija .github/workflows/comprobar.yml. Si falta una de las
dos herramientas, lo dice como problema y da el comando para instalarla, en
vez de saltarse el análisis. Con --sin-analisis se omite (el flujo de GitHub lo
usa porque corre los analizadores en pasos propios).

Aviso (no cambia la salida): repeticiones. Lista los pares de documentos que
comparten frases idénticas de al menos 80 caracteres, sin contar los registros
históricos, que repiten por diseño. Se pide con --repeticiones.

Sale con 0 si no hay problemas y con 1 si encuentra alguno.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion"))
from tramos_registro import tramo_activo  # noqa: E402

ENLACE = re.compile(r"(?<!\!)\[[^\]]*\]\((<[^>\n]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)")
ENCABEZADO = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
VERSION_README = re.compile(r"Versión metodológica: (\d+\.\d+\.\d+)")
VERSION_CHANGELOG = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
VERSION_README_PIE = re.compile(r"\*\*Versión (\d+\.\d+\.\d+), del")
# Cabecera del manual; las referencias «kit X» de las primeras diez líneas se comprueban aparte.
VERSION_EN_CABECERAS = re.compile(r"Versión del kit (\d+\.\d+\.\d+)")

COMANDO = re.compile(r"(?<![\w/-])(?:[/@$])?(kit-[a-z]+)(?![\w-])")
COMANDOS_CARPETA = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
DOCUMENTOS_DE_COMANDOS = ("README.md", "MANUAL_USUARIO.md")
NOMBRE_DE_SKILL = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Índices de registros divididos: archivo índice y carpeta de sus tramos.
INDICES = (
    ("Mantenimiento/CASOS_DE_TRASPASO.md", "Mantenimiento/Casos_de_traspaso"),
    ("Mantenimiento/REGISTRO_MEJORAS_KIT.md", "Mantenimiento/Registro_mejoras"),
    ("Mantenimiento/MEMORIA_HISTORIA_KIT.md", "Mantenimiento/Historia_memoria"),
)

# Documentos que repiten por diseño: registros fechados y changelogs.
SIN_REPETICIONES = (
    "Mantenimiento/Casos_de_traspaso/",
    "Mantenimiento/Registro_mejoras/", "Mantenimiento/Historia_memoria/",
    "Mantenimiento/CASOS_DE_TRASPASO.md", "Mantenimiento/BITACORA_SESIONES.md",
    "CHANGELOG.md", "Documentos/CHANGELOG_ANTERIOR.md",
)
LARGO_MINIMO_FRASE = 80

FLUJO = ".github/workflows/comprobar.yml"
CONFIG_POWERSHELL = "04_Recursos_Reutilizables/Codigo/Instalador_del_kit/PSScriptAnalyzerSettings.psd1"
RUFF_FIJADO = re.compile(r"ruff==(\d+\.\d+\.\d+)")
PSA_FIJADO = re.compile(r"PSScriptAnalyzer -RequiredVersion (\d+\.\d+\.\d+)")
# Salida de PSScriptAnalyzer: archivo|línea|regla|mensaje. Corre en pwsh (7) o, si no hay, en powershell.exe (5.1)
SCRIPT_PSA = """
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$modulo = Get-Module -ListAvailable PSScriptAnalyzer | Sort-Object Version -Descending | Select-Object -First 1
if (-not $modulo) { Write-Output 'FALTA'; exit 0 }
Write-Output ('VERSION|' + $modulo.Version)
Import-Module PSScriptAnalyzer
$config = (Resolve-Path '@CONFIG@').Path
foreach ($archivo in (git ls-files '*.ps1' '*.psm1')) {
    foreach ($h in (Invoke-ScriptAnalyzer -Path $archivo -Settings $config)) {
        Write-Output ('HALLAZGO|' + $archivo + '|' + $h.Line + '|' + $h.RuleName + '|' + $h.Message)
    }
}
"""


def archivos_md(raiz: Path) -> list[Path]:
    """Los .md que Git sigue; si no hay Git, todos los de la carpeta."""
    try:
        salida = subprocess.run(
            ["git", "ls-files", "-z", "--", "*.md"],
            cwd=raiz, capture_output=True, check=True,
        ).stdout.decode("utf-8")
        rutas = [raiz / p for p in salida.split("\0") if p]
    except (OSError, subprocess.CalledProcessError):
        rutas = [p for p in raiz.rglob("*.md") if ".git" not in p.parts]
    return sorted(p for p in rutas if p.is_file())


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


def ancla_de(titulo: str) -> str:
    """Ancla de un encabezado, al estilo de GitHub."""
    titulo = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titulo)
    titulo = re.sub(r"[*_`]", "", titulo).strip().lower()
    titulo = unicodedata.normalize("NFC", titulo)
    titulo = "".join(c for c in titulo if c.isalnum() or c in " -_")
    return titulo.replace(" ", "-")


def anclas_de(archivo: Path, cache: dict[Path, set[str]]) -> set[str]:
    if archivo not in cache:
        vistas: dict[str, int] = {}
        anclas = set()
        for _, linea in sin_bloques(archivo.read_text(encoding="utf-8")):
            m = ENCABEZADO.match(linea)
            if not m:
                continue
            base = ancla_de(m.group(1))
            repetida = vistas.get(base, 0)
            vistas[base] = repetida + 1
            anclas.add(base if repetida == 0 else f"{base}-{repetida}")
        cache[archivo] = anclas
    return cache[archivo]


def comprobar_enlaces(raiz: Path) -> list[str]:
    problemas = []
    cache: dict[Path, set[str]] = {}
    for archivo in archivos_md(raiz):
        rel = archivo.relative_to(raiz).as_posix()
        for n, linea in sin_bloques(archivo.read_text(encoding="utf-8")):
            for objetivo in ENLACE.findall(re.sub(r"`[^`]*`", "", linea)):
                objetivo = objetivo.strip("<>")
                if re.match(r"^[a-z][a-z0-9+.-]*:", objetivo, re.IGNORECASE):
                    continue
                ruta, _, ancla = objetivo.partition("#")
                ruta = unquote(ruta)
                destino = archivo if not ruta else (archivo.parent / ruta).resolve()
                if not destino.exists():
                    problemas.append(f"enlaces: {rel}:{n} apunta a «{objetivo}», que no existe")
                elif ancla and destino.suffix == ".md":
                    if unquote(ancla).lower() not in anclas_de(destino, cache):
                        problemas.append(f"enlaces: {rel}:{n} apunta a «{objetivo}», sin ese encabezado")
    return problemas + comprobar_imagenes_html(raiz)


def comprobar_imagenes_html(raiz: Path) -> list[str]:
    """Rutas locales src/srcset de picture, excluyendo ejemplos de código."""
    problemas = []
    for archivo in archivos_md(raiz):
        texto = "\n".join(re.sub(r"`[^`]*`", "", l) for _, l in sin_bloques(archivo.read_text(encoding="utf-8")))
        for etiqueta in re.finditer(r"<(?:source|img)\b[^>]*>", texto, re.I):
            for atributo, _, valor in re.findall(r"\b(srcset|src)\s*=\s*([\"'])(.*?)\2", etiqueta.group(), re.I | re.S):
                if valor.lstrip().lower().startswith("data:"):
                    continue
                rutas = [c.strip().split()[0] for c in valor.split(",") if c.strip()] if atributo.lower() == "srcset" else [valor]
                for ruta in rutas:
                    if re.match(r"^[a-z][a-z0-9+.-]*:|^//|^#", ruta, re.I):
                        continue
                    ruta = unquote(ruta.split("#", 1)[0].split("?", 1)[0])
                    destino = raiz / ruta.lstrip("/") if ruta.startswith("/") else archivo.parent / ruta
                    if not destino.is_file():
                        problemas.append(f"enlaces: {archivo.relative_to(raiz).as_posix()} {atributo} apunta a «{ruta}», que no existe")
    return problemas


def comprobar_version(raiz: Path) -> list[str]:
    """README y CHANGELOG dicen la misma versión.

    Las fuentes de los comandos no llevan marca de versión: la escribe el
    instalador (`instalar.py`) al copiarlas, así que no se comprueban aquí.
    """
    texto_readme = (raiz / "README.md").read_text(encoding="utf-8")
    cambios = VERSION_CHANGELOG.search((raiz / "CHANGELOG.md").read_text(encoding="utf-8"))
    if not cambios:
        return ["version: no se encontró la versión en CHANGELOG.md"]
    esperada = cambios.group(1)
    menciones = VERSION_README.findall(texto_readme) + VERSION_README_PIE.findall(texto_readme)
    if not menciones:
        return ["version: no se encontró la versión en README.md"]
    problemas = [f"version: README dice {v} y el CHANGELOG {esperada}" for v in menciones if v != esperada]
    for archivo in sorted(raiz.rglob("*.md")):
        partes = archivo.relative_to(raiz).parts
        if "Mantenimiento" in partes or archivo.name.startswith("CHANGELOG") or ".git" in partes:
            continue
        contenido = archivo.read_text(encoding="utf-8", errors="ignore")
        cabecera = "\n".join(l for n, l in sin_bloques(contenido) if n <= 10)
        versiones = set(VERSION_EN_CABECERAS.findall(contenido)) | set(re.findall(r"\bkit\s+(\d+\.\d+\.\d+)\b", cabecera, re.I))
        for v in sorted(versiones):
            if v != esperada:
                problemas.append(f"version: {archivo.relative_to(raiz).as_posix()} dice kit {v} y el CHANGELOG {esperada}")
    return problemas


def comprobar_marcadores(raiz: Path) -> list[str]:
    problemas = []
    for archivo in sorted((raiz / "04_Recursos_Reutilizables/Plantillas").glob("*.md")):
        for n, linea in enumerate(archivo.read_text(encoding="utf-8").split("\n"), 1):
            if "[RUTA_DEL_KIT]" in linea:
                problemas.append(f"marcadores: {archivo.name}:{n} escribe la ruta del kit")
    return problemas


def comprobar_raiz(raiz: Path) -> list[str]:
    """Cada archivo de la raíz del kit debe estar en la lista «Raíz del kit» de AGENTS.md (RK-151).

    Mira los archivos que Git sigue; sin Git, los que hay. Sin esa lista en AGENTS.md no comprueba nada."""
    agentes = raiz / "AGENTS.md"
    if not agentes.exists():
        return []
    lineas = [l for l in agentes.read_text(encoding="utf-8").split("\n") if l.startswith("- Raíz del kit")]
    if not lineas:
        return []
    permitidos = set(re.findall(r"`([^`]+)`", lineas[0]))
    try:
        r = subprocess.run(["git", "-C", str(raiz), "ls-files", "-z"], capture_output=True, timeout=60)
        seguidos = r.stdout.decode("utf-8", errors="replace").split("\0") if r.returncode == 0 else []
    except (OSError, subprocess.SubprocessError):
        seguidos = []
    en_raiz = {a for a in seguidos if a and "/" not in a} or {p.name for p in raiz.iterdir() if p.is_file()}
    return [f"raiz: `{nombre}` está en la raíz y no figura en la lista «Raíz del kit» de AGENTS.md; muévelo a una carpeta o agrégalo a la lista"
            for nombre in sorted(en_raiz - permitidos)]


def comprobar_indices(raiz: Path) -> list[str]:
    problemas = []
    for indice, carpeta in INDICES:
        archivo_indice = raiz / indice
        if not archivo_indice.exists():
            continue  # el kit puede no tener aún ese registro dividido
        texto = archivo_indice.read_text(encoding="utf-8")
        enlazados = {e.strip("<>").split("#", 1)[0] for e in ENLACE.findall(texto)}
        enlazados = {Path(e).name for e in enlazados if Path(e).parent.name == Path(carpeta).name}
        for tramo in sorted((raiz / carpeta).glob("*.md")):
            if tramo.name not in enlazados:
                problemas.append(f"indices: {tramo.name} no está enlazado desde {indice}")
        # Solo el tramo activo recibe entradas; los antiguos conservan su formato.
        try:
            activo = tramo_activo(archivo_indice, texto)
        except ValueError as error:
            problemas.append(f"indices: {error}")
            continue
        for tramo in ([activo[0]] if activo else []):
            lineas_del_indice = {l.strip() for l in texto.split("\n")}
            for titulo in re.findall(r"(?m)^## (.+)$", tramo.read_text(encoding="utf-8")):
                if f"- {titulo.strip()}" not in lineas_del_indice:
                    problemas.append(f"indices: la entrada «{titulo.strip()[:60]}» de {tramo.name} no tiene su línea en {indice}")
    return problemas


def comprobar_comandos(raiz: Path) -> list[str]:
    carpeta = raiz / COMANDOS_CARPETA
    if not carpeta.is_dir():
        return []
    existentes = {d.name for d in carpeta.iterdir() if d.is_dir()}
    problemas = []
    for nombre in DOCUMENTOS_DE_COMANDOS:
        archivo = raiz / nombre
        if not archivo.exists():
            continue
        mencionados: set[str] = set()
        for n, linea in enumerate(archivo.read_text(encoding="utf-8").split("\n"), 1):
            for comando in COMANDO.findall(linea):
                mencionados.add(comando)
                if comando not in existentes:
                    problemas.append(f"comandos: {nombre}:{n} nombra «{comando}», que no existe")
        for comando in sorted(existentes - mencionados):
            problemas.append(f"comandos: {nombre} no menciona «{comando}»")
    return problemas


def comprobar_skills(raiz: Path) -> list[str]:
    """Cada comando cumple lo que la especificación Agent Skills pide de un SKILL.md."""
    carpeta = raiz / COMANDOS_CARPETA
    if not carpeta.is_dir():
        return []
    problemas = []
    for skill in sorted(p for p in carpeta.iterdir() if (p / "SKILL.md").is_file()):
        texto = (skill / "SKILL.md").read_text(encoding="utf-8")
        donde = f"skills: {skill.name}/SKILL.md"
        cabecera = re.match(r"---\n(.*?)\n---\n", texto, re.DOTALL)
        campos = {}
        if cabecera:
            for linea in cabecera.group(1).split("\n"):
                clave, separador, valor = linea.partition(":")
                if separador and not linea.startswith((" ", "\t")):
                    campos[clave.strip()] = valor.strip().strip("\"'")
        else:
            problemas.append(f"{donde} no empieza con un encabezado entre «---»")
        nombre = campos.get("name", "")
        if nombre != skill.name:
            problemas.append(f"{donde}: name es «{nombre}» y debe coincidir con la carpeta «{skill.name}»")
        if not NOMBRE_DE_SKILL.match(nombre) or len(nombre) > 64:
            problemas.append(f"{donde}: name «{nombre}» no cumple a-z, 0-9 y guiones, sin guion al borde ni doble, de hasta 64 caracteres")
        descripcion = campos.get("description", "")
        if not 1 <= len(descripcion) <= 1024:
            problemas.append(f"{donde}: description tiene {len(descripcion)} caracteres y debe tener entre 1 y 1024")
        lineas = texto.count("\n") + 1
        if lineas >= 500:
            problemas.append(f"{donde} tiene {lineas} líneas y la especificación recomienda menos de 500")
    return problemas


def frases_de(texto: str) -> set[str]:
    """Frases largas normalizadas (sin viñetas, énfasis ni espacios dobles)."""
    frases = set()
    for _, linea in sin_bloques(texto):
        linea = re.sub(r"[*_`>#|-]+", " ", linea)
        for frase in re.split(r"(?<=[.;:])\s+", " ".join(linea.split())):
            if len(frase) >= LARGO_MINIMO_FRASE:
                frases.add(frase.lower())
    return frases


def avisar_repeticiones(raiz: Path) -> list[str]:
    """Pares de documentos con frases idénticas, del que más comparte al que menos."""
    dueños: dict[str, list[Path]] = {}
    for archivo in archivos_md(raiz):
        relativa = archivo.relative_to(raiz).as_posix()
        if relativa.startswith(SIN_REPETICIONES):
            continue
        for frase in frases_de(archivo.read_text(encoding="utf-8")):
            dueños.setdefault(frase, []).append(archivo)
    pares: dict[tuple[str, str], list[int]] = {}
    for frase, archivos in dueños.items():
        for i, a in enumerate(archivos):
            for b in archivos[i + 1:]:
                clave = (a.relative_to(raiz).as_posix(), b.relative_to(raiz).as_posix())
                cuenta = pares.setdefault(clave, [0, 0])
                cuenta[0] += 1
                cuenta[1] += len(frase.encode("utf-8"))
    ordenados = sorted(pares.items(), key=lambda par: -par[1][1])
    return [f"repetición: {a} y {b} comparten {n} frase(s), {t / 1024:.1f} KB"
            for (a, b), (n, t) in ordenados]


def version_fijada(raiz: Path, patron: re.Pattern[str]) -> str | None:
    flujo = raiz / FLUJO
    if not flujo.is_file():
        return None
    m = patron.search(flujo.read_text(encoding="utf-8"))
    return m.group(1) if m else None


def analizar_python(raiz: Path) -> tuple[list[str], list[str]]:
    """ruff sobre los .py. Devuelve (problemas, avisos)."""
    # Sin -I: el hijo debe ver el sitio de usuario, donde `pip install --user` deja ruff
    ejecutables = [[sys.executable, "-m", "ruff"]]
    if shutil.which("ruff"):
        ejecutables.append(["ruff"])
    for base in ejecutables:
        try:
            v = subprocess.run(base + ["--version"], cwd=raiz, capture_output=True, text=True, encoding="utf-8")
        except OSError:
            continue
        if v.returncode != 0:
            continue
        avisos = []
        fijada = version_fijada(raiz, RUFF_FIJADO)
        puesta = v.stdout.split()[-1] if v.stdout.split() else ""
        if fijada and puesta != fijada:
            avisos.append(f"analisis: ruff {puesta} en este equipo y {fijada} fijado en el flujo de GitHub")
        r = subprocess.run(base + ["check", "--output-format=concise"], cwd=raiz, capture_output=True,
                           text=True, encoding="utf-8")
        if r.returncode == 0:
            return [], avisos
        lineas = [l for l in r.stdout.splitlines() if l.strip() and not l.startswith(("Found ", "[*]", "No fixes"))]
        return [f"analisis: ruff {l}" for l in lineas] or [f"analisis: ruff falló: {r.stderr.strip()[:200]}"], avisos
    fijada = version_fijada(raiz, RUFF_FIJADO) or "la versión fijada en el flujo"
    return [f"analisis: falta ruff, el análisis de Python no se pudo correr; instálalo con "
            f"`python -m pip install --user ruff=={fijada}`"], []


def analizar_powershell(raiz: Path) -> tuple[list[str], list[str]]:
    """PSScriptAnalyzer sobre los .ps1 y .psm1. Devuelve (problemas, avisos)."""
    if not (raiz / CONFIG_POWERSHELL).is_file():
        return [], []
    fijada = version_fijada(raiz, PSA_FIJADO)
    orden = fijada or "la versión fijada en el flujo"
    instalar = (f"`Install-Module PSScriptAnalyzer -RequiredVersion {fijada} -Scope CurrentUser`"
                if fijada else "`Install-Module PSScriptAnalyzer -Scope CurrentUser`")
    interprete = next((p for p in ("pwsh", "powershell") if shutil.which(p)), None)
    if interprete is None:
        return [f"analisis: falta PowerShell, el análisis de los scripts no se pudo correr (PSScriptAnalyzer {orden})"], []
    r = subprocess.run([interprete, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", SCRIPT_PSA.replace("@CONFIG@", CONFIG_POWERSHELL)],
                       cwd=raiz, capture_output=True, text=True, encoding="utf-8", errors="replace")
    salida = [l.strip() for l in r.stdout.splitlines() if l.strip()]
    if not salida or salida[0] == "FALTA":
        return [f"analisis: falta PSScriptAnalyzer, el análisis de los scripts no se pudo correr; instálalo con {instalar}"], []
    avisos = []
    problemas = []
    for l in salida:
        partes = l.split("|", 4)
        if partes[0] == "VERSION" and len(partes) > 1:
            if fijada and partes[1] != fijada:
                avisos.append(f"analisis: PSScriptAnalyzer {partes[1]} en este equipo y {fijada} fijado en el flujo de GitHub")
        elif partes[0] == "HALLAZGO" and len(partes) == 5:
            problemas.append(f"analisis: {partes[1]}:{partes[2]} {partes[3]}: {partes[4]}")
    if r.returncode != 0 and not problemas:
        problemas.append(f"analisis: PSScriptAnalyzer falló: {r.stderr.strip()[:200]}")
    return problemas, avisos


def analizar(raiz: Path) -> tuple[list[str], list[str]]:
    """Análisis estático local de Python y PowerShell. Devuelve (problemas, avisos)."""
    problemas, avisos = analizar_python(raiz)
    p2, a2 = analizar_powershell(raiz)
    return problemas + p2, avisos + a2


def comprobar(raiz: Path) -> list[str]:
    return (comprobar_enlaces(raiz) + comprobar_version(raiz)
            + comprobar_marcadores(raiz) + comprobar_indices(raiz)
            + comprobar_comandos(raiz) + comprobar_skills(raiz) + comprobar_raiz(raiz))


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    analizador.add_argument("--raiz", type=Path, default=Path.cwd(), help="raíz del repositorio del kit")
    analizador.add_argument("--sin-analisis", action="store_true",
                            help="omite ruff y PSScriptAnalyzer (el flujo de GitHub los corre en pasos propios)")
    analizador.add_argument("--repeticiones", action="store_true",
                            help="avisa de frases idénticas entre documentos (no cambia la salida)")
    args = analizador.parse_args()
    raiz = args.raiz.resolve()
    problemas = comprobar(raiz)
    avisos_analisis: list[str] = []
    if not args.sin_analisis:
        extra, avisos_analisis = analizar(raiz)
        problemas += extra
    for problema in problemas:
        print(problema)
    for aviso in avisos_analisis:
        print(f"aviso: {aviso}")
    if args.repeticiones:
        avisos = avisar_repeticiones(raiz)
        for aviso in avisos[:15]:
            print(aviso)
        print(f"{len(avisos)} par(es) de documentos con frases repetidas (aviso, no es un problema).")
    print(f"{len(problemas)} problema(s) en {len(archivos_md(raiz))} documentos.")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
