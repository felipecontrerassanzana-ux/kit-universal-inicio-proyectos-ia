# Representaciones, flujos y modelos

## Diagramas que responden preguntas distintas

| Representación | Pregunta | Convención |
|---|---|---|
| Jerarquía | ¿Qué pertenece a dónde? | Líneas de pertenencia; no representan clics |
| Navegación | ¿Desde dónde se accede y se vuelve? | Flechas dirigidas y accesos rotulados |
| Flujo por tarea | ¿Cómo alcanza una persona su objetivo? | Inicio/fin, acciones, decisiones y alternativas |
| Modelo conceptual | ¿Qué entidades se relacionan? | Entidades, relaciones y cardinalidad justificada |
| Bloques de página | ¿Qué se muestra y en qué orden? | Regiones y prioridades, sin suponer estilo final |

Rotular fecha, versión, estado, alcance, leyenda y origen. Mermaid es una opción portable, no un estándar universal obligatorio. Si no puede renderizarse, adjuntar tabla de nodos/enlaces o recorrido textual equivalente. No llamar BPMN a un diagrama que no sigue esa notación.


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
