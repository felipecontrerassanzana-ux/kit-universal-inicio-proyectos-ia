# Borrador: mover archivos dentro de un proyecto sin romper enlaces (RK-171 y RK-172)

> **Estado: aplicado** el 2026-11-09 en MK-244 (versión 3.23.0) · origen: RK-171 y RK-172, caso C-57 · lo confirmado pasó a `04_Recursos_Reutilizables/Codigo/Mover_proyecto/` (herramienta y README), al bloque de reglas del componente 05, a la plantilla 11 y a `AGENTS.md` del kit. Se lee como historia.
>
> Respuestas a las cuatro preguntas: Felipe pidió «haz el 1» y se tomaron las propuestas de este borrador. La precisión va como está en el punto 6; el umbral queda abierto hasta el primer reorden real; `/kit-reorganizar` espera a ese reorden (RK-173), y la tabla sugerida es `docs/MOVIMIENTOS.md`.
>
> Lo que cambió respecto del diseño, al construirlo y probarlo: los enlaces rotos nuevos se prevén sobre un disco virtual antes de escribir, y `aplicar` se niega sin tocar nada (el diseño deshacía con `git restore`, que no devuelve lo no registrado); se corrigen también las citas por ruta desde la raíz, solo en documentos y fuera del destino de un enlace; una cita por nombre no se reescribe en carpetas históricas, donde cambiaría una palabra del registro; `comprobar` no guarda una base (la garantía de cero rotos nuevos la da `aplicar`) y lleva `--sueltas`; y al terminar recomienda dos commits, porque en uno solo Git puede perder el rastro de un archivo con muchos enlaces cambiados (caso C-58).

Diseño del 2026-11-09, sesión bb, con el modelo más capaz. No hay código todavía. Lo que dice «decidido» es propuesta del mantenimiento dentro de DK-015; lo que dice «pregunta» espera a Felipe.

## El problema, en una línea

Reordenar la documentación de un proyecto que crece se repetirá muchas veces. Hoy cada reorden deja enlaces rotos (11 en el reorden D-073 de Web Tu Punto de Inicio), porque la regla «los registros históricos no se reescriben» se lee como «tampoco sus enlaces» y porque el kit no tiene una herramienta para mover archivos dentro de un proyecto. `enlaces_relativos.py` existe, pero lo usa la mudanza de carpetas enteras.

## Qué ya hay y se reutiliza

`Mover_proyecto/enlaces_relativos.py` hace lo difícil, con 16 pruebas:

- `referencias()` reconoce enlaces de Markdown (con y sin ángulos), `href` y `src`, y rutas sueltas `./` o `../` en textos.
- `reescribir(texto, antes, despues, pares, rutas_sueltas)` recalcula cada referencia relativa cuando se mueve el archivo que la contiene, lo que apunta o los dos. Conserva `%20`, el tipo de barra, el `./`, el ancla y la consulta, y no toca un destino que no existe ni antes ni después.
- `reubicar_pares()` acepta pares de archivos sueltos, no solo de carpetas. Lo verifiqué leyendo el código: compara por igualdad o por prefijo con separador.
- `rotas_por_la_mudanza()` y `existe_tras_la_mudanza()` prevén las roturas sin mover nada.

Se importa como biblioteca. No se copia ni se modifica, salvo un defecto que salga en las pruebas.

## Diseño

### 1. La tabla de movimientos, fuente única

Es un archivo Markdown versionado en el proyecto, que cada reorden amplía y nunca reescribe. Se pasa por argumento (`--tabla`), sin ruta fija; la sugerida es `docs/MOVIMIENTOS.md`.

```markdown
| Fecha | Antes | Después | Motivo |
|---|---|---|---|
| 2026-11-10 | `docs/01-investigacion/garantias-tiendas.md` | `docs/01-investigacion/mercado/garantias-tiendas.md` | Segmentar por tema |
```

- Las rutas son relativas a la raíz del proyecto, con `/`, entre comillas invertidas. Una fila mueve un archivo o una carpeta entera; una carpeta no puede ir a parar dentro de sí misma.
- **El estado de cada fila se deduce del disco, sin guardarlo aparte.** Está pendiente si existe «Antes» y no existe «Después», y hecha si es al revés. Es un conflicto si existen las dos y está perdida si no existe ninguna. Así, correrla dos veces no hace nada la segunda vez, y la tabla sirve también como historia de dónde estuvo cada archivo.
- Las cadenas (A → B y más tarde B → C) se resuelven en el orden de la tabla.

### 2. La herramienta: `mover_archivos.py`

Va en `Codigo/Mover_proyecto/`, junto a la biblioteca.

```text
python mover_archivos.py simular  RAIZ --tabla docs/MOVIMIENTOS.md     # no escribe nada (es lo que hace sin orden)
python mover_archivos.py aplicar  RAIZ --tabla docs/MOVIMIENTOS.md     # mueve y reescribe
python mover_archivos.py comprobar RAIZ [--estricto]                   # enlaces relativos rotos del proyecto
```

`aplicar` sigue este orden. Si una fase falla, no escribe nada:

1. **Estado.** Con Git, se niega si hay cambios sin guardar, salvo con `--forzar`, como `mover_proyecto.py`. Así la diferencia que deja es solo la del reorden y Git sirve para deshacerla. Las filas en conflicto o perdidas detienen todo y se muestran.
2. **Rotos de antes.** Recorre todos los textos y anota los enlaces relativos que ya estaban rotos, en «coordenadas antiguas»: el archivo y el destino, cada uno según dónde estaba.
3. **Plan en memoria.** Para cada archivo de texto del proyecto (con Git, `ls-files -co --exclude-standard`; sin Git, todos salvo `.git`, `node_modules` y entornos), calcula dónde queda y aplica `reescribir()` con los pares de las filas pendientes. **Incluye las carpetas históricas y los registros**: cambia el destino del enlace y ninguna otra palabra (RK-172). Después aplica las citas por nombre (punto 3).
4. **Mover**, con `git mv` si el archivo está en Git y con un movimiento normal si no.
5. **Escribir** cada texto cambiado en su ubicación nueva, conservando la codificación UTF-8, el BOM y los saltos de línea de cada archivo.
6. **Rotos de después.** Vuelve a recorrer y compara en coordenadas antiguas. Un roto que no estaba antes es **nuevo** y sale con código 1: se deshace con `git restore --staged --worktree .` del lote, que la salida muestra. Los que ya estaban rotos se listan aparte y no bloquean.

`simular` hace las fases 1 a 3 y prevé la 6 con `existe_tras_la_mudanza()`. Muestra las filas pendientes, los archivos que cambiarían, cada enlace viejo → nuevo, las citas por nombre (automáticas y para revisar) y los nuevos rotos previstos.

`comprobar` es la condición para cerrar un reorden. Da los rotos actuales y sale con 0 si no hay nuevos respecto de un `--base` guardado, o con `--estricto` si no hay ninguno. Esto sirve a un proyecto que quiere cero rotos en total y no solo cero rotos nuevos.

### 3. Citas por nombre suelto

Una cita como «ver `REVISION_MAQUETA.md`» no tiene ruta.

- **Si el archivo se mueve sin cambiar de nombre**, la cita sigue valiendo y no se toca. Es el caso más común.
- **Si cambia de nombre**, se reescribe sola solo si se cumplen tres condiciones: el nombre antiguo lleva extensión, era único en el proyecto antes del movimiento, y aparece como palabra entera, sin una letra, cifra, `.`, `-`, `_`, `/` ni `\` pegados antes o después.
- Un nombre repetido, o uno sin extensión, se informa como «para revisar» con su archivo y su línea, sin tocarlo. Así se evitan los falsos positivos sin depender de la IA.

### 4. Cuándo segmentar una carpeta

Hoy hay dos cifras: la sesión de C-57 propuso unos 15 archivos sueltos y `indices.py mapa` sugiere desde 40 entradas. Ninguna está medida. Propuesta: `mapa` sigue sugiriendo con su `--umbral`, el proyecto puede fijar el suyo, y el primer reorden real se usa para calibrar la cifra del kit. **Pregunta 2.**

### 5. El comando delgado (`/kit-reorganizar`)

Arma el reorden con estos pasos: `indices.py mapa` → la IA propone las filas por tema → la persona aprueba → `simular` → `aplicar` → `comprobar` → actualizar los `INDICE.md` y `indices.py sellar`.

Propuesta: **no crearlo todavía**. Primero la herramienta, probada en una copia de Web Tu Punto de Inicio en la carpeta temporal (DK-037). Después, el reorden real de `01-investigacion` y `06-gobierno` en la sesión de ese proyecto, siguiendo el README a mano. El comando se escribe con lo que ese uso enseñe. **Pregunta 3.**

### 6. RK-172: el texto de la regla

La regla aparece en varios lugares («no se reescribe»): el bloque del componente 05 (líneas del CHANGELOG y de las correcciones de la memoria), la plantilla de memoria 04, la plantilla breve 11, la plantilla 13 y `AGENTS.md` del kit. Propuesta: **una sola precisión, en el bloque del componente 05 y en la plantilla breve 11**, en la viñeta que ya habla de los registros históricos. No se repite en cada lugar.

> Un registro histórico protege su contenido: qué se dijo y cuándo. Sus enlaces son navegación. Si un archivo se mueve, se corrige solo el destino del enlace, sin cambiar una palabra del registro, y se anota el movimiento en la tabla de movimientos del proyecto. Un reorden no se cierra con enlaces rotos que causó él.

En `AGENTS.md` del kit, línea 37, la misma precisión en media frase. Cambia una regla del núcleo, así que va en una versión MENOR junto con la herramienta. `/kit-adoptar` la propone como una línea más.

## Pruebas previstas

Son pruebas automáticas sobre árboles temporales. Las de Git, con un repositorio temporal.

1. Mover un archivo a una subcarpeta: se corrigen sus enlaces salientes y los entrantes.
2. Renombrar con un nombre único: la cita suelta se reescribe.
3. Renombrar con un nombre repetido: la cita queda «para revisar».
4. Un registro histórico con un enlace al archivo movido: cambia solo el destino y el resto del texto queda idéntico byte a byte.
5. Correr `aplicar` dos veces: la segunda no cambia nada.
6. Una cadena A → B → C.
7. Una fila en conflicto y una perdida: no se escribe nada.
8. Git con cambios sin guardar: se niega, salvo con `--forzar`.
9. Un enlace que ya estaba roto antes no bloquea; uno nuevo da código 1.
10. CRLF y BOM conservados.
11. Una carpeta que se movería dentro de sí misma: rechazo.
12. `simular` no escribe nada (huella del árbol antes y después).

Después, la copia del proyecto real con la tabla que propuso C-57, comparando los rotos con los del reorden D-073.

## Preguntas para Felipe

1. ¿Va la precisión de RK-172 tal como está en el punto 6, en el bloque del componente 05 y en la plantilla 11, con versión MENOR?
2. Umbral para segmentar: ¿se deja abierto hasta el primer reorden real, o prefieres fijar uno ya (15, 25 o 40)?
3. ¿Esperamos al primer reorden real para escribir `/kit-reorganizar`, o lo quieres junto con la herramienta?
4. ¿`docs/MOVIMIENTOS.md` como nombre sugerido de la tabla, o prefieres otro?
