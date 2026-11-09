---
name: kit-redactar
description: Escribe o revisa un documento que lee una persona, como un README, un manual, una guía o una propuesta, con la revisión editorial del método de narrativa del Kit Universal.
disable-model-invocation: true
argument-hint: "[documento, lector y propósito]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, con el cuadro de opciones de la aplicación si lo tiene (en Claude Code, la herramienta de preguntas, con las dos opciones y sin repetir la pregunta en el chat), y espera la respuesta. No puedes cambiar el modelo de la sesión: `/model` lo ejecuta la persona. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Encargo: escribir o revisar un documento para personas en el proyecto de la carpeta actual. Documento, lector y propósito, según el usuario (vacío si no lo indicó): $ARGUMENTS

Este comando no tiene reglas propias. Los criterios y el proceso están en el método `{{RUTA_DEL_KIT}}/02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md`, secciones «Documentos para personas y documentos para la IA», «Revisión editorial» y «Revisión observable». Para un informe a alguien de fuera del trabajo, con firma y PDF, usa `/kit-informe`, que suma lo propio del informe a este mismo proceso.

Invocar el comando autoriza estas escrituras en el proyecto, y ninguna otra: el documento indicado, nuevo o existente, en la ubicación que el proyecto ya tenga para él o en la que el usuario indique. Si el proyecto está PAUSADO, dilo y pregunta antes de escribir.

1. Lee esas tres secciones del método y, del proyecto, su estado vigente y las fuentes del tema del documento. Si el documento existe, léelo entero, mirando antes su tamaño: uno de más de unos 20 KB se lee por secciones.
2. Comprueba que el documento es para personas. Si es para la IA (reglas, memoria, comandos, un plan operativo), dilo y no apliques este proceso.
3. Establece con el usuario, preguntando solo lo que falte: quién lee, qué sabe del tema, qué pregunta trae al abrirlo y qué debe poder entender o decidir al terminar.
4. Si el documento es nuevo o cambia de orden, muestra el esquema, con qué responde cada sección, y espera el visto bueno antes de redactar.
5. Redacta, o corrige, contrastando cada afirmación con su fuente en el proyecto o en la documentación oficial. Lo que no puedas comprobar queda dicho como límite en el texto, no supuesto.
6. Relee el documento completo con los criterios del método y la revisión observable. Pasa además `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/revision_redaccion.py" "RUTA_DEL_DOCUMENTO"`: sus hallazgos son candidatos. Corrige lo que no sea deliberado, sin partir oraciones solo por su largo, y di qué dejaste y por qué. Si hay diagramas o imágenes, comprueba que digan lo mismo que el texto y que se vean con tema claro y oscuro; si no puedes verlos, dilo.
7. Muestra cada versión al usuario con los cambios respecto de la anterior antes de darla por integrada. Si el proyecto tiene Git, propone un commit por versión.
8. Al aprobar el usuario, registra en la memoria que el documento está elaborado y si falta la lectura de corrido de alguien ajeno al trabajo; esa lectura no la reemplaza la tuya.

Al terminar: las correcciones menores entre versiones pueden hacerse en el nivel intermedio; el esquema, el primer borrador y la revisión final, en el más capaz. Sugiérelo en una línea solo si el paso siguiente pide un nivel distinto del que está en uso; si es el mismo, no digas nada sobre el modelo.
