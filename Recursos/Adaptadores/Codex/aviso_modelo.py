"""Aviso del modelo en uso para ChatGPT Codex, como gancho `SessionStart`.

Codex ejecuta este script al empezar, reanudar o limpiar una sesión y le pasa por la entrada
estándar un JSON con, entre otros campos, `model` (el identificador del modelo activo). Lo que el
script escribe por la salida estándar, Codex lo agrega como contexto para la IA. Así un comando
del kit puede saber qué modelo se está usando, cosa que Codex no le dice por otro camino.

El script escribe una sola línea con el identificador y, si lo reconoce, el nivel del kit que le
corresponde según `MODELOS.md` (traducción provisional: los modelos de Codex cambian de nombre).
Si no lo reconoce, lo dice y no inventa un nivel. Nunca escribe en disco. Ante cualquier problema
(entrada vacía, JSON roto, campo ausente) termina en silencio con código 0: un aviso que falla no
debe estorbar el trabajo.

Se activa copiando el bloque de `hooks.json` de esta carpeta a `~/.codex/hooks.json` y aprobándolo
en Codex (`/hooks` en la terminal; «Review hooks» o «Settings > Hooks» en la aplicación).

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import json
import re
import sys

# Familia del modelo (una palabra del identificador) -> nivel del kit. Es la lectura de MODELOS.md:
# no una medición, y ningún modelo de Codex ha pasado todavía una recepción o una adopción.
NIVELES = (
    ("astra", "más capaz"),
    ("sol", "intermedio"),
    ("terra", "rápido"),
    ("luna", "rápido"),
)


def nivel_de(modelo: str) -> str | None:
    """Nivel del kit para un identificador como `gpt-6.1-sol`, o None si la familia no se reconoce."""
    palabras = set(re.split(r"[^a-z]+", modelo.lower()))
    for familia, nivel in NIVELES:
        if familia in palabras:
            return nivel
    return None


def aviso(modelo: str) -> str:
    """El texto del aviso, o una cadena vacía si no hay un identificador utilizable."""
    modelo = modelo.strip()
    if not modelo or len(modelo) > 80 or not re.fullmatch(r"[A-Za-z0-9._:/+-]+", modelo):
        return ""
    nivel = nivel_de(modelo)
    if nivel is None:
        return (f"AVISO DEL KIT: el modelo en uso en esta sesión es `{modelo}`, que el kit no tiene en su traducción de niveles "
                "(Adaptadores/Codex/MODELOS.md). No supongas su nivel: si el comando pide uno, pregunta a la persona.")
    return (f"AVISO DEL KIT: el modelo en uso en esta sesión es `{modelo}`, que el kit traduce al nivel {nivel} "
            "(traducción provisional, Adaptadores/Codex/MODELOS.md). Úsalo para el aviso de nivel de modelo del comando.")


def main() -> int:
    try:
        # Bytes y utf-8-sig: Windows PowerShell 5.1 antepone una marca BOM al texto que se le pasa a un programa.
        entrada = json.loads(sys.stdin.buffer.read().decode("utf-8-sig") or "{}")
        modelo = entrada.get("model") if isinstance(entrada, dict) else None
        texto = aviso(modelo) if isinstance(modelo, str) else ""
        if texto:
            # Codex lee la salida como UTF-8; la consola de Windows usaría otra codificación.
            sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
            sys.stdout.buffer.flush()
    except Exception:   # noqa: BLE001 - el gancho nunca debe fallar a la vista de la persona
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
