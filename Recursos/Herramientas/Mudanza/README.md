# Mover un proyecto de carpeta

Recurso opcional. Mover la carpeta de un proyecto no rompe los enlaces relativos entre sus propios archivos ni su vínculo con el kit (los proyectos no llevan escrita la ruta del kit: remiten a `~/.kit-universal/ruta.txt`), pero sí las **rutas absolutas del equipo** que haya escritas en sus archivos y los enlaces relativos que cruzan el límite de lo movido (un proyecto que enlaza a otro, o a algo que quedó fuera). Esta herramienta las encuentra y las reescribe por código, en simulación primero, para que la IA no gaste tokens ni se equivoque rehaciéndolas.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## Uso

```text
python mover_proyecto.py ANTES DESPUES                      # simulación: solo muestra qué haría
python mover_proyecto.py ANTES DESPUES --aplicar            # reescribe; la carpeta ya se movió, o se mueve aparte
python mover_proyecto.py ANTES DESPUES --mover --aplicar    # mueve la carpeta y reescribe
```

`ANTES` y `DESPUES` son las rutas absolutas actual y nueva de la carpeta del proyecto. Sin `--proyecto`, revisa la carpeta de `DESPUES` si existe y, si no, la de `ANTES`.

Opciones:

- `--aplicar`: escribe. Sin ella no se escribe nada, nunca.
- `--mover`: además mueve la carpeta de `ANTES` a `DESPUES`, que no debe existir. Solo con `--aplicar`. Si hay una ventana o un programa usando la carpeta, Windows puede impedirlo y la herramienta lo dice.
- `--buscar-en CARPETA` (repetible): revisa, solo para informar, qué otros proyectos de esa carpeta mencionan la ruta antigua. Nunca escribe en ellos: cada proyecto se arregla en su propia sesión.
- `--incluir-historicas`: reescribe también las carpetas cuyo nombre indica historia o copias. Por defecto se dejan, porque son cortes congelados.
- `--forzar`: aplica aunque el proyecto tenga cambios sin guardar en Git. Sin ella, se niega, para que la diferencia que deja sea solo esta y se pueda revisar o deshacer con Git.
- `--proyecto RUTA`: carpeta donde buscar, si no es ninguna de las dos.

## Mover una carpeta que agrupa proyectos (`mover_carpeta.py`)

Para subir, bajar o renombrar la carpeta que contiene a varios proyectos, desde cualquier ruta a cualquier otra, por ejemplo de `Documentos\Proyectos IA\ChatGPT` a `Documentos\Proyectos IA`:

```text
python mover_carpeta.py ANTES DESPUES                          # comprobación: no escribe nada
python mover_carpeta.py ANTES DESPUES --comprobar-uso          # además, qué está en uso y si hay espacio
python mover_carpeta.py ANTES DESPUES --aplicar                # copia, verifica y reescribe; el original no se toca
python mover_carpeta.py ANTES --listar-json                    # qué hay en el primer nivel, con su peso y su estado de Git
python mover_carpeta.py ANTES DESPUES --solo A B --aplicar     # lleva solo A y B; lo demás se queda en ANTES
python mover_carpeta.py --borrar-original REGISTRO --aplicar   # paso aparte, tras evaluar la copia
```

Con un solo proyecto se usa `mover_proyecto.py`. **La mudanza copia, y no mueve**: un renombrado en el mismo disco no puede perder un byte, pero tampoco prueba nada y no deja el original intacto mientras se comprueba. Aquí el original no se toca hasta que la copia está probada idéntica, archivo por archivo, y borrarlo es una orden aparte. `--modo mover` conserva el renombrado, para quien lo prefiera.

Con `--aplicar`, en este orden; si una fase falla, lo que ya estaba queda como estaba:

1. **Espacio y estado:** que `ANTES` exista, que el destino no quede dentro del origen, que ningún nombre choque con uno que ya esté en el destino (no se sobrescribe nada), que haya lugar en el disco para la copia y qué repositorios tienen cambios sin guardar, incluidos los de carpetas que agrupan proyectos. Con cambios sin guardar se niega, salvo con `--forzar`.
1b. **Previsión de restos** (solo en la comprobación, al copiar): calcula sobre el origen, sin copiar ni escribir nada, lo que haría la reescritura y qué quedaría apuntando a la ruta antigua, con las mismas clases del barrido final (ver «Restos de la ruta antigua», más abajo). Si habría restos que bloquean, la comprobación termina en `LISTO_PARA_MOVER: NO` con ellos a la vista, para corregirlos antes de copiar. Tarda lo que el barrido: minutos con un gigabyte de proyectos.
2. **Qué está en uso:** renombra cada carpeta a mover a un nombre temporal y la devuelve; si el sistema no se lo permite, hay una ventana de VS Code, una sesión de Claude Code o un programa usándola. Al **mover** (`--modo mover`, que renombra) se niega a empezar si algo está en uso, la carpeta de origen incluida. Al **copiar** solo avisa, porque el original no se toca: la carpeta de origen misma no se prueba (cualquier programa con ella de carpeta de trabajo la bloquearía sin afectar la copia) y, si un archivo cambiara mientras se copia, la verificación lo detecta. Lo que sí necesita las carpetas libres es **borrar el original**, que lo comprueba antes de borrar nada. La prueba renombra un instante, así que las fechas de modificación de la carpeta madre cambian. En la comprobación se pide con `--comprobar-uso`.
3. **Manifiesto del origen:** de cada elemento, su tipo, tamaño, fecha de modificación, atributos y el SHA-256 de su contenido. Un enlace o una unión (como los `node_modules` que apuntan a un caché de otro programa) se registra por su destino y no se sigue. Si algo no se puede leer, se detiene.
4. **Copia** de cada elemento, con `robocopy` en Windows (datos, atributos y fechas de archivos y carpetas, enlaces y uniones como enlaces, rutas de más de 260 caracteres).
5. **Verificación**, con código independiente del copiador: manifiesto de la copia comparado con el del origen. Cualquier diferencia, o cualquier elemento que no se pueda leer, detiene todo y quita la copia (es seguro: ningún destino existía). No hay «casi igual».
6. **Reescritura de las rutas absolutas solo en la copia**, con la lógica de `mover_proyecto.py` y el hash de cada archivo antes y después. Después, una **segunda verificación**: la copia solo difiere del origen en lo reescrito, y cada archivo reescrito tiene exactamente el contenido esperado.
7. **Vecinos:** los proyectos que ya estaban en el destino, que no se copian, se reescriben en su sitio, con respaldo de cada original en el registro. `--sin-vecinos` los omite.
7b. **Barrido final de restos:** recorre todos los archivos de los proyectos copiados y de los vecinos, también los que Git ignora, y clasifica lo que todavía apunta a la ruta antigua (ver «Restos de la ruta antigua», más abajo). Si queda algo que bloquea, la mudanza termina `INCOMPLETA` y no permite borrar el original. El detalle queda en `restos.json` del registro.
8. **El equipo:** copia y verifica el historial y la memoria automática de Claude Code (se guardan por ruta; el original queda), actualiza `~/.kit-universal/` (la ruta del kit y el registro de ubicaciones) con respaldo de lo anterior, reescribe las rutas de `Actualizar accesos.cmd` y `Horas por proyecto.cmd` si están en la carpeta `Proyectos IA` del escritorio (con respaldo en `equipo/escritorio/`; en «Actualizar accesos.cmd» quita además las carpetas repetidas y la exclusión de la carpeta que dejó de existir), y vuelve a instalar los comandos del kit (`--no-reinstalar` lo omite).

**Llevar solo algunos (`--solo`).** Por defecto se lleva todo lo del primer nivel de `ANTES`. Con `--solo A B` se llevan solo esos elementos (el destino se crea si no existe y `ANTES` no se quita). Las rutas se reescriben **elemento por elemento** y no por prefijo: `ANTES\A` pasa a `DESPUES\A`, pero una referencia a `ANTES\C`, que se queda, no cambia (un prefijo la habría apuntado a un lugar donde no existe). Los proyectos que se quedan se tratan como vecinos: sus referencias a lo que se fue se reescriben en su sitio, con respaldo, y los avisos de Git sin guardar los incluyen. El historial de Claude Code se lleva solo el de cada elemento (exacto), porque el nombre de `Web Tecno` y el de `Web Tecno 2` se codifican casi igual y no se debe llevar el de otro. `--listar-json` da, para cada elemento, el nombre, el tipo, los bytes y archivos, el estado de Git (`al día`, `cambios sin guardar`, `sin Git`) y si ya existe en el destino.

**Registro.** Cada mudanza deja una carpeta (por defecto en `~/.kit-universal/mudanzas/AAAAMMDD-HHMMSS`; el instalador usa `%LOCALAPPDATA%\KitUniversal\mudanzas`) con: `informe.txt` (lo mismo que se ve, con la hora de cada línea, escrito mientras ocurre), `manifiestos/` (de cada archivo del origen y de la copia, antes y después de reescribir), `verificacion.json` y `verificacion-final.json`, `reescrituras.jsonl` (cada archivo reescrito con su número de apariciones y el hash antes y después), `reescrituras-vecinos.jsonl` y `vecinos-antes/` (el respaldo de cada original), `equipo/` (`ruta.txt` y `proyectos.json` anteriores), el log de `robocopy` de cada elemento y `restos.json` (lo que, hecha la mudanza, aún apunta a la ruta antigua, con su clase) y `resultado.json` con el estado: `COMPLETA`, `INCOMPLETA` (algo del equipo no se pudo, o quedan referencias a la ruta antigua sin resolver; en ambos casos, con sus avisos) o `FALLIDA`.

**Borrar el original** (`--borrar-original REGISTRO`): solo de una mudanza `COMPLETA`. Vuelve a calcular el manifiesto del original y lo compara con el de antes de copiar: si cambió algo, **no borra** y lo dice (borrarlo perdería ese cambio). Comprueba que cada elemento está en la nueva ubicación (lo que se editó allí desde la copia no impide borrar). Solo entonces borra, sin seguir enlaces (un enlace se quita, no se entra en él) y con archivos de solo lectura, y quita la carpeta contenedora si queda vacía (si algo la usa y no se puede quitar, lo avisa). Antes de borrar nada comprueba que ninguna de las carpetas a borrar esté en uso y, si alguna lo está, se niega sin borrar nada. Los historiales de Claude Code del origen se dejan. Sin `--aplicar` solo comprueba.

**Si algo sale mal** antes de tocar el equipo, el original sigue intacto y la copia se quita; el registro dice qué fase falló y por qué. Una mudanza `INCOMPLETA` o interrumpida no se reanuda sola: para repetirla, hay que quitar las copias que dejó (están listadas en `resultado.json`) y restaurar `ruta.txt` y `proyectos.json` desde `equipo/`.

**Lo que no se copia ni se compara:** los permisos de acceso (ACL), los flujos de datos alternativos, la fecha de creación y los propietarios. **Lo que reescribe en el equipo, con respaldo en `equipo/claude/` del registro:** la ruta del kit de `~/.claude/CLAUDE.md` y las claves de proyecto de `~/.claude.json` (los permisos y la confianza por carpeta siguen a la carpeta movida). Claude Code reescribe `.claude.json` mientras corre, así que solo cambia esas claves, de forma atómica, no pisa una clave de destino que ya exista y, si el archivo cambió mientras tanto, no lo escribe y avisa (conviene repetir con Claude Code cerrado). **Lo que solo se informa, sin tocarlo:** lo que de esos dos archivos quedara sin reescribir, los accesos directos del escritorio y las ventanas recientes de VS Code. Los archivos sueltos de la carpeta contenedora se copian y verifican, pero no se les reescriben rutas.

Desde el instalador del kit esto mismo se hace sin línea de comandos, en la pestaña «Mover carpeta» (ver su [guía](../Instalador_del_kit/Guía%20del%20instalador.md)).

## Restos de la ruta antigua (`restos_de_ruta.py`)

Una mudanza no se da por completa mientras algo siga apuntando a la ruta antigua sin que esté resuelto o clasificado. Además de las rutas absolutas, la mudanza recalcula los **enlaces y rutas relativas** que la mudanza rompe: el de un proyecto vecino hacia algo que se fue (`../../ChatGPT/Proyecto/README.md`) y el de un proyecto movido hacia afuera cuando cambia su profundidad. Reconoce enlaces de Markdown, `href` y `src` de HTML y, en textos (`.md`, `.txt`, `.rst`, `.html`), rutas sueltas que empiezan por `./` o `../`; conserva la codificación (`%20`), el tipo de barra, el ancla y la consulta. No reescribe una referencia cuyo destino no existe ni antes ni después.

El barrido final clasifica cada hallazgo. **Bloquean** (la mudanza queda `INCOMPLETA` y no se puede borrar el original):

- `enlace_roto`: un enlace o ruta relativa que funcionaba antes de la mudanza y ya no llega. Un enlace que ya estaba roto antes no se cuenta.
- `ruta_absoluta_sin_reescribir`: la ruta antigua en un texto que se debía reescribir y no se reescribió (suele ser una aparición ambigua).
- `extension_desconocida`: la ruta antigua en un texto con una extensión que la herramienta no reconoce.

**Se informan y no bloquean**, porque no son un error de la mudanza: `historica` (carpetas de cortes congelados), `registro` (`.log`, `.patch` y `.diff`, que dicen lo que ocurrió con esa ruta y no se reescriben), `ignorada_por_git` (salidas y registros que Git ignora) y `binario_con_ruta` (dentro de un `.docx`, `.xlsx`, `.pptx`, `.odt` o `.zip`, que hay que corregir a mano).

La misma lógica sirve como orden suelta para auditar una mudanza ya hecha, en solo lectura, o repararla:

```text
python restos_de_ruta.py ANTES DESPUES CARPETA [CARPETA ...] [--registro RESULTADO.json] [--reparar]
                         [--respaldo CARPETA] [--forzar] [--incluir-historicas] [--json ARCHIVO]
```

`CARPETA` es la que agrupa los proyectos; cada subcarpeta se revisa. Con `--registro` (el `resultado.json` de la mudanza) también se recalculan los enlaces de los proyectos movidos hacia afuera. `--reparar` reescribe lo reescribible con respaldo del original; no toca un proyecto con cambios sin guardar en Git, salvo con `--forzar`. Sale con 0 si no queda nada que bloquee y con 1 si queda algo. Recorre todos los archivos, incluidos los que Git ignora: en una carpeta con varios proyectos grandes tarda minutos.

## Mover archivos dentro de un proyecto (`mover_archivos.py`)

Las herramientas anteriores mueven la carpeta del proyecto entera. Esta mueve archivos y carpetas **dentro** de él, para reordenar la documentación cuando crece, sin dejar enlaces rotos, tampoco en los registros históricos. Cada reorden se anota en una **tabla de movimientos** versionada en el proyecto, que se amplía y nunca se reescribe; se llama `MOVIMIENTOS.md` y va donde el proyecto lleve su gobierno o su documentación (aquí, `docs/`; no en una carpeta cuyo nombre solo cambie en mayúsculas de otra existente, porque en Windows son la misma, ni en una que guarde fuentes que no se tocan):

```markdown
| Fecha | Antes | Después | Motivo |
|---|---|---|---|
| 2026-11-10 | `docs/01-investigacion/GARANTIAS.md` | `docs/01-investigacion/tiendas/GARANTIAS.md` | Segmentar por tema |
```

```text
python mover_archivos.py simular   RAIZ --tabla docs/MOVIMIENTOS.md    # no escribe nada
python mover_archivos.py aplicar   RAIZ --tabla docs/MOVIMIENTOS.md    # mueve y corrige; se niega si quedaría un enlace roto
python mover_archivos.py comprobar RAIZ [--estricto] [--sueltas]      # enlaces relativos rotos de los documentos
```

**La tabla.** Vale cualquier tabla de Markdown del archivo con columnas «Antes» y «Después». Las rutas van desde la raíz del proyecto, con `/`. Una fila mueve un archivo o una carpeta entera. El estado de cada fila sale del disco, sin guardarlo aparte: **pendiente** si existe «Antes» y no «Después», **hecha** si es al revés, **en conflicto** si existen las dos y **perdida** si no existe ninguna. Por eso aplicar dos veces no hace nada la segunda, y una cadena (A → B en una fila, B → C en otra posterior) se resuelve en el orden de la tabla. Una fila en conflicto o perdida detiene todo antes de escribir.

**Qué corrige**, en todos los archivos de texto del proyecto (según Git: los registrados y los nuevos no ignorados):

- **Enlaces relativos** (`](ruta)`, `](<ruta>)`, `href`, `src` y, en documentos, rutas sueltas `./` o `../`), con la biblioteca `enlaces_relativos.py`. También en los registros históricos: cambia solo el destino del enlace y ninguna otra palabra, porque un registro protege su contenido y sus enlaces son navegación.
- **Citas por ruta desde la raíz** (`` `docs/01/GARANTIAS.md` `` como texto), solo en documentos (`.md`, `.txt`, `.rst`, `.html`) y nunca dentro del destino de un enlace, que se resuelve desde su archivo y no desde la raíz. En un archivo de código o de datos se informan para revisar.
- **Citas por nombre suelto** cuando un archivo cambia de nombre: solo si el nombre lleva extensión, era único en el proyecto y aparece como palabra entera; nunca en carpetas históricas, donde cambiaría una palabra del registro. Lo demás se informa para revisar. Si el archivo se mueve sin cambiar de nombre, la cita sigue valiendo y no se toca.
- Nunca la tabla de movimientos: es la historia de dónde estuvo cada archivo.

**Cero enlaces rotos nuevos.** Antes de escribir, calcula sobre un disco virtual cómo quedará cada referencia y compara con las que ya estaban rotas, en las coordenadas de antes del reorden. Si alguna que funcionaba dejaría de hacerlo, `aplicar` se niega sin escribir nada y la lista. Las que ya estaban rotas no bloquean, porque no las causa el reorden. Después de aplicar vuelve a comprobarlo en el disco.

**Git.** Se niega si hay cambios sin guardar, salvo con `--forzar`, para que la diferencia sea solo la del reorden; la propia tabla de movimientos, sin registrar o modificada, no cuenta como cambio sin guardar. Mueve con `git mv` lo registrado y con un movimiento normal lo demás, y quita las carpetas que quedan vacías. Deja en el índice solo los movimientos, con el contenido de antes, y en el árbol los enlaces corregidos: si se guarda primero `git commit` y después `git add -A` con otro commit, Git sigue la historia de cada archivo. En un solo commit, un archivo corto con muchos enlaces cambiados puede quedar como borrado y creado.

Conserva la codificación UTF-8, el BOM y los saltos de línea de cada archivo; no lee los binarios, los que no son UTF-8 ni los de más de 5 MB, y dice cuántos dejó fuera. No reconoce los enlaces de referencia de Markdown (`[id]: ruta`), ni corrige citas a una carpeta por su nombre suelto.

**Cerrar un reorden.** Después de `aplicar` y de los commits, se ponen al día los `INDICE.md` de las carpetas tocadas y se sellan con [`indices.py`](../Indices_de_carpeta/README.md); `comprobar` da el total de enlaces rotos del proyecto, que debe ser el mismo de antes o menor.

## Cómo se sabe que un proyecto se movió

Sin que nadie lo diga: `/kit-retomar` ejecuta `sesion.py ubicacion` (ver [herramientas de sesión](../Herramientas_de_sesion/README.md)), que compara la carpeta actual con la que este equipo tenía registrada para ese proyecto, identificado por la huella de su primer commit de Git. Si la registrada ya no existe, el proyecto se movió: la IA lo dice con la carpeta anterior y la actual, simula esta herramienta y, con la autorización del usuario, la aplica. Si el usuario avisa («la cambié y está aquí») o el equipo no tenía registro, basta pasar las dos rutas a mano. Si el proyecto no tiene Git, no hay identidad y hay que decir la ruta anterior.

## Qué reescribe y qué no

Reescribe también los enlaces y rutas relativos que la mudanza rompe (ver «Restos de la ruta antigua»). Reescribe la ruta antigua absoluta en sus cuatro formas: con `\`, con `/`, con `\\` (como en un JSON) y codificada en un enlace, sin distinguir mayúsculas y solo cuando va seguida de un separador, del cierre de una cadena o de un signo de puntuación. Una aparición seguida de un espacio y una palabra es **ambigua**, porque puede ser el nombre de otra carpeta (`...\Proyecto 2`): no se reescribe y se informa para revisarla a mano.

Trabaja sobre los archivos de texto del proyecto (según Git: los registrados y los nuevos no ignorados, así que los que Git ignora, como registros o credenciales locales, no se tocan; sin Git, todos menos las carpetas de dependencias). Reconoce los archivos de texto por su extensión (incluidos `.mjs`, `.cjs`, `.tsx`, `.sql`, `.php` y otros de código); un archivo de texto con otra extensión que mencione la ruta antigua no se reescribe y se informa para revisarlo a mano. Conserva los saltos de línea y el BOM de cada archivo y no toca los binarios, los que no se leen como UTF-8 ni los de más de 5 MB; dice cuántos dejó fuera.

## Lo que queda fuera de los archivos

La herramienta lo informa siempre y no lo toca:

- **El historial de Claude Code**, que se guarda por ruta en `~/.claude/projects/`: al mover la carpeta queda asociado a la ruta antigua y en la nueva la conversación empieza de cero. La codificación del nombre es una convención observada, no documentada. Por diseño, la continuidad de un proyecto del kit está en sus archivos y no en el historial.
- **Los accesos directos** (`.lnk`) del escritorio: se regeneran con `accesos_directos.ps1` del adaptador de Claude Code, es decir, ejecutando `Actualizar accesos.cmd`, cuyas rutas esta herramienta ya dejó al día.
- **Las ventanas recientes de VS Code** y los permisos de confianza de las aplicaciones: se vuelve a abrir la carpeta.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

`pruebas/test_enlaces_relativos.py` (16 casos: los enlaces de Markdown con espacios codificados y entre ángulos, `href` y `src`, rutas sueltas, barras invertidas, ancla y consulta, lo que no es una ruta relativa, un destino inexistente, un archivo que se mueve y cambia de profundidad, e idempotencia) y `pruebas/test_restos_de_ruta.py` (14 casos: la mudanza completa con un vecino y con un proyecto movido, el bloqueo por restos y la negativa a borrar el original, lo histórico, lo que Git ignora, los registros y los documentos comprimidos, y la orden suelta para auditar y reparar). Las de la mudanza fallan con el código anterior. Las de `mover_proyecto.py`: veintiún casos sobre carpetas temporales: las cuatro formas de la ruta, simulación sin escritura, otra carpeta cuyo nombre empieza igual, apariciones ambiguas, mayúsculas de la unidad, carpetas históricas con y sin la opción, saltos de línea CRLF y BOM, binarios y extensiones desconocidas, Git con y sin cambios y archivos ignorados, mover la carpeta y sus rechazos, carpeta ya movida a mano, historial de Claude Code, otros proyectos, errores de uso, scripts de módulos de JavaScript y el aviso de un texto con extensión desconocida.

El 2026-11-03 se ejecutó en simulación sobre tres proyectos reales, y con `--aplicar` sobre una copia temporal de uno de ellos: cambió 3 archivos y 4 líneas, el `git diff` mostró solo el cambio de ruta y el original no varió. En esos proyectos la ruta propia aparecía mucho menos de lo que sugería el recuento de rutas absolutas (la mayoría apuntaban a otros lugares o estaban en carpetas históricas). El 2026-11-04 se probó el escenario de renombrar la carpeta que contiene a los proyectos, con `ANTES` y `DESPUES` apuntando a esa carpeta y `--proyecto` a cada uno, sobre copias completas de nueve proyectos reales (cuatro con cambios sin commit): la simulación no escribió, la segunda pasada no encontró nada y en los seis proyectos limpios revertir dejó el árbol idéntico al de Git, con 0 diferencias. Lo que quedó sin reescribir estaba en carpetas históricas, por diseño, salvo tres scripts `.mjs` de un proyecto, que la lista de extensiones no reconocía; se corrigió. Falta lo que rodea a la herramienta: mover una carpeta contenedora completa exige además actualizar el registro de ubicaciones, reinstalar los comandos y mover la memoria automática de cada proyecto, que se guarda por ruta, y eso no está automatizado (RK-101). No se ha usado para mover un proyecto de verdad, y la comprobación sobre Windows PowerShell 5.1 fue solo ejecutar Python.

`pruebas/test_mover_archivos.py` (23 casos): mover a una subcarpeta con enlaces de entrada y de salida, renombrar con un nombre único y con uno repetido, un registro histórico que cambia solo el destino del enlace, aplicar dos veces, una cadena A → B → C, filas en conflicto y perdidas, Git con cambios sin guardar, un roto de antes que no bloquea y uno nuevo previsto que impide aplicar sin escribir nada, un documento que no es UTF-8, CRLF y BOM, una carpeta que iría dentro de sí misma, simulación sin escritura, la tabla que no se reescribe, una carpeta entera con citas por ruta, un enlace ya roto escrito desde la raíz que no se toma por cita, la cita por nombre en una carpeta histórica, el índice de Git con solo los movimientos y `comprobar`. Se rompieron a propósito la previsión de rotos, la exclusión de la tabla y la de las carpetas históricas: cada vez falló la prueba que las protege. El 2026-11-09 se aplicó sobre una copia completa de un proyecto real con 815 archivos y una tabla de 38 movimientos que segmentaba dos carpetas por tema: 125 documentos corregidos, cero enlaces rotos nuevos (1563 rotos antes y después, casi todos en sus cortes históricos), en todos ellos solo cambiaron rutas y enlaces, una segunda pasada no hizo nada y la simulación tardó unos 7 s.
