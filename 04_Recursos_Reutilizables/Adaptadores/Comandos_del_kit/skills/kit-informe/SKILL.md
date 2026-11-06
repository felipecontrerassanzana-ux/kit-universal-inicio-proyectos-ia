---
name: kit-informe
description: Prepara un informe para alguien de fuera del trabajo, como una gerencia, un dueño o un cliente, siguiendo el método de narrativa del Kit Universal.
disable-model-invocation: true
argument-hint: "[destinatario y propósito]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes.

Encargo: preparar un informe del proyecto de la carpeta actual. Destinatario y propósito, según el usuario (vacío si no lo indicó): $ARGUMENTS

Este comando no tiene reglas propias. Un informe es un documento para personas: sigue el proceso de la sección «Revisión editorial» del método `{{RUTA_DEL_KIT}}/02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md`, el mismo que lleva `/kit-redactar`. Lo propio del informe está en las secciones «Informes según quién firma y quién lee» y «Control de redacción antes de entregar a terceros» del mismo método, y la estructura en `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Plantillas/12_INFORME_EJECUTIVO.md`, con sus variantes.

Invocar el comando autoriza estas escrituras en el proyecto, y ninguna otra: el borrador del informe y su PDF en la ubicación de entregables que el proyecto ya tenga, o en la que el usuario indique, y las decisiones de exclusión que el usuario dicte. Si el proyecto está PAUSADO, dilo y pregunta antes de escribir.

1. Lee esas tres secciones del método y la plantilla, y del proyecto: su estado vigente, las decisiones y la evidencia del tema del informe. No leas el histórico salvo para verificar un dato concreto.
2. Además de lector y propósito, establece con el usuario, preguntando solo lo que falte: quién firma; qué decisión busca el informe, o qué debe quedar informado; y la variante: cierre, avance o propuesta para decidir. La propuesta para decidir está definida pero no tiene caso real: dilo si es la elegida. Pregunta también si hay algo que el responsable quiera dejar fuera.
3. Registra cada exclusión que el usuario decida como decisión, con su motivo, en el registro de decisiones del proyecto. No omitas nada en silencio.
4. Escribe el primer borrador con la variante elegida y el proceso del método. Cada cifra sale de una fuente del proyecto que puedas citar; si no la hay, dilo en el texto en vez de estimarla. No escribas plazos que no estén acordados. La voz es la de quien firma, y lo que el lector no decide ni ejecuta queda en una frase sobre quién se encarga. Separa lo que el responsable dictó o decidió (sus palabras en esta conversación y las decisiones registradas del proyecto) de lo que propones tú: recomendaciones, compromisos, plazos y afirmaciones sobre lo que el responsable hace o no hace que ninguna fuente respalde. Cada una de las segundas lleva en el borrador, pegada al texto, la marca «[a confirmar por quien firma]»: el borrador no le pone posturas en la boca.
5. En cada versión, no solo en la última, haz el control de redacción a terceros sobre el documento completo, con la revisión automática: `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/revision_redaccion.py" "RUTA_DEL_INFORME"`. Di qué hallazgos dejaste y por qué.
6. Si el informe va en PDF, genéralo con `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Generador_PDF/generar_pdf.py`, o con el generador que el proyecto ya use. El PDF final lleva un nombre natural con fecha, como «Informe de avance 2026-10-20.pdf». El logo, el color y el nombre de quien firma los aporta el proyecto: búscalos en sus archivos o pídelos; el kit no los tiene. Revisa el PDF página por página: títulos sueltos al pie, páginas casi vacías y espacio para la firma. Si no puedes verlo, dilo y pide al usuario que lo mire.
7. Muestra cada versión al usuario con los cambios respecto de la anterior. Con cada versión, entrega numerada la lista de lo marcado «[a confirmar por quien firma]», para que el usuario confirme, corrija o quite cada punto; solo lo confirmado pierde la marca. Si el proyecto tiene Git, propone un commit por versión.
8. Cuando el usuario apruebe el texto, comprueba que no queda ninguna marca «[a confirmar por quien firma]» en el texto ni en el PDF, y haz una revisión final del documento completo y del PDF, en este mismo nivel de modelo. Registra en la memoria que el informe está elaborado y, por separado, cuándo el responsable lo aceptó y si se entregó.

Al terminar: las correcciones menores entre versiones pueden hacerse en el nivel intermedio; el primer borrador y la revisión final, en el más capaz. Sugiérelo en una línea solo si el paso siguiente pide un nivel distinto del que está en uso; si es el mismo, no digas nada sobre el modelo.
