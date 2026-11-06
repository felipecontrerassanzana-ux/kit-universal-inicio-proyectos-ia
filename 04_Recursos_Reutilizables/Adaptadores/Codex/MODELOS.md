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
- Si Codex avisa del modelo en uso. No hay un modelo por defecto con nombre: «If you don't specify a model, [the app] uses a recommended model». La documentación leída el 2026-11-06 tampoco dice que el modelo reciba su propio nombre en la conversación ni da una forma de que un comando o la IA lo consulte: `/status` y `/model` muestran el modelo a la persona, pero no están descritos para que la IA los lea. En Claude Code sí se sabe, porque la aplicación lo informa en la sesión. Por eso, en Codex, un comando no puede saber cuál se está usando y pregunta a la persona (ver la decisión pendiente en el roadmap). Sin revisar: la página de hooks de Codex, que podría exponer el modelo.

## Cómo se cambia

- **App de escritorio:** el control de modelo y razonamiento bajo el cuadro de texto; «Advanced» deja elegir modelo, esfuerzo o velocidad.
- **Extensión de VS Code:** según la página, el selector de modelo bajo el cuadro de texto; no nombra VS Code expresamente.
- **Terminal:** `/model` dentro de la sesión, o `codex --model nombre` (`-m`) al abrirla.
- **Por defecto:** la clave `model` de `config.toml`, compartido por la app, la terminal y la extensión.

El esfuerzo de razonamiento tiene los pasos Light (en la terminal, Low), Medium, High, Extra High, Max y Ultra; 6 Luna llega hasta Max. Como dice NIVELES_DE_MODELO.md, subir el esfuerzo de un modelo intermedio no lo hace del nivel más capaz.

## Conversación nueva

`/new` es un comando integrado de Codex (no lo genera el kit). Abre una conversación en blanco en el mismo espacio de trabajo, en la app, la extensión y la terminal. Probado por Felipe en la app el 2026-11-06: abre un chat nuevo y el anterior queda en la lista de conversaciones, de donde se puede volver a abrir; es el equivalente de `/clear` más `/resume` en Claude Code. `/clear` existe en la terminal, pero la documentación de la app de escritorio no lo lista. Atajo en la app de escritorio, según un resumen de la documentación y por confirmar en Windows: `Ctrl+N` o `Ctrl+Shift+O`.
