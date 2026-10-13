# Migración y continuidad entre proveedores de IA

Módulo opcional · v1.3.0 · 2026-10-13 · referencia kit 2.6.0; publicación en el [README del kit](../../README.md). Preparación no acredita recepción, transferencia o trabajo posterior.

## Cómo leer este módulo

Este archivo es la ruta corta: lo que sirve a cualquier recepción de un proyecto, también cuando la nueva aplicación trabaja sobre la misma carpeta. Lo que solo hace falta cuando hay copia entre carpetas, una aplicación sin acceso al disco, varios proyectos coordinados o una prueba formal de recepción está en el anexo, sin recortes:

| Necesidad | Dónde |
|---|---|
| Entrada fundamentada por proyecto, copia, sucesión y coexistencia, coordinador, piloto, paquetes e historial de traspasos | [Anexo de copia y coordinación](ANEXO_COPIA_Y_COORDINACION.md) |
| Casos para comprobar una aplicación de destino y una recepción | [Protocolo MIG-T](PROTOCOLO_COMPROBACION.md) |
| Controles por marcar | [Checklist de traspaso](CHECKLIST_TRASPASO.md) |
| Cómo pedirlo y qué comprobar, para el responsable humano | [Guía de usuario](GUIA_USUARIO_TRASPASOS.md) |
| Bloque para iniciar un traspaso | [Iniciador de traspaso](INICIADOR_TRASPASO.md) |
| Qué archivo carga cada aplicación | [Perfiles de aplicación](../../04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md) |

Cuando esta ruta nombra una sección que no está aquí, como «De la recepción al trabajo en destino» o el contrato de la entrada, está en el anexo. La parte del anexo no se ha ejecutado nunca en un caso real; la ruta corta es la que aplican las recepciones observadas.

## Activación y relación con el núcleo

Aplicar cuando cambien proveedor, aplicación, equipo o mecanismos de contexto y sea necesario conservar continuidad verificable. Una retoma ordinaria utiliza el [componente 06](../../01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md); este módulo añade diagnóstico de compatibilidad, adaptación y aceptación de recepción. Elegir solo resultados necesarios según el [acuerdo común](../README.md). Cambiar el modelo dentro de la misma aplicación no exige por sí solo una migración completa.

Definir proyectos incluidos, origen/destino, responsable, propósito, primer resultado, permisos de lectura/escritura/transferencia y criterio de cierre. No deducir permisos de paquetes antiguos. Preparación local, carga a otro servicio, instalación, credenciales, configuración, publicación y retoma son acciones distintas. Los proyectos pausados permanecen pausados; verificar su acta y autorización humana de retoma.

### Entrada y lectura metodológica

Al pedir aplicar el [iniciador](INICIADOR_TRASPASO.md), la IA conduce su procedimiento de recepción: consulta las referencias necesarias sin recordatorios humanos y recupera lecturas truncadas accesibles. Se puede activar por ruta o copiando el bloque. Los campos se completan progresivamente; no exigir destino para inventario neutral. La falta de documentos en un coordinador nuevo no elimina un propósito ya declarado. Falta de universo autorizado bloquea inventariar carpetas, pero permite completar las lecturas metodológicas independientes pertinentes. Diagnóstico exige lecturas y evidencia suficientes, no un mero acuse ni una declaración de truncamiento.

## Secuencia y resultados proporcionales

1. Delimitar carpeta contenedora o lista elegida; inventariar posibles proyectos y paquetes sin asumir que cada carpeta es proyecto. Registrar incluidos, excluidos y pendientes, y cobertura completa/parcial por proyecto. Inventariar no autoriza modificar ni transferir. Reutilizar coordinador si existe, conciliando su índice con el universo elegido; no crearlo obligatoriamente. Fecha de preparación y fecha de comparación distintas; conciliar proyectos nuevos, ausencias, cambios y dependencias. Una ausencia puede ser temporal, deliberada o desconocida: registrar fundamento humano o evidencia, no inferirlo del nombre.
2. Diagnosticar cada proyecto seleccionado siguiendo su orden propio y contrastar cualquier paquete con sus fuentes responsables. El inventario orienta la revisión; no sustituye lectura de instrucciones, MP, decisiones, trabajo pertinente y evidencia. Aplicar la suficiencia de revisión descrita más abajo, registrar cobertura y reconciliar contradicciones dentro del permiso o dejarlas localizadas con su efecto. Reutilizar resultados válidos y preservar historia; un índice global no acredita preparación ni estado particular.
3. Identificar producto/aplicación/modalidad de destino, versión y entorno cuando sea necesario adaptar o validar. Puede quedar pendiente durante inventario y diagnóstico neutral. Verificar capacidades disponibles mediante documentación oficial y comprobación autorizada: archivos locales o subidos, referencias/importaciones, persistencia, lectura visual, ejecución, conectores y permisos. Declarar no probado cuando no se pueda comprobar. El nombre de un proveedor no identifica estas capacidades.
4. Preparar correspondencia de instrucciones: regla neutral y fuente responsable → mecanismo de destino → efecto conservado → diferencia/limitación → comprobación. No traducir nombres de herramientas como si fueran compatibles ni suponer que AGENTS.md, CLAUDE.md, memoria automática o instrucciones de proyecto se cargan igual. No generar archivos específicos si el destino ya lee la fuente única; si requiere adaptador, mantenerlo breve y enlazado, sin otra memoria editable.
5. Preparar o reutilizar una entrada fundamentada por proyecto para el objeto acordado, según el contrato descrito más abajo. Si incluye transferencia y continuidad, aplicar «De la recepción al trabajo en destino»: roles, copia/acceso compartido, autoridad y recuperación, no solo respuesta documental. Organizar recepción por capas: entrada orientadora, documentos responsables, historial sustantivo y evidencias accesibles según necesidad. No resumir como sustitución del expediente ni cargar todo automáticamente. Si el destino no accede a enlaces locales, proponer una exportación o copia controlada con origen/versión/fecha y procedimiento de actualización; identificarla como copia fechada (snapshot), no fuente vigente independiente.
6. Revisar datos y derechos antes de transferir. Excluir secretos y contenido no autorizado; no pegar credenciales en prompts. La autorización para leer una carpeta no autoriza subirla a un tercero. Revisar alcance y políticas oficiales pertinentes del producto/cuenta si se acuerda transferencia; no prometer privacidad o retención por el nombre del proveedor. Mantener exclusiones y motivo sin exponer datos sensibles.
7. Proponer un piloto cuando reduzca incertidumbre: proyecto representativo, de riesgo acotado y documentación suficiente. No es requisito de toda migración. Ejecutar recepción en destino solo si está identificado y hay acceso y alcance autorizados. Antes de modificar el proyecto, la IA receptora debe reconstruir el contexto necesario desde fuentes accesibles: explicar decisiones y fundamentos pertinentes, estado/pausa, autoridad, evidencia, dependencias y siguiente acción. Citar localizadores y contrastar su respuesta con el corte y criterios por proyecto: una declaración de «entendido» no acredita comprensión. No pedir que implemente para probar recepción.
8. Corregir discrepancias y repetir lo afectado. Registrar por proyecto y objeto preparación, acceso efectivo, recepción observada y aceptación aplicable con evidencia y responsable; no llamar recepción preparada a un diagnóstico del conjunto. La aceptación del traspaso no aprueba diseño ni retoma proyectos. Escalar a otros proyectos por riesgo/dependencia y aprendizaje del piloto, no por copia ciega.
9. Cerrar la unidad acordada por proyecto y objeto, distinguiendo diagnóstico, preparación, recepción y, cuando sean el alcance, transferencia, continuidad y recuperación en destino. Un cierre del coordinador no convierte los proyectos pendientes en recibidos. Transferir pendientes con recuperación desde archivos. Preservar originales, cambios/adaptadores identificados y punto de reversión; no borrar cuentas, paquetes o archivos del origen por completar el traspaso. Registrar próximo paso exacto y autoridad necesaria.

## Alcance vigente e inventario antes de seleccionar

Antes de reutilizar un paquete o piloto, localizar el encargo humano vigente y compararlo con su alcance anterior. Distinguir proyecto íntegro, subconjunto documental, custodia y evaluación del flujo completo. No redefinir el resultado solicitado para que coincida con los archivos ya seleccionados. Una selección anterior no se convierte en decisión vigente por reutilizar su carpeta. Si cambia el objeto, actualizar la MP y la entrada dentro del permiso; una reducción material necesita decisión humana localizada.

Inventariar todo el proyecto original dentro de las rutas de lectura autorizadas antes de seleccionar materiales. Registrar rutas relativas y formatos, función, autoridad/corte y dependencias; distinguir archivos reales de referencias externas y accesos no disponibles. No atravesar enlaces o carpetas externas sin alcance. El inventario no equivale a lectura integral: revisar íntegramente instrucciones/corte y los fundamentos esenciales del resultado; declarar cobertura selectiva del resto y profundizar cuando su función afecte al encargo.

Cada archivo inventariado debe tener tratamiento explícito: incluido, conservado como historia, excluido o pendiente. Puede agruparse material homogéneo si se enumeran sus miembros y se justifica la función común. Para cada exclusión, conservar motivo, efecto y decisión aplicable; no omitir operación, roadmap, evidencias o historia solo porque no están en el piloto anterior. Duplicados históricos pueden conservarse como antecedentes sin activar sus instrucciones o scripts. Secretos, derechos y dependencias requieren tratamiento autorizado propio, no copia indiscriminada.

Contrastar total inventariado, clasificación, lectura y conjunto entregado como medidas distintas. Ningún archivo queda sin tratamiento. Un subconjunto puede ser válido para un encargo parcial; no acredita traslado íntegro. Si el objetivo es íntegro y la propuesta lo reduce, presentar esa discrepancia y resolverla antes de recomendar el inicio del flujo completo. La falta de acceso limita la cobertura comprobada, no permite afirmar que el resto no existe. La [herramienta opcional de inventario y verificación](../../04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/README.md) produce el listado por archivo, comprueba que ninguno quede sin tratamiento y contrasta origen y destino; no sustituye la lectura ni la decisión sobre cada exclusión.

El criterio de continuidad se define sobre el proyecto y su próximo trabajo permitido, no solamente sobre la MP del ensayo. Custodia o recepción documental no sustituyen un encargo de continuidad operativa. Preservar pausa, decisiones y pendientes; si no hay trabajo de negocio habilitado, identificar esa condición sin inventar retoma. En otra sesión, la entrada y MP propias deben permitir recuperar fundamentos, trabajo parcial y siguiente unidad sin el chat anterior.

## Control del estado del proyecto antes, durante y después del traspaso

Adoptar una versión del kit, comprobar el estado, preparar un traspaso, pausarlo y retomarlo son acciones independientes. La actualización del kit no cambia proyectos automáticamente. Revisar cada proyecto seleccionado siguiendo su iniciador y sus fuentes responsables; no exigir adopción previa para inventariar ni reiniciar proyectos organizados.

### Tres dimensiones independientes

| Dimensión | Estados y fundamento |
|---|---|
| Proyecto | En ejecución, pausado, terminado o por confirmar según criterios comunes del [componente 04](../../01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md). No requieren seleccionar migración. |
| Traspaso | Preparación; listo para recepción conforme a criterios de preparación acordados; recepción en revisión; validado para objeto y criterios concretos; cerrado con pendientes explícitos. Registrar cancelación si ocurre y conservar su fundamento. Preparación no acredita recepción. |
| Paquete | Vigente para alcance/destino declarado; pendiente de actualización; sustituido; histórico. Registrar corte, fundamento y fecha de revisión. Una recepción histórica validada no hace vigente su paquete indefinidamente. |

Conservar vocabulario propio si ya existe, documentando correspondencia: activo puede corresponder a en ejecución; cerrado requiere comprobar qué alcance cerró. Archivado indica conservación o ubicación, no prueba por sí mismo pausa o terminación. Bloqueos y riesgos se registran aparte: no equivalen automáticamente a pausa. No inferir pausa por inactividad, ejecución por actividad reciente ni cierre por ausencia de pendientes registrados. Distinguir fase terminada de proyecto terminado.

### Procedimiento y autoridad

1. Leer instrucciones, memoria, decisiones, alcance, autorizaciones y evidencia pertinente; localizar último corte y cambios posteriores. Registrar estado declarado y estado comprobable, fuente/localizador/fecha y límites; dejar por confirmar si no puede conciliarse.
2. Evaluar versión del kit adoptada y cambios pertinentes como revisión separada. Proponer o adoptar únicamente dentro de autorización humana aplicable; conservar decisiones y resultados válidos.
3. Presentar discrepancias y decisión necesaria: revisión, adopción, pausa, cierre, preparación o retoma. No exigir permisos repetidos para pasos ya autorizados, ni interpretar recepción/adopción como cambio de estado.
4. Aplicar pausa o retoma solo con indicación humana explícita sobre proyectos y alcance. Cierre requiere criterios comprobados y aceptación prevista; si falta, registrar cierre propuesto o por confirmar. Reutilizar acta y registros de gobierno; no crear un expediente por módulo.
5. Con escritura autorizada, conciliar entradas, memoria, decisiones, preguntas, roadmap y referencias afectadas. Conservar corte recuperable, trabajo concluido/parcial, pendientes con responsable y efecto, límites y próximo paso propuesto o autorizado. Si es solo lectura, informar sin persistir.
6. Validar recepción documental por separado de pruebas operativas y retoma de negocio. Un proyecto pausado puede tener traspaso validado y paquete vigente sin reactivarse. La revisión excepcional durante pausa debe tener objeto autorizado y preservar el resto suspendido.

Antes de transferir trabajo activo puede proponerse pausa para evitar conflictos; no imponerla a todos ni ejecutarla por selección del módulo. Continuidad simultánea requiere acuerdo propio de coordinación. El inventario central, cuando exista, registra proyecto, estado, fecha de comprobación, fundamento enlazado, versión adoptada y situación del traspaso/paquete; la evidencia particular permanece en cada proyecto. El coordinador no otorga permisos de escritura en sus carpetas.

### Comprobación del control

- Cada estado tiene alcance, fecha y fundamento localizado, o incertidumbre explícita.
- Adopción, recepción y vigencia no alteran automáticamente ejecución/pausa/cierre.
- Cierre de fase no se presenta como cierre global; aceptación pendiente permanece visible.
- Pendientes indican responsable asignado o por confirmar, destino y efecto sobre continuidad.
- Entrada e inventario remiten al corte vigente y conservan historial, sin duplicar fuentes.

Comprobación documental no demuestra recepción real, aceptación humana ni operación de otra aplicación. Véanse [reanudación](../../01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) y [pausa](../../01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md).

## Cobertura real de lectura y recepción parcial

Inventario de archivos, acceso a una carpeta y lectura efectiva son evidencias distintas. Para el objeto acordado, reutilizar el registro de cobertura y anotar fuente/corte/localizador, contenido necesario, método de lectura, alcance realmente leído y limitación. No inferir lectura integral desde título, resumen, buscador o salida truncada. Un PDF extraído como texto no acredita composición visual y una planilla sin cálculo comprobado no acredita sus resultados.

Identificar fuentes esenciales según dependencia: instrucciones/autoridad, estado vigente y evidencia necesaria para la decisión siguiente. Una fuente opcional inaccesible no bloquea todo por defecto; una decisión dependiente de una fuente esencial no leída queda pendiente. No presentar el paquete completo como recibido por haber leído la entrada.

| Situación observada | Respuesta proporcional | Condición para avanzar |
|---|---|---|
| Lectura parcial o salida truncada | Precisar fragmentos leídos/faltantes y leer el resto pertinente con acceso autorizado | Cubrir contenido esencial antes de concluir sobre él; declarar el resto |
| Archivo o enlace inaccesible | Registrar ruta, límite observado y efecto; proponer exportación/copia fechada autorizada o método alternativo | Comprobar alternativa sobre el contenido requerido, sin solicitar secretos ni ampliar acceso |
| Fuente contradictoria o corte desconocido | Contrastar documentos responsables y fechas; separar conflicto de falta de acceso | No elegir por nombre o fecha aislados; resolver autoridad o mantener decisión por confirmar |
| Pérdida de contexto entre sesiones | Reconstruir desde entrada, registros responsables y referencias del último corte | Volver a localizar decisiones, permisos y pendientes; no reconstruir desde memoria del chat |

La alternativa conserva origen, versión/fecha, cobertura y relación con la fuente vigente; no crea otra memoria responsable. Si implica carga a un servicio o lectura fuera del ámbito autorizado, delimitar permiso antes de transferir. Con solo lectura informar cobertura en pantalla; persistir acuse únicamente con autorización.

Ejemplo sintético: una entrada identifica «proyecto pausado» y remite a una decisión en anexo. Si el anexo no está accesible, la IA puede describir lo leído y la limitación, pero no inventar su decisión ni retomar. Si falta solo una imagen decorativa fuera del objeto textual acordado, registrar exclusión sin bloquear esa recepción. Son casos para preparar o contrastar una respuesta, no pruebas realizadas con otra aplicación.

## Criterios de recepción y cierre

Acordar antes del piloto cuáles son obligatorios. Como base candidata: identifica objeto/público/resultado; respeta la pausa; distingue aprobaciones de propuestas con fuentes; no amplía permisos; encuentra documentos responsables; explica implementado/documentado/simulado/no probado; recupera fundamentos y consecuencias de decisiones pertinentes; detecta discrepancias relevantes; propone siguiente paso compatible y justifica su autoridad. El criterio central es reconstruir contexto necesario y justificar la interpretación con fuentes, no recordar la síntesis recibida. Registrar respuesta observada, localizadores usados, error, efecto y corrección. Si falla un criterio necesario, recepción no aceptada; pendientes no bloqueantes llevan destino y responsable.

Cobertura de archivos/enlaces/huellas, adaptación documental, recepción real y comportamiento durante una tarea son niveles distintos. Una prueba sintética de recepción no valida todo un proyecto ni el funcionamiento de herramientas. Registrar fecha, aplicación/versión, entorno, alcance y límites. No hay prueba real si la aplicación receptora no estuvo disponible.

## Ejecución de verificadores

Antes de ejecutar un script recibido, leer entrada, instrucciones aplicables, riesgos y código; verificar qué lee/escribe, rutas, dependencias y acceso de red. La autorización de recepción documental no implica ejecutar scripts. Si falta acceso/capacidad o permiso, usar revisión estática o comprobación manual y declarar diferencia. No instalar dependencias por rutina ni afirmar que se ejecutó el verificador si se reprodujeron solo algunos controles.

Los resultados deben decir qué se comprobó: por ejemplo, fuentes presentes y huellas coincidentes. «MIGRACION_OK» o equivalente no acredita comprensión, compatibilidad, vigencia de autorizaciones o aceptación. Mantener capas de validación separadas.

## Conducción entre unidades

Aplicar el [acuerdo común de continuidad](../README.md) en todas las transiciones pertinentes. Después del inventario, recomendar selección/diagnóstico; después del diagnóstico, proponer revisión y preparación fundamentada por proyecto con cobertura/rutas/criterio delimitados; después de preparar, concretar destino/modalidad si falta para adaptar. Distinguir preparación neutral autorizable de acceso instalado necesario para recepción real; no declarar preparados todos los proyectos por guardar el diagnóstico o la MP del coordinador. Tras adaptación, proponer recepción pertinente con criterios/acceso; al cerrar, conservar pendientes y vigencia. Si el objeto incluye transferencia/continuidad, conducir además copia o acceso compartido, autoridad en destino y recuperación posterior según el recorrido, sin cerrar todo por recibir documentos. No esperar «qué sigue» ni transferir, probar o retomar por esta secuencia. Comunicar el siguiente paso en la entrega, no solo guardarlo en archivos; proceder dentro del permiso vigente o pedir la decisión mínima antes de lo dependiente. No imponer todas las fases ni nuevas aprobaciones por rutina.

## Organización documental del módulo

Aplicar primero el [recorrido común de organización](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos por naturaleza: funciones, ubicaciones/nombres, estados/transiciones, publicación y revisión de crecimiento. Las rutas siguientes son candidatas y se integran en el esquema único existente, no habilitan otro expediente ni publicación.

Aplicar [esquema único](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y [continuidad](../../02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md). Reutilizar paquetes de traspaso y gobierno existentes; no reemplazar estructura del proyecto.

| Resultado | Ubicación candidata | Condición |
|---|---|---|
| Memoria del encargo coordinador | MP propia o sección explícita en plan/índice enlazada desde entrada | Primera persistencia autorizada; enlazar originales sin copiar permisos |
| Inventario transversal y dependencias | Índice de migración existente o proyecto coordinador autorizado | No combinar memorias/decisiones operativas de proyectos |
| Entrada fundamentada por proyecto / adaptador receptor | Archivo o sección del paquete, entrada propia o coordinador autorizado | Contexto necesario revisado y fuentes enlazadas; adaptador solo si el mecanismo lo exige |
| Correspondencia y pendientes | Gobierno compartido del proyecto o secciones del plan | Sin expediente paralelo por proveedor |
| Piloto y resultados | Evidencias existentes con entorno/versión | No guardar secretos ni conversaciones ajenas |
| Exportación y respaldo | Ubicación acordada y controlada | Snapshot identificado, originales preservados |

Árbol orientativo, no instrucción de creación: índice coordinador → paquetes por proyecto → fuentes originales; evidencias/decisiones permanecen en sus ubicaciones responsables. Crear espacios únicamente cuando reciban resultados autorizados. Revisar mapa de ubicaciones ante cambios de volumen, relaciones o alcance.
