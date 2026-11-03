# Borrador: qué procesos del kit son mecánicos y pueden ser código

Evaluación del 2026-11-03, volátil. Pasa a un documento final cuando esté confirmada. Pregunta de fondo (Felipe): qué de lo que hoy hace la IA se puede generar en el mismo equipo, por código, sin gastar tokens, para que la IA lea el resultado y ponga el juicio. Se leyeron los diez comandos y las reglas de ahorro de contexto. Lo que sigue clasifica cada paso por lo que **comprueba o transcribe** (mecánico) frente a lo que **decide, interpreta o redacta** (juicio).

## Criterio

Un paso es mecánico si su resultado se puede comprobar sin interpretar: lee un valor, compara dos cosas, copia un archivo con campos que rellenar, suma, ordena, verifica una condición. Es de juicio si hay que comprender un contenido, decidir qué importa, redactar o contrastar contradicciones entre documentos. Lo mecánico va a código; el código entrega un informe corto, y la IA lo lee. El resultado sigue pasando por la persona.

## Por comando

| Comando | Pasos mecánicos | Pasos de juicio | Estado |
|---|---|---|---|
| `/kit-retomar` | Leer la línea de estado y el estado vigente; Git (rama, cambios, commits por subir, últimos commits); tamaño de los documentos; si el proyecto está pausado; si cambió de carpeta | Comparar el corte con los archivos reales y contrastar el encargo con las acciones registradas; informar y proponer | **En código** (`sesion.py retomar` y `ubicacion`, MK-131) |
| `/kit-cierre` | Revisar qué cambió; línea de la bitácora con la hora; verificar el cierre (fecha en el estado vigente, línea de bitácora, Git limpio, nada sin subir) | Reemplazar el estado vigente y pasar lo fechado a la historia; registrar cada cambio donde corresponde; mensaje del commit | **En código**: bitácora (MK-125) y verificación (`sesion.py cierre`, MK-131) |
| `/kit-pausar` | Poner la línea de estado; **fusionar o copiar la regla de bloqueo en `.claude/settings.json`** (un JSON que puede existir) | Redactar el acta y el estado de la pausa, decidir qué quedó a medias | Candidato: el bloqueo (RK-76) |
| `/kit-reactivar` | Comprobar que está pausado; qué cambió desde el corte; si existe el bloqueo | Acordar el alcance; registrar la decisión | Cubierto por la lectura de `retomar` |
| `/kit-iniciar` | Crear `AGENTS.md` desde la plantilla breve con la línea de estado rellenada, y el `CLAUDE.md` de respaldo, que son texto fijo | El diagnóstico, la matriz, el contenido de la memoria y de `INICIO_PROYECTO.md` | Candidato parcial (RK-77) |
| `/kit-adoptar` | Reconocer el proyecto; reemplazar el marcador sin resolver de la ruta del kit; poner la línea de estado | La tabla de qué cumple y qué falta; conservar las reglas propias; resolver contradicciones | Reconocimiento en código (MK-128); el resto, candidato (RK-77) |
| `/kit-recibir` | Inventario y reconocimiento | El informe de recepción y sus contradicciones | **En código** (inventario, MK-045; reconocimiento, MK-128) |
| `/kit-revisar` | Inventario y reconocimiento | Leer lo vigente, mapa del proyecto, diferencias entre documentos y entregables | **En código** la parte mecánica |
| `/kit-redactar` | Revisión automática de la redacción | Esquema, redacción, contraste con fuentes | **En código** la parte mecánica (revisión de redacción) |
| `/kit-informe` | Revisión de redacción; generar el PDF | Todo lo demás | **En código** la parte mecánica |

## Transversales

| Proceso | Estado |
|---|---|
| Dividir un registro grande (regla 8) | En código (`dividir_registro.py`, MK-126) |
| Mover un proyecto de carpeta y rehacer sus rutas | En código (`mover_proyecto.py`, MK-130) |
| Saber si un proyecto cambió de lugar | En código (`sesion.py ubicacion`, MK-131), por la huella de su primer commit y un registro del equipo |
| Comprobar enlaces, secretos, tamaños, línea de estado | En código (`verificar_proyecto.py`, MK-123) |
| Instalar los comandos y las herramientas; accesos directos; tiempo por proyecto | En código (instalador, `accesos_directos.ps1`, `tiempo_por_proyecto.py`) |
| Medir el costo de un comando (regla 7) | No es posible desde fuera de la aplicación: `/context` y `/usage` solo existen dentro de ella |

## Del mantenimiento del kit (no se comparte)

En esta sesión, cada unidad de trabajo del mantenimiento obligó a editar entre siete y diez archivos con el mismo patrón: la entrada del registro de mejoras y su línea en el índice, el CHANGELOG, la memoria, la bitácora, la historia, el roadmap y las versiones. Se hizo con un script nuevo por unidad, escrito por la IA, y varias veces falló por errores de formato y hubo que rehacerlo. Es el mayor gasto de tokens de este mantenimiento y es plantilla pura:

- Una herramienta que reciba los datos de la unidad (identificador, título, problema, regla, brecha, cambio, archivos, línea de CHANGELOG y su tipo) y escriba todos los lugares con su formato (RK-78).
- Una que publique una versión: convertir «Sin publicar», cambiar la versión en el README, el manual y las cabeceras que la citan, y reinstalar los comandos (RK-78).

## Candidatos, por valor

| Candidato | Valor | Esfuerzo | Riesgo | Registro |
|---|---|---|---|---|
| Registrar una unidad y publicar una versión en el mantenimiento | Alto para el mantenimiento: es lo que más tokens y errores costó | Medio | Bajo: formatos conocidos y comprobables con el comprobador | RK-78 |
| Bloqueo de la pausa: copiar o fusionar la regla en `.claude/settings.json` y retirarla | Medio: poco frecuente, pero la IA fusiona un JSON a mano y puede dañarlo | Bajo | Bajo con copia previa y comprobación de que el JSON sigue siendo válido | RK-76 |
| Crear `AGENTS.md`, `CLAUDE.md` y el marcador de estado al iniciar o adoptar | Medio-bajo: una vez por proyecto | Bajo | Bajo; la IA sigue decidiendo el contenido | RK-77 |

## Lo que no conviene pasar a código

El diagnóstico y la propuesta de un proyecto, el estado vigente de la memoria, las decisiones y sus motivos, el contraste entre documentos, la redacción y la revisión integral: son juicio. Un código puede preparar el terreno (el reconocimiento, el inventario, las verificaciones) pero un informe generado por código no comprende el contenido y sus heurísticas pueden equivocarse; por eso la IA lo lee como pista y confirma lo importante.

## Sin medir

Cuántos tokens se ahorran con cada pieza no está medido. Se mediría con el procedimiento de la regla 7 de `AHORRO_DE_CONTEXTO.md`, antes y después, en una sesión real.

## Lectura fija por comando (medición del 2026-11-03)

Suma de los documentos `.md` del kit que el texto de cada comando cita, por su tamaño en disco. Son cotas superiores: algunas lecturas son condicionales (por ejemplo, del CHANGELOG solo se leen las entradas entre dos versiones). Los tokens son una estimación de 3,5 caracteres por token, no una medición; la real se haría con `/context` y el procedimiento de la regla 7 de `AHORRO_DE_CONTEXTO.md`.

| Comando | Documentos citados | Tokens aprox. | Lo más pesado |
|---|---|---|---|
| `/kit-adoptar` | 121 KB | ~35k | CHANGELOG, README, estructura de carpetas, perfiles de aplicación, componentes 04 y 05 |
| `/kit-iniciar` | 68 KB | ~20k | estructura de carpetas, perfiles, iniciador, plantilla breve |
| `/kit-recibir` | 44 KB | ~13k | estructura de carpetas, perfiles |
| `/kit-informe` | 25 KB | ~7k | método de narrativa |
| `/kit-redactar` | 20 KB | ~6k | método de narrativa |
| `/kit-pausar`, `/kit-reactivar`, `/kit-retomar` | de 11 a 12 KB | ~3,4k | el componente 06 u 08, y `MODELOS.md` |
| `/kit-cierre`, `/kit-revisar` | 5 KB | ~1,3k | `MODELOS.md`, que solo se consulta si el modelo no corresponde |

Tamaño del material: núcleo, 9 documentos y 128 KB; métodos transversales, 9 y 82 KB; módulos especializados, 18 y 216 KB. El documento más pesado es el anexo de copia y coordinación del módulo de migración (50 KB), seguido de la plantilla de reglas del componente 05 (30 KB) y la plantilla de memoria del componente 04 (25 KB).

Lectura: la carga que queda no es mecánica sino de reglas que la IA debe leer. Lo mecánico que se puede agregar es una herramienta que extraiga una sección por su encabezado; decidir qué secciones necesita cada comando es juicio y es el objeto del análisis profundo (RK-79).
