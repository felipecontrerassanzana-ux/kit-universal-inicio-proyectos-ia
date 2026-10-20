# Manual de usuario del Kit Universal de Inicio de Proyectos con IA

Versión del kit 3.3.0 · 2026-10-20. Guía práctica para conducir el trabajo y conservar control sobre decisiones y ejecución. No requiere una IA específica ni programación.

## Qué función cumple cada participante

El usuario define propósito, prioridades, restricciones y decisiones reservadas. La IA ayuda a investigar, analizar, comparar, formular y ejecutar el trabajo autorizado. Puede recomendar; no obtiene autoridad para aprobar su propia propuesta.

No hace falta saber todo desde el inicio. Es útil explicar qué se quiere conseguir y para quién; los detalles se desarrollan por etapas. La organización y documentación apoyan ese objetivo, sin convertirse automáticamente en el producto principal.

## Elegir el recorrido antes de comenzar

Antes de pedir nada, conviene tener claras dos cosas. La primera es qué quieres hacer: conversar, revisar o investigar, documentar, o ejecutar. La segunda es en qué situación estás: un proyecto nuevo, uno que ya existe, o varios proyectos que hay que coordinar. Una conversación no exige crear una carpeta. Un proyecto existente se retoma con su propio iniciador y los componentes 06 y 08, sin empezar de nuevo. Si coordinas varios, delimita qué proyectos entran y qué permisos hay en cada carpeta. El [recorrido común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) explica el camino completo: definir, revisar fuentes y estado, elegir métodos, trabajar dentro de lo autorizado, comprobar y dejar la continuidad. Muchas veces el núcleo y los métodos transversales bastan, sin ningún módulo especializado.

Si empiezas un proyecto nuevo sin explicar su propósito, la IA hace una revisión breve y te pregunta antes de leer más. Cuando ya hay una definición suficiente, lee los ocho componentes del núcleo y te presenta un diagnóstico. Elegir métodos o proponer una estructura no la autoriza a escribir. Lo que ya autorizaste sigue valiendo, y los pasos rutinarios no necesitan que lo repitas.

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
| `/kit-reactivar` | Cuando decides levantar una pausa, con el alcance que indiques |
| `/kit-informe` | Cuando hay que entregar un informe a una gerencia, un dueño o un cliente |

Una decisión la escribes tú. Si pegas en el chat un texto preparado en otra conversación y ese texto contiene una decisión reservada a ti, como pausar, retomar, adoptar o cambiar quién conduce, la IA te pedirá confirmarla con tus palabras. Una frase tuya antes del texto pegado, por ejemplo «estas son mis decisiones», evita esa ida y vuelta.

## Qué modelo usar y cómo ahorrar sesiones

Muchas aplicaciones de IA dejan elegir entre modelos de distinta capacidad. El más capaz consume más del límite de uso de tu cuenta y lo agota antes. Si lo usas para todo, te quedas sin sesiones justo cuando necesitas leer un proyecto entero. El kit recomienda tres niveles según la tarea:

| Tarea | Nivel | Por qué |
|---|---|---|
| Iniciar un proyecto nuevo, recibir uno de otra aplicación, revisarlo entero o adoptar una versión del kit | Más capaz | Hay que leer mucho y no afirmar nada que los archivos no digan. Un error en esta etapa se hereda en todo lo que sigue |
| Decidir la estructura de un proyecto o resolver una contradicción entre documentos | Más capaz | Es una decisión con consecuencias, no un procedimiento |
| Retomar una sesión, pausar, aplicar cambios ya decididos, redactar con un alcance claro | Intermedio | Lo que hay que hacer ya está decidido; la tarea es hacerlo bien |
| Cerrar una sesión | Intermedio | Escribe el corte de la memoria, y de él depende que la próxima sesión retome bien |
| Consultar el estado, una pregunta puntual | Rápido | Poca lectura, ninguna decisión nueva y nada que se escriba |

La recepción está en el nivel más capaz por una prueba: con el intermedio, una recepción siguió bien el procedimiento, pero dejó archivos sin leer y afirmó una contradicción que no existía. La IA te dice al empezar qué nivel le conviene a la tarea, solo si estás en otro, y te pregunta si cambias o sigues. Seguir es una decisión válida tuya. Con Claude Code, qué modelo corresponde a cada nivel y cómo cambiarlo está en [MODELOS.md](04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md).

Tres hábitos ahorran más que elegir bien el modelo:

- **Cierra y abre charlas en vez de alargarlas.** Cada mensaje de una charla larga vuelve a cargar todo lo anterior. Al terminar una unidad de trabajo, cierra la sesión dejando la memoria al día y empieza la siguiente en una charla nueva: el proyecto se retoma desde sus archivos, no desde el chat.
- **Revisa un proyecto entero solo cuando vas a trabajarlo.** Una revisión integral es de lo más caro que hace el kit. Tiene sentido antes de trabajar un proyecto, no para tenerlo al día mientras no lo tocas.
- **Escribe tú las decisiones en vez de pegarlas.** Una frase tuya, aunque sea corta, evita que la IA te pida confirmar lo que pegaste, y esa ida y vuelta también gasta sesión.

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

Si en un mismo mensaje pides algo y preguntas qué opina la IA, ella responde la pregunta, te muestra lo que haría y espera tu visto bueno antes de hacerlo. Si quieres que lo haga sin más, pídelo sin preguntar.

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

Al recibir cada resultado, la IA debe explicar el siguiente paso pertinente y formular la pregunta necesaria para avanzar, sin esperar que preguntes «qué sigue». Si la acción ya está autorizada y no tiene impedimentos, debe continuar dentro del encargo; no pedir permiso por cada archivo. Si cambia alcance o requiere una decisión reservada, debe presentar acción, propósito, ubicaciones y criterio antes de solicitarla. Esto vale durante todo el recorrido, no solo al inicio. Pausa, cierre y conversación acotada no obligan a iniciar otras fases ni a aceptar cada paso; véase el [recorrido común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md).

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

La IA te dice qué kit y qué versión usa, y qué módulos elige y aplica, con su nombre, su versión si la declaran y para qué. Los métodos sin versión propia remiten a la del kit. Que lea un módulo no significa que lo aplique. Te lo comunica cuando establece o cambia esa selección y lo guarda en la memoria del proyecto, si tiene permiso para escribirla, sin que tengas que preguntarlo ni repetirlo en cada respuesta.

## Organización sin perder control

La estructura de carpetas pertenece al proyecto, no se copia íntegramente del kit. Pide árbol propio, función de espacios y distinción entre existente, necesario ahora y previsto. Una vez aprobado el alcance, la creación puede ser progresiva.

Al crecer el contenido, solicita una revisión de adecuación: ¿sigue siendo fácil encontrar fuentes, distinguir borradores y retomar? La conclusión puede ser mantener el esquema. Si se propone reorganizar, revisar motivo, dependencias y protección de originales antes del cambio.

La IA debe relacionar los propósitos y resultados con las funciones y ubicaciones de las carpetas, acordar contigo los nombres y estados, y explicar cómo pasan los aportes y el trabajo en curso a revisión y entrega. Puede usar un solo archivo con secciones o subdividir cuando la lectura, los formatos, los permisos o los responsables lo pidan. No hay un número obligatorio de carpetas.

Si quieres usar GitHub, la IA debe delimitar qué se versiona y qué se comparte, para quién es visible y qué queda fuera, con los derechos y permisos que correspondan. Guardar un proyecto en tu equipo, subirlo a un repositorio y publicar un producto son acciones distintas. El [recorrido de organización](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos sirven para adaptar el esquema antes de crearlo.

No aceptar memorias o registros de decisiones duplicados por módulo. Los resultados específicos deben integrarse en un expediente único.

## Aportar documentos sin convertirlos en órdenes

Pide a la IA la ruta de la bandeja de aportes. Se habilita con la primera organización documental autorizada y puede reutilizar una carpeta existente. Allí puedes dejar PDF, JPG, planillas o notas; informa cuando agregues material, pues la aplicación puede no detectar cambios automáticamente.

Explica su intención: «Este PDF es una propuesta para evaluar y rescatar ideas; no aprueba sus afirmaciones ni obliga a conservarlo todo». Si parte del contenido es vinculante, identifica documento, versión, sección y alcance: «Esta sección es una regla aprobada para este entregable». La IA conserva esas distinciones y contrasta datos; no asigna autoridad sola.

La bandeja tendrá instrucciones y registro de revisión. No deposites contraseñas o tokens; acuerda tratamiento apropiado para material sensible. En etapa de solo lectura puedes reunir información por tu cuenta, pero la IA debe esperar permiso antes de crear archivos.

## Memoria y autorizaciones

La memoria persistente (MP) debe conservar fundamentos, cambios, pendientes y corte vigente. No basta un resumen breve, pero tampoco una acumulación de prioridades incompatibles.

La escritura de memoria también necesita estar dentro del alcance. Si solo se pidió opinión sin archivos, la IA no debe registrar automáticamente esa idea como decisión. Cuando la documentación esté autorizada, puede persistir lo discutido manteniendo estados: candidato, propuesta, aprobado o pendiente.

La IA debe incluir la memoria en su primera propuesta de escritura y comprobar que quedó guardada en esa misma unidad de trabajo, sin esperar a que la pidas. En un proyecto pequeño puede bastar una sección clara dentro del plan o del índice. Todos los módulos usan esa misma memoria; si coordinas varios proyectos, el coordinador lleva su propio corte y enlaza el de cada uno, según el [protocolo 04](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md).

Antes de cambiar de fase, pausar o entregar, la IA actualiza el corte de la memoria dentro de su permiso y revisa los documentos afectados, también los que no editó. Si no tiene permiso para escribir o no pudo comprobar que guardó, te avisa de que la continuidad quedó pendiente y de qué efecto tiene. Después de una compresión del contexto o en una sesión nueva vuelve a leer las fuentes, en vez de fiarse del chat. El próximo paso propuesto nunca debe aparecer como si ya se hubiera hecho.

## Revisar el estado de un proyecto

Revisar, adoptar cambios del kit, pausar, cerrar, preparar o retomar son decisiones distintas, y conviene pedirlas por separado. Antes de cualquiera, la IA comprueba las fuentes y las autorizaciones de cada carpeta; si el estado declarado no se sostiene, lo deja por confirmar. Pausar requiere que lo indiques expresamente, y dar por terminado un proyecto requiere cumplir sus criterios de cierre y la aceptación que corresponda. Un proyecto inactivo no está pausado, y una fase terminada no es un proyecto terminado. Los criterios comunes de estado están en el [núcleo 04](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md).

## Traspasos entre aplicaciones o carpetas

Si la nueva aplicación lee la misma carpeta, no hace falta copiar nada: el proyecto se recibe en su lugar, y con Claude Code eso es `/kit-recibir`. Si necesitas llevar un proyecto a otra carpeta o a una aplicación que no accede a tu disco, la [guía de traspasos](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/GUIA_USUARIO_TRASPASOS.md) del módulo de migración explica cómo pedirlo y qué comprobar.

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

Cuando el proyecto adopta una versión nueva del kit, la IA debe revisar su efecto sobre los documentos existentes, corregir dentro del permiso y comprobar el resultado. Cambiar el número de versión no basta. Las pausas y las decisiones aprobadas se mantienen, y lo que se comprobó queda registrado en la memoria con su evidencia.

Pide separar contenido producido, comprobaciones realizadas, resultados y límites. Abrir un archivo no acredita revisión visual; contar enlaces no prueba coherencia; una simulación no demuestra funcionamiento real. Las afirmaciones deben reflejar el método y entorno de evidencia.

Pide justificar los controles importantes con requisito, documento/sección, comprobación, evidencia y resultado. Si aparece un cierre incorrecto, debe rectificarse conservando su historia. En recepción de otra IA, el guion que recibirá no debe incluir las soluciones particulares reservadas al evaluador.

Para recursos técnicos, exige versión, requisitos y pruebas proporcionales. La biblioteca incluye una referencia Windows opcional; no ejecutarla por el solo hecho de encontrarla en el kit.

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

Consultar [control de colaboración](02_Metodos_Transversales/CONTROL_COLABORACION_Y_DECISIONES.md), [seguridad](SECURITY.md), [pausa](01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md) y [colaboración en el kit](CONTRIBUTING.md) cuando corresponda. Este manual es opcional: las reglas que la IA debe seguir están en el bloque de reglas del [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md) y en el `AGENTS.md` de cada proyecto.
