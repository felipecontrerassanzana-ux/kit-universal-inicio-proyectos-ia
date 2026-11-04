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

Antes de nada, comprueba que la carpeta de trabajo es la de un solo proyecto. Si contiene el propio kit (tiene `01_Inicio_Universal/` y `04_Recursos_Reutilizables/`, o una subcarpeta que los tiene) o varias carpetas de proyectos independientes, no sigas: explica que es una carpeta que agrupa, pide abrir la aplicación en la carpeta del proyecto y termina. Un proyecto, una carpeta.
Lo que propongas o escribas cumple esto: todo dato consta en un archivo del proyecto o lo dijo el usuario, y lo que no consta (fechas, estados, decisiones, responsables) queda como pendiente y no se supone; los archivos nuevos que el kit nombra (`AGENTS.md`, `CLAUDE.md`, `INICIO_PROYECTO.md`, `MEMORIA_PERSISTENTE.md`) llevan ese nombre exacto, el que fija la sección «Convenciones de nombres y recorrido» de `{{RUTA_DEL_KIT}}/01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md`, sin sufijos y sin copiar los nombres de los archivos de mantenimiento del propio kit; si anuncias una lectura, la haces en ese mismo turno, sin cerrarlo con «dame un momento».
Propósito declarado por el usuario (vacío si no lo indicó): $ARGUMENTS

1. Lee íntegramente `{{RUTA_DEL_KIT}}/00_INICIADOR_PARA_ORQUESTADOR.md` y aplica su bloque «Texto listo para copiar» con estos datos: encargo RECEPCION NUEVA, proyecto en la carpeta de trabajo actual y kit en la ruta indicada arriba.
2. Si el propósito está vacío y la carpeta no lo aclara, aplica la etapa 0: comprueba brevemente la carpeta, pregunta qué es el proyecto, para quién y qué se quiere lograr primero, y espera la respuesta.
3. Antes de presentar el diagnóstico, comprueba la lectura del kit con `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/sesion.py" cobertura iniciar`, que compara lo que exige el paso 5 del iniciador con lo que esta sesión abrió de verdad: si dice `INCOMPLETA`, lee lo que falta y repítela hasta `COMPLETA`; si dice `SIN_REGISTRO`, declara a mano qué leíste entero, qué en parte y qué no. El diagnóstico informa ese resultado. Las fuentes del proyecto no están en esa lista: declara tú su cobertura. No escribas en la carpeta hasta presentar el diagnóstico y recibir la indicación correspondiente. Si el proyecto va a intervenir un sistema remoto, dilo en el diagnóstico: conviene el modo Manual de Claude Code para esas acciones, y los pendientes operativos irán a un plan de intervención, no a la memoria.
4. Cuando se autorice la documentación, sigue el paso 8 del iniciador, que dice qué se crea y con qué plantillas: `AGENTS.md` breve con su línea de estado, memoria con un estado vigente breve, `CHANGELOG.md` si habrá versiones o entregas y Git local. Si el proyecto se usa o se usará con Claude Code, crea además el `CLAUDE.md` de respaldo del perfil P-02 de `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md`, que se lee solo con `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/leer_seccion.py" "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md" "P-02"`; con aplicaciones que leen `AGENTS.md` directamente, como OpenCode o Codex, no lo propongas, y si no sabes con qué aplicaciones se usa, pregunta antes. Si Git no está instalado, dilo y ofrece el instalador del kit o instalarlo tú mismo (en Windows, `winget install -e --id Git.Git`), con autorización; solo si el usuario lo posterga, anótalo como pendiente en la memoria.
5. Al terminar la primera organización, recuerda al usuario regenerar sus accesos directos por proyecto, si los usa, para que este proyecto tenga el suyo.

Al terminar: el trabajo documental que siga al diagnóstico conviene en el nivel intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
