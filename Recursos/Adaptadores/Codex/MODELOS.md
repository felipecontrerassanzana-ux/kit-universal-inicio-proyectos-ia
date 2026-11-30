# Modelos de ChatGPT Codex y los niveles del kit

Traduce los tres niveles del kit ([NIVELES_DE_MODELO.md](../NIVELES_DE_MODELO.md)) a los modelos que ofrece Codex. Es provisional: sale de la documentación oficial y de un solo uso real (C-46), y los modelos cambian con frecuencia. Para Claude Code, la traducción está en [MODELOS.md](../Claude_Code/MODELOS.md).

Documentación consultada el 2026-11-06: [modelos de Codex](https://learn.chatgpt.com/docs/models). La página no trae fecha de publicación y avisa que lo que se ve en el selector varía según el plan, el cliente y el despliegue.

## Qué modelo para cada nivel

| Nivel del kit | Modelo de Codex | Lo que dice la documentación |
|---|---|---|
| Más capaz | Astra (`gpt-6-astra`) | «Our most capable model for complex work across code, apps, and research» |
| Intermedio | 6.1 Sol (`gpt-6.1-sol`) | «Near-Astra performance for complex work at a lower cost than Astra»; contexto por defecto de 500.000 tokens |
| Rápido | 6.1 Terra (`gpt-6.1-terra`) o 6 Luna (`gpt-6-luna`) | Terra: «fast, efficient»; Luna: «most efficient model for focused, high-volume tasks» |

La documentación recomienda, en los planes Plus, Pro, Business, Enterprise y Edu, elegir Sol «cuando esté disponible», y en los planes Free y Go, Luna en la app de escritorio.

La asignación de niveles es una lectura del kit sobre esas descripciones, no una medición: ningún modelo de Codex pasó todavía una recepción o una adopción del kit. Hasta que eso se pruebe, un comando del nivel más capaz que se ejecute con Sol da su resultado como parcial si la lectura no se pudo completar, igual que en el modo reducido.

## Lo que no está confirmado

- Qué modelos aparecen en un plan normal de ChatGPT, sin clave de API. La documentación remite al Centro de ayuda y dice que «available options and defaults vary by plan, client, workspace settings, and rollout». Se confirma mirando el selector de la cuenta que se usa; está pendiente con la cuenta del caso C-46.
- Los nombres exactos. La página escribe `gpt-6.1-sol` en su tabla y `gpt-6-sol` en el aviso de retiro. Para escribir un nombre en la configuración, confirmarlo antes en la propia aplicación.
- Si Codex avisa del modelo en uso. No hay un modelo por defecto con nombre: «If you don't specify a model, [the app] uses a recommended model». La documentación leída el 2026-11-06 tampoco dice que el modelo reciba su propio nombre en la conversación ni da una forma de que un comando o la IA lo consulte: `/status` y `/model` muestran el modelo a la persona, pero no están descritos para que la IA los lea. En Claude Code sí se sabe, porque la aplicación lo informa en la sesión. Por eso, en Codex, un comando no puede saber cuál se está usando y pregunta a la persona (ver RK-130 en el roadmap).
- Los ganchos (hooks) sí reciben el modelo. Revisado el 2026-11-06 en la [página de hooks](https://learn.chatgpt.com/codex/hooks), leída entera, y en los esquemas del repositorio de Codex (`codex-rs/hooks/schema/generated`, leídos los de `SessionStart` y `UserPromptSubmit`): cada gancho de comando recibe por la entrada estándar un JSON con el campo `model`, descrito como «Codex-specific extension. Active model slug», y los esquemas lo marcan como obligatorio. Un gancho de `SessionStart` o de `UserPromptSubmit` puede devolver texto por la salida estándar, que Codex agrega como contexto para la IA (hasta unos 2.500 tokens por defecto). La documentación no trae un ejemplo con un valor de `model`, el gancho del kit se vio funcionar en el equipo de Felipe el 2026-11-06 (caso C-47) y la página dice que los ganchos que no son gestionados deben ser revisados y aprobados por la persona antes de correr (`/hooks` en la terminal; «Review hooks» o «Settings > Hooks» en la app). Los ganchos se declaran en `~/.codex/hooks.json` o en `config.toml`. La página no menciona la extensión de VS Code. Los nombres de variable de entorno no exponen el modelo (página de variables de entorno, leída entera). El kit trae ese gancho, [aviso_modelo.py](aviso_modelo.py), con su activación y lo que falta confirmar en el [README de este adaptador](README.md); con el gancho aprobado la IA sabe el modelo, y sin él los comandos preguntan. Los identificadores que se vieron en un equipo real (`~/.codex/config.toml` de Felipe, `model = "gpt-6.1-sol"`, y la caché de modelos de su cuenta, con `gpt-6-luna`, `gpt-5.6-terra` y `gpt-5.6-luna`) siguen el patrón «versión-familia», por eso el gancho traduce por la familia y no por el identificador completo.

## Cómo se cambia

- **App de escritorio:** el control de modelo y razonamiento bajo el cuadro de texto; «Advanced» deja elegir modelo, esfuerzo o velocidad.
- **Extensión de VS Code:** según la página, el selector de modelo bajo el cuadro de texto; no nombra VS Code expresamente.
- **Terminal:** `/model` dentro de la sesión, o `codex --model nombre` (`-m`) al abrirla.
- **Por defecto:** la clave `model` de `config.toml`, compartido por la app, la terminal y la extensión.

El esfuerzo de razonamiento tiene los pasos Light (en la terminal, Low), Medium, High, Extra High, Max y Ultra; 6 Luna llega hasta Max. Como dice NIVELES_DE_MODELO.md, subir el esfuerzo de un modelo intermedio no lo hace del nivel más capaz.

## Conversación nueva

Identifica el cliente antes de recomendar una acción. En la extensión de VS Code usa Ctrl+Shift+P → «Codex: New Chat in ChatGPT Sidebar» (`chatgpt.newChat`); Ctrl+N depende del contexto del editor. En la terminal, `/new` abre una conversación nueva y `/clear` además limpia la vista; `/compact` resume la conversación actual, sin crear una nueva. La aplicación de escritorio conserva su botón «New chat» y sus comandos según disponibilidad. No transferir instrucciones entre clientes. Consulta oficial del 2026-11-13: [extensión](https://learn.chatgpt.com/docs/ide/commands) y [terminal](https://learn.chatgpt.com/docs/developer-commands). La existencia documentada de una acción no acredita haberla observado en esta instalación.

**Por qué `/new` puede no aparecer en la app de escritorio.** La documentación lo lista con la reserva «when available» y avisa de que los comandos «vary based on your environment and access». En el código de la aplicación (versión 26.1103.3517.0; minificado, puede cambiar en otra versión) el comando está activo solo si se cumplen todas estas condiciones: la conversación actual es local y ya empezada (en una pantalla de chat nuevo, sin ningún mensaje enviado, no hay conversación de la cual abrir una nueva); la ejecución es en el equipo local (no en la nube ni en un servidor remoto); el chat no es uno «sin proyecto» (projectless); el proyecto no es un proyecto de ChatGPT (identificador que empieza con `g-p-`; Felipe tiene varios en `~/.codex/config.toml`); el hilo no es de los de modo Aeon; y la ventana no es la del atajo global, la de superposición ni la de dictado. Además el cuadro de texto debe estar vacío salvo la barra: se escribe `/` al principio. Si alguna falla, el menú no lo muestra. En ese caso, el botón «New chat» o `Ctrl+N` abren un chat nuevo.

## Política de esfuerzo del adaptador

Conservar Sol Medium como punto de partida. Proponer Sol High ante un fallo verificable de la tarea y Astra Light/Low para diseño complejo, con el responsable eligiendo el modelo. No escalar por rutina ni activar Ultra o subagentes para lecturas paralelizables. La disponibilidad depende del cliente; esta política no acredita equivalencia con modelos de otra plataforma ni una comparación controlada.
