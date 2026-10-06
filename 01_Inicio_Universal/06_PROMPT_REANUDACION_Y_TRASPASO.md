# Reanudación y traspaso entre IAs

## Prompt de reanudación

```text
Retoma el proyecto desde sus archivos, no desde supuestos del chat. Lee el orden
de INICIO_PROYECTO.md, verifica la memoria persistente contra el árbol físico,
revisa decisiones, riesgos y autorizaciones. Repite pruebas cuando cambios,
vigencia o riesgo lo justifiquen y explica qué evidencia previa sigue siendo válida.
Comprueba si existe pausa: sin indicación humana de retoma, limita la acción a
la consulta autorizada. Explica discrepancias y limita el trabajo dependiente. Después informa
qué trabajo está realmente habilitado y cuál es su criterio de cierre.

Localiza el esquema organizacional propio vigente y compáralo con el árbol real.
Evalúa si los contenidos, relaciones, alcance o hitos cambiaron desde la última
revisión. Mantén o propone ajustar la estructura con fundamento, sin crear un
expediente por módulo. Ante ajustes autorizados, preserva fuentes, comprueba
rutas/dependencias y actualiza índices, memoria y registro de cambios.
Conserva el historial sustantivo y sus fundamentos; no lo reemplaces por un
resumen. Usa el protocolo de pausa/retoma identificado por el proyecto y no
interpretes esta lectura como autorización de implementación o publicación.
```

## Contenido mínimo de un traspaso

- identidad, propósito, fase y versión;
- orden íntegro de lectura;
- fuentes de verdad y precedencia;
- arquitectura y estructura de carpetas;
- estado real de código, documentación, datos y pruebas;
- decisiones vigentes, reemplazadas y pendientes;
- autorizaciones y prohibiciones;
- riesgos, incidentes y excepciones;
- estado Git y cambios locales, cuando exista;
- comandos reproducibles y último resultado;
- trabajo activo, próximo paso y criterio de aceptación;
- inventario o manifiesto con hashes cuando el riesgo lo justifique.

Un resumen conversacional no es un traspaso. Para proyectos extensos, usar un
paquete por capas y un anexo íntegro de fuentes, sin mezclar proyectos.

## Revisión antes de retomar

Comprobar estado global, último corte, autoridad de fuentes, pendientes por materia, artefactos reales y vigencia de autorizaciones. Explicar qué cambió y qué permanece comprobado. No confundir abrir un archivo con verificarlo visualmente.

Un proyecto pausado requiere indicación humana de retoma. Una vez recibida, revisar su acta según `08_PAUSA_Y_REVISION_CONTINUIDAD.md`; conservarla como antecedente y registrar el nuevo estado. No dar por autorizadas acciones de otra fase.

El paquete por capas debe conducir desde el corte vigente al historial íntegro y sus evidencias, sin reemplazarlo por una selección abreviada. Documentar excepciones y pendientes transferidos, con responsables y condiciones.
