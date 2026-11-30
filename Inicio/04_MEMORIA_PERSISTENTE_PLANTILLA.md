# Memoria persistente

El proyecto conserva una sola memoria al cambiar de aplicación sobre la misma carpeta. Las reglas de identificación y continuidad están en el [componente 05](05_AGENTS_PLANTILLA.md#bloque-de-reglas); los adaptadores no crean otra fuente de estado.

## Protocolo obligatorio de continuidad persistente

Este protocolo pertenece al núcleo y se aplica al trabajo continuado de cualquier proyecto, con o sin módulos. La plantilla posterior se adapta al alcance: no obliga a crear todos sus apartados, carpetas ni archivos. Conversación y revisión en solo lectura no autorizan persistencia.

### Identificar y establecer la memoria

Con definición suficiente, localizar la MP existente y comprobar función, acceso y corte. Si falta, incluir su establecimiento en la primera propuesta de escritura junto a los entregables: ubicación concreta, mínimo y enlace desde la entrada. Crear/completarla en esa primera unidad cuando el permiso lo permita; no esperar al final ni al cambio de proveedor. No presentar solo resultados especializados dejando la continuidad para después.

Un proyecto pequeño puede usar una sección «Memoria y corte vigente» en su plan o índice. Identificar explícitamente archivo/sección responsable y enlazarlo desde la entrada; no presumir equivalencia por encontrar próximos pasos dispersos. Proyecto organizado reutiliza su MP. Todos sus módulos y fases actualizan esa misma fuente, sin memorias por módulo, fase, sesión o proveedor.

### Estado vigente e historia

La memoria empieza con un único **estado vigente**: lo que hoy es verdad del proyecto y lo que sigue. Se reemplaza en cada cambio, no se le añaden entradas. Lo fechado, como unidades terminadas, cortes anteriores o decisiones ya aplicadas, pasa a un archivo de historia aparte, por ejemplo `MEMORIA_HISTORIA.md`, que el estado vigente enlaza. La historia no se reescribe.

- Tamaño máximo propuesto del estado vigente: unos 10 KB, del orden de 100 líneas. Es lo que una sesión puede leer completo al empezar sin gastar la sesión en ello.
- Si lo supera, lo que sobra es historia, o detalle que pertenece a otro registro: decisiones, preguntas, roadmap o el propio entregable.
- En una intervención o un incidente, donde cada paso cambia el estado, los pendientes operativos van al plan de la intervención y no a la memoria, que enlaza el plan. El tamaño del estado vigente se revisa al cerrar cada unidad de trabajo, no solo al cerrar la sesión: en un caso real una memoria pasó de 4 a 6 KB en una sola sesión de intervención.
- Un proyecto pequeño puede tener el estado vigente como sección y la historia al final del mismo archivo, separadas por un título claro, mientras el estado siga dentro del tamaño.
- Lo que el estado vigente afirma sin haberlo comprobado contra los archivos o con un comando, lo marca: `[INFERIDO]` (deducido, no comprobado), `[INCOMPLETO]` (parcial; dice qué falta) y `[PREVISTO]` (acordado, todavía sin hacer). Un dato que caduca, como un precio, un plazo o una cifra de otra fuente, lleva `[vence AAAA-MM-DD]`. Quien retoma comprueba primero lo marcado, y quien lo comprueba quita la marca. `sesion.py retomar` lista lo marcado y el verificador de proyecto avisa los datos vencidos. Son marcas de la memoria: no reemplazan las etiquetas de evidencia y cobertura, y los documentos para personas siguen declarando los límites con palabras.
- Quién respalda un dato comprobado puede escribirse al lado: `[verificó: persona]` si lo confirmó una persona (el responsable u otra) y `[verificó: IA]` si lo comprobó una IA contra los archivos o con un comando. No es un pendiente: `sesion.py retomar` no lo lista y no reemplaza la marca de lo no comprobado; sirve para saber, al retomar, qué dato respalda una persona y cuál solo una IA.
- Cuando un dato ya escrito resulta falso, se corrige en el estado y la corrección queda en la historia, que no se reescribe, con esta forma: «Corrección AAAA-MM-DD: decía …, es …; lo comprobó … con …». Así la sesión siguiente ve que hubo un error y por qué se cambió, sin buscarlo en Git. Una pregunta que nadie puede responder todavía va en los pendientes del estado, con quién la responde; al responderse, la respuesta se anota en la historia y la pregunta sale del estado. No hay archivos aparte para correcciones ni preguntas: hay una sola ubicación para cada cosa.

Si el permiso se limita a determinados archivos, respetarlo: sección equivalente dentro de ellos solo si corresponde a su objeto autorizado, o propuesta de ampliación mínima. No crear un tercer archivo por inferencia. Si falta establecer o actualizar el corte y no hay permiso/capacidad de guardado, informar «continuidad persistente pendiente», entregar corte revisable en pantalla cuando corresponda y continuar únicamente trabajo independiente autorizado. No declarar recepción persistida ni retoma autónoma preparada mientras falte el registro esencial. Guardado humano o bloque entregado no acreditan archivo accesible hasta comprobarlo.

### Contenido mínimo comprobable

| Materia | Qué debe localizar otra sesión |
|---|---|
| Identidad y alcance | Objeto, destinatarios, resultado vigente, exclusiones y fecha/corte |
| Fuentes y lectura | Entrada, instrucciones, fuentes responsables por materia, fundamentos/historial; cobertura y límites |
| Estado y resultados | Trabajo concluido/parcial, ubicación/versión, comprobaciones/evidencia; elaboración, aceptación y entrega separadas |
| Autoridad | Decisiones/permisos humanos por acción/ruta y referencia inequívoca; propuestas y decisiones reservadas |
| Pendientes | Incógnitas, contradicciones, riesgos, responsable asignado o por confirmar y efecto |
| Continuación | Próxima acción exacta, resultado/criterio, estado autorizada/propuesta/suspendida y condición de avance |

Enlazar registros responsables sin reproducirlos como otras copias editables. MP orienta el corte, pero no sustituye evidencia primaria ni otorga autoridad por resumir una decisión. Las instrucciones, autorizaciones y decisiones del responsable humano dadas en el chat se registran en el registro de decisiones, con fecha, objeto y alcance, y la memoria las enlaza; el registro de fuentes queda solo para fuentes citables. No inventar aprobación ni heredar permisos de otro proyecto.

### Autorizaciones amplias por tema

El responsable puede delegar por tema, por ejemplo «documentar y mejorar la propuesta completa de la tienda», en vez de autorizar acción por acción. Una delegación así vale hasta nuevo aviso y se registra como decisión con fecha, tema y alcance, junto con la lista explícita de lo que sigue reservado. Siempre quedan reservados, salvo indicación específica: la oferta comercial (precios, condiciones y promesas a clientes), la publicación, el gasto y cualquier compromiso o contacto con terceros. Dentro del tema delegado, los pasos no requieren confirmación; fuera de él o en lo reservado, sí. Una delegación es una decisión del proyecto: no cambia los controles de permisos de la aplicación que se usa, que pueden seguir pidiendo aprobación o bloqueando acciones. Conviene preverlo al planificar.

### Avisos entre proyectos relacionados

Dos proyectos pueden registrar el mismo hecho, por ejemplo el estado de un sitio o de una cuenta. Si el hecho cambia en uno, la memoria del otro queda diciendo algo falso. El proyecto donde cambió no escribe en la memoria ni en las reglas del otro, ni en ningún archivo suyo: registra el aviso en su propio estado vigente, como pendiente para el otro proyecto, y se lo dice al responsable en el chat. El responsable lo lleva al otro proyecto, en su propia sesión, por ejemplo dejándolo en su bandeja de aportes o diciéndoselo al abrirlo. Allí se trata como un antecedente fechado que se contrasta con los archivos, no como una orden. Viene de un solo caso real.

### Mantener y comprobar antes de transitar

1. Nueva sesión, compresión de contexto o cambio de aplicación: leer entrada, MP, reglas, decisiones y fuentes necesarias según orden propio; contrastar corte y cambios reales. No reconstruir desde el resumen del chat. Si falta MP, diagnosticar desde fuentes responsables y proponer recuperación autorizada, sin inventar antecedentes.
2. Cambio material de alcance, permiso, decisión, resultado, estado, entorno o prioridad: persistir durante la unidad, antes de pasar a otra fase/rama o entregar su cierre. En tareas extensas dejar puntos de continuidad al concluir unidades verificables, sin esperar al final ni registrar cada comando/mensaje.
3. Registrar cada cambio solo donde corresponde a su tipo, según la tabla siguiente, y no recorrer todos los documentos que repiten un dato. Si el proyecto todavía repite el estado o la versión en otros documentos, proponer una vez sustituir esas repeticiones por un enlace a la memoria; mientras no se acepte, se actualizan solo cuando cambia ese dato.

| Tipo de cambio | Dónde se registra | Dónde no |
|---|---|---|
| Decisión del responsable, incluidas sus instrucciones y autorizaciones | Registro de decisiones, estado vigente de la memoria y el documento que la decisión cambia. El changelog, si existe, la enlaza en una línea sin repetirla | No en el registro de fuentes ni en el archivo de reglas, salvo la línea de estado |
| Cambio de estado: pausa, retoma, cierre | Decisión, estado vigente de la memoria y línea de estado del archivo de reglas | No en el README, el índice ni el roadmap: enlazan la memoria |
| Avance del trabajo | El entregable y el estado vigente de la memoria | No en documentos que solo lo enlazan |
| Pendiente operativo de una intervención o un incidente | El plan de la intervención | No en la memoria, que enlaza el plan |
| Cobertura y contraste requisito → evidencia | Solo al cerrar una fase y al adoptar una versión del kit | No en cada sesión ni en cada cambio |
| Lo que ya no es vigente | Archivo de historia de la memoria, fechado | No en el estado vigente |

4. Releer estado final: comparar contenido, versión, autoridad, permisos, pendientes y próximo paso, además de rutas. Registrar cobertura, resultados y discrepancias en gobierno existente. Si faltan escrituras necesarias, explicar efecto y pedir solo esa ampliación; limitar la conclusión dependiente sin declarar coherencia completa ni detener unidades independientes.
5. Entregar ubicación del corte y siguiente acción compatible en conversación; continuar si autorizada/no bloqueada. Responder una pregunta lateral y seguir el encargo vigente, salvo pausa, cancelación o dependencia real. Aceptación, pausa y cierre conservan sus condiciones.

### Contrastar el mandato y conservar su alcance

Registrar el resultado humano vigente, su fuente y alcance; contrastarlo con selecciones, planes y permisos anteriores antes de reutilizarlos. No estrechar el objetivo para ajustarlo a documentos disponibles. Un cambio material de objeto, exclusión o autoridad requiere decisión localizada y conciliación de los documentos afectados. Mantener inventario, lectura y entrega diferenciados. Ante traspaso, registrar actor/acción/ruta/fase y condición: permiso del preparador no se transmite al receptor por inferencia.

Comprobar adecuación sobre los artefactos reales finales y las fuentes esenciales, no desde una declaración de otro chat. Si no fueron inspeccionados, indicar ese límite y no afirmar cierre del resultado dependiente. La MP conserva próximo trabajo permitido del proyecto y recuperación desde sus archivos, no solamente un resumen de lo hecho durante la prueba.

### Control de aplicación y cierre con evidencia

Adoptar una versión registra una referencia; no demuestra que sus reglas estén aplicadas. Al adoptar una versión del kit y al cerrar una fase, y solo entonces, identificar requisitos pertinentes del núcleo, métodos, módulos y criterios acordados. Contrastar su aplicación en los artefactos finales y documentos que repitan el dato, aunque no se hayan editado. No auditar toda la biblioteca ni registrar cada mensaje.

Conservar en la MP o registro de comprobaciones ya responsable un contraste proporcional, en tabla o texto equivalente: **requisito y localizador → artefacto/versión y sección → comprobación realizada → evidencia localizada → resultado y efecto**. Una casilla marcada, una declaración de relectura o una cifra de enlaces no sustituyen esa evidencia. Puede agrupar requisitos con la misma comprobación; no exige otro archivo ni guardar razonamiento interno, sino justificaciones y resultados verificables.

Resultados: **COMPROBADO**, **INCUMPLIDO**, **NO_COMPROBADO** o **NO_APLICA** con fundamento. Una falta esencial impide cerrar el objeto dependiente. Corregir dentro del permiso y comprobar de nuevo sobre el estado final; sin permiso o acceso, conservar pendiente, responsable/condición y efecto. Mantener pruebas válidas y continuar unidades independientes autorizadas. Elaborado, comprobado, aceptado y entregado conservan sus condiciones separadas.

Incluir organización declarada frente a archivos reales, ubicación de la MP y recorrido de lectura; estados, versiones, permisos y próxima acción frente a sus fuentes; y condiciones particulares de los resultados seleccionados. Existencia de destinos, coherencia de contenido, revisión visual y operación se registran por separado. Si se detecta un cierre demasiado amplio, añadir una corrección fechada y delimitar el corte vigente, preservando el anterior y los controles que siguen válidos.

Para entregas/exportaciones autorizadas, comprobar también el artefacto final y su formato frente a la fuente: codificación/saltos, estructura legible, referencias, versión y cobertura. Guardar observaciones actuales separadas de pendientes declarados en el corte previo. No normalizar originales o bytes exigidos por herramientas por rutina. Preparación documental, acceso técnico, comprensión observada y aceptación son controles diferentes; un fallo limita su criterio/objeto y no invalida automáticamente evidencia independiente.

Cuando se autorice un cambio de espacio de trabajo responsable, conservar en la MP o registro existente origen/destino, corte transferido, decisión de sucesión/coexistencia, responsable por materia y condición de vigencia. La copia de recepción sigue siendo una fotografía hasta esa decisión; evitar dos MP operativas independientes. Contrastar instrucciones, rutas, pendientes y próxima unidad en el destino y comprobar recuperación posterior según el alcance. No activar transferencia por esta regla ni repetir una recepción universal en proyecto existente.

### Coordinación, herramientas y recuperación

Coordinador autorizado conserva memoria de su propio encargo: universo/selección, cobertura, permisos de coordinación, resultados, dependencias y siguiente paso. Enlaza MP/cortes originales por proyecto sin fusionarlos ni heredar permisos. Revisar un proyecto existente no exige coordinador ni otra MP.

Memoria automática del proveedor, instrucciones de aplicación, estado técnico/checkpoints y MP documental tienen funciones diferentes. Ninguno demuestra por sí solo continuidad, comprensión o vigencia de los otros. Si hay escritura concurrente, acordar responsables/integración antes de modificar fuente compartida; no activar delegación por este protocolo.

El historial de los archivos se lleva en Git local, que es requisito del kit, también en proyectos que no son de código y sin remoto obligatorio: cada unidad de trabajo queda como un commit y se puede volver a cualquier punto sin copiar carpetas. Si falta, se resuelve en el momento y con autorización, como cualquier instalación o escritura nueva: Git se instala con el instalador del kit o lo instala la IA, y el repositorio lo inicializa la IA. Solo si el responsable lo posterga, se anota como pendiente en la memoria y se respalda solo en un hito o una entrega, no por cada cambio, y sin manifiestos de huellas salvo que el riesgo lo justifique.

Ante interrupción conservar último corte comprobado y cambios parciales identificados; contrastar artefactos antes de repetir acciones. No afirmar ausencia de pérdida ni recuperación completa sin evidencia. Para recepción en otra sesión usar casos pertinentes del [checklist 07](07_CHECKLIST_ARRANQUE_Y_RECEPCION.md): instrucciones/enlaces correctos no prueban conducta real.

## Plantilla adaptable

Usar los apartados pertinentes en la ubicación responsable; omitir campos ajenos con fundamento y conservar siempre el mínimo anterior. El estado vigente va primero y respeta el tamaño máximo; los apartados estables, como fuentes de verdad o reglas de organización, pueden seguir en el mismo archivo; lo fechado va al archivo de historia.

## Identidad y fotografía

| Campo | Valor |
|---|---|
| Proyecto | [ ] |
| Propósito | [ ] |
| Versión o fase | [ ] |
| Fecha de fotografía | [ ] |
| Responsable humano | [ ] |
| Git/publicación | [ ] |

## Cómo tomar control desde cero

Orden completo de lectura, validaciones iniciales y condiciones que bloquean la
escritura: [ ].

## Fuentes de verdad

| Materia | Fuente vigente | Versión/fecha | Autoridad |
|---|---|---|---|
| Propósito y alcance | [ ] | [ ] | [ ] |
| Arquitectura/diseño | [ ] | [ ] | [ ] |
| Estado operativo | [ ] | [ ] | [ ] |
| Decisiones | [ ] | [ ] | [ ] |
| Código/configuración | [ ] | [ ] | [ ] |
| Pruebas/evidencia | [ ] | [ ] | [ ] |
| Datos/contratos | [ ] | [ ] | [ ] |

## Estado real

- Implementado y probado: [evidencia reproducible].
- Implementado sin prueba suficiente: [ ].
- Documentado o diseñado: [ ].
- Esqueleto/demostración: [ ].
- Pendiente: [ ].
- Fuera de alcance: [ ].

## Decisiones vigentes y reemplazadas

| ID | Estado | Decisión | Evidencia | Reemplaza a |
|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] |

## Autorizaciones y límites

| Acción o lote | Autoridad | Alcance/versión | Vigencia | Evidencia |
|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] |

## Riesgos, incidentes y contradicciones

| ID | Estado | Impacto | Evidencia | Tratamiento |
|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] |

## Capacidades pertinentes y acceso efectivo

Registro responsable/enlace: [ ]. Aplicación/entorno y fecha: [ ]. Capacidades disponibles relevantes: [ ]. Recursos efectivamente accesibles y evidencia: [ ]. No comprobados/restricciones: [ ]. Permisos humanos: [enlace al registro de autorizaciones, sin duplicarlo]. Alternativa y efecto sobre siguiente paso: [ ]. Último cambio y motivo de revalidación: [ ].

Conservar solo información pertinente; no crear otro inventario si matriz o registro existente es responsable. Aplicar el [método común](../02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) con escritura autorizada. Una nueva aplicación no hereda acceso comprobado ni controles técnicos; autorizaciones humanas persisten solo dentro de su alcance aplicable.

## Pruebas y última verificación

Comandos, entorno, fecha, resultados exactos y limitaciones: [ ].

## Trabajo activo y próximo paso

- Trabajo autorizado: [ ].
- Archivos afectados: [ ].
- Criterio de aceptación: [ ].
- Próxima acción exacta, propósito y resultado/criterio: [ ].
- Estado de esa acción: [AUTORIZADA / PROPUESTA / SUSPENDIDA / NO_APLICA].
- Dato, aceptación exigida o autorización necesaria, responsable y condición de avance: [ ].
- Continuidad comunicada al usuario y concordancia con roadmap/registro responsable: [sin duplicar el historial].

La memoria conserva continuidad pero no sustituye conducirla en conversación: al entregar la unidad, informar el siguiente paso o condición y continuar si ya está autorizado. Durante pausa permanece suspendido; cierre no exige otra fase. Aplicar el [recorrido común](../02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) proporcionalmente, no registrar cada mensaje.

## Cambios desde la fotografía anterior

Lo que deja de ser vigente pasa al archivo de historia, fechado, con qué afirmación anterior quedó reemplazada. El estado vigente no acumula estos cambios. Las decisiones no se reescriben.

## Corte vigente e historial íntegro

- Estado del proyecto: [EN_EJECUCION / PAUSADO / TERMINADO / POR_CONFIRMAR; o denominación propia con correspondencia].
- Impedimentos: [causa, alcance afectado, responsable y condición; no equivalen automáticamente a pausa].
- Fecha y decisión que sustentan el estado: [ ].
- Línea de estado del archivo de reglas concordante con este corte: [ ].
- Qué documentos constituyen el corte vigente: [ ].
- Archivo de historia de la memoria y dónde están los fundamentos: [ ].
- Qué cortes anteriores quedan como históricos: [ ].

Conservar contexto sustantivo: motivo de decisiones, alternativas evaluadas, límites, cambios de alcance, evidencias y pendientes. No sustituirlo por un resumen al comprimir el chat. Usar capas e índices cuando crezca; no acumular prioridades antiguas como si fueran simultáneamente vigentes. Un registro histórico que pasa de unos 200 KB se divide en un índice de una línea por entrada y tramos con el texto sin cambios, según `AHORRO_DE_CONTEXTO.md` de los adaptadores del kit; dividirlo no autoriza resumirlo ni quitarle entradas. CHANGELOG enumera cambios; no reemplaza su análisis o fundamento.

## Criterios comunes de estado del proyecto

| Estado | Fundamento necesario |
|---|---|
| En ejecución | Encargo humano vigente, trabajo pendiente dentro del permiso y ninguna pausa posterior. No requiere actividad diaria. |
| Pausado | Indicación humana explícita, corte y condiciones de retoma preservados. |
| Terminado | Criterios de cierre del alcance satisfechos, aceptación cuando corresponda y pendientes resueltos, excluidos o transferidos explícitamente. |
| Por confirmar | Evidencia insuficiente o contradictoria; registrar lo declarado y lo comprobable y consultar solo lo que bloquee. |

Registrar alcance/fase, fecha, fuente/localizador, indicación humana aplicable y límites en registros responsables. No inferir pausa por inactividad ni terminación por falta de pendientes registrados. Distinguir cierre de fase de proyecto. ACTIVO puede corresponder a en ejecución; CERRADO exige identificar alcance y evidencia. ARCHIVADO indica conservación/ubicación, no prueba cierre o pausa. BLOQUEADO identifica un impedimento con causa y alcance, separado del estado; conservar etiquetas históricas y explicar correspondencia sin reescribirlas.

Adopción del kit y aceptación de recepción no cambian estado. Pausa/retoma exigen indicación humana; cierre depende de criterios/aceptación. Durante pausa ejecutar solo revisión o ajuste excepcional expresamente autorizado, manteniendo el resto suspendido. El avance de un traspaso y vigencia de su paquete son dimensiones particulares del módulo de migración; no imponerlas a todos los proyectos.

## Autoridad, candidatos y validación

- Registro de fuentes y clasificación por materia: [ ].
- Declaraciones humanas todavía no verificadas: [ ].
- Candidatos exploratorios, justificación y ubicación: [ ].
- Propuestas aceptadas solo para explorar / prototipar: [ ].
- Decisiones aprobadas y autorización efectiva: [ ].
- Validaciones pendientes y responsables: [ ].

## Revisión de coherencia

| Documento / referencia | Versión y estado comprobado | Desfase encontrado | Corrección / pendiente |
|---|---|---|---|
| Memoria, iniciador e índice | [ ] | [ ] | [ ] |
| Decisiones, roadmap y preguntas | [ ] | [ ] | [ ] |
| Artefactos y evidencias | [ ] | [ ] | [ ] |

## Pausa y cierre de fase

Acta de pausa / retoma: [ ]. Una siguiente acción propuesta no es trabajo activo durante una pausa. Registrar autorización de retoma antes de avanzar.

Pendientes transferidos al cerrar fase: [ID, responsable, destino, motivo por el que no impiden el cierre y condición para la fase siguiente]. Los fallos que incumplen el criterio de aceptación impiden declarar esa fase terminada.

## Estado de la organización del proyecto

- Esquema propio vigente y ubicación: [ ].
- Árbol físico contrastado / fecha / alcance: [ ].
- Última revisión organizacional y conclusión: [mantener o ajustar con fundamento].
- Crecimiento o información nueva pendiente de integrar: [ ].
- Correspondencia de rutas y referencias actualizadas: [ ].
- Próxima revisión por hito/evento: [ ].

Enlazar el plan organizacional vigente; no duplicar su árbol completo como otra fuente editable. Conservar historial y revisar organización cuando cambie contenido, relaciones o alcance.

## Control de trabajo autorizado

Modalidad y alcance vigente: [ ]. Propuestas que no deben materializarse todavía: [ ]. Acuerdos humanos y evidencia: [ ]. Decisiones reservadas: [ ].

La persistencia de contexto se realiza dentro de la autorización de escritura. Si se pidió solo conversar, no registrar autónomamente una propuesta como decisión; conservar la distinción al documentar después.

## Selección metodológica y cambios

Kit/referencia utilizada y versión comprobada, condición local/publicada y fecha: [ ]. Selección comunicada al usuario: [ ]. Nombres/versiones declaradas y finalidad; materiales consultados frente a seleccionados/aplicados: [enlace al registro responsable, sin otra copia]. No inventar numeración ni adoptar cambios en otros proyectos. Registro vigente de módulos/métodos y entregables acordados: [enlace, sin duplicar tabla]. Último cambio de selección y fundamento: [ ]. Alcance conservado y ampliación pendiente: [ ]. Resultados/evidencia reutilizables o invalidados: [ ]. Referencias afectadas y comprobación: [ ]. No reiniciar el proyecto por cambiar de módulo; documentar solo dentro del permiso de escritura.

## Continuidad de aportes del usuario

Ruta única comunicada: [ ]. Registro vigente enlazado: [ ]. Última revisión y cobertura: [ ]. Archivos nuevos o pendientes: [ ]. Indicaciones humanas de autoridad y alcance: [enlace a decisiones/autorizaciones]. No duplicar el inventario ni convertir pendientes en aprobaciones.

## Mantenimiento del corte y pendientes

Recorrido documental revisado: [entrada/versión, documentos afectados, fecha, cobertura, cambios y límites; reutilizar registro existente]. Al integrar ampliaciones, aplicar [continuidad de lectura](../02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md) dentro de escritura autorizada. No registrar cada frase ni confundir revisión editorial con comprensión validada.

Actualizar los campos vigentes, no acumular cortes activos. Contrastar cabecera y cuerpo: estado, versiones, tablas, instrucciones y próximo paso. Conservar fundamentos anteriores enlazados, fechados y fuera del recorrido operativo; las reglas persistentes aplicables siguen accesibles.

Conciliación de pendientes: [resultado elaborado / comprobado / aceptado / entregado, responsable y efecto]. No confundir aceptación pendiente con elaboración pendiente.

Representaciones autorizadas: [artefacto, modelo/versión cubierta, exclusiones, ampliaciones no reflejadas y fecha/tipo de comprobación]. Enlazar su registro responsable, sin duplicarlo. Ver el método de organización y continuidad.
