---
name: kit-pausar
description: Pausa el proyecto de la carpeta actual según el protocolo del Kit Universal y deja preparada la retoma.
disable-model-invocation: true
argument-hint: "[motivo de la pausa]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: intermedio. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, con el cuadro de opciones de la aplicación si lo tiene (en Claude Code, la herramienta de preguntas, con las dos opciones y sin repetir la pregunta en el chat), y espera la respuesta. No puedes cambiar el modelo de la sesión: `/model` lo ejecuta la persona. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

El usuario indica pausar el proyecto de la carpeta de trabajo actual. Motivo declarado (vacío si no lo indicó): $ARGUMENTS

1. Lee `{{RUTA_DEL_KIT}}/01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md` y aplica su revisión previa.
2. Registra la pausa como decisión, con su acta, en la ubicación de gobierno del proyecto. Reemplaza el estado vigente de la memoria persistente y pasa lo que era vigente a su historia: estado PAUSADO, trabajo concluido y a medias con su ubicación exacta, pendientes y primera acción propuesta para la retoma, sin ejecutarla. Escríbelo con `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/sesion.py" estado "ARCHIVO" --titulo "Pausa"`, con el estado nuevo redactado en un archivo temporal fuera del proyecto, como en `/kit-cierre`; sin Python, a mano. Actualiza la línea de estado del archivo de reglas que se carga en cada sesión: PAUSADO y la decisión; si el archivo no tiene esa línea, añádela al comienzo. No recorras los demás documentos; si alguno repite el estado, dilo y propón sustituirlo por un enlace a la memoria.
3. Si el proyecto tiene Git, propone el commit de ese corte.
4. Ofrece el bloqueo técnico de escritura y, si el usuario lo acepta, colócalo con `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/sesion.py" bloqueo --colocar`: copia la regla de `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/pausa.settings.json` como `.claude/settings.json` del proyecto o la fusiona en el que exista, conservando lo que tenga, y comprueba que el JSON quede válido; si el existente está dañado, no lo toca y lo dice. Sin Python, cópialo o fusiónalo a mano. Hazlo en último lugar, porque después Claude Code ya no podrá editar archivos de la carpeta. Explica que se retira borrando esa regla a mano y que no impide escrituras hechas por scripts.
5. Informa el estado final y dónde queda la ruta de retoma. No pidas retomar. Cuando el responsable decida levantar la pausa, el comando es `/kit-reactivar`.

Al terminar: la retoma, cuando el responsable la decida, conviene en el nivel intermedio, igual que cerrar la sesión ahora. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
