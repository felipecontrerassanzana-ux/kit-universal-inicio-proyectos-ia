# Borrador: modelos, consejero y subagentes en Claude Code

Investigación volátil del 2026-11-07, para [RK-145](ROADMAP_KIT.md) y [RK-138](ROADMAP_KIT.md). Pasa a `04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md` (o a una página nueva del adaptador) cuando esté confirmada con una prueba. Todo esto es propio de Claude Code: por DK-022 va en el adaptador, no en el núcleo.

## Fuentes leídas

| Página | Cómo se leyó | Tamaño |
|---|---|---|
| <https://code.claude.com/docs/en/model-config.md> | Entera, bajada con `curl` y leída de principio a fin | 131 669 bytes, 1111 líneas |
| <https://code.claude.com/docs/en/advisor.md> | Entera, igual | 17 891 bytes, 208 líneas |
| <https://code.claude.com/docs/en/sub-agents.md> | Entera, igual, en tres tramos | 116 728 bytes, 1476 líneas |
| <https://platform.claude.com/docs/en/about-claude/models/overview> | Entera, por un agente de lectura web (22 794 caracteres); no releída en línea | — |

Ninguna página trae fecha de actualización. La primera lectura de `model-config` se hizo con un agente que devolvió solo el 30 % textual y resumió el resto; se repitió entera (ver «Lección»).

Sin leer todavía, y necesarias antes de proponer: `prompt-caching.md` (costo de cambiar de modelo a mitad de sesión), `agent-teams.md` (equipo coordinado por un agente principal), `skills.md` (comandos con `context: fork`), `workflows.md`, la facturación del consejero en la API (`platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool`) y el blog «The advisor strategy».

## Modelos

| Modelo | Precio por millón (entrada / salida) | Latencia | Uso según la doc |
|---|---|---|---|
| Fable 5.1 | 10 / 50 USD | Más lenta | Razonamiento exigente y trabajo largo de agentes; problemas ambiguos (causa raíz, arquitectura) |
| Opus 5.5 | 4 / 20 USD | Media | «Empezar por aquí para la mayoría de las cargas» |
| Sonnet 5.5 | 2 / 10 USD | Rápida | «La mejor combinación de velocidad e inteligencia» |
| Haiku 5.5 | desde 0,10 / 0,50 USD | La más rápida | Clasificación, extracción y enrutamiento en volumen; cuesta más con prompts de más de 100K |

- Los cuatro: 1M de contexto, 128K de salida, corte de conocimiento junio de 2026, razonamiento que no se apaga.
- `default` es Opus 5.5 en Pro, Max, Ultra, Team, Enterprise y API. Fable no es predeterminado en ningún plan y puede cobrarse con créditos; en `-p` se cobra **sin preguntar**.
- Esfuerzo en Claude Code: Opus 5.5, Sonnet 5.5 y Haiku 5.5 parten en `medium` (la API usa `high` para Sonnet; son contextos distintos). Según Anthropic, Opus 5.5 en `medium` iguala o supera a Opus 5 en `high`. `max` puede pensar de más: probar antes. El esfuerzo se guarda por modelo; `s` lo aplica solo a la sesión.
- `opusplan`: Opus en modo plan, Sonnet al ejecutar.
- Modelos legacy (Opus 4.5 a 4.8, Opus 5, Sonnet 4.6 y 5, Haiku 4.5, Fable 5): sirven para fijar versión y son los **destinos del respaldo por seguridad**: lo que los clasificadores marcan en ciberseguridad pasa de Fable u Opus 5.5 a Opus 4.8, y de Sonnet 5.5 a Sonnet 5; biología pasa de Fable u Opus 5.5 a Opus 5 y en Sonnet 5.5 termina en rechazo. Puede dispararse desde la primera petición por el contenido de `CLAUDE.md` o de Git; `claude --safe-mode` sirve para comprobarlo. Afecta a proyectos de seguridad informática.
- Respaldo por falla: `--fallback-model sonnet,haiku` o `fallbackModel`, por turno, también en subagentes.
- `/model nombre` cambia también el predeterminado; `/model` y `s` solo la sesión (coincide con `MODELOS.md`).

## Consejero (advisor)

- Experimental, solo API de Anthropic, vale con suscripción. `/advisor opus`, `advisorModel` o `--advisor`. Lo apaga una variable que corte la descarga de opciones remotas, como `DISABLE_TELEMETRY`.
- El modelo principal lo consulta cuando decide: antes de elegir un enfoque, ante un error repetido y antes de dar algo por terminado. No hay ajuste para forzar o limitar; se pide en el mensaje.
- El consejero debe ser de nivel igual o superior: con Sonnet 5.5, Fable, Opus 5 o más nuevo, o Sonnet 5.5; con Opus 5.5, Fable u Opus; Haiku 5.5 acepta Opus.
- Costo: cuenta en el plan (Fable va a créditos donde corresponda). Cada consulta relee la transcripción entera **sin caché**: en una sesión de 160k, cada llamada son unos 160k a precio del consejero. Activarlo o apagarlo no rompe la caché del principal; cambiar de modelo sí.
- Uso posible en el kit, sin medir: comandos intermedios en Sonnet con Opus de consejero, para subir de nivel solo en las decisiones; la comprobación antes de decir «listo». No resuelve lecturas incompletas como la de C-10: eso lo cubre la cobertura por código.

## Subagentes

- Un subagente nuevo arranca con su propio contexto más toda la jerarquía de `CLAUDE.md` y `AGENTS.md` y el estado de Git (solo Explore y Plan se los saltan). Explica los ~44k de arranque medidos en RK-138. `omitClaudeMd: true` lo quita.
- Los resultados vuelven como notificación en un turno posterior: cada informe hace releer la conversación principal (lo medido en RK-138).
- **Fork:** hereda la conversación entera y comparte la caché de la principal; la doc dice que cuesta menos que un subagente nuevo cuando la tarea necesita el mismo contexto. Activo por defecto; `/subtask` lo lanza a mano. Un fork no lanza otros forks. No se sabe si los agentes de RK-138 fueron forks.
- Palancas por definición (`~/.claude/agents/` o `.claude/agents/`): `model`, `effort`, `tools` y `disallowedTools`, `maxTurns`, `autoCompactWindow`, `skills` (precarga comandos completos), `hooks`, `isolation: worktree` (worktree desde la rama principal, no copia completa: no reemplaza DK-037 sin probarlo), `memory` (choca con la regla de que el estado va en los archivos del proyecto) y `permissionMode`.
- Modelo del subagente, en orden: el que pasa Claude en la llamada, la definición, `CLAUDE_CODE_SUBAGENT_MODEL`, el principal. `..._FORCE=1` lo impone a todos. Redefinir `Explore` con `model: haiku` abarata la exploración.
- Límites: 20 simultáneos, 3 niveles de anidación. Transcripciones en `~/.claude/projects/{proyecto}/{sesión}/subagents/agent-*.jsonl`, borradas a los 30 días: comprobar si `consumo_por_proyecto.py` las suma.
- La doc recomienda la conversación principal con ida y vuelta o fases que comparten contexto, y subagentes cuando la salida es voluminosa y basta un resumen.

## Idea de Felipe (2026-11-07)

Trabajo en equipo, no trabajo independiente: un agente principal que reparte y encadena tareas transversales a los demás, que no tengan que analizar de nuevo qué hacer ni releer. Los forks evitan la relectura; falta ver si `agent-teams.md` (equipo que un agente principal lanza y supervisa) o los forks encadenados dan esa continuidad, y a qué costo. Se mide como en RK-138, en una tarea de muchos turnos encadenados.

## Lección

Una lectura delegada a un agente web volvió resumida en un 70 % y se usó para responder. La página completa se baja con `curl -sL https://code.claude.com/docs/en/<página>.md` (las páginas de la doc de Claude Code tienen versión Markdown) y se lee entera, por tramos si no cabe.
