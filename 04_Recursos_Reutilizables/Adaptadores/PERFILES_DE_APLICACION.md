# Perfiles de aplicación: trabajo con archivos y comandos

v0.6 · 2026-10-13 · referencia kit 3.27.1. Desde esta versión el archivo vive junto a los adaptadores y no dentro del módulo de migración, porque el núcleo y los comandos lo usan en proyectos que no migran; el protocolo de comprobación MIG-T quedó en el [módulo](../../03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/PROTOCOLO_COMPROBACION.md). Criterios conservados desde 2.5.24; perfiles provisionales conservan consulta 2026-10-08, sin nueva investigación ni prueba instalada, salvo P-02, revalidado el 2026-10-12 sobre su fuente. Aplicación, proveedor/modelo, versión, modalidad, sistema operativo y configuración son campos independientes. No catálogo comercial exhaustivo ni certificación de compatibilidad. Ninguna aplicación de destino fue instalada/probada durante este levantamiento, salvo Claude Code, cuyo perfil P-02 registra lo observado después.

«Trabajo sobre el equipo» significa, para este módulo, acceso autorizado a carpetas, lectura/escritura de archivos y ejecución de comandos. No significa necesariamente ejecución de código directamente en Windows: el agente puede usar WSL, contenedor o entorno remoto con acceso mediado a archivos. Un chat o aplicación de escritorio por sí solos no acreditan esos tres requisitos.

## Contexto efectivo de ejecución

Aplicación, cliente, modelo, sesión y permisos son datos distintos. Usar evidencia de esta ejecución o la declaración explícita del adaptador, nunca la última conducción de la memoria ni la mera existencia de registros. La pausa escrita conserva su autoridad aunque la aplicación no tenga un bloqueo técnico equivalente.

`sesion.py cobertura` y `sesion.py cierre --consumo` admiten `--aplicacion`. Para cobertura, Claude Code requiere `--sesion RUTA` identificada por la sesión actual, con carpeta coincidente. Codex identifica el hilo por CODEX_THREAD_ID o CODEX_SESSION_ID y valida identidad y carpeta sin depender de tokens; el soporte de los cambios sin publicar se observó en VS Code. Exige llamadas con resultado atribuible, código cero y texto coincidente con el rango vigente; scripts de orquestación arbitrarios o resultados proyectados no acreditan lectura. No se selecciona el JSONL más reciente. OpenCode conserva declaración manual; las demás aplicaciones también la usan ante SIN_REGISTRO. La guía de [cobertura Codex](Codex/README.md#cobertura-de-lecturas) delimita las formas admitidas. El consumo de Codex tiene su lector propio, con el hilo identificado por el entorno; Claude requiere su registro explícito. Sin identidad, acceso o soporte fiable se declara la medición no disponible. El [README de las herramientas de sesión](../Codigo/Herramientas_de_sesion/README.md#consumo-e-identidad-por-aplicación) precisa las órdenes.

La acción de conversación nueva depende del cliente; consultar [NIVELES_DE_MODELO.md](NIVELES_DE_MODELO.md#cómo-abrir-una-conversación-nueva-en-cada-aplicación). Cerrar documentalmente, abrir conversación, compactar y borrar historial son acciones diferentes. La [documentación oficial del IDE](https://learn.chatgpt.com/docs/ide/commands), consultada el 2026-11-14, conserva `chatgpt.newChat`; documentar esa acción no acredita su ejecución en cada cliente.

## Método y registro de fuentes

Se consultaron páginas oficiales por producto: instrucciones/carga, acceso/herramientas, permisos y entorno. Método: navegación y extracción textual, localizadores de sección; sin inspección de interfaces instaladas, pruebas funcionales o cargas de proyectos. La fecha de consulta no es fecha de publicación; páginas actualizadas pueden describir despliegues distintos de una instalación concreta. Documentado → inferencia de adaptación → comprobación pendiente se distinguen en cada perfil. No copiar ejemplos de configuración entre versiones ni usar una recomendación web como autorización.

| ID | Fuente oficial | Localizador / objeto |
|---|---|---|
| MIG-F01 | [Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) | How tasks run; global/folder instructions; permisos |
| MIG-F02 | [Claude Code memory](https://code.claude.com/docs/en/memory) | CLAUDE.md vs auto memory; imports; AGENTS.md |
| MIG-F03 | [Claude Code permissions](https://code.claude.com/docs/en/permissions) | Configuración/alcance de permisos |
| MIG-F04 | [Codex AGENTS](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Discovery/override y comprobación de carga; URL anterior developers redirige aquí |
| MIG-F05 | [Codex security](https://learn.chatgpt.com/docs/security) | Sandbox/approvals; navegación global no equivale a sección relevante |
| MIG-F06 | [Windows app](https://learn.chatgpt.com/docs/windows/windows-app) | Integrated terminal; agent environment/WSL; denominación actual de documentación |
| MIG-F07 | [Copilot instructions support](https://docs.github.com/en/copilot/reference/custom-instructions-support) | Matriz por entorno/función |
| MIG-F08 | [VS Code approvals](https://code.visualstudio.com/docs/agents/run/approvals) | Capas de permisos, terminal y herramientas |
| MIG-F09 | [Copilot agent mode](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=xcode) | Edición y comandos; seleccionar IDE correcto antes de aplicar pasos |
| MIG-F10 | [Cursor rules](https://prod.cursor.com/docs/rules) | Rules/AGENTS.md y reglas anidadas |
| MIG-F11 | [Cursor run modes](https://prod.cursor.com/docs/agent/security/run-modes) | Aprobación/aislamiento y configuración |
| MIG-F12 | [Cursor overview](https://cursor.com/docs/agent/overview) | Edición y terminal |
| MIG-F13 | [OpenCode intro](https://docs.opencode.ai/docs/) | Interfaces y Windows |
| MIG-F14 | [OpenCode tools](https://docs.opencode.ai/docs/tools/) | read/write/edit/bash y permission |
| MIG-F15 | [OpenCode V2 instructions](https://opencode.ai/v2/docs/instructions) | Scope/discovery/configuration y diferencias V2 |
| MIG-F16 | [Microsoft Copilot Windows](https://support.microsoft.com/en-us/microsoft-365-copilot/access-microsoft-365-copilot-on-windows) | Acceso; redirección desde learn/copilot/windows |

Fuentes reutilizadas de consultas anteriores de esta unidad y ampliadas ahora. Cada ID tiene URL y sección; futuras pruebas deben añadir versión/entorno/resultado sin convertir esta tabla en registro de proyectos particulares.

## P-01 — Claude Desktop / Cowork

DOCUMENTADO F01: instrucciones globales y de carpeta; acceso local mediado por app de escritorio; comandos en entorno aislado remoto según documentación actual. Disponibilidad/modalidades cambian por despliegue. Permisos de conectores y modos de aprobación no equivalen a las instrucciones escritas.

IMPLICACION: identificar carpeta compartida, correspondencia entre ruta Windows y entorno de ejecución, destino efectivo de archivos y reglas globales que podrían mezclarse con el proyecto. No suponer que un enlace local o AGENTS se carga automáticamente. Un documento escrito debe comprobarse en la carpeta responsable, no solo como artefacto descargable.

PENDIENTE EN DESTINO: versión/modalidad, carga efectiva de instrucciones de carpeta, acceso a fuentes/histórico, comando inofensivo en entorno correcto, persistencia de archivo y retoma de sesión. Validar en carpeta sintética, sin transferir proyectos completos por defecto.

## P-02 — Claude Code

Revalidado el 2026-10-12 sobre MIG-F02. Los números de versión corresponden a esa consulta.

DOCUMENTADO F02: carga `CLAUDE.md`, `.claude/CLAUDE.md` y `CLAUDE.local.md` del directorio de trabajo y de todos los directorios superiores, concatenados; los de subcarpetas cargan al trabajar en ellas. Desde la versión 2.1.277 también lee `AGENTS.md` directamente, pero por defecto solo cuando ninguno de esos tres archivos existe en el directorio de trabajo ni en los superiores; el de usuario, `~/.claude/CLAUDE.md`, no cuenta para esa condición. Un `CLAUDE.md` puede importar otro archivo con `@ruta`, relativa al archivo que importa y hasta cuatro niveles; lo importado carga al inicio y consume contexto. La fuente recomienda menos de 200 líneas por archivo de instrucciones. Instrucciones persistentes y memoria automática son mecanismos distintos: la memoria automática la escribe la aplicación y se guarda en el perfil del usuario, fuera del proyecto. F03 describe permisos. No usar comportamiento de Cowork como equivalente.

IMPLICACION: no duplicar reglas ni MP en `CLAUDE.md`. Recomendado en los proyectos que se usan o se usarán con Claude Code: crear junto a `AGENTS.md` un `CLAUDE.md` de respaldo con el contenido siguiente. En los que solo se usan aplicaciones que leen `AGENTS.md` directamente, como OpenCode o Codex, no hace falta. No contiene reglas; solo importa las del proyecto. Funciona en todas las versiones y no provoca doble carga.

- Es imprescindible con una versión anterior a 2.1.277, con una versión no comprobada o cuando existe algún `CLAUDE.md` en una carpeta superior.
- Con la versión 2.1.277 o posterior `AGENTS.md` carga solo, y el respaldo cubre lo que esa carga directa deja fuera: el proyecto abierto desde otra instalación o equipo, la primera sesión posterior a una actualización y la comprobación visual, porque `CLAUDE.md` sí aparece en la lista de `/memory`.

OBSERVADO el 2026-11-03 en Claude Code 2.1.296, con una carpeta nueva y una pregunta de una palabra: con solo `AGENTS.md` la sesión ve su contenido; con un `CLAUDE.md` que no lo importa, no lo ve. Confirma lo documentado y es la razón del respaldo: un `CLAUDE.md` sin `@AGENTS.md` deja las reglas fuera.

```text
@AGENTS.md
@INICIO_PROYECTO.md

El estado, las decisiones y los pendientes de este proyecto se escriben en la memoria persistente que indica INICIO_PROYECTO.md. La memoria automática de Claude Code guarda preferencias de trabajo, no el estado del proyecto.
```

- Quitar la línea `@INICIO_PROYECTO.md` si ese archivo es extenso; `AGENTS.md` ya remite a él.
- No escribir reglas ni estado en `CLAUDE.md`. Si ya existe uno con contenido propio, no reemplazarlo: comprobar que importe `AGENTS.md` y resolver con el responsable lo que se superponga.
- Un `CLAUDE.md` que solo dice con palabras «lee AGENTS.md» no carga las reglas: usar la importación.
- No colocar un `CLAUDE.md` en una carpeta que contiene varios proyectos si alguno depende de la lectura directa de `AGENTS.md`: su presencia la desactiva en todos los que están debajo.
- Comprobar la carga preguntando en una sesión nueva por el contenido de las reglas, con la indicación de no leer archivos. La fuente señala `/memory` como lista de archivos leídos desde la versión 2.1.280, pero en la extensión de VS Code 2.1.296 no mostró un `AGENTS.md` que sí estaba cargado.
- La versión se comprueba por cada forma de uso: la línea de comandos y la extensión del editor se actualizan por separado y pueden diferir.
- Si `AGENTS.md` se carga en cada sesión, preferir la plantilla breve de reglas para que el archivo sea corto.
- Comandos e instalador, comunes a las tres aplicaciones: [comandos del kit](Comandos_del_kit/README.md). Bloqueo de escritura para pausas: [adaptador para Claude Code](Claude_Code/README.md). El bloqueo usa una regla `deny` de edición en `.claude/settings.json` del proyecto; cubre las herramientas de edición de la aplicación, no los scripts que escriben por su cuenta.

OBSERVADO 2026-10-12, versión 2.1.296 en Windows, carpetas sintéticas y sesiones no interactivas: `AGENTS.md` sin `CLAUDE.md` cargó solo desde la segunda sesión posterior a la actualización, no en la primera; `CLAUDE.md` con `@AGENTS.md` cargó las reglas; la regla de pausa rechazó crear y editar archivos y permitió leer. En un proyecto real, línea de comandos y extensión de VS Code cargaron `AGENTS.md` directamente.

OBSERVADO después, en sesiones interactivas sobre proyectos reales con la extensión de VS Code: carga de reglas y uso de los comandos de recepción, adopción, retoma y revisión.

PENDIENTE: ejecución en WSL, reglas que prevalecen entre archivos, límites de edición/comandos/red y lectura por capas. Documentación no acredita entorno instalado ni prueba de aceptación.

## P-03 — Codex / agente OpenAI en escritorio

DOCUMENTADO F04: descubrimiento de AGENTS y overrides. F06 distingue terminal integrada del entorno del agente, con opciones Windows nativo/WSL. URLs consultadas redirigen a documentación de ChatGPT escritorio con agente Codex; registrar nombre/build observados y no asumir identidad de todas las distribuciones.

DOCUMENTADO en la documentación de Codex (texto literal, consultada el 2026-11-03): lee `AGENTS.md` desde la raíz del proyecto hasta el directorio actual, a lo sumo un archivo por directorio y con un tope de 32 KiB en total (`project_doc_max_bytes`); los más cercanos al directorio actual pesan más. Un `AGENTS.md` que pase de ese tamaño se lee cortado: el verificador de proyecto lo avisa.

IMPLICACION: mismo archivo AGENTS no garantiza mismo alcance que otros agentes. Registrar directorio inicial, overrides, entorno de ejecución y rutas; configuración de permisos no se migra como texto de instrucciones.

PENDIENTE: comprobar sandbox/aprobaciones efectivas de la instalación, carga de reglas, lectura/escritura autorizadas, proceso en entorno real y persistencia. F05 fue abierta, pero no se toma navegación general de esa página como evidencia suficiente para prescribir ajustes exactos; perfil de seguridad requiere contraste de sección/configuración en destino.

## P-04 — GitHub Copilot en VS Code

DOCUMENTADO F07: tipos de instrucciones admitidos varían por entorno y función. F08 describe edición, terminal y aprobaciones. F09 acredita agent mode; sus pasos con parámetro de otro IDE no se trasladan literalmente a VS Code.

IMPLICACION: seleccionar agente local, host o remoto y extensión/versión; mapear instrucciones globales, repositorio y por ruta. No equiparar Chat, revisión de código y agente de implementación.

PENDIENTE: workspace activo, confianza, archivos/instrucciones cargados, terminal/host real, cambios y aprobaciones. Skills/agentes/conectores del origen no se presuponen disponibles. Comprobar diferencias en preview/edición guardada.

## P-05 — Cursor

DOCUMENTADO F10: reglas y AGENTS, incluidos ámbitos anidados. F11: modos y aislamiento con configuración específica. F12: edición y terminal del agente.

IMPLICACION: distinguir IDE, CLI y agente remoto; reglas con activación por ruta no son idénticas a instrucciones generales. Conservar semántica en adaptador mínimo y declarar controles técnicos que requieren configuración aparte.

PENDIENTE: edición Windows instalada, modalidad, activación de reglas, entorno/alcance de terminal, persistencia/retoma y aprobación. No aplicar automáticamente instrucciones antiguas de CLI a modos actuales del IDE.

## P-06 — OpenCode

DOCUMENTADO F13: aplicación/agente con interfaces terminal/escritorio/IDE y opciones Windows. F14: herramientas read/write/edit/bash con permisos. F15 V2 describe AGENTS y diferencias respecto de configuraciones anteriores; esa página indica que la lista de instrucciones configurada no se resuelve en V2 como instrucciones activas. No mezclar recetas de distintas generaciones.

IMPLICACION: separar OpenCode como aplicación del proveedor/modelo conectado; mapear shell/rutas, lectura de AGENTS y configuración de versión. Una herramienta llamada bash no prueba qué shell Windows utiliza esa instalación.

OBSERVADO el 2026-10-24 en un equipo Windows, no en la documentación: la aplicación de escritorio, versión 2.1.3, se instala por usuario con su entrada de desinstalación de Windows, trae el motor de terminal dentro y no deja el comando `opencode` en el PATH. Que lea los comandos del kit instalados para otras aplicaciones no está probado.

DOCUMENTADO en la documentación de la versión 2 de skills (consultada el 2026-10-25): lee skills de `~/.agents/skills`, `~/.claude/skills` y `~/.config/opencode/skills`, y del proyecto en `.opencode/skills`, `.claude/skills` y `.agents/skills`; con nombres repetidos gana el registrado después, en este orden de menor a mayor: integrados, `.claude/skills`, `.agents/skills`, `~/.config/opencode/skills`, `.opencode/skills` y la configuración explícita; el único metadato que interpreta es `opencode/autoinvoke` (con `false` el skill no se ofrece al modelo, igual que `disable-model-invocation: true`); el usuario carga un skill escribiendo `@` y su nombre. No documenta un metadato `opencode/slash`.

OBSERVADO el 2026-10-25 por el responsable en OpenCode 2.1.3: los comandos del kit instalados en `~/.agents/skills` se cargan con `@kit-adoptar` aunque estén ocultos al modelo, y no aparecen en la lista de `/`.

DOCUMENTADO en la documentación de la versión 1 de OpenCode (consultada el 2026-11-03, no la de la 2): no procesa referencias `@archivo` dentro de `AGENTS.md`, que se resuelven con el campo `instructions` de `opencode.json`; usa `CLAUDE.md` como respaldo cuando no hay `AGENTS.md`. Falta contrastarlo con la versión 2.

PENDIENTE: interfaz Windows/WSL, esquema de configuración válido, orden real de instrucciones, permisos edición/comandos, continuidad de sesión, si el texto escrito junto a la mención llega como encargo, y la ventana de contexto de cada modelo, que la documentación consultada no publica; los niveles y cómo cambiar de modelo están en `NIVELES_DE_MODELO.md` (RK-42, MK-088). No instalar, conectar proveedores o introducir claves como parte del diagnóstico documental.

## P-07 — Microsoft Copilot Windows: inclusión condicionada

F16 es documentación de acceso y su URL redirige a Microsoft365 Copilot; no establece por sí sola edición general de carpetas y ejecución arbitraria de comandos. No equiparar Microsoft Copilot con GitHub Copilot.

PENDIENTE: identificar producto concreto, modo de acciones, plan y capacidades documentadas/probadas antes de clasificarlo como destino equivalente. Permanece candidato condicionado, no plataforma aceptada para todos los requisitos. La falta de acreditación no demuestra ausencia de la función.

## Comparación de suficiencia documental

| Perfil | Instrucciones documentadas | Archivos/comandos documentados | Validación instalada |
|---|---|---|---|
| Cowork | Global/carpeta F01 | Acceso mediado y ejecución remota F01 | No realizada |
| Claude Code | Memoria/reglas F02 | Alcance a contrastar con instalación F03 | Carga de reglas, comandos y regla de pausa observados; ver P-02 |
| Codex escritorio | AGENTS F04 | Entorno agente/terminal F06 | No realizada para migración |
| Copilot VS Code | Matriz F07 | Agente/terminal F08/09 | No realizada |
| Cursor | Rules/AGENTS F10 | Agente/terminal F12 | No realizada |
| OpenCode | Versiones F15 | read/write/bash F14 | No realizada |
| Microsoft Copilot | Producto concreto pendiente | Equivalencia no acreditada F16 | No realizada |

## Alcance de estos perfiles

Resultado documental de esta investigación: perfiles comparables y brechas específicas. No se afirma que las plataformas sean idénticas, que una instrucción garantice cumplimiento o que un piloto acredite todos los formatos/herramientas. Priorizar el destino elegido antes de ampliar funciones; revalidar por versión, configuración, riesgo o cambio de documentación.
