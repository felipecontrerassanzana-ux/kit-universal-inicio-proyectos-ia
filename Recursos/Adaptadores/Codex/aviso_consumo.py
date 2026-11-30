"""Aviso entre mensajes; no supervisa ni interrumpe una llamada del modelo."""
import json
import os
from pathlib import Path
import sys
from datetime import datetime

sys.path.insert(0, str(Path(__file__).resolve().parent))
import consumo_sesion as cs  # noqa: E402


def evaluar_entrada(entrada, carpeta=None):
    if not isinstance(entrada, dict):
        return ""
    identidad, cwd = entrada.get("session_id"), entrada.get("cwd")
    if not isinstance(identidad, str) or not isinstance(cwd, str) or not cwd.strip():
        return ""
    ruta = entrada.get("transcript_path")
    registro = Path(ruta) if isinstance(ruta, str) and ruta else cs.localizar(identidad, Path.home() / ".codex/sessions")
    datos = cs.leer(registro, identidad, Path(cwd))
    ultimo = datos.get("ultimo_pedido")
    contexto = ultimo.get("input_tokens") if isinstance(ultimo, dict) else None
    partes = []
    try:
        umbral = max(1, int(os.environ.get("KIT_AVISO_CONTEXTO_MIL", "150"))) * 1000
    except ValueError:
        umbral = 150000
    if type(contexto) is int and contexto >= umbral:
        partes.append(f"último contexto observado {contexto} tokens (orientativo)")
    try:
        avisos = cs.avisos_nuevos(datos, carpeta or Path.home() / ".kit-universal/avisos-codex")
    except OSError:
        avisos = datos.get("avisos", [])
        if avisos:
            partes.append("avisos sin reserva: pueden repetirse")
    for aviso in avisos:
        reinicio = datetime.fromtimestamp(aviso["reinicio"]).astimezone().isoformat(timespec="minutes")
        partes.append(f"cuota de cuenta compartida {aviso['ventana']} {aviso['usado']:g}%; reinicia {reinicio}")
    return "AVISO DEL KIT: " + "; ".join(partes) if partes else ""


def main():
    try:
        texto = evaluar_entrada(json.loads(sys.stdin.buffer.read().decode("utf-8-sig")))
        if texto:
            sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError):
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
