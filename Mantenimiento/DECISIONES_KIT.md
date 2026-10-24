# Decisiones del mantenimiento del kit

Decisiones del responsable humano, Felipe, sobre el kit y su mantenimiento. Cada una tiene fecha, alcance y la fuente donde consta. Una decisión no se reescribe: si cambia, se añade otra que la sustituye y se marca la anterior.

Creado el 2026-10-17, al terminar de adoptar la versión 3.0.0 en el propio mantenimiento. Las decisiones anteriores a esa fecha se extrajeron de la [historia de la memoria](MEMORIA_HISTORIA_KIT.md), del [documento de continuidad](CONTINUIDAD_2026-10-13.md) y de los [casos reales](CASOS_DE_TRASPASO.md); su texto original sigue allí. El [estado vigente](MEMORIA_PERSISTENTE_KIT.md) enlaza este registro en vez de resumirlo.

## Vigentes

| ID | Fecha | Decisión | Alcance | Fuente |
|---|---|---|---|---|
| DK-001 | 2026-10-12 | Los proyectos siguen en `Documents/Proyectos IA/ChatGPT/`; la carpeta no se renombra, porque hay rutas absolutas en documentos y scripts | Ubicación de los proyectos | Continuidad, sección 1 |
| DK-002 | 2026-10-12 | Todo proyecto, nuevo o antiguo, tiene un acceso directo que abre VS Code en su carpeta | Regla de uso del adaptador | Historia, MK-046; continuidad, sección 1 |
| DK-003 | 2026-10-13 | El kit sigue sirviendo para pegar en un chat que no lee archivos, con un solo bloque completo de reglas y no seis | Núcleo | Historia, decisiones del 2026-10-13, respuesta 1 |
| DK-004 | 2026-10-13 | El estado de un proyecto va en una línea de su archivo de reglas y en su memoria. Desde la versión 3.0.0, por DK-013, la línea lleva solo estado y decisión | Núcleo | Historia, respuesta 2 |
| DK-005 | 2026-10-13 | No se prevé un traspaso con copia: esa parte del módulo de migración pasa a un anexo, sin borrarla | Módulo de migración | Historia, respuesta 3 |
| DK-006 | 2026-10-13 | `Historico/` se archiva fuera de la carpeta del kit, sin borrarlo; `temp/` y la carpeta vacía de los métodos se borran | Archivos locales del kit | Historia, respuesta 4 |
| DK-007 | 2026-10-13 | Los datos del proyecto de origen en el núcleo de Windows se dejan hasta que haya distribución | Recurso de código | Historia, respuesta 5 |
| DK-008 | 2026-10-13 | El mantenimiento del kit adopta el kit; en su línea de estado la versión se remite al README en vez de escribir el número | Mantenimiento | Caso C-08 |
| DK-009 | 2026-10-13 | En un proyecto con Git, `/kit-recibir` y `/kit-revisar` inventarían solo lo que Git no ignora | Comandos | Historia, MK-056 |
| DK-010 | 2026-10-14 | El kit recomienda un nivel de modelo según la tarea: regla por niveles en el núcleo sin nombres de producto, una sola tabla con los nombres en el adaptador, aviso en cada comando, recomendaciones en el manual. Antes, una recepción de prueba con el modelo intermedio | Núcleo, adaptador, manual | Historia, decisión del 2026-10-14; caso C-10 |
| DK-011 | 2026-10-14 | `/kit-cierre` va en el nivel intermedio, porque escribe el estado de la memoria y de él depende la continuidad. El campo `model` no se aplica en ningún comando por ahora | Comandos | Historia, decisión del 2026-10-14; roadmap, RK-20 |
| DK-012 | 2026-10-14 | En GitHub solo queda la rama principal: las ramas integradas se borran, comprobando antes cada una | Repositorio remoto | Changelog, 2026-10-14 |
| DK-013 | 2026-10-17 | Diez cambios a partir del trabajo en Web Tu Punto de Inicio, agrupados en una sola versión, que se muestra antes de integrarla | Núcleo, métodos, módulo web, comandos | Caso C-11 |
| DK-014 | 2026-10-17 | Se aprueba la versión 3.0.0, MAYOR, y se integra. Se adopta en el propio mantenimiento. Felipe adopta la 3.0.0 en Web Tu Punto de Inicio desde su ventana, y en Web Tecno cuando lo reactive | Kit y proyectos | Historia, 2026-10-17 |
| DK-015 | 2026-10-17 | Delegación del mantenimiento, ver abajo | Mantenimiento | Esta conversación: «hace la tanda», sobre la propuesta con la lista de lo reservado |
| DK-016 | 2026-10-14 | Regla de numeración de versiones del kit, MAYOR.MENOR.PARCHE según lo que le cambia a un proyecto que ya sigue el kit, en `CONTRIBUTING.md`. Felipe la hizo; se registra el 2026-10-17, cuando lo informó | Versiones del kit | `CONTRIBUTING.md`, «Numeración de versiones»; changelog, 2026-10-14 |
| DK-017 | 2026-10-18 | Las observaciones de la intervención en el sitio se anotan como caso y se agrupan en una sola versión. Prioridad alta para el borrado con vista previa, las secuencias seguras y los modos de permisos, porque hubo daño real. La respuesta a incidentes va como anexo del módulo recuperable, no como módulo nuevo, hasta un segundo caso | Kit, módulo recuperable, adaptador | Caso C-12 |
| DK-018 | 2026-10-18 | Segunda tanda del caso C-12 en una sola versión, que se muestra antes de integrarla, sin nada propio del caso. Prioridad alta: control de redacción, mensajes mixtos, informes según quién firma, y credenciales para proyectos que intervienen sistemas reales, con evidencia y modo de permisos. Prioridad media: plantilla de informe ejecutivo y generador de PDF con pruebas. La revisión de redacción como herramienta con pruebas. El anexo se amplía sin duplicar lo del borrado. El módulo de incidentes espera un segundo caso, distinto | Kit | Caso C-12, seguimiento del 2026-10-18 |
| DK-019 | 2026-10-18 | Crear `/kit-informe [destinatario y propósito]`, sin reglas propias: base común según el método de narrativa, variantes de cierre y avance con su caso real y de propuesta para decidir marcada sin caso, identidad visual aportada por cada proyecto, y nivel más capaz para el primer borrador y la revisión final. La estructura se extrae en solo lectura de los dos informes existentes, sin copiar contenido | Adaptador, plantilla 12 | Esta conversación |
| DK-020 | 2026-10-18 | Aplicar la pertinencia de cada sección en informes a terceros: punto en el método, pregunta en el control de redacción, riesgos en la plantilla 12 y revisión de estructura en `/kit-informe` antes del primer borrador. Declarado como de un solo caso | Narrativa, plantilla 12, adaptador | Caso C-12, tercer seguimiento |
| DK-021 | 2026-10-20 | Convención de nombres: naturales, con espacios, por defecto en todo lo que lee una persona, incluidos documentos internos y carpetas; técnicos solo donde algo deja de funcionar con espacios. Tildes y ñ permitidas en carpetas, documentos de trabajo y entregables, con la advertencia sobre correo y ZIP antiguos; evitadas en lo técnico, incluido lo que se sube por FTP. Enlaces Markdown con ángulos y `core.quotepath` en `false` en proyectos con Git. Solo para lo nuevo; renombrar lo existente solo si el responsable lo pide en una adopción. Las carpetas del kit quedan como están. Versión 3.3.0, aprobada el 2026-10-20 con ese ajuste de las tildes | Núcleo 03 y 05, plantillas, comandos, módulos | Caso C-12, criterio del responsable |
| DK-022 | 2026-10-20 | Alcance del kit y manual de uso. (1) El kit es para agentes de IA con acceso a la carpeta del proyecto, que leen y escriben archivos y ejecutan comandos; no para chats solo web. (2) Guías de inicio para Claude Code, ChatGPT Codex y OpenCode; otras, solo cuando se usen y tras revisar su documentación oficial; Gemini, web o CLI, no por ahora. (3) Un manual común, independiente de la aplicación, con cada recorrido descrito como acción y cómo se hace en cada aplicación. (4) Guías cortas para personas; los perfiles técnicos quedan de respaldo; lo no probado se marca así. (5) El requisito va al comienzo del README y del manual. (6) Se quita el caso de una aplicación sin acceso al disco, que no viene de un uso real; las partes del anexo de migración que solo le sirven a él se identifican y se proponen para retirar. (7) Orden: diagnóstico del manual en el chat, manual común, guías, y todo se muestra antes de integrarlo. (8) La versión se decide al escribir, según CONTRIBUTING. (9) Los comandos del kit, en las tres aplicaciones con el estándar de skills, con texto neutral y sin darlos por hechos hasta probarlos en cada una. (10) En lo que lee una persona se escribe «ChatGPT Codex» | README, manual, módulo de migración, adaptadores | Esta conversación |
| DK-023 | 2026-10-20 | Instalador del kit para Windows: lanzador `Instalador del kit.cmd`; Git se ofrece solo si el usuario tiene cuenta de GitHub, y se asume cuenta de administrador; tema oscuro; hook de Git solo donde Git está disponible, incluida la copia del mantenimiento | Diseño del instalador | Esta conversación |
| DK-024 | 2026-10-20 | Corrige DK-023 en Git: Git y su hook siempre, porque el control de versiones local no necesita cuenta. La cuenta condiciona solo la herramienta del servicio remoto: GitHub CLI o GitLab CLI según el que use la persona. Las demás herramientas, con su condición en el diseño. El kit nombra GitHub como un servicio remoto entre otros | Diseño del instalador; núcleo 03 y 05, narrativa, manual | Esta conversación |
| DK-025 | 2026-10-24 | El instalador pone Python con el gestor oficial, Python Install Manager (`winget install -e --id Python.PythonInstallManager` y `pymanager install default --yes`), en vez del instalador tradicional `Python.Python.3.13`, que python.org declara obsoleto desde 3.14 y que no existirá para 3.16. Un Python 3.9 o posterior que ya responda se respeta | Diseño del instalador, paso 02 | Esta conversación, sobre la documentación oficial de Python para Windows |

## DK-015 · Delegación del mantenimiento

Vigente hasta nuevo aviso. Sustituye, como forma de registro, a la autorización del 2026-10-12 que la memoria resumía como «cambios necesarios en el kit e integrarlos en la rama principal»; no cambia su alcance.

**Delegado.** Claude puede hacer en el kit los cambios que el mantenimiento necesite y que el roadmap, un caso o una decisión sostengan: abrir ramas y solicitudes de revisión, integrarlas en la rama principal, reinstalar los comandos y borrar en GitHub las ramas ya integradas. No hace falta confirmar cada paso.

**Reservado a Felipe**, aunque caiga dentro de lo delegado:

- Integrar una versión MAYOR.
- Distribuir el kit públicamente o elegir su licencia.
- Borrar o reescribir lo que ya está en GitHub, salvo las ramas integradas: historial, solicitudes de revisión o archivos publicados.
- Escribir en un proyecto usuario desde el mantenimiento del kit.

Una propuesta que toque algo reservado se presenta y espera su decisión.

## Antecedentes

La autorización del 2026-10-12, dada en la etapa en que conducían Codex y Claude, decía: permiso persistente para commits, solicitudes de revisión e integración en la rama principal; sin permiso para distribución pública, secretos, reescritura de Git, modificación de proyectos consumidores, migración o retoma de negocio. Consta en la historia de la memoria. DK-015 la recoge.

La regla de numeración de versiones de `CONTRIBUTING.md` se añadió el 2026-10-14 sin registrar su origen. Corrección del 2026-10-17: Felipe informó que la hizo él; queda como DK-016.
