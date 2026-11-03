"""Crea un proyecto de ensayo, ficticio y sin el kit, para probar los comandos.

Es una herramienta del mantenimiento. Los datos son inventados: no hay
personas, empresas ni cifras reales. El proyecto queda con Git y un commit
inicial, para que los comandos del kit lo traten como un proyecto existente.

    python -I Mantenimiento/Banco_de_pruebas/crear_proyecto_de_ensayo.py RUTA

RUTA debe no existir o estar vacía, y quedar fuera de este repositorio: un
proyecto, una carpeta.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

RAIZ_DEL_KIT = Path(__file__).resolve().parents[2]

ARCHIVOS = {
    "README.md": (
        "# Feria de barrio — proyecto de ensayo\n\n"
        "Proyecto ficticio para ensayar los comandos del Kit Universal. Todo lo que dice es inventado.\n\n"
        "Se quiere organizar una feria de un día en una plaza: puestos de comida, de artesanía y una\n"
        "pequeña tarima. Lo organiza una junta de vecinos ficticia, la «Junta del Pasaje Ejemplo».\n"
    ),
    "notas.md": (
        "# Notas sueltas\n\n"
        "- Fecha tentativa: un sábado de primavera, sin confirmar.\n"
        "- Se conversó con el municipio ficticio sobre el permiso; no hay respuesta escrita.\n"
        "- La tarima la prestaría un club ficticio; falta confirmar.\n"
        "- Se habló de unos 20 puestos, pero la plaza podría admitir menos.\n"
        "- Falta definir quién coordina a los voluntarios.\n"
    ),
    "presupuesto.csv": (
        "concepto,monto_clp,estado\n"
        "arriendo de sillas,120000,cotizado\n"
        "sonido,80000,sin cotizar\n"
        "permiso municipal,0,sin respuesta\n"
        "difusión impresa,45000,estimado\n"
    ),
}


def git(carpeta: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=Ensayo", "-c", "user.email=ensayo@example.invalid", *args],
        cwd=carpeta, check=True, capture_output=True,
    )


def crear(destino: Path) -> Path:
    destino = destino.resolve()
    if destino == RAIZ_DEL_KIT or RAIZ_DEL_KIT in destino.parents:
        raise ValueError("el proyecto de ensayo debe quedar fuera del repositorio del kit")
    if destino.exists() and any(destino.iterdir()):
        raise ValueError(f"{destino} no está vacía")
    destino.mkdir(parents=True, exist_ok=True)
    for nombre, texto in ARCHIVOS.items():
        (destino / nombre).write_text(texto, encoding="utf-8", newline="\n")
    git(destino, "init", "-q")
    git(destino, "add", "-A")
    git(destino, "commit", "-q", "-m", "Proyecto de ensayo, estado inicial")
    return destino


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        print(f"Proyecto de ensayo creado en {crear(Path(sys.argv[1]))}")
    except (ValueError, subprocess.CalledProcessError, OSError) as error:
        print(f"No se creó: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
