# Prototipos HTML y validación

## Cuándo utilizar HTML

Usarlo cuando recorrer la propuesta ayude más que verla estática: navegación local, cambios de contexto, accesos, bloques y retornos. No exigir HTML para todo; árboles, papel, diagramas o herramientas de prototipado pueden bastar.

HTML autónomo suele facilitar apertura y entrega. Python puede generar archivos o ayudar al análisis, pero no es necesario para representar una navegación básica. No añadir un servidor o framework sin una necesidad concreta. Elegir según capacidad de la IA y entorno del responsable.

## Fidelidad progresiva

1. Árbol y flujos: validar pertenencia y tarea.
2. Bloques en escala de grises: evaluar orden, proporción y jerarquía.
3. Navegación interactiva: comprobar accesos, contexto y retornos.
4. Textos rescatados como borradores: evaluar densidad y comprensión.
5. Recursos y estilo orientativos, si están autorizados: evaluar con límites explícitos.

Cada incremento debe responder una pregunta. «Sin diseño final» no significa que todos los bloques carezcan de tamaño, contenido o prioridad. Los textos pueden ser necesarios para evaluar estructura, siempre identificados como borradores.

## Contrato del prototipo

Registrar versión, propósito, destinos, alcance, pendientes y qué no funciona. Mantener separado del producto. No enviar formularios, captar datos ni conectar servicios por mostrar un botón. Acciones no operativas deben identificarse sin fingir éxito.

Usar identificadores coherentes con mapas y fichas. Preservar enlaces internos, menú global/local, retorno a Inicio y al área, estado de navegación y entradas directas. Etiquetar placeholders y evitar cifras o casos inventados. Mostrar aviso del prototipo fuera de la composición evaluada cuando pueda interferir con posiciones de página.

## Controles técnicos proporcionales

Revisar archivos y recursos locales, IDs duplicados, enlaces rotos, rutas, consistencia de destinos y sintaxis de scripts si existen. Anotar fecha, herramienta y resultado. No prometer compatibilidad por pasar un control estático.

Si puede abrirse, recorrer tareas y verificar foco, teclado, tamaños de pantalla, legibilidad y movimiento. Si no puede abrirse, declarar esa limitación y entregar instrucciones de revisión. Nunca afirmar QA visual a partir del código.

## Trampas conocidas del navegador

Errores que hacen pasar por verificado lo que no lo está, observados en un caso real con Chrome sin interfaz sobre una maqueta HTML local. El mantenimiento del kit no los reprodujo:

- **Anchos de teléfono.** Chrome sin interfaz ignora anchos de ventana menores de unos 500 píxeles: maqueta la página más ancha y la captura sale recortada, lo que parece un desborde y no lo es. Para ver un ancho de teléfono, cargar la maqueta dentro de un `<iframe>` de ese ancho en una página envoltorio y medir su ancho de contenido.
- **Texto que incluye el código.** `document.body.textContent` incluye el código fuente de los `<script>`, así que una búsqueda de texto sobre él encuentra cadenas que no se ven. Medir el contenido visible con `innerText` del contenedor que se muestra.
- **Navegador que no arranca.** Si el navegador visual falla antes de abrir la página, no hubo inspección visual: declararlo y no deducir la composición del texto extraído.
- **Datos que no coinciden entre listado y ficha.** En un sitio observado, un dato distinto entre la categoría y la ficha puede venir de una variante o de una copia guardada; verificarlo en la ficha antes de registrarlo como contradicción.

## Comprobar tareas y recuperación ante errores

Antes del recorrido, acordar tarea, condición inicial, criterio observable y nivel de comprobación: revisión del modelo, navegación simulada o funcionamiento real. Seleccionar casos que reduzcan incertidumbre, no todas las pantallas por defecto. Para la tarea prioritaria incluir acceso habitual y, si importa, entrada directa, alternativa/error y retorno o siguiente paso.

Registrar esperado frente a observado, versión, método, entorno y evidencia localizada. La severidad depende del efecto sobre una tarea y criterio acordados: bloqueo sin alternativa, desvío recuperable o dificultad menor son descripciones, no puntuaciones universales. Un enlace válido no demuestra comprensión de la etiqueta. Corregir dentro del alcance y repetir lo afectado; cambios generales de menú pueden requerir otros recorridos dependientes.

Ejemplo sintético: una búsqueda local no encuentra contenido. Comprobar que declara el estado y ofrece una salida coherente hacia contenido disponible, si ese comportamiento se acordó. Si la maqueta solo dibuja el mensaje, registrar representación, no búsqueda del motor probada. No enviar formularios ni conectar servicios para demostrar la tarea.

## Accesibilidad inicial y alcance de evaluación

Como referencia primaria, [W3C/WAI Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/) propone revisión inicial de títulos, alternativas textuales, encabezados, contraste, ampliación, teclado/foco, formularios y contenido multimedia y en movimiento. Consulta: 2026-10-08, introducción, alcance y lista de controles; la página enlaza una actualización en borrador. No adoptar instrucciones de herramientas antiguas como requisitos. Esta primera revisión puede pasar por alto barreras y no acredita conformidad completa.

Adaptar al artefacto y tareas acordados:

| Aspecto pertinente | Comprobación candidata | Límite a registrar |
|---|---|---|
| Orientación y contenido | Títulos, encabezados y alternativas textuales pertinentes | Código leído no acredita experiencia con tecnologías de apoyo |
| Interacción | Acceso por teclado, foco y salida de controles | Requiere recorrido observado, no inferido de atributos |
| Presentación | Legibilidad, contraste y ampliación | Declarar método y condiciones; una captura no cubre todos los estados |
| Formularios, errores o movimiento | Etiquetas, información de error y control pertinente | No exige enviar datos ni ejecutar servicios |

Registrar no aplicable con fundamento y no comprobado por falta de acceso/capacidad. Herramientas automáticas, revisión manual y pruebas con personas tienen coberturas distintas; combinarlas según necesidad. Si el encargo exige evaluación formal de conformidad, acordar estándar/versión, alcance, método y evidencia con apoyo de [WAI Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/) (consulta 2026-10-08, alcance de evaluación). No atribuir cumplimiento legal ni certificación a estos controles.

## Pruebas con personas

Definir escenarios realistas y neutrales sin revelar el menú esperado. Pedir encontrar información o un canal, observar primer destino, desvíos, comprensión y finalización. Registrar contexto, participantes, dispositivo, criterio y observaciones necesarias, evitando datos personales innecesarios.

«Llegó al contacto» no prueba solicitud enviada, atendida o conversión. No fijar un número universal de clics, segundos o participantes sin propósito. Comparar alternativas con condiciones semejantes cuando sea útil.

Cada hallazgo debe vincular tarea, evidencia, severidad, cambio propuesto y nueva validación. Un prototipo mejora claridad del debate; no demuestra por sí mismo eficacia comercial, accesibilidad completa o viabilidad de hosting.

## Entrega

Guardar versión vigente con README, instrucciones de apertura, dependencias, tabla de cobertura y límites. Preservar cortes importantes cuando corresponda, sin mantener varias versiones activas ambiguas. La aprobación del prototipo debe indicar qué se acepta: estructura, etiquetas, flujo o apariencia; no todo a la vez por defecto.
