# Investigación con muchas fuentes

Método provisional: salió de una sola prueba y espera una segunda, de otro tema, que lo confirme o lo corrija. Complementa a [Investigación con propósito](INVESTIGACION_CON_PROPOSITO.md), que dice qué preguntar y cuándo basta; este dice cómo llevar y comprobar una investigación con muchas búsquedas sin perder lo encontrado ni inventar citas. Es independiente del tema.

## Cuándo usarlo

Cuando la investigación tiene varios subtemas, muchas páginas o resultados que la persona va a usar para decidir algo. Para una consulta corta no hace falta: se responde en línea, con la fuente a la vista.

## Agentes: por defecto, no

- Leer varias páginas que caben en una respuesta se hace en línea, en paralelo, sin agentes. Cada agente arranca de cero y su informe vuelve a la conversación principal, así que el costo total sube.
- Los agentes solo se justifican con muchas búsquedas encadenadas o con fuentes que no caben juntas, y los autoriza la persona. Un comando de investigación profunda que lanza decenas de agentes es el caso más caro: usarlo solo si la persona lo pide.
- Lo que aportó valor en la prueba no fueron los agentes, sino los tres puntos siguientes: formato fijo, fuente en archivo y verificación por código.

## Formato fijo de cada afirmación

Cada afirmación va en su propia entrada, en un archivo del proyecto, con estos campos:

- **Pregunta** a la que responde.
- **Afirmación:** una sola idea, en una frase.
- **Fuente:** dirección o archivo exacto.
- **Cita textual:** la frase tal como aparece, entre comillas y sin parafrasear, con su ubicación (sección, tabla o fila) cuando haga falta.
- **Fecha de consulta.**
- **Confianza:** alta (fuente oficial o primaria), media (medio técnico o tienda), baja (foro u opinión).

Una cita no se completa de memoria ni a partir de un resumen: si la frase no se leyó en el texto de la fuente, la entrada no existe y el dato va a «no confirmado». Si una tabla pierde sus rótulos al extraerse, la asignación de columna se declara como inferida.

## La fuente se descarga a un archivo

Cada página que sustenta una entrada se guarda como archivo de texto en una carpeta de fuentes del proyecto, con su dirección y su fecha. Así la cita se puede comprobar después, otra sesión puede releerla y la investigación sobrevive a un cierre de conversación. Las lecturas públicas siguen las reglas de «Consultas públicas de solo lectura» de [Investigación con propósito](INVESTIGACION_CON_PROPOSITO.md): volumen bajo, `robots.txt` respetado y, ante un bloqueo, parar y registrarlo.

## Verificación por código

Antes de usar el resultado, un programa, no la IA que lo escribió (el kit trae [`verificar_citas.py`](../../04_Recursos_Reutilizables/Codigo/Verificacion_de_citas/README.md), que lee las entradas en JSON y los archivos de las fuentes, sin red), comprueba para cada entrada dos cosas sobre el archivo de la fuente: que existe y que cada frase entre comillas de la cita aparece en él, normalizando espacios, mayúsculas, comillas y guiones. Cada entrada queda como verificada, con la frase ausente o con la fuente sin leer. Un resultado con frases ausentes se corrige o se pasa a «no confirmado»; no se entrega como evidencia. La verificación no dice que la fuente tenga razón ni que la cita esté bien interpretada: dice que el texto está donde se afirma. La interpretación sigue siendo de quien investiga y de la persona que decide.

## Si el sitio bloquea la lectura

Un rechazo (403, un muro de acceso, un límite de peticiones) se registra como límite de cobertura, con la dirección y el subtema afectado. No se salta con otro cliente, otra identidad ni un espejo no oficial. Se busca otra fuente primaria o se deja el dato en «no confirmado», con su efecto en la decisión.

## Unificar y analizar desde los archivos

Con las entradas verificadas en archivos, la unificación y el análisis parten de ellos y no de lo que la conversación recuerde: una sesión nueva puede continuar leyendo el archivo de resultados. Cada recomendación material enlaza sus entradas, como pide «De la investigación a una propuesta verificable».

## Cierre

El resultado termina con una sección «Qué no se pudo confirmar», con cada punto y su efecto en la decisión, y una recomendación separada de las entradas, que dice qué sostienen las entradas verificadas y qué no. Se informa cuántas entradas se verificaron, cuántas no y por qué.
