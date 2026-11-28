"""Entrega al modelo la ruta explícita recibida en SessionStart; nunca busca registros."""
import json
import sys


def aviso(entrada):
    ruta = entrada.get("transcript_path") if isinstance(entrada, dict) else None
    if not isinstance(ruta, str) or not ruta.strip() or any(ord(c) < 32 or ord(c) == 127 for c in ruta) or '"' in ruta:
        return ""
    return ('SESION CLAUDE CODE ACTUAL: --aplicacion claude-code --sesion "' + ruta
            + '" (pasar esta ruta exacta a sesion.py; nunca elegir otro JSONL por fecha).')


def main():
    try:
        texto = aviso(json.loads(sys.stdin.buffer.read().decode("utf-8-sig")))
        if texto:
            sys.stdout.buffer.write((texto + "\n").encode("utf-8"))
    except (ValueError, OSError, TypeError):
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
