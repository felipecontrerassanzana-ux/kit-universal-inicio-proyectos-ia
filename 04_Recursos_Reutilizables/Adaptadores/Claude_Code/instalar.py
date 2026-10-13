"""Instala los comandos del kit como skills personales de Claude Code.

Copia cada carpeta de skills/ a la carpeta de skills del usuario y sustituye
el marcador {{RUTA_DEL_KIT}} por la ubicación real de este kit. Solo reemplaza
skills que llevan la marca de este adaptador; cualquier otra se deja intacta.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

MARCA = "<!-- kit-universal:adaptador-claude-code -->"
MARCADOR_RUTA = "{{RUTA_DEL_KIT}}"
AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI / "skills"
# instalar.py vive en <kit>/04_Recursos_Reutilizables/Adaptadores/Claude_Code/
RAIZ_KIT = AQUI.parents[2]


def skills_del_kit() -> list[Path]:
    return sorted(p for p in ORIGEN.iterdir() if (p / "SKILL.md").is_file())


def es_del_kit(archivo: Path) -> bool:
    return archivo.is_file() and MARCA in archivo.read_text(encoding="utf-8", errors="replace")


def instalar(destino: Path, kit: Path, simular: bool) -> int:
    ruta_kit = kit.as_posix()
    conflictos = 0
    for carpeta in skills_del_kit():
        objetivo = destino / carpeta.name / "SKILL.md"
        if objetivo.exists() and not es_del_kit(objetivo):
            print(f"OMITIDO  {carpeta.name}: ya existe una skill con ese nombre que no es de este kit.")
            conflictos += 1
            continue
        contenido = (carpeta / "SKILL.md").read_text(encoding="utf-8").replace(MARCADOR_RUTA, ruta_kit)
        accion = "actualizado" if objetivo.exists() else "instalado"
        if not simular:
            objetivo.parent.mkdir(parents=True, exist_ok=True)
            objetivo.write_text(contenido, encoding="utf-8", newline="\n")
        print(f"{'simulado' if simular else accion:<11}/{carpeta.name}  ->  {objetivo}")
    print(f"Kit referenciado: {ruta_kit}")
    if not simular:
        print("Si mueve el kit a otra carpeta, vuelva a ejecutar este instalador.")
    return 1 if conflictos else 0


def desinstalar(destino: Path, simular: bool) -> int:
    for carpeta in skills_del_kit():
        objetivo = destino / carpeta.name / "SKILL.md"
        if not objetivo.exists():
            continue
        if not es_del_kit(objetivo):
            print(f"OMITIDO  {carpeta.name}: no es de este kit.")
            continue
        if not simular:
            objetivo.unlink()
            if not any(objetivo.parent.iterdir()):
                objetivo.parent.rmdir()
        print(f"{'simulado' if simular else 'retirado':<11}/{carpeta.name}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Instala los comandos /kit-... en Claude Code.")
    parser.add_argument("--destino", default=str(Path.home() / ".claude" / "skills"),
                        help="Carpeta de skills. Por defecto, la personal del usuario.")
    parser.add_argument("--kit", default=str(RAIZ_KIT), help="Raíz del kit que los comandos deben referenciar.")
    parser.add_argument("--simular", action="store_true", help="Muestra lo que haría sin escribir.")
    parser.add_argument("--desinstalar", action="store_true", help="Retira los comandos instalados por este kit.")
    args = parser.parse_args(argv)

    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            # Con la salida redirigida, Windows usa la página de códigos local y daña los acentos.
            if not flujo.isatty() and not os.environ.get("PYTHONIOENCODING"):
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")
    destino = Path(args.destino).expanduser().resolve()
    if args.desinstalar:
        return desinstalar(destino, args.simular)
    kit = Path(args.kit).expanduser().resolve()
    if not (kit / "00_INICIADOR_PARA_ORQUESTADOR.md").is_file():
        print(f"Error: {kit} no parece la raíz del kit.", file=sys.stderr)
        return 2
    return instalar(destino, kit, args.simular)


if __name__ == "__main__":
    sys.exit(main())
