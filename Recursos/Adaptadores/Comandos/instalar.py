"""Instala los comandos del kit como skills personales de Claude Code, ChatGPT Codex u OpenCode.

Copia cada carpeta de skills/ a la carpeta de skills del usuario y sustituye
el marcador {{RUTA_DEL_KIT}} por la ubicación real de este kit. Solo reemplaza
skills que llevan la marca de este adaptador; cualquier otra se deja intacta.

Escribe en cada comando instalado la versión del kit de la que viene, para saber
cuáles quedaron atrás. Con --versiones las lista; con --retirar-obsoletos retira
los comandos instalados con la marca del kit que el kit ya no tiene.

Para Claude Code instala el texto en ~/.claude/skills/. ChatGPT Codex recibe su
perfil en ~/.agents/skills/, con agents/openai.yaml para impedir la invocación
implícita. OpenCode recibe el suyo en ~/.config/opencode/skills/, con su metadato
para que la persona lo invoque explícitamente mediante @nombre.

Deja además la ubicación de este kit en ~/.kit-universal/ruta.txt. Los proyectos no
llevan esa ruta en sus archivos de reglas, porque es de cada equipo y viajan por
GitHub: remiten a ese archivo. Con --destino no se escribe, salvo --archivo-ruta.

Requiere Python 3.9 o posterior; no usa dependencias externas.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

MARCA = "<!-- kit-universal:adaptador-claude-code -->"
MARCA_VERSION = "<!-- kit-universal:version "
VERSION_EN_README = re.compile(r"Versión metodológica: (\d+\.\d+\.\d+)")
MARCADOR_RUTA = "{{RUTA_DEL_KIT}}"
ARCHIVO_RUTA = Path.home() / ".kit-universal" / "ruta.txt"
AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI / "skills"
# instalar.py vive en <kit>/Recursos/Adaptadores/Comandos/
RAIZ_KIT = AQUI.parents[2]

APLICACIONES = {
    "claude-code": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".agents" / "skills",
    "opencode": Path.home() / ".config" / "opencode" / "skills",
}
OPENAI_YAML = "policy:\n  allow_implicit_invocation: false\n"
CAMPOS_SOLO_CLAUDE = ("disable-model-invocation:", "argument-hint:")
# Según la documentación de OpenCode 2, el único metadato que interpreta es opencode/autoinvoke. Los skills se cargan con @nombre; no hay
# un metadato que los ofrezca como comandos con barra.
METADATOS_OPENCODE = 'metadata:\n  opencode/autoinvoke: "false"\n'
# Frases donde Claude Code es el producto del que se habla y no la aplicación que ejecuta el comando: se conservan al neutralizar.
FRASES_CON_CLAUDE_CODE = ("se usa o se usará con Claude Code",)

# Texto propio de Claude Code y su versión neutral, en el orden en que se aplica.
LINEAS_NEUTRAS = {
    "4. Ofrece el bloqueo técnico de escritura": (
        "4. Si esta aplicación permite bloquear la escritura en la carpeta del proyecto, ofrécelo como protección "
        "adicional y hazlo en último lugar. Explica cómo se retira y que no impide escrituras hechas por scripts. "
        "Si no lo permite, dilo."),
    "4. Comprueba el bloqueo de escritura": (
        "4. Si el proyecto tiene un bloqueo de escritura de la aplicación, pide al usuario que lo retire a mano "
        "antes de seguir, y espera."),
}
REEMPLAZOS_NEUTROS = [
    ("el modo Manual de Claude Code", "un modo de permisos que pida aprobación antes de cada acción"),
    (" La duración no se anota: se calcula aparte con "
     "`{{RUTA_DEL_KIT}}/Recursos/Adaptadores/Claude/tiempo_por_proyecto.py`.",
     " La duración no se anota."),
    (" Mide la conversación con `python \"{{RUTA_DEL_KIT}}/Recursos/Adaptadores/Claude/consumo_por_proyecto.py\" --actual`, "
     "que lee los registros de la aplicación, y di en una línea su contexto actual y la entrada procesada de la sesión y, en otra, "
     "el total del proyecto (la línea «proyecto entero»: sesiones, entrada procesada y salida, sin las horas); "
     "si no hay Python o dice `SIN_DATOS`, omítelo.", ""),
    # La acción de conversación nueva depende del cliente; no se generaliza /new a la extensión de VS Code.
    ("`/clear`", "la acción de conversación nueva indicada en NIVELES_DE_MODELO.md para el cliente actual"),
    ("Claude Code", "esta aplicación"),
    ("`/kit-", "`kit-"),
    ("$ARGUMENTS", "el texto que el usuario escribió junto al comando"),
]
NIVEL = re.compile(r"^Nivel de modelo: ([^.]+)\..*$", re.MULTILINE)
NIVEL_NEUTRO = (
    "Nivel de modelo: NIVEL. Los niveles, por capacidad, y el modo reducido están en "
    "`" + MARCADOR_RUTA + "/Recursos/Adaptadores/NIVELES_DE_MODELO.md`. Si el modelo de esta sesión no "
    "corresponde a ese nivel, dilo en una línea antes de empezar, pregunta si cambias de modelo o sigues, y espera la "
    "respuesta; si sigues con un modelo rápido o de contexto chico, aplica el modo reducido de ese archivo. Si en el "
    "contexto hay una línea «AVISO DEL KIT: el modelo en uso en esta sesión es …», ese es el modelo de la sesión; si no la "
    "hay y aún no está identificado por la persona en esta sesión, pregunta cuál tiene elegido y no lo supongas. "
    "Conserva su decisión de seguir sin repetir la pregunta por cada comando. Identificar el modelo no determina "
    "su nivel: no lo clasifiques por su nombre, precio, etiqueta free ni proveedor. Usa la guía por capacidad y "
    "evidencia disponible; si el nivel no está comprobado, decláralo sin asignarle uno ni atribuirle los fallos. "
    "Si corresponde, no digas nada sobre el modelo.")


def skills_del_kit() -> list[Path]:
    return sorted(p for p in ORIGEN.iterdir() if (p / "SKILL.md").is_file())


def es_del_kit(archivo: Path) -> bool:
    return archivo.is_file() and MARCA in archivo.read_text(encoding="utf-8", errors="replace")


def version_del_kit(kit: Path) -> str:
    """Versión que declara el README del kit, o «desconocida» si no se puede leer."""
    try:
        encontrada = VERSION_EN_README.search((kit / "README.md").read_text(encoding="utf-8"))
    except OSError:
        return "desconocida"
    return encontrada.group(1) if encontrada else "desconocida"


def version_instalada(archivo: Path) -> str | None:
    """Versión escrita en un comando instalado; None si no la lleva (instalado con una versión anterior del instalador)."""
    texto = archivo.read_text(encoding="utf-8", errors="replace")
    encontrada = re.search(re.escape(MARCA_VERSION) + r"([^ >]+) -->", texto)
    return encontrada.group(1) if encontrada else None


def neutralizar(texto: str, aplicacion: str = "opencode") -> str:
    """Quita del texto de un comando lo que solo funciona en Claude Code."""
    inicio = texto.index("---\n") + 4
    fin = texto.index("\n---\n", inicio)
    cabecera = [l for l in texto[inicio:fin].split("\n") if not l.startswith(CAMPOS_SOLO_CLAUDE)]
    cuerpo = texto[fin + 5:]
    lineas = []
    for linea in cuerpo.split("\n"):
        for prefijo, nueva in LINEAS_NEUTRAS.items():
            if linea.startswith(prefijo):
                linea = nueva
        lineas.append(linea)
    cuerpo = "\n".join(lineas)
    nivel_neutro = NIVEL_NEUTRO
    if aplicacion == "codex":
        fin_identidad = nivel_neutro.index("Conserva su decisión de seguir")
        nivel_neutro = ("Nivel de modelo: NIVEL. Antes de comparar niveles o preguntar, identifica el modelo de esta "
                        + "ejecución. Si hay AVISO DEL KIT del modelo, úsalo. Si falta, ejecuta "
                        + '`python "' + MARCADOR_RUTA + '/Recursos/Herramientas/Sesion/sesion.py" modelo --aplicacion codex`. '
                        + "Con MODELO: DATOS usa el modelo, esfuerzo y nivel del turno identificado; no vuelvas a pedir "
                        + "declararlos. No uses config.toml, otro hilo ni un turno terminado. Solo si devuelve SIN_DATOS "
                        + "y la persona aún no identificó el modelo en esta sesión, pregunta cuál tiene elegido. "
                        + "Los niveles por capacidad y el modo reducido están en `" + MARCADOR_RUTA
                        + "/Recursos/Adaptadores/NIVELES_DE_MODELO.md`. Si el nivel comprobado difiere del requerido, "
                        + "pregunta si cambia o sigue; espera su decisión y aplica modo reducido si corresponde. "
                        + nivel_neutro[fin_identidad:])
    cuerpo = NIVEL.sub(lambda m: nivel_neutro.replace("NIVEL", m.group(1), 1), cuerpo)
    for i, frase in enumerate(FRASES_CON_CLAUDE_CODE):
        cuerpo = cuerpo.replace(frase, f"\x00{i}\x00")
    for antes, despues in REEMPLAZOS_NEUTROS:
        cuerpo = cuerpo.replace(antes, despues)
    for i, frase in enumerate(FRASES_CON_CLAUDE_CODE):
        cuerpo = cuerpo.replace(f"\x00{i}\x00", frase)
    cabecera_texto = "\n".join(cabecera).replace("Claude Code", "esta aplicación")
    metadatos = METADATOS_OPENCODE if aplicacion == "opencode" else ""
    return "---\n" + cabecera_texto + "\n" + metadatos + "---\n" + cuerpo


def contenido_para(carpeta: Path, aplicacion: str, ruta_kit: str, version: str) -> str:
    texto = (carpeta / "SKILL.md").read_text(encoding="utf-8")
    if aplicacion != "claude-code":
        texto = neutralizar(texto, aplicacion)
    perfil = (
        "Contexto de ejecución: identifica aplicación y cliente actuales por evidencia de esta sesión, sin deducirlos "
        "del modelo ni de la conducción histórica. Cambiar de aplicación sobre la misma carpeta conserva memoria, "
        "decisiones, alcance y pausa; no exige recepción por rutina. Para `sesion.py retomar`, `sesion.py cobertura`, `sesion.py preparar-cierre` y `sesion.py cierre`, "
        f"pasa `--aplicacion {aplicacion}`. Solo con Claude Code y un registro identificado de esta sesión pasa "
        "`--sesion RUTA`; nunca elijas el JSONL más reciente por carpeta. Si falta ese registro, declara la lectura "
        "a mano y omite las horas; el consumo requiere un registro identificado; no uses registros de otra sesión. Antes de recomendar conversación nueva "
        "o compactación, identifica el cliente y consulta NIVELES_DE_MODELO.md; cerrar el kit no ejecuta esa acción."
    )
    if aplicacion != "claude-code":
        perfil = perfil.replace("Solo con Claude Code y un registro identificado de esta sesión pasa ",
                                "Esta aplicación aún no tiene lector compatible: no pases ")
    if aplicacion == "codex":
        perfil = perfil.replace("Esta aplicación aún no tiene lector compatible: no pases ",
                                "La cobertura identifica el hilo por CODEX_THREAD_ID o CODEX_SESSION_ID y valida el proyecto; no pases ")
        perfil = perfil.replace("Si falta ese registro, declara la lectura a mano y omite las horas; el consumo requiere un registro identificado",
                                "Si devuelve SIN_REGISTRO, declara la lectura a mano; las horas no se calculan y el consumo tiene su lector propio")
        perfil += (
            " Para lecturas acreditables en functions.exec usa una llamada por ejecución: "
            "`text(await tools.exec_command(OBJETO_JSON));`, con objeto JSON literal estricto y resultado completo; "
            "no proyectes solo .output. Usa un archivo o rango literal por comando, sin variables ni secuencias. "
            "Las lecturas recortadas, fallidas o sin resultado terminado no cuentan; completa los rangos que indique cobertura. "
            " Antes de actuar, distingue consulta, propuesta y orden explícita: preguntar si se puede cerrar no "
            "autoriza ejecutar cierre. En retoma contrasta todos los pendientes de memoria y prioridad alta con "
            "la respuesta; en cierre concilia propuestas y decisiones con sus destinos y relee el estado final. "
            "Un resultado mecánico no acredita cumplimiento integral ni aceptación. Para consultar consumo sin "
            "cerrar usa `sesion.py consumo --aplicacion codex`; identifica el hilo con CODEX_THREAD_ID o "
            "CODEX_SESSION_ID de esta ejecución. No elijas el último registro por fecha. Antes de una tanda "
            "larga y al terminarla consulta esa orden y comunica sus avisos nuevos con fecha y reinicio; "
            "no garantiza avisos durante una llamada del modelo. Conserva Sol Medium; High solo ante un fallo "
            "verificable y Astra Light/Low para diseño complejo, conforme a las decisiones del proyecto. "
            "No cambies el modelo por tu cuenta."
        )
    if aplicacion == "claude-code":
        perfil += " Al recomendar un comando del kit, usa su sintaxis en esta aplicación, por ejemplo `/kit-retomar`."
    else:
        perfil += (
            " Al recomendar un comando del kit, usa la sintaxis del agente actual: en Codex CLI/VS Code "
            "`$kit-retomar` o el selector `/skills`; en OpenCode `@kit-retomar`. Aplica lo mismo a los demás "
            "comandos. Solo precisa el cliente cuando la acción indicada cambie entre clientes."
        )
    perfil += (
        " Pruebas solo locales en todos los proyectos: aplica la regla del componente 05 del kit. "
        "No crear, activar, lanzar ni reintentar pruebas en GitHub Actions u otro ejecutor remoto, "
        "tampoco con gh, API o disparadores automáticos. Antes de subir o integrar, comprobar que no "
        "se disparen pruebas; desactivar sus flujos dentro del permiso vigente y verificarlo, o detener "
        "la operación e informar si falta acceso o permiso. No exigir CI remoto para integrar con "
        "evidencia local. Solo una orden humana expresa posterior puede levantar esta restricción."
    )
    texto = texto.replace(MARCA, MARCA + "\n\n" + perfil, 1)
    texto = texto.replace(MARCA, MARCA + "\n" + MARCA_VERSION + version + " -->", 1)
    return texto.replace(MARCADOR_RUTA, ruta_kit)


def guardar_ruta(archivo: Path, kit: Path) -> None:
    """Deja en el equipo la ubicación del kit, que los proyectos consultan en vez de llevarla escrita."""
    archivo.parent.mkdir(parents=True, exist_ok=True)
    archivo.write_text(kit.as_posix() + "\n", encoding="utf-8", newline="\n")


def ruta_guardada(archivo: Path) -> str | None:
    try:
        return archivo.read_text(encoding="utf-8").strip() or None
    except OSError:
        return None


def instalar(destino: Path, kit: Path, aplicacion: str, simular: bool, archivo_ruta: Path | None = None) -> int:
    ruta_kit = kit.as_posix()
    version = version_del_kit(kit)
    conflictos = 0
    for carpeta in skills_del_kit():
        objetivo = destino / carpeta.name / "SKILL.md"
        if objetivo.exists() and not es_del_kit(objetivo):
            print(f"OMITIDO  {carpeta.name}: ya existe una skill con ese nombre que no es de este kit.")
            conflictos += 1
            continue
        contenido = contenido_para(carpeta, aplicacion, ruta_kit, version)
        accion = "actualizado" if objetivo.exists() else "instalado"
        if not simular:
            objetivo.parent.mkdir(parents=True, exist_ok=True)
            objetivo.write_text(contenido, encoding="utf-8", newline="\n")
            yaml = objetivo.parent / "agents" / "openai.yaml"
            if aplicacion == "codex":
                yaml.parent.mkdir(exist_ok=True)
                yaml.write_text(OPENAI_YAML, encoding="utf-8", newline="\n")
            elif yaml.is_file() and yaml.read_text(encoding="utf-8") == OPENAI_YAML:
                yaml.unlink()
                if not any(yaml.parent.iterdir()):
                    yaml.parent.rmdir()
        print(f"{'simulado' if simular else accion:<11}/{carpeta.name}  ->  {objetivo}")
    print(f"Aplicación: {aplicacion}. Kit referenciado: {ruta_kit} (versión {version})")
    if not simular:
        if archivo_ruta is not None:
            guardar_ruta(archivo_ruta, kit)
            print(f"Ubicación del kit para los proyectos: {archivo_ruta}")
        print("Si mueve el kit a otra carpeta, vuelva a ejecutar este instalador.")
    return 1 if conflictos else 0


def retirar(objetivo: Path) -> None:
    """Borra un comando instalado y, si quedan vacíos, los archivos y carpetas que el instalador le puso."""
    objetivo.unlink()
    yaml = objetivo.parent / "agents" / "openai.yaml"
    if yaml.is_file() and yaml.read_text(encoding="utf-8") == OPENAI_YAML:
        yaml.unlink()
        if not any(yaml.parent.iterdir()):
            yaml.parent.rmdir()
    if not any(objetivo.parent.iterdir()):
        objetivo.parent.rmdir()


def desinstalar(destino: Path, simular: bool) -> int:
    for carpeta in skills_del_kit():
        objetivo = destino / carpeta.name / "SKILL.md"
        if not objetivo.exists():
            continue
        if not es_del_kit(objetivo):
            print(f"OMITIDO  {carpeta.name}: no es de este kit.")
            continue
        if not simular:
            retirar(objetivo)
        print(f"{'simulado' if simular else 'retirado':<11}/{carpeta.name}")
    return 0


def retirar_obsoletos(destino: Path, simular: bool) -> int:
    """Retira los comandos con la marca del kit cuyo nombre ya no está en el kit."""
    vigentes = {p.name for p in skills_del_kit()}
    retirados = 0
    if destino.is_dir():
        for carpeta in sorted(p for p in destino.iterdir() if p.is_dir() and p.name not in vigentes):
            objetivo = carpeta / "SKILL.md"
            if not es_del_kit(objetivo):
                continue
            if not simular:
                retirar(objetivo)
            print(f"{'simulado' if simular else 'retirado':<11}/{carpeta.name}  (ya no está en el kit)")
            retirados += 1
    if not retirados:
        print("No hay comandos obsoletos.")
    return 0


def versiones(destino: Path, kit: Path, archivo_ruta: Path | None = None) -> int:
    """Lista la versión de cada comando instalado y avisa de los que quedaron atrás."""
    actual = version_del_kit(kit)
    atrasados = 0
    encontrados = 0
    for carpeta in skills_del_kit():
        objetivo = destino / carpeta.name / "SKILL.md"
        if not es_del_kit(objetivo):
            continue
        encontrados += 1
        instalada = version_instalada(objetivo) or "sin versión"
        atrasados += instalada != actual
        print(f"{carpeta.name:<14}{instalada}")
    print(f"Versión del kit: {actual}. Comandos instalados: {encontrados}.")
    if atrasados:
        print(f"{atrasados} no coinciden con el kit: vuelva a ejecutar el instalador.")
    if archivo_ruta is not None:
        guardada = ruta_guardada(archivo_ruta)
        if guardada is None:
            print(f"Falta la ubicación del kit para los proyectos ({archivo_ruta}): vuelva a ejecutar el instalador.")
        elif guardada != kit.as_posix():
            print(f"La ubicación guardada para los proyectos apunta a otra copia del kit ({guardada}): vuelva a ejecutar el instalador.")
    return 0


def modulos_requeridos(kit: Path) -> list[dict[str, str]]:
    """La lista única de módulos de Python que el kit necesita (Recursos/Herramientas/modulos_python.json); vacía si no se puede leer."""
    try:
        vieja = "04_Recursos_Reutilizables/Codigo/modulos_python.json"
        reglas = json.loads((AQUI / "rutas_compatibles.json").read_text(encoding="utf-8"))["movimientos"]
        regla = next(r for r in sorted(reglas, key=lambda r: len(r["origen"]), reverse=True) if vieja.startswith(r["origen"] + "/"))
        nueva = regla["destino"] + vieja[len(regla["origen"]):]
        candidatos = (kit / nueva, kit / vieja)
        ruta = next(p for p in candidatos if p.is_file())
        return list(json.loads(ruta.read_text(encoding="utf-8"))["modulos"])
    except (OSError, ValueError, KeyError, StopIteration):
        return []


def modulos_faltantes(kit: Path) -> list[dict[str, str]]:
    """Los módulos del kit que el Python que corre este instalador no importa. Solo busca el módulo; no lo carga."""
    return [m for m in modulos_requeridos(kit) if importlib.util.find_spec(m["modulo"]) is None]


def es_interactivo() -> bool:
    return sys.stdin is not None and sys.stdin.isatty()


def revisar_modulos(kit: Path, instalar_ahora: bool) -> int:
    """Los módulos de Python que el kit necesita (PyMuPDF y Pillow, DK-057) son parte del kit: este instalador los deja
    instalados. Si faltan, con --instalar-modulos los instala con pip; sin la bandera y con una persona delante, pregunta;
    sin nadie, avisa con la orden exacta. Nada se instala sin que la persona lo haya aceptado. No cambia el resultado de
    la instalación de los comandos, salvo que se pida instalarlos y pip falle."""
    faltan = modulos_faltantes(kit)
    if not faltan:
        return 0
    paquetes = [m["paquete"] for m in faltan]
    orden = [sys.executable, "-m", "pip", "install", *paquetes]
    if not instalar_ahora and es_interactivo():
        print("Faltan módulos de Python que el kit necesita:")
        for m in faltan:
            print(f"  {m['paquete']}: {m['para']}")
        instalar_ahora = input("¿Los instalo ahora con pip? [s/N] ").strip().lower() in ("s", "si", "sí", "y", "yes")
    if not instalar_ahora:
        print(f"AVISO: faltan módulos de Python que el kit necesita ({', '.join(paquetes)}): sin ellos /kit-informe no funciona. "
              f"Instálalos con: {' '.join(orden[1:])}  (o vuelve a ejecutar este instalador con --instalar-modulos)")
        return 0
    print(f"Instalando {', '.join(paquetes)} con pip. Puede tardar un minuto.")
    if subprocess.run(orden, check=False).returncode != 0 or modulos_faltantes(kit):
        print(f"ERROR: no se pudieron instalar {', '.join(paquetes)}; sin ellos /kit-informe no funciona. "
              f"Instálalos a mano: {' '.join(orden[1:])}", file=sys.stderr)
        return 1
    print(f"Correcto: {', '.join(paquetes)} instalados.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Instala los comandos del kit en Claude Code, ChatGPT Codex u OpenCode.")
    parser.add_argument("--aplicacion", choices=sorted(APLICACIONES), default="claude-code",
                        help="Aplicación de destino, con carpeta y perfil propios. Por defecto, claude-code.")
    parser.add_argument("--destino", default=None,
                        help="Carpeta de skills. Por defecto, la personal del usuario para la aplicación elegida.")
    parser.add_argument("--kit", default=str(RAIZ_KIT), help="Raíz del kit que los comandos deben referenciar.")
    parser.add_argument("--migrar-entorno", action="store_true", help="Repara referencias anteriores de esta copia en ganchos y lanzadores, con respaldo; nunca con --destino.")
    parser.add_argument("--archivo-ruta", default=None,
                        help="Archivo donde se guarda la ubicación del kit para los proyectos. Por defecto, "
                             "~/.kit-universal/ruta.txt; con --destino no se escribe a menos que se indique.")
    parser.add_argument("--simular", action="store_true", help="Muestra lo que haría sin escribir.")
    parser.add_argument("--desinstalar", action="store_true", help="Retira los comandos instalados por este kit.")
    parser.add_argument("--retirar-obsoletos", action="store_true",
                        help="Retira los comandos instalados con la marca del kit que el kit ya no tiene.")
    parser.add_argument("--versiones", action="store_true",
                        help="Lista la versión de cada comando instalado frente a la del kit.")
    parser.add_argument("--instalar-modulos", action="store_true",
                        help="Si este Python no tiene los módulos que el kit necesita (PyMuPDF y Pillow, para los informes), los instala con pip sin preguntar.")
    args = parser.parse_args(argv)

    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            # Con la salida redirigida, Windows usa la página de códigos local y daña los acentos. Se mira la
            # codificación real del flujo y no PYTHONIOENCODING: con -I, que usa el instalador, Python la ignora.
            if not flujo.isatty() and (flujo.encoding or "").lower().replace("-", "") != "utf8":
                flujo.reconfigure(encoding="utf-8", errors="backslashreplace")
            else:
                flujo.reconfigure(errors="backslashreplace")
    destino = Path(args.destino or APLICACIONES[args.aplicacion]).expanduser().resolve()
    archivo_ruta = Path(args.archivo_ruta).expanduser().resolve() if args.archivo_ruta else (ARCHIVO_RUTA if args.destino is None else None)
    if args.desinstalar:
        return desinstalar(destino, args.simular)
    if args.retirar_obsoletos:
        return retirar_obsoletos(destino, args.simular)
    kit = Path(args.kit).expanduser().resolve()
    if not any(p.is_file() for p in (kit / "Inicio/INICIADOR.md", kit / "00_INICIADOR_PARA_ORQUESTADOR.md")):
        print(f"Error: {kit} no parece la raíz del kit.", file=sys.stderr)
        return 2
    if args.versiones:
        return versiones(destino, kit, archivo_ruta)
    codigo = instalar(destino, kit, args.aplicacion, args.simular, archivo_ruta)
    if codigo == 0 and not args.simular:
        codigo = revisar_modulos(kit, args.instalar_modulos)
    if codigo == 0 and args.migrar_entorno and not args.simular:
        if args.destino:
            print("OMITIDO: --destino aísla la instalación; no se inspecciona el entorno personal.")
        else:
            spec = importlib.util.spec_from_file_location("entorno_compat", AQUI / "entorno_compat.py")
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            try:
                escritorio = modulo.escritorio_windows() if sys.platform == "win32" else Path.home() / "Desktop"
                resultado = modulo.reparar(kit, Path.home(), escritorio, aplicar=True)
            except (ValueError, OSError) as error:
                print(f"ENTORNO PENDIENTE: {error}"); return 1
            print(json.dumps(resultado, ensure_ascii=False, indent=2))
            if resultado["avisos"]:
                print("ENTORNO PENDIENTE: comandos instalados, referencias sin resolver; revise los avisos.")
                return 1
    return codigo


if __name__ == "__main__":
    sys.exit(main())
