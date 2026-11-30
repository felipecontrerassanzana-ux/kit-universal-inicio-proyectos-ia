"""Aviso de conversación larga para Claude Code, como gancho `UserPromptSubmit`.

Claude Code ejecuta este script cada vez que la persona envía un mensaje y le pasa por la
entrada estándar un JSON con `transcript_path`, la ruta del registro de la conversación.
El script mide el contexto de la última respuesta del modelo en ese registro:

- Por debajo del umbral no escribe nada y termina con código 0, así que no agrega ni un token
  a la conversación.
- Desde el umbral escribe una sola línea. Claude Code la agrega al contexto del modelo, que
  la transmite a la persona. Cerrar con `/kit-cierre` y limpiar con `/clear` los sigue
  haciendo la persona: el script solo avisa.

El umbral es de 150k tokens de contexto y se cambia con la variable de entorno
`KIT_AVISO_CONTEXTO_MIL` (en miles). Solo lee el final del registro y nunca escribe. Ante
cualquier problema (entrada vacía, registro ausente o ilegible) termina en silencio: un aviso
que falla no debe estorbar el trabajo.

Se activa agregando el gancho a `~/.claude/settings.json`; el ejemplo está en
`aviso.settings.json` y la explicación, en el README de este adaptador.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

UMBRAL_MIL = 150
TRAMOS = (256 * 1024, 4 * 1024 * 1024)   # bytes que se leen del final, antes de leer el registro entero


def contexto(uso: dict) -> int:
    """Lo que el modelo leyó en una respuesta: entrada más caché escrita y leída.
    Es la misma definición de `consumo_por_proyecto.py`."""
    return sum(int(uso.get(k) or 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))


def contexto_de_la_ultima_respuesta(registro: Path) -> int | None:
    """Contexto de la última respuesta del hilo principal, o None si el registro no la tiene."""
    tamano = registro.stat().st_size
    for tramo in TRAMOS + (tamano,):
        inicio = max(0, tamano - tramo)
        with registro.open("rb") as f:
            f.seek(inicio)
            datos = f.read()
        lineas = datos.split(b"\n")
        if inicio > 0:
            lineas = lineas[1:]          # la primera puede estar cortada a la mitad
        for linea in reversed(lineas):
            try:
                evento = json.loads(linea)
            except ValueError:
                continue
            if not isinstance(evento, dict) or evento.get("type") != "assistant" or evento.get("isSidechain"):
                continue
            mensaje = evento.get("message")
            if not isinstance(mensaje, dict) or not isinstance(mensaje.get("usage"), dict):
                continue
            if str(mensaje.get("model", "")).startswith("<"):   # respuestas sintéticas de la aplicación
                continue
            valor = contexto(mensaje["usage"])
            if valor > 0:
                return valor
        if inicio == 0:
            break
    return None


def umbral_mil() -> int:
    try:
        valor = int(os.environ.get("KIT_AVISO_CONTEXTO_MIL", UMBRAL_MIL))
    except ValueError:
        return UMBRAL_MIL
    return valor if valor > 0 else UMBRAL_MIL


def aviso(registro: Path, umbral: int) -> str:
    """El texto del aviso, o una cadena vacía si la conversación todavía es corta."""
    valor = contexto_de_la_ultima_respuesta(registro)
    if valor is None or valor < umbral * 1000:
        return ""
    return (f"AVISO DEL KIT: esta conversación ya lleva {valor // 1000}k tokens de contexto (el aviso empieza en {umbral}k). "
            "Cada mensaje más vuelve a leer todo eso y gasta el límite de uso. Si el paso actual está cerrado, "
            "dile a la persona que conviene ejecutar `/kit-cierre` y después `/clear`; no lo ejecutes tú.")


def main() -> int:
    try:
        entrada = json.loads(sys.stdin.read() or "{}")
        ruta = entrada.get("transcript_path") if isinstance(entrada, dict) else None
        if not ruta or not Path(ruta).is_file():
            return 0
        texto = aviso(Path(ruta), umbral_mil())
        if texto:
            # Claude Code lee la salida como UTF-8; la consola de Windows usaría otra codificación.
            sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
            sys.stdout.buffer.flush()
    except Exception:   # noqa: BLE001 - el gancho nunca debe fallar a la vista de la persona
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
