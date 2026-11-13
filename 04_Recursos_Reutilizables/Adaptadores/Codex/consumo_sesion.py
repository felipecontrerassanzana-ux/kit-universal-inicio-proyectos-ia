"""Lee un registro Codex identificado; no suma acumulados ni modifica la cuenta."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path


def leer(registro: Path, sesion: str, proyecto: Path, ahora=None) -> dict:
    ahora = ahora or datetime.now(timezone.utc)
    identificado = False
    ultimo = None
    for linea in registro.read_text(encoding="utf-8").splitlines():
        evento = json.loads(linea)
        payload = evento.get("payload", {})
        if evento.get("type") == "session_meta":
            if payload.get("id") != sesion or Path(payload.get("cwd", "")).resolve() != proyecto.resolve():
                raise ValueError("Identidad o proyecto no coincide")
            if payload.get("forked_from_id") or isinstance(payload.get("source"), dict):
                raise ValueError("Fork o subagente: atribución independiente pendiente")
            identificado = True
        if evento.get("type") == "event_msg" and payload.get("type") == "token_count":
            if payload.get("info"):
                ultimo = evento
    if not identificado or ultimo is None:
        raise ValueError("Sin identidad o uso compatible")
    info = ultimo["payload"]["info"]
    totales = info["total_token_usage"]
    for campo in ("input_tokens", "output_tokens", "cached_input_tokens", "reasoning_output_tokens"):
        if type(totales.get(campo)) is not int or totales[campo] < 0:
            raise ValueError("Contadores incompatibles")
    if totales["cached_input_tokens"] > totales["input_tokens"] or totales["reasoning_output_tokens"] > totales["output_tokens"]:
        raise ValueError("Contadores inconsistentes")
    fecha = datetime.fromisoformat(ultimo["timestamp"].replace("Z", "+00:00"))
    edad = (ahora - fecha).total_seconds()
    avisos = []
    cuota = ultimo["payload"].get("rate_limits") or {}
    for nombre in ("primary", "secondary"):
        ventana = cuota.get(nombre)
        if not ventana:
            continue
        porcentaje = ventana.get("used_percent")
        reinicio = ventana.get("resets_at")
        if not isinstance(porcentaje, (int, float)) or not 0 <= porcentaje <= 100:
            continue
        if not isinstance(reinicio, (int, float)) or not 0 <= edad <= 300 or reinicio <= ahora.timestamp():
            continue
        umbral = 90 if porcentaje >= 90 else 80 if porcentaje >= 80 else None
        if umbral:
            avisos.append({"ventana": nombre, "umbral": umbral, "usado": porcentaje,
                           "reinicio": reinicio, "minutos": ventana.get("window_minutes")})
    return {"estado": "DATOS", "sesion": sesion, "fuente": str(registro),
            "fecha": ultimo["timestamp"], "total_hilo": totales,
            "ultimo_pedido": info.get("last_token_usage"), "cuota_observada": cuota,
            "cuota_vigente": 0 <= edad <= 300, "avisos": avisos,
            "limite": "Acumulado del hilo, sin sumar caché ni razonamiento; cuota compartida. No bloquea gasto."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registro", type=Path)
    parser.add_argument("--sesion", required=True)
    parser.add_argument("--proyecto", required=True, type=Path)
    args = parser.parse_args()
    try:
        salida = leer(args.registro, args.sesion, args.proyecto)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"estado": "SIN_DATOS", "motivo": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(salida, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
