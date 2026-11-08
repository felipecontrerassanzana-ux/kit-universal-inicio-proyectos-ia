# Borrador de las guías de inicio para ChatGPT Codex y OpenCode

> **Estado: abierto** · origen: RK-32 (DK-022) · cada guía pasa a `04_Recursos_Reutilizables/Adaptadores/` cuando su prueba guiada, al final de este archivo, se haga y se anote como caso; Codex se vio en parte en C-46, OpenCode no.

Borrador de trabajo de RK-32, decisión DK-022. Todo lo que sigue sale de la documentación oficial consultada el 2026-10-20. Nada se ha observado en uso. Cada guía pasa a `04_Recursos_Reutilizables/Adaptadores/` cuando su prueba guiada, al final de este archivo, se haya hecho y anotado como caso. Los pasos comunes a las tres aplicaciones ya están en el manual, sección «Antes de empezar».

En Windows, el paso «Instalar los comandos del kit» de cada guía se puede hacer con `Instalador del kit.cmd`, en la carpeta del kit (añadido el 2026-10-24). Para Codex y OpenCode sigue sin probarse en uso.

## Primeros pasos: Claude Code

Pasa al README del adaptador de Claude Code; esa aplicación ya se usa con el kit.

1. **Instalar.** En PowerShell: `irm https://claude.ai/install.ps1 | iex`, o `winget install Anthropic.ClaudeCode`. Con `winget` no se actualiza sola: `winget upgrade Anthropic.ClaudeCode`. Se recomienda Git para Windows. Hay también extensión para VS Code y aplicación de escritorio.
2. **Cuenta.** Un plan Pro, Max, Team o Enterprise, o una cuenta de Console. La primera vez pide iniciar sesión en el navegador.
3. **Abrir el proyecto.** En la terminal, entrar a la carpeta del proyecto y escribir `claude`; o abrirla en VS Code con la extensión.
4. **Instalar los comandos del kit.** `python instalar.py`, desde la carpeta `Adaptadores/Comandos_del_kit`.
5. **Iniciar.** `/kit-iniciar` seguido del propósito.

## Guía de inicio: ChatGPT Codex

La documentación de OpenAI lo llama Codex. Funciona en la aplicación de ChatGPT para escritorio, en la terminal y en una extensión del editor.

### Lo que necesitas

- Codex instalado en el equipo, con acceso a la carpeta del proyecto.
- Python 3.9 o posterior, para instalar los comandos del kit.
- Git, recomendado.

### Primeros pasos

1. **Instalar** la aplicación ChatGPT para escritorio, desde Microsoft Store o con `winget install --id 9PLM9XGG6VKS -s msstore`. En Windows trabaja por defecto con PowerShell; no hace falta WSL.
2. **Cuenta.** Iniciar sesión con la cuenta de ChatGPT. Según la página de precios de OpenAI, Codex está incluido en los planes Free, Go, Plus, Pro, Business, Edu y Enterprise, sin diferencias declaradas para Windows.
3. **Abrir el proyecto.** «Add new project» o Ctrl+O, elegir la carpeta del proyecto, luego Codex y «New chat». Una sola carpeta por proyecto: hay reportes de la comunidad, no oficiales, de errores en Windows al agregar una segunda.
4. **Instalar los comandos del kit.** `python instalar.py --aplicacion codex`, desde la carpeta `Adaptadores/Comandos_del_kit`.
5. **Iniciar.** `$kit-iniciar` seguido del propósito.

### Las reglas del proyecto

Codex lee `AGENTS.md` por su cuenta, desde la raíz del proyecto hasta la carpeta en que trabajas. No lee `CLAUDE.md`, y no hace falta.

Tus preferencias generales, las que valen para todos tus proyectos, van en `~/.codex/AGENTS.md`.

Codex carga como máximo 32 KiB de reglas en total, sumando las generales y las del proyecto; lo que pasa de ese límite queda fuera. El bloque de reglas completo del kit pesa unos 15 KB y la plantilla breve unos 7 KB. Si las reglas propias del proyecto son largas, conviene la plantilla breve.

### Los comandos del kit

Instálalos una vez, desde la carpeta `Adaptadores/Comandos_del_kit`:

```text
python instalar.py --aplicacion codex
```

Quedan en `~/.agents/skills/`. Se invocan escribiendo `$kit-retomar`, o con `/skills` para elegirlos de una lista. Cada uno lleva un archivo `agents/openai.yaml` que impide que Codex lo ejecute por su cuenta.

Por probar: si el texto que escribes a continuación, por ejemplo `$kit-retomar revisar el informe`, le llega como encargo.

### Permisos

En el modo habitual, Codex lee, edita y ejecuta comandos dentro de la carpeta del proyecto sin preguntar, y pide aprobación para salir de ella o usar la red.

La carpeta `.git` es siempre de solo lectura en ese modo. Por eso, cada commit, por ejemplo al cerrar la sesión, te pedirá aprobación.

Para trabajar sobre un sistema remoto, como un servidor o un sitio, el kit recomienda un modo que pida aprobación antes de cada acción. Codex no tiene un ajuste único para eso. Lo más cercano es marcar el proyecto como no confiable, con `trust_level = "untrusted"` en `~/.codex/config.toml`: así los comandos piden aprobación salvo los que permita una regla. Por probar.

Para solo conversar o planificar sin cambios, usa el modo de solo lectura con `/permissions`.

### Modelos

Por definir, con la documentación de modelos de Codex: qué modelo corresponde a cada nivel del kit (más capaz, intermedio y rápido) y cómo se cambia.

### Windows

Codex usa su protección nativa de Windows cuando trabaja en PowerShell. En WSL2 usa la de Linux y necesita `bubblewrap`.

## Guía de inicio: OpenCode

### Lo que necesitas

- OpenCode instalado en el equipo. Su documentación recomienda WSL, pero para el kit conviene la instalación nativa. Dentro de WSL la carpeta de usuario es otra, así que OpenCode no vería los comandos instalados ni tus preferencias, y la ruta del kit cambia a `/mnt/c/...`. Si usas WSL, instala los comandos desde WSL y con la ruta del kit tal como la ve WSL.
- Python 3.9 o posterior, para instalar los comandos.
- Git, recomendado.

### Primeros pasos

1. **Instalar.** Según su documentación, en Windows: `choco install opencode`, `scoop install opencode` o `npm install -g opencode-ai`. Por confirmar: el README de su repositorio da otro paquete de npm, `@opencode/cli`. Hay además una aplicación de escritorio, marcada como beta en ese README, con el instalador `opencode-desktop-win-x64.exe`; su documentación no la describe.
2. **Modelo.** OpenCode no trae cuenta propia: dentro de la aplicación, `/connect` y elegir un proveedor de modelos, con su clave y su facturación.
3. **Abrir el proyecto.** En la terminal, entrar a la carpeta del proyecto y escribir `opencode`.
4. **No usar `/init`.** Ese comando analiza la carpeta y genera su propio `AGENTS.md`, que competiría con el del kit.
5. **Instalar los comandos del kit.** `python instalar.py --aplicacion opencode`, desde la carpeta `Adaptadores/Comandos_del_kit`.
6. **Iniciar.** `/kit-iniciar` seguido del propósito.

Observado el 2026-10-24 en el equipo del responsable: la aplicación de escritorio, versión 2.1.3, se instala en `%LOCALAPPDATA%\Programs\@opencodedesktop\OpenCode.exe`, con su entrada de desinstalación de Windows, y trae adentro el motor de terminal (`resources\opencode-cli.exe`), pero no deja el comando `opencode` en el PATH. Su documentación no describe la aplicación. Por probar: que la aplicación lea los comandos del kit en `~/.agents/skills`, como el motor de terminal según su página de skills.

### Las reglas del proyecto

OpenCode lee `AGENTS.md` del proyecto. Si no existe, usa `CLAUDE.md`.

Tus preferencias generales van en `~/.config/opencode/AGENTS.md`. Si ese archivo no existe, usa `~/.claude/CLAUDE.md`: si ya tienes ahí tus preferencias de Claude Code, le llegan también.

### Los comandos del kit

Instálalos una vez, desde la carpeta `Adaptadores/Comandos_del_kit`:

```text
python instalar.py --aplicacion opencode
```

Quedan en `~/.agents/skills/`, la misma carpeta de Codex. Cada uno lleva el metadato que impide que OpenCode lo cargue por su cuenta. Se usan escribiendo `@` y el nombre, por ejemplo `@kit-retomar`: no aparecen en la lista de `/` (observado el 2026-10-25 en OpenCode 2.1.3, de acuerdo con su documentación, que no describe un metadato para ofrecerlos como comandos con barra).

Si también usas Claude Code en el mismo equipo, OpenCode ve los comandos dos veces, porque además lee `~/.claude/skills/`. En OpenCode 2, según su documentación, gana el registrado después, y `~/.agents/skills` queda por encima de `~/.claude/skills`: se usa la copia de OpenCode. En la versión 1 la documentación no dice cuál gana, y pide nombres únicos. Si aun así quieres que no lea las skills de Claude Code, la variable de entorno `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1` lo hace; por probar.

Por probar: si el texto que escribes después del comando le llega como encargo. Los comandos propios de OpenCode reciben ese texto con `$ARGUMENTS`; la documentación de skills no lo dice.

### Permisos

Por defecto OpenCode permite casi todo sin preguntar. Para que pida aprobación antes de cada acción, como recomienda el kit al trabajar sobre un sistema remoto, se configura en `opencode.json`:

```json
{
  "permission": { "*": "ask" }
}
```

### Modelos

OpenCode se conecta a modelos de varios proveedores. Por definir: cómo aplicar los niveles del kit y cómo se cambia de modelo.

## Prueba guiada, para cada aplicación

En una carpeta de prueba, nunca en un proyecto real:

1. Instalar los comandos con la opción de la aplicación y comprobar que aparecen: `$` o `/skills` en Codex; en OpenCode, al escribir `@`.
2. Escribir una pregunta cualquiera y comprobar que la IA no ejecuta un comando del kit por su cuenta.
3. Ejecutar el comando de iniciar con un propósito escrito a continuación y comprobar que lo toma, sin volver a preguntarlo.
4. Aprobar la propuesta y comprobar que crea `AGENTS.md`, la memoria y las decisiones.
5. Cerrar la sesión con el comando de cierre y comprobar la memoria, la bitácora y el commit. En Codex, el commit debe pedir aprobación.
6. Abrir una sesión nueva, retomar y comprobar que informa el estado desde los archivos.
7. Anotar el resultado como caso en `CASOS_DE_TRASPASO.md`, con lo que funcionó, lo que no y la versión de la aplicación.

## Fuentes consultadas el 2026-10-20

- [Codex: AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Codex: Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Codex: Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [Codex: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
- [OpenCode: Rules](https://opencode.ai/docs/rules/)
- [OpenCode: Skills](https://opencode.ai/docs/skills/)
- [OpenCode: Commands](https://opencode.ai/docs/commands/)
- [OpenCode: Permissions](https://opencode.ai/docs/permissions/)
- [OpenCode: Windows (WSL)](https://opencode.ai/docs/windows-wsl/)
- [OpenCode: Intro](https://opencode.ai/docs/)
- [OpenCode: README del repositorio](https://github.com/anomalyco/opencode)
- [Claude Code: Quickstart](https://code.claude.com/docs/en/quickstart)
- [ChatGPT desktop app](https://learn.chatgpt.com/docs/app)
- [ChatGPT desktop app en Windows](https://learn.chatgpt.com/docs/windows/windows-app)
- [Codex: precios y planes](https://learn.chatgpt.com/en-US/docs/pricing)
- Identificadores `Git.Git` y `Python.Python.3.13` comprobados con `winget show` en el equipo del responsable.
