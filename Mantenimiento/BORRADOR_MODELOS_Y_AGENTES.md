# Borrador: modelos, consejero y subagentes en Claude Code

Investigación volátil del 2026-11-07, para [RK-145](ROADMAP_KIT.md) y [RK-138](ROADMAP_KIT.md). Pasa a `04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md` (o a una página nueva del adaptador) cuando esté confirmada con una prueba. Todo esto es propio de Claude Code: por DK-022 va en el adaptador, no en el núcleo.

## Fuentes leídas

| Página | Cómo se leyó | Tamaño |
|---|---|---|
| <https://code.claude.com/docs/en/model-config.md> | Entera, bajada con `curl` y leída de principio a fin | 131 669 bytes, 1111 líneas |
| <https://code.claude.com/docs/en/advisor.md> | Entera, igual | 17 891 bytes, 208 líneas |
| <https://code.claude.com/docs/en/sub-agents.md> | Entera, igual, en tres tramos | 116 728 bytes, 1476 líneas |
| <https://platform.claude.com/docs/en/about-claude/models/overview> | Entera, por un agente de lectura web (22 794 caracteres); no releída en línea | — |

| <https://code.claude.com/docs/en/agent-teams.md> | Entera, con `curl` (2026-11-07, sesión aa) | 43 995 bytes, 508 líneas |
| <https://code.claude.com/docs/en/prompt-caching.md> (la de Claude Code) | Entera, con `curl` (sesión aa) | 44 011 bytes, 382 líneas |
| <https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md> (la de la API) | Solo buscados los precios (escritura 1,25 veces la entrada con 5 minutos y 2 veces con 1 hora; lectura 0,1 veces); no leída entera: es el mecanismo de la API y la página de Claude Code ya trae lo que cambia en esta aplicación | 164 463 bytes, 3382 líneas |

Ninguna página trae fecha de actualización. La primera lectura de `model-config` se hizo con un agente que devolvió solo el 30 % textual y resumió el resto; se repitió entera (ver «Lección»).

Sin leer todavía: `skills.md` (comandos con `context: fork`), `workflows.md`, la facturación del consejero en la API (`platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool`) y el blog «The advisor strategy». Las dos que faltaban para proponer (`agent-teams.md` y la caché de Claude Code) se leyeron en la sesión aa.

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

## Caché (sesión aa)

- Cada modelo tiene su caché. `/model` a mitad de sesión relee todo el historial sin acierto de caché; Claude Code pide confirmar solo mientras la caché sigue tibia (un TTL desde la última petición) y cambia sin preguntar cuando ya expiró. `opusplan` hace de cada entrada y salida del modo plan un cambio de modelo. El respaldo automático por seguridad también lo es.
- El esfuerzo: en Opus 5.5, Sonnet 5.5, Haiku 5.5 y Fable 5.1 con clave de API o suscripción, cambiarlo **no** rompe la caché. Activar el modo rápido, conectar o quitar un servidor MCP sin búsqueda de herramientas, denegar una herramienta entera sin ella y `/compact` sí. El consejero, el modo de permisos, el estilo de salida, editar `CLAUDE.md` (no se aplica hasta `/clear`), `/recap`, `/rewind` y lanzar un subagente no.
- Un comando con `model` en su cabecera, distinto del de la sesión, cuenta como cambio de modelo ese turno y relee todo sin caché. Pesa contra la alternativa «que el comando declare su modelo» (`MODELOS.md`), que ya estaba sin aplicar por otras tres razones; `context: fork` en cambio fija el modelo del subagente y no toca la sesión (falta leer `skills.md`).
- TTL: con suscripción, dentro del uso del plan, la conversación principal tiene una hora; subagentes, equipos, forks y compactación, cinco minutos (`subagentPromptCacheTtl` lo sube a una hora, con escritura más cara). Con clave de API, cinco minutos para todo (`promptCacheTtl`). Un subagente que tarda más de cinco minutos entre turnos lee en frío.
- Alcance: la caché es por máquina y carpeta (el prompt lleva la ruta y la memoria automática); dos sesiones en el mismo directorio y en paralelo comparten prefijo. Un subagente nuevo no lee la caché del padre; un fork sí, porque hereda prompt, herramientas e historial.
- `/usage` trae desde la 2.1.251 la línea `Prompt cache (main)` con la tasa de acierto y la causa probable del último fallo; sirve para medir sin script nuevo.

## Equipos de agentes (sesión aa)

- Experimental, apagados por defecto (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). Una sesión líder, compañeros con su propio contexto, lista de tareas compartida y buzón de mensajes. No funcionan con `-p`. En Windows, el modo por defecto (dentro del proceso) sirve; los paneles divididos no están admitidos en la terminal de VS Code ni en Windows Terminal.
- **Responde a la idea de Felipe solo en parte:** un compañero NO hereda la conversación del líder; recibe el aviso de lanzamiento y carga `CLAUDE.md`, MCP y comandos como una sesión nueva. Es decir, relee el proyecto igual que un subagente nuevo. Lo que sí hace es hablar con los demás y tomar tareas de la lista, con dependencias que se desbloquean solas. La doc reconoce que cuestan «significativamente más» tokens y que para tareas secuenciales, ediciones del mismo archivo o muchas dependencias conviene una sesión o subagentes.
- Riesgo si se activan: mientras estén activos, un subagente que Claude nombra por su cuenta se lanza como compañero, sin pedir confirmación, y puede aparecer un equipo que nadie pidió.
- Usos que la doc recomienda para empezar: revisión de una solicitud, investigación de una librería, depuración con hipótesis en competencia. Sin escritura de código. Tamaño inicial de 3 a 5, tareas de 5 a 6 por compañero.
- Modelo del compañero: el del aviso, el de la definición del subagente, `CLAUDE_CODE_SUBAGENT_MODEL`, el del líder. Un compañero puede usar una definición de subagente (herramientas, modelo, cuerpo), pero no sus `skills`.
- El continuo sin releer, entonces, lo da el **fork** (hereda historial y comparte caché del padre), no el equipo. Un fork no lanza otros forks y trabaja en la misma conversación de origen.

## Propuesta para el kit (sesión aa; solo en el adaptador de Claude Code, DK-022; nada aplicado)

1. `MODELOS.md`: sumar una sección «Cuánto cuesta cambiar de modelo» con lo de arriba. Efecto práctico: elegir el modelo al abrir la sesión (que es lo que ya hace `/clear` por tarea) y no cambiarlo a mitad; esperar que pase el TTL antes de cambiar; no usar `opusplan` en una tarea larga salvo que se acepte un cambio por cada plan. Es documentación y se puede hacer ya.
2. Dejar los equipos de agentes **apagados**; no hay fallo observado que los pida y sus costos y su efecto sobre la delegación son altos. Si se quiere probarlos, que sea en una revisión o investigación sin escribir código (justo el caso de RK-140), con la medición de `consumo_por_proyecto.py`, y verificando antes que esa herramienta cuenta las sesiones de los compañeros.
3. Para el encadenado que pidió Felipe: probar **forks** en una tarea de muchos turnos (RK-138, segunda medición), comparándola con la misma tarea en línea. Es lo único documentado que evita la relectura. Medir con `/usage` (línea de caché) y con `consumo_por_proyecto.py`.
4. Consejero: probarlo en `/kit-cierre` y `/kit-retomar` (Sonnet con Opus de consejero) midiendo cuánto añade; cada consulta relee la transcripción sin caché, así que en sesiones largas puede salir caro. Sin aplicar hasta medir.
5. Fijar con Felipe el predeterminado (hoy Opus por `/model opus`; el kit recomienda Sonnet). Con suscripción, además, ver `idleCompaction` (puede compactar sola una conversación inactiva con TTL de una hora) y decidir si se apaga.

## Lección

Una lectura delegada a un agente web volvió resumida en un 70 % y se usó para responder. La página completa se baja con `curl -sL https://code.claude.com/docs/en/<página>.md` (las páginas de la doc de Claude Code tienen versión Markdown) y se lee entera, por tramos si no cabe.
