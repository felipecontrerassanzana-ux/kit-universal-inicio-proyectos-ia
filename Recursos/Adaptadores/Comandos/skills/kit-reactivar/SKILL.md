---
name: kit-reactivar
description: Levanta la pausa del proyecto de la carpeta actual con el alcance que indica el responsable, y la registra como decisión.
disable-model-invocation: true
argument-hint: "[alcance de la reactivación]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: intermedio. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, con el cuadro de opciones de la aplicación si lo tiene (en Claude Code, la herramienta de preguntas, con las dos opciones y sin repetir la pregunta en el chat), y espera la respuesta. No puedes cambiar el modelo de la sesión: `/model` lo ejecuta la persona. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

El usuario indica reactivar el proyecto de la carpeta de trabajo actual. Alcance declarado (vacío si no lo indicó): $ARGUMENTS

Es el paso simétrico de `/kit-pausar`. Reactivar es una decisión del responsable: este comando la registra, no la toma.

1. Comprueba que el proyecto esté pausado: lee la línea de estado del archivo de reglas, el estado vigente de la memoria persistente y el acta de pausa. Si no está pausado, dilo y no escribas nada.
2. Si el alcance está vacío, pregunta qué se reactiva: todo el proyecto o una parte, y qué queda suspendido. No supongas un alcance. Si el usuario no lo escribió con sus palabras, pídele que lo confirme.
3. Lee `{{RUTA_DEL_KIT}}/01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md`, «Orden de retoma», y contrasta lo que cambió desde el corte de la pausa: archivos y, si hay Git, `git status` y los últimos commits.
4. Comprueba el bloqueo de escritura con `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/sesion.py" bloqueo` (o mirando `.claude/settings.json`). Si dice `BLOQUEO: PUESTO`, Claude Code no puede quitarlo y tú no lo retiras por otra vía: pide al usuario que borre esa regla a mano antes de seguir, y espera.
5. Registra la reactivación como decisión, con fecha, alcance y lo que sigue suspendido, sin reescribir el acta de pausa. Reemplaza el estado vigente de la memoria: estado, alcance reactivado y primera acción. Lo que era vigente durante la pausa pasa a la historia de la memoria: escríbelo con `sesion.py estado "ARCHIVO" --titulo "Reactivación"`, como en `/kit-cierre`; sin Python, a mano. Actualiza la línea de estado del archivo de reglas con el estado y la decisión, usando uno de los cuatro valores del kit (EN_EJECUCION, PAUSADO, TERMINADO, POR_CONFIRMAR): una reactivación parcial es `EN_EJECUCION`, y su alcance y lo que sigue suspendido van después de la decisión, por ejemplo «Estado: EN_EJECUCION desde FECHA · decisión D-NNN (solo X; lo demás sigue suspendido por D-MMM)». No inventes otro valor, como «REACTIVADO EN PARTE»: las herramientas del kit no lo reconocen y la próxima retoma no vería ni el estado ni lo suspendido. No recorras los demás documentos.
6. Si el proyecto tiene Git, propone el commit.
7. Informa en pocas líneas el estado nuevo, el alcance y la primera acción, y continúa con ella si el usuario la autorizó.

Al terminar: el trabajo que sigue conviene en el nivel intermedio; si exige leer el proyecto entero o decidir su estructura, en el más capaz. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
