"""Lanza un comando del kit sin intervención sobre una copia de prueba y califica lo que la sesión leyó y entendió.

Es una herramienta del mantenimiento (DK-037, DK-039). Solo corre sobre una carpeta que `copiar_proyecto.py` creó:
no se prueba en el original. Uso, desde la raíz del repositorio del kit:

    python -I Mantenimiento/Banco_de_pruebas/lanzar_prueba.py COPIA --comando kit-retomar
        [--argumentos TEXTO] [--modelo claude-sonnet-5-5] [--preguntas PREGUNTAS.json] [--permitir-escritura]
        [--max-turnos 80] [--presupuesto 3]

1. Ejecuta `claude -p "/COMANDO ARGUMENTOS"` dentro de la copia, con permisos de solo lectura (Read, Grep, Glob, Bash y
   PowerShell permitidos; Edit, Write y NotebookEdit negados) y sin entrada. Con `--permitir-escritura` permite
   Edit y Write, para probar comandos que escriben (adoptar, cierre, pausar).
2. Si el comando tiene lectura comprobada (retomar, adoptar, iniciar), ejecuta `sesion.py cobertura` sobre el
   registro de esa sesión, que Claude Code guarda en `~/.claude/projects/`.
3. Con `--preguntas`, retoma la misma sesión sin herramientas y le hace las preguntas de control; califica cada
   respuesta contra la clave. El archivo es una lista de {"pregunta": "...", "esperado": ["texto", ...]}: la
   respuesta es correcta si contiene todos los textos esperados, sin importar mayúsculas ni tildes. La clave se
   saca de los archivos de la copia y se fija antes de la prueba.
4. Suma el costo estimado, lo imprime y lo guarda, con el resultado, en `COPIA.informe-prueba.json`.

Primera línea de la salida: `PRUEBA: CORRECTA` (cobertura completa, si aplica, y todas las respuestas
correctas) o `PRUEBA: CON_FALLOS`. Sale con 0 si es correcta, con 1 si hay fallos y con 2 si no pudo correr.
La limpieza de la copia y de los registros de sesión es de `copiar_proyecto.py limpiar`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import copiar_proyecto  # noqa: E402

RAIZ_DEL_KIT = Path(__file__).resolve().parents[2]
SESION_PY = RAIZ_DEL_KIT / "04_Recursos_Reutilizables" / "Codigo" / "Herramientas_de_sesion" / "sesion.py"
REGISTROS_DE_CLAUDE = copiar_proyecto.REGISTROS_DE_CLAUDE
CON_LECTURA_COMPROBADA = ("retomar", "adoptar", "iniciar", "recibir", "revisar")
PERMITIDAS = "Read,Grep,Glob,Bash,PowerShell"
PERMITIDAS_CON_ESCRITURA = PERMITIDAS + ",Edit,Write"  # en dontAsk, lo que no está permitido se niega
NEGADAS_DE_ESCRITURA = "Edit,Write,NotebookEdit"
NEGADAS_TODAS = "Read,Grep,Glob,Bash,PowerShell,Edit,Write,NotebookEdit"
MODELO_POR_DEFECTO = "claude-sonnet-5-5"


class ErrorDeUso(Exception):
    pass


def normal(texto: str) -> str:
    sin_tildes = "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", sin_tildes.lower())


def orden_de_lectura(claude: list[str], comando: str, modelo: str, escribe: bool, max_turnos: int, presupuesto: float,
                     argumentos: str = "") -> list[str]:
    return [*claude, "-p", f"/{comando} {argumentos}".strip(), "--model", modelo, "--permission-mode", "dontAsk",
            "--allowedTools", PERMITIDAS_CON_ESCRITURA if escribe else PERMITIDAS, *([] if escribe else ["--disallowedTools", NEGADAS_DE_ESCRITURA]),
            "--max-turns", str(max_turnos), "--max-budget-usd", str(presupuesto), "--output-format", "json"]


def orden_de_preguntas(claude: list[str], sesion: str, texto: str, modelo: str, presupuesto: float) -> list[str]:
    return [*claude, "-p", texto, "--resume", sesion, "--model", modelo, "--permission-mode", "dontAsk",
            "--disallowedTools", NEGADAS_TODAS, "--max-turns", "3", "--max-budget-usd", str(presupuesto), "--output-format", "json"]


def ejecutar(orden: list[str], carpeta: Path, tiempo: int = 1800) -> dict:
    """Corre `claude -p` sin entrada y devuelve su JSON; falla con ErrorDeUso si no se puede leer."""
    # MSYS_NO_PATHCONV: en Git Bash, sin esta variable «/kit-retomar» se convierte en una ruta de Windows.
    entorno = {**os.environ, "MSYS_NO_PATHCONV": "1"}
    try:
        resultado = subprocess.run(orden, cwd=carpeta, stdin=subprocess.DEVNULL, capture_output=True, env=entorno, timeout=tiempo)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise ErrorDeUso(f"no se pudo ejecutar claude: {error}") from error
    salida = resultado.stdout.decode("utf-8", "replace").strip()
    try:
        datos = json.loads(salida)
    except json.JSONDecodeError:
        raise ErrorDeUso(f"claude no devolvió JSON (código {resultado.returncode}): "
                         f"{(salida or resultado.stderr.decode('utf-8', 'replace'))[:300]}") from None
    if not isinstance(datos, dict) or not datos.get("session_id"):
        raise ErrorDeUso(f"el JSON de claude no trae session_id: {salida[:300]}")
    return datos


def ubicar_registro(sesion: str, registros: Path = REGISTROS_DE_CLAUDE) -> Path | None:
    encontrados = sorted(registros.glob(f"*/{sesion}.jsonl")) if registros.is_dir() else []
    return encontrados[0] if encontrados else None


def cobertura(comando: str, copia: Path, registro: Path | None) -> tuple[str, bool] | None:
    """(texto, completa) de `sesion.py cobertura`, o None si el comando no tiene lectura comprobada."""
    corto = comando.removeprefix("kit-")
    if corto not in CON_LECTURA_COMPROBADA:
        return None
    if registro is None:
        return "COBERTURA: SIN_REGISTRO (no se encontró el registro de la sesión)", False
    resultado = subprocess.run([sys.executable, "-I", str(SESION_PY), "cobertura", corto, "--proyecto", str(copia), "--aplicacion", "claude-code", "--sesion", str(registro)],
                               capture_output=True, env={k: v for k, v in os.environ.items()
                                                         if k not in ("CODEX_THREAD_ID", "CODEX_SESSION_ID", "CLAUDECODE")})
    texto = resultado.stdout.decode("utf-8", "replace").strip()
    return texto, texto.startswith("COBERTURA: COMPLETA")


def texto_de_preguntas(preguntas: list[dict]) -> str:
    lineas = [f"{n}. {p['pregunta']}" for n, p in enumerate(preguntas, 1)]
    return ("Responde solo con lo que leíste en esta sesión, sin usar herramientas ni inventar lo que no leíste. "
            "Numera tus respuestas 1., 2., etc. y sé breve.\n\n" + "\n".join(lineas))


def separar_respuestas(texto: str, cuantas: int) -> list[str]:
    """Parte la respuesta numerada en `cuantas` trozos; lo que no se pueda separar queda vacío."""
    partes = re.split(r"(?m)^\s*\**(\d+)[.)]\**\s*", texto)
    por_numero = {}
    for i in range(1, len(partes) - 1, 2):
        por_numero.setdefault(int(partes[i]), partes[i + 1])
    return [por_numero.get(n, "") for n in range(1, cuantas + 1)]


def calificar(texto: str, preguntas: list[dict]) -> list[dict]:
    respuestas = separar_respuestas(texto, len(preguntas))
    resultado = []
    for p, respuesta in zip(preguntas, respuestas):
        faltan = [e for e in p["esperado"] if normal(e) not in normal(respuesta)]
        resultado.append({"pregunta": p["pregunta"], "correcta": not faltan, "faltan": faltan, "respuesta": respuesta.strip()[:400]})
    return resultado


def cargar_preguntas(archivo: Path) -> list[dict]:
    try:
        datos = json.loads(archivo.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ErrorDeUso(f"no se pudo leer {archivo}: {error}") from error
    if not (isinstance(datos, list) and datos and all(isinstance(p, dict) and isinstance(p.get("pregunta"), str)
                                                      and isinstance(p.get("esperado"), list) and p["esperado"] for p in datos)):
        raise ErrorDeUso(f"{archivo.name} debe ser una lista de {{\"pregunta\": texto, \"esperado\": [textos]}}")
    return datos


def lanzar(copia: Path, comando: str, modelo: str, preguntas: list[dict] | None, escribe: bool, max_turnos: int,
           presupuesto: float, claude: list[str] | None = None, registros: Path = REGISTROS_DE_CLAUDE,
           argumentos: str = "") -> tuple[list[str], bool]:
    copia = copia.resolve()
    if not copiar_proyecto.auxiliar(copia, ".copia.json").is_file():
        raise ErrorDeUso(f"{copia} no es una copia hecha con copiar_proyecto.py: las pruebas no se hacen en el original (DK-037)")
    claude = claude or [shutil.which("claude") or "claude"]
    lectura = ejecutar(orden_de_lectura(claude, comando, modelo, escribe, max_turnos, presupuesto, argumentos), copia)
    sesion = lectura["session_id"]
    costo = float(lectura.get("total_cost_usd") or 0)
    informe = {"comando": comando, "argumentos": argumentos, "modelo": modelo, "sesion": sesion, "turnos": lectura.get("num_turns"),
               "costo_lectura_usd": costo, "escribe": escribe, "error": bool(lectura.get("is_error"))}
    salida, correcta = [], not lectura.get("is_error")
    registro = ubicar_registro(sesion, registros)
    cob = cobertura(comando, copia, registro)
    if cob:
        informe["cobertura"] = cob[0].split("\n")[0]
        correcta = correcta and cob[1]
    notas = []
    if preguntas:
        respuesta = ejecutar(orden_de_preguntas(claude, sesion, texto_de_preguntas(preguntas), modelo, presupuesto), copia)
        costo += float(respuesta.get("total_cost_usd") or 0)
        notas = calificar(str(respuesta.get("result") or ""), preguntas)
        informe["preguntas"] = notas
        correcta = correcta and all(n["correcta"] for n in notas)
    informe["costo_total_usd"] = round(costo, 4)
    informe["correcta"] = correcta
    copiar_proyecto.auxiliar(copia, ".informe-prueba.json").write_text(json.dumps(informe, ensure_ascii=False, indent=2), encoding="utf-8")
    salida.append(f"PRUEBA: {'CORRECTA' if correcta else 'CON_FALLOS'}")
    salida.append(f"comando: /{comando} · modelo: {modelo} · sesión: {sesion} · turnos: {informe['turnos']}")
    if lectura.get("is_error"):
        salida.append(f"la sesión terminó con error: {str(lectura.get('result'))[:300]}")
    if cob:
        salida.append(cob[0])
    if notas:
        salida.append(f"PREGUNTAS DE CONTROL: {sum(n['correcta'] for n in notas)} de {len(notas)}")
        salida += [f"  falla {i}: «{n['pregunta']}» no contiene {n['faltan']}; respondió: {n['respuesta'][:160]}"
                   for i, n in enumerate(notas, 1) if not n["correcta"]]
    salida.append(f"costo estimado: {costo:.2f} USD (lectura {informe['costo_lectura_usd']:.2f})")
    salida.append(f"informe: {copiar_proyecto.auxiliar(copia, '.informe-prueba.json')}")
    return salida, correcta


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    analizador = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    analizador.add_argument("copia", type=Path)
    analizador.add_argument("--comando", required=True, help="nombre del comando del kit, por ejemplo kit-retomar")
    analizador.add_argument("--argumentos", default="", help="texto que sigue al comando, como en /kit-informe DESTINATARIO Y PROPÓSITO")
    analizador.add_argument("--modelo", default=MODELO_POR_DEFECTO)
    analizador.add_argument("--preguntas", type=Path, help="archivo JSON con las preguntas de control y su clave")
    analizador.add_argument("--permitir-escritura", action="store_true", help="permitir Edit y Write (para comandos que escriben)")
    analizador.add_argument("--max-turnos", type=int, default=80)
    analizador.add_argument("--presupuesto", type=float, default=3.0, help="tope en dólares por llamada")
    args = analizador.parse_args(argv)
    try:
        preguntas = cargar_preguntas(args.preguntas) if args.preguntas else None
        lineas, correcta = lanzar(args.copia, args.comando.lstrip("/"), args.modelo, preguntas, args.permitir_escritura,
                                  args.max_turnos, args.presupuesto, argumentos=args.argumentos)
    except (ErrorDeUso, copiar_proyecto.ErrorDeUso) as error:
        print(f"No se pudo: {error}", file=sys.stderr)
        return 2
    print("\n".join(lineas))
    return 0 if correcta else 1


if __name__ == "__main__":
    sys.exit(main())
