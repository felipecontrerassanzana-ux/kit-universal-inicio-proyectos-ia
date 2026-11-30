# Plantilla 12 — Informe ejecutivo

Estructura para un informe que lee alguien que no es técnico y que tiene que decidir o quedar informado: una gerencia, un cliente, un directorio. Aplica el método de [narrativa y continuidad de lectura](../../02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md), sección «Informes según quién firma y quién lee», y su «Control de redacción antes de entregar a terceros».

Copiar al proyecto, reemplazar lo que va entre corchetes y borrar estas instrucciones. Si el responsable firma, el informe va en primera persona. Lo que el responsable decida dejar fuera se registra en decisiones con su motivo, no se omite en silencio. Para generar el PDF, el proyecto puede usar el [generador opcional](../Codigo/Generador_PDF/README.md), que con `--tema visual` agrega portada, tarjetas de cifras, cajas de color y gráficos. El borrador y el PDF llevan nombre natural; el entregable final, con fecha, como «Informe de avance 2026-10-20.pdf».

```text
# [Título: qué pasó o qué se propone, en una línea]

[Fecha] · [Para quién] · [Quién firma]

## Resumen ejecutivo

[Un párrafo por cada tema del informe, sin dejar ninguno fuera, con palabras propias: no copiar frases de las secciones siguientes.
Termina con la recomendación o la decisión que se pide.]

## Contexto

[Lo que el lector necesita saber para entender el resto: qué es el sistema, el servicio o el proyecto, y por qué importa. Prepara la sección siguiente.]

## Qué pasó

[El hecho, en orden cronológico, con fechas que no se contradigan. Lenguaje sobrio: «acceso no autorizado» mejor que «ataque».
Sin atribuir culpas por defecto.]

## Qué se hizo

[Las acciones, en el orden en que se hicieron. Avance concreto, no intenciones.]

## Estado actual

[Cómo está hoy, con lo comprobado y lo que no se pudo comprobar dicho en palabras.]

## Costo

[Tiempo y dinero, con cifras que el lector pueda verificar. Si no hay cifra, decirlo.]

## Riesgos

[El riesgo que persiste, quién se encarga y cuál es la solución de fondo, en un párrafo.
Las medidas técnicas que el lector no decide ni ejecuta van al plan, no aquí.]

## Lo que viene

[Próximos pasos, sin plazos que comprometan si no están acordados.]

## Recomendación

[La misma del resumen, con su fundamento en una o dos líneas, y la decisión que se pide al lector, si la hay.]

[Bloque de firma: nombre, cargo y fecha, con espacio libre suficiente para firmar.]
```

Antes de entregar la primera versión, comprobar que cada sección le sirve a este lector para entender o decidir; lo que no, va al plan. En cada versión, revisar el documento completo y el PDF generado según el control de redacción del método: no basta con releer lo que cambió.

## Variantes por propósito

El bloque anterior sirve tal cual para un informe de cierre. Para otros propósitos cambia el orden y lo que se pide al lector. Las dos primeras variantes vienen de informes reales que el responsable aceptó; la tercera está definida pero todavía sin caso.

### Cierre

Para informar que algo terminó: una intervención, una fase, un incidente. Lo lee quien no estuvo en el trabajo y necesita saber cómo queda y qué hacer. Caso real: el cierre de una intervención, entregado a una gerencia.

Resumen ejecutivo · Qué pasó · Consecuencias · Cómo se abordó · Qué se hizo · Cómo está hoy · Tiempo y costo · Riesgo que queda · Lo que viene · Recomendación · Firma.

- «Cómo se abordó» explica el criterio con que se trabajó antes de listar las acciones, para que el lector entienda por qué se hizo en ese orden.
- «Riesgo que queda» dice qué persiste, quién se encarga y la solución de fondo; las medidas técnicas que el lector no ejecuta van al plan.
- La recomendación final repite la del resumen y la fundamenta.

### Avance

Para mostrar lo que hay mientras el trabajo sigue, y conseguir las decisiones que faltan para continuar. Lo lee quien encarga y decide: un dueño, un cliente. Caso real: un preinforme de avance para el dueño de un proyecto.

- **Resumen** en cuatro partes cortas: qué hay hecho, qué se decidió, qué necesito de ti y cómo leer este documento.
- **Una sección numerada por tema** del trabajo, cada una con lo propuesto y su porqué, y con lo que queda fuera por ahora.
- **Hoja de decisiones**: lo que el lector tiene que decidir, agrupado por tema, con las opciones y la recomendación en cada una.
- **Qué sigue**, condicionado a esas decisiones.
- **Anexos** para el detalle, las fuentes y un glosario, enlazados desde las secciones que los usan.

Mostrar avance concreto, como capturas o tablas del trabajo hecho, no intenciones.

### Propuesta para decidir

Sin caso real todavía: usarla y anotar cómo resulta. Para pedir una decisión antes de empezar algo. Lo lee quien aprueba o descarta.

Resumen con la recomendación · La necesidad o el problema · Opciones, comparadas con los mismos criterios · Recomendación y su fundamento · Costo y riesgos de cada opción · Qué pasa si no se decide · Decisión que se pide · Firma.

- Cada opción se describe con el mismo nivel de detalle; si se recomienda una, decirlo desde el resumen.
- Aplicar también el método de [comparación de alternativas](../../02_Metodos_Transversales/Comparacion_de_Alternativas/COMPARACION_DE_ALTERNATIVAS.md).
