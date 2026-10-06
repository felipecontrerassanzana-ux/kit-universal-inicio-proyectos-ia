# Representaciones, flujos y modelos

## Diagramas que responden preguntas distintas

| Representación | Pregunta | Convención |
|---|---|---|
| Jerarquía | ¿Qué pertenece a dónde? | Líneas de pertenencia; no representan clics |
| Navegación | ¿Desde dónde se accede y se vuelve? | Flechas dirigidas y accesos rotulados |
| Flujo por tarea | ¿Cómo alcanza una persona su objetivo? | Inicio/fin, acciones, decisiones y alternativas |
| Modelo conceptual | ¿Qué entidades se relacionan? | Entidades, relaciones y cardinalidad justificada |
| Bloques de página | ¿Qué se muestra y en qué orden? | Regiones y prioridades, sin suponer estilo final |

Rotular fecha, versión, estado, alcance, leyenda y origen. Mermaid es una opción portable, no un estándar universal obligatorio. Si no puede renderizarse, declarar el límite y proponer otra representación compatible o una alternativa textual/tabular; acordar su aceptación cuando cambie el entregable previsto. No llamar BPMN a un diagrama que no sigue esa notación.


## Crecimiento por niveles

Un mapa global debe mostrar estructura principal y enlazar mapas de detalle. Separar áreas extensas y mantener identificadores comunes. No dibujar todas las páginas, bloques, acciones y datos en un mismo lienzo. Registrar conexiones entre mapas para evitar secciones aisladas.

Ejemplos neutros según objeto:
- Documento: propósito → capítulos → argumentos y evidencias → anexos.
- Proceso: recepción → comprobación → decisión → ejecución o devolución → cierre.
- Sistema: interfaz → operaciones → almacenamiento, con dependencias y fallos rotulados.
- Interfaz: acceso principal → sección → detalle, conservando entradas directas y retornos.

Una jerarquía expresa pertenencia; las flechas de un proceso expresan secuencia. No mezclar ambos significados. Dividir cada ejemplo en mapas de detalle cuando el volumen lo requiera.


## Modelo conceptual de funcionalidades

Antes de programar una consulta definir unidad de seguimiento, fuentes, estados, actores, datos visibles e internos, permisos, actualización, errores y soporte. No tratar un identificador personal como autenticación por defecto. El flujo público y el proceso interno son diagramas separados relacionados.

Antes de formular un catálogo definir entidad, atributos, relaciones y autor editorial. Una ficha única puede mostrarse en varias vistas sin duplicarse. Las decisiones técnicas de almacenamiento son posteriores a esta definición.


## Control

Comprobar elementos sin relación, etiquetas coherentes y entidades compartidas. En procesos revisar responsables, condiciones y salidas; en documentos, relación entre argumentos y evidencias; en interfaces, retornos, entradas directas y rutas alternativas. Registrar qué está aprobado y qué permanece reserva. Un diagrama coherente todavía requiere contraste con responsables y usuarios.

## Representaciones según necesidad y alcance

Al definir un entregable o detectar mayor complejidad, evaluar si una representación visual facilitaría su comprensión o validación. Proponer el formato, su propósito y la factibilidad de producirlo y mostrarlo. Consultar al usuario cuando su incorporación amplíe el alcance; proceder si ya está autorizada. No exigir diagramas por defecto ni declarar una validación visual que no se haya realizado.

No activar esta evaluación como requisito de la etapa 0 ni producir gráficos ante una mera solicitud de opinión. Los módulos ofrecen criterios; el orquestador recomienda y el usuario valida ampliaciones. Una tabla puede bastar para una comparación simple; un árbol expresa jerarquía, sin sustituir recorridos operativos cuando estos sean el objeto acordado.

Cuando se acuerde una representación visible, revisar cobertura pertinente de alternativas, flechas, leyenda, legibilidad, recortes y concordancia con texto, requisitos y presupuesto si aplica. Separar secuencia de operaciones paralelas; representar dependencias, fallos y recuperación solo cuando correspondan. Conservar fuente editable. Código sin renderizar e imágenes decorativas no acreditan la entrega visual acordada. Si no es posible mostrarla, declarar el límite, proponer alternativa y acordar su aceptación; no certificar completitud visual. Los faltantes afectan únicamente los criterios acordados.
