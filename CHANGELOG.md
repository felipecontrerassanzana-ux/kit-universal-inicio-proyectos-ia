# Cambios del kit

## 2026-11-02 — v3.6.1 — iniciador al día y lectura según el tamaño en todo el núcleo

Por qué PARCHE. Según la regla de numeración de CONTRIBUTING, se corrige una contradicción entre reglas del núcleo sin agregar obligaciones: el iniciador, el componente 01, el README de `01_Inicio_Universal/` y el método general mandaban leer los componentes 01 a 08 «íntegros», y el bloque de reglas pide desde la 3.4.0 leer según el tamaño.

Qué cambia. Los cuatro documentos remiten a la lectura según el tamaño. El iniciador se reescribe en pasos numerados para la IA y recoge lo que ya era regla en otros lugares: Git como requisito (3.6.0), la ubicación del kit en `.kit-universal/ruta.txt` (3.5.0), la carpeta de un solo proyecto (C-17), la plantilla breve de `AGENTS.md` y el `CLAUDE.md` de respaldo, y la memoria con estado vigente. Detalle en el [registro de mejoras, MK-112](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-112--versión-361-iniciador-al-día-y-lectura-según-el-tamaño-en-el-núcleo--2026-11-02).

Qué se conserva. Todas las reglas del iniciador anterior, el nombre del archivo y su bloque para copiar, que `/kit-iniciar` sigue aplicando.

Qué hace un proyecto que la adopta. Nada obligatorio: el iniciador solo se usa al empezar un proyecto, y el bloque de reglas no cambia.

Cómo se comprobó y límites. Contraste regla por regla con el iniciador anterior y enlaces sin rotos. No se observó en un proyecto real: `/kit-iniciar` sigue sin uso (RK-07). Autoría: Claude, por indicación de Felipe.

## 2026-11-02 — MK-111 · registro de mejoras en índice y tramos, y roadmap solo con lo vigente, sin cambio metodológico

Detalle en el [registro de mejoras, MK-111](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-111--registro-de-mejoras-en-índice-y-tramos-y-roadmap-solo-con-lo-vigente--2026-11-02).

## 2026-11-02 — MK-110 · Git obligatorio en el instalador y propuestas numeradas en `/kit-retomar`, sin cambio metodológico

Detalle en el [registro de mejoras, MK-110](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-110--git-obligatorio-en-el-instalador-y-propuestas-numeradas-en-kit-retomar--2026-11-02).

## 2026-10-27 — MK-109 · ventana del instalador siempre maximizada, sin cambio metodológico

Detalle en el [registro de mejoras, MK-109](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-109--ventana-del-instalador-siempre-maximizada--2026-10-27).

## 2026-10-27 — MK-108 · barra de título oscura en la ventana del instalador, sin cambio metodológico

Detalle en el [registro de mejoras, MK-108](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-108--barra-de-título-oscura-en-la-ventana-del-instalador--2026-10-27).

## 2026-10-27 — MK-107 · captura del instalador en el README, sin cambio metodológico

Detalle en el [registro de mejoras, MK-107](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-107--captura-del-instalador-en-el-readme--2026-10-27).

## 2026-10-27 — MK-106 · diagramas de operación en el README y `/kit-cierre` declarado funcional, sin cambio metodológico

Detalle en el [registro de mejoras, MK-106](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-106--diagramas-de-operación-en-el-readme-y-kit-cierre-declarado-funcional--2026-10-27).

## 2026-10-27 — MK-105 · manual verificado y comandos al día en la documentación, sin cambio metodológico

Detalle en el [registro de mejoras, MK-105](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-105--manual-verificado-y-comandos-al-día-en-la-documentación--2026-10-27).

## 2026-10-27 — MK-104 · VS Code visible en la ventana del instalador, sin cambio metodológico

Detalle en el [registro de mejoras, MK-104](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-104--vs-code-visible-en-la-ventana-del-instalador--2026-10-27).

## 2026-10-27 — MK-103 · revisión editorial del manual de usuario, sin cambio metodológico

Detalle en el [registro de mejoras, MK-103](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-103--revisión-editorial-del-manual-de-usuario--2026-10-27).

## 2026-10-27 — MK-102 · revisión editorial del README para una persona invitada, sin cambio metodológico

Detalle en el [registro de mejoras, MK-102](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-102--revisión-editorial-del-readme-para-una-persona-invitada--2026-10-27).

## 2026-10-27 — MK-101 · RK-50 cerrado y RK-49 fuera de la cola, sin cambio metodológico

Detalle en el [registro de mejoras, MK-101](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-101--rk-50-cerrado-y-rk-49-fuera-de-la-cola--2026-10-27).

## 2026-10-27 — MK-100 · salida de `instalar.py` en UTF-8 con `-I` y verificación al cerrar la sesión, sin cambio metodológico

Detalle en el [registro de mejoras, MK-100](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-100--salida-de-instalarpy-en-utf-8-con--i-y-verificación-al-cerrar-la-sesión--2026-10-27).

## 2026-10-27 — v3.6.0 — Git como requisito y revisión editorial de los documentos para personas

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se cambian reglas del núcleo: Git pasa de recomendado a requisito, y el bloque de reglas pide la revisión editorial en todo documento que lee una persona.

Qué cambia. Git local es requisito del kit (componentes 03, 04, 05, 07 y 08, plantilla 11, manual, instalador); si falta, la IA lo resuelve en el momento con autorización, con el instalador del kit o instalándolo ella misma, e inicializa el repositorio; solo si el responsable lo posterga queda como pendiente (DK-031 y DK-032). El método de narrativa distingue los documentos para personas de los que lee la IA y trae un proceso de revisión editorial con diez criterios. Comando nuevo `/kit-redactar`; `/kit-informe` remite a ese proceso. `/kit-retomar` propone cómo seguir y con qué nivel de modelo. Detalle en el [registro de mejoras, MK-099](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-099--versión-360-git-como-requisito-revisión-editorial-y-kit-retomar-que-propone--2026-10-27).

Qué se conserva. Todo lo de 3.5.0. Un proyecto cuyo responsable posterga Git sigue funcionando, con el pendiente anotado.

Qué hace un proyecto que la adopta. `/kit-adoptar` actualiza las líneas de Git y de revisión editorial del bloque de reglas y, si el proyecto no tiene Git, ofrece resolverlo antes de escribir. Los comandos se toman reinstalándolos.

Cómo se comprobó y límites. Pruebas de `instalar.py` y del instalador en PowerShell 7; en 5.1, dos casos de tildes que ya fallaban antes. No se observó en un proyecto real. Autoría: Claude, por indicación de Felipe.

## 2026-10-27 — MK-098 · el manual muestra el ciclo de sesiones, sin cambio metodológico

Detalle en el [registro de mejoras, MK-098](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-098--el-manual-muestra-el-ciclo-de-sesiones-y-qué-vive-dónde--2026-10-27).

## 2026-10-27 — MK-097 · el visor de guías entiende `<picture>`, sin cambio metodológico

Detalle en el [registro de mejoras, MK-097](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-097--el-visor-de-guías-entiende-picture--2026-10-27).

## 2026-10-27 — MK-096 · `/kit-adoptar` lee menos, revertido el mismo día, sin cambio metodológico

Detalle en el [registro de mejoras, MK-096](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-096--kit-adoptar-lee-menos--2026-10-27).

## 2026-10-27 — MK-095 · nombres de proyectos neutralizados fuera de `Mantenimiento/`, sin cambio metodológico

Detalle en el [registro de mejoras, MK-095](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-095--neutralizar-nombres-de-proyectos-fuera-de-mantenimiento--2026-10-27).

## 2026-10-26 — MK-094 · README como presentación del kit, sin cambio metodológico

Detalle en el [registro de mejoras, MK-094](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-094--readme-como-presentación-del-kit--2026-10-26).

## 2026-10-26 — MK-093 · licencia de uso no comercial, sin cambio metodológico

Detalle en el [registro de mejoras, MK-093](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-093--licencia-de-uso-no-comercial--2026-10-26).

## 2026-10-26 — MK-092 · `/clear` equivale a una ventana nueva, sin cambio metodológico

Detalle en el [registro de mejoras, MK-092](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-092--clear-equivale-a-una-ventana-nueva--2026-10-26).

## 2026-10-26 — v3.5.0 — el proyecto remite a la ubicación del kit en vez de escribirla

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, cambia lo que un proyecto debe tener: la línea «Metodología» de su archivo de reglas ya no lleva la ruta del kit.

Qué cambia. La plantilla breve y el componente 05 piden referenciar el kit por su nombre y sin ruta, y remiten a `.kit-universal/ruta.txt`, dentro de la carpeta personal del usuario. El instalador de los comandos escribe ese archivo con la ubicación del kit en cada equipo. Motivo y evidencia en el [registro de mejoras, MK-091](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-091--ubicación-del-kit-portable-y-vs-code-en-el-instalador--2026-10-26).

Qué se conserva. Todo lo de 3.4.0. Los comandos ya resolvían la ruta al instalarse y siguen igual.

Qué hace un proyecto que la adopta. `/kit-adoptar` sustituye la ruta escrita por la referencia sin ruta; en cada equipo basta haber ejecutado el instalador de los comandos una vez. Un proyecto que conserva su ruta sigue funcionando en el equipo donde se escribió.

Cómo se comprobó y límites. 25 pruebas del instalador de comandos; contraste de versión con `git grep`. No se vio funcionar en un proyecto ni en un segundo equipo; OpenCode y Codex leen la misma carpeta de comandos, pero no se probó que lean `ruta.txt`. Autoría: Claude, por indicación de Felipe.

## 2026-10-26 — MK-091 · VS Code en el instalador, sin cambio metodológico

Detalle en el [registro de mejoras, MK-091](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-091--ubicación-del-kit-portable-y-vs-code-en-el-instalador--2026-10-26).

## 2026-10-26 — v3.4.0 — ahorro de contexto en el bloque de reglas

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agrega una regla al núcleo: el bloque de reglas ahora pide cuidar el contexto de la conversación.

Qué cambia. El bloque de reglas del componente 05 y la plantilla breve suman una regla: una sesión, una tarea; mirar el tamaño de un documento antes de leerlo (hasta unos 20 KB entero si hace falta, más grande por secciones); y avisar en una línea, sin cerrar por cuenta propia, cuándo conviene guardar el estado y seguir en una conversación nueva. El detalle sigue en `AHORRO_DE_CONTEXTO.md` de los adaptadores. Motivo y evidencia en el [registro de mejoras, MK-090](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-090--ahorro-de-contexto-en-el-bloque-de-reglas--2026-10-26).

Qué se conserva. Todo lo de 3.3.2. No se recortó ninguna regla.

Qué hace un proyecto que la adopta. `/kit-adoptar` suma la regla a su archivo de reglas; no reorganiza nada.

Cómo se comprobó y límites. Contraste de versión en los documentos vigentes con `git grep`. La regla no se ha visto funcionar en un proyecto; no se midió su costo con `/context`, solo el tamaño en bytes (unos 500 bytes en cada plantilla). Autoría: Claude, por indicación de Felipe.

## 2026-10-20 — v3.3.2 — GitHub como un servicio remoto entre otros

Por qué PARCHE. Según la regla de numeración de CONTRIBUTING, se corrige texto del núcleo que nombraba GitHub como si fuera el único servicio remoto, sin agregar obligaciones.

Qué cambia. El componente 03, el bloque de reglas, el método de narrativa, el índice de módulos y el manual hablan de un repositorio remoto, como GitHub o GitLab. El manual aclara que Git funciona en el equipo, sin cuenta ni internet.

Qué se conserva. Todo lo de 3.3.1.

Qué hace un proyecto que la adopta. Nada obligatorio; se toma en la siguiente adopción.

Cómo se comprobó y límites. Enlaces locales; ninguna sección enlazaba el título que cambió. Decisión DK-024. Autoría: Claude, por indicación humana.

## 2026-10-26 — MK-089 · reglas de ahorro de contexto y del límite de uso, sin cambio metodológico

Detalle en el [registro de mejoras, MK-089](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-089--reglas-de-ahorro-de-contexto-y-del-límite-de-uso--2026-10-26).

## 2026-10-25 — MK-088 · niveles de modelo por capacidad y modo reducido para otras aplicaciones, sin cambio metodológico

Detalle en el [registro de mejoras, MK-088](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-088--niveles-de-modelo-por-capacidad-y-modo-reducido-para-otras-aplicaciones--2026-10-25).

## 2026-10-25 — MK-087 · comandos de entrada: carpeta de un solo proyecto, sin supuestos y CLAUDE.md condicional, sin cambio metodológico

Detalle en el [registro de mejoras, MK-087](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-087--comandos-de-entrada-carpeta-de-un-solo-proyecto-sin-supuestos-y-claudemd-condicional--2026-10-25).

## 2026-10-25 — MK-086 · un paso que escribe por stderr ya no queda fallido ni pierde su salida, sin cambio metodológico

Detalle en el [registro de mejoras, MK-086](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-086--un-paso-que-escribe-por-stderr-ya-no-queda-fallido-ni-pierde-su-salida--2026-10-25).

## 2026-10-25 — MK-085 · motor del núcleo, la simulación valida el script y los parámetros vacíos no se pasan, sin cambio metodológico

Detalle en el [registro de mejoras, MK-085](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-085--motor-del-núcleo-la-simulación-valida-el-script-y-los-parámetros-vacíos-no-se-pasan--2026-10-25).

## 2026-10-25 — MK-084 · borrador de la guía para construir y evaluar instaladores, sin cambio metodológico

Detalle en el [registro de mejoras, MK-084](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-084--guía-para-construir-y-evaluar-instaladores-en-borrador--2026-10-25).

## 2026-10-25 — MK-083 · instalador, logs completos y tres correcciones de la primera prueba real, sin cambio metodológico

Detalle en el [registro de mejoras, MK-083](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-083--instalador-logs-completos-y-tres-correcciones-de-la-primera-prueba-real--2026-10-25).

## 2026-10-25 — MK-082 · instalador, Inicio compacto y ventana a la medida de la pantalla, sin cambio metodológico

Detalle en el [registro de mejoras, MK-082](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-082--instalador-inicio-compacto-y-ventana-a-la-medida-de-la-pantalla--2026-10-25).

## 2026-10-25 — MK-081 · instalador, «Qué necesitas» con el porqué y el estado de los comandos, sin cambio metodológico

Detalle en el [registro de mejoras, MK-081](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-081--instalador-qué-necesitas-con-el-porqué-y-el-estado-de-los-comandos--2026-10-25).

## 2026-10-24 — MK-080 · guía del instalador para personas y casilla de Git, sin cambio metodológico

Detalle en el [registro de mejoras, MK-080](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-080--guía-del-instalador-para-personas-y-casilla-de-git--2026-10-24).

## 2026-10-24 — MK-079 · instalador, OpenCode de escritorio y decisión sobre Qwen Code, sin cambio metodológico

Detalle en el [registro de mejoras, MK-079](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-079--instalador-opencode-de-escritorio-y-decisión-sobre-qwen-code--2026-10-24).

## 2026-10-24 — MK-078 · instalador, pestaña Guías para consulta, sin cambio metodológico

Detalle en el [registro de mejoras, MK-078](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-078--instalador-pestaña-guías-para-consulta--2026-10-24).

## 2026-10-24 — MK-077 · instalador, etapa 4b: aplicaciones de IA y accesos del escritorio, sin cambio metodológico

Detalle en el [registro de mejoras, MK-077](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-077--instalador-etapa-4b-aplicaciones-de-ia-y-accesos-del-escritorio--2026-10-24).

## 2026-10-24 — MK-076 · instalador, etapas 4 y 5: mantenimiento, comprobaciones y lanzador, sin cambio metodológico

Detalle en el [registro de mejoras, MK-076](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-076--instalador-etapas-4-y-5-mantenimiento-comprobaciones-y-lanzador--2026-10-24).

## 2026-10-24 — MK-075 · instalador, etapa 3: ventana, motor y pestañas, sin cambio metodológico

Detalle en el [registro de mejoras, MK-075](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-075--instalador-etapa-3-ventana-motor-y-pestañas--2026-10-24).

## 2026-10-24 — MK-074 · instalador, etapa 2 completa: Python con el gestor oficial y detección de aplicaciones, sin cambio metodológico

Detalle en el [registro de mejoras, MK-074](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-074--instalador-etapa-2-completa-python-con-el-gestor-oficial-y-detección-de-aplicaciones--2026-10-24).

## 2026-10-21 — MK-073 · instalador, etapa 2 parcial: pasos 00, 01, 01b, 04 y 05, sin cambio metodológico

Detalle en el [registro de mejoras, MK-073](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-073--instalador-etapa-2-parcial-pasos-00-01-01b-04-y-05--2026-10-21).

## 2026-10-20 — MK-072 · instalador, etapa 1: comandos comunes, versión escrita y retiro de obsoletos, sin cambio metodológico

Detalle en el [registro de mejoras, MK-072](Mantenimiento/Registro_mejoras/MK-072_a_MK-089.md#mk-072--instalador-etapa-1-comandos-comunes-versión-escrita-y-retiro-de-obsoletos--2026-10-20).

## 2026-10-20 — MK-070 · requisitos y primeros pasos en el manual, sin cambio metodológico

Detalle en el [registro de mejoras, MK-070](Mantenimiento/Registro_mejoras/MK-045_a_MK-071.md#mk-070--requisitos-y-primeros-pasos--2026-10-20).

## 2026-10-20 — MK-069 · comandos del kit para ChatGPT Codex y OpenCode, sin cambio metodológico

Detalle en el [registro de mejoras, MK-069](Mantenimiento/Registro_mejoras/MK-045_a_MK-071.md#mk-069--comandos-del-kit-para-chatgpt-codex-y-opencode--2026-10-20).

## 2026-10-20 — v3.3.1 — el kit requiere una IA con acceso a archivos; manual común

Por qué PARCHE. Según la regla de numeración de CONTRIBUTING, se corrige texto del núcleo que contradecía la decisión DK-022 sobre el alcance del kit, sin agregar obligaciones.

Qué cambia.

- Iniciador y componente 05: se retira el uso del kit pegado en un chat que no lee archivos. El iniciador declara que el kit requiere una IA que lea y escriba los archivos del proyecto.
- README: el requisito va al comienzo, con las tres aplicaciones que tendrán guía: Claude Code, ChatGPT Codex y OpenCode.
- Módulo de migración y README: se quita el caso de llevar un proyecto a una aplicación sin acceso al disco, que no venía de un uso real. Ninguna sección del anexo servía solo a ese caso.
- Manual de usuario reescrito, independiente de la aplicación: qué es el kit y qué se necesita, qué queda en la carpeta de un proyecto, el ciclo de un proyecto con cómo se hace cada paso en Claude Code y con palabras propias, cómo pedir y cómo revisar, organización y nombres, modelos y un glosario.

Qué se conserva. Todo lo de 3.3.0. Ninguna regla del bloque cambia.

Qué hace un proyecto que la adopta. Nada obligatorio; se toma en la siguiente adopción.

Cómo se comprobó y límites. Enlaces locales y revisión automática de redacción del manual, que pasó de 17 hallazgos a 2, ambos deliberados. Los pedidos con palabras propias y las aplicaciones ChatGPT Codex y OpenCode no se han probado con el kit. Autoría: Claude, por indicación humana.

## 2026-10-20 — v3.3.0 — convención de nombres de archivos y carpetas

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agrega una regla al bloque del núcleo sin obligar a reorganizar un proyecto.

Qué cambia.

- Componente 03: lo nuevo lleva nombre natural, con espacios, en todo lo que lee una persona, incluidos carpetas y documentos de trabajo. Llevan tildes y ñ, con la advertencia de que algunos sistemas antiguos de correo o ZIP los alteran. Nombre técnico, sin espacios, tildes ni ñ, solo donde rompen algo: archivos que una aplicación o el kit buscan por nombre exacto, código y scripts, lo que se publica en la web o se sube por FTP, y lo que un comando usa por ruta. Los enlaces Markdown a rutas con espacios van entre ángulos, y en proyectos con Git se recomienda `core.quotepath` en `false`.
- El árbol de ejemplo del componente 03 y de los módulos cumple la convención: `Documentos/02 Diseño/`, `Entregables/`. Antes mezclaba cinco estilos. La bandeja de aportes pasa a `Documentos/00 Aportes del usuario/`.
- Bloque de reglas y plantilla breve: una línea con la convención.
- Plantilla 12 y `/kit-informe`: el entregable final con nombre natural y fecha.
- Comandos: las rutas que se completan van entre comillas; `/kit-adoptar` propone renombrar lo existente solo si el usuario lo pide.

Qué se conserva. Todo lo de 3.2.0. Los nombres que el kit o una aplicación buscan por nombre exacto no cambian, ni las carpetas del kit.

Qué hace un proyecto que la adopta. Actualizar su bloque de reglas o su plantilla breve. No renombra nada, salvo que el responsable lo pida al adoptar.

Cómo se comprobó y límites. Observación y criterio del responsable en el caso C-12: nombres con guion bajo y mayúsculas en todo, incluido un entregable para la gerencia, y un árbol del kit que enseñaba esa mezcla. Las tres herramientas de Python, de inventario, revisión de redacción y generación de PDF, se probaron con rutas y nombres con espacios, logo incluido. No se revisaron los scripts de PowerShell del núcleo recuperable. Las tildes y la ñ funcionaron en Git, en el generador y en ZIP con Windows PowerShell 5.1, PowerShell 7 y Python; no se probaron FTP, correo ni Mac. Autoría: Claude, por indicación humana.

## 2026-10-18 — MK-066 · pertinencia de cada sección en informes a terceros, sin cambio metodológico

Detalle en el [registro de mejoras, MK-066](Mantenimiento/Registro_mejoras/MK-045_a_MK-071.md#mk-066--pertinencia-de-cada-sección-en-informes-a-terceros--2026-10-18).

## 2026-10-18 — MK-065 · adopciones registradas, sin cambio metodológico

La memoria del mantenimiento y los casos registran que dos proyectos web adoptaron la 3.0.0 y que la limpieza web declara la 3.1.0, contrastado en solo lectura. Casos C-13 a C-15.

## 2026-10-18 — MK-064 · comando `/kit-informe` y variantes de informe, sin cambio metodológico

Detalle en el [registro de mejoras, MK-064](Mantenimiento/Registro_mejoras/MK-045_a_MK-071.md#mk-064--comando-kit-informe-y-variantes-de-informe--2026-10-18).

## 2026-10-18 — v3.2.0 — redacción para terceros, mensajes mixtos, credenciales y avisos entre proyectos

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agregan reglas al bloque del núcleo sin obligar a reorganizar un proyecto.

Qué cambia.

- Bloque de reglas y plantilla breve: un mensaje que trae una instrucción nueva y una pregunta de opinión se trata entero como conversación; en proyectos que intervienen sistemas reales, credenciales en un archivo local fuera de Git, evidencia preservada antes de borrar y la autorización del responsable separada del modo de permisos; un hecho que cambia en un proyecto y que otro registra se avisa sin escribir en el otro.
- Componente 04: avisos entre proyectos relacionados, y la delegación no cambia los controles de la aplicación.
- Método de narrativa: control de redacción del documento completo antes de entregarlo a terceros, y una guía de informes según quién firma y quién lee. Método de control de colaboración: mensajes mixtos.
- Módulo recuperable: credenciales y controles en una intervención real; el anexo de respuesta a incidentes suma registros del servidor como paso urgente, la causa humana fuera del sistema, la revisión hacia afuera con SPF, DKIM y DMARC, y el endurecimiento.
- Recursos: plantilla 12 de informe ejecutivo; herramientas de revisión automática de redacción y de generación de PDF, con sus pruebas.

Qué se conserva. Todo lo de 3.1.0. Las reglas sobre preguntas laterales durante un trabajo ya autorizado no cambian.

Qué hace un proyecto que la adopta. Actualizar su bloque de reglas o su plantilla breve. Nada más es obligatorio.

Cómo se comprobó y límites. Todo viene de un solo caso, el C-12, el mismo que originó la 3.1.0, y de un solo tipo de sistema. Nada de él se copió al kit: ni nombres, ni identidad visual, ni cifras. Las dos herramientas tienen pruebas automáticas, y un PDF de prueba generado con la plantilla se revisó visualmente. Las reglas no se han observado en uso. Autoría: Claude, por indicación humana.

## 2026-10-18 — v3.1.0 — intervenciones, borrados y respuesta a incidentes

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agrega una regla al núcleo, sobre la memoria en intervenciones, sin obligar a reorganizar un proyecto.

Qué cambia. Componente 04: en una intervención o un incidente, los pendientes operativos van al plan de la intervención y no a la memoria, y el tamaño del estado vigente se revisa al cerrar cada unidad; el bloque de reglas y la plantilla breve lo recogen. Módulo de instalación y mantenimiento recuperable: la vista previa de un borrado lista todo lo que arrastra, secuencias seguras para claves, respaldos y actualizaciones, y un anexo de respuesta a incidentes de seguridad. Adaptador de Claude Code: una delegación del proyecto no cambia el modo de permisos, y para intervenir sistemas remotos conviene el modo Manual, avisado al planificar; los comandos indican el atajo para cambiar de modelo solo en la sesión.

Qué se conserva. Todo lo de 3.0.0.

Qué hace un proyecto que la adopta. Nada obligatorio salvo que intervenga sistemas: entonces llevar sus pendientes operativos en un plan de intervención. Si usa la plantilla breve, actualizar su línea de memoria; si usa el bloque completo, actualizarlo.

Cómo se comprobó y límites. Observaciones del trabajo real en un proyecto de intervención sobre un sitio comprometido, caso C-12, contrastadas en solo lectura con sus archivos. Documentación oficial de permisos de Claude Code consultada el 2026-10-18. Las secuencias seguras y el anexo vienen de ese único caso y no se reprodujeron. Enlaces locales y pruebas. Autoría: Claude, por indicación humana.

## 2026-10-17 — MK-061 · registro de decisiones del mantenimiento, sin cambio metodológico

Detalle en el [registro de mejoras, MK-061](Mantenimiento/Registro_mejoras/MK-045_a_MK-071.md#mk-061--registro-de-decisiones-delegación-y-changelog-que-enlaza--2026-10-17).

## 2026-10-17 — MK-060 · el mantenimiento del kit adopta la 3.0.0, sin cambio metodológico

La memoria del mantenimiento queda con un estado vigente breve, y todo lo anterior pasa sin cambios a `Mantenimiento/MEMORIA_HISTORIA_KIT.md`. Las reglas de mantenimiento registran cada cambio según su tipo. Nada cambia para los proyectos usuarios. Versión 3.0.0 sin cambio.

## 2026-10-17 — v3.0.0 — memoria con estado vigente, registro mínimo y delegaciones

Por qué MAYOR. Según la regla de numeración de CONTRIBUTING, cambia la forma de llevar estado y memoria: un proyecto con memoria larga o con el estado repetido en muchos documentos tiene que reorganizarse para cumplirla.

Qué cambia.

- Componente 04: la memoria empieza con un único estado vigente, que se reemplaza en cada cambio, con un tamaño máximo propuesto de unos 4 KB; lo fechado pasa a un archivo de historia. Una tabla dice dónde se registra cada tipo de cambio: una decisión, en decisiones, en la memoria y en el documento afectado, y el changelog la enlaza; la cobertura, solo en cierres de fase y adopciones. Se quita la obligación de recorrer todos los documentos que repiten un dato. Las instrucciones humanas van en decisiones y el registro de fuentes queda para fuentes citables. Delegaciones amplias por tema, vigentes hasta nuevo aviso, con oferta, publicación, gasto y terceros reservados. Git local como forma recomendada de conservar el historial.
- Componente 05: el archivo de reglas lleva solo reglas y una línea de estado con estado y decisión; la versión del kit, las versiones de entregables y los cortes van en la memoria. El bloque de reglas recoge lo anterior y las etiquetas de clasificación solo en evidencia.
- Componentes 03, 07 y 08 y métodos de organización, narrativa, capacidades y control de colaboración, alineados.
- Método de investigación: consultas públicas de solo lectura, sin cuenta y en volumen bajo, que se detienen ante credenciales o bloqueos; los resúmenes hechos por otro modelo no son evidencia.
- Módulo de sitios web: trampas conocidas del navegador. Método común: la trampa de saltos de línea en Windows y un índice de las demás.
- Adaptador de Claude Code: comando nuevo `/kit-reactivar`; `/kit-retomar` solo abre la sesión y sugiere reactivar si encuentra una pausa; los demás comandos siguen estas reglas.

Qué se conserva. Las reglas de permisos, pausa, autoridad, aceptación y nivel de modelo no cambian de sentido. Los módulos de dominio, el de migración y las fichas no cambian.

Qué hace un proyecto que la adopta. Con `/kit-adoptar`: dejar la línea de estado con estado y decisión, y pasar a la memoria la versión del kit, las versiones de entregables y los cortes que lleve el archivo de reglas; separar el estado vigente de la memoria y pasar lo fechado a un archivo de historia. Proponer, sin obligación, mover a decisiones las instrucciones humanas que estén en fuentes, sustituir por enlaces el estado repetido y adoptar Git local.

Cómo se comprobó y límites. Las observaciones vienen del trabajo real en un proyecto con trabajo avanzado, contrastadas en solo lectura con sus archivos; caso C-11. Las trampas de verificación no las reprodujo el mantenimiento. Enlaces locales y pruebas del adaptador y del inventario. No observado: ninguna regla ni comando de esta versión en uso. Autoría: Claude, por indicación humana.

## 2026-10-14 — regla de numeración de versiones, sin cambio metodológico

CONTRIBUTING fija cuándo sube cada número de la versión: MAYOR si un proyecto ya organizado tiene que reorganizarse, MENOR si se agrega o cambia una regla del núcleo o lo que un proyecto debe tener, PARCHE si se corrige una regla sin agregar obligaciones. Los comandos, herramientas y cambios editoriales no cambian la versión. Formaliza el criterio aplicado desde la 2.6.0; las versiones anteriores no se renumeran. Versión 2.7.0 sin cambio.

## 2026-10-14 — referencias de versión conciliadas, sin cambio metodológico

Cuatro cabeceras seguían citando la versión 2.6.0 tras integrar la 2.7.0: el README del módulo de migración, su anexo, el iniciador de traspaso y los perfiles de aplicación. Pasan a 2.7.0. CONTRIBUTING añade como comprobación de cierre de versión buscar el número anterior en todo lo vigente. Las ramas ya integradas se retiraron de GitHub y del equipo local. Versión 2.7.0 sin cambio.

## 2026-10-14 — v2.7.0 — nivel de modelo según la tarea

Qué cambia. El componente 05 suma la sección «Nivel de modelo según la tarea», con tres niveles sin nombres de producto: el más capaz para leer un proyecto entero y decidir, el intermedio para procedimientos acotados y para cerrar una sesión, el rápido para consultar. El bloque de reglas y la plantilla breve suman una regla: la IA dice qué nivel conviene solo si el modelo en uso es de otro, pregunta si se cambia y no cambia por su cuenta; al terminar sugiere el del paso siguiente. El adaptador de Claude Code suma `MODELOS.md`, la única tabla con nombres de modelos y cómo cambiarlos, y cada comando declara su nivel. El manual suma una sección de recomendaciones con la tabla por tarea y tres hábitos para ahorrar sesiones; el README la enlaza en una línea. El README y el manual se reescribieron en prosa clara y con sus secciones ordenadas, sin cambiar ninguna otra regla.

Qué hace un proyecto que la adopta. Si usa la plantilla breve, sumar su línea nueva; si usa el bloque completo, actualizarlo. Nada más.

Cómo se comprobó y límites. Documentación oficial de Claude Code consultada el 2026-10-14. Una recepción de prueba con el modelo intermedio, caso C-10, que llevó la recepción al nivel más capaz. Enlaces locales y pruebas del adaptador y del inventario. No observado: los comandos con su aviso de nivel en una sesión real. Autoría: Claude, por indicación humana.

## 2026-10-13 — MK-057 · el mantenimiento del kit adopta la 2.6.0, sin cambio metodológico

Las reglas de mantenimiento del repositorio llevan línea de estado, nombran el bloque de reglas del componente 05 y dejan de exigir en cada sesión las lecturas de la primera. No cambia nada para los proyectos usuarios. Versión 2.6.0 sin cambio.

## 2026-10-13 — MK-056 · inventario según Git, sin cambio metodológico

La herramienta de inventario suma `--segun-git`: en un proyecto con Git inventaría solo lo que Git no ignora y lista lo que dejó fuera. `/kit-recibir` y `/kit-revisar` la usan siempre; en un proyecto sin Git siguen excluyendo entornos y dependencias a mano. Versión 2.6.0 sin cambio.

## 2026-10-13 — v2.6.0 — un solo bloque de reglas, línea de estado y traspasos fuera del núcleo

Qué cambia. Las reglas de trabajo, que estaban copiadas en el iniciador 00, dos veces en el componente 01, en el 05, en el 06 y en parte en un método, quedan en un único [bloque de reglas](01_Inicio_Universal/05_AGENTS_PLANTILLA.md); los iniciadores y prompts lo nombran y piden pegarlo cuando la IA no puede leer archivos. El archivo de reglas de cada proyecto lleva una línea de estado con el estado, la decisión que lo sustenta y la versión del kit: ese dato se escribe ahí y en la memoria, y los demás documentos enlazan. Adoptar una versión actualiza el bloque de reglas del proyecto y esa línea, sin añadir una sección por adopción. El contenido de traspasos sale del prompt de reanudación, del checklist 07, del método común y del manual, y pasa al módulo de migración 1.3.0, cuyo README queda como ruta corta, con un [anexo](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/ANEXO_COPIA_Y_COORDINACION.md), un checklist, una guía de usuario y el protocolo MIG-T en archivos propios. Los perfiles de aplicación pasan a `04_Recursos_Reutilizables/Adaptadores/`, versión 0.6. El árbol de referencia del componente 03 suma `docs/07-evidencias/` y `prototypes/`. Los comandos del adaptador siguen estas reglas.

Qué se conserva. Ninguna regla de permisos, autoridad, pausa, memoria, cobertura o aceptación cambia de sentido: cambia dónde está escrita y cuántas veces. El texto movido al módulo de migración se trasladó completo, sin recortes. Los métodos y módulos de dominio y las fichas 01 a 10 no cambian.

Qué hace un proyecto que la adopta. Añadir la línea de estado a su archivo de reglas y registrar la versión ahí y en su memoria. Nada más es obligatorio. Fundir secciones acumuladas de adopciones anteriores y sustituir por enlaces las repeticiones del estado son mejoras que `/kit-adoptar` propone por separado.

Cómo se comprobó y límites. Enlaces locales, bloques y codificación de toda la documentación; pruebas del instalador, del inventario y de horas; contraste de tamaño entre el texto retirado y el trasladado. Fundamento: revisión integral y decisiones del responsable del 2026-10-13; detalle en MK-055 del registro. No observado: ningún iniciador ni comando de esta versión se ha usado todavía en una sesión real, y el pegado del bloque en un chat sin archivos no se probó. Autoría: Claude, por indicación humana.

## 2026-10-13 — MK-054 · revisión integral y lote de correcciones, sin cambio metodológico

El mantenimiento suma la revisión integral del kit, hecha con `/kit-revisar`, y aplica las correcciones chicas que propuso: siete comandos y horas por proyecto en los índices, una sección sobre los comandos en el manual, el perfil de Claude Code al día con lo observado, erratas, y la regla de reinstalar los comandos en CONTRIBUTING. `/kit-recibir` y `/kit-revisar` excluyen del inventario entornos, dependencias y perfiles. Los respaldos anteriores a Git se archivaron fuera de la carpeta del kit. Ninguna regla cambia. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-053 · documento de continuidad del mantenimiento, sin cambio metodológico

El mantenimiento suma un documento de continuidad con lo que solo constaba en la conversación desde la que se condujo: intención del responsable, decisiones y sus razones, errores y lo que enseñaron, estado de cada proyecto y cobertura real de lectura del kit. El roadmap pone como primera tarea leer el kit completo. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-052 · entrada propia del repositorio, sin cambio metodológico

El repositorio del kit suma `AGENTS.md` y `CLAUDE.md` en la raíz con las reglas de su mantenimiento: qué leer al iniciar, fuentes de verdad, permisos y cómo se cambia el kit. No es la plantilla para proyectos, que sigue en el componente 05. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-051 · casos reales, roadmap y ajustes de comandos, sin cambio metodológico

El mantenimiento suma una base de casos reales y un roadmap de mejoras pendientes con su evidencia. `/kit-adoptar` cubre el proyecto sin versión declarada y busca reglas de primera recepción que quedaron como permanentes. `/kit-recibir`, `/kit-pausar` y `/kit-retomar` cuidan que el estado del proyecto conste en los archivos que se cargan en cada sesión. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-050 · horas por proyecto, sin cambio metodológico

El adaptador de Claude Code suma `tiempo_por_proyecto.py`, que calcula el tiempo de trabajo con actividad por proyecto a partir de los registros de sesión de la aplicación, sin anotaciones manuales. `/kit-cierre` añade una línea por sesión a una bitácora del proyecto con lo hecho. Solo lee horas y carpetas, no el contenido de las conversaciones. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-049 · comando de revisión integral, sin cambio metodológico

El adaptador de Claude Code suma `/kit-revisar`: quien conduce un proyecto lee completo lo vigente, por partes, y deja una revisión escrita en el proyecto con cobertura, mapa, diferencias entre documentos y entregables, riesgos y preguntas. No corrige ni reescribe la memoria persistente. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-048 · `CLAUDE.md` de respaldo recomendado, sin cambio metodológico

El perfil de Claude Code recomienda en todos los proyectos un `CLAUDE.md` de una línea que importa `AGENTS.md`, como respaldo de la carga directa: cubre otras instalaciones, la primera sesión tras actualizar y la comprobación en `/memory`. No contiene reglas. `/kit-iniciar`, `/kit-recibir` y `/kit-adoptar` lo proponen y no reemplazan uno existente. La regla neutral del componente 05 no cambia. Versión 2.5.27 sin cambio.

## 2026-10-13 — MK-047 · identificadores de Git fuera de la prosa, sin cambio metodológico

La documentación vigente deja de copiar commits, números de solicitud de revisión y fechas de integración: se consultan en Git. Se retira la columna de último cambio de la tabla de módulos del README y CONTRIBUTING lo fija como regla, junto con integrar una versión en la rama principal antes de adoptarla en un proyecto. `/kit-adoptar` comprueba la rama del kit antes de proponer. Las entradas históricas conservan sus identificadores. Versión 2.5.27 sin cambio.

## 2026-10-12 — v2.5.27 — reglas breves y adaptador para Claude Code

Qué cambia. Nueva [plantilla 11](04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md): las reglas del componente 05 resumidas en una línea cada una, para aplicaciones que cargan `AGENTS.md` en cada sesión. Nuevo [adaptador para Claude Code](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md): seis comandos (`/kit-iniciar`, `/kit-adoptar`, `/kit-recibir`, `/kit-retomar`, `/kit-pausar`, `/kit-cierre`), su instalador y una regla que deniega la escritura en un proyecto pausado. El componente 08 admite ese refuerzo técnico de forma neutral y el perfil P-02 registra lo observado. El adaptador incluye además `accesos_directos.ps1`, que crea un acceso directo de VS Code por proyecto, y establece como regla de uso que cada proyecto se abre en su propia ventana.

Qué se conserva. El componente 05 completo sigue siendo la referencia; la plantilla breve no añade ni quita reglas y, si difieren, vale el 05. Los comandos no contienen reglas propias: remiten al núcleo. La pausa sigue dependiendo de la indicación humana y del acta. Módulo de migración 1.2.2 y criterios 0.5 sin cambio.

Cómo se comprobó y límites. Seis pruebas del instalador. Observado con Claude Code 2.1.296 en carpetas sintéticas: carga directa de `AGENTS.md`, carga por importación desde `CLAUDE.md` y rechazo de escritura con la regla de pausa. No observado: los comandos usados en una sesión interactiva sobre un proyecto real. Autoría: Claude, por indicación humana «iniciemos los ajustes». Detalle en MK-046 del registro.

## 2026-10-12 — v2.5.26 — herramienta de inventario, recorrido de lectura e iniciador único

Qué cambia. Se añade una [herramienta opcional](04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/README.md) que inventaría un proyecto por archivo, comprueba que cada uno tenga tratamiento y contrasta origen y destino por SHA-256; solo lee. La memoria, el relevo y el registro de mejoras del mantenimiento pasan a `Mantenimiento/`. Los iniciadores 00 y 01, el método común y el iniciador de traspaso piden leer del CHANGELOG solo la versión vigente y las entradas que afecten al encargo. El iniciador de traspaso queda con un único procedimiento de ocho pasos, dentro del bloque copiable, y deja de repetir literalmente el párrafo de contraste de alcance. Módulo de migración 1.2.2 por ese cambio. El componente 05 define el archivo de entrada por aplicación: `AGENTS.md` sigue siendo la fuente única y cada aplicación que no lo cargue sola recibe un adaptador que lo importa; el checklist 07 lo comprueba. El perfil de Claude Code se revalida contra su documentación oficial e incluye su adaptador.

Qué se conserva. Ninguna regla de permisos, pausa, autoridad, cobertura o aceptación cambia. Criterios 0.5 y perfiles sin modificar. El contenido de los tres registros movidos es el mismo; solo cambian su ubicación y los enlaces relativos.

Cómo se comprobó y límites. Pruebas de la herramienta, enlaces relativos y bloques de toda la documentación registrada, y una ejecución de solo lectura sobre un proyecto real; detalle en MK-045 del registro. Autoría: Claude, por indicación humana «hazlo». No es una prueba de traspaso: no se copió, recibió ni aceptó ningún proyecto. La deduplicación general de reglas y la división del módulo de migración quedan para después de un traspaso real observado.

## 2026-10-12 — v2.5.25 — consolidación de correcciones de Claude

R-01: contraste del encargo vigente explícito en 00/01/05/08. R-02: responsable humano neutral en 00/01/02. R-05: contenido y elaboración de la entrada definidos en 05 y relacionados con 03; entrada equivalente, sin extensión fija ni aprobación rutinaria, etapa 0 según información suficiente y no según archivos ausentes. R-07: correcciones editoriales delimitadas. R-06: párrafos anteriores del CHANGELOG conservados, validaciones explícitas reubicadas y atribuciones inciertas señaladas.

Autoría de correcciones: Claude; revisión y consolidación/publicación: Codex por indicación humana «hazlo». R-04 matizado sin modificación; R-03 condicionado a distribución no autorizada, sin anonimizar historia. Migración1.2.1/criterios0.5 conservados; referencias activas al kit actualizadas. Comprobaciones en MK-043/MP. No prueba real, corrección de consumidores ni publicación externa abierta. Las notas de MK-042 mantienen sus cortes históricos; la publicación de esta versión no cierra todos los hallazgos.


## 2026-10-12 — MK-042 · orden editorial del CHANGELOG, sin cambio metodológico

Se reubicaron en sus versiones las validaciones de 2.4.14, 2.5.0, 2.5.1 y 2.5.2 que estaban en la entrada 2.4.7. Se declaró el estado de la regla de diagramas sustituida por 2.4.8. Se corrigieron espacios entre palabra y versión (R-07, sin cambiar identificadores). Copia íntegra previa en `Historico/ANTES_CHANGELOG_R06_CLAUDE_2026-10-12/CHANGELOG.md` (SHA-256 e65e3683…c09). No se cambiaron versiones, fechas ni hechos; las atribuciones inciertas quedan pendientes.

## 2026-10-12 — MK-042 · relevo de mantenimiento, sin cambio metodológico

Entrada de continuidad para conducción/corrección por Claude, revisión externa propuesta con OpenCode/Big Pickle y orquestación humana. Hallazgos, discrepancias, fuentes, permisos y primera unidad persistidos en MP/registro; única escritura del kit y recepción pendiente. Conserva versión 2.5.24, fuentes e historial; no adopción formal de PMAM, ejecución de migración ni modificación de consumidores.

## 2026-10-12 — v2.5.24 — alcance vigente y verificación antes del inicio

MK-041 aplica los diez ajustes autorizados: mandato actual frente a selecciones heredadas, inventario del original con tratamiento de cada archivo, exclusiones justificadas, permisos por actor y condición de lanzamiento. Módulo 1.2.1 y criterios 0.5 refuerzan el recorrido existente hasta continuidad/recuperación; no crean otro flujo ni obligan a copiar secretos o toda la biblioteca.

Núcleo03/04/06/07, método común, iniciador, manual, contribución y registros conciliados. La recomendación de iniciar requiere inspección de archivos finales contra objetivo/inventario/fuentes, no una respuesta de otro chat. Catorce originales preservados; comprobaciones y publicación en MP/MK-041. Perfiles sin nueva investigación. No escritura en proyectos usuarios, transferencia o prueba en Claude.

## 2026-10-12 — v2.5.23 — transferencia y continuidad en destino

MK-040 aplica los nueve ajustes autorizados del diagnósticoMK-039. Módulo 1.2.0 conduce desde entrada/kit/fuentes a recepción, copia o acceso compartido autorizado, autoridad por materia y continuidad/recuperación del proyecto en destino. Roles, alcance completo/exclusiones, integridad previa y adaptaciones posteriores; snapshot distinto de espacio sucesor/coexistencia. Recepción documental sigue válida y no cierra por sí sola el flujo completo.

Núcleo03/04/06/07, método común, iniciador/criterios 0.4, README/manual/CONTRIBUTING y gobierno alineados. Catorce originales SHA-256 preservados; comprobación/publicación en MK-040. Perfiles conservan su corte de investigación. No paquetes de proyectos modificados, transferencia, pruebas en destino ni retoma; kit actualizado requiere adopción pertinente en cada encargo.

Integración comprobada: [PR25](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/25), commit a266aa45003b8b779c1e2b2f2b1d6de0530de681, 2026-10-12 17:36:12 UTC. Diagnóstico y ajustes incluidos; registro posterior localizable en Git. Límites y comprobaciones en MK-040, sin adopción automática ni flujo ejecutado en destino.

## 2026-10-12 — diagnóstico MK-039 · sin cambio de versión

Revisión del alcance de evaluación completa: metodología general y continuidad posterior prescritas; transición de copia/recepción a espacio operativo sucesor y criterios integrales requieren mayor articulación. Objetivo, contraste, corrección de conducción propia y propuesta pendiente registrados en MP/registro. No cambio de procedimientos, piloto, transferencia o adopción; kit 2.5.22/módulo 1.1.2 conservados.

## 2026-10-12 — v2.5.22 — entrada autónoma y control material de recepción

MK-038: iniciador del preparador distinto de entrada del receptor; contrato de especificación, recorrido parcial/instrucciones heredadas/metadatos, tres estados y fechas separadas, necesidad concreta de fuentes. Revisión sobre vista entregable sin chat/evaluador y control de formato de derivados; originales preservados. Preparación, acceso, comprensión y aceptación por criterio; modalidad confirmada o ensayo textual limitado y pendientes del corte frente a observaciones actuales. Prueba nueva sin ayuda esencial, fallos/seguimiento conservados.

Migración 1.1.2 y protocolo 0.3; perfiles no reconsultados ni aplicaciones probadas. Cabecera antigua del iniciador corregida y búsqueda transversal de referencias añadida a mantenimiento. Doce documentos, originales íntegros preservados; comprobación y publicación en MK-038. No cambios en piloto/proyectos ni recepción ejecutada.

Integración comprobada: [PR23](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/23), commit09401b6a9cc6590100f183173c1737704686acb3, 2026-10-12 15:39:41 UTC; registro posterior localizable en Git. Comprobación documental y límites en MK-038; publicación no equivale a adopción ni recepción.

## 2026-10-10 — v2.5.21 — organización y dinámica por proyecto

MK-037: componente 03 reúne recorrido desde propósito/material a funciones/ubicaciones, nombres/estados, relaciones de trabajo, contenido local/publicable y revisión. Método existente aporta ejemplos para documentación, software, web y bibliotecas; sustituye segundo árbol extenso sin imponer otro. Archivo/secciones o subdivisión según lectura/formatos/accesos/responsables, gobierno único y crecimiento fundamentado. GitHub opcional, con conjunto registrado, derechos/permiso y exclusiones comprobados; no despliegue automático.

README/manual, checklist07, índice y seis módulos enlazan regla común; tabla de versiones se concilia tras commit. Migración 1.1.1 conservada, cinco módulos sin versión propia referenciados al kit. Dieciséis originales íntegros preservados; comprobaciones en MK-037. Publicación/main pendientes; no adopciones ni cambios en proyectos usuarios.

## 2026-10-09 — índice de versiones de módulos · kit 2.5.20

MK-036: README principal muestra referencia vigente, versión propia cuando existe, fecha del último commit por módulo y enlace a esa revisión. Índice de módulos remite a esa tabla y CONTRIBUTING establece su conciliación al cambiar módulos o versión del kit. Migración 1.1.1; cinco módulos sin numeración independiente. Edición de índice, sin incremento de versión metodológica ni adopciones automáticas. Evidencia y publicación en registro MK-036.

## 2026-10-09 — v2.5.20 — adopción y cierre con evidencia

MK-035: control transversal de aplicación en núcleo 04, checklist07, método común y bloques copiables. Adoptar implica contrastar impactos, conciliar lo autorizado y comprobar requisitos frente a documentos finales; referencia adoptada no demuestra cumplimiento. Registrar requisito/localizador, artefacto/versión, comprobación, evidencia y resultado/efecto en gobierno existente. Cierre incorrecto se rectifica conservando historia. Migración v1.1.1 precisa separación entre guion entregable y respuestas del evaluador, incluida exposición por archivos/accesos previstos.

Quince documentos, sin código ni proyectos usuarios. Originales con SHA-256 preservados fuera de publicación; comprobaciones y límites en MK-035. Versión local preparada; publicación/main pendientes de evidencia. Recepción Claude y adopciones no acreditadas.

## 2026-10-08 — v2.5.19 — traspaso fundamentado por proyecto

MK-034 autorizado: revisar proyectos, no solo paquetes; suficiencia de lectura y profundización por dependencias, conflictos y cambios. Entrada particular conecta propósito/estado, decisiones y razones, autoridad, resultados/evidencia, trabajo parcial, dependencias y siguiente acción con fuentes/cortes/localizadores. Contrastar preparación antes de marcar listo para recepción; diagnóstico/MP del coordinador no acreditan todos los proyectos. Preparación, acceso, recepción y aceptación por objeto; receptor reconstruye y justifica desde fuentes. Destino no instalado no bloquea preparación neutral autorizada; aceptación conserva pausa y alcance.

Módulo v1.1.0 amplía un contrato compatible; base de perfiles v0.2 amplía MIG-T03/04/08/09 sin nueva consulta web ni pruebas instaladas. Iniciador, componentes 06/07, README/manual, memoria y registro alineados. Kit 2.5.19 mantiene estructura y decisiones; diez originales SHA-256 preservados fuera de publicación. Base main d3037df; rama traspaso-fundamentado-2.5.19. Publicación e integración autorizadas, pendientes hasta evidencia GitHub. No escritura en proyectos usuarios, migración ejecutada, transferencia, instalación ni adopción. Comprobación documental final y límites en MK-034.

Comprobación documental MK-034: 59 Markdown registrados, 256 enlaces locales con destino, bloques equilibrados, diez originales SHA-256 íntegros y encabezados anteriores conservados. Manual 21 secciones y módulo nueve pasos; diez cambios Markdown, sin código ni expedientes usuarios. Ocho situaciones contrastadas editorialmente contra criterios MIG-T y módulo; no recepción real ni eficacia garantizada. Detalle y límites en registro de mejoras.

## 2026-10-08 — v2.5.18 — identificación clara de la metodología aplicada

MK-033: kit por nombre/versión comprobada y condición local/publicada; módulos por nombre/versión propia/finalidad; métodos sin versión propia remiten al kit. Distinguir consultado, seleccionado y aplicado; comunicar selección inicial/cambios y conservarla en primera persistencia autorizada, sin repetir por respuesta ni inventar versiones. Iniciadores, núcleo, método común, acuerdo de módulos, README/manual y MP alineados. Migración v1.0.10; mantenimiento del kit declara su propia selección, sin ejecutar migración.

Base local 659ac34; corrección/registro local dentro de autorización vigente. Publicación de 2.5.15–18 pendiente; no adopciones ni escrituras en proyectos usuarios. Test aportado cubre declaraciones de lectura/inventario, no primera persistencia ni recepción probada. Comprobaciones en MK-033.

Comprobación MK-033, 2026-10-08: 254 enlaces locales con destino, bloques Markdown equilibrados, 16 originales SHA-256 íntegros y encabezados previos preservados; diferencias sin errores de espacios. Regla de identificación en cinco bloques copiables y AGENTS; matriz/MP/checklist concordantes y versiones locales kit 2.5.18/módulo 1.0.10 alineadas. Contraste editorial: método sin versión no recibe numeración inventada; módulo solo consultado no se etiqueta aplicado; núcleo suficiente no activa módulos; versión local no implica publicación/adopción en proyectos. No ejecución independiente del test ni escritura en expedientes usuarios. Commit local autorizado, publicación pendiente.

## Publicación del lote 2.5.15–18 — 2026-10-08

Felipe autoriza «hazla» en respuesta a subida pendiente. Rama identificacion-metodologica-2.5.18 subida y [PR13](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/13) abierta, base main d76aa544 y head 62b241774cdff986ce858f48eb66ecb3fdefea1d al abrir. Incluye cuatro commits metodológicos y 29 archivos Markdown. GitHub informa OPEN/MERGEABLE/CLEAN, sin checks automáticos configurados; no aceptación, recepción ni operación acreditadas. Integración de este lote en main pendiente.

README, memoria y cabecera migratoria actualizados con publicación efectiva; el registro posterior se suma a la misma rama/PR. Verificación previa: 254 enlaces locales con destino, bloques equilibrados y diferencias sin errores de espacios. Cinco originales de estos registros preservados en Historico/ANTES_REGISTRO_PUBLICACION_2_5_18_2026-10-08/ con SHA-256. No código, Historico, logs ni proyectos usuarios incluidos; pausas/adopciones conservadas. El lote publicado no crea tag/release ni sustituye por sí solo la versión integrada en main.

## Integración comprobada y autorización persistente de publicación — 2026-10-08

Felipe autoriza integrar en main y establece que esa autorización persiste para futuras actualizaciones del kit dentro del mantenimiento acordado, sin confirmaciones adicionales de subida/integración. Se mantienen comprobaciones y PR de CONTRIBUTING; no se traslada autoridad a proyectos usuarios ni a ejecución de migraciones, implementación o servicios.

[PR13](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/13) MERGED según GitHub, commit 7d1417747b67db08cea8391ae14c55608bec6a62; fecha 2026-10-09 01:14:51 UTC, correspondiente al 2026-10-08 local. Head revisado c0c67b3; main local sincronizado por avance directo. README, memoria y cabecera migratoria concilian corte 2.5.18 integrado; declaraciones previas de PR abierta/publicación pendiente describen sus cortes anteriores y se conservan como historial.

Registro de cierre se prepara en rama registro-integracion-2.5.18 y seguirá revisión/integración dentro de la autorización vigente. El historial Git identifica la revisión posterior; no aumenta versión metodológica por registrar publicación. Cinco originales íntegros en Historico/ANTES_REGISTRO_INTEGRACION_2_5_18_2026-10-08/ con SHA-256. Prueba completa del procedimiento en otra sesión/destino sigue pendiente; proyectos originales y pausas intactos.

## 2026-10-08 — v2.5.17 — memoria conectada al flujo completo

MK-032 autorizado: núcleo 04 establece protocolo obligatorio de primera persistencia, actualización ante cambios materiales, transiciones y recuperación desde fuentes. Archivo/sección responsable único, mínimo y guardado comprobable; permiso limitado no se amplía, solo lectura conserva persistencia pendiente. Regla en iniciadores/bloques y AGENTS, heredada por los seis módulos. Migración v1.0.9 con memoria propia del encargo coordinador, sin fusionar memorias/permisos originales. Comprobación del recorrido incluye documentos no editados; enlaces/huellas no acreditan coherencia. Manual y registros alineados; doce casos de contraste, sin afirmar ensayos de conducta realizados.

Base 75a41e0; preparación/registro local autorizados. Evidencia aportada y revisión documental en solo lectura motivan cambios, sin diagnosticar causas internas del modelo. No migración ejecutada ni escritura/adopciones en proyectos. Versiones 2.5.15–17 pendientes de publicación. Comprobaciones finales en MK-032.

Comprobación MK-032: 253 enlaces locales con destino, bloques equilibrados, 60 originales SHA-256 íntegros, cinco bloques copiables/AGENTS y seis módulos enlazados al protocolo; 29 documentos editados, encabezados anteriores conservados y diferencias sin errores de espacios. Contraste editorial de doce casos; no prueba real en otra IA ni ejecución técnica. Detalle y límites en registro/MP.

## 2026-10-08 — v2.5.16 — conducción transversal entre fases

MK-031 autorizado: continuidad comunicada en cada transición pertinente, con resultado/límites, siguiente acción concreta y condición de avance. Continuar dentro del permiso o pedir dato/decisión/alcance en la entrega, sin esperar «qué sigue». Método común/narrativa, 00, componentes 01–08, acuerdo común de módulos, seis README, iniciador migratorio v1.0.8, README/manual y registros alineados. Se corrige campo obligatorio general en 01, conservando adaptación final de instrucciones persistentes. Pausa/cierre, opinión, aceptación exigida y permisos por acción siguen independientes; no se activa toda la biblioteca.

Base local bedb4e0 (2.5.15), veinticuatro originales preservados con SHA-256. Preparación/commit local autorizados; publicación de 2.5.15–16 pendiente. Respuestas de prueba aportadas y documentos coordinadores consultados en solo lectura; no ensayo independiente de todos los módulos/plataformas. No eliminar chat/carpeta ni modificar proyectos por corregir el kit.

Comprobación documental MK-031, 2026-10-08: 233 enlaces locales con destino, bloques Markdown equilibrados, 24 originales SHA-256 íntegros y diferencias sin errores de espacios. Cinco bloques text copiables y plantilla AGENTS conservan la regla de transición; los seis módulos la enlazan/concretan. Secciones previas preservadas, manual conserva 21 secciones y módulo migratorio nueve pasos. Diez situaciones y seis ejemplos sectoriales contrastados editorialmente, sin prueba real del flujo corregido en otra sesión/proveedor ni ejecución de operaciones. Los 24 cambios son Markdown dentro del kit; no adopciones, eliminaciones ni escritura en proyectos usuarios.

## 2026-10-08 — v2.5.15 — recepción conducida por el iniciador

MK-030, autorizado por Felipe: activación por ruta equivalente al bloque copiado cuando se pide aplicar; lectura sola no amplía encargo. Iniciador migratorio v1.0.7 con secuencia numerada autónoma, campos progresivos, propósito declarado independiente de carpeta vacía, universo autorizado separado y recuperación de truncamientos requeridos. Regla común, entrada 00, componente 06, README y manual alineados. No exigir aplicación de destino para inventario neutral ni repetir recepción de cada proyecto desde el coordinador.

Diez originales preservados; base main local d76aa544958185802374b552ad5689842333ac84. Preparación local y commit dentro de autorización de mantenimiento; publicación de esta versión pendiente. Se contrastan reglas editorialmente, no recepción real en otra sesión. No cambios en proyectos usuarios, eliminación de carpetas, transferencias, instalación ni retomas.

Comprobación documental MK-030, 2026-10-08: 218 enlaces locales con destino, bloques Markdown equilibrados, diez originales SHA-256 íntegros y diferencias sin errores de espacios. Condiciones operativas dentro del bloque copiable comprobadas; manual conserva 21 secciones y módulo nueve pasos principales. Versiones y estados local/publicado contrastados. Ocho casos revisados editorialmente, sin ejecución de recepción en otra IA, comprobación visual ni cambios en proyectos usuarios. La respuesta aportada motiva el ajuste, no prueba por sí sola la causa ni el resultado de la corrección.

## 2026-10-08 — v2.5.14 — consolidación documental delimitada

Cierre de revisión MK-020–029 por cobertura explícita; estados de elaboración/comprobación/aceptación/entrega dentro de 00, ambos bloques 01 y AGENTS, matriz 02 alineada. Relación de módulo migratorio v1.0.6 con corte actual aclarada, sin cambio de modelo. Cartera consolidada con pendientes y responsables: recepción real/publicación/adopciones independientes. Diez originales preservados; base local ba7b18d, commit local autorizado, publicación pendiente. No auditoría universal, validación humana, operación o migración ejecutada.

Comprobación final MK-029, 2026-10-08: 211 enlaces locales con destino, bloques Markdown equilibrados y diferencias sin errores de espacios. Diez originales íntegros del cierre y 98 respaldos SHA-256 verificados en once lotes 2.5.7–14. Regla esencial comprobada dentro de 00, ambos bloques 01 y plantilla AGENTS; versiones de README/manual/MP alineadas, cierre del manual al final. Contraste de estado/cobertura/autoridad/prioridad/próximo paso; cartera consolidada sin eliminar sus antecedentes. Verificación documental, sin fragmentos internos nuevos, renderizado, comprensión con personas, ejecución técnica o recepción real en otra IA.

Publicación autorizada el 2026-10-08 mediante «publica»: lote 2.5.7–14, consolidación 02b1cc4, rama de revisión; subida y PR en preparación. Integración en main y recepción real pendientes. Cuatro originales previos a actualización preservados; sin cambio de versión metodológica por registro de publicación.

Resultado de publicación comprobado: rama subida y [PR11](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/11) abierta (2026-10-08), base main, sin conflictos informados ni checks automáticos configurados. Commit de preparación 15b76eb, consolidación 02b1cc4; registro final posterior. Integración en main y recepción real pendientes, fuentes/cortes históricos preservados.

Integración autorizada y comprobada: PR11 MERGED el 2026-10-08, commit ec5f260902186ca7a653dc195e4fe04c62c752f7; main local sincronizado. Registro de cierre alinea entradas/MP y conserva antecedentes, sin incremento de versión ni cambios en proyectos. Recepción real pendiente.

## 2026-10-08 — v2.5.13 — compatibilidad y recuperación delimitadas

Bloque C-14/C-15 autorizado: referencia prevista/observada del entorno y cambios que afectan evidencia; cadena de ensayo y niveles de recuperación/reversión por escenario. Referencias técnicas y ficha 10 alineadas, preservando límites del núcleo opcional. C-01/C-05 avanzan con alcance declarado; consolidación documental y recepción real pendientes. Ocho originales preservados; base local 29f375d, commit local autorizado, publicación pendiente. Sin cambios de scripts/huellas, ejecución de suites, instalación ni intervención en proyectos usuarios.

Comprobación MK-028, 2026-10-08: 210 enlaces locales con destino, bloques Markdown equilibrados, ocho originales SHA-256 íntegros y diferencias sin errores de espacios. Secciones previas conservadas y versión 2.5.13 alineada; ocho cambios exclusivamente Markdown, sin código/huellas técnicas editados. Contraste editorial de casos: cambio de intérprete requiere evidencia pertinente, copia íntegra no prueba restauración, simulación no acredita fallo físico, cambio editorial no invalida automáticamente pruebas operativas. No se ejecutaron suites, recuperaciones/reversiones reales, instalaciones ni pruebas en proyectos usuarios.

## 2026-10-08 — v2.5.12 — escenarios y evidencia de procesos

Bloque C-12/C-13 autorizado: recorridos habituales/alternativos/fallo y entrega entre responsables con condiciones, salida y resolución; distinguir descrito/propuesto/aprobado/uso declarado/observado por fragmento y versión. Ficha 04 ampliada proporcionalmente; métodos de diagramas y colaboración mantenidos tras contraste. C-01/C-05 avanzan, sin uso real acreditado. Siete originales preservados; base local 8f131a0, commit local autorizado, publicación pendiente. Sin entrevistas, automatización ni cambios en proyectos usuarios.

Comprobación MK-027, 2026-10-08: 207 enlaces locales con destino, bloques Markdown equilibrados, siete originales SHA-256 íntegros y diferencias sin errores de espacios. Secciones previas del módulo/ficha conservadas; entradas alineadas a 2.5.12. Contraste editorial de casos: devolución incompleta exige receptor y reingreso; espera tiene responsable/condición o pendiente visible; aprobación no prueba uso; uso declarado no acredita observación ni sustituye proceso aprobado. Revisión textual, sin diagramas renderizados, entrevistas, observación operacional ni automatización.

## 2026-10-08 — v2.5.11 — decisiones y validación web

Bloque C-10/C-11 autorizado: necesidad/evidencia a decisión de estructura y criterio pendiente, tareas con entrada directa/error/retorno y comprobación esperada/observada; accesibilidad inicial con referencias W3C/WAI y límites explícitos. README web y fichas 04/05 alineados; levantamiento mantenido tras revisión. C-01/C-05 avanzan en alcance web, sin eficacia o conformidad acreditadas. Diez originales preservados; base local e1bf148, commit local autorizado, publicación pendiente. No HTML nuevo, pruebas en proyectos ni retoma de usuarios pausados.

Comprobación MK-026, 2026-10-08: 205 enlaces locales con destino, bloques Markdown equilibrados, diez originales SHA-256 íntegros y diferencias sin errores de espacios. Secciones anteriores conservadas y versión 2.5.11 alineada. Contraste editorial de casos sintéticos: etiqueta observada queda candidata; vacío dibujado no demuestra búsqueda del motor; acceso/foco necesitan recorrido observado; controles iniciales no acreditan conformidad integral. Revisión textual y consulta de fuentes WAI, sin renderizar HTML, pruebas con personas, envío de formularios ni pruebas de tecnologías de apoyo.

## 2026-10-08 — v2.5.10 — incertidumbre y equivalencia de soluciones

Tercer bloque autorizado C-08/C-09: comparar por base de uso, requisitos necesarios y evidencia; distinguir alternativas incompletas o no equivalentes; expresar condiciones que pueden cambiar recomendación sin puntuaciones/probabilidades inventadas. Método de comparación y módulo de evaluación ampliados; fichas 07/08 alineadas, 09 mantenida tras contraste. C-01/C-05 avanzan en alcance definido. Nueve originales preservados; base anterior 450b884, commit local autorizado, publicación pendiente. No evaluación de productos reales, compra, ensayo ni cambios en proyectos usuarios.

Comprobación MK-025, 2026-10-08: 202 enlaces locales con destino, bloques Markdown equilibrados, nueve originales SHA-256 íntegros y diferencias sin errores de espacios. Secciones anteriores conservadas y versión 2.5.10 alineada en entradas. Contraste editorial de casos sintéticos: requisito pendiente no se compensa con menos pasos; subtotal sin componente obligatorio no es equivalente; condición de cambio no autoriza compra/ensayo; dato desconocido no se convierte en cero o probabilidad inventada. No se probaron productos, presupuestos reales, comprensión con personas ni eficacia de recomendaciones.

## 2026-10-08 — v2.5.9 — suficiencia y continuidad de entrega

Segundo bloque autorizado: salidas de investigación con dependencia/criterio, tratamiento de contradicciones y paso de fuentes a argumentos, impacto de cambios con evidencia vigente/histórica y control de derivados/exportaciones. Plantillas 01/02/06 ampliadas proporcionalmente; índice de recursos explica selección y cierre. Contraste de diez plantillas sin cambios innecesarios en las demás. C-03/04/06/07 aplicadas documentalmente; C-01/C-05 parciales; recepción real pendiente. Trece originales preservados, commit local autorizado y publicación pendiente. Base local anterior 3e8d484; sin cambios en proyectos usuarios.

Comprobación MK-024, 2026-10-08: 200 enlaces locales con destino, bloques Markdown equilibrados, trece originales SHA-256 íntegros y diferencias sin errores de espacios. Secciones previas de métodos/guía/plantillas conservadas y versión 2.5.9 alineada en entradas. Contraste editorial de ejemplos: referentes repetidos no acreditan eficacia; presentación sin evidencia no acredita aprobación; cambio documental no actualiza HTML por inferencia; PDF anterior no se entrega como derivado del corte nuevo. Revisión textual de reglas y referencias, sin renderizado, pruebas con personas ni recepción en otra IA.

## 2026-10-08 — v2.5.8 — cierre por resultado y recepción parcial

Primer bloque autorizado de mejoras: índice común concreta elaboración/comprobación/aceptación/entrega por resultado, pendientes y cambios de criterio. Migración v1.0.6 incorpora cobertura real de lectura, inaccesibles, pérdida de contexto y registro de piloto reutilizando MIG-T01–12. Condición esencial en bloques 06 e iniciador; checklist y entradas alineados. C-01 parcial; C-02/C-16 aplicadas documentalmente; C-17 preparación ampliada con recepción real pendiente. Diez originales íntegros respaldados; sin nuevas afirmaciones sobre plataformas, pruebas en destino ni cambios en proyectos. Registro local autorizado, publicación pendiente; base 2.5.7 en commit 459224e.

Comprobación MK-023, 2026-10-08: 196 enlaces locales con destino, bloques Markdown equilibrados, diez originales SHA-256 íntegros y diferencias sin errores de espacios. Condición de cobertura real presente dentro de los bloques copiables 06 e iniciador. Contraste textual de casos sintéticos: PDF sin revisión visual conserva criterio pendiente; proyecto pausado con anexo inaccesible no permite inferir decisión/retoma; recurso decorativo excluido no bloquea objeto textual; destino no disponible permite cerrar preparación acordada, no recepción real. Son comprobaciones editoriales de las reglas, no ejecución de piloto, revisión visual ni prueba de conducta.

## 2026-10-08 — v2.5.7 — edición y continuidad documental transversal

Edición autorizada sobre base 2.5.6 publicada: manual reordenado con cierre final, recorrido común antes de métodos específicos, iniciador agrupado y migración con procedimiento principal y controles complementarios. Regla existente reforzada para toda creación/actualización y crecimiento del conjunto documental, cualquiera sea formato o destino, sin exigir GitHub, otro módulo, plantillas o expedientes. Núcleo, guías, índices y registros alineados; bloques copiables conservan condiciones. Diecisiete originales íntegros en Historico/ANTES_EDICION_CONTINUIDAD_2_5_7_2026-10-08/. Preparación local, sin commit/publicación ni cambios/adopción en proyectos.

Comprobación final 2.5.7: 185 enlaces locales sin destinos faltantes; bloques Markdown equilibrados y diferencias sin errores de espacios. Diecisiete respaldos SHA-256 íntegros, 21 secciones del manual conservadas y nueve pasos principales de migración preservados. Regla comprobada en iniciador, ambos bloques del componente 01, plantilla AGENTS y componente 06. Revisión textual y de coherencia del alcance editado; no prueba de comprensión con personas, renderizado visual ni conducta en aplicaciones de destino.

Ampliación de mantenimiento del mismo lote local 2.5.7 — MK-021: memoria propia autorizada por Felipe para reunir corte, alcance y pendientes del kit, enlazada desde README y CONTRIBUTING. Registro de mejoras y changelog conservan sus funciones. Cuatro originales íntegros en Historico/ANTES_MEMORIA_PROPIA_KIT_2_5_7_2026-10-08/. No altera métodos, publica el lote ni modifica proyectos usuarios.

Comprobación MK-021 del 2026-10-08: 193 enlaces locales con destino, bloques Markdown equilibrados, cuatro respaldos SHA-256 íntegros y diferencias sin errores de espacios. Rama y HEAD locales contrastados con la memoria. Corte y permisos revisados en README, memoria y registros. Revisión documental; sin nueva consulta remota, renderizado, recepción en otra IA ni prueba de comprensión con personas.

Ampliación de mantenimiento 2.5.7 — MK-022: listado autorizado de 18 mejoras recomendables registrado con IDs, prioridad propuesta, base existente, documentos por revisar, esfuerzo y criterio candidato. C-01–17 no aprobadas para ejecución; C-18 seguimiento del mecanismo MP ya creado. Memoria y README conciliados; sin editar métodos, ejecutar piloto, publicar o modificar proyectos. Cuatro originales preservados en Historico/ANTES_CARTERA_MEJORAS_KIT_2_5_7_2026-10-08/.

Comprobación MK-022, 2026-10-08: 18 filas con IDs únicos C-01–18; 193 enlaces locales con destino y bloques Markdown equilibrados. Cuatro originales SHA-256 íntegros; diferencias sin errores de espacios y rama/base sin cambio. Contraste del corte, alcance y próximo paso entre memoria, README, registro y changelog. No se auditaron íntegramente las guías técnicas, ejecutaron candidatos/pilotos ni comprobó recepción en otra IA.

Registro local autorizado el 2026-10-08: lote 2.5.7 consolidado como unidad de commit local; publicación pendiente. Felipe autoriza comenzar mejoras documentales por bloques y registrar avances, sin activar migraciones ni modificar proyectos usuarios.

## 2026-10-08 — v2.5.6 — comprobación inicial reutilizable y publicación autorizada

Corrección humana: comprobar capacidades inicialmente y reutilizar evidencia en ejecuciones rutinarias; revisar solo diferencias por necesidad no cubierta, cambios, fallo o insuficiencia. Entradas copiables, método, checklist, manual y README conciliados. Diez originales preservados en Historico/ANTES_PUBLICACION_2_5_6_2026-10-08/. Felipe autoriza commits, publicación e integración en main del lote 2.5.2–2.5.6. Publicación mediante [PR10](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/10), commit de contenido c0a9d2c; estado efectivo de integración y commit final en Git/PR. Sin cambios en proyectos, pilotos o adopción automática.

Comprobación final del lote 2.5.6:179 enlaces locales sin destinos faltantes, bloques Markdown equilibrados y53 respaldos SHA-256 íntegros de los cinco lotes. git diff --check sin errores. Corrección de comprobación inicial presente en entradas copiables. Sin pruebas de conducta en otras aplicaciones ni cambios en proyectos.

## 2026-10-08 — v2.5.5 — capacidades iniciales y comprobación progresiva

Mejora transversal autorizada: declarar capacidades relevantes desde inicio/retoma antes de trabajo dependiente; distinguir disponibilidad, acceso comprobado y permiso humano. Comprobar requisitos específicos de tarea y actualizar solo por nuevas necesidades o cambios de entorno. Extracción/generación no acreditan visualización/operación/persistencia; alternativas y límites explícitos. Sin inventarios repetidos, pruebas ajenas ni escrituras de prueba automáticas. Método común, entradas copiables, agentes, matriz, MP, checklist, manual y registros alineados. Doce originales respaldados en Historico/ANTES_CAPACIDADES_PROGRESIVAS_2_5_5_2026-10-08/. Preparado localmente, sin commit/publicación ni aplicación a proyectos.

Comprobación documental 2.5.5: 179 enlaces locales sin destinos faltantes, bloques Markdown equilibrados y12 respaldos SHA-256 íntegros. Regla presente en iniciador, ambos bloques01, agentes y retoma06. Sin prueba de conducta, acceso a otra aplicación o capacidades operativas.

## 2026-10-08 — v2.5.4 — consolidación del recorrido universal

Corrección autorizada: entradas por modalidad/situación, etapa0 antes de lectura extensa cuando falta definición, selección desde índices vigentes y posibilidad sin módulo. Criterios comunes de estado en04, impedimentos separados y revisión excepcional autorizada durante pausa sin retoma. README/registro con corte vigente único; historial preservado, no reescrito. Recorrido en método existente y17 documentos correlacionados. Originales íntegros en Historico/ANTES_CONSOLIDACION_FLUJO_2_5_4_2026-10-08/. Preparado localmente sobre 2.5.3; sin commit/publicación ni adopción, proyectos/paquetes intactos. Contraste editorial de escenarios no acredita conducta de otra IA.

Comprobación final 2.5.4:175 enlaces locales sin destinos faltantes, bloques Markdown equilibrados y17 respaldos SHA-256 íntegros. Diferencias sin errores de formato. Referencias a cinco módulos conservadas únicamente en entradas históricas fechadas. Contraste editorial de recorridos, no prueba de comportamiento con otra aplicación.

## 2026-10-08 — v2.5.3 — control del estado en continuidad y traspaso

Mejora autorizada: criterios de ejecución/pausa/terminación/por confirmar, separación de proyecto/traspaso/vigencia, cierre de fase frente a global y revisión individual. Adopción y recepción no cambian estado; pausa/retoma requieren indicación humana y cierre criterios/aceptación aplicables. Módulo/iniciador/06/08/manual/README/registro correlacionados; fuentes e inventario sin duplicación. Ocho originales preservados en Historico/ANTES_CONTROL_ESTADOS_2_5_3_2026-10-08/. Preparación local sobre 2.5.2, sin commit/publicación ni cambios de proyectos o paquetes. Comprobación: 163 enlaces locales sin destinos faltantes, bloques Markdown equilibrados, ocho respaldos SHA-256 íntegros y diferencias sin errores de formato. Sin prueba de conducta o recepción real.

## 2026-10-08 — v2.5.2 — historial y vigencia de traspasos

Mejora autorizada: eventos recuperables con origen/destino/corte/cobertura/autoridad/evidencia; resultado histórico distinto de vigencia del paquete; traspasos sucesivos y receptores simultáneos sin activar coordinación. Depuración de preprocesos conserva originales y no autoriza eliminación. Módulo/iniciador/manual/README/registro correlacionados. Base 2.5.1 publicada por PR9 (1ab2051); mejora 2.5.2 local, sin publicación/adopción. Seis originales en Historico/ANTES_HISTORIAL_TRASPASOS_2_5_2_2026-10-08/. Sin cambios en proyectos o paquetes.

Reubicado desde la entrada 2.4.7 (MK-042, orden editorial):

Validación 2.5.2: 156 enlaces locales sin destinos faltantes, seis respaldos íntegrosSHA-256, bloques cercados balanceados y diferencias sin errores de espacios. Revisión documental, sin prueba de conducta/recepción o coordinación real.

## 2026-10-08 — v2.5.1 — precisión de traspaso

Corrección autorizada de lectura por modalidad, rutas/objetos, permisos humanos aplicables sin reiteración y recepción documental frente a capacidad operativa. Base 2.5.0 integrada por PR8 (c295ba8); notas anteriores de preparación son históricas. Ajuste 2.5.1 local, sin publicación. Seis originales preservados en Historico/ANTES_CORRECCIONES_TRASPASO_2_5_1_2026-10-08/. No proyectos modificados ni pilotos ejecutados.

Reubicado desde la entrada 2.4.7 (MK-042, orden editorial):

Validación 2.5.1: 155 enlaces locales sin rutas faltantes, seis respaldos íntegros y bloques Markdown balanceados. Revisión editorial de alcance y diferencias sin errores de espacios; sin prueba de aplicación destino.

Ampliación del ajuste 2.5.1 autorizada: controles aprendidos de prearmados (estados/autoridad, script antes de ejecución, integridad por nivel, fuente viva/snapshot/derivado y acuse). MK-015 registra fundamento y límites sin datos de casos. Conservados cuatro originales en Historico/ANTES_APRENDIZAJES_TRASPASO_2026-10-08/. El lote reúne correcciones previas autorizadas y estos aprendizajes para commit local; sin publicación ni adopción en proyectos.

Control 2.5.1 para commit local: 155 enlaces sin destinos faltantes, bloques cercados balanceados, cuatro nuevos respaldos íntegros y revisión de diferencias sin errores de espacios. No scripts de proyectos ejecutados, pilotos, consultas remotas nuevas o pruebas operativas. Estado: preparado y autorizado para commit local.

Ampliación autorizada del ajuste 2.5.1: universo elegido, selección y cobertura completa/parcial por proyecto, exclusiones/dependencias, coordinador condicionado, destino pendiente en inventario y piloto opcional. Integrado recorrido de ocho pasos y resultado inicial de inventario/diagnóstico, sin prometer piloto. Cinco originales preservados en Historico/ANTES_ALCANCE_PARCIAL_MIGRACION_2026-10-08/. Sin publicación, pilotos o cambios de proyectos.

## 2026-10-08 — v2.5.0 — módulo de migración y continuidad entre proveedores de IA

Nuevo módulo opcional: diagnóstico de paquetes, compatibilidad, correspondencia de instrucciones, recepción por capas, transferencia autorizada, piloto, aceptación y recuperación. Complementa06 sin sustituirlo. Enlaces en índice de módulos y README; MK-014 registra fundamento. Incremento menor por nueva capacidad metodológica compatible; sin ruptura del núcleo. Cinco originales respaldados en Historico/ANTES_MIGRACION_2_5_0_2026-10-08/. Preparación local, sin publicación o adopción; ningún proyecto retomado ni paquete modificado. Investigación oficial acotada, no revisión exhaustiva de prácticas ni prueba Claude.

Reubicado desde la entrada 2.4.7 (MK-042, orden editorial):

Validación 2.5.0: 148 enlaces locales sin destinos faltantes, cinco respaldos SHA-256 íntegros, revisión estática de permisos/cobertura y diferencias sin errores de espacios. Sin prueba de conducta o ejecución en aplicación receptora.

Ampliación del paquete 2.5.0: OpenCode incluido por indicación humana como plataforma a perfilar; documentación oficial consultada y diferencias de versiones declaradas. Sin instalación, perfil operativo probado, publicación o cambios en proyectos.

Ampliación 2.5.0 por investigación autorizada: base de conocimiento de aplicaciones con archivos/comandos, siete perfiles documentales (Microsoft Copilot condicionado), fuentes oficiales/localizadores y protocolo de comprobación candidato. Se separan producto/modelo, instrucciones/controles y entorno Windows/WSL/remoto. Sin prueba instalada ni actualización de paquetes de proyectos. Respaldo previo en Historico/ANTES_PERFILES_MIGRACION_2026-10-08/.

Control del corte ampliado 2.5.0: 149 enlaces locales sin rutas faltantes; tres respaldos íntegrosSHA-256 y revisión de diferencias sin errores de espacios. Investigación textual/documental; sin pilotos ni verificación visual/operativa de aplicaciones destino.

Consolidación autorizada 2.5.0: selección universal después de definición suficiente, iniciador opcional, recorrido por etapas y aceptación, referencias en06/índices/README/manual. Manual anterior 2.4.12 actualizado. Nueve originales conservados en Historico/ANTES_CONSOLIDACION_MIGRACION_2026-10-08/. Sin publicación, adopción en proyectos o pruebas reales de destino.

## 2026-10-08 — v2.4.14 — continuidad de campos, cobertura y pendientes

Preparación local autorizada: corte operativo sin cabeceras acumuladas, revisión de cuerpo/metadata, correspondencia de representaciones, niveles de comprobación y conciliación de pendientes. Refuerzo de MK-001/007 y registros existentes, sin nuevos expedientes ni adopción en proyectos pausados. Ocho originales respaldados con SHA-256 en Historico/ANTES_CONTINUIDAD_2_4_14_2026-10-08/. Sin publicación o integración; ver registro de mejoras para alcance y comprobaciones.

Reubicado desde la entrada 2.4.7 (MK-042, orden editorial):

Validación 2.4.14: 141 enlaces locales sin rutas faltantes, ocho respaldos SHA-256 íntegros y revisión de diferencias sin errores de espacios. Revisión documental; sin pruebas de conducta con IAs, comprensión con lectores, render o motores. No verificación remota nueva.

## 2026-10-06 — v2.4.13 — aprendizaje aplicado y controles prácticos

Por indicación humana se prepara un paquete de mejoras generalizables: puente entre investigación y propuesta, unidades verificables, modelo funcional de plataforma, anatomía de antecedentes visuales, control del corte vigente, temas emergentes, entrega progresiva y recursos operativos proporcionales. Se refuerzan métodos existentes sin imponer nuevos expedientes ni plataformas. Registro único de mejoras enlazado desde README y CONTRIBUTING.

Preparación en rama local de revisión; no integración en main ni publicación. Sin cambios o adopción en proyectos pausados. Respaldo byte a byte con manifiesto SHA-256 en Historico/ANTES_APRENDIZAJE_2_4_13_2026-10-06/. Validación documental: 141 enlaces locales sin rutas faltantes, 7 respaldos SHA-256 íntegros y git diff --check sin errores. Sin prueba de conducta con IAs, usuarios o motores de tienda.

## 2026-10-06 — v2.4.12 — iniciativa propositiva sin ejecución automática

Por autorización de Felipe se explicita que la IA identifica mejoras relevantes, las fundamenta y las presenta para conversación y ajuste. Cada mejora nueva permanece propuesta hasta autorización humana explícita de acción y alcance; no sustituye acuerdos ni se disfraza como paso rutinario. El encargo vigente continúa salvo pausa o dependencia concreta. Se correlacionan control transversal, iniciadores, agentes, checklist, README y manual. No se requieren sugerencias por cuota ni aprobaciones repetidas para pasos ya autorizados.

Respaldo con SHA-256 en `Historico/ANTES_MEJORAS_PROPUESTAS_2026-10-06/`. Alcance documental del kit; sin cambios al código ni otros proyectos. Publicación mediante PR; integración en main requiere autorización correspondiente.

Validación v2.4.12: 139 enlaces locales sin rutas faltantes, 9 respaldos íntegros y regla presente en los cuatro bloques copiables y agentes. Revisión de coherencia documental; sin pruebas de conducta con otras IAs.

## 2026-10-06 — v2.4.11 — narrativa y continuidad de lectura

Por encargo de Felipe se revisan narrativa y recorrido de los textos del kit. La guía de informes ya incluía hilo conductor; se preserva y enlaza con un método transversal nuevo para respuestas, informes y lectura entre archivos, sin imponer fórmula única. Reglas breves se integran en inicio, retoma y agentes; módulo documental, checklist, ficha de contenidos, README y manual quedan correlacionados. Se agrupan métodos en su índice y se desplaza el alcance del manual al cierre, después de sus orientaciones prácticas. Revisión editorial y validación de comprensión con personas se distinguen. No se eliminan fundamentos ni historial.

Respaldo previo y manifiesto en `Historico/ANTES_NARRATIVA_2026-10-06/`. Alcance documental del kit; sin cambios en proyectos externos o código técnico. Publicación mediante PR; integración en main requiere aprobación correspondiente.

Validación v2.4.11: 54 Markdown activos y 139 enlaces locales sin rutas faltantes; 12 respaldos SHA-256 íntegros y regla presente en los cuatro bloques copiables y plantilla de agentes. Revisión editorial del recorrido de entrada, índice de métodos, manual y guía documental; sin validación con lectores reales ni prueba de conducta con otras IAs.

## 2026-10-06 — v2.4.10 — bandeja inicial de aportes y autoridad explícita

Integración autorizada de una ubicación única para aportes del usuario, prevista en recepción y habilitada con la primera organización documental autorizada, incluso sin aportes. Se reutiliza una equivalente existente y se comunica su ruta. README y registro permiten preservar originales, clasificar intención/autoridad y enlazar análisis. Los aportes no son reglas ni decisiones por defecto; solo el responsable humano delimita autoridad explícita, sin atribuir ese poder a la IA orquestadora. Se correlacionan README de orientación, manual, estructura, iniciadores, agentes, matriz, memoria, checklist y análisis de fuentes. Sin creación de bandejas en otros proyectos ni modificación de un proyecto web.

Respaldo SHA-256 en `Historico/ANTES_APORTES_USUARIO_2026-10-06/`. Publicación del kit mediante rama y PR conforme a la instrucción de mantener GitHub actualizado; integración en main sujeta a autorización correspondiente.

Validación v2.4.10: 131 enlaces locales sin rutas faltantes, 12 respaldos íntegros y regla correlacionada en iniciador, dos bloques de inicio, retoma y agentes. Revisión documental; no prueba de comportamiento con otras IAs ni creación en proyectos externos.

## 2026-10-06 — sincronización GitHub de v2.4.9

Felipe autoriza mantener GitHub actualizado. Se prepara publicación e integración de los ajustes locales v2.4.8 y v2.4.9 mediante rama y solicitud de revisión. Esta autorización posterior amplía el alcance de publicación descrito en las entradas anteriores; sus límites históricos se conservan. Sin cambios al código técnico ni a un proyecto web.

## 2026-10-06 — v2.4.9 — selección y continuidad proporcional de módulos

Revisión autorizada de activación, aceptación, integración, proporcionalidad y continuidad. La organización compartida existente se conserva. Se añade acuerdo común en el índice de módulos y enlaces desde los cinco módulos; se distinguen pasos sugeridos de entregables acordados, se condicionan costos y planificación operativa al encargo y se aclara permiso de escritura en checkpoints. Matriz, memoria, checklist, índice de métodos, plantillas y manual se correlacionan. El cambio de módulo revisa impactos y evidencia sin reiniciar recepción ni duplicar expedientes. No se incorporan casos, compañías ni decisiones de otros proyectos a las guías.

Respaldo previo con manifiesto SHA-256 en `Historico/ANTES_REVISION_MODULOS_2026-10-06/`. Cambios anteriores conservados. Alcance documental local; sin publicación, instalación ni modificación de un proyecto web.

Validación de v2.4.9: 53 Markdown activos, 129 enlaces locales sin rutas faltantes, 15 respaldos íntegros comprobados por SHA-256 y comparación Git sin errores de formato. Los cinco módulos enlazan el acuerdo común; revisión semántica de selección, aceptación, proporcionalidad, registros compartidos y cambios de módulo. Sin pruebas de comportamiento con otras IAs ni ejecución del código técnico.

## 2026-10-06 — v2.4.8 — representaciones según necesidad y acuerdo

Por instrucción explícita de Felipe, se sustituye la obligación universal de diagramas por evaluación y propuesta del orquestador al definir entregables o detectar mayor complejidad. Los módulos orientan formatos; ampliaciones esperan aprobación y autorizaciones vigentes no se consultan de nuevo. Se correlacionan iniciadores, plantilla de agentes, checklist, capacidades, métodos, módulos web/procesos/soluciones, revisión documental, fichas y manual. La etapa 0 y solicitudes de opinión no activan producción automática. La aceptación visual corresponde únicamente a criterios acordados y no acredita pruebas operativas.

Se preserva el registro anterior de la regla obligatoria como antecedente sustituido, junto con los cambios previos ajenos a esta corrección. Respaldo previo con manifiesto SHA-256 en `Historico/ANTES_REPRESENTACIONES_ACORDADAS_2026-10-06/`. Alcance: documentación local del kit; no modifica un proyecto web ni autoriza publicación o integración en GitHub.

Validación de v2.4.8: 53 Markdown activos revisados por enlaces, 120 enlaces locales sin rutas faltantes, 19 respaldos verificados contra SHA-256 y comparación Git sin errores de formato. Regla presente en los cuatro bloques copiables de inicio/retoma y plantilla de agentes; obligación universal sustituida en las seis ubicaciones afectadas. No se ejecutaron pruebas de comportamiento con otras IAs ni validaciones operativas de proyectos.

## 2026-10-06 — corrección integral del requisito de diagramas

Estado: antecedente sustituido por la entrada v2.4.8 (superior); no es regla vigente. Esta entrada no tenía versión asignada y no se le asigna una en esta reordenación.

Por instrucción del usuario, se exige presentar estructuras propuestas mediante diagramas visibles. Se corrige la sustitución por texto y se conecta la regla con estructura base, evaluación, revisión editorial y fichas 08 y 10. Se exige cobertura de alternativas, operación y recuperación pertinentes, coherencia presupuestaria y comprobación antes del cierre. Se preservan cambios previos y versión vigente del kit. Siete archivos anteriores conservados con manifiesto SHA-256 en `Historico/ANTES_REGLA_DIAGRAMAS_2026-10-06/`. Sin datos del caso ni modificación de proyectos cerrados.

Validación: 116 enlaces locales sin rutas faltantes y siete respaldos comprobados; coherencia de las seis guías y fichas revisada. No se generaron ni certificaron visualmente informes de proyectos.

## 2026-10-05 — versión 2.4, autonomía de la referencia técnica

Corrección autorizada: enlaces hacia otro proyecto no cumplían la autonomía exigida. Snapshot interno de núcleo PowerShell, cinco suites, verificador sin descargas y procedencia/huellas incluidos. Asesor y capacidades acopladas excluidos. Adaptadas rutas de logs y agregador; corregida resolución de rutas predeterminadas tras fallo de primera ejecución. Validación aislada final: 14 scripts con sintaxis/BOM correctos y cinco suites correctas. Enlaces internos, sin port Python ni cambios de origen. Límites de simulación y pruebas del equipo principal conservados.

## 2026-10-05 — versión 2.3.1, referencias técnicas y límites

Ampliación autorizada: guía conectada al núcleo ejecutable existente, funciones y pruebas asociadas, ejemplos comentados en su fuente y adaptación a otros lenguajes. No se duplican scripts ni se crea un port Python. Referencia Windows opcional; enlaces externos dependen de la distribución local. Simulación, cobertura parcial y validaciones reales pendientes permanecen explícitas. Comprobación documental conjunta: 42 Markdown vigentes del kit y mapa de origen, 107 enlaces locales válidos, cero rotos. No se ejecutó regresión ni instalación.

## 2026-10-05 — versión 2.3, montaje y mantenimiento recuperable

Autorización: incorporación solicitada después de un cruce documental y discusión de alcance. La intervención anterior fue revertida; esta entrega aplica únicamente la propuesta posterior aprobada.

- Añadido módulo seleccionable de instalación, configuración y mantenimiento recuperable: inventario, verificación por niveles, diagnóstico, reparación, estado, reanudación, propiedad y reversión.
- Complementado el método existente de continuidad con checkpoints, vínculo hasta implementación y nivel/entorno de evidencia; reglas de agentes alineadas.
- Reutilizadas las fichas 08 y 10, sin crear nuevas plantillas ni un método completo de desarrollo de software.
- Actualizados versión, navegación y selector del iniciador.

Los criterios requieren validación en cada entorno; no presentan simulaciones como operación real. No se transfieren código, marcas, hardware ni datos particulares. No actualiza automáticamente proyectos existentes ni autoriza instalaciones. Verificación documental: 41 Markdown vigentes, 57 enlaces locales comprobados, cero rotos y versión 2.3 visible. No se realizaron instalaciones ni pruebas operativas.

## 2026-10-05 — versión 2.2, controles de coherencia y cierre

Autorización: el usuario pidió incorporar los cinco refuerzos propuestos. Se conservan ocho archivos anteriores en `Historico/ANTES_CONTROLES_EVALUACION_2026-10-05/`, con manifiesto SHA-256.

- Control de requisitos sustituidos y revisión de efectos en documentos, gráficos, costos y pruebas.
- Trazabilidad de requisito, evidencia, configuración, partida y aceptación en la ficha existente.
- Explicación de factores de costo y consecuencias de variantes, separando precio y alcance.
- Corte único de entrega con versiones compatibles, verificaciones y pendientes explícitos.
- Aprendizajes convertidos en reglas preventivas verificables, sin trasladar información del caso ni imponer preferencias universales.

Se refuerzan recursos existentes sin añadir plantillas ni modificar proyectos cerrados. No se han anonimizado registros o respaldos históricos anteriores. Validación: 50 enlaces locales vigentes comprobados sin rutas faltantes; ocho respaldos verificados contra el manifiesto SHA-256. Las seis guías y fichas reforzadas no incluyen nombres, marcas ni precios del caso. Revisión estructural de los cambios realizada; no se generaron archivos de presentación para revisión visual.

## 2026-10-05 — versión 2.1, evaluación de productos y entrega documental

Autorización: Felipe pidió integrar el módulo, recursos y guía editorial propuestos. Se conservaron los siete archivos modificados en `Historico/ANTES_MODULO_PRODUCTOS_2026-10-05/`, con manifiesto SHA-256.

- Añadido módulo Evaluacion_de_Productos_y_Soluciones, conectado a investigación, fuentes, comparación y diagramas existentes.
- Añadida guía de lectura completa y revisión visual al módulo documental.
- Añadidas cuatro plantillas neutrales: producto/evidencia, configuración/operación, presupuesto por solución e implementación/aceptación.
- Actualizados README, selector de módulos, iniciador y recursos. Se conserva el núcleo universal y no se obliga a utilizar las fichas en todos los proyectos.
- Separados costos completos/parciales, opcionales, importación, servicios recurrentes, horas efectivas y pruebas propuestas/realizadas.
- No se trasladan marcas, precios, información empresarial ni decisiones del caso de origen. No se modifica el proyecto cerrado ni se ejecuta ninguna compra o implementación.

Validación: comprobados los 49 enlaces locales de los documentos vigentes, sin rutas faltantes; verificados los siete respaldos contra su manifiesto SHA-256. La integración afecta futuras instancias; no actualiza automáticamente proyectos existentes.

## 2026-10-05 — revisión de iniciación y continuidad

Autorización: Felipe pidió aplicar los ajustes recomendados al kit. Se conservaron los ocho documentos originales en `Historico/` con manifiesto SHA-256.

- Unificado el arranque en diagnóstico sin escritura y recepción documental autorizada.
- Incorporada autoridad por materia, declaraciones humanas y registro de candidatos.
- Reforzada memoria con corte vigente, historial íntegro y fundamentos.
- Añadidas revisiones de coherencia y estructura adaptable al crecimiento.
- Diferenciadas autorizaciones de exploración, documentación, prototipo e implementación.
- Aclarado cierre por criterios con transferencia explícita de pendientes no bloqueantes.
- Ajustada reanudación para repetir pruebas según cambios, vigencia o riesgo.
- Añadida plantilla 08 de pausa, auditoría de continuidad y retoma.

Aplicación: estas mejoras rigen futuras instancias del kit; no actualizan automáticamente proyectos existentes. Un proyecto web permanece pausado y no fue modificado en esta revisión.

## 2026-10-05 — iniciador listo para copiar

A petición de Felipe, añadido `00_INICIADOR_PARA_ORQUESTADOR.md` con un mensaje completo para iniciar la recepción de un proyecto indicando su ruta. README actualizado como acceso principal. Aclarado que Historico es consultable para trazabilidad y recuperación, aunque no constituye instrucciones vigentes. No se modifica el respaldo anterior ni ningún otro proyecto.

## 2026-10-05 — guía transversal de experiencia

Por encargo de Felipe, incorporada `Guias_Complementarias/`: índice, seis módulos metodológicos, caso documentado de un proyecto web y seis plantillas prácticas con su índice. Se aborda levantamiento sin contenido, investigación con propósito, documentos extensos, diagramas, HTML, validación, estructura adaptable y continuidad. Se distingue portabilidad del método de capacidades de cada aplicación de IA. README e iniciador enlazan la consulta opcional. Un proyecto web fue consultado en solo lectura, conserva pausa y no se modificó. No se realizó nueva investigación web ni se certificaron resultados del portal.

## 2026-10-05 — neutralización de guías complementarias

Por instrucción de Felipe, retirados del conjunto vigente el caso particular y su manifiesto de fuentes externas. Eliminadas referencias de origen y ejemplos numéricos heredados; índice, README e iniciador actualizados para uso neutral. El estado previo se conserva únicamente en Historico, fuera del recorrido de las guías. Los módulos mantienen métodos generales de investigación, navegación, análisis, diagramas y prototipos sin identificar organizaciones o sitios reales. No se modifica ningún proyecto ajeno al kit.

## 2026-10-05 — versión 2.0, separación funcional

Por instrucción de Felipe, reorganizado el núcleo en 01_Inicio_Universal, métodos en 02_Metodos_Transversales, módulos en 03_Modulos_Especializados y plantillas en 04_Recursos_Reutilizables. Separadas secciones de investigación general y levantamiento web; diagramas generales y arquitectura web. Añadidas guías breves documentales y de procesos, selección por necesidad y comparación transversal. Retirada Guias_Complementarias como ubicación vigente. Actualizados iniciador, README y referencias del núcleo; respaldo íntegro previo en Historico. No modifica otros proyectos.

## 2026-10-05 — versión 2.4.1, neutralidad y distribución

Corrección solicitada por Felipe: separadas atribuciones históricas en metadatos del recurso técnico; retiradas de instrucciones generales las referencias a personas y pendientes particulares. Aclaradas distribución completa y selección con dependencias, índice propio y comprobación de enlaces. Tabla principal de recursos actualizada para incluir código y pruebas. Preservados registros de procedencia, atribuciones y respaldo íntegro. No se modifica código ni se ejecutan suites; revisión documental y de enlaces únicamente. No se modifican otros proyectos.

## 2026-10-05 — versión 2.4.2, coherencia de instrucciones

Correcciones solicitadas tras auditoría: regla de datos delimita secretos y sensibilidad permitiendo documentación legítima; los dos bloques del prompt universal incluyen sus condiciones de autoridad, historial, pausa, evidencia y cierre. Iniciador incorpora declaración de capacidades y tratamiento de información. Ejemplos transversales equilibrados entre documentos, procesos, sistemas e interfaces. Checklist reforzado con controles de bloques copiables y coherencia, sin confundirlos con enlaces o integridad. Respaldo previo de diez documentos; código sin cambios y sin ejecutar regresiones o instaladores. Los métodos son neutrales, sin datos de proyectos particulares.

## 2026-10-05 — versión 2.4.3, organización por módulo

Por encargo de Felipe, los cinco módulos incluyen resultados, árbol candidato, condiciones de creación y reglas para registros compartidos. Núcleo de estructura incorpora integración y mapa único de ubicación; matriz, checklist, selector e iniciador alineados. Se distinguen expediente, datos, prototipo, código, evidencia y entrega, evitando carpetas vacías y gobierno duplicado. Respaldo previo de doce documentos. No se crean carpetas en proyectos ni se modifica o ejecuta código de referencia.

## 2026-10-05 — versión 2.4.4, estructura propia y evolutiva

Aclaración de Felipe incorporada: la estructura se refiere al árbol organizacional completo de cada proyecto, adaptado al alcance, no solo a ubicaciones por módulo. Recepción, prompts, matriz, reglas, MP y checklist alineados. Definidos disparadores de revisión por crecimiento de contenidos/relaciones e hitos, criterio de mantener o ajustar, protección de fuentes y comprobación de rutas. Organización se crea progresivamente con autorización; no se reorganiza ningún proyecto existente. Respaldo previo de nueve documentos, sin cambios al código.

## 2026-10-05 — preparación de repositorio GitHub

Por solicitud de Felipe, añadidas exclusiones, atributos Git, guía de colaboración, política de seguridad y plantillas de incidencias/revisión. Iniciador portátil con ruta del kit editable. Respaldo previo local conservado y excluido de Git. No se añade licencia sin confirmar derechos ni ejecución automática. No se ejecuta código ni se publica en esta preparación; cuenta/visibilidad remotas pendientes.

## 2026-10-05 — repositorio privado creado

Felipe confirmó cuenta y visibilidad privada. Creado kit-universal-inicio-proyectos-ia con rama main y contenido vigente. Historico, logs y temporales excluidos. Identidad Git local basada en la cuenta autorizada y correo noreply público de GitHub; no cambia configuración global. Recursos de colaboración incluidos, sin CI ni ejecución del núcleo. Licencia de redistribución abierta permanece pendiente.

## 2026-10-05 — portada explicativa de GitHub

Por observación de Felipe, reescrito README para explicar propósito, problemas abordados, inicio práctico, resultados de recepción, ocho componentes, métodos, cinco módulos, ejemplos neutros, diez plantillas, estructura evolutiva y continuidad. Conservados límites de evidencia, autorizaciones y derechos. Se mantiene versión metodológica 2.4.4: cambio editorial de presentación, sin modificación de métodos o código. Respaldo local previo excluido de Git.

Corrección de selección de portada: GitHub priorizaba el README breve dentro de .github. Renombrado a COLABORACION.md para que la portada efectiva sea README.md de raíz; conservar documentación de colaboración sin competir como entrada principal.

## 2026-10-05 — versión 2.4.5, correlación de iniciadores

Revisión cruzada solicitada por Felipe: iniciador respeta reglas del proyecto y consulta módulos pertinentes durante recepción, antes de presentar árbol. Prompt de inicio alineado; plantilla AGENTS exige resolver versión y rutas de referencia/pausa al instanciarla. Bloque breve de reanudación incluye contraste del esquema propio frente al árbol real, crecimiento y conservación de historial. README actualizado. Se mantienen recepción sin escritura, límites de autorización y selección opcional. Respaldo de seis archivos; sin cambios ni ejecución del código.

## 2026-10-05 — versión 2.4.6, definición previa al diagnóstico

Primer uso evidenció una respuesta sobredimensionada ante carpeta vacía y propósito desconocido. Incorporada etapa 0: comprobación breve y pregunta sobre objeto, destinatarios y primer resultado, sin módulos, árbol detallado ni solicitud de crear documentación. Definición suficiente habilita diagnóstico completo; detalles secundarios pueden permanecer pendientes. Alineados iniciador, prompt, AGENTS, matriz, estructura, checklist y portada. No se impone una fase documental por defecto. Respaldo de nueve documentos; sin datos del caso, cambios de código ni escritura en proyectos ajenos.

## 2026-10-06 — versión 2.4.7, control de colaboración y manual

Solicitud de Felipe: impedir que una opinión o idea se convierta en desarrollo autónomo antes del acuerdo. Incorporadas modalidades de conversación, investigación, documentación y ejecución; alcances independientes o conjuntos; autoridad humana y persistencia de permisos delimitados. Reglas dentro del iniciador, dos prompts universales, reanudación y AGENTS. Matriz, MP y checklist alineados. Añadido manual neutral con ejemplos de solicitudes, acuerdos, correcciones, organización y evidencia; método transversal enlazado. Respaldo de once documentos. Sin modificación de scripts ni pruebas operativas. No se incorpora la información particular de la conversación usada para detectar la necesidad.

Nota editorial (MK-042): las validaciones y ampliaciones de 2.4.14, 2.5.0, 2.5.1 y 2.5.2 que se habían añadido a esta entrada se reubicaron en sus versiones; su texto no cambió. Las dos que no identifican versión quedan aquí como atribución pendiente.

[Atribución pendiente: sin versión explícita en el texto.] Validación del conjunto consolidado: 155 enlaces locales sin destinos faltantes, bloques cercados Markdown balanceados y nueve respaldos íntegrosSHA-256. Revisión documental/de límites; sin pruebas de conducta, lectores o aplicación destino. Revisión de diferencias sin errores de espacios.

[Atribución pendiente: sin versión explícita en el texto.] Comprobación de alcance ampliado: 155 enlaces locales sin faltantes, cinco respaldos íntegros y bloques Markdown balanceados; diferencias sin errores de espacios. Revisión documental, no piloto ni prueba de conducta.

## Integración comprobada de 2.5.19 — 2026-10-08

Publicación e integración realizadas dentro de autorización permanente de Felipe, con rama y revisión según CONTRIBUTING. Commit metodológico 0c7f2f4054cb4f23d1c07a05a3ded797268d754e, [PR15](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/15) MERGED, merge 4628c22cfd1045d8391cf8a4da61944e1fd50769, 2026-10-09 02:06:18 UTC (2026-10-08 local). Antes de integrar: OPEN/MERGEABLE/CLEAN y sin checks automáticos configurados; estas condiciones no sustituyen validación documental. Main local sincronizado por avance directo. Sin tag/release ni adopciones automáticas.

Registro de cierre en rama registro-integracion-2.5.19, con cinco originales SHA-256 íntegros en Historico/ANTES_REGISTRO_INTEGRACION_2_5_19_2026-10-08/, no publicados. Alinea README, memoria y cabeceras con el estado comprobado; no incrementa versión metodológica ni altera controles. Su commit/integración posterior se localizan en Git, sin insertar la propia huella en el documento. Notas de preparación del mismo lote conservan su corte histórico. Recepción real, recuperación en otra sesión y adopciones por proyecto siguen pendientes; no escritura en coordinador/proyectos ni retoma.

## Integración comprobada de 2.5.20 — 2026-10-09

[PR17](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/17) MERGED, commit f6cf00e19fabec9cf03aa6e6b046755748107e95, 2026-10-09 13:58:24 UTC. Commit metodológico ae134e786f57215da649d7664d1c3c576218f2e9; antes de integrar: OPEN/MERGEABLE/CLEAN y sin checks automáticos configurados. Main local sincronizado por avance directo dentro de autorización permanente. Sin tag/release ni adopciones automáticas.

Notas anteriores de preparación/publicación pendiente describen sus cortes previos. Registro de cierre en rama registro-integracion-2.5.20; cinco originales preservados con SHA-256, excluidos de publicación. Resultado de integración de este registro se localiza en Git. No se modifican otros proyectos; siguiente acción en chat responsable: adopción, conciliación y comprobación de los documentos afectados. Recepción Claude y aceptación siguen pendientes.

## Publicación del índice MK-036 — 2026-10-09

[PR19](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/19) MERGED, commit 715186ab691efa8e402e1554bfd8a6fc7a1f28c8, 2026-10-10 01:47:51 UTC / 2026-10-09 local. Main local sincronizado; estado previo OPEN/MERGEABLE/CLEAN, seis archivos y sin checks automáticos configurados. Tabla contrastada con seis README y Git; 259 destinos locales existentes, bloques equilibrados y seis originales íntegros. Kit 2.5.20/migración 1.1.1 conservados. Notas previas de publicación pendiente son antecedentes.

Registro posterior en rama registro-indice-versiones, tres originales preservados con SHA-256; su integración se identifica en Git. No escritura/adopción en proyectos usuarios; un proyecto web conserva pausa. Fechas de filas siguen los commits de carpetas de módulos, no este cambio del índice. No tag/release ni pruebas operativas.

## Integración comprobada de 2.5.21 — 2026-10-10

[PR21](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/21) MERGED, commit c7d4a938a00eba591017dac5e34064b08c3c23ac, 2026-10-10 12:00:44 UTC. Commits metodológico f6eb441 y conciliación eb3bbab; revisión previa OPEN/MERGEABLE/CLEAN, dieciséis archivos y sin checks automáticos configurados. Main local sincronizado por avance directo dentro de autorización permanente. Sin tag/release, adopciones automáticas ni proyectos usuarios modificados.

Registro posterior en rama registro-integracion-2.5.21, cuatro originales SHA-256 preservados fuera de publicación. README/MP y registros concilian publicación real; notas anteriores de preparación/tabla/publicación pendiente son históricas. Tabla conserva fechas/huellas del último cambio de cada módulo, no las de este registro. Comprobación documental: 59 Markdown, 267 destinos locales existentes, bloques equilibrados, seis filas Git y veinte originales íntegros entre ambos lotes. Ocho casos editoriales, no prueba en proyectos o proveedores. Integración posterior de este registro localizable en Git.

## Integración comprobada de 2.5.24 — 2026-10-12

[PR27](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/27) MERGED, corte 22130fe8b4dc7ddbd6ffb2ebe3712defb5a49f53, 2026-10-12T20:20:03Z. Commits d03669e y31e092e; previo OPEN/MERGEABLE/CLEAN,14 archivos y sin checks automáticos configurados. Main sincronizado y seis filas Git conciliadas. 59 Markdown,271 destinos previos al registro de publicación, bloques/bytes y14 originales metodológicos comprobados; cuatro originales del registro conservados. Casos editoriales no son ensayos reales. Registro posterior conserva su propio commit/PR en Git; no tag/release, modificación de proyectos usuarios, transferencia, recepción o adopción automática. Próximo paso en MP/MK-041: adopción y contraste del encargo/inventario/artefactos antes de iniciar el receptor.

## Integración comprobada de 2.5.25 — 2026-10-12

[PR30](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/30) MERGED, corte bd537218d0e814f418338ff0634b57ad1d0db3d9, 2026-10-12T21:34:37Z; commits22dc581 y904325b. Previo OPEN/MERGEABLE/CLEAN,18 archivos y sin checks automáticos configurados; main local sincronizado. 60 Markdown/279 destinos locales, bloques/bytes, conservación de párrafos históricos,18 originales recibidos y seis filas Git comprobados. Cuatro originales del registro preservados; total22. Correcciones de Claude y consolidación/publicación por Codex, con autorización vigente. Registro posterior identificable por Git/PR propios, sin versión metodológica adicional. Claude mantiene conducción; no adopción de consumidores, transferencia, prueba real o cierre de todos los hallazgos. Notas de preparación/sin Git anteriores son históricas.
