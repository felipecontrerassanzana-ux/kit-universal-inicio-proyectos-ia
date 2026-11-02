---
name: kit-cierre
description: Cierra la sesión de trabajo dejando la memoria persistente del proyecto al día para la próxima.
disable-model-invocation: true
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: intermedio. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Cierra la sesión de trabajo en el proyecto de la carpeta actual. No es una pausa ni un cierre del proyecto.

1. Revisa qué cambió en esta sesión: archivos tocados y, si hay Git, `git status` y `git diff --stat`.
2. Reemplaza el estado vigente de la memoria persistente, sin pasar de su tamaño máximo, y pasa a su historia lo que dejó de ser vigente: qué se hizo y con qué evidencia, qué quedó a medias y dónde, decisiones aprobadas en la sesión, pendientes con su responsable y siguiente acción con su condición, incluidas las mejoras conexas que viste y no se hicieron, para que la próxima sesión las proponga y no se pierdan. No registres como decisión lo que solo se conversó.
3. Registra cada cambio solo donde corresponde a su tipo, según la tabla del componente 04 del kit: una decisión, en decisiones, en la memoria y en el documento que cambia, y una línea en el changelog que la enlace sin repetirla (si el proyecto lleva CHANGELOG, el cierre de una entrega propone además la etiqueta de Git que la nombra, sin crearla ni subirla por tu cuenta); un cambio de estado, además, en la línea de estado del archivo de reglas. No recorras los demás documentos ni anotes cobertura: eso es de cierres de fase y adopciones.
4. Añade una línea a la bitácora de sesiones del proyecto: fecha, hora de cierre, consultada con un comando de solo lectura, y una frase con lo que se hizo. Si el proyecto ya registra sus sesiones en algún documento, usa ese; si no, crea `BITACORA_SESIONES.md` junto a la memoria persistente. La duración no se anota: se calcula aparte con `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/tiempo_por_proyecto.py`.
5. Si hay Git y el usuario ya autorizó commits en este proyecto, haz el commit; si no, proponlo. Si no hay Git, recuerda que es requisito del kit y ofrece resolverlo ahora, con autorización: instalarlo (con el instalador del kit o tú mismo) o inicializar el repositorio, y hacer el commit de la sesión. Si el usuario lo posterga, anótalo como pendiente y no hagas copias de respaldo por la sesión: se respalda solo en un hito o una entrega.
6. Verifica el cierre con comandos de solo lectura, sin editar nada: que el estado vigente de la memoria lleve la fecha de hoy, que la bitácora tenga la línea de esta sesión y, si hay Git, que `git status` esté limpio y no quede nada sin subir al remoto (`git status -sb`). Si todo está, termina con «Cierre completo: puedes hacer `/clear`». Si falta algo, di qué falta y no lo des por cerrado: `/clear` no se puede bloquear ni comprobar desde un comando, así que esta verificación es la única red antes de limpiar la conversación.
7. Informa en pocas líneas qué quedó escrito y con qué empezar la próxima sesión. Añade que, como la memoria ya quedó al día, lo que conviene es seguir en una conversación nueva y no en esta: cada mensaje de una conversación larga vuelve a cargar todo lo anterior y gasta más del límite de uso, y nada de lo escrito se pierde porque `/kit-retomar` lo recupera desde los archivos.

Si no hubo cambios materiales, dilo y no edites nada, salvo la línea de la bitácora si hubo trabajo de análisis o conversación que convenga registrar.

Al terminar: la próxima sesión conviene abrirla con `/kit-retomar`, también en el nivel intermedio. No digas nada sobre el modelo si la sesión ya está en ese nivel.
