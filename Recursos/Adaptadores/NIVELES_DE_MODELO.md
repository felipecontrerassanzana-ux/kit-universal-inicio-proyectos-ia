# Niveles de modelo por capacidad y modo reducido

Este archivo define los tres niveles de modelo del kit por lo que el modelo debe ser capaz de hacer, no por su nombre, y dice cómo cambiar de modelo en cada aplicación. Lo leen los comandos del kit instalados en aplicaciones que no son Claude Code. La traducción a modelos concretos está en [MODELOS.md de Claude Code](Claude/MODELOS.md) y en [MODELOS.md de Codex](Codex/MODELOS.md); son los únicos lugares del kit con nombres de modelos. Para OpenCode no hay traducción: depende del proveedor que la persona conecte.

Qué nivel conviene a cada tarea está en el [componente 05](../../Inicio/05_AGENTS_PLANTILLA.md), sección «Nivel de modelo según la tarea».

## Niveles por capacidad

| Nivel | Qué debe poder hacer el modelo | Contexto mínimo útil |
|---|---|---|
| Más capaz | Leer un proyecto entero sin dejar archivos sin leer, contrastar documentos y detectar una contradicción real sin inventarla, decidir una estructura | Amplio: la sesión debe caber sin compactarse a mitad de una recepción o una adopción |
| Intermedio | Seguir un procedimiento escrito paso a paso, llamar a herramientas sin errores, redactar con un alcance claro | Medio: unas decenas de miles de tokens libres tras cargar las reglas y el comando |
| Rápido | Responder una consulta puntual leyendo pocos archivos | Corto |

`kit-transcribir` usa el nivel intermedio para seguir el procedimiento de la herramienta local.

Un modelo local o de ventana chica queda en el nivel rápido aunque sea bueno en conversación: lo que decide el nivel es si sostiene llamadas a herramientas confiables y si el comando cabe en su contexto. Las pruebas con modelos locales de 32K ya lo mostraron (DK-027).

El identificador del modelo, su proveedor, precio o una etiqueta como «free» no acreditan su nivel. En una aplicación sin traducción comprobada, distinguir el modelo identificado del nivel aún no comprobado: no asignar «rápido» por el nombre ni atribuirle un error por esa clasificación. Conservar la elección de seguir ya dada por la persona; aplicar el modo reducido cuando haya evidencia de un nivel rápido o contexto chico, no por una marca comercial.

## Cómo cambiar de modelo en cada aplicación

| Aplicación | Solo esta sesión | Por defecto |
|---|---|---|
| Claude Code | `/model` y, en el selector, la tecla `s` | `/model` con el nombre; ver [MODELOS.md](Claude/MODELOS.md) |
| OpenCode | `/models` elige el modelo; al abrir, `--model` o `-m` con la forma `proveedor/modelo` | Clave `model` de `opencode.json`, con la misma forma. Orden al arrancar: la opción `--model`, la clave `model`, el último modelo usado, el primero por prioridad interna |
| ChatGPT Codex | `/model` en la terminal, que también ajusta el esfuerzo de razonamiento; `codex --model nombre` al abrir; en la aplicación de escritorio, la extensión y la web, el control bajo el cuadro de texto (en la aplicación, «Advanced» deja elegir modelo, esfuerzo o velocidad). Qué modelo corresponde a cada nivel: [MODELOS.md de Codex](Codex/MODELOS.md) | Clave `model` en `config.toml` |

Documentación consultada el 2026-10-25: [modelos de OpenCode](https://opencode.ai/docs/models/), [configuración de OpenCode](https://opencode.ai/docs/config/) y [modelos de Codex](https://learn.chatgpt.com/docs/models). Vuelta a consultar la de Codex el 2026-11-06.

## Cómo abrir una conversación nueva en cada aplicación

| Aplicación | Comando |
|---|---|
| Claude Code | `/clear` |
| ChatGPT Codex, aplicación de escritorio | `/new` (el menú se abre con `/`); abre un chat nuevo y el anterior queda en la lista de conversaciones, de donde se vuelve a abrir (probado el 2026-11-06). En la documentación de la aplicación no figura `/clear`. `/new` aparece solo dentro de una conversación local ya empezada y fuera de un proyecto de ChatGPT o de un chat sin proyecto; si no aparece, el botón «New chat» o `Ctrl+N` (ver [MODELOS.md de Codex](Codex/MODELOS.md)) |
| ChatGPT Codex, extensión de VS Code | Ctrl+Shift+P → «Codex: New Chat in ChatGPT Sidebar» (`chatgpt.newChat`). El atajo Ctrl+N depende del foco/contexto y puede abrir un archivo. No enviar `/new` como mensaje suponiendo que es un comando de la extensión |
| ChatGPT Codex, terminal | `/new` (deja la pantalla) o `/clear` (también la limpia) |
| OpenCode, terminal | `/new`; según su documentación, `/clear` es un alias, pero aparece solo en algunas de sus páginas y conviene comprobarlo en la versión instalada. También `Ctrl+X` y luego `N` |

Documentación consultada el 2026-11-06: [comandos de Codex](https://developers.openai.com/codex/cli/slash-commands), [comandos de la aplicación](https://learn.chatgpt.com/codex/reference/slash-commands) y [la terminal de OpenCode](https://opencode.ai/v2/docs/cli/tui/). Los comandos instalados remiten a la acción del cliente actual. Consulta de Codex actualizada el 2026-11-13: [comandos de la extensión](https://learn.chatgpt.com/docs/ide/commands) y [comandos de terminal](https://learn.chatgpt.com/docs/developer-commands). Conversación nueva, compactación y borrado de historial son acciones distintas: `/compact` está documentado para la terminal; no recomendarlo en otro cliente sin comprobar su disponibilidad. El cierre del kit guarda continuidad, pero no abre ni compacta el chat.

Además del modelo, estas aplicaciones permiten subir o bajar el razonamiento: en OpenCode, las variantes del modelo (`variant_cycle` las recorre; sus nombres dependen del proveedor) y, en Codex, el esfuerzo de razonamiento de `/model`. Para un comando del nivel más capaz, subir el esfuerzo con un modelo intermedio no equivale a un modelo más capaz: el kit no lo trata como equivalente hasta probarlo.

Contexto. OpenCode compacta la sesión solo cuando se llena (clave `compaction.auto`, activa por defecto); los comandos largos pueden perder en esa compactación lo ya leído. La documentación consultada no publica el tamaño de contexto de cada modelo ni una clave para fijarlo: se consulta en la documentación del proveedor. Codex tampoco lo publica en la página de modelos.

## Modo reducido

Se aplica cuando el modelo de la sesión es del nivel rápido o tiene un contexto chico, y la persona decide seguir con el comando en vez de cambiar de modelo. Si no se sabe cuánto contexto tiene, se pregunta; no se supone.

- Leer los archivos de a uno y por secciones, anotando en el chat lo que se lleva leído, sin cargar el proyecto entero.
- Ejecutar los pasos ya autorizados de forma continua, con lecturas y operaciones acotadas y avances breves. No pedir «continuar o cancelar» después de cada paso. Detenerse ante una decisión o un permiso pendiente, falta de información imprescindible o un bloqueo real. Si la persona pide confirmar cada paso, respetar ese ritmo.
- No escribir en el proyecto hasta haber leído lo necesario para esa escritura. Si la sesión se acorta o se compacta, releer antes de escribir.
- No afirmar contradicciones ni estados sin citar el archivo y la línea. Lo que no se pudo leer se dice como «no leído».
- Si el comando exige el nivel más capaz (`kit-recibir`, `kit-adoptar`, `kit-revisar`, `kit-iniciar`, y `kit-redactar` y `kit-informe` en el esquema, el primer borrador y la revisión final), dar el resultado como parcial y recomendar repetirlo con un modelo de ese nivel.

El modo reducido no cambia lo que el comando debe producir ni los permisos de la aplicación; acota cada lectura y operación para que un modelo chico no pierda ni invente. El peso del modelo o que sea gratuito no bastan para asignarle un nivel: se evalúan las capacidades de la tabla y la evidencia de uso.
