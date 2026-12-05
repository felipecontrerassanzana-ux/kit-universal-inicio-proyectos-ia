# Herramientas de sesión

Recurso opcional. Hace en código lo mecánico del cierre de una sesión y del mantenimiento de los registros, para que la IA no gaste tokens en ello y no se equivoque. Tiene `sesion.py` (con las órdenes `bitacora`, `ubicacion`, `retomar`, `modelo`, `consumo`, `preparar-cierre`, `cierre`, `estado`, `bloqueo` y `cobertura`), `entorno.py`, `leer_seccion.py`, `dividir_registro.py` y `ejecutar_resumido.py`; el [roadmap](../../../Mantenimiento/ROADMAP_KIT.md) (RK-68) anota las que siguen. El comando `/kit-cierre` la usa en su paso de bitácora.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## `bitacora`

Agrega una línea a `BITACORA_SESIONES.md` con la fecha y la hora de cierre. **Las toma del reloj del equipo y no admite otras**: en una sesión real la IA escribió una hora inventada, y esta orden existe para que eso no pase.

```text
python sesion.py bitacora "Lo que se hizo en la sesión, en una frase." [--proyecto RUTA] [--simular]
```

- Sin `--proyecto`, trabaja sobre la carpeta actual.
- Prefiere la bitácora junto a la memoria vigente; si no existe allí, busca la más cercana a la raíz fuera de carpetas de copias históricas. Una referencia explícita a la memoria prevalece sobre el nombre de su carpeta. Si dos candidatas quedan a igual distancia, informa la ambigüedad y no escribe. Si no hay bitácora vigente, la crea junto a la memoria o, si tampoco existe, en la raíz.
- La línea queda como `| 2026-11-03 | 18:07 | frase |`. El texto se reduce a una sola línea y las barras verticales se escapan para no romper la tabla.
- Conserva los saltos de línea del archivo (LF o CRLF) y no cambia nada más que esa línea nueva al final.
- `--simular` muestra la línea sin escribirla.
- Si el archivo existe, conserva su formato de tabla o lista (`- AAAA-MM-DD HH:MM — texto`). Si no reconoce ninguno, no lo toca y sale con código 2. También sale con 2 si el texto está vacío o la carpeta no existe.

Un proyecto que registra sus sesiones en otro documento, con otra forma, sigue usándolo: esta orden solo escribe `BITACORA_SESIONES.md`.

## `ubicacion`, `retomar` y `cierre`

Lo mecánico de abrir y cerrar una sesión. Las tres leen el proyecto y no escriben nada en él.

```text
python sesion.py ubicacion [--proyecto RUTA] [--registrar]
python sesion.py retomar   [--proyecto RUTA]
python sesion.py carpeta   [--proyecto RUTA]
python sesion.py cierre    [--proyecto RUTA]
```

**`carpeta`** dice dónde está la carpeta de proyectos del equipo, la que el instalador del kit guarda en `~/.kit-universal/carpeta_proyectos.txt` (junto a `ruta.txt`), y si el proyecto está dentro de ella: `CARPETA_DE_PROYECTOS: SIN_CONFIGURAR` (el instalador no la guardó), `INEXISTENTE` (se guardó y ya no existe), `GUARDADA` (existe y no se dio un proyecto, que es lo que usa `/kit-iniciar` antes de que el proyecto exista), `DENTRO` o `FUERA`. Un proyecto fuera de la carpeta no es un error. `retomar` trae las mismas líneas en su apartado «Ubicación». Solo lee.

**`ubicacion`** dice si el proyecto cambió de carpeta desde la última vez que este equipo lo vio. Su identidad es la huella de su primer commit de Git, que no cambia al mover ni al clonar la carpeta; el equipo guarda, por identidad, las carpetas donde lo vio, en `~/.kit-universal/proyectos.json` (el mismo lugar de `ruta.txt`). La ruta **no se guarda dentro del proyecto**: viajaría con él por GitHub y avisaría de un movimiento falso en cada equipo. Primera línea de la salida:

- `UBICACION: NUEVA`: el equipo no lo había visto; con `--registrar` queda guardado.
- `UBICACION: IGUAL`: está donde se registró.
- `UBICACION: MOVIDA`: la carpeta registrada ya no existe y el proyecto está en otra. Dice la anterior (`antes:`), audita en solo lectura si algún archivo del proyecto sigue apuntando a ella (línea `restos:`, con los archivos y las líneas) y propone la orden de [`mover_proyecto.py`](../Mudanza/README.md) para simular la corrección de las rutas absolutas. El registro no cambia hasta que se ejecuta `ubicacion --registrar`, después de resolverlo.
- `UBICACION: COPIA`: hay otra carpeta con el mismo proyecto que sigue existiendo; no es un movimiento.
- `UBICACION: SIN_IDENTIDAD`: sin Git o sin commits no hay cómo seguirlo (el kit pide Git).

Un registro ilegible no se sobrescribe. Con `--registro ARCHIVO` se usa otro archivo.

**`retomar`** cierra con el bloque «Entorno disponible» (`entorno.py`, que se puede ejecutar solo; RK-159): el sistema operativo, WSL con sus distribuciones y su estado (sin arrancarlas y sin las de Docker Desktop), Python con sus otras versiones de `py` y si tiene pip, Git, `gh` y si tiene sesión, PowerShell 7 y Windows PowerShell 5.1 con PSScriptAnalyzer, ruff como módulo y en el PATH, avisando si sus versiones difieren, y los módulos de Python que el kit necesita, de su lista única `Recursos/Herramientas/modulos_python.json` (`PYMUPDF` y `PILLOW`, para los informes), y la línea `TRANSCRIPCION`, que dice si el motor opcional de [transcripción](../Transcripcion/README.md) está instalado en su entorno propio. Lo que falta dice `FALTA`. Las consultas van en paralelo, con tope de 10 s cada una (20 s las de PowerShell); en un equipo con Windows 11 tardó 1,2 s. Existe porque una retoma propuso «ver qué hay en este equipo» cuando `wsl -l -v` lo respondía al instante; se detecta y no se escribe en la memoria, porque ahí se queda viejo. `wsl.exe` imprime su lista en UTF-16 salvo con la variable `WSL_UTF8`, que no está en su documentación oficial: se decodifica según lo que llegue. Si la memoria del proyecto trae en su estado vigente una línea `requiere: wsl, gh-sesion, powershell-5.1` (RK-162), `retomar` agrega el bloque «Requisitos del proyecto frente al entorno»: `REQUISITOS: EN_ORDEN` o `FALTAN`, con una línea `falta:` por requisito y otra `desconocido:` por uno que no se detecta. Valen `wsl`, `python`, `git`, `gh`, `gh-sesion`, `powershell-7`, `powershell-5.1`, `psscriptanalyzer`, `ruff`, `pymupdf`, `pillow` y `transcripcion`; sin la línea no se dice nada (un paréntesis explicativo no cuenta como requisito). Si el proyecto tiene archivos `INDICE.md` y alguno no coincide con su carpeta, **`retomar`** agrega el bloque «Índices de carpeta» y **`cierre`** lo da como `aviso:`, sin hacerlo incompleto; sin índices o con ellos en orden, ninguno de los dos dice nada. Lo comprueba [`indices.py`](../Indices/README.md) (RK-170). **`cierre`**, en el repositorio del kit, da una línea `falta:` (el cierre no queda COMPLETO) si el kit queda fuera de su rama principal (RK-166), porque los demás proyectos se detendrían con `RAMA_DISTINTA`; solo se acepta con `--rama-a-proposito "motivo"` (por ejemplo, faltan pruebas y se cierra por el consumo de tokens), que lo deja como `aviso:` con el motivo. **`retomar`** también compara el kit de este equipo con GitHub y con los comandos instalados (`estado_kit.py`, que se puede ejecutar solo): dice si el kit está al día, atrasado, sin acceso al repositorio o sin Git, y si los comandos instalados llevan la versión del kit. Consulta GitHub con un tope de pocos segundos y sin pedir credenciales; si no hay red, lo dice y sigue. **`retomar`** entrega, en una sola salida de unos pocos KB, lo que `/kit-retomar` leía con varias consultas: la ubicación, la línea de estado de `AGENTS.md`, si el proyecto está pausado o tiene el bloqueo de escritura, el estado vigente de la memoria tal como está escrito, Git (rama, cambios sin guardar con hace cuántos días está el más antiguo —por la fecha de modificación de los archivos, una pista—, commits por subir y por traer sin `git fetch`, últimos commits), el tamaño de los documentos con la advertencia de los que se leen por secciones y de los registros que no se leen enteros, y las últimas líneas de la bitácora. Si el estado vigente trae marcas de lo no comprobado (`[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]`) o de un dato que caduca (`[vence AAAA-MM-DD]`), las lista aparte, con los vencidos señalados, para comprobarlas al retomar. Marca como heurística la posible discrepancia entre la línea de estado y la memoria.

**`cierre`** verifica el cierre de la sesión: que el estado vigente de la memoria lleve la fecha de hoy y quepa en unos 10 KB, que la bitácora tenga la línea de hoy, que Git no tenga cambios sin guardar y que no queden commits sin subir. Primera línea: `CIERRE: COMPLETO` o `CIERRE: INCOMPLETO`, seguida de lo que está y lo que falta. Sale con 1 si falta algo. Con `--iniciar` no verifica: pone la marca de cierre en curso en `~/.kit-universal/cierres/` (fuera del proyecto, una por proyecto); un cierre que da COMPLETO la retira y, si la sesión muere a medias, `retomar` abre su informe con `CIERRE_INTERRUMPIDO` y lo que falta, sin que la sesión siguiente tenga que adivinarlo. Si el cierre se verifica y queda con pendientes conocidos, la marca los guarda y `retomar` dice `CIERRE_PENDIENTE` con ellos, en vez de `CIERRE_INTERRUMPIDO`, que queda para un cierre que nunca se verificó. `cierre --sin-cambios` es para una sesión sin cambios materiales: no exige que el estado vigente lleve la fecha de hoy y su tamaño previo pasa a aviso. La bitácora puede ser una tabla o una lista (`- AAAA-MM-DD HH:MM — texto`): `bitacora` escribe en el formato que ya tiene y `cierre` y `retomar` reconocen los dos. Repetir el cierre es seguro: `estado` no vuelve a pasar a la historia un estado idéntico al vigente y `bitacora` no agrega una línea idéntica a una de hoy; un estado o un texto distinto sí se escribe. Idea tomada de `agent-handover` (MIT, hikari716), reimplementada sin traer su código: allí cada paso se marca en un archivo de progreso; aquí los pasos se verifican con la misma comprobación del cierre.

Ninguna de las tres comprende el contenido: la IA lee el resultado y decide.

Las tres buscan la memoria persistente primero en la que nombra la línea de estado de `AGENTS.md` («Detalle en `ruta`»), después en `MEMORIA_PERSISTENTE.md` y, si no hay, en otro `MEMORIA_PERSISTENTE…md` que no sea una plantilla. Antes solo buscaban el nombre exacto, y en un proyecto con otro nombre decían que no había memoria.

## Modelo del turno actual en Codex

`python sesion.py modelo --aplicacion codex` solo lee el registro del hilo identificado por el entorno, validando su proyecto y el contexto de un turno abierto. Devuelve `MODELO: DATOS` con modelo, esfuerzo, turno, fuente y traducción provisional del nivel, o `MODELO: SIN_DATOS` con motivo. La retoma también lo incluye. Los comandos de Codex lo consultan antes de preguntar por el modelo cuando falta el aviso del gancho.

No toma el modelo predeterminado de config.toml, otros hilos, registros elegidos por fecha ni turnos terminados. Rechaza identidad/proyecto incompatibles, forks/subagentes, contexto ausente y una línea final incompleta durante esta consulta; no confunde un turno anterior con el actual. La cobertura conserva su tolerancia previa a la última línea incompleta. Este formato es interno y puede cambiar: sin datos compatibles se conserva la alternativa humana. No escribe ni activa ganchos, cambia configuraciones o hace solicitudes al modelo. Detalle en el [adaptador Codex](../../Adaptadores/Codex/README.md#aviso-del-modelo-en-uso).

## Consumo preventivo al abrir y cerrar

`retomar` y `preparar-cierre` aceptan `--aplicacion` y `--sesion` con las mismas garantías de identidad que cobertura y cierre. Retomar conserva la primera referencia del hilo y el último retomar por separado en `~/.kit-universal/sesiones-base/`, sin conversaciones; fuera del proyecto. La escritura es exclusiva y atómica: si la base está ocupada o dañada, avisa y no la reemplaza. Se conserva al cerrar para que reabrir el mismo hilo no cambie su apertura. Preparar el cierre muestra el contexto observado y la entrada acumulada desde esas referencias, sin sumar acumulados entre sí; si ambos puntos coinciden, muestra uno solo. Un contexto menor puede reflejar compactación; si disminuye el acumulado, informa que la diferencia no es comparable. Una base ilegible no impide el diagnóstico actual.

Solo aparecen avisos de apertura desde 100k tokens observados o cuota vigente desde 80 %. Preparar el cierre informa `MARGEN_CIERRE`: atención desde 150k o 80 %, crítico desde 250k o 90 %. Consulta porcentajes vigentes, aunque sus avisos ya estén reservados, e identifica cada ventana por límite, duración y reinicio. Las comparaciones son de cuota de cuenta compartida, sin atribuir gasto a una tarea. Claude no registra cuota: se consulta `/usage` si hace falta. No garantiza que alcance para terminar ni evita un corte. Sin datos identificados informa `SIN_DATOS` y se conserva el procedimiento normal.

## `preparar-cierre` y `cierre --consumo`: el cierre en dos llamadas (RK-120)

Un cierre gastaba respuestas en pasos que no piden juicio. Dos órdenes los agrupan; el commit, la redacción del estado y los controles de pendientes (`CIERRE_INTERRUMPIDO`, `CIERRE_PENDIENTE`, el aviso de lo que sale del estado) siguen siendo de la IA y de la persona.

```text
python sesion.py preparar-cierre [--proyecto RUTA] [--sin-cambios]
python sesion.py cierre --consumo [--proyecto RUTA] [--sin-cambios]
```

- **`preparar-cierre`** pone la marca de cierre en curso (lo mismo que `cierre --iniciar`; con `--sin-cambios` no la pone) y muestra `git status -sb` y `git diff --stat`. Es lo primero que hace `/kit-cierre`. Solo escribe la marca, fuera del proyecto.
- **`cierre --consumo`** verifica como siempre y, si el resultado es `CIERRE: COMPLETO`, agrega las líneas de `consumo_por_proyecto.py --actual` (contexto y entrada procesada de la sesión identificada). Si no se pueden medir, dice `CONSUMO: SIN_DATOS` y no hace fallar el cierre; si el cierre queda incompleto, no mide.

Sin medir todavía cuánto ahorra: la cifra de la propuesta (de 4 a 2 respuestas por cierre) sale de una mediana de 25 cierres, no de uno con estas órdenes. El caso donde se midió está en el [roadmap](../../../Mantenimiento/ROADMAP_KIT.md) (RK-120).

## `cobertura`: lectura comprobada

```text
python sesion.py cobertura {retomar,recibir,revisar,adoptar,iniciar} [--proyecto RUTA] [--sesion REGISTRO.jsonl] [--kit RUTA]
```

Dice si la sesión leyó lo que el comando exige leer. **El código reúne y verifica; nunca reemplaza la lectura.** Existe porque una sesión retomó con la salida de `retomar` y búsquedas sueltas, sin abrir el roadmap ni el resumen de los casos, y propuso cómo seguir a ciegas.

- **Qué hay que leer** sale de dos fuentes. Una es el manifiesto [`lecturas.json`](lecturas.json), la única lista de lo que exige cada comando. La otra es la sección de inicio del `AGENTS.md` del proyecto.
  - En esa sección, una línea que diga «consulta» o «no hace falta… en cada sesión» queda como consulta, no obligatoria.
  - «El resumen de X» pide solo esa sección, y «el estado vigente de X», ese apartado.
  - De la memoria se exige su estado vigente.
  - Un registro histórico de más de unos 60 KB no se exige entero: basta buscar en él.
  - Lo obligatorio se lee entero, sin importar su tamaño.
- **Qué se leyó en Claude Code** sale del registro de la sesión, desde la última invocación del comando.
  - Las lecturas con Read son exactas: archivo, desde qué línea y cuántas.
  - `cat`, `sed -n 'a,bp'`, `head` y `leer_seccion.py` por Bash cuentan como pista.
  - Una búsqueda (`grep`, Grep) no cuenta, y una lectura que terminó en error tampoco.
  - El estado vigente que muestra `sesion.py retomar` cuenta como leído si no lo recortó.
  - `AGENTS.md` cuenta como cargado si el `CLAUDE.md` de la raíz lo importa con `@AGENTS.md`, porque Claude Code lo carga al abrir la sesión.
- **Salida.** La primera línea es `COBERTURA: COMPLETA`, `INCOMPLETA` o `SIN_REGISTRO`. Le sigue `ok:` y `falta:` por documento, con las líneas que faltan. Código de salida: 0, 1 o 3, en ese orden; 2 si hay un error de uso.

Límites:

- Los formatos de registros son internos y pueden cambiar. Una identidad o formato incompatible devuelve SIN_REGISTRO; una lectura que no se puede comprobar no se inventa.
- **Codex, desde 3.27.2:** `--aplicacion codex` identifica el hilo por el entorno, sin exigir eventos de tokens. Su adaptador se observó en VS Code; terminal y escritorio conservan validación real pendiente. Contrasta resultados completos, exitosos y sin recortes con los archivos vigentes; une rangos realmente entregados. Las importaciones de CLAUDE.md y la salida de `retomar` no acreditan lecturas en Codex. Las formas admitidas están en la [guía del adaptador](../../Adaptadores/Codex/README.md#cobertura-de-lecturas).
- OpenCode devuelve SIN_REGISTRO y conserva declaración manual.
- Las lecturas de Claude por Bash conservan su reconocimiento por orden. Las tuberías y opciones parciales de Get-Content se interpretan como rangos; una variante desconocida no acredita entero. Una llamada sin resultado no cuenta.

## `estado` y `bloqueo`

Las dos órdenes que escriben en el proyecto. Cada una comprueba lo que escribió.

```text
python sesion.py estado NUEVO.md [--titulo "frase"] [--historia RUTA] [--proyecto RUTA] [--simular] [--forzar]
python sesion.py bloqueo [--colocar] [--proyecto RUTA] [--simular]
```

**`estado`** reemplaza el estado vigente de la memoria. La IA redacta el estado nuevo, con su encabezado (`## Estado vigente — AAAA-MM-DD`), en un archivo fuera del proyecto, y la orden:

- pone ese texto en lugar del apartado «Estado vigente» de la memoria, sin tocar el resto;
- pasa el anterior, sin cambiar su texto, a la historia de la memoria como una entrada `## fecha · título`, con la fecha de hoy y el título de `--titulo` (por defecto, «Estado vigente anterior» con su fecha). La historia es el archivo que la memoria enlaza, uno `*HISTORIA*.md` junto a ella, el de `--historia` o la sección «Historia» de la misma memoria; si no hay ninguna, crea `MEMORIA_HISTORIA.md` junto a ella y avisa que el estado debería enlazarla;
- respeta el orden del archivo (la más reciente primero o al final, según sus fechas). Si la historia está dividida, elige el tramo activo entre los encabezados enlazados del índice, según sus fechas o números; ignora enlaces de ejemplo en el preámbulo y se niega a escribir si falta un tramo declarado. El mantenimiento usa el mismo selector para registrar y comprobar entradas;
- rehace los enlaces relativos del texto movido si la historia está en otra carpeta, y conserva los saltos de línea (LF o CRLF) de cada archivo.

Se niega, sin tocar nada, si el estado nuevo no empieza con su encabezado, si pasa de unos 10 KB (`--forzar` lo acepta, solo si el responsable lo decide), si la memoria no tiene el apartado o si un archivo tiene BOM. Después de escribir vuelve a leer: si el estado nuevo no está en la memoria o el anterior no quedó en la historia, deja los archivos como estaban. `--simular` muestra la entrada sin escribir. La IA no necesita leer la historia para esto, que es lo que más crece de una sesión a otra.

**`bloqueo`** dice si el proyecto tiene la regla de escritura de la pausa (`BLOQUEO: PUESTO` o `BLOQUEO: SIN_BLOQUEO`). Con `--colocar`, copia la regla de [`pausa.settings.json`](../../Adaptadores/Claude/pausa.settings.json) como `.claude/settings.json` o la agrega a la lista `deny` del que exista, conservando todo lo demás, y comprueba que el JSON escrito sea el esperado. Un `.claude/settings.json` con JSON dañado no se toca. **No hay orden para retirarla**: la regla existe para que la IA no escriba durante la pausa, y la retira la persona al reactivar.

## `leer_seccion.py`

Entrega solo las secciones pedidas de un documento Markdown, por su encabezado, para no leerlo entero. Los comandos la usan donde necesitan una parte de un documento grande, como el perfil P-02 de los perfiles de aplicación.

```text
python leer_seccion.py ARCHIVO.md "título" ["otro título" ...]
python leer_seccion.py ARCHIVO.md --listar
```

- El título se busca sin distinguir mayúsculas ni tildes: primero el encabezado que coincide entero, después el único que empieza con él y, por último, el único que lo contiene. Si hay más de uno o ninguno, no supone: sale con 2 y lista los encabezados.
- La sección va desde su encabezado hasta el siguiente de igual o mayor nivel, con sus subsecciones. Los encabezados dentro de bloques de código no cuentan.
- `--listar` muestra los encabezados con el peso de cada sección.
- Solo lee.

## `dividir_registro.py`

La regla 8 de [`AHORRO_DE_CONTEXTO.md`](../../Adaptadores/AHORRO_DE_CONTEXTO.md) hecha en código: un registro histórico que pasó de unos 200 KB queda como **índice** y su texto pasa a **tramos** de unos 40 KB, sin cambiar el texto de ninguna entrada.

```text
python dividir_registro.py ARCHIVO.md --orden reciente-primero [--carpeta NOMBRE] [--simular] [--ajustar-enlaces]
```

- `--orden` es obligatorio (`reciente-primero` o `antiguo-primero`): dice qué entrada va primero en el archivo y, con eso, cuál es el tramo más reciente, que se nombra por su primera entrada y `_y_siguientes`. Los demás se nombran por su primera y su última entrada.
- Cada encabezado de nivel 2 (`## `, cambiable con `--nivel`) abre una entrada. El texto anterior a la primera queda en el índice, que suma un apartado «Cómo se usa» y una lista de títulos por tramo con su enlace. Quien lo use puede editar ese apartado después.
- Las entradas quedan separadas por una línea en blanco. Los enlaces relativos que llevan suman un `../` por cada nivel de la carpeta, también los destinos con espacios entre ángulos (`<...>`); los enlaces con ancla a otra entrada pasan a su tramo. Es lo único que cambia, y lo que se hace se dice.
- **Antes de reemplazar el original, vuelve a leer del disco cada tramo** y comprueba que cada entrada está, una sola vez y completa, con el texto esperado. Si algo no coincide, borra lo que creó y deja el original intacto.
- Se niega a dividir un archivo de menos de 200 KB, uno con cambios sin guardar en Git, uno con BOM, una carpeta de destino con contenido o entradas con identificadores repetidos que darían el mismo nombre de tramo; `--forzar` salta los dos primeros.
- Informa los enlaces con ancla de otros documentos que apuntaban a una entrada. Con `--ajustar-enlaces` los reescribe; `--excluir DOCUMENTO` deja uno fuera, por ejemplo un corte congelado con su manifiesto de huellas, que no se toca. Sin la opción, solo informa.
- `--simular` muestra el resultado sin escribir nada.

Límites: reconoce enlaces en línea (`[texto](ruta)`), no los de referencia ni HTML; el identificador de cada entrada sale de un código como `MK-123` o una fecha `2026-11-03` en su título, y si no lo hay usa su número de orden; la comprobación de lectura asegura que lo escrito es lo esperado, no que el índice esté bien redactado.

## `ejecutar_resumido.py`: comandos con la salida sin ruido (RK-117)

Ejecuta un comando y muestra su salida sin el ruido, para no gastar contexto en una salida de pruebas o de Git que casi nadie lee entera. Solo biblioteca estándar.

```text
python ejecutar_resumido.py [--tope N] [--guardar-en CARPETA] [--limite SEGUNDOS] -- COMANDO [ARGUMENTOS...]
```

- Quita colores y secuencias de escape, deja la última versión de una barra de progreso, junta líneas idénticas seguidas («línea  [x37]») y blancos repetidos.
- Si lo que queda pasa de `--tope` líneas (120 por defecto), deja el principio, el final y **toda línea que parece un error** (`error`, `fail`, `traceback`, `exception`, `assert`…) con las dos que la siguen; lo demás se cuenta («[… N líneas omitidas …]»). Una línea de error no se recorta ni se pierde por mucha salida que haya.
- Sale con el mismo código que el comando (127 si el programa no existe, 124 si pasó `--limite`) y no cambia el comando.
- Guarda la salida completa, tal como salió, en `~/.kit-universal/salidas/` (fuera de los proyectos; quedan las últimas 30) y la última línea dice dónde: si falta algo de lo omitido, se abre ese archivo.

No hay un gancho que lo ponga solo delante de cada comando: se usa a pedido, por ejemplo `python ejecutar_resumido.py -- python -m unittest discover`. Sin medir que las salidas de comandos pesen de verdad en el contexto de un proyecto (el roadmap lo decía antes de construirlo): se escribió por pedido de Felipe, no por una medición.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

Las pruebas usan carpetas, repositorios y registros de sesión temporales, y se organizan así:

- **`test_estado_proyecto.py` (53 ejecuciones).** La ubicación y su registro, la lectura para retomar (pausa, discrepancias, línea de estado con un valor que no es del kit, lista de lectura obligatoria), la verificación del cierre (completa, incompleta, sin cambios, bitácora en lista), la marca de cierre (interrumpido, pendiente, ilegible, fuera del proyecto) y los índices de carpeta en la retoma y el cierre (RK-170).
- **`test_cobertura.py` (19).** Arma la lista desde el manifiesto y el orden de arranque, con enlaces, enlaces con espacios, cláusulas de consulta, búsquedas, la memoria sin apartado y la memoria con otro nombre. Reconoce lo leído con Read y por Bash, y descarta las búsquedas, las lecturas fallidas y lo leído antes del comando. También cubre `AGENTS.md` importado por `CLAUDE.md`, la falta de registro y la orden.
- **`test_sesion.py` (18).** La bitácora: dónde se crea, agregar sin tocar lo anterior, saltos de línea, texto vacío, hora del reloj, una línea repetida que no se duplica y el formato de lista; y `preparar-cierre` (con y sin marca, fuera de Git) y la medición del cierre cuando falta la herramienta.
- **`test_ejecutar_resumido.py` (11).** Colores, barras de progreso y repeticiones; que ninguna línea de error se pierda aunque la salida sea larga; el código de salida, el programa inexistente, la copia completa y las últimas 30 copias.
- **`test_escribir_estado.py` (35 ejecuciones, porque una clase hereda las de otra).** Cómo se ubica la memoria; el estado con historia en archivo, en índice y tramo (también un índice numerado con tramos de nivel 3), en la misma memoria o sin historia previa; un estado repetido que no duplica la historia, el título que ya trae la fecha, los rechazos sin tocar nada y el bloqueo.
- **`test_entorno.py` (15).** Incluye los requisitos del proyecto (RK-162): la línea `requiere:` con viñeta y comillas, lo que falta, lo desconocido y WSL sin distribuciones. La lista de WSL en UTF-16 y en UTF-8, leída por columnas aunque los títulos estén en otro idioma, sin las distribuciones de Docker Desktop y sin arrancar ninguna; WSL ausente, sin distribuciones o sin respuesta; `gh` con y sin sesión; PowerShell 7 y 5.1 con y sin PSScriptAnalyzer, y fuera de Windows; ruff como módulo y en el PATH con versiones distintas; las otras versiones de Python de `py`; y el informe en el equipo real.
- **`test_dividir_registro.py` (19)** y **`test_leer_seccion.py` (5),** sin cambios.

El 2026-11-03 se simuló `estado` sobre el propio kit: halló su memoria por la línea de estado y su historia dividida en índice y tramo, y ajustó los enlaces del texto movido. `bloqueo` se ejecutó sobre el kit (`SIN_BLOQUEO`). Desde la tarde del mismo día, todas las órdenes se observaron en sesiones de Claude Code sin intervención, sobre copias de proyectos reales: retomar, cierre repetido, adopción, inicio, pausa con bloqueo y reactivación (casos C-25 a C-29 del mantenimiento). Cada fallo hallado se corrigió con su prueba. Falta su uso en un proyecto real.

El 2026-11-03 se ejecutó la orden instalada en `/kit-cierre` desde bash, Windows PowerShell 5.1 y PowerShell 7 (en simulación sobre el propio kit). No se ha probado en un cierre real de un proyecto.

El 2026-11-03 se dividió, en una carpeta temporal, la historia de la memoria del propio kit tal como estaba antes de dividirla a mano (68 KB, 72 entradas): quedó en dos tramos de unos 37 y 28 KB y un índice de 4 KB, y una comprobación independiente (otro código, sin reutilizar el de la herramienta) halló las 72 entradas idénticas en los tramos. No se ha usado en un proyecto real.

El 2026-11-03 se ejecutó, sobre una copia temporal de un proyecto real con Git, el flujo completo: se registró su ubicación, se movió la carpeta, `ubicacion` dijo `MOVIDA` con la carpeta anterior, se ejecutó la orden de `mover_proyecto.py` que esa salida sugiere, se registró y quedó `IGUAL`; el proyecto original no varió. Con un proyecto real sin Git la salida fue `SIN_IDENTIDAD`, como debe. `retomar` se ejecutó con la orden tal como queda en el comando instalado sobre el propio kit y sobre un proyecto real. No se ha usado en una sesión real con `/kit-retomar` y `/kit-cierre`.

### Consumo e identidad por aplicación

`sesion.py consumo --aplicacion codex` consulta el registro del hilo identificado por el entorno, sin ejecutar cierre. Conserva avisos por ventana en el equipo. La cobertura Codex incorporada en 3.27.2 identifica el mismo hilo sin exigir tokens y verifica sus lecturas; si devuelve SIN_REGISTRO, se declara manualmente. Claude requiere un registro explícito de esta sesión mediante `--sesion`; no se elige el último por fecha. Consultas denegadas de GitHub o WSL se informan sin atribuir ausencia.

### Retoma con red prohibida

`sesion.py retomar --sin-red` omite la consulta remota de actualizaciones del kit, conserva la lectura local y los comandos instalados y declara GitHub sin comprobar. No sustituye el aislamiento de red del equipo ni autoriza otras conexiones.

La [base del proyecto y recepción de aportes](BASE_PROYECTO.md) se genera desde un plan aprobado con `base_proyecto.py`; simula primero y conserva archivos existentes. Su inventario calcula SHA-256 y contrasta un respaldo local sin tocar los originales.
