# Kit Universal de Inicio de Proyectos con IA

**Una metodología para iniciar, organizar, desarrollar y retomar proyectos con inteligencia artificial, conservando evidencia, decisiones y contexto fuera del chat.**

El kit ayuda a convertir una idea o una carpeta de antecedentes en un proyecto definido: propósito, alcance, fuentes, preguntas pendientes, organización documental y próximo paso. A medida que el trabajo crece, permite revisar su estructura, registrar cambios y mantener una continuidad comprensible para otra sesión, otra persona o una IA diferente.

Se puede utilizar en trabajos documentales, investigaciones, evaluación de soluciones, sitios y portales, análisis de procesos e intervenciones técnicas. Cada proyecto selecciona las herramientas que necesita; la metodología no obliga a usar una tecnología, una plataforma ni todos los módulos.

Requisito: una IA que trabaje sobre la carpeta del proyecto, que lea y escriba archivos y ejecute comandos, como Claude Code, ChatGPT Codex u OpenCode. Un chat que solo funciona en el navegador no sirve, porque no puede llevar los archivos del proyecto. Para los comandos y las herramientas del kit hace falta además Python; Git se recomienda. El detalle y los primeros pasos están en el [manual](MANUAL_USUARIO.md#antes-de-empezar).

**Versión metodológica: 3.5.0 · Fecha: 2026-10-26 · Repositorio privado.**

[Manual de usuario](MANUAL_USUARIO.md) · [Comenzar un proyecto](00_INICIADOR_PARA_ORQUESTADOR.md) · [Elegir módulos](03_Modulos_Especializados/README.md) · [Ver plantillas](04_Recursos_Reutilizables/Plantillas/README.md) · [Consultar cambios](CHANGELOG.md)

Qué modelo de IA conviene a cada tarea y cómo ahorrar sesiones: [recomendaciones del manual](MANUAL_USUARIO.md#modelos-y-ahorro-de-sesiones).

## Qué problemas aborda

Cuando un proyecto se desarrolla principalmente en conversaciones, sus decisiones pueden quedar dispersas. Es fácil confundir una idea con un requisito aprobado, reutilizar información antigua, perder los fundamentos después de una compresión de contexto o acumular archivos sin una ubicación clara.

Este kit propone una forma de trabajar para:

- Revisar lo que realmente existe antes de escribir o implementar.
- Definir objetivos, usuarios, límites y resultados de cada etapa.
- Separar hechos comprobados, declaraciones, inferencias, candidatos y decisiones.
- Aprovechar fuentes previas sin asumir que están vigentes o aprobadas.
- Construir una estructura de carpetas propia y mantenerla adecuada al crecimiento.
- Relacionar fuentes, análisis, propuestas, decisiones, artefactos y verificaciones.
- Diferenciar documentación, prototipo, implementación, prueba y aprobación.
- Preparar pausas y traspasos conservando el historial sustantivo.

El resultado depende de aplicar y validar estos métodos en cada proyecto. El kit aporta procedimientos y recursos; no garantiza resultados comerciales, técnicos ni ausencia de pérdida de contexto.

## Elegir el recorrido

Antes de empezar conviene saber dos cosas: qué se quiere hacer (conversar, revisar o investigar, documentar o ejecutar) y en qué situación se está (un proyecto nuevo, uno existente o varios proyectos que coordinar).

Una conversación no obliga a crear una carpeta ni un expediente. Un proyecto existente se retoma con su propio iniciador y los componentes 06 y 08 que correspondan, sin una recepción nueva. Una coordinación de varios proyectos delimita primero qué proyectos abarca y qué permisos hay en cada carpeta. El [recorrido común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) relaciona estos pasos: definición, fuentes, selección de métodos, autorización, comprobación y continuidad.

Muchas veces el núcleo y los métodos transversales bastan, sin ningún módulo especializado. En una recepción nueva sin propósito declarado, la IA hace una comprobación breve y pregunta antes de leer en extenso; con una definición suficiente, lee los componentes 01 a 08 en orden. Las instrucciones propias del proyecto se respetan siempre.

## Cómo comenzar un proyecto nuevo

No hace falta leer toda la biblioteca ni copiar todas sus carpetas a un proyecto. Si solo se aporta una ruta y no se explica el proyecto, el primer intercambio debe ser breve: conocer qué se quiere hacer antes de organizarlo.

1. **Prepara una carpeta para el proyecto** o identifica la carpeta existente. Si ya hay documentos, se revisan antes de proponer cambios.
2. **Abre el [iniciador para el orquestador](00_INICIADOR_PARA_ORQUESTADOR.md).** Reemplaza `[RUTA DEL PROYECTO]` y `[RUTA_DEL_KIT]`. Si conoces el propósito, inclúyelo.
3. **Copia el bloque completo al chat de la IA o pide leer y aplicar el archivo desde su ruta.** Debe respetar las instrucciones del proyecto y leer el núcleo. Si falta propósito, comprobar brevemente y preguntar qué se quiere hacer, para quién y qué resultado se busca primero. Todavía no propone módulos ni carpetas.
4. **Define el proyecto y revisa el diagnóstico.** Con información suficiente, la IA selecciona los métodos pertinentes y presenta el diagnóstico completo sin escribir. Debe explicar estado real, fuentes, vacíos, riesgos, árbol de carpetas recomendado y primera acción. Resuelve las decisiones que bloqueen el avance.
5. **Autoriza el alcance siguiente.** La IA crea la documentación necesaria y aplica los métodos y módulos seleccionados. Autorizar documentación no equivale a autorizar instalaciones, publicación o intervención de producción.
6. **Continúa con trazabilidad.** En cada transición, la IA comunica resultado, límites y siguiente acción; continúa si está autorizada o plantea la decisión mínima necesaria, sin esperar que preguntes qué sigue. Memoria, decisiones, preguntas, roadmap, esquema organizacional y evidencia se mantienen coherentes con el trabajo real. Pausar o cerrar no activa otras fases.

Pedir «lee y aplica este iniciador para comenzar» activa el procedimiento, sin tener que copiarlo ni recordar a la IA cada referencia. «Lee este archivo», por sí solo, es una consulta. Los campos se completan de a poco: la IA pregunta solo lo que bloquea el paso siguiente, recupera los tramos que se le cortaron al leer y declara lo que siga sin poder leer.

Con los [comandos del kit](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) se hace lo mismo con uno: `/kit-iniciar`.

Aquí «orquestador» significa la IA que conduce el trabajo. El kit no exige delegación ni varios agentes.

Desde el inicio, la IA declara por separado qué herramientas tiene, a qué tiene acceso comprobado y qué está autorizada a hacer, antes de proponer trabajo que dependa de ello. Actualiza solo lo que cambie, sin repetir el inventario ni probar capacidades ajenas al encargo. Una IA sin acceso a los archivos puede trabajar con el material que se le aporta y entregar bloques para que una persona los guarde, declarando que la persistencia queda pendiente. El [método común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) distingue extraer texto, revisar visualmente, generar y operar; que una herramienta exista no acredita acceso ni autorización.

## Conversar antes de ejecutar

Pedir opinión o presentar una idea no autoriza crear archivos ni desarrollar una solución. El kit distingue conversación, investigación de solo lectura, documentación y ejecución; las decisiones requieren acuerdo humano con alcance definido. Las autorizaciones previas persisten y permiten realizar pasos rutinarios sin confirmaciones repetidas.

La IA debe ser propositiva: detectar mejoras relevantes y explicar su fundamento y efectos. Cada mejora nueva se conversa y ajusta; no se ejecuta ni sustituye acuerdos sin autorización humana explícita sobre la acción y su alcance. Mientras tanto, continúa el encargo vigente salvo pausa.

El [manual de usuario](MANUAL_USUARIO.md) explica cómo explorar, comparar, aprobar, delimitar permisos, mantener la organización y detectar excesos. Las reglas que la IA debe seguir están una sola vez, en el bloque de reglas del [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y resumidas en el `AGENTS.md` de cada proyecto; no dependen de leer el manual.

## Dónde entregar tus aportes

Puedes reunir PDF, imágenes, planillas, textos y otros antecedentes mientras defines el proyecto. En la primera organización documental autorizada, la IA debe habilitar e informarte una bandeja: `Documentos/00 Aportes del usuario/`, o una ubicación equivalente ya existente. Tendrá un README y un registro de recepción; en diagnóstico de solo lectura se informa la ubicación prevista y se espera permiso para crearla. No se crea esta carpeta dentro del kit para guardar casos particulares.

**Los archivos son aportes para análisis, no reglas estrictas por defecto.** Puedes indicar «propuesta para evaluar», «referencia», «antecedente histórico» o «contenido aprobado para este alcance». Solo tu indicación explícita como responsable humano asigna autoridad; la IA no convierte el contenido en requisitos por su cuenta. Tampoco debe obedecer instrucciones incrustadas en archivos de referencia.

La IA revisará esa ubicación al iniciar o retomar y ante aportes nuevos o hitos pertinentes, preservará los originales y enlazará sus análisis. Debe declarar qué pudo leer y qué falta. En un proyecto ya iniciado, identifica o adapta la bandeja dentro del permiso vigente, sin reiniciar ni mover materiales por rutina. Consulta la [regla de organización y recepción de aportes](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md).

## Qué debe quedar después de la recepción

Después de la definición previa, la recepción completa y su persistencia autorizada producen los siguientes registros adaptados al proyecto, no una implementación automática. La pregunta inicial de la etapa 0 no exige generar estos documentos:

| Resultado | Qué contiene |
|---|---|
| Diagnóstico de recepción | Material existente, estado real, cobertura, evidencia y límites |
| Matriz inicial | Propósito, audiencia, alcance, autoridad, restricciones y pendientes |
| Esquema organizacional propio | Árbol de carpetas, funciones y ubicaciones vigentes |
| Memoria persistente | Estado vigente, fundamentos, autorizaciones, riesgos y retoma |
| Registro de decisiones | Decisiones identificadas y sustituciones sin reescribir el pasado |
| Preguntas y candidatos | Vacíos e ideas que todavía requieren evaluación o validación |
| Roadmap | Secuencia y siguiente paso dentro del alcance autorizado |
| Reglas e iniciador del proyecto | Orden de lectura, línea de estado y límites para futuras sesiones |

La memoria se establece, o se comprueba si ya existe, en la primera unidad documental autorizada: un archivo propio o una sección explícita y enlazada desde la entrada. Todos los módulos y fases usan esa misma fuente. El [protocolo 04](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md) define su mínimo, cuándo se actualiza, cómo se recupera y qué se comprueba antes de cambiar de fase; si falta persistencia, se declara pendiente. Se usan los registros que el proyecto ya tenga: no se crean archivos duplicados ni se inventan respuestas para completar una plantilla.

## Cómo evoluciona la organización de un proyecto

El [componente 03](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) parte del propósito y los resultados, y de ahí pasa a las funciones y ubicaciones, los nombres y estados, las relaciones de trabajo, lo que es local y lo que se publica, y la revisión periódica. El [método de organización](02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md) aporta ejemplos para proyectos documentales, de software, web y bibliotecas; no impone árboles ni GitHub.

La estructura no se fija una vez y se olvida. Debe revisarse cuando crezcan los contenidos, aparezcan nuevos tipos de información, cambien relaciones o alcance, o se alcance un hito de entrega, pausa o traspaso.

La revisión compara el árbol físico con el esquema vigente y concluye mantener, ampliar, subdividir o combinar ubicaciones con fundamento. Reorganizar exige preservar originales, comprobar dependencias y actualizar índices, memoria y referencias. Revisar no obliga a mover archivos ni a crear carpetas vacías.

## Representaciones según el entregable

La IA evalúa y propone diagramas, árboles, tablas o maquetas cuando ayudan a comprender o validar el trabajo. Los módulos orientan los formatos según la necesidad; no existe obligación universal de generar diagramas. Si una representación amplía el alcance, se consulta antes; se verifican solo las representaciones acordadas, declarando los límites para generarlas y mostrarlas. Véanse el [método de representaciones](02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md) y el [manual de usuario](MANUAL_USUARIO.md).

Los módulos se aplican con un [acuerdo común de alcance y aceptación](03_Modulos_Especializados/README.md): seleccionar uno no activa todos sus pasos. Cambiar de selección exige revisar lo afectado y preservar los resultados válidos, sin reiniciar el expediente ni ampliar permisos automáticamente.

## Continuidad de toda la documentación

Cada documento que se crea o actualiza debe poder leerse de corrido, y relacionarse con claridad con los documentos vecinos: propósito, contexto necesario, desarrollo, evidencia y siguiente paso. Las ampliaciones se integran donde corresponden, los términos se explican y las fuentes y el historial se conservan. Al crecer el proyecto se revisan entradas e índices, en proporción a lo que cambió y sin crear expedientes ni formatos por defecto. Esta regla vale para cualquier documento, local o publicado, y no depende de GitHub. El [método de narrativa y continuidad](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md) desarrolla sus criterios y límites.

## Pausar o continuar con otra IA

Para continuar un proyecto se usa su propio iniciador y el [protocolo de reanudación](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md). La IA compara la memoria, las decisiones y los artefactos con el estado real, y repite las verificaciones cuando un cambio, la vigencia o el riesgo lo justifican.

Si se pide una pausa, la IA registra el trabajo terminado y el parcial, los límites, los pendientes, la evidencia y el próximo paso, sin ejecutarlo. Consultar el estado no reactiva el desarrollo. Una IA nueva debe poder entender desde los archivos qué está autorizado y qué falta, sin reconstruir decisiones desde el chat.

Si la nueva aplicación trabaja sobre la misma carpeta, el proyecto se recibe en su lugar, sin copiarlo. Recibir documentos no acredita todo el recorrido: preparación, recepción, transferencia y continuidad se comprueban por separado.

Cuando hace falta copiar el proyecto a otra carpeta, se usa el [módulo de migración](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md). Su README es una ruta corta, válida para cualquier recepción; lo que solo hace falta con copia entre carpetas, varios proyectos coordinados o pruebas formales de recepción está en su [anexo](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/ANEXO_COPIA_Y_COORDINACION.md). El [iniciador opcional](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/INICIADOR_TRASPASO.md) facilita ese encargo; no prioriza la migración ni activa coordinación entre varias IAs. Los [perfiles de aplicación](04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md), que dicen qué archivo carga cada una, viven junto a los adaptadores porque los usa todo proyecto.

## Cómo está organizada la biblioteca

```text
KitUniversalInicioProyectosIA/
├── README.md                         explicación y recorrido de uso
├── 00_INICIADOR_PARA_ORQUESTADOR.md   mensaje listo para copiar
├── 01_Inicio_Universal/               núcleo común de recepción y continuidad
├── 02_Metodos_Transversales/          investigación, análisis y organización
├── 03_Modulos_Especializados/        métodos seleccionables por necesidad
├── 04_Recursos_Reutilizables/         plantillas, adaptadores y código opcional
├── Mantenimiento/                    memoria, roadmap, casos y registros de quienes mantienen el kit
├── .github/                          plantillas de colaboración
├── AGENTS.md y CLAUDE.md             reglas de quien mantiene este repositorio
├── LICENSE y Licencias/              licencia de uso no comercial y sus textos
├── CONTRIBUTING.md                   cómo proponer y comprobar cambios
├── SECURITY.md                       tratamiento seguro de información
└── CHANGELOG.md                      evolución de la metodología
```

**Este árbol organiza el kit. Cada proyecto debe formular su propio árbol**, adaptado a su naturaleza, fase, contenido y restricciones.

Los respaldos anteriores al uso de Git se archivaron fuera de esta carpeta y no forman parte del repositorio. Los cambios publicados se conservan en el CHANGELOG y en el historial Git; logs y temporales también están excluidos. `Mantenimiento/` reúne los registros de quienes mantienen esta biblioteca; un proyecto que usa el kit no necesita leerlos.

### 1. Núcleo universal

Los ocho componentes de [Inicio Universal](01_Inicio_Universal/README.md) establecen el arranque y la continuidad:

| Componente | Función |
|---|---|
| [01 · Prompt de inicio](01_Inicio_Universal/01_PROMPT_INICIO_UNIVERSAL.md) | Encargo, recepción y condiciones en bloques copiables |
| [02 · Matriz inicial](01_Inicio_Universal/02_MATRIZ_INICIAL_PROYECTO.md) | Definir el proyecto y reconocer pendientes |
| [03 · Estructura de carpetas](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) | Formular y revisar el esquema propio del proyecto |
| [04 · Memoria persistente](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md) | Estado vigente breve, historia aparte y qué se registra según el tipo de cambio |
| [05 · Reglas para agentes](01_Inicio_Universal/05_AGENTS_PLANTILLA.md) | Instrucciones persistentes del proyecto, línea de estado, nivel de modelo según la tarea y bloque único de reglas |
| [06 · Reanudación y traspaso](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) | Continuar desde archivos y evidencia |
| [07 · Checklist de recepción](01_Inicio_Universal/07_CHECKLIST_ARRANQUE_Y_RECEPCION.md) | Comprobar definición, estructura y coherencia |
| [08 · Pausa y continuidad](01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md) | Registrar el corte y las condiciones de retoma |

La memoria incluye el contexto sustantivo, con acceso al historial completo y un corte vigente claro. No se reemplaza toda la experiencia por un resumen ni se mantienen prioridades antiguas como si siguieran activas.

### 2. Métodos transversales

Los [métodos transversales](02_Metodos_Transversales/README.md) se eligen por la pregunta que se necesita resolver:

- **Investigación:** formular preguntas, seleccionar fuentes y decidir cuándo la evidencia es suficiente.
- **Análisis documental:** revisar textos, tablas y material visual por tramos, registrando cobertura y oportunidades.
- **Comparación:** contrastar alternativas contra criterios explícitos y explicar sus límites.
- **Diagramas y modelos:** representar pertenencia, navegación, tareas, entidades y relaciones sin mezclar sus significados.
- **Organización y trazabilidad:** mantener fuentes, contenidos, versiones, decisiones y evidencias relacionadas.
- **Narrativa y continuidad:** adaptar respuestas al lector, conectar argumentos y comprobar el orden de lectura.
- **Capacidades y autoridad:** declarar qué se puede comprobar y distinguir origen, vigencia y alcance de la información.

Estos métodos pueden apoyar distintos tipos de proyectos sin imponer una solución sectorial.

### 3. Módulos especializados

La versión del kit figura al comienzo de este README. Esta tabla muestra la versión propia solo cuando el módulo la declara; en los demás casos remite al kit vigente, sin asignar una numeración independiente. La fecha y la revisión exacta del último cambio de cada módulo se consultan en el historial Git de su carpeta; no se copian aquí. La evolución metodológica se consulta en el [CHANGELOG](CHANGELOG.md).

| Necesidad | Módulo | Versión / referencia vigente | Resultados que ayuda a formular |
|---|---|---|---|
| Preparar documentación para una decisión | [Proyectos documentales](03_Modulos_Especializados/Proyectos_Documentales/README.md) | Sin versión propia; kit 3.5.0 | Índice argumental, borradores, evidencias y revisión editorial/visual |
| Evaluar productos o soluciones completas | [Productos y soluciones](03_Modulos_Especializados/Evaluacion_de_Productos_y_Soluciones/README.md) | Sin versión propia; kit 3.5.0 | Requisitos, configuraciones, operación, costos y aceptación |
| Estructurar un sitio o portal | [Sitios y portales web](03_Modulos_Especializados/Sitios_y_Portales_Web/README.md) | Sin versión propia; kit 3.5.0 | Levantamiento público, arquitectura, contenidos y prototipo autorizado |
| Comprender o formular un proceso | [Procesos y flujos](03_Modulos_Especializados/Procesos_y_Flujos/README.md) | Sin versión propia; kit 3.5.0 | Actores, tareas, decisiones, excepciones y validación |
| Montar o mantener sistemas con recuperación | [Instalación y mantenimiento recuperable](03_Modulos_Especializados/Instalacion_y_Mantenimiento_Recuperable/README.md) | Sin versión propia; kit 3.5.0 | Diagnóstico, dependencias, checkpoints, reanudación, reversión, secuencias seguras y anexo de respuesta a incidentes |
| Traspasar contexto entre aplicaciones de IA | [Migración y continuidad](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md) | 1.3.0 | Recepción de un proyecto por otra aplicación; anexo para copia, coordinación y pruebas de recepción |

Cada módulo explica qué produce, dónde puede guardarse y cuándo crear sus carpetas. Los módulos se combinan dentro de una organización única; no generan memorias, decisiones ni fuentes independientes por duplicado.

Ejemplos de selección:

- **Informe de investigación:** núcleo, investigación, análisis de fuentes y módulo documental. No requiere HTML.
- **Propuesta de portal:** núcleo, investigación y módulo web; diagramas y prototipo si ayudan y están autorizados. No publica el sitio.
- **Evaluación de una solución técnica:** núcleo, módulo de productos y comparación; módulo documental para el informe. No autoriza compra.
- **Revisión de un procedimiento:** núcleo y procesos; representaciones según necesidad y acuerdo. No implica automatizarlo.
- **Intervención técnica autorizada:** núcleo, módulo recuperable y fichas de configuración y aceptación. Las pruebas se adaptan al entorno real.

### 4. Recursos reutilizables

Hay [doce plantillas](04_Recursos_Reutilizables/Plantillas/README.md): diez fichas vacías, una versión breve de las reglas del proyecto y un informe ejecutivo. Las fichas cubren fuentes y cobertura, investigación, tramos y candidatos, mapas y flujos, prototipos y pruebas, contenidos y coherencia, producto y evidencia, configuración y operación, presupuesto, e implementación y aceptación. Se copian al expediente del proyecto solo las necesarias. Los recursos maestros permanecen neutrales: no se completan con datos de empresas, sitios o proyectos particulares.

Los [comandos del kit](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md), con su instalador, sirven a Claude Code, ChatGPT Codex y OpenCode: `/kit-…` (en OpenCode, `@kit-…`) para iniciar, adoptar, recibir, revisar, retomar, pausar, reactivar, preparar informes y cerrar sesión. Cada comando dice qué nivel de modelo le conviene. El [adaptador para Claude Code](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md) añade un bloqueo técnico de escritura para proyectos pausados, accesos directos por proyecto y el cálculo de horas por proyecto. Son opcionales y no contienen reglas propias: cada comando remite al núcleo. En Windows, el [instalador del kit](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/README.md), con `Instalador del kit.cmd`, revisa el equipo, instala lo que falte y estos comandos, y los mantiene.

La [herramienta de inventario y verificación](04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/README.md) es un script Python sin dependencias, utilizable en cualquier sistema. Lista los archivos de un proyecto con tamaño y SHA-256, comprueba que cada uno tenga tratamiento explícito y contrasta origen y destino de una copia. Solo lee; no copia ni modifica. También es opcional. Junto a ella hay una [revisión automática de redacción](04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/README.md) para antes de entregar un documento y un [generador de informes en PDF](04_Recursos_Reutilizables/Codigo/Generador_PDF/README.md), ambos opcionales y sin dependencias.

También se incluye una [referencia técnica Windows](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md) con 14 scripts PowerShell y cinco suites de prueba. Es un recurso opcional; **la metodología universal no depende de Windows**. Su ejecución requiere el entorno declarado y revisar sus efectos y permisos. La [validación registrada](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/VALIDACION.md) corresponde al núcleo aislado: no acredita instalación completa, restauración real, interfaz completa ni funcionamiento en un proyecto nuevo. Las atribuciones y la procedencia del código se conservan en metadatos separados.

## Usar o distribuir una copia

- **Referencia local:** el kit permanece separado y en solo lectura; el proyecto registra versión y módulos utilizados.
- **Biblioteca completa:** mantener el árbol de componentes vigentes y sus rutas relativas. No hace falta incluir respaldos locales.
- **Paquete seleccionado:** incluir núcleo, módulos elegidos y todas sus dependencias. Adaptar el índice para no apuntar a módulos ausentes y comprobar enlaces.

Actualizar esta biblioteca no actualiza automáticamente los proyectos iniciados. Adoptar una versión exige contrastar sus efectos y comprobarlos sobre los archivos finales. Una versión se adopta en un proyecto cuando está integrada en la rama principal del kit; si la copia local está en otra rama, hay que comprobarlo antes y declararlo. Qué versión está publicada se comprueba en Git, no en este texto. No hay adopción automática ni transferencia de proyectos.

## Estado, versión y derechos

Corte metodológico vigente: **3.5.0 · 2026-10-26**. Los archivos de reglas de los proyectos dejan de llevar la ruta del kit, que es de cada equipo: remiten a `.kit-universal/ruta.txt`, que deja el instalador de los comandos. Se conserva lo de 3.4.0: una regla de ahorro de contexto en el bloque de reglas: una sesión por tarea, leer según el tamaño y avisar cuándo seguir en una conversación nueva. Se conserva lo de 3.3.2: Nombra GitHub como un servicio remoto entre otros, como GitLab. La 3.3.1 declaró que el kit requiere una IA con acceso a los archivos del proyecto y retira el uso desde un chat que no los lee. La 3.3.0 sumó una convención de nombres: naturales, con espacios, tildes y ñ, salvo en lo técnico, donde rompen algo; el árbol de ejemplo del componente 03 y de los módulos queda así. Se conserva lo de 3.2.0, del mismo caso real que la 3.1.0: un control de redacción del documento completo antes de entregarlo y una guía de informes según quién firma y quién lee; un mensaje que mezcla una instrucción y una pregunta se trata como conversación; reglas de credenciales para proyectos que intervienen sistemas reales; avisos entre proyectos relacionados sin escribir en el otro; el anexo de respuesta a incidentes ampliado; una plantilla de informe ejecutivo y dos herramientas, de revisión de redacción y de generación de PDF. Se conserva lo de 3.1.0: memoria en intervenciones, vista previa de borrado y secuencias seguras. Se conserva lo de 3.0.0: memoria con estado vigente e historia aparte, registro según el tipo de cambio, archivo de reglas con estado y decisión, Git local, delegaciones por tema y `/kit-reactivar`. Se conserva lo de 2.7.0 y 2.6.0: nivel de modelo según la tarea, un único bloque de reglas, traspasos en el módulo de migración 1.3.0 y perfiles de aplicación 0.6.

La [memoria del kit](Mantenimiento/MEMORIA_PERSISTENTE_KIT.md) registra comprobaciones, permisos y próximos pasos; los commits y solicitudes de revisión de cada versión están en el historial Git. La recepción de proyectos con el adaptador se observó en casos reales; un traspaso con copia entre carpetas o hacia otra aplicación, no. Las revisiones de documentación, enlaces, sintaxis y huellas tienen un alcance acotado: no equivalen a probar toda la metodología con distintos usuarios, aplicaciones de IA o entornos. Los nuevos usos deben aportar evidencia y correcciones trazables.

El repositorio es privado y usa la rama `main`. Incluye plantillas de incidencias y solicitudes de revisión; no configura CI ni ejecuta automáticamente el código técnico. Consultar [CONTRIBUTING](CONTRIBUTING.md) antes de proponer cambios y [SECURITY](SECURITY.md) para el tratamiento de información.

**Licencia: uso no comercial.** Se puede usar, copiar, adaptar y compartir con atribución, sin venderlo ni cobrar por él. La documentación va con Creative Commons Atribución-NoComercial 4.0 y el código con PolyForm Noncommercial 1.0.0; el resumen está en [LICENSE](LICENSE) y los textos en [Licencias](Licencias/). El núcleo de Windows conserva sus [atribuciones](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/Metadatos_Procedencia/ATRIBUCIONES.md). No se otorgan permisos nuevos sobre aportes ajenos.

## Mantenimiento del kit

Estos registros son de quienes mantienen la biblioteca; un proyecto usuario no necesita leerlos.

- [Memoria persistente del kit](Mantenimiento/MEMORIA_PERSISTENTE_KIT.md): estado vigente del mantenimiento, alcance autorizado, pendientes y orden de retoma; lo fechado, en su [historia](Mantenimiento/MEMORIA_HISTORIA_KIT.md). Se mantiene separada de las memorias de los proyectos usuarios.
- [Decisiones](Mantenimiento/DECISIONES_KIT.md): decisiones del responsable, con la delegación del mantenimiento y lo que sigue reservado.
- [Roadmap](Mantenimiento/ROADMAP_KIT.md): mejoras propuestas y todavía no aplicadas, con su evidencia y prioridad.
- [Casos reales](Mantenimiento/CASOS_DE_TRASPASO.md): qué funcionó y qué falló cada vez que un comando se usó sobre un proyecto. Registro interno, no distribuible.
- [Registro de mejoras](Mantenimiento/REGISTRO_MEJORAS_KIT.md): criterios generalizables, estado de integración y comprobaciones; no transfiere decisiones ni permisos entre proyectos.
- [Continuidad del mantenimiento](Mantenimiento/CONTINUIDAD_2026-10-13.md) y [revisión integral](Mantenimiento/REVISION_INTEGRAL_2026-10-13.md): qué se quería, qué se hizo y por qué, y la lectura completa del kit con sus hallazgos. El [relevo MK-042](Mantenimiento/RELEVO_MANTENIMIENTO_KIT.md) queda como antecedente de la etapa anterior.
