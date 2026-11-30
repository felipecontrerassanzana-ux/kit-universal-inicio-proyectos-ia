"""Enlaces y rutas relativas que una mudanza de carpetas deja apuntando a un sitio que ya no existe.

Mover una carpeta no cambia un enlace relativo entre dos archivos que se mueven juntos, pero sí rompe:

  - el enlace de un archivo que se queda (un proyecto vecino) hacia algo que se fue: `../../ChatGPT/Proyecto/README.md`;
  - el enlace de un archivo que se fue hacia algo que se queda, o hacia otro nivel, cuando la carpeta cambia de profundidad.

Aquí se calcula, para cada referencia relativa de un texto, adónde apuntaba antes y adónde apunta ahora lo que se movió, y se
escribe la referencia que llega al mismo sitio desde la ubicación nueva del archivo. No usa a la IA: es aritmética de rutas.

Reconoce enlaces de Markdown (`](ruta)` y `](<ruta con espacios>)`), atributos `href` y `src` de HTML y, solo en textos
(`.md`, `.txt`, `.rst`, `.html`), rutas sueltas que empiezan por `./` o `../`. Conserva lo que lleva la referencia: la
codificación (`%20`), el tipo de barra, el `./` inicial, la barra final y la parte `#ancla` o `?consulta`.

No reescribe una referencia cuyo destino no existe ni antes ni después (puede ser un ejemplo en un texto), ni la que no es una
ruta relativa (una dirección con esquema, una ruta absoluta, una ancla o una variable).
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Callable, Iterator
from urllib.parse import quote, unquote

SUFIJOS_CON_RUTAS_SUELTAS = {".md", ".txt", ".rst", ".html", ".htm", ".markdown"}

REFERENCIA = re.compile(
    r"(?P<md_ang>\]\(\s*<)(?P<t1>[^>\n]*)"
    r"|(?P<md>\]\(\s*)(?P<t2>[^)\s<>]+)"
    r"|(?P<html>\b(?:href|src)\s*=\s*[\"'])(?P<t3>[^\"'\n]+)"
    r"|(?<![\w/\\.:%@~-])(?P<t4>(?:\.\.?[/\\])+[^\s)\"'<>\]`,;|*]*)",
    re.IGNORECASE,
)
# Toda forma de REFERENCIA contiene una de estas marcas; si el texto no tiene ninguna, no hace falta recorrerlo con la expresión larga.
MARCAS_DE_REFERENCIA = ("](", "./", ".\\")


def _puede_tener_referencias(texto: str) -> bool:
    if any(marca in texto for marca in MARCAS_DE_REFERENCIA):
        return True
    minusculas = texto.lower()
    return "href" in minusculas or "src" in minusculas


NO_ES_RELATIVA = re.compile(r"^(?:[A-Za-z][A-Za-z0-9+.\-]*:|[/\\#{$<%~?])")


def clave(ruta: str) -> str:
    return os.path.normcase(os.path.normpath(ruta))


def reubicar(ruta: str, antes: str, despues: str) -> str | None:
    """La ruta tal como queda tras el movimiento, o None si no estaba bajo ANTES."""
    normal = os.path.normpath(ruta)
    base = os.path.normpath(antes)
    if clave(normal) == clave(base):
        return os.path.normpath(despues)
    if clave(normal).startswith(clave(base) + os.sep):
        return os.path.join(os.path.normpath(despues), normal[len(base) + 1:])
    return None


def reubicar_pares(ruta: str, pares: list[tuple[str, str]]) -> str | None:
    """Como `reubicar`, con los pares (origen, destino) de cada elemento movido."""
    for a, d in pares:
        nueva = reubicar(ruta, a, d)
        if nueva:
            return nueva
    return None


def ubicaciones(ruta: Path, donde: str, pares: list[tuple[str, str]]) -> tuple[Path, Path]:
    """(dónde estaba el archivo, dónde queda) según dónde se encuentra ahora.

    `donde`: «antes» si todavía está en su ubicación vieja, «despues» si ya está en la nueva, «fija» si no se mueve (un vecino).
    """
    if donde == "antes":
        nueva = reubicar_pares(str(ruta), pares)
        return ruta, Path(nueva) if nueva else ruta
    if donde == "despues":
        vieja = reubicar_pares(str(ruta), [(d, a) for a, d in pares])
        return (Path(vieja) if vieja else ruta), ruta
    return ruta, ruta


def _partir(referencia: str) -> tuple[str, str]:
    """(ruta, cola) con la cola `#ancla` o `?consulta` aparte."""
    corte = min((i for i in (referencia.find("#"), referencia.find("?")) if i >= 0), default=len(referencia))
    return referencia[:corte], referencia[corte:]


def _existe(ruta: str) -> bool:
    return os.path.lexists(ruta)


def _recortar_final(token: str) -> tuple[str, str]:
    """Una ruta suelta al final de una frase arrastra el punto: se lo deja fuera."""
    if token.endswith(".") and not token.endswith(("/.", "/..", "\\.", "\\..")) and token not in (".", ".."):
        return token[:-1], "."
    return token, ""


def referencias(texto: str, rutas_sueltas: bool) -> Iterator[tuple[int, int, str]]:
    """(inicio, fin, referencia) de cada referencia relativa posible del texto."""
    if not _puede_tener_referencias(texto):
        return
    for m in REFERENCIA.finditer(texto):
        for nombre in ("t1", "t2", "t3", "t4"):
            if m.group(nombre) is None:
                continue
            referencia, inicio = m.group(nombre), m.start(nombre)
            if nombre == "t4":
                if not rutas_sueltas:
                    break
                referencia, _ = _recortar_final(referencia)
            if referencia and not NO_ES_RELATIVA.match(referencia):
                yield inicio, inicio + len(referencia), referencia
            break


def _nueva_referencia(referencia: str, antes: Path, despues: Path, pares: list[tuple[str, str]]) -> str | None:
    """La referencia que llega al mismo sitio (o a donde se fue) desde la ubicación nueva del archivo; None si no cambia."""
    ruta, cola = _partir(referencia)
    if not ruta:
        return None
    codificada = "%" in ruta
    decodificada = unquote(ruta) if codificada else ruta
    con_invertidas = "\\" in decodificada and "/" not in decodificada
    normal = decodificada.replace("\\", "/")
    objetivo_antes = os.path.normpath(os.path.join(str(antes.parent), normal))
    objetivo_despues = reubicar_pares(objetivo_antes, pares)
    if objetivo_despues is None:
        if clave(str(antes)) == clave(str(despues)):
            return None  # ni el archivo ni el destino se movieron
        objetivo_despues = objetivo_antes
    if not (_existe(objetivo_antes) or _existe(objetivo_despues)):
        return None
    try:
        relativa = os.path.relpath(objetivo_despues, str(despues.parent)).replace(os.sep, "/")
    except ValueError:  # otra unidad de disco: no hay ruta relativa
        return None
    if os.path.normcase(os.path.normpath(normal)).replace(os.sep, "/") == os.path.normcase(relativa):
        return None
    if normal.endswith("/") and not relativa.endswith("/"):
        relativa += "/"
    if normal.startswith("./") and not relativa.startswith("."):
        relativa = "./" + relativa
    if codificada:
        relativa = quote(relativa, safe="/:")
    if con_invertidas:
        relativa = relativa.replace("/", "\\")
    return relativa + cola


def reescribir(texto: str, antes: Path, despues: Path, pares: list[tuple[str, str]], rutas_sueltas: bool) -> tuple[str, list[tuple[str, str]]]:
    """El texto con cada referencia relativa rota por la mudanza apuntando al sitio nuevo, y la lista (vieja, nueva) de lo cambiado."""
    cambios: list[tuple[str, str]] = []
    partes: list[str] = []
    cursor = 0
    for inicio, fin, referencia in referencias(texto, rutas_sueltas):
        nueva = _nueva_referencia(referencia, antes, despues, pares)
        if nueva is None or nueva == referencia:
            continue
        partes.append(texto[cursor:inicio])
        partes.append(nueva)
        cursor = fin
        cambios.append((referencia, nueva))
    partes.append(texto[cursor:])
    return "".join(partes), cambios


def existe_tras_la_mudanza(pares: list[tuple[str, str]]) -> Callable[[str], bool]:
    """Cómo se vería el disco con la copia ya hecha y el original todavía en su sitio, sin haber copiado nada.

    Una ruta bajo el destino de un elemento existe si existe su equivalente en el origen; las demás, si existen hoy."""
    inversos = [(d, a) for a, d in pares]

    def existe(ruta: str) -> bool:
        origen = reubicar_pares(ruta, inversos)
        return _existe(origen if origen is not None else ruta)
    return existe


def rotas_por_la_mudanza(texto: str, archivo: Path, antes: Path, pares: list[tuple[str, str]], rutas_sueltas: bool,
                         existe: Callable[[str], bool] | None = None) -> list[tuple[int, str]]:
    """(línea, referencia) de lo que funcionaba antes de la mudanza y ya no funcionará.

    `archivo` es donde está ahora; `antes`, dónde estaba. `existe` dice si una ruta existe (por defecto, en el disco);
    `existe_tras_la_mudanza` permite preverlo antes de copiar. Se considera rota la referencia que:
      - llega a algo que sigue en la ubicación antigua de lo movido (se rompe cuando se borre el original), o
      - no llega a nada ahora, y antes sí llegaba (el destino existía, donde estaba o donde quedó).
    Una referencia que ya estaba rota antes de la mudanza no se cuenta: no la causó ella.
    """
    existe = existe or _existe
    resultado = []
    for inicio, _, referencia in referencias(texto, rutas_sueltas):
        ruta, _ = _partir(referencia)
        if not ruta:
            continue
        normal = (unquote(ruta) if "%" in ruta else ruta).replace("\\", "/")
        objetivo = os.path.normpath(os.path.join(str(archivo.parent), normal))
        linea = texto.count("\n", 0, inicio) + 1
        if existe(objetivo):
            if reubicar_pares(objetivo, pares) is not None:
                resultado.append((linea, referencia))
            continue
        objetivo_antes = os.path.normpath(os.path.join(str(antes.parent), normal))
        movido = reubicar_pares(objetivo_antes, pares)
        if existe(objetivo_antes) or (movido is not None and existe(movido)):
            resultado.append((linea, referencia))
    return resultado
