---
name: kit-revisar
description: Revisión integral del proyecto vigente por la IA que lo conduce, con el resultado escrito en el proyecto.
disable-model-invocation: true
argument-hint: "[foco o límite de la revisión]"
---
<!-- kit-universal:adaptador-claude-code -->

Antes de actuar, comprueba con herramienta que la carpeta de trabajo exista en disco. Si ya no existe, detente e indica que hay que abrir la aplicación en la carpeta vigente del proyecto.

En las órdenes `sesion.py retomar`, `cobertura`, `preparar-cierre` y `cierre`, añade los argumentos de aplicación y de registro indicados en el contexto de ejecución. Sin ruta identificada por el gancho actual, omite `--sesion` y declara la lectura manual; nunca busques el último JSONL por fecha.

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/Recursos/Adaptadores/Claude/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, con el cuadro de opciones de la aplicación si lo tiene (en Claude Code, la herramienta de preguntas, con las dos opciones y sin repetir la pregunta en el chat), y espera la respuesta. No puedes cambiar el modelo de la sesión: `/model` lo ejecuta la persona. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Encargo: revisión integral del proyecto de la carpeta de trabajo actual, para que quien lo conduce tenga una visión propia y completa, más allá del corte que leyó al recibirlo. No es una retoma ni una corrección.
Kit de referencia, solo lectura: `{{RUTA_DEL_KIT}}`
Foco o límite indicado por el usuario (vacío si no lo indicó): $ARGUMENTS
Un hallazgo que dependa de un hecho del proyecto o del kit (que falta algo, que algo ya está o no existe, cuántos hay) se funda en haber leído ese hecho, no en nombres de archivo ni en una búsqueda suelta: si no lo leíste, escríbelo como inferido y confírmalo leyendo antes de darlo por hallazgo.

Ejecutar este comando autoriza dos escrituras y ninguna otra: crear un documento de revisión nuevo y añadir en la memoria persistente un enlace fechado a él.

La revisión no autoriza corregir código, registros, cursores de otros agentes ni manifiestos. Lee los verificadores sin ejecutarlos: una evidencia anterior conserva su fecha y alcance, y una ejecución nueva necesita autorización. Si el enlace a la revisión altera una huella de un corte existente, informa qué queda desactualizado y propone cómo tratarlo; no cambies sus huellas para obtener un resultado en verde ni presentes una copia histórica como actual. Un respaldo que deba conservarse no se deja solo en una carpeta temporal; declara qué archivos cubre y qué permite recuperar, sin confundir un respaldo parcial con el del proyecto completo.

1. Comprueba el estado. Si el proyecto está PAUSADO, dilo y pregunta si el usuario autoriza esta revisión como excepción antes de seguir. Revisar no levanta la pausa.
2. Haz el inventario con `python "{{RUTA_DEL_KIT}}/Recursos/Herramientas/Inventario/inventario_traspaso.py" inventariar . --segun-git --salida "RUTA"`, con RUTA en una carpeta temporal fuera del proyecto. En un proyecto con Git, `--segun-git` inventaría solo lo que Git no ignora, es decir, los archivos registrados y los nuevos no ignorados, y lista lo que dejó fuera: infórmalo como no inventariado y no lo leas salvo pedido expreso. En un proyecto sin Git esa opción no cambia nada: ahí, antes de ejecutarlo, mira las carpetas de primer nivel y, si hay entornos virtuales, dependencias instaladas, perfiles de navegador, cachés o datos de ejecución, añade un `--excluir NOMBRE` por cada una, por ejemplo `--excluir .venv --excluir node_modules --excluir __pycache__`. El inventario calcula la huella de cada archivo y sin esas exclusiones puede tardar mucho. Di qué excluiste. Clasifica los archivos en vigentes, históricos o sustituidos, y binarios. Presenta en el chat el plan de lectura: qué leerás completo, qué no y por qué, y en qué partes lo dividirás.
3. Ejecuta el reconocimiento por código, `python "{{RUTA_DEL_KIT}}/Recursos/Herramientas/Verificador/reconocer_proyecto.py" . --kit "{{RUTA_DEL_KIT}}"`, y léelo antes de leer nada más: en pocos KB dice qué hay, el esquema de los documentos y los hallazgos mecánicos, y con él decides el orden de la lectura; lo que marca como heurística es una pista que confirmas. No reemplaza la lectura: comprender y contrastar los documentos sigue siendo tuyo. Antes de escribir la primera parte, comprueba el mínimo con `python "{{RUTA_DEL_KIT}}/Recursos/Herramientas/Sesion/sesion.py" cobertura revisar`: compara lo que abriste con lo que el proyecto manda leer al arrancar (`AGENTS.md`, `INICIO_PROYECTO.md` y la memoria); si dice `INCOMPLETA`, lee lo que falta y vuelve a ejecutarla, y si dice `SIN_REGISTRO`, declara a mano qué leíste. Ese mínimo no es la cobertura de la revisión: el resto de lo vigente lo declaras tú en la sección «Cobertura» del documento. Lee completo lo vigente, por partes: documentos, entregables, maquetas, tablas y código. Revisa visualmente las imágenes que sean entregables o evidencia, y declara cuáles no revisaste. No leas el histórico ni las copias sustituidas, salvo para resolver una duda concreta. Lee los scripts sin ejecutarlos.
4. Escribe el resultado al terminar cada parte, no al final: lo leído se pierde cuando la conversación se comprime o se cierra. Usa un documento nuevo `REVISION_INTEGRAL_AAAA-MM-DD.md` en la carpeta donde vive la memoria persistente.
5. El documento contiene:
   - Cobertura: qué leíste completo, qué en parte y qué no, con el motivo.
   - Mapa del proyecto: qué hay, qué depende de qué, y el estado real de cada entregable, distinguiendo elaborado, comprobado y aceptado.
   - Diferencias entre lo que dicen los documentos y lo que muestran los entregables, con archivo y sección de cada lado.
   - Riesgos para continuar el trabajo.
   - Preguntas para el responsable humano.
   - Qué de la memoria persistente convendría actualizar, como propuesta.
   Para cada diferencia, contrasta fecha, vigencia y autoridad de ambas fuentes. Una pausa en un acta histórica no contradice por sí sola una reactivación posterior; sí hay un problema si una entrada o sección vigente sigue aplicando esa pausa. Distingue incumplimiento del agente, ambigüedad del comando y límite del verificador: no atribuyas la causa al modelo ni a una herramienta por el solo resultado. Los pendientes localizados mediante referencias históricas no tienen que copiarse todos a la memoria: conserva su ubicación y llévalos al ticket cuando corresponda.
6. No corrijas nada. No reescribas la memoria persistente, las decisiones ni ningún entregable: los hallazgos son propuestas. En la memoria añade solo una entrada breve y fechada con el enlace a la revisión.
7. Termina con un resumen en el chat: cobertura, los hallazgos que más afectan al trabajo siguiente y las preguntas. Indica qué correcciones propones y espera la decisión del usuario.

Al terminar: trabajar con lo que el responsable decida sobre la revisión conviene en el nivel intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
