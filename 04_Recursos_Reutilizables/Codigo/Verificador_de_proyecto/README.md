# Verificador de proyecto

Recurso opcional. Comprueba, sin IA y sin gastar tokens, lo mecánico que el kit pide de un proyecto: que `AGENTS.md` lleve la línea de estado y quepa donde las aplicaciones lo leen, que la memoria tenga un estado vigente breve, que ningún registro histórico crezca sin dividirse, que no haya claves escritas y que los enlaces no estén rotos. Lo que exige juicio, como si una decisión está bien registrada o si el resumen es fiel, sigue siendo de la IA y de ti.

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
| `enlaces` | Los enlaces relativos de los `.md` apuntan a archivos que existen. No comprueba anclas | ERROR |

## Límites conocidos

- Los patrones de secretos son una red gruesa: encuentran formatos conocidos y asignaciones evidentes, no cualquier secreto. Un valor sin letras y números mezclados, o escrito con otro formato, pasa.
- Un archivo de registro se reconoce por su nombre. Uno con otro nombre no se mide.
- La memoria se busca por su nombre exacto, `MEMORIA_PERSISTENTE.md`, como fija el componente 03.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

Dieciséis casos sobre carpetas temporales sintéticas: proyecto sano, reglas ausentes, sin línea de estado y con encabezado antes de ella, tope de Codex, `CLAUDE.md` sin importar, marcador de ruta, memoria ausente, sin estado vigente y demasiado grande, historia fuera del apartado, registro grande, secreto sin mostrar su valor, valor de relleno, enlaces rotos y válidos, bloques de código y carpetas excluidas, y que no escribe nada.

El 2026-11-03 se ejecutó sobre el propio kit (sin errores y dos avisos: no tiene `MEMORIA_PERSISTENTE.md` con ese nombre y `CHANGELOG_ANTERIOR.md` pesa 93 KB) y sobre el proyecto de ensayo del banco de pruebas. No se ha probado en un proyecto real.
