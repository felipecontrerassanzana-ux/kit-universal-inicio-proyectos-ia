"""Dice qué parte de las comprobaciones corre el flujo de GitHub según lo que cambió la solicitud de revisión (DK-053).

Es una herramienta del mantenimiento: no se comparte con el kit. El flujo corre solo en Windows y siempre corre el
comprobador de coherencia; esta herramienta decide el resto:

    python -I Mantenimiento/Herramientas/alcance_del_flujo.py GRUPO [--base SHA] [--todo]

GRUPO es `mudanza`, `sesion`, `demas` o `analisis`. Para los tres primeros imprime las carpetas de pruebas que
corresponden (una por línea; vacío si no toca correr nada); para `analisis` imprime `si` o `no`.

Se corre todo si pasa --todo (una etiqueta de versión, una corrida manual o la solicitud que publica una versión) o si
cambia el propio flujo. Si solo cambian documentos fuera de `04_Recursos_Reutilizables/`, no corren pruebas ni análisis.
La suite de mudanza (la más lenta) corre solo si cambia su código. Lo demás corre ante cualquier cambio que no sea solo
documentación. Sin --base, o si Git no puede dar la diferencia, se corre todo: ante la duda no se omite nada.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
RECURSOS = "04_Recursos_Reutilizables/"
MUDANZA = "04_Recursos_Reutilizables/Codigo/Mover_proyecto/"
GRUPO_SESION = (
    "04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/pruebas",
    "04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto/pruebas",
)
EXTENSIONES_DE_DOCUMENTO = (".md", ".png", ".svg", ".txt")
EXTENSIONES_DE_CODIGO = (".py", ".ps1", ".psm1", ".psd1", ".xaml", ".toml", ".yml", ".yaml")
CAMBIAN_EL_FLUJO = (".github/", "Mantenimiento/Herramientas/alcance_del_flujo.py", "Mantenimiento/Herramientas/comprobar_kit.py")


def carpetas_de_pruebas(raiz: Path) -> list[str]:
    """Todas las carpetas con `test_*.py` bajo el kit, como rutas relativas con barras."""
    carpetas = {p.parent.relative_to(raiz).as_posix() for p in raiz.rglob("test_*.py") if ".git" not in p.parts}
    return sorted(carpetas)


def es_solo_documentacion(cambiados: list[str]) -> bool:
    return bool(cambiados) and all(c.lower().endswith(EXTENSIONES_DE_DOCUMENTO) and not c.startswith(RECURSOS) for c in cambiados)


def decidir(grupo: str, cambiados: list[str] | None, todo: bool, carpetas: list[str]) -> list[str]:
    """Devuelve las carpetas de pruebas del grupo que corresponde correr, o ['si'] / ['no'] para el análisis."""
    todo = todo or cambiados is None or any(c.startswith(CAMBIAN_EL_FLUJO) for c in cambiados)
    cambiados = cambiados or []
    if grupo == "analisis":
        corre = todo or any(c.lower().endswith(EXTENSIONES_DE_CODIGO) for c in cambiados)
        return ["si" if corre else "no"]
    if not todo and (not cambiados or es_solo_documentacion(cambiados)):
        return []
    if grupo == "mudanza":
        corre = todo or any(c.startswith(MUDANZA) for c in cambiados)
        return [c for c in carpetas if c.startswith(MUDANZA)] if corre else []
    if grupo == "sesion":
        return [c for c in carpetas if c in GRUPO_SESION]
    if grupo == "demas":
        return [c for c in carpetas if not c.startswith(MUDANZA) and c not in GRUPO_SESION]
    raise ValueError(f"grupo desconocido: {grupo}")


def archivos_cambiados(base: str, raiz: Path) -> list[str] | None:
    try:
        salida = subprocess.run(["git", "-C", str(raiz), "diff", "--name-only", base, "HEAD"], capture_output=True, check=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return [linea.strip() for linea in salida.decode("utf-8", "replace").splitlines() if linea.strip()]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("grupo", choices=("mudanza", "sesion", "demas", "analisis"))
    ap.add_argument("--base", default="", help="commit contra el que se compara la solicitud")
    ap.add_argument("--todo", action="store_true", help="correr todo el grupo sin mirar qué cambió")
    ap.add_argument("--raiz", default=str(RAIZ))
    args = ap.parse_args(argv)
    raiz = Path(args.raiz)
    cambiados = archivos_cambiados(args.base, raiz) if args.base and not args.todo else None
    # Se escribe en binario con "\n": en Windows, tanto print() como sys.stdout.write() terminan la línea en "\r\n", y el "\r"
    # se pegaría al nombre de la carpeta cuando bash lo lee.
    lineas = decidir(args.grupo, cambiados, args.todo, carpetas_de_pruebas(raiz))
    sys.stdout.buffer.write("".join(linea + "\n" for linea in lineas).encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
