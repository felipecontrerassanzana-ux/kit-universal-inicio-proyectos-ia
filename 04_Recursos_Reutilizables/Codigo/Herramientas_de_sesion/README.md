# Herramientas de sesión

Recurso opcional. Hace en código lo mecánico del cierre de una sesión y del mantenimiento de los registros, para que la IA no gaste tokens en ello y no se equivoque. Tiene `sesion.py` (con las órdenes `bitacora`, `ubicacion`, `retomar` y `cierre`) y `dividir_registro.py`; el [roadmap](../../../Mantenimiento/ROADMAP_KIT.md) (RK-68) anota las que siguen. El comando `/kit-cierre` la usa en su paso de bitácora.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## `bitacora`

Agrega una línea a `BITACORA_SESIONES.md` con la fecha y la hora de cierre. **Las toma del reloj del equipo y no admite otras**: en una sesión real la IA escribió una hora inventada, y esta orden existe para que eso no pase.

```text
python sesion.py bitacora "Lo que se hizo en la sesión, en una frase." [--proyecto RUTA] [--simular]
```

- Sin `--proyecto`, trabaja sobre la carpeta actual.
- Si el proyecto ya tiene un `BITACORA_SESIONES.md`, usa el más cercano a la raíz. Si no, lo crea junto a `MEMORIA_PERSISTENTE.md` o, si tampoco existe, en la raíz.
- La línea queda como `| 2026-11-03 | 18:07 | frase |`. El texto se reduce a una sola línea y las barras verticales se escapan para no romper la tabla.
- Conserva los saltos de línea del archivo (LF o CRLF) y no cambia nada más que esa línea nueva al final.
- `--simular` muestra la línea sin escribirla.
- Si el archivo existe y no termina en una tabla, no lo toca y sale con código 2. También sale con 2 si el texto está vacío o la carpeta no existe.

Un proyecto que registra sus sesiones en otro documento, con otra forma, sigue usándolo: esta orden solo escribe `BITACORA_SESIONES.md`.

## `ubicacion`, `retomar` y `cierre`

Lo mecánico de abrir y cerrar una sesión. Las tres leen el proyecto y no escriben nada en él.

```text
python sesion.py ubicacion [--proyecto RUTA] [--registrar]
python sesion.py retomar   [--proyecto RUTA]
python sesion.py cierre    [--proyecto RUTA]
```

**`ubicacion`** dice si el proyecto cambió de carpeta desde la última vez que este equipo lo vio. Su identidad es la huella de su primer commit de Git, que no cambia al mover ni al clonar la carpeta; el equipo guarda, por identidad, las carpetas donde lo vio, en `~/.kit-universal/proyectos.json` (el mismo lugar de `ruta.txt`). La ruta **no se guarda dentro del proyecto**: viajaría con él por GitHub y avisaría de un movimiento falso en cada equipo. Primera línea de la salida:

- `UBICACION: NUEVA`: el equipo no lo había visto; con `--registrar` queda guardado.
- `UBICACION: IGUAL`: está donde se registró.
- `UBICACION: MOVIDA`: la carpeta registrada ya no existe y el proyecto está en otra. Dice la anterior (`antes:`) y propone la orden de [`mover_proyecto.py`](../Mover_proyecto/README.md) para simular la corrección de las rutas absolutas. El registro no cambia hasta que se ejecuta `ubicacion --registrar`, después de resolverlo.
- `UBICACION: COPIA`: hay otra carpeta con el mismo proyecto que sigue existiendo; no es un movimiento.
- `UBICACION: SIN_IDENTIDAD`: sin Git o sin commits no hay cómo seguirlo (el kit pide Git).

Un registro ilegible no se sobrescribe. Con `--registro ARCHIVO` se usa otro archivo.

**`retomar`** entrega, en una sola salida de unos pocos KB, lo que `/kit-retomar` leía con varias consultas: la ubicación, la línea de estado de `AGENTS.md`, si el proyecto está pausado o tiene el bloqueo de escritura, el estado vigente de la memoria tal como está escrito, Git (rama, cambios sin guardar, commits por subir y por traer sin `git fetch`, últimos commits), el tamaño de los documentos con la advertencia de los que se leen por secciones y de los registros que no se leen enteros, y las últimas líneas de la bitácora. Marca como heurística la posible discrepancia entre la línea de estado y la memoria.

**`cierre`** verifica el cierre de la sesión: que el estado vigente de la memoria lleve la fecha de hoy y quepa en unos 4 KB, que la bitácora tenga la línea de hoy, que Git no tenga cambios sin guardar y que no queden commits sin subir. Primera línea: `CIERRE: COMPLETO` o `CIERRE: INCOMPLETO`, seguida de lo que está y lo que falta. Sale con 1 si falta algo.

Ninguna de las tres comprende el contenido: la IA lee el resultado y decide.

## `dividir_registro.py`

La regla 8 de [`AHORRO_DE_CONTEXTO.md`](../../Adaptadores/AHORRO_DE_CONTEXTO.md) hecha en código: un registro histórico que pasó de unos 60 KB queda como **índice** y su texto pasa a **tramos** de unos 40 KB, sin cambiar el texto de ninguna entrada.

```text
python dividir_registro.py ARCHIVO.md --orden reciente-primero [--carpeta NOMBRE] [--simular] [--ajustar-enlaces]
```

- `--orden` es obligatorio (`reciente-primero` o `antiguo-primero`): dice qué entrada va primero en el archivo y, con eso, cuál es el tramo más reciente, que se nombra por su primera entrada y `_y_siguientes`. Los demás se nombran por su primera y su última entrada.
- Cada encabezado de nivel 2 (`## `, cambiable con `--nivel`) abre una entrada. El texto anterior a la primera queda en el índice, que suma un apartado «Cómo se usa» y una lista de títulos por tramo con su enlace. Quien lo use puede editar ese apartado después.
- Las entradas quedan separadas por una línea en blanco. Los enlaces relativos que llevan suman un `../` por cada nivel de la carpeta, y los enlaces con ancla a otra entrada pasan a su tramo. Es lo único que cambia, y lo que se hace se dice.
- **Antes de reemplazar el original, vuelve a leer del disco cada tramo** y comprueba que cada entrada está, una sola vez y completa, con el texto esperado. Si algo no coincide, borra lo que creó y deja el original intacto.
- Se niega a dividir un archivo de menos de 60 KB, uno con cambios sin guardar en Git, uno con BOM, una carpeta de destino con contenido o entradas con identificadores repetidos que darían el mismo nombre de tramo; `--forzar` salta los dos primeros.
- Informa los enlaces con ancla de otros documentos que apuntaban a una entrada. Con `--ajustar-enlaces` los reescribe; `--excluir DOCUMENTO` deja uno fuera, por ejemplo un corte congelado con su manifiesto de huellas, que no se toca. Sin la opción, solo informa.
- `--simular` muestra el resultado sin escribir nada.

Límites: reconoce enlaces en línea (`[texto](ruta)`), no los de referencia ni HTML; el identificador de cada entrada sale de un código como `MK-123` o una fecha `2026-11-03` en su título, y si no lo hay usa su número de orden; la comprobación de lectura asegura que lo escrito es lo esperado, no que el índice esté bien redactado.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

`test_estado_proyecto.py` tiene veintidós casos sobre carpetas y repositorios temporales (los tres estados de ubicación y su registro, la identidad que sobrevive a nuevos commits, la raíz desde una subcarpeta, el registro dañado, que la ruta no se escribe en el proyecto, la lectura para retomar con pausa, discrepancias, commits por subir y documentos grandes, que no escribe nada, y los cierres completos e incompletos). `test_sesion.py` tiene doce casos sobre carpetas temporales: creación junto a la memoria y en la raíz, elección de la bitácora más cercana, agregar sin tocar lo anterior, saltos de línea CRLF, archivo sin salto final, texto en una línea con barras escapadas, texto vacío, archivo que no es una tabla, `--simular`, que la orden toma la hora del reloj y rechaza `--hora`, y carpeta inexistente. `test_dividir_registro.py` tiene diecinueve: nombres de tramo en los dos órdenes, entradas íntegras y una sola vez, índice con una línea por entrada, enlaces relativos y de ancla, bloques de código, saltos de línea CRLF, verificación fallida que deja el original intacto y borra lo creado, un tramo alterado que la verificación detecta, encabezados repetidos, límites de tamaño, carpeta, BOM e identificadores repetidos, `--simular` y enlaces entrantes (informar, ajustar y excluir).

El 2026-11-03 se ejecutó la orden instalada en `/kit-cierre` desde bash, Windows PowerShell 5.1 y PowerShell 7 (en simulación sobre el propio kit). No se ha probado en un cierre real de un proyecto.

El 2026-11-03 se dividió, en una carpeta temporal, la historia de la memoria del propio kit tal como estaba antes de dividirla a mano (68 KB, 72 entradas): quedó en dos tramos de unos 37 y 28 KB y un índice de 4 KB, y una comprobación independiente (otro código, sin reutilizar el de la herramienta) halló las 72 entradas idénticas en los tramos. No se ha usado en un proyecto real.

El 2026-11-03 se ejecutó, sobre una copia temporal de un proyecto real con Git, el flujo completo: se registró su ubicación, se movió la carpeta, `ubicacion` dijo `MOVIDA` con la carpeta anterior, se ejecutó la orden de `mover_proyecto.py` que esa salida sugiere, se registró y quedó `IGUAL`; el proyecto original no varió. Con un proyecto real sin Git la salida fue `SIN_IDENTIDAD`, como debe. `retomar` se ejecutó con la orden tal como queda en el comando instalado sobre el propio kit y sobre un proyecto real. No se ha usado en una sesión real con `/kit-retomar` y `/kit-cierre`.
