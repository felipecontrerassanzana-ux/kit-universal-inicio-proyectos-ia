"""Lee un registro Codex identificado; no suma acumulados ni modifica la cuenta."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import hashlib
import os
import re
from pathlib import Path


def leer(registro: Path, sesion: str, proyecto: Path, ahora=None) -> dict:
    ahora = ahora or datetime.now(timezone.utc)
    identificado = False
    ultimo = None
    crudo = registro.read_text(encoding="utf-8-sig")
    lineas = crudo.splitlines()
    for numero, linea in enumerate(lineas):
        if not linea.strip():
            continue
        try:
            evento = json.loads(linea)
        except ValueError:
            if numero == len(lineas) - 1 and not crudo.endswith("\n"):
                break
            raise ValueError("JSON dañado dentro del registro") from None
        if not isinstance(evento, dict):
            raise ValueError("Evento incompatible")
        payload = evento.get("payload", {})
        if not isinstance(payload, dict):
            raise ValueError("Contenido de evento incompatible")
        if evento.get("type") == "session_meta":
            cwd = payload.get("cwd")
            if payload.get("id") != sesion or not isinstance(cwd, str) or not cwd.strip() or Path(cwd).resolve() != proyecto.resolve():
                raise ValueError("Identidad o proyecto no coincide")
            if payload.get("forked_from_id") or isinstance(payload.get("source"), dict):
                raise ValueError("Fork o subagente: atribución independiente pendiente")
            identificado = True
        if evento.get("type") == "event_msg" and payload.get("type") == "token_count":
            if not identificado:
                raise ValueError("Uso anterior a la identidad del registro")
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


def avisos_nuevos(datos: dict, carpeta: Path) -> list[dict]:
    """Reserva atómica por hilo, límite, ventana y umbral; no almacena conversaciones."""
    if not datos["avisos"]:
        return []
    carpeta.mkdir(parents=True, exist_ok=True)
    nuevos = []
    for aviso in datos["avisos"]:
        clave = json.dumps([datos["sesion"], datos["cuota_observada"].get("limit_id"),
                            aviso["ventana"], aviso["reinicio"], aviso["umbral"]])
        ruta = carpeta / (hashlib.sha256(clave.encode()).hexdigest() + ".json")
        try:
            with ruta.open("x", encoding="utf-8") as archivo:
                json.dump({"fecha": datos["fecha"], "aviso": aviso}, archivo)
        except FileExistsError:
            continue
        nuevos.append(aviso)
    return nuevos


def localizar(sesion: str, registros: Path) -> Path:
    if not isinstance(sesion, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", sesion):
        raise ValueError("Identificador de sesión ausente o inválido")
    candidatos = list(registros.rglob("*" + sesion + ".jsonl"))
    if len(candidatos) != 1:
        raise ValueError("No hay un único registro para la sesión identificada")
    return candidatos[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registro", type=Path, nargs="?")
    parser.add_argument("--avisos-dir", type=Path)
    parser.add_argument("--sesion", default=os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID"))
    parser.add_argument("--proyecto", required=True, type=Path)
    args = parser.parse_args()
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        registro = args.registro or localizar(args.sesion, Path.home() / ".codex" / "sessions")
        salida = leer(registro, args.sesion, args.proyecto)
        if args.avisos_dir:
            try:
                salida["avisos"] = avisos_nuevos(salida, args.avisos_dir)
                salida["estado_avisos"] = "RESERVADOS"
            except OSError as error:
                salida["estado_avisos"] = "SIN_RESERVA"
                salida["motivo_avisos"] = str(error)
                salida["limite"] += " Avisos sin reserva: pueden repetirse."
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"estado": "SIN_DATOS", "motivo": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(salida, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
