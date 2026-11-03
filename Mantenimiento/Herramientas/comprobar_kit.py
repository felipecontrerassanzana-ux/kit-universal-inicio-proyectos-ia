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
  comandos    el README y el manual solo nombran comandos que existen, y cada
              comando existente aparece en los dos

Sale con 0 si no hay problemas y con 1 si encuentra alguno.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ENLACE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
ENCABEZADO = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
VERSION_README = re.compile(r"Versión metodológica: (\d+\.\d+\.\d+)")
VERSION_CHANGELOG = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
VERSION_README_PIE = re.compile(r"\*\*Versión (\d+\.\d+\.\d+), del")

COMANDO = re.compile(r"(?<![\w/])[/@](kit-[a-z]+)\b")
COMANDOS_CARPETA = "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills"
DOCUMENTOS_DE_COMANDOS = ("README.md", "MANUAL_USUARIO.md")

# Índices de registros divididos: archivo índice y carpeta de sus tramos.
INDICES = (
    ("Mantenimiento/REGISTRO_MEJORAS_KIT.md", "Mantenimiento/Registro_mejoras"),
    ("Mantenimiento/MEMORIA_HISTORIA_KIT.md", "Mantenimiento/Historia_memoria"),
)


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
    return [f"version: README dice {v} y el CHANGELOG {esperada}" for v in menciones if v != esperada]


def comprobar_marcadores(raiz: Path) -> list[str]:
    problemas = []
    for archivo in sorted((raiz / "04_Recursos_Reutilizables/Plantillas").glob("*.md")):
        for n, linea in enumerate(archivo.read_text(encoding="utf-8").split("\n"), 1):
            if "[RUTA_DEL_KIT]" in linea:
                problemas.append(f"marcadores: {archivo.name}:{n} escribe la ruta del kit")
    return problemas


def comprobar_indices(raiz: Path) -> list[str]:
    problemas = []
    for indice, carpeta in INDICES:
        archivo_indice = raiz / indice
        if not archivo_indice.exists():
            continue  # el kit puede no tener aún ese registro dividido
        texto = archivo_indice.read_text(encoding="utf-8")
        enlazados = set(re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", texto))
        enlazados = {Path(e).name for e in enlazados if Path(e).parent.name == Path(carpeta).name}
        for tramo in sorted((raiz / carpeta).glob("*.md")):
            if tramo.name not in enlazados:
                problemas.append(f"indices: {tramo.name} no está enlazado desde {indice}")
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


def comprobar(raiz: Path) -> list[str]:
    return (comprobar_enlaces(raiz) + comprobar_version(raiz)
            + comprobar_marcadores(raiz) + comprobar_indices(raiz)
            + comprobar_comandos(raiz))


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    analizador.add_argument("--raiz", type=Path, default=Path.cwd(), help="raíz del repositorio del kit")
    args = analizador.parse_args()
    raiz = args.raiz.resolve()
    problemas = comprobar(raiz)
    for problema in problemas:
        print(problema)
    print(f"{len(problemas)} problema(s) en {len(archivos_md(raiz))} documentos.")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
