---
name: kit-retomar
description: Abre una sesión de trabajo en un proyecto que sigue el Kit Universal, desde sus archivos y sin depender del chat anterior.
disable-model-invocation: true
argument-hint: "[encargo de esta sesión]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: intermedio. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Encargo de esta sesión, según el usuario (vacío si no lo indicó): $ARGUMENTS

Abre la sesión de trabajo en el proyecto de la carpeta actual, desde sus archivos. No escribas hasta terminar el informe. Este comando no levanta pausas: eso lo hace `/kit-reactivar`.

1. Lee la línea de estado del archivo de reglas, luego `INICIO_PROYECTO.md` y sigue su orden. Lee el estado vigente de la memoria persistente. Mira el tamaño de cada documento antes de leerlo: uno de más de unos 20 KB se lee por secciones o buscando lo que hace falta, y los registros históricos no se leen enteros salvo que el encargo lo pida. Si la línea de estado y la memoria no coinciden, dilo: vale la memoria con su decisión.
2. Compara ese corte con los archivos reales y, si hay Git, con `git status` y los últimos commits. Señala lo que cambió desde el corte.
3. Comprueba el estado. Si el proyecto está PAUSADO, no lo retomes: informa la pausa con su decisión y su condición de retoma, limita el trabajo a lo que el usuario autorice expresamente como revisión o ajuste excepcional, y si quiere levantarla, sugiere `/kit-reactivar` con el alcance que decida.
4. Contrasta el encargo de hoy con la siguiente acción registrada. Si difieren, dilo antes de actuar. Si el trabajo de hoy incluye escribir en un sistema remoto, como un servidor o un sitio, avisa ahora que conviene el modo Manual de Claude Code: una delegación del proyecto no cambia el modo de permisos.
5. Informa en pocas líneas: estado, qué trabajo está habilitado, siguiente acción y discrepancias encontradas. Después continúa con lo autorizado.

Detalle de las reglas, solo si hace falta: `{{RUTA_DEL_KIT}}/01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md`.

Al terminar: si el trabajo de hoy exige leer el proyecto entero o decidir su estructura, el más capaz; para cerrar la sesión, el mismo intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
