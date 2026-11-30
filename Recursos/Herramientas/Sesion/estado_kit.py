"""Compara el kit de este equipo con GitHub y con los comandos instalados, para avisar al retomar.

Uso:

    python estado_kit.py [--kit RUTA] [--segundos N]

Dice, en pocas líneas: la versión del kit local, la última publicada en GitHub (la etiqueta `vX.Y.Z` más nueva
de la rama principal; sin etiquetas, la punta de la rama), si hay acceso al repositorio y si los comandos
instalados están al día. Solo consulta: `git fetch` actualiza las referencias del repositorio,
no los archivos del kit, y nunca pide credenciales (sin acceso, lo dice y sigue). Una consulta lenta se
corta a los pocos segundos. Ver también `Recursos/Herramientas/Instalador/pasos/13-actualizar-kit.ps1`, que actualiza.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]
SEGUNDOS = 12
AUTENTICACION = re.compile(
    r"authentication failed|could not read username|terminal prompts disabled|repository not found|"
    r"returned error: 40[134]|permission denied|access denied|invalid credentials|not authorized", re.I)
VERSION = re.compile(r"Versión metodológica:\s*\**([0-9]+\.[0-9]+\.[0-9]+)|\bVersión\s+\**([0-9]+\.[0-9]+\.[0-9]+)", re.I)
VERSION_COMANDO = re.compile(r"<!-- kit-universal:version ([^ >]+) -->")


def carpetas_de_comandos(inicio: Path | None = None) -> list[Path]:
    """Carpetas de instalación propias de Claude Code, Codex y OpenCode."""
    base = inicio or Path.home()
    return [base / ".claude" / "skills", base / ".agents" / "skills", base / ".config" / "opencode" / "skills"]


def version_de(texto: str) -> str:
    """La primera versión X.Y.Z que declara el README del kit (la de su encabezado)."""
    for linea in texto.splitlines()[:40]:
        encontrada = VERSION.search(linea)
        if encontrada:
            return encontrada.group(1) or encontrada.group(2)
    return ""


def git(kit: Path, *args: str, segundos: int = SEGUNDOS) -> tuple[int, str, str]:
    """Una orden de Git sin preguntas interactivas y con tope de tiempo. Código -1 si se agotó o no hay Git."""
    entorno = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never", LC_ALL="C")
    try:
        r = subprocess.run(["git", "-C", str(kit), *args], capture_output=True, timeout=segundos, env=entorno)
    except subprocess.TimeoutExpired:
        return -1, "", "tiempo agotado"
    except OSError as error:
        return -1, "", str(error)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip(), r.stderr.decode("utf-8", "replace").strip()


def comandos_instalados(inicio: Path | None = None) -> dict[str, list[str]]:
    """Las versiones de los comandos del kit instalados, por carpeta; solo los que llevan la marca del kit."""
    resultado: dict[str, list[str]] = {}
    for carpeta in carpetas_de_comandos(inicio):
        versiones = []
        for skill in sorted(carpeta.glob("kit-*/SKILL.md")):
            try:
                texto = skill.read_text(encoding="utf-8")
            except OSError:
                continue
            if "kit-universal:adaptador-claude-code" not in texto:
                continue
            m = VERSION_COMANDO.search(texto)
            versiones.append(m.group(1) if m else "sin versión")
        if versiones:
            resultado[str(carpeta)] = versiones
    return resultado


def informe(kit: Path = KIT, segundos: int = SEGUNDOS, inicio: Path | None = None, *, sin_red: bool = False) -> list[str]:
    """Las líneas del bloque «Kit» de una retoma. No escribe nada."""
    lineas: list[str] = []
    try:
        local = version_de((kit / "README.md").read_text(encoding="utf-8"))
    except OSError:
        return ["KIT: SIN_LECTURA", f"nota: no se pudo leer {kit / 'README.md'}"]
    lineas.append(f"KIT_LOCAL: versión {local or 'desconocida'} en {kit}")
    atrasado = False
    if sin_red:
        lineas += ["KIT_GITHUB: SIN_COMPROBAR",
                   "nota: consulta remota omitida por --sin-red; no se comprobó si el kit está al día"]
    elif not (kit / ".git").exists():
        lineas += ["KIT_GITHUB: SIN_GIT", "nota: esta copia del kit no tiene Git, así que no puede recibir actualizaciones; el kit se obtiene con `git clone` (requisito)"]
    else:
        codigo, _, _ = git(kit, "remote", "get-url", "origin", segundos=5)
        if codigo != 0:
            lineas += ["KIT_GITHUB: SIN_REMOTO", "nota: la copia del kit no tiene el remoto `origin`, así que no puede recibir actualizaciones"]
        else:
            codigo, _, error = git(kit, "fetch", "--quiet", "--tags", "origin", segundos=segundos)
            if codigo != 0:
                if re.search(r"permission denied|access denied|acceso denegado|FETCH_HEAD.*denied", error, re.I):
                    lineas += ["KIT_GITHUB: SIN_COMPROBAR",
                               "nota: la consulta no tuvo acceso suficiente en este entorno; no acredita falta de sesión o invitación. No se pudo comprobar si el kit está al día"]
                elif AUTENTICACION.search(error):
                    lineas += ["KIT_GITHUB: SIN_ACCESO",
                               "nota: no hay acceso al repositorio del kit; sin él no hay actualizaciones. Iniciar sesión en GitHub (instalador del kit, Mantenimiento, «Conectar con GitHub») y pedir al responsable la invitación como colaborador"]
                else:
                    lineas += ["KIT_GITHUB: SIN_RED", f"nota: no se pudo consultar GitHub ({error.splitlines()[-1] if error else 'sin detalle'}); no se sabe si el kit está al día"]
            else:
                _, principal, _ = git(kit, "symbolic-ref", "--short", "refs/remotes/origin/HEAD", segundos=5)
                rama = principal.removeprefix("origin/") if principal else "main"
                _, rama_actual, _ = git(kit, "branch", "--show-current", segundos=5)
                codigo, cuenta, _ = git(kit, "rev-list", "--left-right", "--count", f"HEAD...origin/{rama}", segundos=5)
                adelante, atras = (int(x) for x in cuenta.split()) if codigo == 0 and len(cuenta.split()) == 2 else (0, 0)
                # Un equipo recibe versiones publicadas (DK-051): se compara con la última etiqueta `vX.Y.Z` de la rama principal y no
                # con su punta, que puede traer trabajo entre dos publicaciones. Sin etiquetas (antes de la primera), con la punta.
                _, etiquetas, _ = git(kit, "tag", "--list", "v[0-9]*", "--merged", f"origin/{rama}", "--sort=-v:refname", segundos=5)
                etiqueta = etiquetas.splitlines()[0].strip() if etiquetas.strip() else ""
                if etiqueta:
                    codigo, cuenta_etiqueta, _ = git(kit, "rev-list", "--count", f"HEAD..{etiqueta}", segundos=5)
                    atras = int(cuenta_etiqueta) if codigo == 0 and cuenta_etiqueta.isdigit() else 0
                _, readme_remoto, _ = git(kit, "show", f"{etiqueta or 'origin/' + rama}:README.md", segundos=5)
                remota = version_de(readme_remoto)
                if rama_actual != rama:
                    lineas += [f"KIT_GITHUB: RAMA_DISTINTA ({rama_actual or 'sin rama'}, no {rama})",
                               "nota: el kit no está en su rama principal; no se compara"]
                elif atras:
                    atrasado = True
                    publicada = f"la última versión publicada es la {remota or 'desconocida'} ({etiqueta})" if etiqueta else f"GitHub tiene la versión {remota or 'desconocida'}"
                    lineas += [f"KIT_GITHUB: ATRASADO ({atras} commits; {publicada}, esta copia la {local})",
                               "nota: actualizar con el instalador del kit (Mantenimiento, «Actualizar el kit», que también reinstala los comandos) o, con permiso de la persona, con la herramienta del kit `Recursos/Herramientas/Instalador/pasos/13-actualizar-kit.ps1 -Confirmado`; no editar el kit a mano"]
                else:
                    lineas.append(f"KIT_GITHUB: AL_DIA (versión {remota or local})" + (f"; la copia tiene {adelante} commits que GitHub no tiene" if adelante else ""))
    instalados = comandos_instalados(inicio)
    if not instalados:
        lineas.append("COMANDOS: SIN_INSTALAR (no hay comandos del kit instalados en este equipo)")
    for carpeta, versiones in instalados.items():
        distintas = sorted(set(versiones))
        if distintas == [local]:
            lineas.append(f"COMANDOS: AL_DIA ({len(versiones)} en la versión {local}, {carpeta})")
        else:
            lineas += [f"COMANDOS: ATRASADOS ({len(versiones)} en {', '.join(distintas)}; el kit local está en {local}, {carpeta})",
                       "nota: reinstalarlos con el instalador del kit («Reinstalar los comandos») o con `instalar.py`" + (" después de actualizar el kit" if atrasado else "")]
    return lineas


def aviso_de_rama(raiz: Path, motivo: str = "") -> list[str]:
    """Al cerrar una sesión del mantenimiento del kit: si el kit queda fuera de su rama principal, una línea `falta:` (RK-166).

    El cierre no queda completo mientras el kit siga en una rama: los demás proyectos se detendrían con `RAMA_DISTINTA`.
    Con un `motivo` (por ejemplo, faltan pruebas y se cierra por el consumo de tokens) pasa a una línea `aviso:` que lo repite.
    Fuera del repositorio del kit (se reconoce por la memoria de su mantenimiento) no dice nada."""
    if not (raiz / "Mantenimiento" / "MEMORIA_PERSISTENTE_KIT.md").is_file():
        return []
    _, principal, _ = git(raiz, "symbolic-ref", "--short", "refs/remotes/origin/HEAD", segundos=5)
    rama = principal.removeprefix("origin/") if principal else "main"
    codigo, actual, _ = git(raiz, "branch", "--show-current", segundos=5)
    if codigo != 0 or not actual or actual == rama:
        return []
    codigo, cuenta, _ = git(raiz, "rev-list", "--count", f"{rama}..HEAD", segundos=5)
    sin_integrar = f"con {cuenta} commits sin integrar en `{rama}`" if codigo == 0 and cuenta.isdigit() else f"sin poder contar sus commits frente a `{rama}`"
    if motivo.strip():
        return [f"aviso: el kit queda en la rama `{actual}`, {sin_integrar}, a propósito: {motivo.strip()}. Los demás proyectos que "
                f"adopten o retomen se detendrán con RAMA_DISTINTA hasta que se integre; decirlo en el informe"]
    return [f"falta: el kit queda en la rama `{actual}`, {sin_integrar}; los demás proyectos que adopten o retomen se detendrán con "
            f"RAMA_DISTINTA. Integrarla en `{rama}` y volver a `{rama}`, o, si faltan pruebas y se cierra por el consumo de tokens, "
            f"repetir el cierre con `--rama-a-proposito \"motivo\"`"]


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    analizador.add_argument("--kit", type=Path, default=KIT, help="carpeta del kit")
    analizador.add_argument("--segundos", type=int, default=SEGUNDOS, help="tope de tiempo de la consulta a GitHub")
    args = analizador.parse_args(argumentos)
    print("\n".join(informe(args.kit.resolve(), args.segundos)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
