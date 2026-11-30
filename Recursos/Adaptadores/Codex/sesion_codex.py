"""Identidad de un registro Codex, independiente del consumo y sin elegir por fecha."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path


def normal(ruta: Path | str) -> str:
    texto = str(ruta).replace("\\", "/")
    texto = re.sub(r"^/([a-zA-Z])/", r"\1:/", texto)
    if re.match(r"^[a-zA-Z]:/", texto):
        import ntpath
        return ntpath.normpath(texto).replace("\\", "/").casefold()
    return os.path.normcase(str(Path(texto).resolve()))


def localizar(sesion: str, registros: Path) -> Path:
    if not isinstance(sesion, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", sesion):
        raise ValueError("Identificador de sesión ausente o inválido")
    candidatos = list(registros.rglob("*" + sesion + ".jsonl"))
    if len(candidatos) != 1:
        raise ValueError("No hay un único registro para la sesión identificada")
    return candidatos[0]


def validar(registro: Path, sesion: str, proyecto: Path) -> list[dict]:
    if not isinstance(sesion, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", sesion):
        raise ValueError("Identificador de sesión ausente o inválido")
    crudo = registro.read_text(encoding="utf-8-sig")
    eventos, identificado, cliente = [], False, None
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
        if not isinstance(evento, dict) or not isinstance(evento.get("payload"), dict):
            raise ValueError("Evento incompatible")
        payload = evento["payload"]
        if evento.get("type") == "session_meta":
            cwd = payload.get("cwd")
            if payload.get("id") != sesion or not isinstance(cwd, str) or not cwd.strip() or normal(cwd) != normal(proyecto):
                raise ValueError("Identidad o proyecto no coincide")
            if payload.get("forked_from_id") or isinstance(payload.get("source"), dict):
                raise ValueError("Fork o subagente: atribución independiente pendiente")
            if payload.get("source") not in ("vscode", "cli", "exec"):
                raise ValueError("Cliente Codex no reconocido")
            if identificado and payload["source"] != cliente:
                raise ValueError("Metadatos de cliente contradictorios")
            cliente = payload["source"]
            identificado = True
        elif not identificado:
            raise ValueError("Evento anterior a la identidad del registro")
        eventos.append(evento)
    if not identificado:
        raise ValueError("Sin identidad compatible")
    return eventos
