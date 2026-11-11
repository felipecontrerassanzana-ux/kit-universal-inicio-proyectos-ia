"""Tema visual opcional del generador de informes: portada, tarjetas de cifras, cajas de color, gráficos y pantallas.

Se activa con `generar_pdf.py --tema visual`. Todo sale del Markdown del informe y del color que pasa el proyecto:
el kit no guarda logos, colores ni datos de nadie. Los gráficos se dibujan con SVG a partir de las cifras que el
informe escribe; este módulo no agrega ni calcula ningún dato.

Origen: la idea y la forma salen de un informe real de un proyecto de Felipe, que armó una plantilla visual sobre este
generador (portada, tarjetas de cifras, cajas por tipo de mensaje, gráficos de barras, recorrido y pantallas). Aquí se
reimplementa sin nada de ese proyecto: lo particular (colores, textos, cifras) ahora lo declara cada informe.

Sintaxis, dentro del Markdown (un bloque abre con `::: tipo` en su línea y cierra con `:::`; no se anidan):

    ::: hecho | decidido | necesito | propongo | limites | fuera | nota     caja de color con Markdown dentro
    ::: cifras        una línea por tarjeta:  - 113 | productos de ejemplo
    ::: pasos         una lista numerada o con viñetas; salen como pasos con círculo
    ::: barras        titulo:, pie:, unidad:, maximo:, series: A, B  y filas  Etiqueta | valor | valor2
    ::: flujo         titulo:, pie: y una línea por paso:  Paso | detalle
    ::: relacion      titulo:, pie:, origen: A | detalle, centro: B | detalle y una línea por destino: C | detalle
    ::: pantallas     columnas: 1 a 4 (opcional, por defecto 3) y una línea por imagen:  carpeta/captura.png | Título | Descripción | alto-máximo-en-píxeles

Logo: con `--logo-forma circulo` se recorta en círculo (para un logo con fondo que no es blanco ni transparente).

Portada: un bloque inicial entre líneas `---` con `marca:`, `subtitulo:`, `clave:` (repetible, «Grande | texto»),
`para:`, `de:` y `fecha:`. El título es `--titulo`.
"""

from __future__ import annotations

import base64
import html
import io
import re
from pathlib import Path

CAJAS = {"hecho", "decidido", "necesito", "propongo", "limites", "fuera", "nota"}
TIPOS = CAJAS | {"cifras", "pasos", "barras", "flujo", "relacion", "pantallas"}
IMAGENES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}
FUENTE_SVG = "Segoe UI, Arial, sans-serif"
TINTA = "#1f2428"
GRIS = "#6b7782"


class ErrorTema(Exception):
    pass


e = html.escape


def sin_corte(texto: str) -> str:
    """Une un número y su «%» con un espacio sin corte, para que la línea no los separe (RK-177 d)."""
    return re.sub(r"(\d) %", "\\1\u00a0%", texto)


# ---------------------------------------------------------------- color
def _rgb(color: str) -> tuple[int, int, int]:
    return int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)


def mezclar(color: str, con: str, cantidad: float) -> str:
    """Mezcla `color` con `con`; cantidad 0 deja `color`, 1 deja `con`."""
    a, b = _rgb(color), _rgb(con)
    return "#" + "".join(f"{round(x + (y - x) * cantidad):02x}" for x, y in zip(a, b))


def paleta(color: str) -> dict[str, str]:
    return {
        "base": color,
        "oscuro": mezclar(color, "#000000", 0.25),
        "claro": mezclar(color, "#ffffff", 0.45),
        "palido": mezclar(color, "#ffffff", 0.90),
        "borde": mezclar(color, "#ffffff", 0.75),
    }


# ---------------------------------------------------------------- imágenes
def imagen_en_linea(ruta: Path, base: Path, alto_max: int | None = None) -> str:
    ruta = ruta.resolve()
    if ruta.suffix.lower() not in IMAGENES:
        raise ErrorTema(f"Formato de imagen no admitido: {ruta.name}")
    if not ruta.is_relative_to(base.resolve()):
        raise ErrorTema(f"La imagen {ruta} está fuera de la carpeta del informe ({base}).")
    if not ruta.is_file():
        raise ErrorTema(f"No existe la imagen: {ruta}")
    datos = ruta.read_bytes()
    tipo = IMAGENES[ruta.suffix.lower()]
    try:  # Con Pillow se achica y se recorta; sin él se incrusta tal cual.
        from PIL import Image  # noqa: PLC0415
    except ImportError:
        return f"data:{tipo};base64,{base64.b64encode(datos).decode('ascii')}"
    try:
        im = Image.open(io.BytesIO(datos)).convert("RGB")
    except (OSError, ValueError) as error:  # Pillow lanza OSError con una imagen cortada o dañada
        raise ErrorTema(f"No se pudo leer la imagen {ruta.name}: {error}") from error
    if alto_max:
        im = im.crop((0, 0, im.width, min(alto_max, im.height)))
    if im.width > 900:
        im = im.resize((900, int(im.height * 900 / im.width)))
    salida = io.BytesIO()
    im.save(salida, "JPEG", quality=80, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(salida.getvalue()).decode("ascii")


# ---------------------------------------------------------------- gráficos
MONEDA = {"$", "clp", "peso", "pesos"}


def formato_valor(v: float, unidad: str = "") -> str:
    """Formato chileno: punto de miles, coma decimal; con unidad de dinero (`$`, `CLP`, `pesos`) sale `$6.613` (RK-178)."""
    entero, _, decimales = f"{abs(v):.10g}".partition(".")
    if "e" in f"{abs(v):.10g}":  # cifras enormes: sin notación científica
        entero, decimales = f"{abs(v):.0f}", ""
    cuerpo = f"{int(entero):,}".replace(",", ".") + (("," + decimales) if decimales else "")
    signo = "-" if v < 0 else ""
    if unidad.strip().lower() in MONEDA:
        return f"{signo}${cuerpo}"
    return f"{signo}{cuerpo}" + (f" {unidad}" if unidad else "")


def _numero(texto: str, linea: str) -> float:
    t = texto.strip()
    if re.fullmatch(r"-?\$?\d{1,3}(\.\d{3})+(,\d+)?", t):  # «6.613» o «1.234.567,5»: punto de miles
        t = t.replace("$", "").replace(".", "")
    t = t.replace("$", "")
    try:
        return float(t.replace(",", "."))
    except ValueError as error:
        raise ErrorTema(f"Valor no numérico «{texto.strip()}» en: {linea}") from error


def _claves(lineas: list[str]) -> tuple[dict[str, str], list[str]]:
    """Separa las líneas `clave: valor` conocidas de las demás."""
    claves: dict[str, str] = {}
    resto: list[str] = []
    for linea in lineas:
        m = re.match(r"^(titulo|pie|unidad|maximo|series|origen|centro):\s*(.*)$", linea.strip())
        if m:
            claves[m.group(1)] = m.group(2).strip()
        elif linea.strip():
            resto.append(linea.strip())
    return claves, resto


def figura(titulo: str, svg: str, pie: str) -> str:
    cabecera = f'<figcaption class="gt">{e(titulo)}</figcaption>' if titulo else ""
    return f'<figure class="graf">{cabecera}{svg}' + (f'<p class="pie">{e(pie)}</p>' if pie else "") + "</figure>"


def grafico_barras(lineas: list[str], p: dict[str, str]) -> str:
    claves, filas_txt = _claves(lineas)
    nombres = [s.strip() for s in claves.get("series", "").split(",") if s.strip()]
    if not filas_txt:
        raise ErrorTema("Un bloque «barras» necesita al menos una fila «Etiqueta | valor».")
    unidad = claves.get("unidad", "")
    filas: list[tuple[str, list[float]]] = []
    for linea in filas_txt:
        partes = [x.strip() for x in linea.split("|")]
        if len(partes) < 2:
            raise ErrorTema(f"Fila de barras sin valor: {linea}")
        filas.append((partes[0], [_numero(v, linea) for v in partes[1:]]))
    ns = max(len(v) for _, v in filas)
    if any(len(v) != ns for _, v in filas):
        raise ErrorTema("Todas las filas de «barras» deben traer la misma cantidad de valores.")
    if nombres and len(nombres) != ns:
        raise ErrorTema(f"«series:» trae {len(nombres)} nombres y las filas traen {ns} valores.")
    colores = [p["base"], p["claro"], "#7e97a3", p["oscuro"]]
    maximo = _numero(claves["maximo"], "maximo") if "maximo" in claves else max(max(v) for _, v in filas)
    if maximo <= 0:
        raise ErrorTema("El máximo de «barras» debe ser mayor que cero.")
    etiqueta_ancho = min(260, max(110, int(max(len(et) for et, _ in filas) * 6.4)))
    h_barra, sep = 17, 14
    h_fila = ns * (h_barra + 3) + sep
    ancho, x0, xmax = 640, etiqueta_ancho, 560
    leyenda = bool(nombres) and ns > 1
    alto = 34 + len(filas) * h_fila + (22 if leyenda else 0)
    s = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{e(claves.get("titulo", "Gráfico de barras"))}" '
         f'xmlns="http://www.w3.org/2000/svg" font-family="{FUENTE_SVG}">']
    if leyenda:
        lx = x0
        for k, nombre in enumerate(nombres):
            s.append(f'<rect x="{lx:.0f}" y="4" width="11" height="11" rx="2" fill="{colores[k % 4]}"/>'
                     f'<text x="{lx + 16:.0f}" y="14" font-size="11" fill="{TINTA}">{e(nombre)}</text>')
            lx += 24 + 6.2 * len(nombre)
    y = 26 + (18 if leyenda else 0)
    for etiqueta, valores in filas:
        s.append(f'<text x="{x0 - 10}" y="{y + ns * (h_barra + 3) / 2 + 2:.1f}" font-size="11.5" text-anchor="end" fill="{TINTA}">{e(etiqueta)}</text>')
        for k, v in enumerate(valores):
            w = max(2.0, (xmax - x0) * v / maximo)
            yy = y + k * (h_barra + 3)
            texto = formato_valor(v, unidad)
            s.append(f'<rect x="{x0}" y="{yy}" width="{w:.1f}" height="{h_barra}" rx="3" fill="{colores[k % 4]}"/>'
                     f'<text x="{x0 + w + 6:.1f}" y="{yy + 12.5}" font-size="11" font-weight="600" fill="{TINTA}">{e(texto)}</text>')
        y += h_fila
    s.append("</svg>")
    return figura(claves.get("titulo", ""), "".join(s), claves.get("pie", ""))


def grafico_flujo(lineas: list[str], p: dict[str, str]) -> str:
    claves, pasos_txt = _claves(lineas)
    pasos = [[x.strip() for x in linea.split("|")] for linea in pasos_txt]
    if len(pasos) < 2:
        raise ErrorTema("Un bloque «flujo» necesita al menos dos pasos.")
    n = len(pasos)
    w, gap = 98, 18
    ancho = n * w + (n - 1) * gap
    s = [f'<svg viewBox="0 0 {ancho} 74" role="img" aria-label="{e("Recorrido: " + " → ".join(x[0] for x in pasos))}" '
         f'xmlns="http://www.w3.org/2000/svg" font-family="{FUENTE_SVG}">']
    for i, paso in enumerate(pasos):
        x = i * (w + gap)
        s.append(f'<rect x="{x}" y="4" width="{w}" height="62" rx="9" fill="{p["palido"]}" stroke="{p["base"]}" stroke-width="1.6"/>'
                 f'<text x="{x + w / 2}" y="30" font-size="11.5" font-weight="700" text-anchor="middle" fill="{p["oscuro"]}">{e(paso[0])}</text>')
        if len(paso) > 1:
            s.append(f'<text x="{x + w / 2}" y="46" font-size="9.5" text-anchor="middle" fill="#4a5560">{e(paso[1])}</text>')
        if i < n - 1:
            s.append(f'<path d="M{x + w + 3} 35 h{gap - 8} m-5 -4 l5 4 l-5 4" fill="none" stroke="{p["base"]}" stroke-width="1.8" stroke-linecap="round"/>')
    s.append("</svg>")
    return figura(claves.get("titulo", ""), "".join(s), claves.get("pie", ""))


def grafico_relacion(lineas: list[str], p: dict[str, str]) -> str:
    claves, destinos_txt = _claves(lineas)
    if "origen" not in claves or "centro" not in claves or not destinos_txt:
        raise ErrorTema("Un bloque «relacion» necesita «origen:», «centro:» y al menos un destino.")
    origen = [x.strip() for x in claves["origen"].split("|")]
    centro = [x.strip() for x in claves["centro"].split("|")]
    destinos = [[x.strip() for x in linea.split("|")] for linea in destinos_txt]
    alto = max(150, 6 + len(destinos) * 48)
    medio = alto / 2
    s = [f'<svg viewBox="0 0 640 {alto}" role="img" aria-label="{e(claves.get("titulo", "Relación"))}" '
         f'xmlns="http://www.w3.org/2000/svg" font-family="{FUENTE_SVG}">']
    s.append(f'<rect x="4" y="{medio - 30:.0f}" width="130" height="60" rx="10" fill="{p["palido"]}" stroke="{p["base"]}" stroke-width="1.6"/>'
             f'<text x="69" y="{medio - 3:.0f}" font-size="13" font-weight="700" text-anchor="middle" fill="{p["oscuro"]}">{e(origen[0])}</text>')
    if len(origen) > 1:
        s.append(f'<text x="69" y="{medio + 15:.0f}" font-size="10" text-anchor="middle" fill="#4a5560">{e(origen[1])}</text>')
    s.append(f'<rect x="215" y="{medio - 40:.0f}" width="150" height="80" rx="10" fill="{p["base"]}"/>'
             f'<text x="290" y="{medio - 5:.0f}" font-size="14" font-weight="700" text-anchor="middle" fill="#fff">{e(centro[0])}</text>')
    if len(centro) > 1:
        s.append(f'<text x="290" y="{medio + 14:.0f}" font-size="10" text-anchor="middle" fill="#fff">{e(centro[1])}</text>')
    s.append(f'<path d="M138 {medio:.0f} h72 m-6 -5 l6 5 l-6 5" fill="none" stroke="{p["base"]}" stroke-width="2" stroke-linecap="round"/>')
    for i, destino in enumerate(destinos):
        y = 6 + i * 48
        s.append(f'<rect x="470" y="{y}" width="166" height="38" rx="8" fill="#fff" stroke="#9fb4bf" stroke-width="1.4" stroke-dasharray="4 3"/>'
                 f'<text x="553" y="{y + 16}" font-size="11.5" font-weight="700" text-anchor="middle" fill="{TINTA}">{e(destino[0])}</text>')
        if len(destino) > 1:
            s.append(f'<text x="553" y="{y + 30}" font-size="9.5" text-anchor="middle" fill="{GRIS}">{e(destino[1])}</text>')
        s.append(f'<path d="M368 {medio:.0f} C 420 {medio:.0f}, 420 {y + 19}, 462 {y + 19} m-6 -4 l6 4 l-6 4" fill="none" stroke="#9fb4bf" stroke-width="1.5" stroke-linecap="round"/>')
    s.append("</svg>")
    return figura(claves.get("titulo", ""), "".join(s), claves.get("pie", ""))


# ---------------------------------------------------------------- bloques
def _items(lineas: list[str]) -> list[str]:
    salida = []
    for linea in lineas:
        m = re.match(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$", linea)
        if m:
            salida.append(m.group(1).strip())
        elif linea.strip():
            raise ErrorTema(f"Se esperaba una línea de lista y llegó: {linea.strip()}")
    return salida


def bloque_a_html(tipo: str, lineas: list[str], base: Path, p: dict[str, str], md_a_html) -> str:
    if tipo in CAJAS:
        return f'<div class="callout {tipo}">{md_a_html(chr(10).join(lineas))}</div>'
    if tipo == "cifras":
        tarjetas = []
        for item in _items(lineas):
            grande, _, texto = item.partition("|")
            tarjetas.append(f'<div class="kpi"><b>{sin_corte(e(grande.strip()))}</b><span>{sin_corte(e(texto.strip()))}</span></div>')
        if not tarjetas:
            raise ErrorTema("Un bloque «cifras» necesita al menos una tarjeta «- cifra | texto».")
        return '<div class="kpis">' + "".join(tarjetas) + "</div>"
    if tipo == "pasos":
        items = _items(lineas)
        if not items:
            raise ErrorTema("Un bloque «pasos» necesita al menos un paso.")
        return '<div class="pasos">' + "".join(
            f'<div class="paso"><span class="n">{i}</span><div class="t">{re.sub(r"^<p>|</p>$", "", md_a_html(t))}</div></div>'
            for i, t in enumerate(items, 1)) + "</div>"
    if tipo == "barras":
        return grafico_barras(lineas, p)
    if tipo == "flujo":
        return grafico_flujo(lineas, p)
    if tipo == "relacion":
        return grafico_relacion(lineas, p)
    if tipo == "pantallas":
        celdas = []
        columnas = 3
        for linea in (x for x in lineas if x.strip()):
            m_col = re.match(r"^columnas:\s*(\d+)\s*$", linea.strip())
            if m_col:  # `columnas: 1` o `2` agranda las capturas; por defecto, 3
                if not 1 <= int(m_col.group(1)) <= 4:
                    raise ErrorTema("«columnas:» de pantallas va de 1 a 4.")
                columnas = int(m_col.group(1))
                continue
            partes = [x.strip() for x in linea.split("|")]
            if len(partes) < 2:
                raise ErrorTema(f"Línea de pantallas sin título: {linea}")
            alto = int(partes[3]) if len(partes) > 3 and partes[3].isdigit() else None
            src = imagen_en_linea(base / partes[0], base, alto)
            desc = f"<br>{e(partes[2])}" if len(partes) > 2 and partes[2] else ""
            celdas.append(f'<figure class="pant"><img src="{src}" alt="{e(partes[1])}"><figcaption><strong>{e(partes[1])}</strong>{desc}</figcaption></figure>')
        if not celdas:
            raise ErrorTema("Un bloque «pantallas» necesita al menos una imagen.")
        return f'<div class="pantallas" style="grid-template-columns: repeat({columnas}, 1fr)">{"".join(celdas)}</div>'
    raise ErrorTema(f"Tipo de bloque desconocido: {tipo}")


def separar_portada(texto: str) -> tuple[dict[str, list[str]] | None, str]:
    """Quita el bloque inicial entre `---` y devuelve sus claves (cada una puede repetirse)."""
    m = re.match(r"\A\s*---\s*\n(.*?)\n---\s*\n", texto, re.S)
    if not m:
        return None, texto
    claves: dict[str, list[str]] = {}
    for linea in m.group(1).splitlines():
        if not linea.strip():
            continue
        k, sep, v = linea.partition(":")
        if not sep or k.strip() not in {"marca", "subtitulo", "clave", "para", "de", "fecha"}:
            raise ErrorTema(f"Línea no válida en la portada: {linea.strip()}")
        claves.setdefault(k.strip(), []).append(v.strip())
    return claves, texto[m.end():]


def portada_html(meta: dict[str, list[str]], titulo: str, logo: str | None) -> str:
    def uno(k: str) -> str:
        return meta.get(k, [""])[0]

    claves = ""
    if meta.get("clave"):
        tarjetas = "".join(
            f"<div><b>{e(c.partition('|')[0].strip())}</b><span>{e(c.partition('|')[2].strip())}</span></div>" for c in meta["clave"][:3])
        claves = f'<div class="claves">{tarjetas}</div>'
    ficha = "".join(f"<div><b>{r}</b><span>{e(uno(k))}</span></div>" for r, k in (("Para", "para"), ("De", "de"), ("Fecha", "fecha")) if uno(k))
    return ('<section class="portada"><div class="circ1"></div><div class="circ2"></div>'
            + (f'<img class="logo" src="{logo}" alt="">' if logo else "")
            + (f'<div class="marca">{e(uno("marca"))}</div>' if uno("marca") else "")
            + f"<h1>{e(titulo)}</h1>"
            + (f'<div class="sub">{e(uno("subtitulo"))}</div>' if uno("subtitulo") else "")
            + claves + (f'<div class="ficha">{ficha}</div>' if ficha else "") + "</section>")


def convertir(texto: str, base: Path, color: str, md_a_html) -> tuple[dict[str, list[str]] | None, str]:
    """Markdown con bloques `:::` a HTML. Devuelve las claves de la portada, si hay, y el cuerpo."""
    meta, texto = separar_portada(texto)
    p = paleta(color)
    partes: list[str] = []
    normal: list[str] = []
    lineas = texto.splitlines()
    i = 0
    while i < len(lineas):
        m = re.match(r"^:::\s*(\w+)\s*$", lineas[i].strip())
        if not m:
            if lineas[i].strip().startswith(":::"):
                raise ErrorTema(f"Línea {i + 1}: «:::» de cierre sin bloque abierto o con texto de más: {lineas[i].strip()}")
            normal.append(lineas[i])
            i += 1
            continue
        tipo = m.group(1)
        if tipo not in TIPOS:
            raise ErrorTema(f"Línea {i + 1}: bloque desconocido «{tipo}». Los válidos: {', '.join(sorted(TIPOS))}.")
        inicio = i + 1
        i += 1
        while i < len(lineas) and lineas[i].strip() != ":::":
            i += 1
        if i >= len(lineas):
            raise ErrorTema(f"Línea {inicio}: el bloque «{tipo}» no se cierra con «:::».")
        partes.append(md_a_html(chr(10).join(normal)))
        normal = []
        partes.append(bloque_a_html(tipo, lineas[inicio:i], base, p, md_a_html))
        i += 1
    partes.append(md_a_html(chr(10).join(normal)))
    return meta, posprocesar("\n".join(x for x in partes if x))


def posprocesar(cuerpo: str) -> str:
    """Números de sección en círculo y columnas de recomendación y respuesta en las tablas."""
    cuerpo = re.sub(r"<h2>(\d+)\.\s+(.*?)</h2>", r'<h2><span class="num">\1</span>\2</h2>', cuerpo)
    cuerpo = re.sub(r"<h2>Anexo\s+([A-Za-z0-9])[.:]\s+(.*?)</h2>", r'<h2><span class="num">\1</span>\2</h2>', cuerpo)

    def tabla(m: re.Match) -> str:
        t = m.group(0)
        cab = [re.sub(r"<.*?>", "", c).strip().lower() for c in re.findall(r"<th>(.*?)</th>", t, re.S)]
        clases = {i: ("rec" if "recomend" in c else "resp") for i, c in enumerate(cab) if "recomend" in c or c in ("respuesta", "tu respuesta")}
        if not clases:
            return t

        def fila(f: re.Match) -> str:
            celdas = re.findall(r"<td>.*?</td>", f.group(0), re.S)
            if len(celdas) != len(cab):
                return f.group(0)
            for i, clase in clases.items():
                if clase == "rec" and re.sub(r"<.*?>", "", celdas[i]).strip().lower().startswith("sin recomend"):
                    clase = "sinrec"
                celdas[i] = celdas[i].replace("<td>", f'<td class="{clase}">', 1)
            return "<tr>" + "".join(celdas) + "</tr>"

        return re.sub(r"<tr><td>.*?</tr>", fila, t, flags=re.S)

    return re.sub(r"<table>.*?</table>", tabla, cuerpo, flags=re.S)


# ---------------------------------------------------------------- estilo
def css(color: str, titulo: str, logo_forma: str = "original") -> str:
    p = paleta(color)
    pie = titulo.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return f"""
@page {{ size: A4; margin: 18mm 17mm 20mm 17mm;
  @bottom-center {{ content: "{pie} · " counter(page); font: 8pt 'Segoe UI', Arial, sans-serif; color: {GRIS}; }} }}
@page :first {{ margin: 0; @bottom-center {{ content: none; }} }}
* {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; box-sizing: border-box; }}
body {{ font-family: "Segoe UI", Arial, sans-serif; font-size: 10.3pt; line-height: 1.5; color: {TINTA}; margin: 0; }}
.portada {{ height: 297mm; padding: 26mm 22mm 20mm; background: linear-gradient(160deg, {p["palido"]} 0%, #fff 55%); position: relative; break-after: page; page-break-after: always; overflow: hidden; }}
.portada .circ1 {{ position: absolute; right: -40mm; top: -30mm; width: 120mm; height: 120mm; border-radius: 50%; background: {p["claro"]}; opacity: .35; }}
.portada .circ2 {{ position: absolute; left: -35mm; bottom: -45mm; width: 110mm; height: 110mm; border-radius: 50%; background: {p["base"]}; opacity: .12; }}
.portada img.logo {{ max-width: 46mm; max-height: 46mm; position: relative; display: block; mix-blend-mode: multiply; }}
.portada .marca {{ margin-top: 16mm; font-size: 10pt; letter-spacing: .18em; text-transform: uppercase; color: {p["base"]}; font-weight: 700; position: relative; }}
.portada h1 {{ font-size: 30pt; line-height: 1.12; margin: 4mm 0 6mm; color: {TINTA}; position: relative; }}
.portada .sub {{ font-size: 13.5pt; color: #3c4750; max-width: 130mm; position: relative; }}
.portada .claves {{ position: relative; display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; margin-top: 16mm; max-width: 150mm; }}
.portada .claves div {{ background: #fff; border-left: 4px solid {p["claro"]}; border-radius: 6px; padding: 3mm 4mm; box-shadow: 0 1mm 3mm rgba(0,0,0,.10); }}
.portada .claves b {{ display: block; font-size: 13pt; color: {p["oscuro"]}; }} .portada .claves span {{ font-size: 8.8pt; color: #3c4750; line-height: 1.3; display: block; }}
.portada .ficha {{ position: absolute; left: 22mm; right: 22mm; bottom: 26mm; border-top: 3px solid {p["base"]}; padding-top: 6mm; display: grid; grid-template-columns: repeat(3, 1fr); gap: 8mm; }}
.portada .ficha b {{ display: block; font-size: 8pt; text-transform: uppercase; letter-spacing: .1em; color: {GRIS}; }}
.portada .ficha span {{ font-size: 10.5pt; }}
header {{ display: flex; align-items: center; gap: 10mm; border-bottom: 2px solid {p["base"]}; padding-bottom: 4mm; margin-bottom: 8mm; }}
header .logo {{ max-height: 18mm; max-width: 50mm; }} header .titulo {{ font-size: 18pt; font-weight: 600; color: {p["oscuro"]}; }}
h1 {{ color: {p["oscuro"]}; font-size: 18pt; }}
h2 {{ font-size: 16pt; color: {p["oscuro"]}; margin: 9mm 0 3mm; break-after: avoid; page-break-after: avoid; break-inside: avoid; border-bottom: 1.5px solid {p["borde"]}; padding-bottom: 2mm; }}
h2 .num {{ display: inline-flex; vertical-align: middle; margin-right: 3.5mm; align-items: center; justify-content: center; min-width: 9mm; height: 9mm; border-radius: 50%; background: {p["base"]}; color: #fff; font-size: 11.5pt; font-weight: 700; }}
h3 {{ font-size: 11.8pt; color: {p["base"]}; margin: 5mm 0 2mm; break-after: avoid; page-break-after: avoid; }}
h4 {{ color: {p["oscuro"]}; break-after: avoid; page-break-after: avoid; }}
p, li {{ orphans: 3; widows: 3; }}
table {{ border-collapse: separate; border-spacing: 0; width: 100%; margin: 4mm 0; font-size: 9.3pt; border: 1px solid #cfdbe3; border-radius: 6px; overflow: hidden; }}
th {{ background: {p["base"]}; color: #fff; text-align: left; padding: 2mm 2.5mm; font-weight: 600; }}
td {{ padding: 1.8mm 2.5mm; border-top: 1px solid #e2eaf0; vertical-align: top; }}
tbody tr:nth-child(even) td {{ background: #f6fafc; }}
tr {{ break-inside: avoid; page-break-inside: avoid; }}
td.sinrec {{ color: {GRIS}; }} td.rec {{ background: #e8f5ec !important; font-weight: 600; }} td.resp {{ background: #fffbe6 !important; min-width: 24mm; }}
.kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(24mm, 1fr)); gap: 3mm; margin: 4mm 0 5mm; }}
.kpi {{ background: {p["palido"]}; border-radius: 8px; padding: 3mm 2mm; text-align: center; border-top: 3px solid {p["base"]}; break-inside: avoid; }}
.kpi b {{ display: block; font-size: 20pt; color: {p["oscuro"]}; line-height: 1.1; }} .kpi span {{ font-size: 8pt; color: #3c4750; line-height: 1.25; display: block; margin-top: 1mm; }}
.callout {{ border-radius: 8px; padding: 3mm 4mm; margin: 3.5mm 0; border-left: 5px solid {p["base"]}; background: {p["palido"]}; break-inside: avoid; page-break-inside: avoid; }}
.callout > :first-child {{ margin-top: 0; }} .callout > :last-child {{ margin-bottom: 0; }} .callout ul {{ margin: 1.5mm 0 0; padding-left: 5mm; }}
.callout.hecho {{ border-color: {p["base"]}; }} .callout.decidido {{ border-color: {GRIS}; background: #f1f4f6; }}
.callout.necesito {{ border-color: {p["oscuro"]}; background: {mezclar(color, "#ffffff", 0.82)}; }}
.callout.propongo {{ border-color: #2e7d32; background: #e8f5ec; }}
.callout.limites {{ border-color: #be6500; background: #fff7ea; }}
.callout.fuera {{ border-color: #9fb4bf; background: #f6f8f9; font-size: 9.6pt; }}
.callout.nota {{ border-color: {p["claro"]}; }}
.graf {{ margin: 4mm 0; padding: 3mm 4mm; border: 1px solid {p["borde"]}; border-radius: 8px; background: #fff; break-inside: avoid; page-break-inside: avoid; }}
.graf svg {{ width: 100%; height: auto; display: block; }} .gt {{ font-weight: 700; font-size: 10.3pt; color: {p["oscuro"]}; margin-bottom: 1.5mm; }}
.pie {{ font-size: 8.3pt; color: {GRIS}; margin: 1.5mm 0 0; }}
.pantallas {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; margin: 4mm 0; align-items: start; break-before: avoid; page-break-before: avoid; }}
.pant {{ margin: 0; break-inside: avoid; page-break-inside: avoid; }} .pant img {{ width: 100%; display: block; border: 1px solid #cfdbe3; border-radius: 6px; }}
.pant figcaption {{ font-size: 8.3pt; color: #3c4750; margin-top: 1.5mm; line-height: 1.3; }}
.pasos {{ margin: 3mm 0; }} .paso {{ display: flex; gap: 4mm; align-items: flex-start; margin: 2.2mm 0; break-inside: avoid; }}
.paso .n {{ flex: none; width: 8mm; height: 8mm; border-radius: 50%; background: {p["base"]}; color: #fff; font-weight: 700; text-align: center; line-height: 8mm; font-size: 10pt; }}
.paso .t {{ padding-top: .6mm; }}
.firmas {{ break-inside: avoid; page-break-inside: avoid; display: flex; gap: 15mm; margin-top: 18mm; }}
.firma {{ min-width: 70mm; }} .firma .linea {{ border-top: 1px solid #333; margin-bottom: 2mm; }} .firma .nombre {{ font-weight: 700; }}
ul {{ padding-left: 5.5mm; }} code {{ background: #eef2f5; padding: 0 1mm; border-radius: 3px; }}
""" + ("""
.portada img.logo { width: 40mm; height: 40mm; max-width: none; max-height: none; object-fit: cover; border-radius: 50%; mix-blend-mode: normal; }
header .logo { width: 18mm; height: 18mm; object-fit: cover; border-radius: 50%; }
""" if logo_forma == "circulo" else "")
