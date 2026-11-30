"""Motor de transcripción con faster-whisper. Corre DENTRO del entorno propio que crea `transcribir.py instalar`.

No se llama a mano: lo ejecuta `transcribir.py transcribir`. Lo que hace cada archivo está en el README de la carpeta.
`faster_whisper` se importa al transcribir y no al cargar el archivo, para que las funciones de formato se puedan probar
en un Python que no lo tiene.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import sys
import time
from pathlib import Path

# Un segmento se marca de baja confianza si cumple cualquiera de estos umbrales (los valores de referencia que usa
# faster-whisper para descartar o repetir un tramo: logprob < -1, compresión > 2,4, probabilidad de silencio > 0,6).
LIMITE_LOGPROB = -1.0
LIMITE_COMPRESION = 2.4
LIMITE_SILENCIO = 0.6

AVISO = "Transcripción automática, sin revisar. No es una fuente hasta que una persona la contraste con el audio."


def hora(segundos: float) -> str:
    s = int(max(segundos, 0))
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def confianza(logprob: float, compresion: float, silencio: float) -> str:
    """«baja» si el tramo cumple algún umbral de duda; si no, «alta»."""
    if logprob < LIMITE_LOGPROB or compresion > LIMITE_COMPRESION or silencio > LIMITE_SILENCIO:
        return "baja"
    return "alta"


def huella(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def texto_de(resultado: dict) -> str:
    """El `.txt` legible: cabecera con lo que hace falta para fiarse (o no) y un tramo por línea con su hora."""
    marcados = sum(1 for s in resultado["segmentos"] if s["confianza"] == "baja")
    lineas = [
        AVISO,
        f"Archivo: {resultado['archivo']}",
        f"SHA-256 del original: {resultado['sha256']}",
        f"Idioma: {resultado['idioma']} (probabilidad {resultado['probabilidad_idioma']:.2f})",
        f"Duración: {hora(resultado['duracion'])} · Modelo: {resultado['modelo']} · Fecha: {resultado['fecha']}",
        f"Tramos de baja confianza: {marcados} de {len(resultado['segmentos'])}",
        "",
    ]
    for s in resultado["segmentos"]:
        marca = "  [BAJA CONFIANZA: revisar con el audio]" if s["confianza"] == "baja" else ""
        lineas.append(f"[{hora(s['inicio'])} – {hora(s['fin'])}] {s['texto']}{marca}")
    if not resultado["segmentos"]:
        lineas.append("(sin voz detectada)")
    return "\n".join(lineas) + "\n"


def dispositivo_y_tipo(pedido: str) -> tuple[str, str]:
    """(dispositivo, tipo de cálculo). `auto` usa la GPU de NVIDIA si CTranslate2 la ve; si no, la CPU con enteros de 8 bits."""
    if pedido == "auto":
        try:
            import ctranslate2
            pedido = "cuda" if ctranslate2.get_cuda_device_count() > 0 else "cpu"
        except Exception:  # noqa: BLE001 - sin CTranslate2 o sin controlador: la CPU siempre sirve
            pedido = "cpu"
    return (pedido, "float16") if pedido == "cuda" else (pedido, "int8")


def transcribir_archivo(modelo, nombre_modelo: str, ruta: Path, idioma: str | None) -> dict:
    segmentos, info = modelo.transcribe(str(ruta), language=idioma, vad_filter=True)
    lista = []
    for s in segmentos:  # es un generador: la transcripción ocurre al recorrerlo
        lista.append({"inicio": round(s.start, 2), "fin": round(s.end, 2), "texto": s.text.strip(),
                      "confianza": confianza(s.avg_logprob, s.compression_ratio, s.no_speech_prob),
                      "logprob": round(s.avg_logprob, 3), "prob_silencio": round(s.no_speech_prob, 3)})
    return {"archivo": ruta.name, "sha256": huella(ruta), "modelo": nombre_modelo, "idioma": info.language,
            "probabilidad_idioma": round(info.language_probability, 3), "duracion": round(info.duration, 2),
            "fecha": datetime.date.today().isoformat(), "aviso": AVISO, "segmentos": lista}


def nombre_libre(carpeta: Path, base: str, extension: str) -> Path:
    """Nunca pisa una transcripción anterior: si existe, agrega -2, -3…"""
    destino, n = carpeta / f"{base}{extension}", 2
    while destino.exists() or (extension == ".txt" and destino.with_suffix(".json").exists()):
        destino = carpeta / f"{base}-{n}{extension}"
        n += 1
    return destino


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("archivos", nargs="+")
    p.add_argument("--salida", required=True)
    p.add_argument("--modelos", required=True, help="carpeta donde se guardan los modelos descargados")
    p.add_argument("--modelo", default="small")
    p.add_argument("--idioma", default="")
    p.add_argument("--dispositivo", default="auto", choices=["auto", "cpu", "cuda"])
    a = p.parse_args(argv)

    os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")  # en Windows sin modo de desarrollador no hay enlaces simbólicos
    from faster_whisper import WhisperModel

    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    dispositivo, tipo = dispositivo_y_tipo(a.dispositivo)
    print(f"MOTOR: faster-whisper, modelo {a.modelo}, {dispositivo} ({tipo})", flush=True)
    inicio = time.time()
    try:
        modelo = WhisperModel(a.modelo, device=dispositivo, compute_type=tipo, download_root=a.modelos)
    except Exception as error:  # noqa: BLE001
        if dispositivo != "cuda":
            raise
        print(f"AVISO: la GPU no sirvió ({error}); sigue con la CPU", flush=True)
        dispositivo, tipo = "cpu", "int8"
        modelo = WhisperModel(a.modelo, device=dispositivo, compute_type=tipo, download_root=a.modelos)
    print(f"MODELO_CARGADO: {time.time() - inicio:.1f} s", flush=True)

    fallos = 0
    for texto_ruta in a.archivos:
        ruta = Path(texto_ruta)
        try:
            r = transcribir_archivo(modelo, a.modelo, ruta, a.idioma or None)
            base = ruta.stem
            destino_txt = nombre_libre(salida, base, ".txt")
            destino_json = destino_txt.with_suffix(".json")
            destino_txt.write_text(texto_de(r), encoding="utf-8")
            destino_json.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            bajos = sum(1 for s in r["segmentos"] if s["confianza"] == "baja")
            print(f"OK: {ruta.name} -> {destino_txt} ({hora(r['duracion'])}, idioma {r['idioma']}, {bajos} tramos de baja confianza)", flush=True)
        except Exception as error:  # noqa: BLE001 - un archivo malo no detiene a los demás
            fallos += 1
            print(f"FALLO: {ruta.name}: {type(error).__name__}: {error}", flush=True)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
