# Registro de mejoras del kit — desde MK-111, 2026-11-02 en adelante

Tramo del [registro de mejoras](../REGISTRO_MEJORAS_KIT.md). La entrada más reciente va primero.

## MK-111 — registro de mejoras en índice y tramos, y roadmap solo con lo vigente · 2026-11-02

| Problema | Regla existente | Brecha | Cambio | Archivos |
|---|---|---|---|---|
| `REGISTRO_MEJORAS_KIT.md` pesaba 249 KB en un solo archivo, y el roadmap cargaba la tabla de mejoras cerradas, de modo que consultar el mantenimiento costaba más de lo necesario (RK-45) | Ahorro de contexto: leer según el tamaño (MK-089, MK-090) | Un registro que solo crece no tenía forma de leerse por partes | El registro pasa a ser un índice de una línea por sección (10 KB) y el texto se traslada sin cambios a seis tramos de 30 a 57 KB en `Registro_mejoras/`, más este, que se abre porque el último ya pasaba de 40 KB. El índice dice cómo se busca y dónde va una entrada nueva. Las mejoras cerradas del roadmap pasan a `ROADMAP_CERRADAS.md` y el roadmap queda con lo vigente | `REGISTRO_MEJORAS_KIT.md`, `Registro_mejoras/`, `ROADMAP_KIT.md`, `ROADMAP_CERRADAS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `AGENTS.md` |

Por indicación de Felipe, con la condición de no perder contexto. Comprobado con scripts: las 119 secciones del archivo único están cada una, íntegra y una sola vez, en algún tramo; los 45 enlaces del CHANGELOG que apuntaban a una entrada ahora apuntan a su tramo, y se ajustaron cinco rutas relativas de un tramo que quedó un nivel más abajo; un recorrido de los enlaces relativos y anclas de todos los `.md` dio 0 rotos antes y después. El cálculo de anclas imita el de GitHub y no se comprobó en GitHub. MK-065 quedó al final de su tramo, donde estaba en el archivo único.
