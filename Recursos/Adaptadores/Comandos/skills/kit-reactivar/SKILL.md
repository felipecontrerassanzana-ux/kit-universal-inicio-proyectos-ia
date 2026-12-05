---
name: kit-reactivar
description: Levanta la pausa del proyecto de la carpeta actual con el alcance que indica el responsable, y la registra como decisión.
disable-model-invocation: true
argument-hint: "[alcance de la reactivación]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: intermedio. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/Recursos/Adaptadores/Claude/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, con el cuadro de opciones de la aplicación si lo tiene (en Claude Code, la herramienta de preguntas, con las dos opciones y sin repetir la pregunta en el chat), y espera la respuesta. No puedes cambiar el modelo de la sesión: `/model` lo ejecuta la persona. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

El usuario indica reactivar el proyecto de la carpeta de trabajo actual. Alcance declarado (vacío si no lo indicó): $ARGUMENTS

Es el paso simétrico de `/kit-pausar`. Reactivar es una decisión del responsable: este comando la registra, no la toma.

1. Comprueba que el proyecto esté pausado: lee la línea de estado del archivo de reglas, el estado vigente de la memoria persistente y el acta de pausa. Si no está pausado, dilo y no escribas nada.
2. Si el alcance está vacío, pregunta qué se reactiva: todo el proyecto o una parte, y qué queda suspendido. No supongas un alcance. Si el usuario no lo escribió con sus palabras, pídele que lo confirme.
3. Lee `{{RUTA_DEL_KIT}}/Inicio/08_PAUSA_Y_REVISION_CONTINUIDAD.md`, «Orden de retoma», y contrasta lo que cambió desde el corte de la pausa: archivos y, si hay Git, `git status` y los últimos commits.
4. Comprueba el bloqueo de escritura con `python "{{RUTA_DEL_KIT}}/Recursos/Herramientas/Sesion/sesion.py" bloqueo` (o mirando `.claude/settings.json`). Si dice `BLOQUEO: PUESTO`, Claude Code no puede quitarlo y tú no lo retiras por otra vía: pide al usuario que borre esa regla a mano antes de seguir, y espera.
5. Registra la reactivación como decisión, con fecha, alcance y lo que sigue suspendido, sin reescribir el acta de pausa. Reemplaza el estado vigente de la memoria: estado, alcance reactivado y primera acción. Lo que era vigente durante la pausa pasa a la historia de la memoria: escríbelo con `sesion.py estado "ARCHIVO" --titulo "Reactivación"`, como en `/kit-cierre`; sin Python, a mano. Actualiza la línea de estado del archivo de reglas con el estado y la decisión, usando uno de los cuatro valores del kit (EN_EJECUCION, PAUSADO, TERMINADO, POR_CONFIRMAR): una reactivación parcial es `EN_EJECUCION`, y su alcance y lo que sigue suspendido van después de la decisión, por ejemplo «Estado: EN_EJECUCION desde FECHA · decisión D-NNN (solo X; lo demás sigue suspendido por D-MMM)». No inventes otro valor, como «REACTIVADO EN PARTE»: las herramientas del kit no lo reconocen y la próxima retoma no vería ni el estado ni lo suspendido.
6. Relee la memoria resultante, incluidas sus tablas y las secciones que aún se presentan como actuales: añadir un estado nuevo arriba no concilia una pausa que sigue vigente más abajo. Conserva en historia lo sustituido. Concilia también los registros operativos que las reglas del proyecto exijan para esta transición (por ejemplo, cola, control de turno y relevo), dentro del rol autorizado; no avances el cursor de otro agente ni atribuyas su lectura. No propagues el estado por todos los documentos: donde aún se duplique, propone sustituirlo por un enlace a la memoria. Un acta o una copia histórica puede conservar la pausa de su fecha.
7. Contrasta la decisión, la línea de estado, la memoria y los registros afectados antes de informar. Un validador en verde no sustituye ese contraste: comprueba qué estado leyó y qué cubre. Leer un script o autorizar ejecutarlo no autoriza modificarlo, añadir pruebas ni refrescar huellas o manifiestos; si hace falta, presenta ese ajuste por separado con su alcance. No repitas suites por el solo cambio documental. Si el proyecto tiene Git, propone el commit.
8. Informa en pocas líneas el estado nuevo, el alcance, los pendientes con su dueño y la primera acción. Distingue reactivación registrada de conciliación pendiente y continúa con la primera acción solo si el usuario la autorizó.

Al terminar: el trabajo que sigue conviene en el nivel intermedio; si exige leer el proyecto entero o decidir su estructura, en el más capaz. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
