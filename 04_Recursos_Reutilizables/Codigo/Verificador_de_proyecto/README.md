# Verificador de proyecto

Recurso opcional con dos herramientas, `verificar_proyecto.py` y `reconocer_proyecto.py`. La primera comprueba, sin IA y sin gastar tokens, lo mecánico que el kit pide de un proyecto: que `AGENTS.md` lleve la línea de estado y quepa donde las aplicaciones lo leen, que la memoria tenga un estado vigente breve, que ningún registro histórico crezca sin dividirse, que no haya claves escritas y que los enlaces no estén rotos. Lo que exige juicio, como si una decisión está bien registrada o si el resumen es fiel, sigue siendo de la IA y de ti.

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
| `memoria` | Existe `MEMORIA_PERSISTENTE.md`, tiene un apartado «Estado vigente» y este cabe en unos 4 KB | AVISO |
| `registros` | Ningún archivo `.md` de historia, decisiones, changelog o bitácora pasa de unos 60 KB (regla 8 de `AHORRO_DE_CONTEXTO.md`) | AVISO |
| `secretos` | Ningún archivo de texto trae una clave privada, un token conocido o un valor asignado a «clave», «token» o «contraseña». El hallazgo dice el archivo y la línea, nunca el valor | ERROR |
| `enlaces` | Los enlaces relativos de los `.md` apuntan a archivos que existen. No comprueba anclas. Se informa un hallazgo por documento, con cuántos enlaces rotos tiene; si el documento está en una carpeta cuyo nombre indica historia o copias (`historico`, `archivo`, `congelado`…), es un corte congelado y el hallazgo es un AVISO | ERROR o AVISO |

## `reconocer_proyecto.py`

El reconocimiento previo de un proyecto, para `/kit-adoptar`, `/kit-recibir` y `/kit-revisar`. Genera por código un informe compacto en Markdown, de unos 4 a 10 KB aunque el proyecto tenga cientos de archivos, que la IA lee **antes** que nada para decidir qué leer entero, en vez de explorar la carpeta archivo por archivo.

```text
python reconocer_proyecto.py [RUTA_DEL_PROYECTO] [--kit RUTA_DEL_KIT] [--salida ARCHIVO.md]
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

## Límites conocidos

- Los patrones de secretos son una red gruesa: encuentran formatos conocidos y asignaciones evidentes, no cualquier secreto. Un valor sin letras y números mezclados, o escrito con otro formato, pasa.
- Un archivo de registro se reconoce por su nombre. Uno con otro nombre no se mide.
- La memoria se busca por su nombre exacto, `MEMORIA_PERSISTENTE.md`, como fija el componente 03, fuera de las carpetas históricas.
- Una carpeta se reconoce como histórica solo por su nombre. Una con otro nombre se trata como vigente.
- La versión del kit que declara la memoria se lee de una frase como «versión del kit 3.5.0» o «kit 3.5.0»; con otra redacción, el informe dice que no la declara.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

`test_verificar_proyecto.py` tiene veinte casos sobre carpetas temporales sintéticas: proyecto sano, reglas ausentes, sin línea de estado y con encabezado antes de ella, tope de Codex, `CLAUDE.md` sin importar, marcador de ruta, memoria ausente, sin estado vigente y demasiado grande, historia fuera del apartado, registro grande, secreto sin mostrar su valor, valor de relleno, enlaces rotos y válidos, bloques de código y carpetas excluidas, que no escribe nada, los enlaces rotos de una carpeta histórica como aviso, un hallazgo por documento, los enlaces que empiezan con barra y los secretos en carpetas históricas, que siguen siendo error. `test_reconocer_proyecto.py` tiene veinte: la línea de carpeta (un proyecto, una que contiene el kit, una que agrupa proyectos y una con una sola subcarpeta con reglas), secciones del informe, las situaciones (a), (b) y (c) y la comparación de versiones como números, tamaño acotado con 150 documentos, secretos sin mostrar su valor, rutas absolutas, copias y documentos sin enlazar, carpetas históricas, resumen de Git con credenciales ocultas, lo que Git ignora, que no escribe nada y la salida dentro y fuera del proyecto.

El 2026-11-03 se ejecutó sobre el propio kit, sobre el proyecto de ensayo del banco de pruebas y, solo en lectura, sobre seis proyectos reales de la misma carpeta. Esa corrida mostró un problema que las pruebas sintéticas no habían mostrado: cientos de enlaces rotos por diseño dentro de carpetas históricas se informaban como errores y la memoria de una carpeta histórica se tomaba por la vigente; ya no. Con esos seis, el informe pesó entre 4 y 9,5 KB y tardó entre 1 y 9 segundos; el verificador no encontró secretos en ninguno. No se ha medido cuántos tokens ahorra ni se han usado los comandos con él en una adopción real.
