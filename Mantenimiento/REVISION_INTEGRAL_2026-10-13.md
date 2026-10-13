# Revisión integral del kit — 2026-10-13

Escrita por Claude, desde Claude Code, al ejecutar `/kit-revisar` sobre el propio repositorio del kit. Es la primera lectura completa del contenido vigente por parte del mantenedor actual y el primer uso real de ese comando. Responde a la tarea RK-14 del [roadmap](ROADMAP_KIT.md) y a la sección 10 del [documento de continuidad](CONTINUIDAD_2026-10-13.md).

Los hallazgos son propuestas. Esta revisión no corrigió ningún archivo: solo se creó este documento y se añadió un enlace fechado en la [memoria del kit](MEMORIA_PERSISTENTE_KIT.md).

Se escribió por partes, al terminar cada una.

## Resumen

- **Se leyó completo todo lo vigente**: 98 de los 101 archivos en Git. Quedaron en lectura parcial el changelog y el registro de mejoras, que son históricos, y sin leer el relevo anterior.
- **El diagnóstico previo se sostiene y ahora tiene medidas.** Un bloque de catorce reglas está copiado seis veces. El núcleo dice dos cosas opuestas sobre dónde vive el estado de un proyecto, y de ahí sale el costo observado al adoptar y al retomar.
- **Una cuarta parte del kit no se había leído y está sana**: los métodos y módulos de dominio y sus fichas. No hay nada que cambiar ahí.
- **Las propuestas de estructura dejan de ser hipótesis.** La fuente única para deduplicar ya existe, y el módulo de migración se puede partir por secciones concretas.
- **Los comandos tienen cinco desajustes**; dos importan antes del próximo uso: `/kit-iniciar` manda leer cerca de 200 KB y nadie lo ha visto funcionar, y el inventario de `/kit-recibir` no excluye entornos ni dependencias.
- **Siete preguntas para Felipe**, en la sección 5. La primera decide casi todo: si el kit debe seguir sirviendo para pegar bloques en un chat que no lee archivos.

## 1. Cobertura

Estado al iniciar: kit 2.5.27, no pausado, rama principal al día con el remoto y árbol de trabajo limpio. El inventario contó 915 archivos: 101 en Git, 792 en `Historico/`, 16 en `temp/` y 6 compilados de Python.

| Parte | Contenido | Archivos | Lectura |
|---|---|---|---|
| 1 | Entrada y gobierno: `README.md`, `00_INICIADOR_PARA_ORQUESTADOR.md`, `MANUAL_USUARIO.md`, `CONTRIBUTING.md`, `SECURITY.md`, `.github/`, `.gitattributes`, `.gitignore`, `AGENTS.md`, `CLAUDE.md` | 13 | Completa |
| 2 | Núcleo `01_Inicio_Universal/` | 9 | Completa |
| 3 | Métodos `02_Metodos_Transversales/` | 9 | Completa |
| 4 | Módulos `03_Modulos_Especializados/` | 14 | Completa |
| 5 | Recursos `04_Recursos_Reutilizables/`: 12 plantillas, adaptador, inventario y núcleo de Windows, con su código y sus pruebas | 49 | Completa |
| 6 | `Mantenimiento/`: memoria, continuidad, roadmap y casos | 4 | Completa |
| — | `CHANGELOG.md` | 1 | En parte: los 76 títulos y las diez entradas más recientes |
| — | `REGISTRO_MEJORAS_KIT.md` | 1 | En parte: los títulos y las unidades MK-047 a MK-051 |
| — | `RELEVO_MANTENIMIENTO_KIT.md` | 1 | No leído: sustituido por el documento de continuidad |

No leído, con su motivo:

- `Historico/`, 792 archivos en 79 respaldos, 12 MB: copias anteriores, fuera de Git. El documento de continuidad las excluye de esta revisión.
- `temp/`, 16 textos de solicitudes de revisión antiguas, fuera de Git: no son contenido del kit.
- Seis archivos `.pyc` en carpetas `__pycache__/`: binarios generados.
- Los apartados históricos de la memoria, desde «Cortes anteriores», se leyeron al iniciar la sesión pero no se contrastaron con nada.

No hay imágenes entre los entregables.

Qué se comprobó y qué no. Se ejecutó el inventario, consultas de Git de solo lectura, búsquedas de texto y dos comparaciones: las huellas declaradas del núcleo de Windows contra el inventario, y el comando instalado contra su fuente. No se ejecutó ninguna prueba automática ni ningún script del kit, y no se consultó documentación externa: lo que el kit afirma sobre el comportamiento de las aplicaciones no se volvió a verificar.

## 2. Hallazgos por parte

### Parte 1 · Entrada y gobierno

Lo que hay. El `README.md` es la portada y, a la vez, un resumen de casi todas las reglas. El iniciador 00 es un bloque para copiar de unos 16 KB. El manual explica al usuario cómo pedir las cosas. `CONTRIBUTING.md` regula los cambios al kit.

Diferencias entre documentos:

| N.º | Qué dice un lado | Qué muestra el otro |
|---|---|---|
| P1-1 | `README.md`, «4. Recursos reutilizables»: el adaptador añade comandos para «iniciar, adoptar, recibir, retomar, pausar y cerrar sesión». Son seis | El adaptador tiene siete carpetas de comando; falta `/kit-revisar`. Tampoco nombra las horas por proyecto. El párrafo final «Estado y versión vigentes» repite la omisión |
| P1-2 | `README.md`, «Mejora continua del kit»: presenta el relevo MK-042 como entrada de mantenimiento, con «revisión externa propuesta con OpenCode/Big Pickle» | La memoria, corte vigente: «Codex y OpenCode no participan en este corte». El relevo está sustituido por el documento de continuidad, que el README no enlaza |
| P1-3 | `README.md`, árbol de la biblioteca: `Mantenimiento/` contiene «memoria, relevo y registro» | La carpeta tiene además roadmap, casos y continuidad |
| P1-4 | `MANUAL_USUARIO.md`, cabecera: versión 2.5.27 | El manual no menciona el adaptador ni ningún comando `/kit-…`. Un usuario que lo lea no se entera de que existen, y son la forma en que hoy se usa el kit |
| P1-5 | `CONTRIBUTING.md`, «Verificaciones»: describe qué comprobar al cambiar el kit | No dice que tras cambiar un comando hay que ejecutar `instalar.py`. Esa regla está solo en `AGENTS.md` de la raíz |

Observaciones:

- **Dos estilos en el mismo documento.** El README alterna párrafos en prosa llana («Qué problemas aborda», «Cómo comenzar un proyecto nuevo») con párrafos telegráficos sin artículos ni verbos («Elegir el recorrido», «Pausar o continuar con otra IA»). Los segundos son añadidos posteriores y cuestan más de leer. Lo mismo ocurre en el manual.
- **Secciones añadidas al final.** En el README, «Mejora continua del kit», «Migración entre aplicaciones de IA» y «Estado y versión vigentes» quedan después de «Representaciones según el entregable», sin relación con lo anterior. En el manual, «Antes de probar un traspaso completo» viene después de «Alcance del manual», que es el cierre. Además falta la línea en blanco antes del título «Elegir método y preparar un traspaso».
- **Peso del traspaso en el manual.** Las cinco secciones dedicadas a traspasos y migración suman el 29 % del manual. Es evidencia a favor de RK-03.
- **El iniciador 00 pide leer mucho.** En una recepción nueva manda leer el README del kit y luego los componentes 01 a 08 íntegros en orden: unos 150 KB, antes del primer diagnóstico.

### Parte 2 · Núcleo

Lo que hay. Nueve archivos, 150 KB. Tres son textos para copiar a un chat (01 y 06) o a un archivo del proyecto (05); tres son plantillas con protocolo (02, 03, 04); uno es un checklist (07) y uno, el protocolo de pausa (08).

**El mismo bloque de reglas está copiado seis veces.** El bloque «Control de colaboración y decisiones», de catorce viñetas y unos 8 KB, aparece palabra por palabra en:

| Archivo | Veces |
|---|---|
| `00_INICIADOR_PARA_ORQUESTADOR.md`, bloque para copiar | 1 |
| `01_PROMPT_INICIO_UNIVERSAL.md`, prompt de inicio y prompt de continuación | 2 |
| `05_AGENTS_PLANTILLA.md`, «Control de colaboración y decisiones» | 1 |
| `06_PROMPT_REANUDACION_Y_TRASPASO.md`, prompt de reanudación | 1 |
| `02_Metodos_Transversales/CONTROL_COLABORACION_Y_DECISIONES.md`, parcial: nueve de las catorce viñetas | 1 |

Además, el bloque «Condiciones aplicables», de once viñetas, está dos veces dentro del componente 01; el párrafo de capacidades, cinco veces en el kit; y el párrafo de la bandeja de aportes, seis. Dentro del núcleo, las copias sobrantes suman cerca de 28 KB: casi una quinta parte de lo que el iniciador manda leer íntegro. Esto confirma RK-05 con una medida, y le sube la prioridad: no es una revisión documental, es que cada corrección de una regla exige editar seis lugares, y quien recibe un proyecto nuevo lee lo mismo cinco veces, contando el iniciador.

La razón de las copias está escrita en el propio kit: `07_CHECKLIST…`, «Comprobación de instrucciones y recursos reutilizables», pide que «cada bloque listo para copiar conserve por sí mismo las condiciones relevantes». Esa regla viene de cuando el kit se usaba pegando texto en un chat sin acceso a archivos. Con una aplicación que lee el disco, la misma regla ofrece la alternativa: «o indica de forma inequívoca los documentos que deben leerse».

**El núcleo dice dos cosas opuestas sobre dónde vive el estado.** Es el origen del costo observado en los casos C-03 y C-04:

| Qué dice un lado | Qué dice el otro |
|---|---|
| `05_AGENTS_PLANTILLA.md`, «Definición de `INICIO_PROYECTO.md`»: «la memoria persistente es la única fuente de estado y `INICIO_PROYECTO.md` la enlaza sin copiarla» | `08_PAUSA…`, «Revisión previa», paso 5: «actualizar memoria, índice/guía, roadmap y changelog»; «Orden de retoma», paso 4: registrar el estado «en los documentos correspondientes»; «Claridad del corte al pausar»: actualizar el estado «en campos, tablas e instrucciones de entrada» |
| El mismo apartado del 05: `README.md` del proyecto «resume el estado» | `04_MEMORIA…`, «Mantener y comprobar», paso 3: recorrer «entradas y documentos que reproducen el dato cambiado»: índice, plan, diagnóstico, instrucciones, pendientes y derivados |
| `04_MEMORIA…`, plantilla: el estado va en «Estado global», dentro de «Identidad y fotografía» | La misma plantilla lo pide otra vez en «Corte vigente e historial íntegro», y `02_MATRIZ…` en «Estado del proyecto y fundamento» |

RK-01 no es entonces una regla nueva: es elegir entre dos que ya están. El núcleo acepta que el dato se repita y manda recorrer las repeticiones; los proyectos hicieron lo que el núcleo permite.

Hay una tercera posición, más reciente y fuera del núcleo: los comandos del adaptador piden que el estado conste en los archivos que se cargan solos, que son `AGENTS.md` y `CLAUDE.md`. El componente 05 define `AGENTS.md` como «fuente única de reglas», no de estado. Se contrasta en la parte 5.

Otras diferencias y observaciones:

- **El prompt de reanudación trata sobre todo de traspasos.** En `06_PROMPT_REANUDACION_Y_TRASPASO.md`, de 18,6 KB, el bloque repetido ocupa 8 KB y cinco párrafos sobre preparar un traspaso, que no aplican a quien solo retoma, cerca de 5 KB. Lo propio de retomar un proyecto es la parte menor del prompt. Evidencia directa para RK-03.
- **El checklist 07 tiene 139 casillas** en 24 secciones. Tres secciones tratan de estructura («Estructura», «Integración de la estructura por módulos», «Estructura propia y crecimiento») y dos de continuidad («Continuidad, fuentes y cierre», «Control proporcional de continuidad»): son capas añadidas en versiones sucesivas sin fundir. Veintisiete casillas son de traspasos.
- **La plantilla 05 pesa 18,7 KB.** Un proyecto que la adopte completa carga eso en cada sesión. La plantilla breve 11 existe para evitarlo; se contrasta en la parte 5.
- **El árbol de referencia no contiene lo que la tabla usa.** `03_ESTRUCTURA…`, «Catálogo orientativo de ubicaciones», no incluye `docs/07-evidencias/` ni `prototypes/`, que sí figuran en «Ubicaciones compartidas» del mismo archivo. Confirma el pendiente de la revisión de la versión 2.5.24 que el roadmap conserva.
- **`Docs/` y `docs/`.** La bandeja se nombra `Docs/00_Aportes_del_Usuario/` en todas las copias y `docs/00_Aportes_del_Usuario/` en el árbol del componente 03. El propio 03 lo resuelve («respetar `Docs/` o `docs/` existente y no crear ambas»), pero la diferencia de mayúsculas sigue en el texto.
- Menores: en `05_AGENTS_PLANTILLA.md` el título «Control de colaboración y decisiones» va seguido de una línea con el mismo texto; `01_Inicio_Universal/README.md` dice «etapa0»; el 05 mezcla imperativo («declara») e infinitivo («separar») en la misma lista.

Lo que está bien y no conviene tocar: la etapa 0, que evita producir un expediente antes de saber qué se quiere; el protocolo del componente 04 en su parte «Contenido mínimo comprobable»; la distinción entre elaborado, comprobado, aceptado y entregado; el componente 08, que es corto y claro; y la sección «Archivo de entrada por aplicación» del 05.

### Parte 3 · Métodos transversales

Lo que hay. Nueve archivos, 78 KB. Son de dos clases muy distintas.

**Métodos de dominio**: investigación, análisis documental, comparación de alternativas y diagramas. Están bien escritos, en prosa clara, con ejemplos sintéticos y tablas que sirven. No tienen duplicación con el núcleo ni contenido de traspasos. El mantenedor no los había leído y no hay nada en ellos que cambie el diagnóstico; no hay motivo para tocarlos.

**Métodos de conducción**: `CAPACIDADES_Y_METODO_GENERAL.md`, `CONTROL_COLABORACION_Y_DECISIONES.md`, `NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md` y `ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md`. Aquí están, explicadas, las reglas que el núcleo repite en bloques.

Hallazgos:

- **La fuente única que busca RK-05 ya existe.** `CONTROL_COLABORACION_Y_DECISIONES.md` explica las reglas de opinión, acuerdo y ejecución, con una tabla de modalidades. `CAPACIDADES_Y_METODO_GENERAL.md`, «Conducción de principio a fin», tiene una tabla de diez situaciones que dice lo mismo que la viñeta más larga del bloque repetido, y se entiende mejor. La deduplicación no requiere escribir nada nuevo: requiere que los bloques remitan a estos dos archivos.
- **El kit incumple su propio método de redacción.** `NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md`, «Regla transversal»: integrar el contenido «en su ubicación argumental; no añadirlo automáticamente después del cierre ni mantener varios procedimientos aparentemente principales». El README, el manual, el checklist 07 y el método de organización tienen secciones añadidas después del cierre. `ORGANIZACION…`, «Actualizar el corte sin acumular instrucciones contradictorias», pide lo mismo para las memorias; el propio archivo trata el corte vigente en cuatro secciones distintas.
- **RK-02 ya tiene regla escrita.** Esa misma sección dice: «mantener una entrada operativa breve y un único corte vigente. Al cambiar estado, prioridad o versión, actualizar sus campos […]; no limitarse a anteponer otra cabecera». Un `AGENTS.md` que suma una sección por adopción la incumple. Lo que falta no es la regla, sino que `/kit-adoptar` la aplique.
- **Contenido de traspasos fuera de lugar.** `CAPACIDADES_Y_METODO_GENERAL.md` termina con «Adecuación del resultado y permisos por actor», que es una copia literal de un párrafo del prompt de reanudación sobre traspasos, sin relación con el resto del método.
- El índice `02_Metodos_Transversales/README.md` lista los métodos en dos tandas con formatos distintos; la segunda se añadió después.

### Parte 4 · Módulos especializados

Lo que hay. Catorce archivos, 200 KB. Cinco módulos de dominio suman 86 KB; el de migración, con sus tres archivos, 114 KB.

**Los cinco módulos de dominio están bien.** Documental, productos y soluciones, web, procesos e instalación recuperable tienen contenido propio, concreto y con ejemplos sintéticos: equivalencia de configuraciones, recorridos de escenarios, niveles de evidencia de un proceso, accesibilidad inicial con su fuente, tabla de afirmaciones de recuperación. El mantenedor no los había leído. No aparece en ellos ninguna regla de traspasos ni nada que contradiga los cambios hechos en 2.5.26 y 2.5.27. No hay motivo para tocarlos por ahora.

Dos observaciones menores sobre ellos:

- Cada módulo repite los mismos cinco párrafos de cierre: memoria única, «Conducción entre unidades», dos párrafos casi iguales al abrir «Organización documental del módulo», «Fuentes, memoria, decisiones…» y «Alcance y aceptación adaptados». Están ya en `03_Modulos_Especializados/README.md`, que es el acuerdo común.
- `03_Modulos_Especializados/README.md`, primera línea: la tabla del README principal tendría las «versiones y último cambio registrado». La columna de último cambio se quitó en MK-047; la frase quedó.

**El módulo de migración.** Su `README.md` tiene 420 líneas y 20 secciones. La estructura real es una secuencia de nueve pasos seguida de secciones que la amplían, y el propio archivo lo dice a mitad de camino, en «Guía de lectura y puntos de decisión». La separación de estado del proyecto, avance del traspaso y vigencia del paquete se explica en cinco lugares. Leído entero, la tesis del documento de continuidad se sostiene y se puede precisar: el módulo mezcla dos cosas que sirven a casos distintos.

| Sirve a cualquier recepción, también en el mismo disco | Sirve solo cuando hay copia, otra aplicación o varios proyectos coordinados |
|---|---|
| «Alcance vigente e inventario antes de seleccionar»: tratamiento explícito por archivo | «De la recepción al trabajo en destino»: copia, sucesión, coexistencia |
| «Cobertura real de lectura y recepción parcial» | «Preparar una entrada autónoma para el receptor» y «Reconciliar el recorrido parcial» |
| «Ejecución de verificadores»: leer el script antes de ejecutarlo | «Separación comprobada del material del receptor», guion del piloto y casos MIG-T |
| «Tres dimensiones independientes», en su parte de estado del proyecto | «Manifiesto e integridad», «Fuente viva, snapshot y derivado» |
| «Criterios de recepción y cierre»: explicar desde las fuentes, no decir «entendido» | «Historial y vigencia de traspasos», coordinador, matrices |

La columna izquierda es lo que los comandos `/kit-recibir` y `/kit-revisar` ya aplican, en veinte líneas. La derecha nunca se ejecutó. Para RK-04 esto da el corte: la ruta operativa corta es la columna izquierda; el anexo de referencia, la derecha.

Diferencias y observaciones:

| N.º | Qué dice un lado | Qué muestra el otro |
|---|---|---|
| P4-1 | `BASE_CONOCIMIENTO_PLATAFORMAS.md`, cabecera: «ninguna aplicación de destino fue instalada/probada»; tabla «Comparación de suficiencia documental», fila Claude Code: validación instalada «no realizada» | El mismo archivo, perfil P-02, «Observado 2026-10-12»: carga observada en carpetas sintéticas y en un proyecto real. Los casos C-01 a C-06 lo confirman |
| P4-2 | El mismo perfil P-02, «Pendiente»: «carga y comandos en sesión interactiva sobre un proyecto real» | Casos C-01 a C-06: seis ejecuciones en sesiones interactivas sobre proyectos reales |
| P4-3 | `Migracion…/README.md`, «Base de conocimiento por aplicación»: perfiles con «corte 2026-10-08» | La base declara v0.5 del 2026-10-12, con el perfil P-02 revalidado ese día |
| P4-4 | `AGENTS.md` de la raíz: el núcleo y los recursos se mantienen «sin nombres ni datos de proyectos» | `Migracion…/README.md`, cabecera: cita las unidades MK-045, MK-041 y MK-040. «Plataformas contempladas»: «por indicación humana se incluye OpenCode», que es una decisión de un caso y repite el perfil P-06 |

- **El núcleo depende de un archivo del módulo de migración.** Los componentes 05 y 08 remiten a `BASE_CONOCIMIENTO_PLATAFORMAS.md` para saber qué archivo carga cada aplicación y cómo se bloquea la escritura en una pausa. Eso lo necesita todo proyecto, migre o no. Si RK-03 o RK-04 reordenan el módulo, ese archivo es lo primero que hay que sacar de ahí.
- **El iniciador de traspaso confirma la cifra de lectura.** `INICIADOR_TRASPASO.md`, pasos 3 a 5, manda leer el README del kit, los componentes 01 a 08 íntegros y el módulo de migración íntegro: unos 265 KB, como dice el documento de continuidad. Su bloque para copiar, de 17 KB, incluye tres viñetas del bloque repetido y dos párrafos copiados del prompt de reanudación.
- **Tras MK-045 el procedimiento es uno**, como dice la memoria: comprobado. Pero las cinco secciones que preceden al bloque vuelven a enunciar partes de él.
- Erratas en `Migracion…/README.md`: «corte2026-10-08», «oficial2026-10-08», «consultada2026-10-08», «documentaciónV2», «kit2.5.23», y falta la línea en blanco antes de «Cobertura real de lectura y recepción parcial».

### Parte 5 · Recursos reutilizables

#### Plantillas

Las diez fichas, de la 01 a la 10, son neutrales y corresponden a los métodos y módulos que las citan. Varias tienen secciones añadidas al final, pero al ser formularios no estorba. Sin hallazgos que afecten al trabajo.

La plantilla 11, `11_AGENTS_BREVE.md`, cumple lo que promete: 57 líneas de reglas, una por línea, en lenguaje llano. Contrastada con el componente 05, el 04 y el método común, que es lo que el documento de continuidad dejó pendiente: no contradice ninguno. Le falta una cosa, que se describe a continuación.

#### Adaptador de Claude Code: los siete comandos

Leídos completos los siete `SKILL.md`, el instalador, la regla de pausa y el README del adaptador.

| N.º | Qué dice un lado | Qué muestra el otro |
|---|---|---|
| P5-1 | `kit-pausar`, paso 2; `kit-retomar`, paso 3; `kit-recibir`, paso 5; `kit-adoptar`, paso 5: dejar o actualizar «una línea de estado» en el archivo de reglas que se carga en cada sesión | `11_AGENTS_BREVE.md` no tiene esa línea ni un lugar para ella. Un proyecto creado con `/kit-iniciar` nace sin línea de estado. `05_AGENTS_PLANTILLA.md` dice que la memoria es «la única fuente de estado» |
| P5-2 | `Adaptadores/Claude_Code/README.md`, «Comandos»: «cada uno ocupa pocas líneas y lee del kit solo el documento que necesita» | `kit-iniciar`, paso 1: leer íntegro el iniciador 00 y aplicar su bloque, que manda leer el README del kit y los componentes 01 a 08 íntegros: cerca de 200 KB contando el iniciador, con el bloque repetido cinco veces |
| P5-3 | RK-01 del roadmap: que los demás documentos enlacen el estado en vez de repetirlo | `kit-cierre`, paso 3: «actualiza los documentos que repiten esos datos: entrada, decisiones, roadmap y registro de cambios». `kit-pausar`, paso 2: actualizar memoria, entrada y roadmap. Los comandos mantienen la repetición que el roadmap quiere quitar |
| P5-4 | `04_Recursos_Reutilizables/README.md`: comandos «para iniciar, adoptar, recibir, retomar, pausar y cerrar sesión» | Falta `/kit-revisar`; es la misma omisión del README principal |
| P5-5 | `Adaptadores/Claude_Code/README.md`, «Comprobado y no comprobado»: `/kit-revisar` no observado | Esta revisión es su primer uso; ver la sección 7 |

P5-1 y P5-3 son las dos caras de RK-01. Hoy conviven tres respuestas a «dónde se lee el estado del proyecto»: la memoria como fuente única (componente 05), todos los documentos que lo repiten (componentes 04 y 08, `kit-cierre`) y la línea en el archivo que se carga solo (los comandos, desde el caso C-05). La tercera es la única que se sostiene con evidencia, y es compatible con la primera si la línea dice el estado en cuatro palabras y remite a la memoria para el resto.

P5-2 importa para RK-07: el primer uso real de `/kit-iniciar` va a ser el más pesado de todos los comandos, y nadie lo ha visto. Es el comando que Felipe usará en cada proyecto nuevo.

Otras observaciones:

- `kit-revisar` no dice qué hacer con Git: autoriza dos escrituras y calla sobre commit, rama y subida. En un repositorio con reglas de rama y solicitud de revisión, como este, la sesión tiene que decidirlo sola.
- `kit-revisar` y `kit-recibir` hacen el inventario con la exclusión por defecto, que es solo `.git`. En esta carpeta el inventario trajo 792 archivos de `Historico/`, que no están en Git. No estorbó, porque el paso de clasificación los aparta, pero un proyecto con un entorno de Python o dependencias instaladas dentro produciría un inventario de decenas de miles de líneas. `kit-adoptar` sí advierte no inventariar entornos virtuales; los otros dos no.
- `instalar.py` instala y actualiza, pero no retira de la carpeta personal un comando que haya dejado de existir en el kit. Si un comando se renombra, queda el antiguo instalado.
- `pausa.settings.json` contiene la regla `Edit(/**)`. Esta revisión no la contrastó con la documentación vigente de permisos; el README del adaptador declara que se observó en una carpeta de prueba.

#### Código del adaptador y herramienta de inventario

Leídos completos `instalar.py`, `tiempo_por_proyecto.py`, `accesos_directos.ps1`, `inventario_traspaso.py` y sus tres archivos de pruebas. El código es corto, hace lo que su documentación dice y no escribe fuera de lo declarado. Las cantidades de pruebas que citan los README coinciden con los archivos: seis del instalador, siete de horas y nueve del inventario.

- **El inventario calcula el SHA-256 de cada archivo, sin límite de tamaño.** `/kit-recibir` y `/kit-revisar` lo ejecutan con la exclusión por defecto. El documento de continuidad anota que uno de los proyectos por recibir pesa 17 GB, con un entorno de Python y perfiles de navegador dentro: ahí el primer paso de la recepción tardaría mucho y produciría un inventario inmanejable. La herramienta ya acepta `--excluir`; falta que el comando lo use.
- `Inventario_y_Verificacion/README.md` presenta la herramienta solo como apoyo del módulo de migración. Hoy la usan dos comandos del adaptador que no pasan por ese módulo.
- Comprobado en esta sesión, con lectura y sin ejecutar nada del kit salvo el inventario: la copia instalada de `/kit-revisar` es idéntica a su fuente con la ruta sustituida, y los siete comandos están instalados.

#### Núcleo recuperable de Windows

Leídos completos los 14 scripts, sus cinco suites, el README, la validación, la procedencia y las huellas. Es un recurso heredado: el mantenedor actual no lo tocó.

- **Las 14 huellas de `HUELLAS.json` coinciden** con el SHA-256 que el inventario de hoy calculó para cada script. No se ejecutó la verificación de sintaxis ni la regresión: su último resultado es el declarado en `VALIDACION.md`, del 2026-10-05.
- **El código conserva datos del proyecto de origen.** `modulos/estado-instalacion.ps1` fija como parámetros base una letra de unidad, Docker, ComfyUI y un monitor; `motor-instalacion.ps1` pasa una letra de unidad al registrador de propiedad; `exportar-diagnostico.ps1` titula el informe con el nombre del proyecto de origen; un mensaje de `recuperacion-interfaz.ps1` está en voseo. `PROCEDENCIA.json` nombra el proyecto de origen y una decisión suya, y `ATRIBUCIONES.md` nombra personas. `REFERENCIAS_TECNICAS.md` advierte de «parámetros y nombres heredados» en las pruebas, pero los hay también en los módulos. El `AGENTS.md` de la raíz pide recursos «sin nombres ni datos de proyectos». La memoria del kit trata esto como un pendiente condicionado a una distribución futura; se anota aquí porque esta es la primera vez que el mantenedor lo ve en el código.

### Registros históricos

Leídos en parte: del `CHANGELOG.md`, la lista de sus 76 entradas y las diez primeras completas; del `REGISTRO_MEJORAS_KIT.md`, sus títulos y las unidades MK-047 a MK-051.

| N.º | Qué dice un lado | Qué muestra el otro |
|---|---|---|
| H-1 | `AGENTS.md` de la raíz: el changelog es la fuente de la «evolución de versiones». RK-06 propone separar en él los cambios de método del registro operativo | Las siete entradas más recientes del changelog son unidades MK «sin cambio metodológico». Trece entradas antiguas son integraciones, publicaciones o sincronizaciones. La práctica actual sigue alimentando lo que RK-06 quiere separar |
| H-2 | `CONTRIBUTING.md`, «Seguimiento de mejoras»: usar el registro para relacionar problema, regla, brecha, propuesta y comprobación | El registro llega hasta MK-051. MK-052 y MK-053 están en el changelog y en la memoria, pero no en el registro |
| H-3 | Una unidad llamada «orden editorial del CHANGELOG» ordenó las entradas | El orden sigue siendo mixto: descendente hasta la 2.4.8, luego de 2.4 a 2.0 descendente, luego de 2.4.1 a 2.4.7 ascendente, y al final seis notas de integración |

Las entradas MK-047 a MK-053 del changelog respetan la regla de no copiar identificadores de Git.

## 3. Mapa del proyecto

### Qué hay

El kit tiene 101 archivos en Git. De los 525 KB de documentación de método, unas tres cuartas partes tratan de cómo conducir el trabajo y conservar la continuidad, y una cuarta parte de cómo hacer el trabajo.

| Capa | Archivos | Tamaño | Qué es | Estado tras leerla |
|---|---|---|---|---|
| Conducción y continuidad | `README.md`, `MANUAL_USUARIO.md`, iniciador 00, núcleo 01 a 08, cuatro métodos de conducción | 280 KB | Reglas de permisos, memoria, estado, pausa, recepción | Sobre-especificada y repetida; aquí están casi todos los hallazgos |
| Migración | Tres archivos del módulo | 114 KB | Traspasos, copias, coordinación, perfiles de aplicación | Mezcla lo que sirve siempre con lo que nunca se ejecutó |
| Dominio | Cuatro métodos, cinco módulos, diez fichas | 131 KB | Investigar, analizar, comparar, documentar, evaluar, web, procesos, instalar | Sana; sin cambios que proponer |
| Herramientas | Adaptador de Claude Code, inventario, núcleo de Windows | 160 KB con pruebas | Comandos, scripts y código de referencia | Los comandos son lo que hoy se usa; con cinco desajustes |
| Mantenimiento | Memoria, continuidad, roadmap, casos, registro, relevo, changelog | 290 KB | Registros de quienes mantienen el kit | Al día, salvo lo anotado |

### Qué depende de qué

- **Los comandos dependen de pocos archivos del núcleo.** `/kit-iniciar` del iniciador 00 y, a través de él, de todo el núcleo; `/kit-adoptar` de los componentes 04 y 05, la plantilla 11 y el changelog; `/kit-retomar` del 06 solo como consulta; `/kit-pausar` del 08; `/kit-recibir` y `/kit-revisar` de la herramienta de inventario. Tres comandos remiten al perfil P-02.
- **El núcleo depende del módulo de migración** en un punto: los componentes 05 y 08 remiten a `BASE_CONOCIMIENTO_PLATAFORMAS.md`.
- **Los bloques para copiar dependen entre sí por copia**, no por enlace: 00, 01, 05, 06 y el iniciador de traspaso llevan el mismo texto.
- **Todos los módulos dependen de `03_Modulos_Especializados/README.md`**, el acuerdo común, y este del componente 04 y del método común.
- **Fuera del repositorio**, los comandos instalados en la carpeta personal apuntan al kit por ruta absoluta.

### Estado real de cada entregable

«Comprobado» se refiere a lo que consta; esta revisión no ejecutó pruebas. «Aceptado» significa integrado en la rama principal con la autorización que registra la memoria; ningún entregable tiene una aceptación humana propia y escrita.

| Entregable | Elaborado | Comprobado | Aceptado |
|---|---|---|---|
| Núcleo 01 a 08, versión 2.5.27 | Sí | Enlaces y bloques, según la memoria. En uso real, solo las partes que los comandos citan: etapa 0 no, memoria y pausa sí | Integrado |
| Iniciador 00 y bloques para copiar | Sí | Ningún caso registrado de uso por copia ni mediante `/kit-iniciar` | Integrado |
| Métodos transversales | Sí | Ningún caso registrado desde este mantenimiento | Integrado |
| Cinco módulos de dominio y diez fichas | Sí | Ningún caso registrado desde este mantenimiento | Integrado |
| Módulo de migración 1.2.2 | Sí | Nunca ejecutado con copia ni hacia otra aplicación | Integrado |
| Perfil P-02 de Claude Code | Sí | Observado en carpetas de prueba y en proyectos reales | Integrado |
| `/kit-recibir`, `/kit-adoptar`, `/kit-retomar` | Sí | Observados en seis casos reales; los ajustes del 13 de octubre, no | Integrado |
| `/kit-revisar` | Sí | Observado por primera vez en esta revisión | Integrado |
| `/kit-iniciar`, `/kit-pausar`, `/kit-cierre` y su bitácora | Sí | No observados | Integrado |
| `instalar.py` | Sí | Seis pruebas declaradas; copia instalada contrastada hoy | Integrado |
| `inventario_traspaso.py` | Sí | Nueve pruebas declaradas, una omitida en Windows; usado hoy sobre 915 archivos | Integrado |
| `tiempo_por_proyecto.py` | Sí | Siete pruebas y una ejecución real declaradas | Integrado |
| `accesos_directos.ps1` | Sí | Declarado en PowerShell 5.1 y 7; doble clic no probado | Integrado |
| Bloqueo de pausa | Sí | Observado solo en una carpeta de prueba | Integrado |
| Núcleo de Windows | Sí | Validación declarada del 2026-10-05; huellas contrastadas hoy | Integrado |

## 4. Riesgos para continuar el trabajo

1. **Corregir una regla en una copia y no en las otras cinco.** Mientras el bloque siga repetido, cualquier cambio de una regla del núcleo puede dejar el kit diciendo dos cosas. Es el riesgo más probable, porque RK-01 obliga a tocar justo esas reglas.
2. **El primer `/kit-iniciar` real.** Es el comando de todo proyecto nuevo, nadie lo ha visto funcionar y manda leer cerca de 200 KB antes del diagnóstico. Si la sesión se queda corta de contexto o tarda, se sabrá recién ahí.
3. **Recibir un proyecto grande con el inventario por defecto.** Con 17 GB y un entorno de Python dentro, el paso 1 de `/kit-recibir` puede tardar mucho y devolver decenas de miles de filas.
4. **Subir la versión sin abaratar antes la adopción.** Deduplicar toca bloques del núcleo, así que cambia la versión. Cada proyecto que declare 2.5.27 verá una versión nueva, y adoptarla costó trece documentos en el caso C-03. Si la versión nueva no trae también RK-01 y RK-02, se repite ese costo sin ganar nada.
5. **Reordenar el módulo de migración y romper el núcleo.** Los componentes 05 y 08, tres comandos y el README del adaptador enlazan `BASE_CONOCIMIENTO_PLATAFORMAS.md` dentro del módulo.
6. **Proyectos con y sin línea de estado.** Los recibidos o pausados con los comandos actuales tienen la línea; los creados con `/kit-iniciar` no. Una sesión nueva no puede confiar en que esté.
7. **Textos vigentes que afirman algo ya superado.** «Validación instalada: no realizada» o «seis comandos» pueden llevar a otra sesión, o a otra IA, a repetir trabajo o a ignorar `/kit-revisar`.
8. **`Historico/` sin decisión.** Son 12 MB locales, fuera de Git, que según `.gitignore` pueden contener datos de proyectos particulares. No se pierde nada mientras nadie la toque, pero cada inventario de la carpeta la recorre entera.
9. **Límite de esta revisión.** No se ejecutó ninguna prueba ni se consultó documentación externa. Lo que aquí figura como comprobado por otros sigue siendo declarado.

## 5. Preguntas para el responsable humano

1. **¿El kit debe seguir sirviendo para pegar bloques en un chat que no lee archivos?** De esta respuesta depende casi todo. Si la respuesta es no, los bloques de 00, 01, 05 y 06 pueden quedar en una docena de líneas que remiten a un solo archivo de reglas, y el núcleo baja cerca de una quinta parte. Si es sí, hay que conservar un bloque completo, pero uno, no seis.
2. **¿Dónde se lee el estado de un proyecto?** Propuesta: una línea en `AGENTS.md` con el estado en pocas palabras y la versión del kit, que remite a la memoria para el resto; los demás documentos enlazan y no repiten. ¿La acepta como regla?
3. **¿Prevé un traspaso con copia entre carpetas o hacia una aplicación sin acceso al disco?** Si no lo prevé, la parte derecha del módulo de migración pasa a anexo de referencia sin esperar un caso.
4. **¿Qué se hace con `Historico/`, con `temp/` y con la carpeta vacía `02_Metodos_Transversales/Evidencia_y_Recuperacion`?** Las tres son locales y están fuera de Git.
5. **¿Los datos del proyecto de origen en el núcleo de Windows se dejan hasta que haya una distribución, como dice la memoria, o se neutralizan ahora?** Neutralizarlos cambia el código y obliga a repetir su regresión y sus huellas.
6. **¿Autoriza el lote de correcciones chicas de la sección 6**, que no cambia ninguna regla ni la versión?
7. **¿Autoriza preparar una versión nueva con RK-05, RK-01 y RK-02 juntos**, para presentársela antes de integrarla?

## 6. Qué convendría actualizar

Todo lo siguiente es propuesta. Nada se aplicó.

### En la memoria del kit

- Reemplazar «Primera tarea de la próxima sesión: ejecutar `/kit-revisar`» por su resultado y el enlace a este documento.
- Quitar «Aún no observado en uso» de la línea de MK-049.
- Retirar de «Lectura para retomar» la frase que trata las propuestas de estructura como hipótesis: ya tienen lectura completa detrás.
- Cambiar el nombre del documento de continuidad en `AGENTS.md` de la raíz solo si se escribe uno más reciente; hoy sigue vigente, con las precisiones de abajo.

### En el roadmap

| ID | Propuesta |
|---|---|
| RK-14 | Cerrar: aplicada con esta revisión |
| RK-05 | Subir de baja a alta. Evidencia nueva: seis copias del bloque, cinco de ellas literales, y unos 28 KB sobrantes en el núcleo. La fuente única ya existe en `CONTROL_COLABORACION_Y_DECISIONES.md` y `CAPACIDADES_Y_METODO_GENERAL.md` |
| RK-01 | Dejar de ser hipótesis. Reformular: el núcleo dice dos cosas opuestas sobre el estado y los comandos una tercera. Alcance concreto: componentes 04, 05 y 08, plantilla 11, `/kit-cierre` y `/kit-pausar` |
| RK-02 | Pasar a «Comandos y herramientas». La regla ya está escrita en el método de organización; falta que `/kit-adoptar` reemplace el bloque de reglas en vez de sumar una sección. No cambia la versión |
| RK-03 | Dejar de ser hipótesis. Evidencia medida: cinco párrafos del prompt de reanudación, 27 casillas del checklist, el 29 % del manual y la sección final del método común. Destino: el módulo de migración |
| RK-04 | Añadir el corte por secciones de la parte 4 de este documento. La espera de un caso con copia depende de la pregunta 3 |
| RK-06 | Añadir que el orden del changelog es mixto y que las unidades sin cambio de versión siguen entrando en él |
| RK-07 | Marcar `/kit-revisar` como observado. Anotar que `/kit-iniciar` es el más pesado y el más urgente de observar |
| Nuevo | Sacar los perfiles de aplicación del módulo de migración: el núcleo y el adaptador dependen de ellos. Prioridad media |
| Nuevo | Que `/kit-recibir` y `/kit-revisar` excluyan del inventario entornos, dependencias instaladas y perfiles, como ya advierte `/kit-adoptar`. Prioridad alta, antes de recibir un proyecto grande |
| Nuevo | Que `/kit-revisar` diga qué hacer con Git y cómo tratar una carpeta local excluida de Git. Prioridad baja |
| Nuevo | Que `instalar.py` retire los comandos instalados que ya no existen en el kit. Prioridad baja |
| Pendientes de la 2.5.24 | La carpeta vacía es local y no está en Git: se resuelve borrándola. Las ubicaciones fuera del árbol de referencia están confirmadas: `docs/07-evidencias/` y `prototypes/` |

Orden sugerido: primero el lote de correcciones chicas; después una sola versión con RK-05, RK-01 y RK-02, que abarata toda adopción posterior; RK-03 y RK-04 en una versión siguiente, cuando esté respondida la pregunta 3.

### Lote de correcciones chicas, sin cambio de versión

- README principal y `04_Recursos_Reutilizables/README.md`: siete comandos, con `/kit-revisar`, y las horas por proyecto.
- README principal, «Mejora continua del kit»: enlazar el documento de continuidad y presentar el relevo como antecedente; completar la descripción de `Mantenimiento/` en el árbol.
- `MANUAL_USUARIO.md`: una sección corta sobre los comandos, que puede incluir RK-08, y la línea en blanco que falta.
- `BASE_CONOCIMIENTO_PLATAFORMAS.md`: cabecera, tabla de suficiencia y «Pendiente» del perfil P-02 al día con lo observado.
- `Migracion…/README.md`: fecha de corte de los perfiles, seis erratas de espacios y la línea en blanco.
- `03_Modulos_Especializados/README.md`: quitar «y último cambio registrado».
- `Adaptadores/Claude_Code/README.md`: `/kit-revisar` observado; corregir «lee solo el documento que necesita» para `/kit-iniciar`.
- `Inventario_y_Verificacion/README.md`: mencionar su uso por los comandos.
- `CONTRIBUTING.md`: la regla de ejecutar `instalar.py` tras cambiar un comando.
- `REGISTRO_MEJORAS_KIT.md`: entradas de MK-052 y MK-053.
- Erratas del núcleo: «etapa0» y el título duplicado del componente 05. Estas dos tocan archivos del núcleo sin cambiar reglas.

### En el documento de continuidad

Es un documento fechado y no se reescribe. Conviene añadirle una nota con fecha, o recogerlo en la memoria:

- **Sección 4, «Duplicación».** Dice que la misma regla vive en cuatro o cinco archivos. Medido: un bloque de catorce reglas está copiado seis veces, y otros tres párrafos entre cuatro y seis.
- **Sección 4, «Tamaño».** Los 265 KB quedan confirmados.
- **Sección 4, tesis.** Se sostiene y se precisa: el problema está en la capa de conducción y en el módulo de migración. La capa de dominio, una cuarta parte del kit, está sana y no se había leído.
- **Sección 8.** Queda superada: todo lo listado como no leído se leyó, salvo `Historico/`, el relevo y la mayor parte del changelog y del registro.
- **Sección 8, consecuencias.** La plantilla 11 se contrastó con el componente 04 y el método común: no los contradice. Le falta la línea de estado.
- **Sección 9.** Dos puntos pasan a comprobados: `/kit-revisar` se usó sobre un proyecto, y una sesión nueva abierta sobre la carpeta del kit cargó las reglas de `AGENTS.md` a través de `CLAUDE.md` y condujo la primera tarea desde los archivos.

## 7. Primer uso real de `/kit-revisar`

Para anotar como caso en [casos reales](CASOS_DE_TRASPASO.md), cuando el responsable lo indique. El comando autoriza dos escrituras y esta sería una tercera.

Contexto: repositorio del kit, 915 archivos, 101 en Git, con una carpeta local de respaldos de 792 archivos. Sesión nueva de Claude Code en la extensión de VS Code.

Funcionó:

- El inventario y la clasificación apartaron lo histórico y lo binario antes de leer.
- El plan de lectura en cinco partes se presentó en el chat y se cumplió en ese orden.
- La escritura por partes: el documento se creó al terminar la primera y se amplió cinco veces. La conversación superó con holgura lo que cabe en una sola lectura; sin esa regla se habría perdido lo leído.
- No se corrigió nada, pese a que varias erratas eran de una palabra.
- Leer los scripts sin ejecutarlos no impidió contrastar las huellas, porque el inventario ya trae el SHA-256 de cada archivo.

Costó:

- Cerca de 1 MB de lectura ocupa una sesión entera.
- Un archivo de 70 KB no cabe en una lectura de la aplicación y hubo que pedirlo en dos tramos.

Huecos del comando:

- No dice qué hacer con Git. Aquí se resolvió con las reglas del repositorio: rama y solicitud de revisión, sin integrar.
- No dice cómo tratar una carpeta que existe en disco y no en Git.
- En un proyecto que es solo documentación, «diferencias entre documentos y entregables» se vuelve «diferencias entre documentos», y funciona igual.
- Prohíbe ejecutar scripts, y eso incluye las pruebas automáticas del propio proyecto. En un repositorio con pruebas que solo escriben en carpetas temporales, la columna «comprobado» queda apoyada en lo que otros declararon.
- Pide el mapa, los riesgos y las preguntas al final, que es cuando menos margen queda. Conviene que el comando pida ir anotando candidatos a riesgo y a pregunta en cada parte.
