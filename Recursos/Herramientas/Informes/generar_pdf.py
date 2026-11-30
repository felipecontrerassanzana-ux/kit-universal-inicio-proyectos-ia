"""Genera un informe en HTML y PDF a partir de un archivo Markdown.

Convierte un subconjunto de Markdown (títulos, párrafos, listas, tablas,
negrita, cursiva, código en línea y enlaces) a un HTML autónomo, y lo imprime
a PDF con Chrome o Edge sin interfaz. El proyecto aporta el título, el logo,
el color y la firma como parámetros: este script no guarda identidad de nadie.

Con `--tema visual` suma portada, tarjetas de cifras, cajas de color, gráficos y
pantallas (módulo `tema_visual.py`). Solo lee el Markdown, el logo y las imágenes
de la carpeta del informe que el Markdown nombra; escribe únicamente el HTML y el PDF
pedidos. Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tema_visual  # noqa: E402

NAVEGADORES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]
NOMBRES = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge"]


class ErrorDeUso(Exception):
    pass


# ---------------------------------------------------------------- Markdown
def en_linea(texto: str) -> str:
    """Formato dentro de una línea, con el texto ya escapado."""
    codigos: list[str] = []

    def guardar(m: re.Match) -> str:
        codigos.append(m.group(1))
        return f"\x00{len(codigos) - 1}\x00"

    texto = re.sub(r"`([^`]+)`", guardar, texto)
    texto = html.escape(texto, quote=False)
    # Un número y su «%» no se separan al cortar la línea (RK-177 d).
    texto = re.sub(r"(\d) %", "\\1\u00a0%", texto)
    texto = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texto)
    texto = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", texto)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{html.escape(codigos[int(m.group(1))])}</code>", texto)


def celdas(linea: str) -> list[str]:
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def markdown_a_html(texto: str) -> str:
    lineas = texto.splitlines()
    salida: list[str] = []
    parrafo: list[str] = []
    i = 0

    def cerrar_parrafo() -> None:
        if parrafo:
            salida.append("<p>" + en_linea(" ".join(parrafo)) + "</p>")
            parrafo.clear()

    while i < len(lineas):
        linea = lineas[i]
        limpia = linea.strip()
        if not limpia:
            cerrar_parrafo()
            i += 1
            continue
        titulo = re.match(r"^(#{1,4})\s+(.*)$", limpia)
        if titulo:
            cerrar_parrafo()
            nivel = len(titulo.group(1))
            salida.append(f"<h{nivel}>{en_linea(titulo.group(2).strip())}</h{nivel}>")
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,})$", limpia):
            cerrar_parrafo()
            salida.append("<hr>")
            i += 1
            continue
        if limpia.startswith("|") and i + 1 < len(lineas) and re.match(r"^\|?\s*:?-{3,}", lineas[i + 1].strip()):
            cerrar_parrafo()
            cabecera = celdas(limpia)
            i += 2
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                filas.append(celdas(lineas[i]))
                i += 1
            partes = ["<table><thead><tr>" + "".join(f"<th>{en_linea(c)}</th>" for c in cabecera) + "</tr></thead><tbody>"]
            for fila in filas:
                partes.append("<tr>" + "".join(f"<td>{en_linea(c)}</td>" for c in fila) + "</tr>")
            salida.append("".join(partes) + "</tbody></table>")
            continue
        lista = re.match(r"^([-*+]|\d+[.)])\s+(.*)$", limpia)
        if lista:
            cerrar_parrafo()
            ordenada = lista.group(1)[0].isdigit()
            etiqueta = "ol" if ordenada else "ul"
            items = []
            while i < len(lineas):
                m = re.match(r"^\s*([-*+]|\d+[.)])\s+(.*)$", lineas[i])
                if not m or m.group(1)[0].isdigit() != ordenada:
                    break
                items.append(f"<li>{en_linea(m.group(2).strip())}</li>")
                i += 1
            salida.append(f"<{etiqueta}>" + "".join(items) + f"</{etiqueta}>")
            continue
        parrafo.append(limpia)
        i += 1
    cerrar_parrafo()
    return "\n".join(salida)


# ---------------------------------------------------------------- página
def validar_color(color: str) -> str:
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", color):
        raise ErrorDeUso(f"Color no válido: {color}. Usar el formato #RRGGBB.")
    return color


def logo_en_linea(ruta: Path) -> str:
    if not ruta.is_file():
        raise ErrorDeUso(f"No existe el logo: {ruta}")
    tipo = mimetypes.guess_type(ruta.name)[0]
    if tipo not in ("image/png", "image/jpeg", "image/svg+xml", "image/gif", "image/webp"):
        raise ErrorDeUso(f"Formato de logo no admitido: {ruta.name}")
    return f"data:{tipo};base64,{base64.b64encode(ruta.read_bytes()).decode('ascii')}"


def armar_html(cuerpo: str, titulo: str, color: str, logo: str | None, firmas: list[tuple[str, str]],
               portada: dict[str, list[str]] | None = None, visual: bool = False, logo_forma: str = "original") -> str:
    cabecera = f'<img class="logo" src="{logo}" alt="">' if logo else ""
    bloque_firma = ""
    if firmas:
        partes = "".join(
            f'<div class="firma"><div class="linea"></div><div class="nombre">{html.escape(n)}</div><div class="cargo">{html.escape(c)}</div></div>'
            for n, c in firmas)
        bloque_firma = f'<section class="firmas">{partes}</section>'
    if visual:
        arriba = (tema_visual.portada_html(portada, titulo, logo) if portada is not None
                  else f'<header>{cabecera}<div class="titulo">{html.escape(titulo)}</div></header>')
        return (f'<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><title>{html.escape(titulo)}</title>\n'
                f"<style>{tema_visual.css(color, titulo, logo_forma)}</style></head>\n<body>\n{arriba}\n<main>\n{cuerpo}\n{bloque_firma}\n</main>\n</body></html>\n")
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>{html.escape(titulo)}</title>
<style>
@page {{ size: A4; margin: 22mm 20mm 22mm 20mm; }}
body {{ font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #222; }}
header {{ display: flex; align-items: center; gap: 12mm; border-bottom: 2px solid {color}; padding-bottom: 4mm; margin-bottom: 8mm; }}
.logo {{ max-height: 18mm; max-width: 50mm; }}
header .titulo {{ font-size: 16pt; font-weight: 600; color: {color}; }}
h1, h2, h3, h4 {{ color: {color}; break-after: avoid; page-break-after: avoid; }}
h1 {{ font-size: 15pt; }} h2 {{ font-size: 13pt; margin-top: 7mm; }} h3 {{ font-size: 11.5pt; }}
p, li {{ orphans: 3; widows: 3; }}
table {{ border-collapse: collapse; width: 100%; margin: 4mm 0; font-size: 9.5pt; }}
th, td {{ border: 1px solid #bbb; padding: 1.5mm 2mm; text-align: left; vertical-align: top; }}
th {{ background: {color}; color: #fff; }}
tr {{ break-inside: avoid; page-break-inside: avoid; }}
code {{ font-family: Consolas, monospace; font-size: 9pt; background: #f2f2f2; padding: 0 1mm; }}
.firmas {{ break-inside: avoid; page-break-inside: avoid; display: flex; gap: 15mm; margin-top: 30mm; }}
.firma {{ min-width: 60mm; }}
.firma .linea {{ border-top: 1px solid #333; margin-bottom: 2mm; }}
.firma .nombre {{ font-weight: 600; }}
</style></head>
<body>
<header>{cabecera}<div class="titulo">{html.escape(titulo)}</div></header>
<main>
{cuerpo}
</main>
{bloque_firma}
</body></html>
"""


# ---------------------------------------------------------------- PDF
def buscar_navegador(indicado: str | None) -> str | None:
    if indicado:
        return indicado if Path(indicado).is_file() else None
    for ruta in NAVEGADORES:
        if Path(ruta).is_file():
            return ruta
    for nombre in NOMBRES:
        encontrado = shutil.which(nombre)
        if encontrado:
            return encontrado
    return None


def imprimir_pdf(navegador: str, html_ruta: Path, pdf_ruta: Path) -> None:
    # El navegador no resuelve rutas relativas: se le pasan absolutas.
    html_ruta, pdf_ruta = html_ruta.resolve(), pdf_ruta.resolve()
    with tempfile.TemporaryDirectory() as perfil:
        comando = [navegador, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={perfil}",
                   f"--print-to-pdf={pdf_ruta}", html_ruta.resolve().as_uri()]
        resultado = subprocess.run(comando, capture_output=True, text=True, timeout=120)
    if not pdf_ruta.is_file() or pdf_ruta.stat().st_size == 0:
        raise ErrorDeUso(f"El navegador no generó el PDF. Salida: {resultado.stderr.strip()[:300]}")


def paginas_a_png(pdf: Path, carpeta: Path, dpi: int = 70) -> str:
    """Deja cada página como PNG para mirarla. Necesita PyMuPDF, requisito del kit; sin él, falla y lo dice."""
    try:
        import pymupdf  # noqa: PLC0415
    except ImportError:
        raise ErrorDeUso("Falta PyMuPDF, requisito del kit, y sin él no se pueden mirar las páginas del PDF. "
                         "Instálalo con: python -m pip install pymupdf") from None
    carpeta.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(pdf) as doc:
        for i, pagina in enumerate(doc, 1):
            pagina.get_pixmap(dpi=dpi).save(carpeta / f"pagina_{i:02d}.png")
        return f"PNG: {len(doc)} páginas en {carpeta}. Mírelas todas, no una muestra."


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            if not flujo.isatty() and (flujo.encoding or "").lower().replace("-", "") != "utf8":
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description="Markdown a HTML y PDF con Chrome o Edge sin interfaz.")
    parser.add_argument("markdown", help="Archivo Markdown de origen.")
    parser.add_argument("--html", required=True, help="Archivo HTML a crear.")
    parser.add_argument("--pdf", help="Archivo PDF a crear. Si se omite, solo se genera el HTML.")
    parser.add_argument("--titulo", required=True, help="Título que va en la cabecera.")
    parser.add_argument("--color", help="Color de títulos y cabecera, en formato #RRGGBB. Por defecto, gris oscuro (sobrio) o azul (visual).")
    parser.add_argument("--tema", choices=("sobrio", "visual"), default="sobrio",
                        help="sobrio: el diseño simple de siempre. visual: portada, tarjetas, cajas de color, gráficos y pantallas.")
    parser.add_argument("--paginas-png", metavar="CARPETA", help="Con --pdf, deja cada página como PNG para revisarla (necesita PyMuPDF).")
    parser.add_argument("--logo", help="Imagen del logo: PNG, JPG, SVG, GIF o WEBP. Se incrusta en el HTML.")
    parser.add_argument("--logo-forma", choices=("original", "circulo"), default="original",
                        help="circulo: recorta el logo en círculo (solo con --tema visual); sirve para un logo con fondo que no es blanco ni transparente.")
    parser.add_argument("--firma", action="append", default=[], metavar="NOMBRE|CARGO",
                        help="Bloque de firma; repetible. Ejemplo: --firma \"Nombre Apellido|Cargo\".")
    parser.add_argument("--navegador", help="Ruta de Chrome o Edge. Si se omite, se busca.")
    parser.add_argument("--sobrescribir", action="store_true", help="Reemplazar el HTML o el PDF si ya existen.")
    args = parser.parse_args(argv)
    try:
        origen = Path(args.markdown)
        if not origen.is_file():
            raise ErrorDeUso(f"No existe {origen}")
        destinos = [Path(args.html)] + ([Path(args.pdf)] if args.pdf else [])
        for destino in destinos:
            if destino.exists() and not args.sobrescribir:
                raise ErrorDeUso(f"Ya existe {destino}; use --sobrescribir para reemplazarlo.")
        firmas = []
        for firma in args.firma:
            nombre, _, cargo = firma.partition("|")
            if not nombre.strip():
                raise ErrorDeUso(f"Firma sin nombre: {firma}")
            firmas.append((nombre.strip(), cargo.strip()))
        if args.paginas_png and not args.pdf:
            raise ErrorDeUso("--paginas-png necesita --pdf.")
        visual = args.tema == "visual"
        color = validar_color(args.color or ("#1F4E79" if visual else "#333333"))
        logo = logo_en_linea(Path(args.logo)) if args.logo else None
        texto = origen.read_text(encoding="utf-8-sig")
        portada = None
        if visual:
            try:
                portada, cuerpo = tema_visual.convertir(texto, origen.resolve().parent, color, markdown_a_html)
            except tema_visual.ErrorTema as error:
                raise ErrorDeUso(str(error)) from error
        else:
            if re.search(r"^:::", texto, re.M):
                raise ErrorDeUso("El Markdown usa bloques «:::»; ejecute con --tema visual.")
            cuerpo = markdown_a_html(texto)
        documento = armar_html(cuerpo, args.titulo, color, logo, firmas, portada, visual, args.logo_forma)
        Path(args.html).write_text(documento, encoding="utf-8")
        print(f"HTML: {args.html}")
        if args.pdf:
            navegador = buscar_navegador(args.navegador)
            if not navegador:
                raise ErrorDeUso("No se encontró Chrome ni Edge; indique su ruta con --navegador.")
            if Path(args.pdf).exists():
                Path(args.pdf).unlink()
            imprimir_pdf(navegador, Path(args.html), Path(args.pdf))
            print(f"PDF: {args.pdf}")
            if args.paginas_png:
                print(paginas_a_png(Path(args.pdf), Path(args.paginas_png)))
            print("Revise el PDF página por página: títulos sueltos al pie, páginas casi vacías y espacio para la firma.")
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
