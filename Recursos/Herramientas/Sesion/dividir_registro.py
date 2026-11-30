"""Divide un registro histórico grande en índice y tramos, sin cambiar el texto de sus entradas.

Es la regla 8 de AHORRO_DE_CONTEXTO.md hecha en código: el archivo original queda
como índice y su texto pasa a tramos de unos 40 KB. Uso:

    python dividir_registro.py ARCHIVO.md --orden reciente-primero|antiguo-primero
                               [--carpeta NOMBRE] [--nivel 2] [--tramo-kb 40]
                               [--ajustar-enlaces] [--simular] [--forzar]

  --orden            obligatorio: qué entrada va primero en el archivo. Decide cuál es
                     el tramo «más reciente», que se nombra con `_y_siguientes`.
  --carpeta          donde quedan los tramos, junto al archivo (por defecto,
                     «<nombre>_tramos»). Debe no existir o estar vacía.
  --nivel            nivel de los encabezados que abren una entrada (por defecto 2, `## `).
  --ajustar-enlaces  reescribe, en los demás .md del proyecto, los enlaces con ancla
                     que apuntaban a una entrada del archivo, para que apunten a su
                     tramo. Sin esta opción solo se informan.
  --simular          muestra qué haría, sin escribir nada.
  --forzar           divide aunque el archivo pese menos de 200 KB o tenga cambios sin
                     guardar en Git.

Antes de reemplazar el original, vuelve a leer del disco cada tramo y comprueba que
cada entrada está, una sola vez, con el mismo texto (salvo la ruta `../` que se suma
a los enlaces relativos y los enlaces con ancla que cambian de tramo). Si algo no
coincide, borra lo que creó y deja el original intacto.

Sale con 0 si dividió o simuló, y con 2 si no pudo.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote, unquote

EXCLUIDAS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
MINIMO_KB = 200  # DK-041: por debajo, dividir no ahorra contexto y arriesga perderlo
ENCABEZADO = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
IDENTIFICADOR = re.compile(r"\b(?:[A-Z]{1,4}-\d{1,4}|\d{4}-\d{2}-\d{2})\b")
ENLACE = re.compile(r"(?<!\!)(\[[^\]]*\]\()(<[^>\n]+>|[^)\s]+)((?:\s+\"[^\"]*\")?\))")


class ErrorDeUso(Exception):
    pass


class Entrada:
    def __init__(self, titulo: str, lineas: list[str], posicion: int) -> None:
        self.titulo = titulo
        self.lineas = lineas
        self.posicion = posicion
        self.anclas_orig: list[str] = []  # las de todos sus encabezados en el archivo original
        self.anclas_nuevas: list[str] = []  # las de los mismos encabezados en su tramo

    def texto(self, salto: str) -> str:
        return salto.join(self.lineas).rstrip()

    def identificador(self) -> str:
        encontrado = IDENTIFICADOR.search(self.titulo)
        return encontrado.group(0) if encontrado else f"E{self.posicion:03d}"


def ancla_de(titulo: str) -> str:
    """Ancla de un encabezado, al estilo de GitHub."""
    titulo = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titulo)
    titulo = re.sub(r"[*_`]", "", titulo).strip().lower()
    titulo = unicodedata.normalize("NFC", titulo)
    titulo = "".join(c for c in titulo if c.isalnum() or c in " -_")
    return titulo.replace(" ", "-")


def numerar(base: str, vistas: dict[str, int]) -> str:
    repetida = vistas.get(base, 0)
    vistas[base] = repetida + 1
    return base if repetida == 0 else f"{base}-{repetida}"


def titulos_de(lineas: list[str]) -> list[str]:
    """Títulos de todos los encabezados de unas líneas, sin los de bloques de código."""
    titulos = []
    en_bloque = False
    for linea in lineas:
        if linea.lstrip().startswith(("```", "~~~")):
            en_bloque = not en_bloque
            continue
        m = ENCABEZADO.match(linea)
        if not en_bloque and m:
            titulos.append(m.group(2))
    return titulos


def partir(texto: str, nivel: int, salto: str) -> tuple[str, list[Entrada]]:
    """El texto antes de la primera entrada y las entradas, con las líneas tal cual."""
    lineas = texto.split(salto)
    en_bloque = False
    inicios = []
    for i, linea in enumerate(lineas):
        if linea.lstrip().startswith(("```", "~~~")):
            en_bloque = not en_bloque
            continue
        m = ENCABEZADO.match(linea)
        if not en_bloque and m and len(m.group(1)) == nivel:
            inicios.append((i, m.group(2)))
    if not inicios:
        raise ErrorDeUso(f"no hay encabezados de nivel {nivel} que abran entradas")
    preambulo = salto.join(lineas[:inicios[0][0]])
    entradas = []
    vistas: dict[str, int] = {}
    for titulo in titulos_de(lineas[:inicios[0][0]]):
        numerar(ancla_de(titulo), vistas)
    for k, (i, titulo) in enumerate(inicios):
        fin = inicios[k + 1][0] if k + 1 < len(inicios) else len(lineas)
        entrada = Entrada(titulo, lineas[i:fin], k + 1)
        entrada.anclas_orig = [numerar(ancla_de(t), vistas) for t in titulos_de(entrada.lineas)]
        entradas.append(entrada)
    return preambulo, entradas


def agrupar(entradas: list[Entrada], tope: int, salto: str) -> list[list[Entrada]]:
    """Tramos consecutivos de hasta `tope` bytes; una entrada más grande queda sola."""
    tramos: list[list[Entrada]] = []
    actual: list[Entrada] = []
    peso = 0
    for entrada in entradas:
        tamano = len(entrada.texto(salto).encode("utf-8")) + 2 * len(salto)
        if actual and peso + tamano > tope:
            tramos.append(actual)
            actual, peso = [], 0
        actual.append(entrada)
        peso += tamano
    if actual:
        tramos.append(actual)
    return tramos


def nombre_de_tramo(tramo: list[Entrada], es_el_mas_reciente: bool, orden: str) -> str:
    primera, ultima = tramo[0].identificador(), tramo[-1].identificador()
    if es_el_mas_reciente:
        # el más reciente se nombra por su primera entrada cronológica
        cronologica = tramo[-1] if orden == "reciente-primero" else tramo[0]
        return f"{cronologica.identificador()}_y_siguientes.md"
    if primera == ultima:
        return f"{primera}.md"
    return f"{primera}_a_{ultima}.md" if orden == "antiguo-primero" else f"{ultima}_a_{primera}.md"


def enlace_a(carpeta: Path, nombre: str) -> str:
    return quote((carpeta / nombre).as_posix())


def ajustar_enlaces_del_texto(texto: str, prefijo: str, anclas: dict[str, tuple[str, str]], este_tramo: str) -> str:
    """Enlaces del texto de una entrada, ya dentro de un tramo.

    Los relativos a otros archivos suman `prefijo` (`../` por cada nivel de la carpeta).
    Los que apuntan a un ancla del archivo original pasan a su tramo si ese tramo es otro.
    """
    def cambiar(m: re.Match[str]) -> str:
        objetivo = m.group(2)
        envuelto = objetivo.startswith("<") and objetivo.endswith(">")
        objetivo = objetivo[1:-1] if envuelto else objetivo

        def enlace(nuevo: str) -> str:
            return m.group(1) + (f"<{nuevo}>" if envuelto else nuevo) + m.group(3)

        if re.match(r"^[a-z][a-z0-9+.-]*:", objetivo, re.IGNORECASE) or objetivo.startswith("/"):
            return m.group(0)
        if objetivo.startswith("#"):
            destino = anclas.get(unquote(objetivo[1:]).lower())
            if destino is None:
                return m.group(0)
            tramo, ancla_nueva = destino
            return enlace(f"#{ancla_nueva}" if tramo == este_tramo else f"{tramo}#{ancla_nueva}")
        return enlace(prefijo + objetivo)

    en_bloque = False
    salida = []
    for linea in texto.split("\n"):
        if linea.lstrip().startswith(("```", "~~~")):
            en_bloque = not en_bloque
            salida.append(linea)
        else:
            salida.append(linea if en_bloque else ENLACE.sub(cambiar, linea))
    return "\n".join(salida)


def construir(preambulo: str, titulo_archivo: str, nombre_archivo: str, grupos: list[list[Entrada]], nombres: list[str], carpeta: Path,
              orden: str, salto: str) -> tuple[str, dict[str, str], dict[str, tuple[str, str]]]:
    """El texto del índice y el de cada tramo, ya con sus enlaces ajustados."""
    profundidad = len(carpeta.parts)
    prefijo = "../" * profundidad
    anclas: dict[str, tuple[str, str]] = {}
    for grupo, nombre in zip(grupos, nombres):
        vistas: dict[str, int] = {}
        numerar(ancla_de(f"{titulo_archivo} — {nombre[:-3].replace('_', ' ')}"), vistas)  # el título del tramo
        for entrada in grupo:
            entrada.anclas_nuevas = [numerar(ancla_de(t), vistas) for t in titulos_de(entrada.lineas)]
            for antes, despues in zip(entrada.anclas_orig, entrada.anclas_nuevas):
                anclas[antes.lower()] = (nombre, despues)
    texto_tramos: dict[str, str] = {}
    cuando = "La entrada más reciente va primero." if orden == "reciente-primero" else "La entrada más reciente va al final."
    for grupo, nombre in zip(grupos, nombres):
        cuerpo = (salto + salto).join(
            ajustar_enlaces_del_texto(e.texto("\n"), prefijo, anclas, nombre).replace("\n", salto) for e in grupo)
        texto_tramos[nombre] = (f"# {titulo_archivo} — {nombre[:-3].replace('_', ' ')}{salto}{salto}"
                                f"Tramo del registro [{titulo_archivo}]({prefijo}{quote(nombre_archivo)}). {cuando} "
                                f"El texto de las entradas está sin cambios.{salto}{salto}{cuerpo}{salto}")
    partes = [preambulo.rstrip() if preambulo.strip() else f"# {titulo_archivo}", "",
              "## Cómo se usa", "",
              "- Este archivo es el índice: una línea por entrada, agrupadas por tramo. El texto de cada entrada está en el tramo que se enlaza; no se lee entero, se busca su título aquí y se abre su tramo.",
              f"- {cuando} Una entrada nueva va en el tramo más reciente y su línea en este índice, en la misma pasada.",
              "- Cuando el tramo más reciente pase de unos 40 KB, la entrada siguiente abre un tramo nuevo con su primer identificador. Un tramo no se renombra, para no romper enlaces.",
              "- Lo escrito no se reescribe; una corrección se añade con su fecha.", ""]
    for grupo, nombre in zip(grupos, nombres):
        partes += [f"## [{nombre[:-3].replace('_', ' ')}]({enlace_a(carpeta, nombre)})", ""]
        partes += [f"- {e.titulo}" for e in grupo]
        partes.append("")
    return salto.join(partes).rstrip() + salto, texto_tramos, anclas


def verificar_lectura(grupos: list[list[Entrada]], nombres: list[str], destino: Path, prefijo: str,
                      anclas: dict[str, tuple[str, str]], salto: str) -> list[str]:
    """Relee del disco cada tramo y compara cada entrada con la original transformada."""
    problemas = []
    vistas = 0
    for grupo, nombre in zip(grupos, nombres):
        leido = (destino / nombre).read_bytes().decode("utf-8")
        for entrada in grupo:
            esperado = ajustar_enlaces_del_texto(entrada.texto("\n"), prefijo, anclas, nombre).replace("\n", salto)
            if leido.count(esperado) != 1:
                problemas.append(f"la entrada «{entrada.titulo}» no está una sola vez y completa en {nombre}")
            else:
                vistas += 1
    total = sum(len(g) for g in grupos)
    if vistas != total:
        problemas.append(f"se comprobaron {vistas} entradas de {total}")
    return problemas


def archivos_md(raiz: Path) -> list[Path]:
    resultado = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = [d for d in subcarpetas if d not in EXCLUIDAS]
        resultado += [Path(carpeta) / n for n in nombres if n.lower().endswith(".md")]
    return sorted(resultado)


def enlaces_entrantes(raiz: Path, original: Path, excluir: set[Path], anclas: dict[str, tuple[str, str]],
                      carpeta: Path) -> list[tuple[Path, str, str]]:
    """(archivo, enlace actual, enlace nuevo) de los enlaces con ancla que apuntan a una entrada del original."""
    encontrados = []
    # Se comparan rutas resueltas: una carpeta temporal de Windows puede llegar con su nombre corto (RUNNER~1) por un lado y largo por el otro.
    excluidos = {p.resolve() for p in excluir} | {original.resolve()}
    for archivo in archivos_md(raiz):
        if archivo.resolve() in excluidos:
            continue
        for linea in archivo.read_text(encoding="utf-8", errors="replace").split("\n"):
            for m in ENLACE.finditer(linea):
                objetivo = m.group(2)
                envuelto = objetivo.startswith("<") and objetivo.endswith(">")
                crudo = objetivo[1:-1] if envuelto else objetivo
                ruta, _, ancla = crudo.partition("#")
                if not ancla or re.match(r"^[a-z][a-z0-9+.-]*:", ruta, re.IGNORECASE) or not ruta:
                    continue
                if (archivo.parent / unquote(ruta)).resolve() != original.resolve():
                    continue
                destino = anclas.get(unquote(ancla).lower())
                if destino is None:
                    continue
                nuevo = os.path.relpath(original.parent / carpeta / destino[0], archivo.parent).replace(os.sep, "/")
                nuevo = f"{nuevo}#{destino[1]}" if envuelto else f"{quote(nuevo)}#{destino[1]}"
                encontrados.append((archivo, objetivo, f"<{nuevo}>" if envuelto else nuevo))
    return encontrados


def git_limpio(archivo: Path) -> bool | None:
    """True si Git no ve cambios en el archivo, False si los ve, None si no hay Git."""
    try:
        salida = subprocess.run(["git", "status", "--porcelain", "--", archivo.name], cwd=archivo.parent,
                                capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return not salida.strip()


def dividir(archivo: Path, orden: str, carpeta_nombre: str | None, nivel: int, tramo_kb: int, simular: bool,
            forzar: bool, ajustar: bool, raiz: Path | None = None, excluir: set[Path] | None = None) -> list[str]:
    if not archivo.is_file():
        raise ErrorDeUso(f"{archivo} no es un archivo")
    crudo = archivo.read_bytes()
    if crudo.startswith(b"\xef\xbb\xbf"):
        raise ErrorDeUso("el archivo tiene BOM; no se divide para no cambiar sus bytes")
    if len(crudo) < MINIMO_KB * 1024 and not forzar:
        raise ErrorDeUso(f"el archivo pesa {len(crudo) // 1024} KB, menos de {MINIMO_KB}; use --forzar para dividirlo igual")
    if not forzar and git_limpio(archivo) is False:
        raise ErrorDeUso("el archivo tiene cambios sin guardar en Git; guárdelos antes (o use --forzar)")
    texto = crudo.decode("utf-8")
    salto = "\r\n" if "\r\n" in texto else "\n"
    carpeta = Path(carpeta_nombre or f"{archivo.stem}_tramos")
    destino = archivo.parent / carpeta
    if destino.exists() and any(destino.iterdir()):
        raise ErrorDeUso(f"{destino} ya existe y no está vacía")
    preambulo, entradas = partir(texto, nivel, salto)
    grupos = agrupar(entradas, tramo_kb * 1024, salto)
    mas_reciente = len(grupos) - 1 if orden == "antiguo-primero" else 0
    nombres = [nombre_de_tramo(g, i == mas_reciente, orden) for i, g in enumerate(grupos)]
    if len(set(nombres)) != len(nombres):
        raise ErrorDeUso("dos tramos darían el mismo nombre; las entradas no tienen identificadores distintos")
    primera = next((l for l in preambulo.split(salto) if l.startswith("# ")), None)
    titulo = primera[2:].strip() if primera else archivo.stem
    indice, tramos, anclas = construir(preambulo, titulo, archivo.name, grupos, nombres, carpeta, orden, salto)
    informe = [f"{len(entradas)} entradas en {len(grupos)} tramos:"]
    for grupo, nombre in zip(grupos, nombres):
        informe.append(f"  {carpeta.as_posix()}/{nombre}: {len(grupo)} entradas, {len(tramos[nombre].encode('utf-8')) // 1024} KB")
    informe.append(f"  {archivo.name}: queda como índice de {len(indice.encode('utf-8')) // 1024} KB")
    entrantes = enlaces_entrantes(raiz or archivo.parent, archivo, excluir or set(), anclas, carpeta)
    if entrantes:
        informe.append(f"{len(entrantes)} enlaces con ancla de otros documentos apuntan a entradas de este archivo"
                       + (":" if ajustar or simular else "; use --ajustar-enlaces para reescribirlos:"))
        informe += [f"  {a.as_posix()}: {v} -> {n}" for a, v, n in entrantes]
    if simular:
        return ["Simulado, no se escribió nada."] + informe
    try:
        destino.mkdir(parents=True, exist_ok=True)
        for nombre, contenido in tramos.items():
            (destino / nombre).write_bytes(contenido.encode("utf-8"))
        problemas = verificar_lectura(grupos, nombres, destino, "../" * len(carpeta.parts), anclas, salto)
        if problemas:
            raise ErrorDeUso("la verificación falló y el original quedó intacto: " + "; ".join(problemas))
    except BaseException:
        for nombre in tramos:
            (destino / nombre).unlink(missing_ok=True)
        if destino.exists() and not any(destino.iterdir()):
            destino.rmdir()
        raise
    archivo.write_bytes(indice.encode("utf-8"))
    informe.append("Verificado: cada entrada está, una sola vez y con el mismo texto, en su tramo.")
    if ajustar and entrantes:
        por_archivo: dict[Path, list[tuple[str, str]]] = {}
        for a, viejo, nuevo in entrantes:
            por_archivo.setdefault(a, []).append((viejo, nuevo))
        for a, cambios in por_archivo.items():
            contenido = a.read_bytes().decode("utf-8")
            for viejo, nuevo in cambios:
                contenido = contenido.replace(f"]({viejo}", f"]({nuevo}")
            a.write_bytes(contenido.encode("utf-8"))
        informe.append(f"Enlaces reescritos en {len(por_archivo)} documentos.")
    return informe


def main(argumentos: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("archivo", type=Path)
    a.add_argument("--orden", required=True, choices=("reciente-primero", "antiguo-primero"))
    a.add_argument("--carpeta")
    a.add_argument("--nivel", type=int, default=2)
    a.add_argument("--tramo-kb", type=int, default=40)
    a.add_argument("--raiz", type=Path, help="raíz del proyecto donde buscar enlaces entrantes (por defecto, la carpeta del archivo)")
    a.add_argument("--excluir", action="append", default=[], type=Path, help="documento cuyos enlaces no se reescriben (repetible)")
    a.add_argument("--ajustar-enlaces", action="store_true")
    a.add_argument("--simular", action="store_true")
    a.add_argument("--forzar", action="store_true")
    args = a.parse_args(argumentos)
    try:
        informe = dividir(args.archivo.resolve(), args.orden, args.carpeta, args.nivel, args.tramo_kb, args.simular,
                          args.forzar, args.ajustar_enlaces, (args.raiz or args.archivo.parent).resolve(),
                          {p.resolve() for p in args.excluir})
    except ErrorDeUso as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print("\n".join(informe))
    return 0


if __name__ == "__main__":
    sys.exit(main())
