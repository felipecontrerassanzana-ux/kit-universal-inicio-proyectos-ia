# Verificador de proyecto

Recurso opcional con dos herramientas, `verificar_proyecto.py` y `reconocer_proyecto.py`. La primera comprueba, sin IA y sin gastar tokens, lo mecánico que el kit pide de un proyecto: que `AGENTS.md` lleve la línea de estado y quepa donde las aplicaciones lo leen, que la memoria tenga un estado vigente breve y no la contradigan los documentos de la raíz, que ningún registro histórico crezca sin dividirse, que no haya claves escritas y que los enlaces no estén rotos. Lo que exige juicio, como si una decisión está bien registrada o si el resumen es fiel, sigue siendo de la IA y de ti.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## Qué hace y qué no

Solo lee la carpeta que recibe y no escribe nada. No sigue enlaces simbólicos y salta `.git`, `node_modules` y los entornos virtuales. No ejecuta nada del proyecto. Un resultado sin hallazgos acredita que esas comprobaciones pasan; no acredita que el proyecto esté bien llevado ni que no haya otros secretos que los patrones no reconocen.

## Uso

```text
python verificar_proyecto.py RUTA_DEL_PROYECTO
python verificar_proyecto.py RUTA_DEL_PROYECTO --estricto
```

Cada hallazgo es un **ERROR** o un **AVISO**. El programa termina con código 0 si no hay errores, 1 si hay alguno (con `--estricto`, también si solo hay avisos) y 2 si la ruta no es una carpeta.

| Comprobación | Qué mira | Nivel |
|---|---|---|
| `reglas` | `AGENTS.md` existe, lleva la línea `Estado: EN_EJECUCION`, `PAUSADO`, `TERMINADO` o `POR_CONFIRMAR` entre sus primeras diez líneas y pesa menos de 32 KiB, que es lo que Codex lee de él | ERROR |
| `reglas` | `CLAUDE.md`, si existe, importa `AGENTS.md` con `@AGENTS.md` | AVISO |
| `marcadores` | `AGENTS.md`, `CLAUDE.md` e `INICIO_PROYECTO.md` no dejan escrito el marcador sin resolver de la ruta del kit | ERROR |
| `memoria` | Existe la memoria persistente (la que nombra la línea de estado en «Detalle en …» o, si no, `MEMORIA_PERSISTENTE.md`), tiene un apartado «Estado vigente» y este cabe en unos 10 KB | AVISO |
| `vigencia` | Un dato del estado vigente marcado `[vence AAAA-MM-DD]` con una fecha ya pasada, o con la fecha mal escrita: hay que volver a comprobarlo | AVISO |
| `versiones` | El `README`, el `ROADMAP`, las guías y los relevos de la raíz no declaran una versión («Versión: 1.2.3») distinta de la del estado vigente de la memoria. Es una pista: un historial de cambios también nombra versiones viejas; vale la memoria | AVISO |
| `registros` | Ningún archivo `.md` de historia, decisiones, changelog o bitácora pasa de unos 200 KB (regla 8 de `AHORRO_DE_CONTEXTO.md`) | AVISO |
| `secretos` | Ningún archivo de texto trae una clave privada, un token conocido o un valor asignado a «clave», «token» o «contraseña». El hallazgo dice el archivo y la línea, nunca el valor | ERROR |
| `credenciales` | Una carpeta o un archivo con nombre de credenciales (credencial, secreto, contraseña, token, clave, `.env`, llaves `.pem`) o está versionado en Git o no está ignorado y un `git add -A` lo subiría. Es por el nombre: el contenido lo revisa `secretos`. No cuentan los archivos de código y de documentación, ni `.env.example`. Sin Git no dice nada | AVISO |
| `enlaces` | Los enlaces relativos de los `.md` apuntan a archivos que existen. No comprueba anclas. Se informa un hallazgo por documento, con cuántos enlaces rotos tiene; si el documento está en una carpeta cuyo nombre indica historia o copias (`historico`, `archivo`, `congelado`…), es un corte congelado y el hallazgo es un AVISO | ERROR o AVISO |
| `bytes` | Lee los bytes de los archivos de texto y de los scripts: avisa si un archivo mezcla saltos de línea CRLF y LF, si un `.ps1` con caracteres que no son ASCII no lleva BOM UTF-8 (Windows PowerShell 5.1 lo lee mal) y si un `.cmd` o `.bat` tiene caracteres que no son ASCII o usa solo LF. Las carpetas históricas no se miran | AVISO |

## `reconocer_proyecto.py`

El reconocimiento previo de un proyecto, para `/kit-adoptar`, `/kit-recibir` y `/kit-revisar`. Genera por código un informe compacto en Markdown, de unos 4 a 10 KB aunque el proyecto tenga cientos de archivos, que la IA lee **antes** que nada para decidir qué leer entero, en vez de explorar la carpeta archivo por archivo.

```text
python reconocer_proyecto.py [RUTA_DEL_PROYECTO] [--kit RUTA_DEL_KIT] [--salida ARCHIVO.md]
python reconocer_proyecto.py RUTA_DE_LA_CARPETA --contenedor [--kit RUTA_DEL_KIT] [--salida ARCHIVO.md]
```

Sin `--salida`, escribe el informe en la salida estándar; con ella, el archivo debe quedar fuera del proyecto. Sin `--kit`, usa la ubicación guardada en `~/.kit-universal/ruta.txt` para saber qué versión del kit es la vigente. No escribe nada en el proyecto y sale con 2 si la ruta no es una carpeta.

El informe trae:

- **Carpeta**, en su primera línea: `CARPETA: UN_PROYECTO`; `CARPETA: CONTIENE_EL_KIT`, si la carpeta o una subcarpeta tiene `01_Inicio_Universal/` y `04_Recursos_Reutilizables/`; o `CARPETA: AGRUPA_PROYECTOS`, si dos o más subcarpetas tienen `AGENTS.md`, `CLAUDE.md`, `INICIO_PROYECTO.md` o Git propios, con sus nombres. En los dos últimos casos no reconoce nada más: un proyecto, una carpeta. `/kit-adoptar` y `/kit-recibir` lo usan para su comprobación inicial.
- **Resumen:** cantidad y tamaño de los archivos, por extensión, carpetas de primer nivel con su peso, los cinco archivos más pesados y las carpetas que suelen ser dependencias. En un repositorio Git cuenta solo lo que Git no ignora, y dice cuántos archivos ignorados dejó fuera.
- **Git:** rama, último commit, cambios sin guardar y remotos, sin credenciales. No hace `git fetch`, y lo dice.
- **Archivos del kit:** `AGENTS.md` con su línea de estado, `CLAUDE.md`, `INICIO_PROYECTO.md`, la memoria persistente con el tamaño de su estado vigente y la versión del kit que declara, decisiones, bitácora, changelog e historia. De ahí deduce la situación para adoptar, (a), (b) o (c), marcada como heurística. Las copias dentro de carpetas históricas no cuentan como el archivo vigente.
- **Documentos:** cuántos `.md` vigentes hay y el esquema (encabezados de nivel 1 y 2) de los más pesados. Los de carpetas históricas se cuentan aparte y no se esquematizan.
- **Hallazgos mecánicos:** lo que da `verificar_proyecto.py`, con los enlaces rotos de las carpetas históricas resumidos en una línea; documentos que ningún otro enlaza, nombres que sugieren copias o versiones sustituidas y rutas absolutas de un equipo escritas en los archivos, que se rompen si la carpeta se mueve.

**Lo que no hace.** No comprende el contenido, no detecta contradicciones entre documentos ni decide qué es vigente: lo marcado como heurística es una pista que se confirma leyendo. La lectura de lo vigente sigue siendo de la IA.

**Tablero de una carpeta que agrupa proyectos.** Con `--contenedor`, en vez del informe de un proyecto, entrega una tabla con una fila por proyecto (cada subcarpeta con `AGENTS.md`, `CLAUDE.md`, `INICIO_PROYECTO.md` o Git propios; la carpeta del kit no cuenta): el estado de su línea de estado, la versión del kit que declara y si está atrasada, los cambios sin guardar con los días del más viejo, si tiene el bloqueo de escritura de una pausa y cuántos errores y avisos da `verificar_proyecto.py`. Se mide de nuevo cada vez, así que no queda desfasado como un corte escrito a mano. Los días salen de la fecha de modificación de los archivos cambiados: son una pista. Sale con 2 si la carpeta no contiene proyectos.

## `comparar_reglas.py`

Lo mecánico de una adopción, para `/kit-adoptar`: en vez de leer enteros los componentes 04 y 05 y el CHANGELOG del kit, la IA lee qué cambió.

```text
python comparar_reglas.py [RUTA_DEL_PROYECTO] [--kit RUTA_DEL_KIT] [--desde VERSION] [--sin-changelog]
```

- Compara cada regla del bloque de la [plantilla breve](../../Plantillas/11_AGENTS_BREVE.md) vigente con las líneas del `AGENTS.md` del proyecto, por las palabras que comparten, y las clasifica en iguales o casi, parecidas con cambios (muestra las dos redacciones) y sin equivalente. Lista aparte las líneas del proyecto que no se parecen a ninguna regla del kit: son propias y se conservan.
- Lee la versión del kit que declara la memoria, o la de `--desde`, y extrae sin cambiar su texto las entradas de `CHANGELOG.md` y `Documentos/CHANGELOG_ANTERIOR.md` entre esa versión y la vigente, más «Sin publicar». Si el proyecto no declara versión, lo dice: es el caso (b) de la adopción.
- Solo lee. El parecido es una heurística: lo que marca se confirma leyendo esas líneas.

El 2026-11-03 se ejecutó en solo lectura sobre un proyecto real: 44 reglas de la plantilla, 25 iguales, 10 cambiadas, 9 sin equivalente y 22 líneas propias; desde la 3.0.0, el extracto del CHANGELOG fue de 27 KB, frente a los 131 KB de los dos archivos.

## Límites conocidos

- Los patrones de secretos son una red gruesa: encuentran formatos conocidos y asignaciones evidentes, no cualquier secreto. Un valor sin letras y números mezclados, o escrito con otro formato, pasa.
- Un archivo de registro se reconoce por su nombre. Uno con otro nombre no se mide.
- La memoria es la que nombra la línea de estado de `AGENTS.md` en «Detalle en …», como hace `estado_proyecto.py`; si no la nombra o la ruta no existe, se busca `MEMORIA_PERSISTENTE.md`, el nombre que fija el componente 03, fuera de las carpetas históricas. Lo hacen `verificar_proyecto.py`, `reconocer_proyecto.py` (incluido el tablero) y `comparar_reglas.py`.
- Una carpeta se reconoce como histórica solo por su nombre. Una con otro nombre se trata como vigente.
- La versión del kit que declara la memoria se lee de una frase como «versión del kit 3.5.0», «kit 3.5.0», «Kit: 3.5.0» o «**Kit:** 3.5.0»; con otra redacción, el informe dice que no la declara.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

`test_verificar_proyecto.py` tiene cincuenta y cuatro casos sobre carpetas temporales sintéticas: proyecto sano, reglas ausentes, sin línea de estado y con encabezado antes de ella, tope de Codex, `CLAUDE.md` sin importar, marcador de ruta, memoria ausente, sin estado vigente y demasiado grande, historia fuera del apartado, registro grande, secreto sin mostrar su valor, valor de relleno, enlaces rotos y válidos, bloques de código y carpetas excluidas, que no escribe nada, los enlaces rotos de una carpeta histórica como aviso, un hallazgo por documento, los enlaces que empiezan con barra los secretos en carpetas históricas, que siguen siendo error, y las credenciales: carpeta versionada, sin ignorar, ignorada, nombres que no lo son y sin Git. `test_comparar_reglas.py` tiene cinco: la clasificación en iguales, cambiadas, ausentes y propias, el extracto del CHANGELOG desde la versión de la memoria y desde una anterior a la 3.0.0, el proyecto al día y sin versión, y la orden con sus errores. `test_reconocer_proyecto.py` tiene veinte: la línea de carpeta (un proyecto, una que contiene el kit, una que agrupa proyectos y una con una sola subcarpeta con reglas), secciones del informe, las situaciones (a), (b) y (c) y la comparación de versiones como números, tamaño acotado con 150 documentos, secretos sin mostrar su valor, rutas absolutas, copias y documentos sin enlazar, carpetas históricas, resumen de Git con credenciales ocultas, lo que Git ignora, que no escribe nada y la salida dentro y fuera del proyecto.

El 2026-11-03 se ejecutó sobre el propio kit, sobre el proyecto de ensayo del banco de pruebas y, solo en lectura, sobre seis proyectos reales de la misma carpeta. Esa corrida mostró un problema que las pruebas sintéticas no habían mostrado: cientos de enlaces rotos por diseño dentro de carpetas históricas se informaban como errores y la memoria de una carpeta histórica se tomaba por la vigente; ya no. Con esos seis, el informe pesó entre 4 y 9,5 KB y tardó entre 1 y 9 segundos; el verificador no encontró secretos en ninguno. No se ha medido cuántos tokens ahorra ni se han usado los comandos con él en una adopción real.
