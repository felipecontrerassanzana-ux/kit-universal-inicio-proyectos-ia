# Registro de mejoras del kit — desde MK-111, 2026-11-02 en adelante

Tramo del [registro de mejoras](../REGISTRO_MEJORAS_KIT.md). La entrada más reciente va primero.

## MK-112 — versión 3.6.1: iniciador al día y lectura según el tamaño en el núcleo · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| El iniciador estaba escrito en el estilo denso anterior a MK-068, repetía párrafos del componente 01 y no recogía la 3.4.0 (lectura según el tamaño), la 3.5.0 (`ruta.txt`) ni la 3.6.0 (Git); el iniciador, el componente 01, el README del núcleo y el método general mandaban leer los componentes 01 a 08 «íntegros», unos 150 KB, contra el bloque de reglas | Bloque de reglas: lectura según el tamaño y Git como requisito; plantilla breve y perfil P-02 | Lo que `/kit-iniciar` aplicaba quedaba detrás de las reglas vigentes, y lo que no estaba en el iniciador solo llegaba por el comando, no a quien lo usa sin comandos | Iniciador en ocho pasos numerados para la IA, sin quitar ninguna regla: reglas de trabajo, modalidad, comprobación de la carpeta (un solo proyecto, Git), etapa 0, lectura según el tamaño con cobertura informada, selección, diagnóstico y primera organización. «Íntegros» corregido en los cuatro documentos. Versión 3.6.1 | `00_INICIADOR_PARA_ORQUESTADOR.md`, `01_PROMPT_INICIO_UNIVERSAL.md`, `01_Inicio_Universal/README.md`, `CAPACIDADES_Y_METODO_GENERAL.md`, README, manual, módulo de migración y perfiles (versión de referencia) |

Por indicación de Felipe: «si hay mejoras sustanciales hazlas, porque es parte del motor». El nombre del archivo se conserva porque lo usan `/kit-iniciar` e `instalar.py`. Comprobado: cada regla del iniciador anterior se buscó en el nuevo y las que faltaban en el primer borrador se añadieron; enlaces sin rotos. No comprobado: el iniciador en uso; `/kit-iniciar` no se ha usado en un proyecto real (RK-07).

## MK-111 — registro de mejoras en índice y tramos, y roadmap solo con lo vigente · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| `REGISTRO_MEJORAS_KIT.md` pesaba 249 KB en un solo archivo, y el roadmap cargaba la tabla de mejoras cerradas, de modo que consultar el mantenimiento costaba más de lo necesario (RK-45) | Ahorro de contexto: leer según el tamaño (MK-089, MK-090) | Un registro que solo crece no tenía forma de leerse por partes | El registro pasa a ser un índice de una línea por sección (10 KB) y el texto se traslada sin cambios a seis tramos de 30 a 57 KB en `Registro_mejoras/`, más este, que se abre porque el último ya pasaba de 40 KB. El índice dice cómo se busca y dónde va una entrada nueva. Las mejoras cerradas del roadmap pasan a `ROADMAP_CERRADAS.md` y el roadmap queda con lo vigente | `REGISTRO_MEJORAS_KIT.md`, `Registro_mejoras/`, `ROADMAP_KIT.md`, `ROADMAP_CERRADAS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `AGENTS.md` |

Por indicación de Felipe, con la condición de no perder contexto. Comprobado con scripts: las 119 secciones del archivo único están cada una, íntegra y una sola vez, en algún tramo; los 45 enlaces del CHANGELOG que apuntaban a una entrada ahora apuntan a su tramo, y se ajustaron cinco rutas relativas de un tramo que quedó un nivel más abajo; un recorrido de los enlaces relativos y anclas de todos los `.md` dio 0 rotos antes y después. El cálculo de anclas imita el de GitHub y no se comprobó en GitHub. MK-065 quedó al final de su tramo, donde estaba en el archivo único.
