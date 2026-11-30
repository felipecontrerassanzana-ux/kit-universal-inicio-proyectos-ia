"""La mudanza de una carpeta que agrupa proyectos copiando, verificando y recién después, aparte, borrando el original.

Lo usa `mover_carpeta.py` (modo «copiar», que es el predeterminado). Un renombrado no copia datos y no puede perder un byte,
pero tampoco prueba nada y no deja el original intacto mientras se comprueba. Aquí el original no se toca hasta que la copia
está probada idéntica, archivo por archivo, y todo queda registrado en una carpeta por mudanza.

Fases, en este orden; si una falla, lo que ya estaba queda como estaba:

  1. Espacio: comprueba que el disco tenga lugar para la copia.
  2. Manifiesto del origen: tipo, tamaño, fecha, atributos y SHA-256 de cada elemento. Si algo no se puede leer, se detiene.
  3. Copia de cada elemento (robocopy en Windows).
  4. Verificación: manifiesto de la copia, comparado con el del origen. Cualquier diferencia detiene todo y quita la copia.
  5. Reescritura de las rutas absolutas solo en la copia, con el hash de cada archivo antes y después.
  6. Segunda verificación: la copia solo difiere del origen en lo reescrito, y lo reescrito tiene el hash esperado.
  7. Las rutas de los proyectos vecinos (que no se copian) se reescriben en su sitio, con respaldo del original.
  8. El equipo: historial de Claude Code (se copia y se verifica), `ruta.txt`, registro de ubicaciones y comandos del kit.

Borrar el original es otra orden (`borrar_original`): vuelve a comprobar que el original no cambió desde la copia y que todo
está en la nueva ubicación, y recién entonces borra.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import time
from datetime import datetime
from pathlib import Path
from typing import Callable

import copia_verificada as cv
import mover_carpeta as mc
import mover_proyecto as mp
import restos_de_ruta as rr

RESERVA_BYTES = 200 * 1024 * 1024


def nuevo_id() -> str:
    return datetime.now().strftime("%Y%m%d-%H%M%S")


class Bitacora:
    """Lo que se informa, también escrito línea por línea con su hora en `informe.txt`, mientras ocurre."""

    def __init__(self, carpeta: Path) -> None:
        carpeta.mkdir(parents=True, exist_ok=True)
        self.carpeta = carpeta
        self.lineas: list[str] = []
        self.archivo = open(carpeta / "informe.txt", "a", encoding="utf-8", newline="\n", buffering=1)

    def __call__(self, texto: str) -> None:
        marca = datetime.now().strftime("%H:%M:%S")
        for linea in texto.split("\n"):
            self.archivo.write(f"[{marca}] {linea}\n")
            self.lineas.append(linea)

    def cerrar(self) -> None:
        self.archivo.close()


def guardar_json(ruta: Path, datos: object) -> None:
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def leer_manifiesto(ruta: Path) -> dict[str, dict]:
    resultado = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if linea.strip():
            entrada = json.loads(linea)
            resultado[entrada["ruta"]] = entrada
    return resultado


def gb(n: int) -> str:
    return f"{n / 1024 / 1024 / 1024:.2f} GB"


def pares_de(plan: mc.Plan, antes: Path, despues: Path) -> list[tuple[Path, Path]]:
    """(origen, destino) de cada elemento a copiar."""
    if plan.modo == "renombrar":
        return [(antes, despues)]
    return [(e, despues / e.name) for e in plan.movidos]


def diferencias_en_texto(diferencias: list[dict], limite: int = 15) -> list[str]:
    lineas = [f"  {d['ruta']}: {d['motivo']}" + (f" (origen {d.get('origen')}, copia {d.get('copia')})" if "origen" in d else "") for d in diferencias[:limite]]
    if len(diferencias) > limite:
        lineas.append(f"  (+{len(diferencias) - limite} más; están todas en el registro)")
    return lineas


def quitar_copias(pares: list[tuple[Path, Path]], anotar: Callable[[str], None]) -> None:
    """Quita lo que esta mudanza copió. Es seguro: antes de empezar se comprobó que ningún destino existía."""
    for _, destino in pares:
        if os.path.lexists(cv.larga(destino)):
            fallos: list[str] = []
            cv.borrar_arbol(destino, fallos)
            anotar(f"Copia quitada: {destino}" + (f" (con {len(fallos)} fallos al quitarla)" if fallos else ""))


def fallar(b: Bitacora, resultado: dict, estado: str, motivo: str, ruta_resultado: Path) -> tuple[list[str], int]:
    b(f"MUDANZA {estado}: {motivo}")
    b("El original no se tocó." if estado == "FALLIDA" else "Revisar el registro antes de seguir.")
    resultado.update({"estado": estado, "motivo": motivo, "fin": datetime.now().isoformat(timespec="seconds")})
    guardar_json(ruta_resultado, resultado)
    b(f"REGISTRO: {b.carpeta}")
    b.cerrar()
    return b.lineas, 1


def copiar_y_verificar(antes: str, despues: str, plan: mc.Plan, historicas: bool, reinstalar: bool, home: Path,
                       reinstalador: Callable[[str], list[str]], base_registro: Path, en_uso: list[str] | None = None) -> tuple[list[str], int]:
    carpeta = base_registro / nuevo_id()
    b = Bitacora(carpeta)
    try:
        if en_uso:
            b("En uso (no impide copiar, pero borrar el original después exigirá cerrarlas): " + ", ".join(en_uso))
        return _copiar_y_verificar(b, carpeta, antes, despues, plan, historicas, reinstalar, home, reinstalador)
    finally:
        b.cerrar()  # también si algo inesperado lanza un error: el registro queda cerrado y completo hasta ahí


def _copiar_y_verificar(b: Bitacora, carpeta: Path, antes: str, despues: str, plan: mc.Plan, historicas: bool, reinstalar: bool,
                        home: Path, reinstalador: Callable[[str], list[str]]) -> tuple[list[str], int]:
    inicio = time.monotonic()
    ruta_resultado = carpeta / "resultado.json"
    pares = pares_de(plan, Path(antes), Path(despues))
    (carpeta / "manifiestos").mkdir(exist_ok=True)
    resultado: dict = {"modo": "copiar", "antes": antes, "despues": despues, "inicio": datetime.now().isoformat(timespec="seconds"),
                       "estado": "EN_CURSO", "original_borrado": False,
                       "elementos": [{"origen": str(o), "destino": str(d), "prefijo": o.name} for o, d in pares], "claude": []}
    guardar_json(ruta_resultado, resultado)
    b(f"Mudanza copiando: {antes} -> {despues} ({len(pares)} elementos). Registro: {carpeta}")

    # 1. Espacio
    archivos, carpetas, total = cv.tamano_y_cuenta([o for o, _ in pares])
    libre = shutil.disk_usage(str(Path(despues) if Path(despues).exists() else Path(despues).parent)).free
    b(f"Fase 1, espacio: {archivos} archivos y {carpetas} carpetas, {gb(total)}; libre en el disco: {gb(libre)}.")
    if libre < total * 1.05 + RESERVA_BYTES:
        return fallar(b, resultado, "FALLIDA", f"no hay espacio para la copia (hacen falta {gb(int(total * 1.05) + RESERVA_BYTES)})", ruta_resultado)

    # 2. Manifiesto del origen
    b("Fase 2, manifiesto del origen (se lee y se calcula el SHA-256 de cada archivo)…")
    mo: dict[str, dict] = {}
    for n, (o, _) in enumerate(pares):
        mo.update(cv.manifiesto(o, o.name, carpeta / "manifiestos" / f"origen-{n:02d}-{o.name}.jsonl", b))
    ilegibles = [e for e in mo.values() if e["tipo"] == "ilegible"]
    b(f"  {len(mo)} elementos en el manifiesto del origen.")
    if ilegibles:
        return fallar(b, resultado, "FALLIDA", f"{len(ilegibles)} elementos del origen no se pudieron leer (por ejemplo {ilegibles[0]['ruta']}: {ilegibles[0]['error']})", ruta_resultado)

    # 3. Copia
    b("Fase 3, copia…")
    for o, d in pares:
        t = time.monotonic()
        try:
            como = cv.copiar_elemento(o, d, carpeta / f"robocopy-{o.name}.log")
        except cv.ErrorDeCopia as error:
            quitar_copias(pares, b)
            return fallar(b, resultado, "FALLIDA", str(error), ruta_resultado)
        b(f"  {o.name}: {como} ({time.monotonic() - t:.0f} s)")

    # 4. Verificación
    b("Fase 4, verificación de la copia contra el origen…")
    md: dict[str, dict] = {}
    for n, (o, d) in enumerate(pares):
        md.update(cv.manifiesto(d, o.name, carpeta / "manifiestos" / f"copia-{n:02d}-{o.name}.jsonl", b))
    diferencias = cv.comparar(mo, md)
    guardar_json(carpeta / "verificacion.json", {"elementos_origen": len(mo), "elementos_copia": len(md), "diferencias": diferencias})
    if diferencias:
        b(f"  {len(diferencias)} diferencias:")
        for linea in diferencias_en_texto(diferencias):
            b(linea)
        quitar_copias(pares, b)
        return fallar(b, resultado, "FALLIDA", "la copia no es idéntica al origen", ruta_resultado)
    b(f"  Idéntica: {len(md)} elementos, sin ninguna diferencia (tipo, tamaño, fecha, atributos y SHA-256).")

    # 5. Reescritura en la copia
    b("Fase 5, rutas absolutas escritas en los proyectos copiados…")
    reescritos: dict[str, str] = {}
    copiadas: list[tuple[Path, str]] = []  # las carpetas de proyecto de la copia, para el barrido final
    registro_reescrituras = open(carpeta / "reescrituras.jsonl", "w", encoding="utf-8", newline="\n")
    destinos = {o.name: d for o, d in pares}
    try:
        for nombre in plan.nombres_de_carpetas if plan.modo == "fusionar" else [Path(antes).name]:
            destino_dir = destinos.get(nombre)
            if destino_dir is None or not destino_dir.is_dir():
                continue
            if plan.modo == "renombrar":
                carpetas_a_revisar = [(h.name, h) for h in sorted(destino_dir.iterdir()) if h.is_dir() and h.name != ".git"]
                prefijo_de = lambda p: f"{Path(antes).name}/{p.relative_to(destino_dir).as_posix()}"  # noqa: E731
            else:
                carpetas_a_revisar = [(nombre, destino_dir)]
                prefijo_de = lambda p, _d=destino_dir, _n=nombre: f"{_n}/{p.relative_to(_d).as_posix()}"  # noqa: E731
            for proyecto, raiz in carpetas_a_revisar:
                copiadas.append((raiz, "despues"))
                p = mp.planear(raiz, antes, despues, historicas, plan.pares, "despues")
                for ruta, (nuevo, apariciones) in p.cambios.items():
                    datos = nuevo.encode("utf-8")
                    clave_manifiesto = prefijo_de(ruta)
                    sha_antes = mo.get(clave_manifiesto, {}).get("sha256")
                    try:
                        ruta.write_bytes(datos)
                    except OSError as error:
                        registro_reescrituras.close()
                        quitar_copias(pares, b)
                        return fallar(b, resultado, "FALLIDA", f"no se pudo reescribir {ruta}: {error}", ruta_resultado)
                    sha_despues = hashlib.sha256(datos).hexdigest()
                    reescritos[clave_manifiesto] = sha_despues
                    registro_reescrituras.write(json.dumps({"proyecto": proyecto, "ruta": clave_manifiesto, "apariciones": apariciones,
                                                            "sha256_antes": sha_antes, "sha256_despues": sha_despues}, ensure_ascii=False) + "\n")
                if p.cambios or p.historicas or p.ambiguas or p.no_reconocidas:
                    extra = []
                    if p.historicas:
                        extra.append(f"{sum(p.historicas.values())} en carpetas históricas sin tocar")
                    if p.ambiguas:
                        extra.append(f"{sum(p.ambiguas.values())} ambiguas, a revisar a mano")
                    if p.no_reconocidas:
                        extra.append(f"{sum(p.no_reconocidas.values())} en textos de extensión desconocida, a revisar a mano")
                    b(f"  {proyecto}: {sum(n for _, n in p.cambios.values())} apariciones en {len(p.cambios)} archivos" + (f" ({'; '.join(extra)})" if extra else ""))
    finally:
        registro_reescrituras.close()
    b(f"  {len(reescritos)} archivos reescritos en total.")

    # 6. Segunda verificación
    b("Fase 6, segunda verificación: la copia solo difiere del origen en lo reescrito…")
    md2: dict[str, dict] = {}
    for n, (o, d) in enumerate(pares):
        md2.update(cv.manifiesto(d, o.name, carpeta / "manifiestos" / f"copia-tras-reescribir-{n:02d}-{o.name}.jsonl", b))
    diferencias = cv.comparar(mo, md2, reescritos)
    guardar_json(carpeta / "verificacion-final.json", {"reescritos": len(reescritos), "diferencias": diferencias})
    if diferencias:
        b(f"  {len(diferencias)} diferencias:")
        for linea in diferencias_en_texto(diferencias):
            b(linea)
        quitar_copias(pares, b)
        return fallar(b, resultado, "FALLIDA", "tras reescribir, la copia difiere del origen en algo más que lo reescrito", ruta_resultado)
    b(f"  Correcto: solo difieren los {len(reescritos)} archivos reescritos, y cada uno tiene el contenido esperado.")

    # 7. Vecinos
    b("Fase 7, rutas escritas en los proyectos vecinos (no se copian; se reescriben en su sitio con respaldo del original)…")
    respaldo = carpeta / "vecinos-antes"
    registro_vecinos = open(carpeta / "reescrituras-vecinos.jsonl", "w", encoding="utf-8", newline="\n")
    try:
        for v in plan.vecinos:
            p = mp.planear(v, antes, despues, historicas, plan.pares, "fija")
            for ruta, (nuevo, apariciones) in p.cambios.items():
                original = ruta.read_bytes()
                destino_respaldo = respaldo / v.name / ruta.relative_to(v)
                destino_respaldo.parent.mkdir(parents=True, exist_ok=True)
                destino_respaldo.write_bytes(original)
                datos = nuevo.encode("utf-8")
                ruta.write_bytes(datos)
                registro_vecinos.write(json.dumps({"vecino": v.name, "ruta": str(ruta), "apariciones": apariciones,
                                                   "sha256_antes": hashlib.sha256(original).hexdigest(),
                                                   "sha256_despues": hashlib.sha256(datos).hexdigest()}, ensure_ascii=False) + "\n")
            if p.cambios:
                b(f"  {v.name}: {sum(n for _, n in p.cambios.values())} apariciones en {len(p.cambios)} archivos")
    finally:
        registro_vecinos.close()

    # 7b. Barrido final: nada puede quedar apuntando a la ruta antigua sin que esté resuelto o clasificado
    b("Fase 7b, barrido final de lo que aún apunta a la ruta antigua (todos los archivos, también los que Git ignora)…")
    restos = rr.buscar(copiadas + [(v, "fija") for v in plan.vecinos], plan.pares, historicas)
    guardar_json(carpeta / "restos.json", restos)
    for linea in rr.resumen(restos):
        b(f"  {linea}" if not linea.startswith("  ") else linea)
    sin_resolver = rr.bloqueantes(restos)

    # 8. El equipo
    b("Fase 8, el equipo (historial de Claude Code, ruta del kit, registro de ubicaciones y comandos)…")
    avisos = copiar_historial_de_claude(home, antes, despues, resultado, carpeta, b, plan.pares)
    equipo = carpeta / "equipo"
    equipo.mkdir(exist_ok=True)
    for nombre in ("ruta.txt", "proyectos.json", "carpeta_proyectos.txt"):
        origen = home / ".kit-universal" / nombre
        if origen.is_file():
            shutil.copy2(origen, equipo / f"{nombre}.antes")
    kit_informe, kit_nuevo = mc.actualizar_kit_universal(home, antes, despues, True, plan.pares, plan.parcial)
    for linea in kit_informe:
        b(f"  {linea}")
    if kit_nuevo and reinstalar:
        for linea in reinstalador(kit_nuevo):
            b(f"  {linea}")
    elif kit_nuevo:
        b(f"  Comandos del kit: no se reinstalaron (--no-reinstalar); se reinstalan con `instalar.py --kit {kit_nuevo}`.")
    for linea in mc.reescribir_accesos(home, antes, despues, True, plan.modo, equipo / "escritorio", plan.pares, plan.parcial):
        b(f"  {linea}")
    for linea in mc.reescribir_equipo_de_claude(home, antes, despues, True, equipo / "claude", plan.pares):
        b(f"  {linea}")
    for linea in mc.lo_que_solo_se_informa(home, antes, pares=plan.pares):
        b(linea)

    if sin_resolver:
        avisos.append(f"{len(sin_resolver)} referencias a la ruta antigua sin resolver (están en restos.json; corregirlas y comprobar con `restos_de_ruta.py`)")
    estado = "COMPLETA" if not avisos else "INCOMPLETA"
    resultado.update({"estado": estado, "fin": datetime.now().isoformat(timespec="seconds"), "segundos": round(time.monotonic() - inicio),
                      "archivos": archivos, "carpetas": carpetas, "bytes": total, "reescritos": len(reescritos), "avisos": avisos})
    guardar_json(ruta_resultado, resultado)
    if estado == "COMPLETA":
        b(f"MUDANZA COMPLETA Y VERIFICADA: {archivos} archivos y {carpetas} carpetas ({gb(total)}) copiados, comprobados uno por uno, "
          f"{len(reescritos)} reescritos, en {round(time.monotonic() - inicio)} s.")
        b(f"El original sigue en {antes}. Cuando lo hayas evaluado, bórralo con «Borrar el original»: antes vuelve a comprobar que no cambió.")
    else:
        b(f"MUDANZA INCOMPLETA: {len(avisos)} avisos: " + "; ".join(avisos))
    b(f"REGISTRO: {carpeta}")
    b.cerrar()
    return b.lineas, 0 if estado == "COMPLETA" else 1


def copiar_historial_de_claude(home: Path, antes: str, despues: str, resultado: dict, carpeta: Path, b: Bitacora,
                               pares: list[tuple[str, str]] | None = None) -> list[str]:
    """Copia (no renombra) el historial y la memoria de Claude Code de cada carpeta movida y los verifica. Devuelve los avisos."""
    proyectos = home / ".claude" / "projects"
    if not proyectos.is_dir():
        b("  Historial de Claude Code: no se encontró ~/.claude/projects/.")
        return []
    avisos = []
    copiadas = 0
    for origen, destino in mc.historiales_de_claude(proyectos, antes, despues, pares):
        nombre = origen.name
        if destino.exists():
            avisos.append(f"ya existía el destino del historial de Claude {destino.name}; no se copió {nombre}")
            continue
        try:
            cv.copiar_elemento(origen, destino)
        except cv.ErrorDeCopia as error:
            avisos.append(f"no se pudo copiar el historial de Claude {nombre}: {error}")
            continue
        mo = cv.manifiesto(origen, nombre, carpeta / "manifiestos" / f"claude-origen-{copiadas:02d}.jsonl")
        md = cv.manifiesto(destino, nombre, carpeta / "manifiestos" / f"claude-copia-{copiadas:02d}.jsonl")
        dif = cv.comparar(mo, md)
        if dif:
            avisos.append(f"el historial de Claude {nombre} no quedó idéntico ({len(dif)} diferencias, la primera: {dif[0]['ruta']} {dif[0]['motivo']}); se quitó la copia")
            cv.borrar_arbol(destino)
            continue
        copiadas += 1
        resultado["claude"].append({"origen": str(origen), "destino": str(destino)})
        b(f"  Historial y memoria de Claude Code: {nombre} copiada y verificada ({len(mo)} elementos).")
    if not copiadas and not avisos:
        b("  Historial de Claude Code: ninguna carpeta de `~/.claude/projects/` corresponde a la carpeta movida.")
    guardar_json(carpeta / "resultado.json", resultado)
    return avisos


def borrar_original(carpeta_registro: Path, aplicar: bool) -> tuple[list[str], int]:
    """Borra el original de una mudanza completa, después de comprobar que no cambió y que todo está en la nueva ubicación."""
    ruta_resultado = carpeta_registro / "resultado.json"
    if not ruta_resultado.is_file():
        raise mc.ErrorDeUso(f"{carpeta_registro} no es el registro de una mudanza (falta resultado.json)")
    resultado = json.loads(ruta_resultado.read_text(encoding="utf-8"))
    if resultado.get("modo") != "copiar" or resultado.get("estado") != "COMPLETA":
        raise mc.ErrorDeUso(f"solo se borra el original de una mudanza que terminó COMPLETA y copiando; esta está {resultado.get('estado')}")
    if resultado.get("original_borrado"):
        raise mc.ErrorDeUso("el original de esta mudanza ya se borró")
    b = Bitacora(carpeta_registro)
    try:
        return _borrar_original(b, carpeta_registro, resultado, ruta_resultado, aplicar)
    finally:
        b.cerrar()


def _borrar_original(b: Bitacora, carpeta_registro: Path, resultado: dict, ruta_resultado: Path, aplicar: bool) -> tuple[list[str], int]:
    b(("Borrado del original" if aplicar else "Comprobación previa al borrado del original") + f": {resultado['antes']}")
    problemas: list[str] = []
    total = 0
    for n, e in enumerate(resultado["elementos"]):
        origen, destino = Path(e["origen"]), Path(e["destino"])
        guardado = leer_manifiesto(carpeta_registro / "manifiestos" / f"origen-{n:02d}-{e['prefijo']}.jsonl")
        if not os.path.lexists(cv.larga(origen)):
            problemas.append(f"{origen} ya no existe")
            continue
        actual = cv.manifiesto(origen, e["prefijo"])
        dif = cv.comparar(guardado, actual)
        if dif:
            problemas.append(f"{origen} cambió desde la copia ({len(dif)} diferencias, la primera: {dif[0]['ruta']} {dif[0]['motivo']}); borrarlo perdería esos cambios")
            continue
        # La ruta de un elemento en el destino es destino/<resto>; en el renombrado de una carpeta, el nombre del elemento cambia.
        faltan = []
        for r in guardado:
            resto = r[len(e["prefijo"]):]
            if not os.path.lexists(cv.larga(str(destino) + resto.replace("/", os.sep))):
                faltan.append(r)
        if faltan:
            problemas.append(f"{len(faltan)} elementos de {origen} no están en la copia (el primero: {faltan[0]})")
            continue
        total += len(guardado)
        b(f"  {origen.name}: sin cambios desde la copia y todo está en {destino} ({len(guardado)} elementos).")
    # Borrar sí exige las carpetas libres, a diferencia de copiar: se comprueba antes de borrar nada, para no dejar el original a medias.
    if not problemas:
        en_uso = mc.en_uso([Path(e["origen"]) for e in resultado["elementos"]])
        if en_uso:
            problemas.append("estas carpetas están en uso (cerrar las ventanas de VS Code y de Claude Code, y los programas que las usen, y volver a intentarlo): " + ", ".join(en_uso))
    if problemas:
        for p in problemas:
            b(f"  NO SE BORRA: {p}")
        b("BORRADO_VERIFICADO: NO")
        b.cerrar()
        return b.lineas, 1
    b(f"BORRADO_VERIFICADO: SI ({total} elementos comprobados)")
    if not aplicar:
        b("No se borró nada: era una comprobación.")
        b.cerrar()
        return b.lineas, 0
    fallos: list[str] = []
    borrados = 0
    for e in resultado["elementos"]:
        t = time.monotonic()
        borrados += cv.borrar_arbol(Path(e["origen"]), fallos)
        b(f"  Borrado {e['origen']} ({time.monotonic() - t:.0f} s)")
    antes = Path(resultado["antes"])
    if os.path.lexists(cv.larga(antes)):
        with os.scandir(cv.larga(antes)) as it:
            vacia = not any(True for _ in it)
        if vacia:
            try:
                os.rmdir(cv.larga(antes))
                b(f"  Carpeta vacía quitada: {antes}")
            except OSError as error:
                b(f"  La carpeta vacía {antes} no se pudo quitar (algo la usa como carpeta de trabajo: {error}); quitarla a mano después.")
    resultado["original_borrado"] = not fallos
    resultado["borrado"] = {"fecha": datetime.now().isoformat(timespec="seconds"), "elementos": borrados, "fallos": fallos}
    guardar_json(ruta_resultado, resultado)
    if fallos:
        b(f"BORRADO INCOMPLETO: {len(fallos)} elementos no se pudieron borrar (¿en uso?). Los primeros: " + "; ".join(fallos[:3]))
        b.cerrar()
        return b.lineas, 1
    b(f"ORIGINAL BORRADO: {borrados} elementos. Lo copiado quedó en {resultado['despues']}.")
    b.cerrar()
    return b.lineas, 0
