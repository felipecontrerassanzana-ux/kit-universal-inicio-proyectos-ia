---
name: kit-iniciar
description: Inicia un proyecto nuevo con el Kit Universal de Inicio de Proyectos con IA en la carpeta de trabajo actual.
disable-model-invocation: true
argument-hint: "[propósito del proyecto, si ya se conoce]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Encargo: recepción nueva de un proyecto en la carpeta de trabajo actual.
Kit de referencia, solo lectura: `{{RUTA_DEL_KIT}}`
Propósito declarado por el usuario (vacío si no lo indicó): $ARGUMENTS

1. Lee íntegramente `{{RUTA_DEL_KIT}}/00_INICIADOR_PARA_ORQUESTADOR.md` y aplica su bloque «Texto listo para copiar» con estos datos: encargo RECEPCION NUEVA, proyecto en la carpeta de trabajo actual y kit en la ruta indicada arriba.
2. Si el propósito está vacío y la carpeta no lo aclara, aplica la etapa 0: comprueba brevemente la carpeta, pregunta qué es el proyecto, para quién y qué se quiere lograr primero, y espera la respuesta.
3. No escribas en la carpeta hasta presentar el diagnóstico y recibir la indicación correspondiente. Si el proyecto va a intervenir un sistema remoto, dilo en el diagnóstico: conviene el modo Manual de Claude Code para esas acciones, y los pendientes operativos irán a un plan de intervención, no a la memoria.
4. Cuando se autorice la documentación, crea `AGENTS.md` con la plantilla breve `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md`. Crea junto a él el `CLAUDE.md` de respaldo del perfil P-02 de `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md`: una importación de `AGENTS.md`, sin reglas propias. Completa la línea de estado de `AGENTS.md` con el estado y la decisión. La versión del kit, los entregables y el corte van en la memoria, que empieza con un estado vigente breve; los demás documentos la enlazan. Propón inicializar Git local para conservar el historial, aunque el proyecto no sea de código, y hazlo solo si el usuario lo autoriza.
5. Al terminar la primera organización, recuerda al usuario regenerar sus accesos directos por proyecto, si los usa, para que este proyecto tenga el suyo.

Al terminar: el trabajo documental que siga al diagnóstico conviene en el nivel intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
