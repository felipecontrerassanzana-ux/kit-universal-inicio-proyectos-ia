# Borrador: qué procesos del kit son mecánicos y pueden ser código

> **Estado: aplicado** · origen: RK-79 · lo confirmado pasó a MK-134 y MK-135 (versión 3.11.0); lo que queda está en el roadmap (RK-77 y RK-85). Se lee como historia.

Evaluación del 2026-11-03, volátil. Pasa a un documento final cuando esté confirmada. Pregunta de fondo (el responsable): qué de lo que hoy hace la IA se puede generar en el mismo equipo, por código, sin gastar tokens, para que la IA lea el resultado y ponga el juicio. Se leyeron los diez comandos y las reglas de ahorro de contexto. Lo que sigue clasifica cada paso por lo que **comprueba o transcribe** (mecánico) frente a lo que **decide, interpreta o redacta** (juicio).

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

## Análisis profundo del kit (RK-79), 2026-11-03

Encargo del responsable: analizar el kit completo (núcleo, métodos y módulos) para ver qué puede pasar a Python, para gastar menos tokens o mejorar la operativa. Aprobó hacer el registro, el contador de consumo y los arreglos chicos (MK-134). Quitar reglas repetidas es decisión suya; opinión dada en el chat: casi toda la repetición sobra, salvo la plantilla breve 11 y el bloque copiable del componente 05, que tienen motivo.

### Cobertura

Leído entero: los diez comandos; los componentes 00, 01, 02, 04, 05, 06, 07, 08 y la plantilla 11; los nueve métodos; los dieciocho documentos de los seis módulos. Del componente 03 (22 KB), los encabezados y el peso de cada sección; no se leyó entero. Medido por código: el peso de cada sección del núcleo y de los adaptadores, las frases repetidas y los párrafos parecidos en 69 documentos, y el consumo real de 55 sesiones de Claude Code del equipo.

### Medido con los registros de Claude Code (`consumo_por_proyecto.py`)

Mediana por comando, sobre 13 proyectos y 55 sesiones del 2026-10-12 al 2026-11-03. «Lo que sumó» es cuánto creció el contexto hasta lo que el comando entregó antes del siguiente mensaje de la persona.

| Comando | Veces | Contexto al empezar | Lo que sumó hasta su primera respuesta | Tramo completo: respuestas |
|---|---|---|---|---|
| `/kit-retomar` | 25 | 48k | 13k | 33 |
| `/kit-recibir` | 4 | 48k | 86k | 10 |
| `/kit-redactar` | 4 | 109k | 28k | 25 |
| `/kit-adoptar` | 23 | 558k | 15k | 21 |
| `/kit-iniciar` | 2 | 47k | 8k (etapa 0: pregunta) | 124 |
| `/kit-cierre` | 25 | 180k | 4k | 4 |

- Una sesión parte con unos 48k tokens antes de leer el proyecto; los archivos del kit que se cargan solos son unos 5k y el resto es de la aplicación (herramientas, conectores, skills).
- **Lo que más gasta no es leer el kit, sino seguir en conversaciones largas.** `/kit-adoptar` se invocó con una mediana de 558k tokens de contexto ya cargados: casi todas las adopciones se hicieron dentro de sesiones largas, donde cada respuesta relee todo. Trece de las veintiuna sesiones del mantenimiento llegaron a 150k de contexto. Una sola sesión de un proyecto procesó 502 M de tokens de entrada en 1.021 respuestas. Confirma RK-44 con datos: el ahorro mayor es `/clear` entre tareas.
- `/kit-recibir` es el comando con más lectura propia (86k hasta su informe), y `/kit-retomar` el más barato (13k).
- Cota de lectura que citan los comandos, por tamaño en disco: `/kit-iniciar` unos 160 KB (el iniciador manda leer los componentes 01 a 08 enteros, 126 KB, más README, CHANGELOG e índices); `/kit-adoptar` unos 121 KB, con documentos leídos enteros de los que usa una sección (P-02 son 4,7 de los 17 KB de perfiles; los nombres son 2,3 de los 22 KB del componente 03).

### Repeticiones

Medidas por código: las frases idénticas de 80 o más caracteres suman 19,5 KB en 69 documentos; los párrafos parecidos (35 % o más de secuencias de cinco palabras compartidas) suman 26 KB de 396, cerca de un 7 %. La repetición literal es poca; lo que abunda es la misma regla dicha con otras palabras, que solo se encuentra leyendo.

Literales o casi:

1. Componente 05: «Reglas obligatorias», «Primera respuesta», «Continuidad y autoridad» y «Organización propia y evolutiva» (unos 5 KB) repiten su propio bloque, que dice ser el único completo.
2. Prompt 01 e iniciador 00: dos versiones del mismo arranque; el 00 manda leer también el 01.
3. Método de narrativa, «Regla transversal de generación y mantenimiento documental»: copia palabra por palabra una regla del bloque. Método de diagramas, primer párrafo de «Representaciones según necesidad y alcance»: también.
4. Índice de módulos, «Selección desde el propósito»: copia un párrafo del prompt 01. La frase «El núcleo y métodos transversales pueden bastar…» y la siguiente están en seis lugares.
5. Los seis módulos terminan con los mismos bloques: «La continuidad de este módulo usa la MP única…», el cierre de «Conducción entre unidades», los dos primeros párrafos de «Organización documental del módulo» y el último de «Alcance y aceptación adaptados» (unos 1,8 KB por módulo). El índice de módulos ya dice todo eso una vez, en «Acuerdo de trabajo por módulo» y «Memoria compartida».
6. Módulo de migración: el último párrafo del anexo es idéntico a uno del bloque del iniciador de traspaso, y varios párrafos del bloque reescriben secciones del anexo.
7. Comandos: el párrafo del nivel de modelo está en los diez; la comprobación de carpeta única y «Lo que propongas o escribas», en tres.

Conceptuales (la misma regla, reescrita):

8. Checklist 07 (19 KB): reescribe como casillas el bloque de reglas y el protocolo 04.
9. Método de capacidades, «Recorrido común» y «Conducción de principio a fin»: repiten el orden de lectura del iniciador y la regla de conducción del bloque.
10. Método de organización, «Memoria contundente» y «Actualizar el corte»: repiten el protocolo 04.
11. Crear `AGENTS.md` breve, `CLAUDE.md` de P-02, CHANGELOG y Git: en `kit-iniciar`, en el iniciador y en el bloque.

Deliberadas: la plantilla breve 11 y el bloque del componente 05.

### Qué más se puede pasar a código

Además de lo hecho en MK-134 (contador, `sesion.py estado` y `bloqueo`, memoria por la línea de estado y carpeta en el reconocimiento):

| Candidato | Qué resuelve | Valor | Registro |
|---|---|---|---|
| Consumo de la sesión al cerrar: `/kit-cierre` ejecuta el contador sobre la sesión en curso y dice su contexto y su entrada procesada | La recomendación de `/clear` pasa de regla a dato, que es lo que más ahorra | Alto, esfuerzo bajo | RK-80 |
| `leer_seccion.py` y comandos que citan secciones, con medición antes y después | Unos 9k tokens por adopción y 15k por inicio (estimado) | Medio | RK-81 |
| Comparador de reglas para adoptar y extracto del CHANGELOG entre versiones; etiquetas de Git al publicar una versión del kit, que hoy no tiene ninguna | Evita leer 55 KB de plantillas y 35 KB de CHANGELOG en cada adopción | Medio | RK-82 |
| Detector de repeticiones en el comprobador del kit (los prototipos de esta sesión) | Que una copia nueva de una regla se vea al integrar | Medio para el mantenimiento | RK-83 |
| Saltos de línea y BOM en el verificador de proyecto | Trampa conocida del método de capacidades; se reprodujo en esta sesión al reescribir archivos con Python en Windows | Bajo-medio | RK-84 |
| Preámbulo de los comandos generado desde una sola fuente por `instalar.py` | Diez copias del párrafo del nivel de modelo | Bajo: solo mantenimiento | RK-85 |
| Base del proyecto al iniciar o adoptar | Texto fijo con campos | Bajo | RK-77 |

Lo que no conviene pasar a código, confirmado al leer los módulos: los módulos son método (criterios de juicio, contraste y aceptación), no pasos mecánicos. Lo mecánico que tienen ya está en código: inventario y contraste origen-destino (`inventario_traspaso.py`), núcleo recuperable de Windows, revisión de redacción y generador de PDF.

### Plan propuesto, en orden

1. RK-80, el consumo de la sesión al cerrar: es lo que más ahorra según los datos.
2. Decisión del responsable sobre las repeticiones 1 a 11: quitarlas es cambiar el núcleo y va en una versión MENOR. El orden sugerido: primero lo que leen los comandos (01, 07, las secciones del 05, el bloque repetido de los módulos), porque además ahorra tokens; después lo conceptual.
3. RK-81 y RK-82, midiendo una adopción y un inicio reales con el contador antes y después.
4. RK-83 a RK-85, de mantenimiento.

### Aplicado (MK-135, versión 3.11.0)

El responsable aprobó el plan el 2026-11-03 («integra 158, haz lo demás»). Hechos RK-80, RK-81, RK-82 y RK-86: consumo de la sesión en `/kit-cierre`, `leer_seccion.py`, `comparar_reglas.py`, bloque de reglas completo, arranque único y repeticiones literales reemplazadas por remisiones. Lectura citada por tamaño en disco: `/kit-iniciar` de 202 a 140 KB; `/kit-adoptar`, caso (c) desde la 3.0.0, de 143 a 86 KB. Pendiente: medir ambos en una sesión real con el contador; RK-83 a RK-85 y RK-77 siguen en el roadmap. El checklist 07 conserva su contenido: reformular reglas como casillas es su función.
