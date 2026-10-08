# Arquitectura y navegación web

## Partir de necesidades

Identificar usuarios, tareas, contenidos, entidades y restricciones antes de repartir páginas. Un nombre como «portal» no determina arquitectura técnica. Resolver qué debe poder hacer o encontrar cada persona y qué contenido se mantiene en una única fuente.

Crear un inventario maestro con identificador, tipo, pertenencia, entradas, destino, estado y documento responsable. Distinguir página, bloque dentro de página, registro de contenido, vista filtrada, acción y reserva pendiente. Un menú no exige una página adicional para cada agrupador.


## Justificar decisiones de estructura

Por decisión material de agrupación, etiqueta, ubicación o recorrido, enlazar desde el inventario/registro existente: necesidad o pregunta → evidencia localizada y límites → interpretación → alternativa/propuesta → criterio de comprobación pendiente. Distinguir necesidad declarada por el responsable, observación de referente e hipótesis de uso; no presentar las tres como comportamiento comprobado de usuarios propios.

Un menú observado en varios referentes puede aportar una alternativa, pero no demuestra que sea comprensible para el público del proyecto. Conservar diferencias de oferta, operación y contenido al trasladar un patrón. Proponer varias opciones solo cuando la diferencia afecte una tarea o decisión; no generar variantes por cuota.

Registrar qué se validará: pertenencia de contenidos, comprensión de etiqueta, ubicación, acceso o retorno. Seleccionar representación proporcional; una tabla puede bastar para inventario, mientras un recorrido autorizado puede ayudar a comprobar interacción. No afirmar que una jerarquía extensa debe exponerse completa: separar estructura prevista y navegación visible mediante criterios del proyecto.

Ejemplo sintético: un referente agrupa contenidos como «Recursos». Para una tarea propia de encontrar una guía, esa etiqueta es una candidata; contrastar alcance y vocabulario, proponer un destino identificado y comprobar si el público encuentra lo necesario. Observar el referente no valida la etiqueta ni autoriza publicar su contenido.

## Arquitecturas y nombres

Evaluar navegación por áreas, tareas, públicos o combinaciones. La separación por públicos puede ayudar, pero no sustituye automáticamente la estructura de servicios. Expandir siglas en entradas cuando el público no tenga por qué conocerlas. Probar nombres ambiguos antes de fijarlos.

Un área puede tener navegación local extensa dentro de un único sitio; no implica subdominio, instalación independiente o aislamiento de datos. Elegir solución técnica después de establecer necesidades reales de gestión, permisos y operación.

## Representaciones para validar la arquitectura

Al formular el entregable, el orquestador propone mapa del sitio para jerarquías y recorridos por tareas para accesos, destinos y retornos, según las necesidades y el alcance acordado. Un inventario pequeño puede bastar durante el levantamiento; no producir mapas por una consulta de opinión. Para validar distribución de bloques e interacción, proponer una maqueta o prototipo auxiliar si aporta valor y está autorizado; esto no habilita diseño final, programación productiva ni publicación. Aplicar [diagramas y modelos](../../02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md), declarar factibilidad y verificar únicamente las representaciones acordadas.


## Modelo funcional de la plataforma elegida

Si existe una plataforma acordada, contrastar el inventario con sus objetos y capacidades mediante documentación oficial vigente: página, entidad de contenido, categoría, atributo, filtro, enlace de menú y acción son objetos diferentes. Una ficha de producto es un destino de detalle, no necesariamente una entrada del menú.

Separar estructura prevista, objeto creado en la plataforma, exposición pública y disponibilidad. En tiendas, la existencia de productos asociados, su publicación y su stock son condiciones distintas. Una categoría prevista no está creada por figurar en un mapa; ocultarla en un listado no demuestra que desaparezca de un menú manual.

Registrar por objeto: identificador, tipo, relaciones, condición de exposición, mecanismo nativo o extensión propuesta, fuente/versión, estado y prueba pendiente. Definir qué ocurre con agrupadores sin destinos utilizables, búsquedas sin resultados y accesos directos. No elegir extensiones ni configurar servicios por documentar una capacidad.

Relacionar mapa, inventario y prototipo con identificadores comunes; la prueba local de navegación no acredita funcionamiento del motor real. Arquitectura futura y navegación visible pueden diferir, con reglas explícitas y decisiones comerciales pendientes.

## Recorridos, estados y siguiente paso

Para cada tarea prioritaria acordada, identificar entrada normal o directa, contexto necesario, destino, fin observable y retorno/siguiente paso. Revisar estados relevantes: resultado vacío, contenido no disponible, agrupador sin destino utilizable, enlace fallido o acción no operativa. En cada uno definir mensaje y alternativa compatible; no prometer una operación que el prototipo no realiza.

Relacionar casos con objetos del inventario y alcance/versiones del prototipo. Una arquitectura propuesta no necesita implementar todos los estados futuros: declarar cuáles se representan, cuáles se comprobaron y cuáles quedan pendientes. Si una capacidad depende de plataforma o extensión, contrastarla y probarla cuando corresponda al permiso; no atribuirla a un dibujo o enlace local.
