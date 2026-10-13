---
name: kit-retomar
description: Retoma desde sus archivos un proyecto que sigue el Kit Universal, sin depender del chat anterior.
disable-model-invocation: true
argument-hint: "[encargo de esta sesión]"
---
<!-- kit-universal:adaptador-claude-code -->

Encargo de esta sesión, según el usuario (vacío si no lo indicó): $ARGUMENTS

Retoma el proyecto de la carpeta de trabajo actual desde sus archivos. No escribas hasta terminar el informe.

1. Lee la línea de estado del archivo de reglas, luego `INICIO_PROYECTO.md` y sigue su orden. Lee el corte vigente de la memoria persistente. Si la línea de estado y la memoria no coinciden, dilo: vale la memoria con su decisión.
2. Compara ese corte con los archivos reales y, si hay Git, con `git status` y los últimos commits. Señala lo que cambió desde el corte.
3. Comprueba el estado. Si el proyecto está PAUSADO, no lo retomes: informa la pausa y limita el trabajo a lo que el usuario autorice expresamente como revisión o ajuste excepcional. Si el usuario levanta la pausa de forma expresa y con alcance, regístralo como decisión y actualiza la línea de estado de los archivos que se cargan en cada sesión.
4. Contrasta el encargo de hoy con la siguiente acción registrada. Si difieren, dilo antes de actuar.
5. Informa en pocas líneas: estado, qué trabajo está habilitado, siguiente acción y discrepancias encontradas. Después continúa con lo autorizado.

Detalle de las reglas, solo si hace falta: `{{RUTA_DEL_KIT}}/01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md`.
