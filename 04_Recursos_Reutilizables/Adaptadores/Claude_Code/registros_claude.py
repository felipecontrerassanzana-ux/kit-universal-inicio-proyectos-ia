"""Lo común que necesitan las herramientas que leen los registros de sesión de Claude Code.

`tiempo_por_proyecto.py` y `consumo_por_proyecto.py` leen la misma carpeta de registros y se enfrentan a lo mismo:
la mudanza de carpetas deja el historial copiado y las sesiones viejas con la ruta antigua en `cwd`. Esa parte vive
aquí, una sola vez (RK-122). No lee el contenido de las conversaciones; solo ordena qué archivos contar y bajo qué carpeta.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import json
import os
from pathlib import Path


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
