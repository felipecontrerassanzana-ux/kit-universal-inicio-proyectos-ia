# Índices de carpeta

Recurso opcional para proyectos con mucha documentación. Una carpeta con muchos archivos puede tener un `INDICE.md` que diga de qué trata cada uno, para no abrirlos de a uno. Ese índice lo redacta la IA o la persona; lo que no se puede dejar a la memoria de nadie es que siga diciendo la verdad cuando la carpeta cambia. `indices.py` lo contrasta por código y dice solo las diferencias.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux. No usa la red. Solo `sellar` escribe en el proyecto, y solo el archivo de huellas junto al índice; `mapa --guardar` escribe el corte donde se le indique.

## Dónde actúa sin pedirlo

- **Retoma:** `sesion.py retomar` busca los `INDICE.md` del proyecto. Si no hay o están en orden, no dice nada; si alguno no coincide, da un bloque «Índices de carpeta» con el resumen y unas pocas líneas.
- **Cierre:** `sesion.py cierre` lo comprueba también y, si hay diferencias, las da como `aviso:`. No hace incompleto el cierre: la herramienta es nueva y una carpeta de evidencias puede crecer más rápido que su índice.

Un proyecto sin `INDICE.md` no nota nada.

## Cómo se escribe un índice que el código pueda comprobar

El índice se escribe para leer: tablas por tema, una frase por archivo, lo que no se abrió dicho como tal. Para que además se pueda comprobar, cada archivo y cada subcarpeta tiene que estar **nombrado** de una de estas formas:

| Forma | Ejemplo | Cubre |
|---|---|---|
| Enlace | `[Mapa](MAPA.md)`, `[Borrador](<Informe 2026 (borrador).pdf>)` | Ese archivo; un enlace a algo dentro de una subcarpeta cubre la subcarpeta |
| Nombre entre comillas invertidas | `` `datos.json` ``, `` `fuente/` `` | Ese archivo o esa carpeta |
| Nombre suelto con extensión | `la captura c.png` | Ese archivo |
| Prefijo sin extensión | `` `PAUSA_D-026` `` | Lo que empieza por él seguido de `_`, `-`, `.` o un espacio: `PAUSA_D-026_2026-10-06/` |
| Patrón (fila agrupada) | `` `CONTROL_*.json` ``, `` `v0.16-*-1440.png` ``, `` `{vista}-{ancho}.png` ``, `MAPA_FAMILIA_1…5.png` | Todos los que encajan |

En un patrón, `*` es cualquier texto; `{nombre}` es un tramo sin punto ni guion bajo; `1…5` es un número del rango; un `…` suelto es cualquier texto. Lo que no se describe se deja fuera con un comentario en el índice: `<!-- indices: ignorar *.tmp borrador-* -->`.

Lo que no se puede comprobar, y por eso sale como `SIN_FILA`: abreviaturas que se apoyan en la fila anterior («`ADOPCION_D-027`, `D-034`, `D-036`»), varios nombres unidos con barras («Uso/Categorias/Productos.png») y descripciones sin nombre («las capturas de la v0.14»). Se reescriben con un patrón (`` `ADOPCION_D-*` ``) o con los nombres enteros.

Siempre se ignoran los nombres que empiezan con punto, `__pycache__`, `node_modules`, `venv`, `.venv`, `Thumbs.db`, `desktop.ini`, el propio índice y su archivo de huellas.

## Las cuatro diferencias

| Diferencia | Significa | Se corrige |
|---|---|---|
| `SIN_FILA` | Un archivo o subcarpeta de la carpeta del índice que el índice no nombra | Agregar la fila, un patrón o un `ignorar` |
| `HUERFANA` | Un enlace local del índice a algo que ya no existe | Quitar o corregir el enlace |
| `VENCIDA` | Un archivo cambió después de que se selló su descripción, o se nombra uno por uno sin sello | Releer el archivo, ajustar su fila y sellarlo |
| `CARPETA_VACIA` | Una carpeta vacía dentro de lo que cuelga de un índice (Git no las ve) | Borrarla o decir en el índice qué irá ahí |

## Órdenes

```text
python indices.py comprobar [RAIZ] [--breve] [--nombre INDICE.md] [--ignorar PATRON ...]
python indices.py sellar CARPETA [ARCHIVO ...] [--simular]
python indices.py mapa [RAIZ] [--guardar MAPA.json] [--comparar MAPA.json] [--umbral 40]
```

- **comprobar** recorre `RAIZ` (por omisión, la carpeta actual), compara cada índice con su carpeta y sale con 0 si no hay diferencias o no hay índices, 1 si hay diferencias y 2 si algo no se puede leer. `--breve` da una sola línea.
- **sellar** guarda en `INDICE.huellas.json`, junto al índice, la huella de cada archivo que el índice nombra uno por uno. Quiere decir «esta descripción vale para este contenido». Con `ARCHIVO` solo actualiza esos y conserva los demás. Lo nombrado por un patrón no se sella, porque su descripción es del grupo. Un índice sin huellas no tiene `VENCIDA`: el sello es opcional y se empieza a usar cuando conviene. Las huellas van aparte, y no en la tabla, para que el índice siga siendo fácil de leer.
- **mapa** arma el mapa total que nadie escribe a mano: por archivo, ruta, tipo, tamaño, título (el primer `#` de un Markdown o el `<title>` de un HTML), huella y enlaces de entrada y de salida. Muestra un resumen con sugerencias para reorganizar: carpetas de más de `--umbral` entradas sin índice, carpetas que mezclan tres o más tipos (documento, imagen, datos, código) y documentos Markdown que ningún otro enlaza. Son sugerencias, no fallos. `--guardar` escribe el mapa en JSON como corte; `--comparar` dice qué entró, qué salió, qué cambió y cuánto creció desde un corte anterior. Sirve al reorganizar la documentación, no en cada sesión.

## Medido

Sobre la carpeta `docs/` de un proyecto real con 12 índices escritos a mano, 802 archivos y 108 MB: `comprobar` en unos 0,5 s y `mapa` con huellas en 1,5 s; en un proyecto sin índices, unos 0,3 s. Encontró archivos y grupos de capturas que el índice no nombraba, una carpeta vacía y filas abreviadas que un programa no puede resolver.

## Lo que no hace

Dice si el índice nombra lo que hay, no si lo describe bien: eso lo sigue juzgando quien lo lee. Una fila sellada que nadie releyó antes de sellar sigue siendo una fila sin revisar. Tampoco mira las subcarpetas por dentro: cada una se cubre con su propio índice o con una fila en el de arriba.
