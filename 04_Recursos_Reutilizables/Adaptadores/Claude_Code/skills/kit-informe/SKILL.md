---
name: kit-informe
description: Prepara un informe para alguien de fuera del trabajo, como una gerencia, un dueño o un cliente, siguiendo el método de narrativa del Kit Universal.
disable-model-invocation: true
argument-hint: "[destinatario y propósito]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes.

Encargo: preparar un informe del proyecto de la carpeta actual. Destinatario y propósito, según el usuario (vacío si no lo indicó): $ARGUMENTS

Este comando no tiene reglas propias. Las reglas están en el método `{{RUTA_DEL_KIT}}/02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md`, secciones «Informes según quién firma y quién lee» y «Control de redacción antes de entregar a terceros», y la estructura en `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Plantillas/12_INFORME_EJECUTIVO.md`, con sus variantes.

Invocar el comando autoriza estas escrituras en el proyecto, y ninguna otra: el borrador del informe y su PDF en la ubicación de entregables que el proyecto ya tenga, o en la que el usuario indique, y las decisiones de exclusión que el usuario dicte. Si el proyecto está PAUSADO, dilo y pregunta antes de escribir.

1. Lee esas dos secciones del método y la plantilla, y del proyecto: su estado vigente, las decisiones y la evidencia del tema del informe. No leas el histórico salvo para verificar un dato concreto.
2. Establece con el usuario, preguntando solo lo que falte: quién firma; quién lee y qué sabe del tema; qué decisión busca el informe, o qué debe quedar informado; y la variante: cierre, avance o propuesta para decidir. La propuesta para decidir está definida pero no tiene caso real: dilo si es la elegida. Pregunta también si hay algo que el responsable quiera dejar fuera.
3. Registra cada exclusión que el usuario decida como decisión, con su motivo, en el registro de decisiones del proyecto. No omitas nada en silencio.
4. Escribe el primer borrador en Markdown con la variante elegida. Cada cifra sale de una fuente del proyecto que puedas citar; si no la hay, dilo en el texto en vez de estimarla. No escribas plazos que no estén acordados. Antes de mostrarlo, revisa la estructura según el método. Comprueba que cada sección le sirva a este lector para entender o decidir, que el hilo se siga y que la voz sea la de quien firma. Lo que el lector no decide ni ejecuta queda en una frase sobre quién se encarga, y el detalle va al plan o al documento operativo del proyecto.
5. En cada versión, no solo en la última, pasa la revisión automática por el documento completo: `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/revision_redaccion.py" RUTA_DEL_INFORME`. Corrige lo que no sea deliberado y di qué hallazgos dejaste y por qué. Revisa además lo que el script no ve: fechas que se contradicen y tablas que no siguen el orden del relato.
6. Si el informe va en PDF, genéralo con `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Generador_PDF/generar_pdf.py`, o con el generador que el proyecto ya use. El PDF final lleva un nombre natural con fecha, como «Informe de avance 2026-10-20.pdf»; el borrador, uno sin espacios. El logo, el color y el nombre de quien firma los aporta el proyecto: búscalos en sus archivos o pídelos; el kit no los tiene. Revisa el PDF página por página: títulos sueltos al pie, páginas casi vacías y espacio para la firma. Si no puedes verlo, dilo y pide al usuario que lo mire.
7. Muestra cada versión al usuario con los cambios respecto de la anterior. Si el proyecto tiene Git, propone un commit por versión.
8. Cuando el usuario apruebe el texto, haz una revisión final del documento completo y del PDF, en este mismo nivel de modelo. Registra en la memoria que el informe está elaborado y, por separado, cuándo el responsable lo aceptó y si se entregó.

Al terminar: las correcciones menores entre versiones pueden hacerse en el nivel intermedio; el primer borrador y la revisión final, en el más capaz. Sugiérelo en una línea solo si el paso siguiente pide un nivel distinto del que está en uso; si es el mismo, no digas nada sobre el modelo.
