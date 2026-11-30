"""Repara referencias existentes de esta copia del kit, con respaldo y conflictos visibles.

No activa ganchos ni modifica proyectos. Sin aplicar solo inspecciona. Recibe home y
escritorio explícitos para que las pruebas nunca consulten configuraciones reales.
"""
from __future__ import annotations

import ctypes
import json
import os
import re
import tempfile
import uuid
from datetime import datetime
from pathlib import Path


def escritorio_windows() -> Path:
    if os.name != "nt":
        raise ValueError("Indique escritorio explícito fuera de Windows")
    salida = ctypes.create_unicode_buffer(32768)
    if ctypes.windll.shell32.SHGetFolderPathW(None, 0x10, None, 0, salida):
        raise OSError("No se pudo resolver el escritorio de Windows")
    return Path(salida.value)


def atomico(ruta: Path, datos: bytes, original: bytes) -> None:
    descriptor, nombre = tempfile.mkstemp(prefix=".kit-reparar-", dir=ruta.parent)
    temporal = Path(nombre)
    try:
        with os.fdopen(descriptor, "wb") as f:
            f.write(datos); f.flush(); os.fsync(f.fileno())
        if ruta.read_bytes() != original:
            raise ValueError("Cambió durante la reparación; no se sobrescribió")
        os.replace(temporal, ruta)
    finally:
        temporal.unlink(missing_ok=True)


def reemplazar(texto: str, kit: Path, reglas: list[dict]) -> tuple[str, list[str]]:
    raices = [kit.resolve().as_posix()]
    if re.match(r"^[A-Za-z]:/", raices[0]):
        raices.append("/" + raices[0][0].lower() + raices[0][2:])
    pares = {}
    for r in reglas:
        for raiz in raices:
            for barra in ("/", "\\", "\\\\"):
                a = (raiz + "/" + r["origen"]).replace("/", barra)
                b = (raiz + "/" + r["destino"]).replace("/", barra)
                pares[a.casefold()] = (b, r)
    if not pares:
        return texto, []
    patron = "|".join(re.escape(x) for x in sorted(pares, key=len, reverse=True))
    avisos = []
    def cambiar(m):
        reemplazo, regla = pares[m[0].casefold()]
        # Una raíz parecida o un segmento más largo no es esta ruta.
        if m.start() and texto[m.start()-1] not in " \t\r\n\"'=&(":
            return m[0]
        siguiente = texto[m.end():m.end()+1]
        if siguiente and siguiente not in "/\\ \t\r\n\"');&":
            return m[0]
        # Se exige el archivo final, no solo la existencia de la carpeta nueva.
        resto = re.match(r'''[^\r\n"';&|<>]*''', texto[m.end():])[0]
        resto = resto.split(" ", 1)[0] if not siguiente or siguiente not in "/\\" else resto
        # Las órdenes del kit entrecomillan sus scripts; se corta en la extensión conocida.
        final = re.match(r"(.*?\.(?:py|ps1|cmd|md|json))(?=$|[\s)])", resto, re.I)
        cola = final[1] if final else resto.rstrip()
        destino = kit / regla["destino"]
        if cola:
            destino = Path(str(destino) + cola.replace("\\", "/"))
        try:
            destino.resolve().relative_to(kit.resolve())
        except ValueError:
            avisos.append("Destino fuera de esta copia; referencia conservada"); return m[0]
        if not destino.is_file():
            avisos.append(f"Destino no encontrado: {destino}"); return m[0]
        return reemplazo
    return re.sub(patron, cambiar, texto, flags=re.I), avisos


def reparar(kit: Path, home: Path, escritorio: Path, *, aplicar: bool = False,
            antes_de_escribir=lambda _ruta: None) -> dict:
    if not (kit / "Inicio/INICIADOR.md").is_file():
        # En la estructura anterior las referencias antiguas siguen siendo correctas.
        # No inspeccionar configuraciones personales por una reinstalación ordinaria.
        return {"estado": "completo", "aplicado": False, "cambios": [], "avisos": [], "respaldos": []}
    reglas = json.loads((Path(__file__).with_name("rutas_compatibles.json")).read_text(encoding="utf-8"))["movimientos"]
    objetivos = [(home / ".claude/settings.json", True), (home / ".codex/hooks.json", True)]
    objetivos += [(escritorio / "Proyectos IA" / n, False) for n in ("Horas por proyecto.cmd", "Actualizar accesos.cmd")]
    cambios, avisos, respaldos = [], [], []
    for ruta, es_json in objetivos:
        if not ruta.exists():
            continue
        if ruta.is_symlink() or not ruta.is_file():
            avisos.append(f"{ruta}: destino no regular; no se tocó"); continue
        try:
            bruto = ruta.read_bytes(); texto = bruto.decode("utf-8-sig")
            locales = []
            if es_json:
                objeto = json.loads(texto)
                def recorrer(valor):
                    if isinstance(valor, str):
                        nuevo, notas = reemplazar(valor, kit, reglas); locales.extend(notas); return nuevo
                    if isinstance(valor, list):
                        return [recorrer(x) for x in valor]
                    if isinstance(valor, dict):
                        return {k: recorrer(v) for k, v in valor.items()}
                    return valor
                nuevo_objeto = recorrer(objeto)
                nuevo = texto if nuevo_objeto == objeto else json.dumps(nuevo_objeto, ensure_ascii=False, indent=2) + "\n"
                if "\r\n" in texto and nuevo != texto:
                    nuevo = nuevo.replace("\n", "\r\n")
                json.loads(nuevo)
            else:
                nuevo, locales = reemplazar(texto, kit, reglas)
            avisos.extend(f"{ruta}: {a}" for a in locales)
            datos = (b"\xef\xbb\xbf" if bruto.startswith(b"\xef\xbb\xbf") else b"") + nuevo.encode("utf-8")
            if datos == bruto:
                continue
            if aplicar:
                antes_de_escribir(ruta)
                if ruta.read_bytes() != bruto:
                    raise ValueError("Cambió desde la lectura; referencia conservada")
                carpeta = home / ".kit-universal/respaldos-estructura" / (datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex)
                carpeta.mkdir(parents=True, exist_ok=False)
                respaldo = carpeta / ruta.name; respaldo.write_bytes(bruto)
                atomico(ruta, datos, bruto); respaldos.append(str(respaldo))
            cambios.append(str(ruta))
        except (ValueError, UnicodeError, OSError) as e:
            avisos.append(f"{ruta}: {e}")
    return {"estado": "pendiente" if avisos else "completo", "aplicado": aplicar,
            "cambios": cambios, "avisos": avisos, "respaldos": respaldos}
