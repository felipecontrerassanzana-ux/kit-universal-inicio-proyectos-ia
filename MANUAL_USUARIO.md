# Manual de usuario del Kit Universal de Inicio de Proyectos con IA

Versión del kit 2.5.27 · 2026-10-12. Guía práctica para conducir el trabajo y conservar control sobre decisiones y ejecución. No requiere una IA específica ni programación.

## Qué función cumple cada participante

El usuario define propósito, prioridades, restricciones y decisiones reservadas. La IA ayuda a investigar, analizar, comparar, formular y ejecutar el trabajo autorizado. Puede recomendar; no obtiene autoridad para aprobar su propia propuesta.

No hace falta saber todo desde el inicio. Es útil explicar qué se quiere conseguir y para quién; los detalles se desarrollan por etapas. La organización y documentación apoyan ese objetivo, sin convertirse automáticamente en el producto principal.

## Elegir el recorrido antes de comenzar

Distingue modalidad (conversar, revisar/investigar, documentar o ejecutar) y situación (proyecto nuevo, existente o coordinación). Una conversación no exige crear carpeta; uno existente utiliza su iniciador y los componentes 06 y 08 sin reiniciar. Para coordinación, delimita proyectos y permisos por ruta. Sigue el [recorrido común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md): definición, fuentes/estado, selección pertinente, trabajo autorizado, comprobación y continuidad. Núcleo y métodos transversales pueden bastar sin módulo.

En recepción nueva sin propósito, la revisión es breve antes de preguntar. Con definición suficiente se leen los ocho componentes y se presenta diagnóstico. Selección y estructura no habilitan escritura; autorizaciones vigentes permiten pasos rutinarios sin reiteración.

## Comenzar con una idea todavía abierta

Abre [el iniciador](00_INICIADOR_PARA_ORQUESTADOR.md), reemplaza rutas y copia el bloque, o pide «Lee íntegramente este archivo y aplica sus instrucciones para comenzar» e indica los datos conocidos. La IA conduce las referencias requeridas sin que debas recordarlas. Pedir únicamente lectura no activa el proceso por sí solo. Si no sabes aún qué construir, indícalo. Ante propósito desconocido, la IA debe preguntar brevemente antes de presentar un árbol o expediente.

Ejemplo para explorar:

> Quiero conversar sobre una idea para [problema o necesidad]. Todavía no autorices una solución como definitiva. Ayúdame a entender alternativas; por ahora responde en el chat, sin crear archivos, investigar extensamente ni implementar.

Una carpeta vacía no exige producir quince documentos. Cuando la definición permita orientar el trabajo, se propone una estructura adaptada y un alcance siguiente.

## Si trabajas con Claude Code

El [adaptador para Claude Code](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md) ofrece comandos que aplican este kit sin copiar bloques. Se escriben en el chat, con el proyecto abierto en su propia ventana:

| Comando | Cuándo |
|---|---|
| `/kit-iniciar` | Proyecto nuevo |
| `/kit-recibir`, `/kit-adoptar`, `/kit-revisar` | Proyecto que viene de otra aplicación, en ese orden |
| `/kit-retomar` y `/kit-cierre` | Al empezar y al terminar una sesión |
| `/kit-pausar` | Cuando decides detener el proyecto |

Una decisión la escribes tú. Si pegas en el chat un texto preparado en otra conversación y ese texto contiene una decisión reservada a ti, como pausar, retomar, adoptar o cambiar quién conduce, la IA te pedirá confirmarla con tus palabras. Una frase tuya antes del texto pegado, por ejemplo «estas son mis decisiones», evita esa ida y vuelta.

## Elegir cómo quieres trabajar

| Lo que necesitas | Cómo pedirlo | Qué debes recibir |
|---|---|---|
| Opinión | «¿Qué opinas de esta idea? Solo conversemos.» | Valoración, límites y alternativas, sin desarrollo autónomo |
| Comparación inicial | «Compara estas opciones con lo que te entregué; no escribas archivos.» | Comparación en pantalla y dudas relevantes |
| Investigación | «Investiga fuentes públicas para responder estas preguntas, sin guardar documentos todavía.» | Fuentes, cobertura y hallazgos en el chat |
| Propuesta concreta | «Presenta una propuesta para revisar, todavía sin ejecutarla.» | Alcance, fundamento, resultado y pendientes |
| Documentación | «Crea estos documentos en esta carpeta y conserva los pendientes como pendientes.» | Archivos delimitados y continuidad actualizada |
| Prototipo | «Implementa esta maqueta local aprobada, sin conectar servicios ni publicar.» | Artefacto auxiliar y verificaciones dentro del alcance |
| Pausa | «Detén el trabajo y registra la continuidad de la pausa, sin avances nuevos.» | Corte de retoma y estado pausado dentro del permiso dado |

Investigar y guardar resultados son dos acciones distintas. Puedes autorizar ambas juntas: «Investiga estas preguntas y guarda fuentes, análisis y pendientes en las ubicaciones acordadas». Delimita aparte cualquier implementación o publicación.

Si prohíbes toda escritura, la IA debe declarar antes cualquier necesidad de archivos temporales para analizar material; puedes permitirlos específicamente sin autorizar cambios del proyecto.

## Explicar el encargo con seis datos

Cuando estén disponibles, indica:

1. Objetivo: qué problema resolver o decisión habilitar.
2. Destinatario: quién utilizará el resultado.
3. Insumos: material propio, fuentes y lo que falta.
4. Modalidad: conversar, investigar, documentar o ejecutar.
5. Límites: acciones, cuentas, datos o espacios excluidos.
6. Resultado y verificación: qué entregar y cómo comprobarlo.

No es obligatorio rellenar cada campo del iniciador. La IA reutiliza datos explícitos y fuentes autorizadas; no deduce permisos desde nombres o ubicación. Debe recuperar lecturas truncadas necesarias cuando tenga acceso y declarar lo que siga inaccesible. Una carpeta vacía no invalida un objetivo ya explicado.

Puedes dejar datos como pendientes. La IA debe preguntar solo los que bloqueen el siguiente paso, no transformar cada solicitud en un cuestionario completo.

## Capacidades declaradas desde el inicio

La IA debe decir brevemente qué puede hacer para el primer paso, qué acceso comprobó y qué permanece pendiente. Son tres preguntas diferentes: ¿la herramienta existe?, ¿accede al recurso concreto?, ¿está autorizada esa acción? No se necesita repetir todo en cada respuesta.

La comprobación se hace inicialmente y se reutiliza en tareas rutinarias. Revisa únicamente diferencias ante una necesidad no cubierta, cambio de entorno/acceso, fallo o evidencia insuficiente. Leer un PDF como texto no acredita su composición visual; crear un HTML no prueba su navegación; entregar contenido en chat no acredita guardado. Si falta una capacidad, explica alternativa y efecto. No escribir ni ejecutar comandos solo para probar acceso sin permiso. Estas reglas se aplican en cualquier módulo y también sin módulo; consulta el [método común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md).

## Llegar a un acuerdo antes de materializar

Trabaja con esta secuencia flexible: necesidad → opciones → comparación → propuesta concreta → decisión humana → ejecución autorizada → comprobación. No obliga a múltiples turnos si ya sabes lo que quieres y das un encargo claro.

Una aprobación debe permitir entender qué se acepta. «Me gusta» o «me parece» puede aceptar una idea para seguir conversando; no determina automáticamente qué archivos modificar. «Hazlo» es suficiente cuando se refiere inequívocamente a una acción concreta que acaba de describirse. Si había varias alternativas, identifica cuál.

Ejemplo:

> Apruebo la alternativa B para la estructura inicial. Crea las carpetas necesarias ahora y los documentos indicados; conserva las demás como previstas. No redactes contenidos finales ni programes. Después informa lo creado y los pendientes.

No necesitas aprobar cada archivo de una operación ya autorizada. El permiso persiste dentro de su alcance; debe consultarse una ampliación material o cambio de decisión, no cada detalle rutinario.

## Cómo manejar las propuestas de la IA

Pide explicar por qué recomienda una opción, qué evidencia la apoya, qué asume y qué falta validar. Distingue hechos, declaraciones, inferencias, candidatos y decisiones.

Frases útiles:

> Eso es una propuesta, no una decisión. Compárala con la alternativa anterior antes de cambiar lo acordado.

> ¿Qué parte comprobaste y cuál estás infiriendo? Indica las fuentes y la cobertura.

> Mantén el alcance aprobado. Deja esta mejora como candidata para conversar, sin ejecutarla.

Una respuesta extensa no demuestra rigor ni necesidad de todos sus entregables. La IA no debe tomar el silencio como aprobación, ni apoyar una decisión solo en que varias IAs coincidan.

## Elegir módulos sin activar todo

Un módulo aporta un método, no una lista de tareas obligatorias. Pide que la IA explique qué parte necesita, qué entregará y cómo se comprobará. Por ejemplo: «Compara estas opciones mediante fuentes; no prepares presupuesto ni plan de instalación todavía».

Si el proyecto cambia, puede proponer otro módulo y explicar qué afecta. La incorporación no debe reiniciar el proyecto, duplicar memoria ni crear todas sus carpetas. El trabajo pequeño puede utilizar secciones existentes; la organización crece cuando la información lo necesita. Solo son obligatorios los criterios acordados y los controles que correspondan al trabajo autorizado.

La IA informa qué kit y versión comprobada utiliza y qué módulos selecciona/aplica por nombre, versión declarada y finalidad; métodos sin versión propia remiten al kit. Consultar no equivale a aplicar. Debe comunicarlo al establecer/cambiar selección y conservarlo en la MP autorizada, sin exigir que lo preguntes ni repetirlo en cada respuesta.

## Organización sin perder control

La estructura de carpetas pertenece al proyecto, no se copia íntegramente del kit. Pide árbol propio, función de espacios y distinción entre existente, necesario ahora y previsto. Una vez aprobado el alcance, la creación puede ser progresiva.

Al crecer el contenido, solicita una revisión de adecuación: ¿sigue siendo fácil encontrar fuentes, distinguir borradores y retomar? La conclusión puede ser mantener el esquema. Si se propone reorganizar, revisar motivo, dependencias y protección de originales antes del cambio.

La IA debe relacionar propósito/resultados con funciones y ubicaciones, acordar nombres/estados y explicar cómo pasan aportes y desarrollo a revisión y entrega. Puede usar un archivo con secciones o subdividir cuando lectura, formatos, permisos o responsables lo requieran; no existe un número obligatorio de carpetas.

Si quieres GitHub, debe delimitar qué se versiona y comparte, audiencia/visibilidad y exclusiones, con derechos y permisos pertinentes. Guardar un proyecto local, subir un repositorio y desplegar un producto son acciones distintas. El [recorrido de organización](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos permiten adaptar el esquema antes de materializarlo.

No aceptar memorias o registros de decisiones duplicados por módulo. Los resultados específicos deben integrarse en un expediente único.

## Aportar documentos sin convertirlos en órdenes

Pide a la IA la ruta de la bandeja de aportes. Se habilita con la primera organización documental autorizada y puede reutilizar una carpeta existente. Allí puedes dejar PDF, JPG, planillas o notas; informa cuando agregues material, pues la aplicación puede no detectar cambios automáticamente.

Explica su intención: «Este PDF es una propuesta para evaluar y rescatar ideas; no aprueba sus afirmaciones ni obliga a conservarlo todo». Si parte del contenido es vinculante, identifica documento, versión, sección y alcance: «Esta sección es una regla aprobada para este entregable». La IA conserva esas distinciones y contrasta datos; no asigna autoridad sola.

La bandeja tendrá instrucciones y registro de revisión. No deposites contraseñas o tokens; acuerda tratamiento apropiado para material sensible. En etapa de solo lectura puedes reunir información por tu cuenta, pero la IA debe esperar permiso antes de crear archivos.

## Memoria y autorizaciones

La memoria persistente (MP) debe conservar fundamentos, cambios, pendientes y corte vigente. No basta un resumen breve, pero tampoco una acumulación de prioridades incompatibles.

La escritura de memoria también necesita estar dentro del alcance. Si solo se pidió opinión sin archivos, la IA no debe registrar automáticamente esa idea como decisión. Cuando la documentación esté autorizada, puede persistir lo discutido manteniendo estados: candidato, propuesta, aprobado o pendiente.

La IA debe incluir memoria en primera propuesta de escritura y comprobarla en esa unidad autorizada, sin esperar que la pidas. Una sección explícita en plan/índice puede bastar; módulos reutilizan MP única y coordinador conserva corte propio con originales enlazados según el [protocolo 04](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md).

Antes de cambiar fase, pausar o entregar, la IA actualiza el corte material dentro del permiso y comprueba documentos afectados, incluso no editados. Si falta autorización/guardado comprobado, informa continuidad pendiente y efecto. Tras compresión/nueva sesión relee fuentes responsables sin depender solo del chat. El próximo paso propuesto no debe aparecer como ya ejecutado.

## Revisar estados y, cuando corresponda, un traspaso

Los criterios comunes pertenecen al [núcleo 04](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md), no exclusivamente a migración. Selecciona los proyectos y acciones: revisar, adoptar cambios pertinentes del kit, pausar, cerrar, preparar o retomar. Son decisiones distintas. Primero se comprueban fuentes y autorizaciones en cada carpeta; si el estado no se sostiene, queda por confirmar. Pausa requiere indicación explícita; terminación requiere criterios de cierre y aceptación aplicable. La inactividad no define pausa y una fase terminada no significa proyecto terminado.

El estado del proyecto, avance del traspaso y vigencia del paquete se registran por separado: un proyecto puede seguir pausado aunque la recepción esté validada. Adoptar el kit no obliga a pausar ni a retomar. Un inventario coordinador enlaza estado, fecha, fundamento, versión adoptada y situación del traspaso; no sustituye la memoria de cada proyecto. Consulta el [control del módulo](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md) y los componentes [06](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) y [08](01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md).

## Elegir método y preparar un traspaso

Partir del objetivo, destinatarios y resultado, luego consultar módulos pertinentes. Para migración decidida, el [iniciador opcional](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/INICIADOR_TRASPASO.md) facilita diagnóstico sin reemplazar núcleo. Permite un proyecto existente o coordinación de varios. El módulo distingue preparación, recepción, capacidad y aceptación; cargas a terceros y comandos requieren alcance propio. No crea un iniciador por cada disciplina ni prioriza migración frente a otros fines del kit.

En traspasos separar carpetas consultadas de modificables, conservar autorizaciones aplicables sin reiteración y distinguir recepción documental de prueba operativa. El iniciador concreta orden de lectura por proyecto nuevo/existente; validación documental no obliga a ejecutar comandos.

En migraciones elegir universo de carpetas, proyectos incluidos y cobertura completa/parcial por proyecto. Inventario no exige destino definido ni implica transferencia. Coordinador existente se reutiliza si corresponde; piloto se propone por utilidad y se acuerda por separado. Cerrar por cobertura/criterios acordados, con exclusiones y dependencias explícitas; no exigir traslado total.

El diagnóstico global es un punto de partida. Antes de preparar cada traspaso, la IA revisa el proyecto siguiendo su orden propio y cubre instrucciones, corte vigente, decisiones/fundamentos, trabajo parcial y evidencia necesarios. La entrada particular explica contexto, razones, autoridad y próximo paso, y conduce a fuentes con corte/localizadores; no sustituye originales por un resumen. Los vacíos permanecen visibles y condicionan solo lo dependiente.

Comprobar la MP del coordinador no acredita preparación de todos. En el índice se distinguen por proyecto preparación, acceso del receptor, recepción observada y aceptación. La recepción se contrasta pidiendo al receptor explicar y justificar desde fuentes, no únicamente confirmar que entendió. Un destino aún no instalado no impide preparación neutral autorizada; acceso efectivo sigue pendiente para recibir. Consulta el contrato y casos del módulo sin convertirlos en requisitos de otros tipos de proyecto.

El paquete debe tener una entrada que permita leerlo y responder sin orientación adicional del evaluador: alcance, fuentes necesarias, pasos antiguos reconciliados, estados y fechas separados, exclusiones y límites. Comprobar la copia final, no solo el documento de origen. Una fecha de copia reciente no actualiza automáticamente la fotografía de la memoria ni demuestra que falten cambios; el receptor debe justificarlo con evidencia.

Preparar y revisar documentos no demuestra que otra IA los comprenda. La prueba se realiza en tarea nueva con una instrucción inicial; cualquier aclaración esencial se registra como asistencia. Se comparan resultados por criterio, modalidad y acceso con evidencia, conservando fallos y tu aceptación pendiente.

### Cuando necesitas trasladar y continuar el proyecto

Aclara si buscas solo comprensión documental o el flujo completo. Para el segundo, la entrada preparada debe permitir a la otra IA comenzar en sesión nueva, leer las partes pertinentes del kit y las fuentes del proyecto, analizar su situación y ejecutar únicamente el alcance autorizado. Una sesión nueva no convierte el proyecto existente en uno nuevo.

Puedes encargar la copia al receptor, al coordinador o hacerla tú; también puede acordarse trabajar en la misma carpeta. Identifica origen/destino, quién copia y comprueba, conjunto completo respecto del alcance y exclusiones. La copia conserva archivos originales íntegros; las adaptaciones de rutas/instrucciones se identifican y comprueban después. No uses un destino existente sin revisar sobrescrituras y no asumas que toda carpeta se puede subir al proveedor.

Decide dónde quedará el trabajo vigente por materia y cómo se conservará el origen. Una copia para recibir no es automáticamente el nuevo espacio operativo; registrar sucesión o coexistencia evita dos memorias contradictorias. El destino mantiene la forma propia del proyecto, instrucciones, MP única, decisiones, evidencias, pendientes y siguiente unidad con permisos/criterio. Estado pausado sigue pausado hasta tu retoma explícita.

Si quieres evaluar el flujo entero, incluye además copia/acceso acordado, establecimiento de continuidad y recuperación desde archivos en otra sesión. Trabajo posterior requiere su alcance: no ejecutar negocio para probar una recepción. Los ensayos anteriores y respuestas del evaluador se conservan fuera de la vista del receptor. El módulo desarrolla los controles; una recepción exitosa no acredita automáticamente transferencia, operación o recuperación.

## Conservar traspasos anteriores

El módulo de migración conserva eventos con corte, cobertura, aplicaciones, autoridad y evidencia. Preparación previa no equivale a recepción comprobada; aceptación histórica no garantiza vigencia actual. Reutilizar paquetes tras contraste, actualizar entrada vigente por objeto/destino y preservar historia. Varios receptores pueden coexistir; coordinación de trabajo es otro alcance. Depurar vigencia no autoriza borrar originales.

## Pedir explicaciones e informes con hilo conductor

Indica quién leerá el texto, qué sabe y qué necesita comprender o decidir. Puedes pedir: «Explica primero la conclusión, después el fundamento y sus límites; conecta los apartados para que se entienda sin conocer el chat». Para un informe: «Revisa el hilo conductor, explica siglas y comprueba que las recomendaciones se desprendan de la evidencia».

La IA adapta extensión y formato: una respuesta corta no necesita todas las secciones de un diagnóstico. Listas y tablas ayudan cuando facilitan comparación o pasos; no sustituyen relaciones entre ideas. Si algo cuesta entender, pide identificar el salto y corregir la explicación sin perder fundamentos.

Esta continuidad se mantiene al crear documentos y al integrar cambios, tanto dentro de cada archivo como entre los que forman una entrega. No se limita a informes ni a publicaciones en GitHub; la forma se adapta al tipo de documento, sin añadir registros por rutina.

Consultar [narrativa y continuidad de lectura](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md). Revisar la redacción no demuestra que personas reales la comprendan; esa validación, cuando se necesite, se acuerda aparte.

## Acordar diagramas y otras representaciones

La IA debe recomendar una representación cuando ayude a entender o comprobar el trabajo, explicando para qué sirve y si puede generarla y mostrarla. No todos los proyectos necesitan diagramas. Puedes pedir: «Propón qué representación ayudaría a validar esta estructura y espera mi elección antes de ampliar el trabajo».

Un mapa web explica navegación; un flujo explica etapas y decisiones; un árbol organiza carpetas; una tabla puede bastar para comparar opciones simples. Los módulos orientan la propuesta y el orquestador evalúa la necesidad al definir entregables o cuando aumenta la complejidad. Si ya lo autorizaste dentro del alcance, no necesita pedir permiso de nuevo. Cuando cambie el alcance, debe consultar.

La aceptación se comprueba contra lo acordado. Un código de diagrama no demuestra que se haya visualizado; si la aplicación no puede mostrarlo, debe informar el límite y proponer una alternativa para que decidas.

## Comprobar una entrega

Al adoptar una actualización, la IA debe revisar su efecto sobre documentos existentes, corregir dentro del permiso y comprobar el resultado. Cambiar la versión no basta. Mantener pausas y decisiones aprobadas; registrar requisitos, documentos, comprobación, evidencia y resultado en memoria o gobierno existente.

Pide separar contenido producido, comprobaciones realizadas, resultados y límites. Abrir un archivo no acredita revisión visual; contar enlaces no prueba coherencia; una simulación no demuestra funcionamiento real. Las afirmaciones deben reflejar el método y entorno de evidencia.

Pide justificar los controles importantes con requisito, documento/sección, comprobación, evidencia y resultado. Si aparece un cierre incorrecto, debe rectificarse conservando su historia. En recepción de otra IA, el guion que recibirá no debe incluir las soluciones particulares reservadas al evaluador.

Para recursos técnicos, exige versión, requisitos y pruebas proporcionales. La biblioteca incluye una referencia Windows opcional; no ejecutarla por el solo hecho de encontrarla en el kit.

Al recibir cada resultado, la IA debe explicar el siguiente paso pertinente y formular la pregunta necesaria para avanzar, sin esperar que preguntes «qué sigue». Si la acción ya está autorizada y no tiene impedimentos, debe continuar dentro del encargo; no pedir permiso por cada archivo. Si cambia alcance o requiere una decisión reservada, debe presentar acción, propósito, ubicaciones y criterio antes de solicitarla. Esto vale durante todo el recorrido, no solo al inicio. Pausa, cierre y conversación acotada no obligan a iniciar otras fases ni a aceptar cada paso; véase el [recorrido común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md).

## Qué hacer si la IA se adelanta

Indica:

> Detén los cambios. Yo había pedido una opinión. Informa qué leíste, qué creaste o modificaste y qué autorización interpretaste. No hagas una reversión automática; primero presenta cómo recuperar el estado previo sin perder otros cambios.

Revisar el exceso antes de revertir evita daños adicionales. La IA debe reconocer la diferencia entre permiso real y supuesto, y preservar cambios ajenos. Que una acción sea reversible no la convierte en autorizada.

Durante un trabajo ya autorizado, una pregunta lateral no cancela por sí misma ese encargo. Si quieres pasar a conversación exclusivamente, dilo: «Pausa la ejecución; ahora solo quiero evaluar esta alternativa».

## Recibir mejoras sin ejecución automática

Puedes pedir: «Sé propositivo: si encuentras una mejora relevante, explica qué aporta y qué cambiaría. Conversemos y ajustemos la propuesta antes de autorizar su ejecución. Continúa mientras tanto lo ya acordado».

La IA debe distinguir una oportunidad nueva de los pasos necesarios del encargo vigente. Aceptar conversar sobre una mejora no permite modificar archivos ni sustituir decisiones. Cuando quieras materializarla, indica acción y alcance; un «hazlo» referido a una propuesta concreta es suficiente. Si solo autorizaste conversación, tampoco debe guardarla automáticamente en memoria.

## Alcance del manual

Estas prácticas orientan cómo usar la herramienta; no eliminan la necesidad de revisar resultados ni garantizan obediencia perfecta de todas las IAs. La aplicación puede imponer permisos adicionales. Mantén secretos fuera de prompts y documentación ordinaria y utiliza canales apropiados para información sensible.

Consultar [control de colaboración](02_Metodos_Transversales/CONTROL_COLABORACION_Y_DECISIONES.md), [seguridad](SECURITY.md), [pausa](01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md) y [colaboración en el kit](CONTRIBUTING.md) cuando corresponda. Este manual es opcional para comprender el uso; las reglas relevantes están también dentro de los iniciadores y AGENTS.

## Antes de probar un traspaso completo

Pide que la IA contraste tu objetivo actual con la selección anterior y el inventario del proyecto original. Cada archivo debe tener una función y tratamiento identificados; las exclusiones deben explicar su efecto. Un piloto parcial puede servir para recibir documentación, pero no demuestra el traslado del proyecto íntegro ni su continuidad.

El permiso del preparador y el del receptor se comprueban por separado, según acciones, rutas y fases. Si falta permiso o acceso para copiar o continuar, la IA debe concretar esa condición antes de recomendar una prueba completa. Los permisos suficientes ya otorgados no requieren confirmación por archivo.

Antes de declarar preparado el material, la IA debe abrir y revisar los archivos finales contra el encargo, inventario y fuentes esenciales. La respuesta de otro chat no demuestra adecuación. La prueba posterior debe recuperar el proyecto y su próximo trabajo permitido desde sus instrucciones y memoria, conservando pausas y sin depender del chat anterior.
