# Roadmap del kit

Mejoras propuestas y todavía no aplicadas, con la evidencia que las sostiene. Lo ya hecho está en el [CHANGELOG](../CHANGELOG.md) y en el [registro de mejoras](REGISTRO_MEJORAS_KIT.md); los casos citados, en [casos reales](CASOS_DE_TRASPASO.md). El estado operativo del mantenimiento sigue en la [memoria del kit](MEMORIA_PERSISTENTE_KIT.md).

Una mejora entra aquí cuando se propone y sale cuando se aplica o se descarta, con una línea que diga cuál de las dos. Las que cambian reglas del núcleo se agrupan en una sola versión; las de comandos y herramientas no cambian la versión.

Las propuestas de estructura se apoyan en la [revisión integral del 2026-10-13](REVISION_INTEGRAL_2026-10-13.md), que leyó completo lo vigente, y en las decisiones que el responsable tomó ese día sobre sus siete preguntas.

## Criterio de prioridad

- **Alta:** un caso real mostró el problema más de una vez, o hay riesgo de que una sesión actúe mal.
- **Media:** un caso real lo mostró una vez, o reduce un costo conocido.
- **Baja:** viene de una revisión documental, sin caso real que lo confirme.

## Versión 2.6.0

Preparada en MK-055. Reúne los cambios que tocaban reglas del núcleo: RK-01, RK-02, RK-03, RK-04, RK-05 y RK-15. Queda por observar en uso.

| ID | Mejora | Por qué importa | Prioridad | Estado |
|---|---|---|---|---|
| RK-18 | Observar la versión 2.6.0 en uso: un iniciador que nombra el bloque de reglas, una adopción desde 2.5.27 y una pausa con línea de estado | Nada de la versión se ha visto funcionar; el pegado del bloque en un chat sin archivos tampoco | Alta | Pendiente de casos |
| RK-19 | Fundir las secciones del checklist 07 que tratan lo mismo | Revisión, parte 2. No cambia reglas. La parte del README y el manual se aplicó en 2.7.0 | Baja | Propuesta |

## Comandos y herramientas

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-07 | Observar en uso real `/kit-iniciar`, `/kit-pausar` y la bitácora de `/kit-cierre`. `/kit-iniciar` es el más pesado y el de todo proyecto nuevo | Ninguno se ha ejecutado sobre un proyecto | Alta | Pendiente de casos |
| RK-16 | Que `/kit-revisar` diga qué hacer con Git, cómo tratar una carpeta local fuera de Git y que pida anotar riesgos y preguntas en cada parte | C-07 | Baja | Propuesta |
| RK-22 | Observar la versión 3.0.0 en uso: una adopción que separe estado vigente e historia, un cierre con registro mínimo y una reactivación | C-12 mostró la recepción, la memoria con historia, Git local y una delegación; C-13 y C-14, dos adopciones desde proyectos usuarios, sin revisar en detalle. Falta observar una reactivación | Alta | En parte |
| RK-25 | Convertir el anexo de respuesta a incidentes en un módulo propio | Un solo caso, C-12, con dos tandas de observaciones; el responsable decidió esperar un segundo caso, distinto | Media | Esperar un segundo caso |
| RK-27 | Observar en uso la 3.2.0: un mensaje mixto, un informe revisado con el control de redacción, un aviso entre proyectos y las dos herramientas en un proyecto | Versión nueva | Alta | Pendiente de casos |
| RK-34 | Instalador y mantenimiento del kit para Windows: verificar el equipo, instalar Git y Python, detectar las aplicaciones, instalar los comandos y una pestaña de mantenimiento. Incluye mover los comandos a una carpeta común y RK-17 | Propuesta de Felipe; [diseño](BORRADOR_INSTALADOR_KIT.md) | Alta | Diseño aprobado, DK-023 y DK-024; etapa 1 hecha en MK-072; etapa 2 hecha en MK-073 y MK-074, con Python por el gestor oficial (DK-025); etapa 3, la ventana, en MK-075; etapas 4 y 5, mantenimiento y lanzador, en MK-076; ampliado por DK-026 (sección 14 del diseño); 4b, aplicaciones y accesos, en MK-077; pestaña Guías para consulta en MK-078; OpenCode de escritorio detectado en MK-079; guía del instalador en MK-080; «Qué necesitas» en MK-081; Inicio compacto en MK-082; logs completos en MK-083; guía de instaladores en borrador, MK-084 (RK-38 y RK-39); sigue la 6, revisión final y prueba real. Sin hacer, de la tabla de DK-024: PSScriptAnalyzer y VS Code, que se instalan a mano |
| RK-33 | Revisar como lector los demás archivos que lee una persona: README del kit, README de módulos, guías y plantillas. Buscar lo mismo que en el manual: ruta de inicio, términos sin explicar, orden, voz mezclada, repeticiones y contenido desactualizado | Observación de Felipe al aprobar el manual común; el diagnóstico del manual mostró esos problemas y el README comparte su estilo | Media | Propuesta |
| RK-32 | Manual común independiente de la aplicación, guías de inicio para Claude Code, ChatGPT Codex y OpenCode, y comandos del kit en las tres con el estándar de skills | DK-022; las tres aplicaciones leen `SKILL.md` según su documentación oficial. El manual común se hizo en MK-068, el instalador para las tres en MK-069 y los requisitos y primeros pasos en MK-070. Falta confirmar el paquete de npm de OpenCode, que difiere entre su documentación y su README. Faltan la prueba guiada en ChatGPT Codex y en OpenCode, los modelos de cada una y pasar las guías del [borrador](BORRADOR_GUIAS_CODEX_OPENCODE.md) al adaptador. Evidencia nueva, 2026-10-25: en OpenCode 2.1.3 los comandos se usan con `@`, no con `/`, y se observó `@kit-adoptar` en dos proyectos (C-17 y C-18); los fallos, en MK-087 | Alta | En curso |
| RK-31 | Observar en uso la 3.3.0: si la IA escribe los enlaces con ángulos y las rutas con comillas, si algún comando o herramienta falla con espacios o tildes, si un entregable con tildes llega mal por correo o ZIP, y revisar con espacios los scripts de PowerShell del núcleo recuperable | Versión nueva; esos scripts no se revisaron | Media | Pendiente de casos |
| RK-30 | Evaluar el tamaño del estado vigente, unos 4 KB, y la regla de sacar los pendientes operativos al plan: observar si en sesiones normales cabe sin dejar fuera lo que se necesita al retomar, si separar los pendientes obligó a releer el plan en cada inicio, y si una segunda intervención larga, distinta, confirma o corrige el criterio | El tope viene de la 3.0.0; el ajuste de la 3.1.0 salió de una sola sesión de unas nueve horas con el contexto escaso, en C-12. Sin fallo observado en contra | Media | Pendiente de casos |
| RK-29 | Primer uso de `/kit-informe`, en el informe de avance de Web Tecno, y anotar cómo resulta la variante de propuesta para decidir cuando se use | Comando nuevo; la variante de propuesta no tiene caso | Alta | Pendiente de casos |
| RK-28 | Pasar la revisión de redacción por el README del kit, que daba 23 hallazgos, y corregir lo que no sea deliberado. El manual quedó resuelto con su reescritura en MK-068: de 17 a 2, deliberados. Se puede hacer junto con RK-33 | Prueba de la herramienta sobre el propio kit | Baja | Propuesta |
| RK-26 | Observar en uso la 3.1.0: un borrado con vista previa por tipo de contenido, las secuencias seguras y el aviso de modo Manual al planificar | Versión nueva | Alta | Pendiente de casos |
| RK-21 | Observar el aviso de nivel de modelo de los comandos en sesiones reales, y probar retomar con el modelo intermedio | Versión 2.7.0; C-10 solo probó la recepción | Alta | Pendiente de casos |
| RK-09 | Guardar periódicamente el detalle de horas por proyecto, porque la aplicación puede depurar sus registros | Sin caso todavía; riesgo conocido. El 2026-10-24 se propuso que el instalador lo resuelva; antes hay que revisar en la documentación oficial de Claude Code cómo y cuándo borra las conversaciones | Baja | Propuesta |
| RK-35 | Cambiar de aplicación desde el mantenimiento del instalador: instalar o detectar la aplicación nueva y sus comandos, revisar en solo lectura qué proyectos están listos para ella (por ejemplo, sin `AGENTS.md` o con el bloqueo de pausa de Claude Code) y recordar que el cambio de conducción se registra en cada proyecto, en su sesión | Pedido de Felipe, 2026-10-24; DK-026. Lo del proyecto ya es independiente de la aplicación (DK-022); no viajan las conversaciones, la memoria interna de cada aplicación ni el cálculo de horas | Media | Espera RK-32 |
| RK-37 | Qwen Code con un modelo local como cuarta aplicación del kit (DK-027): comandos en `~/.qwen/skills` con `disable-model-invocation: true`, detección y guía que diga qué comandos convienen a un modelo local | Pedido de Felipe, 2026-10-24. Según la documentación de Qwen Code, lee skills de `~/.qwen/skills` y `~/.agents/skills`, respeta `disable-model-invocation` y lee `QWEN.md` salvo que `context.fileName` diga otra cosa. Un modelo local de 7B o 14B, con 32K de contexto, queda por debajo del nivel rápido del kit; C-10 mostró que incluso el intermedio falla en una recepción | Media | Espera que el modelo local pase la prueba de herramientas y una prueba guiada del kit |
| RK-38 | Guía para construir y evaluar instaladores y lanzadores: tres niveles según la necesidad (lanzador, instalador por pasos, recuperable), criterios comprobables de estructura, programación, logs, experiencia de uso, pruebas, seguridad y recuperación, y un catálogo de fallas que une el del piloto de IA local con lo aprendido en el instalador del kit | Pedido de Felipe, 2026-10-25; DK-028; [borrador](BORRADOR_GUIA_INSTALADORES.md). Salió de revisar en solo lectura el instalador del piloto y el lanzador de Phoenix Chapter Manager | Media | Borrador hecho y aplicado al instalador del piloto el 2026-10-25, con correcciones a la guía. Pasa a vigente después de la prueba real del instalador del kit en un equipo limpio y de aplicarla a los lanzadores de Phoenix Chapter Manager y Phoenix_OS, que serían los dos casos de nivel 1. Al pasar a vigente: moverla a los recursos sin nombres de proyectos, con una página de entrada de media página (las cinco preguntas, el nivel que resulta y los criterios que le corresponden) para que sirva también al construir; agregarla al índice de módulos; y añadir al bloque de reglas la indicación de leerla cuando la tarea sea crear o modificar un instalador o lanzador, justificada por los fallos repetidos en tres proyectos. RK-39 es el comando que la ejecuta |
| RK-39 | Comando del kit que evalúa el instalador de un proyecto con la guía de RK-38 y entrega un informe con veredicto y evidencia por criterio, y otro que guía la construcción de uno nuevo | Pedido de Felipe, 2026-10-25; DK-028 | Media | Espera RK-38: se crea cuando la guía esté validada, para no fijar un comando sobre criterios que pueden cambiar |
| RK-40 | Dos defectos del motor del núcleo recuperable que la guía de instaladores detectó en el motor del piloto y que el del kit comparte: el modo simulado no comprueba que el script del paso exista, y los parámetros con texto vacío se pasan a los pasos (en Windows PowerShell 5.1 desaparecen y corren los siguientes). El instalador del kit los esquiva porque sus planes descartan los valores vacíos. Corregirlos en el motor del kit, con pruebas que fallen con el código anterior, y avisar al piloto, que los corrige en su sesión | Evaluación del instalador del piloto con el borrador de RK-38, 2026-10-25; criterios T6 y P10; confirmado en el motor del kit | Media | Hecho en MK-085 en el motor del kit; falta que el piloto lo corrija en su sesión |
| RK-41 | Un paso que escribe por stderr y termina con código 0 quedaba fallido, y el motor perdía el resto de su salida (Windows PowerShell 5.1 con `ErrorActionPreference` en Stop). Corregirlo en el motor y en cada llamada a un programa externo de los pasos, con una prueba que falle con el código anterior, y avisar al piloto, que lo halló y lo corrigió en su tanda 2 | Tanda 2 del piloto, 2026-10-25; reproducido en el motor del kit; criterio P13 de RK-38 | Media | Hecho en MK-086 |
| RK-44 | Llevar el ahorro de contexto a las reglas: una regla breve en el bloque del componente 05 (cierre de sesión por tarea y lectura según tamaño), que los comandos de entrada también comprueben el tamaño antes de leer, y calibrar los umbrales de `AHORRO_DE_CONTEXTO.md` con el uso. Hecho en MK-089: `kit-cierre` recomienda una conversación nueva y `kit-retomar` lee según el tamaño; falta el comando que abre una conversación nueva en OpenCode y Codex | `/usage` del 2026-10-26: 82 % del gasto en sesiones largas y 95 % por no empezar de nuevo al cambiar de tarea; MK-089 | Alta | Pendiente de decisión de Felipe: tocar el bloque de reglas es un cambio del núcleo y sube la versión |
| RK-46 | Diagrama del ciclo de sesiones en el manual, en Mermaid: retomar, trabajar, cerrar y abrir una ventana nueva; qué vive en los archivos y qué solo en el chat; dónde se elige el modelo; por qué una conversación larga gasta más. Si se quiere para mostrar fuera del repositorio, publicarlo como artefacto | Pedido de Felipe, 2026-10-26, tras MK-089 | Media | Sin hacer |
| RK-45 | Partir `REGISTRO_MEJORAS_KIT.md` (205 KB) en un índice de una línea por entrada y el detalle aparte, y dejar en el roadmap solo lo vigente, para que leer el mantenimiento cueste menos | Medición de tamaños del 2026-10-26; MK-089 | Media | Sin hacer; cambia dónde viven los registros, lo confirma Felipe |
| RK-42 | Perfil por aplicación y por modelo, ejecutable: qué archivo de reglas carga cada aplicación y cómo, cómo se invocan los comandos, cómo se cambia de modelo y qué permisos usa; los niveles del kit definidos por capacidad (razonamiento, llamada a herramientas, contexto mínimo) y con la traducción a modelos por aplicación, hoy solo para Claude Code; y un modo reducido para modelos o ventanas de contexto chicos: leer por secciones, un paso por turno y confirmar antes de seguir. Se aplicaría en `instalar.py`, que ya adapta el texto para las aplicaciones que no son Claude Code. Exige consultar la documentación oficial de OpenCode y de Codex sobre modelos y contexto | Pedido de Felipe, 2026-10-25; C-17 y C-18; DK-027 y RK-37 ya muestran que los modelos locales de 32K quedan por debajo del nivel rápido | Media | Parcial: niveles por capacidad, cambio de modelo en OpenCode y Codex y modo reducido hechos (MK-088); falta probar el modo reducido con un modelo chico y definir perfiles por aplicación más allá del modelo |
| RK-43 | La ruta del kit en los archivos de reglas de cada proyecto es de cada equipo, y los proyectos viajan por GitHub. La plantilla breve y el componente 05 mandan escribir `[RUTA_DEL_KIT]`; en C-18 el comando propone escribir la ruta del equipo donde corre, que no existirá en otro equipo. Decidir cómo referenciar el kit de forma portable: por nombre y versión, con la ruta resuelta por los comandos instalados en cada equipo, u otra | C-18; relacionado con DK-001 y RK-36 | Media | Decisión de Felipe pendiente |
| RK-36 | Mover los proyectos a otro equipo: exportar a un ZIP con manifiesto e importar con verificación. Los proyectos con remoto se clonan; se excluye lo regenerable; los secretos se listan aparte y decide la persona; se avisa de cambios sin commit o sin subir; se detectan rutas absolutas que cambian con el usuario de Windows (DK-001); ZIP en UTF-8 por las tildes (DK-021); reutiliza la herramienta de inventario | Pedido de Felipe, 2026-10-24; DK-026. Es el traspaso con copia de RK-12, que nunca se ejecutó | Media | Diseño propio pendiente; construirlo exige reabrir DK-005 |
| RK-10 | Estimar la duración de un proyecto o etapa a partir de la historia de horas | Pedido del responsable. Hoy hay dos días de datos | Baja | Esperar historia suficiente |

## Registros del mantenimiento

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-06 | Separar en el CHANGELOG los cambios de método del registro operativo. Su orden es mixto y las unidades sin cambio de versión siguen entrando en él | Revisión, registros históricos | Baja | Parcial |

## Pruebas que faltan

| ID | Prueba | Por qué importa | Estado |
|---|---|---|---|
| RK-11 | Recibir un proyecto con metodología propia extensa y trabajo activo | Los tres recibidos están detenidos o recién retomados | Siguiente caso propuesto: PhoenixMultiAgentMethodology |
| RK-12 | Traspaso con copia entre carpetas o hacia una aplicación sin acceso al disco | Es el caso del anexo de migración, y nunca se ejecutó | Sin fecha; el responsable no lo prevé. Desde el 2026-10-24, el traspaso entre equipos tiene su propuesta en RK-36 |
| RK-13 | Bloqueo técnico de pausa en un proyecto real | Solo se observó en una carpeta de prueba | Sin fecha |

## Pendientes condicionados

- Datos del proyecto de origen en el código del núcleo de Windows y nombres en sus metadatos de procedencia. Decisión del responsable: se dejan hasta que haya una distribución.
- De la revisión documental de la versión 2.5.24 quedan, con prioridad baja: perfiles de aplicación sin fecha de revalidación y criterios mínimos de recepción no obligatorios. Las ubicaciones `docs/07-evidencias/` y `prototypes/` se añadieron al árbol de referencia en 2.6.0.

## Cerradas

| ID | Qué pasó |
|---|---|
| RK-14 | Aplicada: revisión integral del 2026-10-13 |
| RK-17 | Aplicada en MK-072: `instalar.py --retirar-obsoletos` |
| RK-24 | Aplicada en MK-061: el mantenimiento tiene registro de decisiones, la delegación tiene su lista de lo reservado y el changelog enlaza el registro de mejoras en las unidades sin cambio de versión. RK-06 queda tratada en parte |
| RK-23 | Aplicada en MK-060: la memoria del kit tiene un estado vigente breve y su historia aparte |
| RK-20 | Descartada por ahora, por decisión del responsable del 2026-10-14: el campo `model` no se aplica en ningún comando. Vale solo para el primer turno, cambia de modelo sin preguntar y se ignora sin aviso si la organización bloquea el modelo; el aviso de nivel de cada comando cubre la necesidad |
| RK-05 | Aplicada en 2.6.0: un solo bloque de reglas, en el componente 05 |
| RK-01 | Aplicada en 2.6.0: línea de estado en el archivo de reglas |
| RK-02 | Aplicada en 2.6.0: adoptar actualiza el bloque de reglas del proyecto |
| RK-03 | Aplicada en 2.6.0: traspasos fuera del prompt de reanudación, del checklist 07, del método común y del manual |
| RK-04 | Aplicada en 2.6.0: ruta corta y anexo, sin borrar nada |
| RK-15 | Aplicada en 2.6.0: perfiles de aplicación junto a los adaptadores |
| RK-08 | Aplicada en el lote MK-054: el manual explica que una decisión la escribe el responsable |
| Inventario sin exclusiones | Aplicada en el lote MK-054: `/kit-recibir` y `/kit-revisar` excluyen entornos, dependencias y perfiles |
| Carpeta vacía en los métodos | Resuelta: era local y se borró |

## Reglas de trabajo del mantenimiento

- Agrupar los cambios: varias correcciones chicas van en una sola solicitud de revisión.
- Subir la versión solo cuando cambia una regla del núcleo.
- Integrar en la rama principal antes de adoptar en un proyecto.
- No agregar una regla sin un fallo observado que la justifique.
