# Niveles de modelo en Claude Code

Este archivo traduce los tres niveles de modelo del kit a los modelos de Claude Code y explica cómo cambiar de uno a otro. Es el único lugar del kit con nombres de modelos: cuando cambien, se actualiza solo esta página. Qué nivel conviene a cada tarea, y por qué, está en el [componente 05](../../../01_Inicio_Universal/05_AGENTS_PLANTILLA.md), sección «Nivel de modelo según la tarea».

Consulta de la documentación oficial (tabla y cambio de modelo): [configuración de modelos](https://code.claude.com/docs/en/model-config) y [skills](https://code.claude.com/docs/en/skills), 2026-10-14. Los nombres corresponden a una cuenta de Anthropic; con otro proveedor los alias pueden apuntar a otros modelos.

## Tabla de niveles

| Nivel del kit | Alias en Claude Code | Modelo al 2026-10-14 | Comandos del kit que lo usan |
|---|---|---|---|
| Más capaz | `opus` | Opus 5.5 | `/kit-iniciar`, `/kit-recibir`, `/kit-adoptar`, `/kit-revisar`, `/kit-redactar`, `/kit-informe` y `/kit-reorganizar` en su esquema o primer borrador y su revisión final |
| Intermedio | `sonnet` | Sonnet 5.5 | `/kit-retomar`, `/kit-pausar`, `/kit-reactivar`, `/kit-cierre`, `/kit-transcribir` y `/kit-reorganizar` al aplicar una tabla ya aprobada |
| Rápido | `haiku` | Haiku 5.5 | Ninguno; consultas y preguntas puntuales |

Un modelo cuenta como del nivel si es el de la tabla o uno de su misma familia: Opus para el más capaz, Sonnet para el intermedio, Haiku para el rápido.

`/kit-cierre` figura en el nivel intermedio y no en el rápido por decisión del responsable: cerrar una sesión escribe el corte de la memoria, y de él depende la continuidad.

Fable, que la documentación presenta como el modelo más capaz de Claude Code, queda fuera de la tabla a propósito. No es el predeterminado de ninguna cuenta, puede cobrarse con créditos de uso aparte del plan, y ninguna tarea del kit observada hasta ahora lo ha necesitado. Si una sesión ya corre con Fable, cuenta como nivel más capaz: los comandos que piden ese nivel no preguntan por cambiar de modelo, y los del nivel intermedio sí, porque Fable es de otro nivel. La primera comparación con Opus, en la misma tarea y con el mismo comando (caso C-65 del mantenimiento), dio una propuesta más fundada y menos tokens, con una sola muestra y sin precio conocido.

`/kit-recibir` figura en el nivel más capaz por una prueba. Una recepción con Sonnet sobre un proyecto ya recibido con Opus siguió el procedimiento y respetó los permisos, pero leyó 24 de 28 archivos y afirmó una contradicción falsa: corrigió un dato que estaba bien. En una recepción, que es donde se establece qué es cierto antes de tomar un proyecto, ese error se hereda. Costó 0,40 dólares de precio de lista y 56 segundos. El detalle está en el caso C-10 del mantenimiento del kit.

## Cómo cambiar de modelo

| Para | Cómo |
|---|---|
| Cambiar solo en esta sesión | Escribir `/model`, sin nada más, y en el selector pulsar `s` sobre el modelo |
| Abrir una sesión nueva con un modelo | Desde la terminal, `claude --model sonnet`. Vale solo para esa sesión |
| Cambiar el predeterminado de todas las sesiones nuevas | Escribir `/model sonnet`, o pulsar `Enter` en el selector. Queda guardado en el campo `model` de la configuración del usuario |

Los comandos del kit, cuando proponen cambiar de nivel, indican este atajo: `/model` y luego `s`.

Cuidado con la tercera fila: `/model opus` seguido de un nombre no cambia solo la sesión, sino también el predeterminado. Si el predeterminado guardado es el modelo más capaz, toda sesión nueva empieza con él, aunque sea para cerrar o consultar. Conviene dejar como predeterminado el intermedio y subir al más capaz solo para los comandos que lo piden.

En la extensión de VS Code el selector puede verse distinto; esta página no lo comprobó allí.

## Cuánto cuesta cambiar de modelo

Consulta de la documentación oficial ([caché de Claude Code](https://code.claude.com/docs/en/prompt-caching) y [equipos de agentes](https://code.claude.com/docs/en/agent-teams)), 2026-11-07.

Cada modelo tiene su propia caché. Al cambiar con `/model`, la petición siguiente relee toda la conversación sin acierto de caché, aunque el contenido sea idéntico: un turno más lento y más caro, una sola vez. Claude Code pide confirmar el cambio mientras la caché sigue tibia (un TTL desde la última petición) y cambia sin preguntar cuando ya expiró.

| Acción | ¿Rompe la caché? |
|---|---|
| Cambiar de modelo con `/model` | Sí |
| `opusplan`: entrar o salir del modo plan | Sí, cada vez es un cambio de modelo |
| Un comando cuya cabecera nombra un `model` distinto del de la sesión | Sí, ese turno |
| Cambiar el esfuerzo en Opus 5.5, Sonnet 5.5, Haiku 5.5 y Fable 5.1 (clave de API o suscripción) | No |
| Activar el modo rápido, `/compact` | Sí |
| Cambiar el modo de permisos, `/recap`, `/rewind`, activar o apagar el consejero, lanzar un subagente | No |
| Editar `CLAUDE.md` a mitad de sesión | No rompe nada, pero tampoco se aplica hasta `/clear`, `/compact` o reiniciar |

Qué significa para el kit:

- Elegir el modelo al abrir la sesión, que es cuando ya se hace `/clear` por tarea, y no cambiarlo a mitad de una tarea. Si hay que cambiar, mejor tras una pausa mayor que el TTL (una hora en la conversación principal con suscripción dentro del plan; cinco minutos con clave de API) o justo antes de un `/clear`.
- No usar `opusplan` en una tarea larga salvo que se acepte un cambio de modelo por cada plan.
- Subagentes, compañeros de un equipo, forks y compactación tienen cinco minutos de TTL aunque haya suscripción. Un subagente nuevo no lee la caché de la conversación principal; un fork sí, porque hereda su prompt, sus herramientas y su historial.
- La caché es por máquina y carpeta: sesiones en directorios distintos no comparten prefijo.
- `/usage` muestra desde la 2.1.251 la línea `Prompt cache (main)` con la tasa de acierto y la causa probable del último fallo; sirve para medir sin una herramienta nueva.

### Equipos de agentes: apagados

Los equipos de agentes (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`) son experimentales y vienen apagados. El kit no los usa ni los pide. Sus compañeros no heredan la conversación del líder: cargan `CLAUDE.md` y el resto del proyecto como una sesión nueva y reciben solo el aviso de lanzamiento, así que no evitan la relectura. Cuestan bastante más tokens que una sesión. Y mientras estén activos, un subagente que Claude nombra por su cuenta se lanza como compañero sin pedir confirmación. Lo que sí evita la relectura es el fork, que hereda el historial y comparte la caché; su costo real en una tarea larga no está medido (RK-138, RK-145).

### Delegar sin releer: lo documentado y lo que falta medir

Consulta de la documentación oficial ([subagentes](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills), [flujos de trabajo](https://code.claude.com/docs/en/workflows) y [consejero](https://code.claude.com/docs/en/advisor)), 2026-11-07. El detalle y las fuentes están en el borrador del mantenimiento; aquí solo lo que cambia una decisión.

| Mecanismo | Qué hereda | Costo de contexto | Estado en el kit |
|---|---|---|---|
| Subagente nuevo | Nada de la conversación; carga `CLAUDE.md` y Git (Explore y Plan no) | Arranca en decenas de miles de tokens y cada informe hace releer la conversación principal | Medido: 3,2 veces más que leer en línea una lectura paralelizable. No usarlo para eso |
| Fork de la conversación | Historial completo y caché del principal | Menos que un subagente nuevo, según la documentación | Sin medir en una tarea encadenada |
| Comando con `context: fork` | Nada de la conversación: el cuerpo del comando es su prompt | Como un subagente nuevo | Ningún comando del kit lo usa |
| Flujo de trabajo dinámico | Nada; el plan y los resultados viven en un script y a la conversación vuelve solo el final | Muchos agentes: más tokens que en línea; aviso desde 25 agentes o 1,5 M de tokens | Sin medir. `/deep-research` viene incluido |
| Equipos de agentes | Nada de la conversación del líder | Los más caros | Apagados |
| Consejero | La transcripción entera, releída sin caché en cada consulta | Una sesión de 160k paga unos 160k por consulta | Sin medir |

Hasta que una medición diga lo contrario, la regla práctica es la de arriba: lecturas paralelizables, en línea y en una sola respuesta; un cambio de modelo, al abrir la sesión. Quien quiera probar forks, flujos o el consejero debe medirlo con `consumo_por_proyecto.py` y la línea de caché de `/usage`, en una sesión recién abierta.

## Qué hacen los comandos con esta tabla

Cada comando dice al empezar qué nivel le conviene. Si el modelo de la sesión es de otro nivel, pregunta si se cambia o se sigue, y espera la respuesta; si ya es el adecuado, no dice nada. Al terminar sugiere el nivel del paso siguiente, solo cuando es distinto del que está en uso.

Seguir con otro nivel es una decisión válida del responsable. El comando no cambia de modelo por su cuenta.

## Alternativa evaluada: que el comando declare su modelo

La documentación de skills admite un campo `model` en la cabecera de cada comando. Su efecto, según la página consultada: el modelo indicado se usa durante el resto del turno en que se invoca el comando; no se guarda en la configuración, y la sesión vuelve a su modelo con el siguiente mensaje del usuario.

No se aplicó. Queda como propuesta en el roadmap del kit, porque:

- Solo cubre el primer turno. En `/kit-recibir`, `/kit-adoptar` y `/kit-revisar`, la respuesta del usuario y lo que sigue volverían al modelo de la sesión.
- Cambiaría de modelo sin preguntar, también hacia abajo.
- Cuenta como un cambio de modelo ese turno: la petición siguiente relee toda la conversación sin caché (ver arriba), así que ahorrar un cambio manual cuesta un turno caro.
- Si la organización bloquea un modelo, la documentación indica que la cabecera se ignora y el comando corre con el modelo de la sesión, sin aviso.

Donde más sentido tendría es en `/kit-cierre`, que cabe en un turno.
