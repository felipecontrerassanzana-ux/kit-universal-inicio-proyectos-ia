# Borrador: modelos, consejero y subagentes en Claude Code

> **Estado: aplicado** · origen: RK-145 y RK-138 · lo confirmado pasó a `Adaptadores/Claude_Code/MODELOS.md` (MK-217) y la medición se descartó (MK-220); siguen RK-148 y RK-149, que lo citan como consulta. Se lee como historia.

Investigación volátil del 2026-11-07, para [RK-145](../ROADMAP_KIT.md) y [RK-138](../ROADMAP_KIT.md). Pasa a `04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md` (o a una página nueva del adaptador) cuando esté confirmada con una prueba. Todo esto es propio de Claude Code: por DK-022 va en el adaptador, no en el núcleo.

**Actualización 2026-11-07 (MK-220):** la medición de forks y flujos de trabajo se descartó. En `claude -p` el tipo de agente `fork` no existe y `Workflow` no cargó en este equipo; un subagente nuevo sí deja su transcripción en `subagents/`. Quedan el consejero y el predeterminado en RK-148 y la duda del contabilizador en RK-149.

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

| <https://code.claude.com/docs/en/skills.md> | Entera, con `curl` (2026-11-07, sesión af), en tres tramos | 119 044 bytes, 1258 líneas |
| <https://code.claude.com/docs/en/workflows.md> | Entera, con `curl` (sesión af) | 43 672 bytes, 499 líneas |

Sin leer todavía: la facturación del consejero en la API (`platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool`) y el blog «The advisor strategy». Las dos que faltaban para proponer (`agent-teams.md` y la caché de Claude Code) se leyeron en la sesión aa; `skills.md` y `workflows.md`, en la af.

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

## Idea del responsable (2026-11-07)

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
- **Responde a la idea del responsable solo en parte:** un compañero NO hereda la conversación del líder; recibe el aviso de lanzamiento y carga `CLAUDE.md`, MCP y comandos como una sesión nueva. Es decir, relee el proyecto igual que un subagente nuevo. Lo que sí hace es hablar con los demás y tomar tareas de la lista, con dependencias que se desbloquean solas. La doc reconoce que cuestan «significativamente más» tokens y que para tareas secuenciales, ediciones del mismo archivo o muchas dependencias conviene una sesión o subagentes.
- Riesgo si se activan: mientras estén activos, un subagente que Claude nombra por su cuenta se lanza como compañero, sin pedir confirmación, y puede aparecer un equipo que nadie pidió.
- Usos que la doc recomienda para empezar: revisión de una solicitud, investigación de una librería, depuración con hipótesis en competencia. Sin escritura de código. Tamaño inicial de 3 a 5, tareas de 5 a 6 por compañero.
- Modelo del compañero: el del aviso, el de la definición del subagente, `CLAUDE_CODE_SUBAGENT_MODEL`, el del líder. Un compañero puede usar una definición de subagente (herramientas, modelo, cuerpo), pero no sus `skills`.
- El continuo sin releer, entonces, lo da el **fork** (hereda historial y comparte caché del padre), no el equipo. Un fork no lanza otros forks y trabaja en la misma conversación de origen.

## Propuesta para el kit (sesión aa; solo en el adaptador de Claude Code, DK-022; nada aplicado)

1. `MODELOS.md`: sumar una sección «Cuánto cuesta cambiar de modelo» con lo de arriba. Efecto práctico: elegir el modelo al abrir la sesión (que es lo que ya hace `/clear` por tarea) y no cambiarlo a mitad; esperar que pase el TTL antes de cambiar; no usar `opusplan` en una tarea larga salvo que se acepte un cambio por cada plan. Es documentación y se puede hacer ya.
2. Dejar los equipos de agentes **apagados**; no hay fallo observado que los pida y sus costos y su efecto sobre la delegación son altos. Si se quiere probarlos, que sea en una revisión o investigación sin escribir código (justo el caso de RK-140), con la medición de `consumo_por_proyecto.py`, y verificando antes que esa herramienta cuenta las sesiones de los compañeros.
3. Para el encadenado que pidió el responsable: probar **forks** en una tarea de muchos turnos (RK-138, segunda medición), comparándola con la misma tarea en línea. Es lo único documentado que evita la relectura. Medir con `/usage` (línea de caché) y con `consumo_por_proyecto.py`.
4. Consejero: probarlo en `/kit-cierre` y `/kit-retomar` (Sonnet con Opus de consejero) midiendo cuánto añade; cada consulta relee la transcripción sin caché, así que en sesiones largas puede salir caro. Sin aplicar hasta medir.
5. Fijar con el responsable el predeterminado (hoy Opus por `/model opus`; el kit recomienda Sonnet). Con suscripción, además, ver `idleCompaction` (puede compactar sola una conversación inactiva con TTL de una hora) y decidir si se apaga.

## Skills y flujos de trabajo (sesión af)

Lo que dicen `skills.md` y `workflows.md`, leídas enteras el 2026-11-07. Nada aplicado.

### Comandos (skills) y delegación

- `context: fork` en un comando **no es un fork de la conversación**: lanza un subagente nuevo que recibe el cuerpo del comando como prompt y **no ve la conversación**. La doc lo advierte expresamente: para heredar el historial hay que bifurcar la conversación, no usar `context: fork`. Carga `CLAUDE.md` salvo que `agent` sea `Explore` o `Plan`. Corre en segundo plano salvo `background: false` o `-p`, y con las herramientas reducidas de un subagente de fondo. Sirve para tareas con instrucciones propias y salida que basta resumida (por ejemplo `kit-informe` en su revisión), no para encadenar.
- `model` y `effort` en la cabecera de un comando valen **solo por el turno** y no se guardan; con `context: fork` fijan el modelo y el esfuerzo del subagente y no tocan la sesión. Si el valor está excluido por la organización, la sesión conserva el suyo. Confirma lo que `MODELOS.md` ya dice de la alternativa «que el comando declare su modelo»; el costo de caché de cambiar de modelo viene de la doc de caché, no de esta página.
- `effort` en un comando sí es una palanca sin costo de caché (cambiar el esfuerzo no la rompe, según la doc de caché): `${CLAUDE_EFFORT}` incluso permite que el cuerpo se adapte al nivel activo. No hay fallo observado que lo pida.
- Una vez invocado, el cuerpo del comando queda en la conversación y se relee en cada mensaje. Tras compactar, solo se conservan los primeros 5 000 tokens de cada comando (25 000 en total, empezando por el más reciente): lo importante va arriba. Concuerda con el ahorro de contexto del kit.
- `disable-model-invocation: true` quita la descripción del comando del contexto de Claude y evita que lo invoque solo; los diez comandos del kit ya llevan esa marca (comprobado con búsqueda en `skills/`). `/skill-doctor` (2.1.252 o más) mide el costo de contexto y el uso de cada comando.

### Flujos de trabajo dinámicos (`workflows.md`)

- Es la respuesta más directa a la idea del responsable (un principal que reparte y encadena sin que los demás relean): un script de JavaScript que Claude escribe y un motor ejecuta; **el plan, el bucle y los resultados intermedios viven en variables del script**, y al contexto de Claude vuelve solo la respuesta final. Con subagentes, equipos y comandos, en cambio, todo resultado entra a una ventana de contexto. Los agentes de un mismo flujo comparten el prefijo de caché (misma configuración); el motor retiene a los demás hasta que el primero empieza a responder (hasta 5 s) para que lean la caché del primero. Su caché dura 5 minutos por defecto, también con suscripción.
- Límites: 16 agentes a la vez por defecto, 1 000 por corrida, 4 096 elementos por `parallel()`/`pipeline()`. Sin entrada del usuario a mitad de corrida (para una aprobación intermedia, un flujo por etapa) y el script no toca archivos ni shell: lo hacen los agentes. Se puede pausar, relanzar y guardar como comando (`.claude/workflows/` o `~/.claude/workflows/`); un fallo a mitad repite todo lo posterior.
- Costo: «significativamente más» tokens que hacerlo en la conversación; aviso `Large workflow` desde 25 agentes o 1,5 M de tokens proyectados; tamaño guía `small` (<5 agentes), `medium` (<10, el predeterminado; `small` en Pro), `large`; `ultracode` los usa en cada tarea y gasta el plan más rápido. Hay que aprobarlos según el modo de permisos.
- Incluye `/deep-research`: busca desde varios ángulos, trae y contrasta fuentes, vota cada afirmación y devuelve un informe con citas sin las que no sobrevivieron. **Es el competidor directo de RK-140**: antes de escribir un método propio, probar `/deep-research` sobre el mismo tema de 4 o 5 subtemas y medirlo contra la investigación en línea. Lo que el kit añadiría no es la búsqueda sino lo que `/deep-research` no promete: archivos de salida en el proyecto (sobreviven a `/clear`), formato fijo de cita con ubicación exacta y verificación por código aparte de los agentes.
- Alcance: aplica a Claude Code (CLI, escritorio, VS Code y `-p`), en planes de pago; en Pro se enciende desde `/config`. Solo en el adaptador de Claude Code (DK-022).

### Qué cambia en la propuesta de cinco puntos

- Punto 3 (encadenado): hay tres candidatos documentados, no uno: fork (hereda el historial y la caché del principal), flujo de trabajo (el plan en un script, el contexto principal solo recibe el final) y conversación en línea. La segunda medición de RK-138 debe compararlos en una misma tarea encadenada. Los equipos de agentes siguen descartados.
- Punto 4 (consejero) y 5 (predeterminado): sin cambios.
- Medición propuesta: una tarea de 6 a 8 pasos encadenados con salida pequeña al final (por ejemplo, correr las suites de `alcance_del_flujo.py`, resumir fallos y buscar su causa en el repositorio), con el mismo contexto de partida limpio (`/clear` y `/kit-retomar`), tres variantes — en línea, con forks y con un flujo de trabajo — y la medición de `consumo_por_proyecto.py` más la línea `Prompt cache (main)` de `/usage`, antes de cada una. Antes de medir, comprobar que `consumo_por_proyecto.py` suma las transcripciones de `subagents/agent-*.jsonl` y las de un flujo. n=1 por variante: sirve para descartar, no para concluir.

## Prueba de RK-140 con y sin `/deep-research` (2026-11-07, C-54)

Medida con `consumo_por_proyecto.py`, n=1, un tema de cinco subtemas. Sin pedirlo, la sesión A lanzó 6 subagentes: 9 respuestas, 1,1 M de entrada procesada (597k de los subagentes), 18 de 19 citas verificadas por código. Con `/deep-research` (B, también 6 subagentes): 14 respuestas, 4,2 M (3,3 M de los subagentes), 81 de 122 verificadas; 3,8 veces el costo de A, con los cinco subtemas cubiertos frente a cuatro. Confirma lo de RK-138: los subagentes salen caros cuando la lectura se puede hacer en línea. Lo que `/deep-research` no trajo y sí sirvió fue el formato fijo de cita, el verificador por código y descargar la fuente a un archivo para citar desde él. Detalle y límites en C-54; la decisión de escribir el método y un skill delgado sigue en RK-140.

## Lección

Una lectura delegada a un agente web volvió resumida en un 70 % y se usó para responder. La página completa se baja con `curl -sL https://code.claude.com/docs/en/<página>.md` (las páginas de la doc de Claude Code tienen versión Markdown) y se lee entera, por tramos si no cabe.
