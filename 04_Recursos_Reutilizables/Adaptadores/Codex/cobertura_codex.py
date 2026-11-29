"""Extrae ejecuciones atribuibles del rollout Codex; nunca evalúa JavaScript o shell."""
from __future__ import annotations

import json
import re


# Único envoltorio code-mode admitido: una llamada literal, resultado completo.
# El objeto debe ser JSON estricto. Otras formas siguen disponibles para trabajar,
# pero no constituyen evidencia automática de lectura.
ENVOLTORIO = re.compile(r"\s*text\(await tools\.exec_command\((\{.*\})\)\);?\s*", re.S)
RECORTE = re.compile(r"Warning: truncated output|\d+ (?:tokens|characters) truncated|output (?:was )?truncated", re.I)


def texto_usuario(evento: dict) -> str:
    p = evento.get("payload", {})
    if evento.get("type") == "response_item" and p.get("type") == "message" and p.get("role") == "user":
        contenido = p.get("content")
        if not isinstance(contenido, list):
            raise ValueError("Mensaje de usuario incompatible")
        textos = [b.get("text") for b in contenido if isinstance(b, dict) and b.get("type") == "input_text"]
        if not all(isinstance(t, str) for t in textos):
            raise ValueError("Texto de usuario incompatible")
        return "\n".join(textos)
    return ""


def desde_comando(eventos: list[dict], comando: str) -> list[dict]:
    patron = re.compile(r"^\s*(?:\[)?[/$]kit-" + re.escape(comando) + r"(?=\s|\]|$)")
    comienzo = 0
    for i, evento in enumerate(eventos):
        texto = texto_usuario(evento)
        if patron.search(texto) or texto.startswith(f"<command-name>/kit-{comando}</command-name>"):
            comienzo = i
    return eventos[comienzo:]


def bloques(output) -> str | None:
    if isinstance(output, str):
        return output
    if isinstance(output, list) and all(isinstance(b, dict) and b.get("type") in ("input_text", "text")
                                        and isinstance(b.get("text"), str) for b in output):
        return "\n".join(b["text"] for b in output)
    return None


def ejecuciones(eventos: list[dict], comando: str) -> tuple[list[dict], list[str]]:
    llamadas, resultados, avisos = {}, {}, []
    ambiguos = set()
    for evento in desde_comando(eventos, comando):
        p = evento.get("payload", {})
        if evento.get("type") != "response_item":
            continue
        tipo, cid = p.get("type"), p.get("call_id")
        if not isinstance(cid, str):
            continue
        destino = llamadas if tipo in ("function_call", "custom_tool_call") else resultados if tipo in (
            "function_call_output", "custom_tool_call_output") else None
        if destino is not None:
            if cid in destino:
                ambiguos.add(cid)
            if destino is resultados and cid not in llamadas:
                ambiguos.add(cid)
            destino[cid] = p
    salida = []
    for cid, llamada in llamadas.items():
        nombre = llamada.get("name")
        if nombre not in ("exec", "exec_command"):
            continue
        resultado = resultados.get(cid)
        motivo = None
        entrada = None
        try:
            if cid in ambiguos:
                raise ValueError("identificador de llamada repetido")
            if resultado is None:
                raise ValueError("sin resultado terminado")
            texto = bloques(resultado.get("output"))
            if texto is None or RECORTE.search(texto):
                raise ValueError("salida agregada incompatible o truncada")
            if nombre == "exec":
                m = ENVOLTORIO.fullmatch(llamada.get("input", ""))
                if not m:
                    raise ValueError("envoltorio no verificable; conserva el resultado completo en una llamada literal")
                entrada = json.loads(m.group(1))
                # El primer bloque es el estado del envoltorio, no el código del shell.
                partes = resultado.get("output")
                if not isinstance(partes, list) or len(partes) != 2:
                    raise ValueError("resultado interno sin atribución inequívoca")
                if not partes[0]["text"].startswith("Script completed\n"):
                    raise ValueError("envoltorio sin terminación comprobada")
                datos = json.loads(partes[1]["text"])
            else:
                entrada = json.loads(llamada.get("arguments", ""))
                try:
                    datos = json.loads(texto)
                except ValueError:
                    m = re.fullmatch(r".*?Process exited with code (\d+)\n(?:.*?\n)?Output:\n(.*)", texto, re.S)
                    if not m:
                        raise ValueError("resultado sin código de salida verificable") from None
                    datos = {"exit_code": int(m.group(1)), "output": m.group(2)}
            if not isinstance(entrada, dict) or not isinstance(entrada.get("cmd"), str):
                raise ValueError("argumentos de ejecución incompatibles")
            if not isinstance(datos, dict) or type(datos.get("exit_code")) is not int or datos["exit_code"] != 0:
                raise ValueError("comando fallido, pendiente o sin código de salida")
            if datos.get("session_id") is not None or datos.get("truncated") or not isinstance(datos.get("output"), str):
                raise ValueError("resultado pendiente o incompatible")
            if RECORTE.search(datos["output"]):
                raise ValueError("salida interna truncada")
            salida.append(dict(entrada, output=datos["output"]))
        except (ValueError, TypeError, KeyError) as error:
            motivo = str(error)
        if motivo:
            avisos.append(f"{cid}: {motivo}; no acredita lectura")
    agrupados = {}
    for aviso in avisos:
        _, _, razon = aviso.partition(": ")
        agrupados[razon] = agrupados.get(razon, 0) + 1
    return salida, [f"{cuantos} llamada(s): {razon}" for razon, cuantos in agrupados.items()]
