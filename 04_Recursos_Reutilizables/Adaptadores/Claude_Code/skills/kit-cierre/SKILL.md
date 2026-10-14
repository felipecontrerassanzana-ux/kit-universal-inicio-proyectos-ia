---
name: kit-cierre
description: Cierra la sesión de trabajo dejando la memoria persistente del proyecto al día para la próxima.
disable-model-invocation: true
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: rápido. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si ya es de este nivel, no digas nada sobre el modelo.

Cierra la sesión de trabajo en el proyecto de la carpeta actual. No es una pausa ni un cierre del proyecto.

1. Revisa qué cambió en esta sesión: archivos tocados y, si hay Git, `git status` y `git diff --stat`.
2. Actualiza el corte vigente de la memoria persistente: qué se hizo y con qué evidencia, qué quedó a medias y dónde, decisiones aprobadas en la sesión, pendientes con su responsable y siguiente acción con su condición. No registres como decisión lo que solo se conversó.
3. Si cambió el estado del proyecto o la versión del kit, actualiza la línea de estado del archivo de reglas. Registra las decisiones nuevas en su registro. Si otros documentos todavía repiten un dato que cambió, actualízalos y dilo; no copies el corte a documentos que solo lo enlazan.
4. Añade una línea a la bitácora de sesiones del proyecto: fecha, hora de cierre, consultada con un comando de solo lectura, y una frase con lo que se hizo. Si el proyecto ya registra sus sesiones en algún documento, usa ese; si no, crea `BITACORA_SESIONES.md` junto a la memoria persistente. La duración no se anota: se calcula aparte con `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/tiempo_por_proyecto.py`.
5. Si hay Git y el usuario ya autorizó commits en este proyecto, haz el commit; si no, proponlo.
6. Informa en pocas líneas qué quedó escrito y con qué empezar la próxima sesión.

Si no hubo cambios materiales, dilo y no edites nada, salvo la línea de la bitácora si hubo trabajo de análisis o conversación que convenga registrar.

Al terminar: la próxima sesión conviene abrirla con `/kit-retomar` en el nivel intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
