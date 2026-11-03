# Registro de mejoras del kit — desde MK-111, 2026-11-02 en adelante

Tramo del [registro de mejoras](../REGISTRO_MEJORAS_KIT.md). La entrada más reciente va primero.

## MK-122 — versión 3.10.1, publica lo acumulado desde la 3.10.0 · 2026-11-03

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| MK-117 a MK-121 llevaban acumulados en «Sin publicar» y el kit no los publicaba | `AGENTS.md`: una versión se publica al cerrar la unidad o la sesión; la versión sube solo si cambia una regla del núcleo | Había que decidir el número. Lo acumulado no agrega una regla al núcleo: corrige la plantilla 11, aclara las reglas 7 y 8 de ahorro de contexto y ajusta un comando y los documentos | PATCH y no MENOR: 3.10.1. «Sin publicar» pasó a la 3.10.1 con su «Para adoptarla» y su «Comprobación». Versión en README, manual y las dos cabeceras que citan el kit como referencia. Comandos reinstalados con `instalar.py` | `CHANGELOG.md`, `README.md`, `MANUAL_USUARIO.md`, módulo de migración, perfiles de aplicación |

Por indicación de Felipe («publica»); el número lo elegí yo por la regla de versiones y queda a su corrección. Comprobado: comprobador sin problemas, 13 pruebas del comprobador y las de `instalar.py`. No comprobado: la línea nueva de `/kit-adoptar` en un proyecto real. No se creó etiqueta de Git: el repositorio no tiene ninguna.

## MK-121 — documentación para personas: quién lee qué, por dónde empezar y comprobación de comandos · 2026-11-03

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| El README no distinguía lo que lee una persona de lo que lee la IA ni decía que `Mantenimiento/` no hace falta para usar el kit. El manual (25 KB) no tenía un «por dónde empezar» y no recogía la división de registros (regla 8) ni lo que `/kit-adoptar` revisa desde MK-119. Nada comprobaba que README y manual nombraran los diez comandos | El README es la presentación del kit y se ajusta al cerrar una unidad que cambie algo que ve una persona (`AGENTS.md`); el manual explica cómo usarlo | Los documentos de lectura humana quedaron atrás de MK-117 a MK-120 y sin una comprobación que lo detectara | README: tabla «quién lo lee y cuándo abrirlo tú» tras el árbol y enlace al ciclo del manual desde «Los comandos». Manual: lista «por dónde empezar», párrafo sobre la división de registros y una frase sobre lo que revisa `/kit-adoptar`. Comprobador: `comprobar_comandos`, con dos pruebas nuevas (13 en total). Sin cambio de versión | `README.md`, `MANUAL_USUARIO.md`, `Mantenimiento/Herramientas/comprobar_kit.py` y su prueba, `CONTRIBUTING.md` |

Por indicación de Felipe, tras preguntar cómo están estructurados los documentos que leen personas. De las cinco propuestas, la 2 (recortar «Los comandos» y «Cómo se opera» del README) no se recortó: leídos, los diagramas y su texto no están en el manual, y lo repetido es una tabla corta; se enlazó el manual en vez de quitar texto. Comprobado: las 13 pruebas del comprobador pasan y el comprobador da 0 problemas en 113 documentos, con los diez comandos presentes en README y manual. No comprobado: que una persona ajena lea el README y el manual de corrido (queda como paso humano del método de narrativa) ni que el manual esté al día en todo lo demás. Sigue pendiente, por ser decisión de Felipe, si se publica una versión con MK-117 a MK-121.

## MK-120 — documentación al día tras MK-119, y RK-64 y RK-65 · 2026-11-03

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| Tras integrar MK-119, `CONTRIBUTING.md` no decía que la historia de la memoria está dividida ni nombraba las herramientas y el banco de pruebas, y `AGENTS.md` no listaba el banco entre las fuentes ni decía que la historia es un índice | `AGENTS.md`: cerrar un hallazgo actualizando en la misma pasada lo que depende de él | Los documentos de reglas del mantenimiento no recogían lo nuevo | Dos líneas en la sección de registros de `CONTRIBUTING.md` y una en cada lista de `AGENTS.md`. RK-64 (anticipar la división de los casos) y RK-65 (flujo automático para el comprobador) anotadas en el roadmap. Sin cambio de versión | `CONTRIBUTING.md`, `AGENTS.md`, roadmap |

Por indicación de Felipe. Comprobado: el comprobador da 0 problemas; `RELEVO_MANTENIMIENTO_KIT.md` ya figura como antecedente en `CONTRIBUTING.md`, así que no se tocó. Sin tocar, por ser decisión de Felipe: si el README cuenta la división de registros y si se publica una versión con lo acumulado.

## MK-119 — comprobador de coherencia, historia dividida, banco de pruebas y marcadores sin resolver en la adopción · 2026-11-03

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| (1) `MEMORIA_HISTORIA_KIT.md` pesaba 68 KB y el kit no cumplía su propia regla 8. (2) Enlaces, versión, marcadores e índices se comprobaban a mano, sin herramienta ni flujos en `.github`. (3) Cuatro comandos nunca se habían observado y no había cómo hacerlo sin un proyecto real. (4) Los proyectos con la plantilla 11 anterior conservan `[RUTA_DEL_KIT]` y `/kit-adoptar` no lo buscaba. (5) La memoria vigente afirmaba el estado de una rama | Regla 8 de `AHORRO_DE_CONTEXTO.md`; `CONTRIBUTING.md` manda comprobar enlaces y versión y no afirmar el estado de ramas en lo vigente | Faltaba una herramienta que repita esas comprobaciones, un lugar para probar los comandos sin datos reales y la búsqueda de marcadores al adoptar | (1) La historia queda como índice de 4 KB y dos tramos de 34 KB en `Historia_memoria/`, con el texto de las 72 entradas sin cambios y solo un `../` más en sus enlaces relativos. (2) `Herramientas/comprobar_kit.py`, con 11 pruebas: enlaces y anclas, versión del README contra el CHANGELOG, marcadores en plantillas e índices con sus tramos. (3) `Banco_de_pruebas/`: generador de un proyecto ficticio con Git y un guion para `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar` y `/kit-informe`, con 3 pruebas. (4) `/kit-adoptar` busca en el archivo de reglas un marcador entre corchetes sin resolver y propone reemplazarlo. (5) Quitado de la memoria. Sin cambio de versión | `MEMORIA_HISTORIA_KIT.md`, `Historia_memoria/`, `Herramientas/`, `Banco_de_pruebas/`, `kit-adoptar/SKILL.md`, `CONTRIBUTING.md`, `AGENTS.md`, CHANGELOG, memoria |

Por indicación de Felipe, a partir de la lista de mejoras propuesta el 2026-11-03. Comprobado: las 72 entradas originales están cada una, íntegra y una sola vez, en un tramo (comparación con el `../` quitado); el comprobador da 0 problemas en 113 documentos, tras corregir dos falsos positivos de su primera versión (código en línea en encabezados y marcas de versión que el instalador, no las fuentes, escribe); las 26 pruebas de `instalar.py` pasan y la copia instalada de `/kit-adoptar` se actualizó con `instalar.py`. No comprobado: el comprobador en un equipo ajeno; el cálculo de anclas imita el de GitHub y no se contrastó con él en todos los casos; el guion del banco de pruebas corrido por una persona; `/kit-adoptar` con la línea nueva sobre un proyecto real.

## MK-118 — regla 8 con enlaces en subcarpeta y cortes congelados, y ruta del kit fuera de la plantilla 11 · 2026-11-03

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| Web Tu Punto de Inicio adoptó la 3.10.0 y dividió dos registros (C-23): los tramos en una subcarpeta obligaron a anteponer `../` a los enlaces relativos del texto, que la regla pedía no cambiar; un corte congelado con manifiesto de huellas no debía tocarse y la regla no lo decía; y la plantilla breve 11 conservaba `[RUTA_DEL_KIT]` en la línea de ahorro de contexto, aviso que ese proyecto ya había dado antes | Regla 8 de `AHORRO_DE_CONTEXTO.md`: tramos «sin cambiar una palabra»; regla de la 3.5.0: el proyecto no escribe la ruta del kit | La regla 8 no distinguía el texto de las rutas de sus enlaces ni nombraba los cortes congelados; la plantilla 11 contradecía la 3.5.0 | Regla 8: dos líneas, una sobre los enlaces relativos en subcarpeta (único ajuste permitido, y se dice cuáles) y otra sobre los cortes congelados (no se tocan). Plantilla 11: «Detalle: `AHORRO_DE_CONTEXTO.md` de los adaptadores del kit», como el componente 05. Sin cambio de versión; las propuestas de umbral y de marcas en el índice quedaron en el roadmap (RK-62, RK-63) | `AHORRO_DE_CONTEXTO.md`, `11_AGENTS_BREVE.md`, CHANGELOG, roadmap, casos |

Por indicación de Felipe, que pidió aplicar las correcciones conexas del aviso y anotar el resto con su evidencia. Comprobado: la línea de la plantilla 11 era la única con `[RUTA_DEL_KIT]` en las plantillas. No comprobado: la regla 8 aplicada con estas dos líneas en un proyecto real.

## MK-117 — procedimiento para medir un comando en un proyecto real · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| Al medir la adopción de la 3.10.0 en un proyecto real (C-22) no había un procedimiento escrito, y el informe de uso suma todas las sesiones de la máquina, con lo que es fácil medir mal | Regla 7 de `AHORRO_DE_CONTEXTO.md`: «medir antes de optimizar», sin decir cómo | RK-44 pedía formular qué se mide, con qué instrumento y en qué sesiones | Procedimiento en la regla 7: tres puntos de medición en la misma conversación, sin `/clear` y con el mismo modelo, cifra limpia de contexto y puntos de `/usage` como techo. Evidencia añadida a RK-44 y a RK-47 y RK-60 anotada, esperando un segundo caso. RK-56 se cerró con la medición. Sin cambio de versión | `AHORRO_DE_CONTEXTO.md`, roadmap, mejoras cerradas, casos |

Por indicación de Felipe, que pidió dejar un último grupo de mejoras antes del cierre. No comprobado: el procedimiento repetido por otra persona o en otro proyecto.

## MK-116 — versión 3.10.0: el kit pide proponer por iniciativa y agrupar · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| La conducta de proponer por iniciativa propia las mejoras conexas y agruparlas en una versión quedó solo en la memoria automática de esta instalación de Claude Code y en la memoria del kit: otra IA, otra persona o un proyecto adoptado no la reciben. El mismo día salieron cuatro versiones seguidas | Plantilla breve: «proponer mejoras con su fundamento y esfuerzo, sin ejecutarlas hasta que se autoricen»; el mantenimiento agrupa «correcciones chicas» | La regla era pasiva: no pedía revisar lo conexo, ni proponer sin que se lo pidieran, ni agrupar versiones | Regla de ser propositivo en el bloque de reglas y la plantilla breve; `/kit-cierre` conserva las mejoras conexas no hechas entre los pendientes; reglas del mantenimiento (publicar una versión al cerrar la unidad o la sesión, y revisar lo conexo antes de integrar). Versión 3.10.0 | Bloque de reglas (05), plantilla 11, `kit-cierre`, `AGENTS.md`, `CONTRIBUTING.md`, README, manual, módulo de migración y perfiles |

Por indicación de Felipe, que preguntó si la conducta era parte del kit o solo de la memoria de Claude, y señaló que era algo que la IA debía proponer ella. No comprobado: la regla en una sesión real de un proyecto.

## MK-115 — versión 3.9.0: CHANGELOG documental y etiquetas de entrega · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| La 3.8.0 llevó Keep a Changelog a los proyectos pensando en software; un proyecto documental registra documentos, temas y mejoras, y necesita además poder volver atrás | Plantilla 13; el kit pide un commit por trabajo terminado | Sin variante documental, sin etiquetas de entrega y sin forma documentada de recuperar un documento | Variante documental en la plantilla 13, con «Retirado» y la lista de documentos por entrada; etiqueta de Git por entrega, que la IA propone y no crea sin autorización; cómo volver atrás, probado; mención en el bloque de reglas, la plantilla 11, `/kit-cierre`, `/kit-adoptar`, `/kit-iniciar`, el manual y los README. Versión 3.9.0 | Plantillas 11 y 13, bloque de reglas (05), componente 03, tres comandos, manual, iniciador, README y referencias de versión |

Por indicación de Felipe, que además pidió que Claude proponga por iniciativa propia las mejoras conexas y las agrupe en una versión (memoria automática: «Proponer y agrupar cambios al núcleo»). Lección: esta versión y las tres anteriores del mismo día (3.6.1, 3.7.0, 3.8.0) debieron ser una sola. Comprobado: `git restore --source=<etiqueta> -- <archivo>` devolvió el archivo a su versión etiquetada en un repositorio de prueba. No comprobado: la variante en un proyecto documental real.

## MK-114 — versión 3.8.0: formato del CHANGELOG de los proyectos · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| La 3.7.0 puso el CHANGELOG del kit en Keep a Changelog, pero los proyectos seguían sin formato: el bloque de reglas decía «actualizar changelog» sin decir cómo, y un proyecto nuevo o adoptado podía tener uno desordenado que la IA leería mal (RK-59) | Bloque de reglas; árbol del componente 03; Keep a Changelog 1.1.0 | Una mejora al kit que solo mejoraba el propio kit | Regla en el bloque de reglas, la plantilla breve y el componente 03; plantilla nueva 13; `/kit-iniciar` y el iniciador la usan; `/kit-adoptar` propone el formato para las entradas nuevas sin tocar lo escrito. Versión 3.8.0 | Bloque de reglas (05), plantilla 11, plantilla 13, componente 03, `kit-iniciar`, `kit-adoptar`, iniciador, README de plantillas, README, manual, módulo de migración y perfiles |

Por indicación de Felipe, que señaló que una mejora debe llegar a los proyectos nuevos y a los antiguos, no quedarse en el kit. No se dejó opcional por tipo de proyecto: aplica a todo proyecto que lleve CHANGELOG, y uno sin versiones ni entregas no está obligado a tener uno. No comprobado: la plantilla ni la regla en un proyecto real.

## MK-113 — versión 3.7.0: registros que crecen en índice y tramos, y CHANGELOG según Keep a Changelog · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| Los registros históricos crecen por diseño y una IA que los lee enteros gasta contexto: el registro de mejoras del kit llegó a 249 KB (MK-111) y la memoria de un proyecto, a 188 KB. El CHANGELOG del kit (114 KB) mezclaba tres formatos, versiones con líneas de unidades sin versión y entradas desordenadas al final, con números de solicitud de revisión y commits (RK-06) | Lectura según el tamaño (3.4.0); el componente 04 pedía «capas e índices cuando crezca», sin decir cómo; Keep a Changelog 1.1.0, consultado el 2026-11-02 | Nada impedía «aligerar» un registro resumiéndolo, que es justo lo que no debe hacerse; el CHANGELOG no seguía un formato conocido | Regla nueva en el bloque de reglas, la plantilla breve y el componente 04: un registro histórico que pasa de unos 60 KB se divide en índice y tramos sin cambiar su texto; procedimiento y comprobación en la regla 8 de `AHORRO_DE_CONTEXTO.md`; `/kit-adoptar` lo propone. CHANGELOG según Keep a Changelog, con «Sin publicar» para las unidades sin versión; lo anterior a la 2.6.0 y las líneas de unidades, sin cambios, en `CHANGELOG_ANTERIOR.md`. Versión 3.7.0 | Bloque de reglas (05), plantilla 11, componente 04, `AHORRO_DE_CONTEXTO.md`, `kit-adoptar`, `CHANGELOG.md`, `CHANGELOG_ANTERIOR.md`, `AGENTS.md`, `CONTRIBUTING.md`, README, manual, módulo de migración y perfiles |

Por indicación de Felipe: el CHANGELOG según el estándar de desarrollo de software y lo antiguo enlazado para que se pueda ver completo; los registros que crecen sin resumir ni quitar, y que llegue a los proyectos al adoptar. Comprobado: cada una de las 138 secciones del CHANGELOG anterior está, completa y una sola vez, en uno de los dos archivos; las entradas de las versiones 2.6.0 a 3.6.1, que `/kit-adoptar` recorre en el caso (c), siguen en el CHANGELOG; enlaces sin rotos; pruebas de `instalar.py`. No comprobado: la regla en un proyecto real. El umbral de 60 KB coincide con el de la regla 4 de lectura y se calibra con el uso (RK-44).

## MK-112 — versión 3.6.1: iniciador al día y lectura según el tamaño en el núcleo · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| El iniciador estaba escrito en el estilo denso anterior a MK-068, repetía párrafos del componente 01 y no recogía la 3.4.0 (lectura según el tamaño), la 3.5.0 (`ruta.txt`) ni la 3.6.0 (Git); el iniciador, el componente 01, el README del núcleo y el método general mandaban leer los componentes 01 a 08 «íntegros», unos 150 KB, contra el bloque de reglas | Bloque de reglas: lectura según el tamaño y Git como requisito; plantilla breve y perfil P-02 | Lo que `/kit-iniciar` aplicaba quedaba detrás de las reglas vigentes, y lo que no estaba en el iniciador solo llegaba por el comando, no a quien lo usa sin comandos | Iniciador en ocho pasos numerados para la IA, sin quitar ninguna regla: reglas de trabajo, modalidad, comprobación de la carpeta (un solo proyecto, Git), etapa 0, lectura según el tamaño con cobertura informada, selección, diagnóstico y primera organización. «Íntegros» corregido en los cuatro documentos. Versión 3.6.1 | `00_INICIADOR_PARA_ORQUESTADOR.md`, `01_PROMPT_INICIO_UNIVERSAL.md`, `01_Inicio_Universal/README.md`, `CAPACIDADES_Y_METODO_GENERAL.md`, README, manual, módulo de migración y perfiles (versión de referencia) |

Por indicación de Felipe: «si hay mejoras sustanciales hazlas, porque es parte del motor». El nombre del archivo se conserva porque lo usan `/kit-iniciar` e `instalar.py`. Comprobado: cada regla del iniciador anterior se buscó en el nuevo y las que faltaban en el primer borrador se añadieron; enlaces sin rotos. No comprobado: el iniciador en uso; `/kit-iniciar` no se ha usado en un proyecto real (RK-07).

## MK-111 — registro de mejoras en índice y tramos, y roadmap solo con lo vigente · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| `REGISTRO_MEJORAS_KIT.md` pesaba 249 KB en un solo archivo, y el roadmap cargaba la tabla de mejoras cerradas, de modo que consultar el mantenimiento costaba más de lo necesario (RK-45) | Ahorro de contexto: leer según el tamaño (MK-089, MK-090) | Un registro que solo crece no tenía forma de leerse por partes | El registro pasa a ser un índice de una línea por sección (10 KB) y el texto se traslada sin cambios a seis tramos de 30 a 57 KB en `Registro_mejoras/`, más este, que se abre porque el último ya pasaba de 40 KB. El índice dice cómo se busca y dónde va una entrada nueva. Las mejoras cerradas del roadmap pasan a `ROADMAP_CERRADAS.md` y el roadmap queda con lo vigente | `REGISTRO_MEJORAS_KIT.md`, `Registro_mejoras/`, `ROADMAP_KIT.md`, `ROADMAP_CERRADAS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `AGENTS.md` |

Por indicación de Felipe, con la condición de no perder contexto. Comprobado con scripts: las 119 secciones del archivo único están cada una, íntegra y una sola vez, en algún tramo; los 45 enlaces del CHANGELOG que apuntaban a una entrada ahora apuntan a su tramo, y se ajustaron cinco rutas relativas de un tramo que quedó un nivel más abajo; un recorrido de los enlaces relativos y anclas de todos los `.md` dio 0 rotos antes y después. El cálculo de anclas imita el de GitHub y no se comprobó en GitHub. MK-065 quedó al final de su tramo, donde estaba en el archivo único.
