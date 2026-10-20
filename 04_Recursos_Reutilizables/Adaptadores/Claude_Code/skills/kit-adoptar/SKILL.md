---
name: kit-adoptar
description: Adopta el Kit Universal, o actualiza su versión, en un proyecto que ya existe, sin reorganizarlo.
disable-model-invocation: true
argument-hint: "[contexto adicional que no esté en archivos]"
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Encargo: adoptar el kit en el proyecto existente de la carpeta de trabajo actual. No es una recepción nueva, y adoptar no pausa ni retoma el proyecto.
Kit de referencia, solo lectura: `{{RUTA_DEL_KIT}}`
Contexto aportado por el usuario (vacío si no lo indicó): $ARGUMENTS

1. Si el kit es un repositorio Git, comprueba en solo lectura que su copia local esté en la rama principal y al día con el remoto. Si está en otra rama o la versión no está integrada, dilo antes de proponer nada y deja que el usuario decida entre integrarla primero o adoptar desde la rama con esa condición anotada.
2. Determina la situación y dila: (a) el proyecto no tiene entrada, reglas ni memoria persistente; (b) las tiene, pero propias, sin referencia al kit o sin número de versión; (c) declara una versión del kit anterior a la de `{{RUTA_DEL_KIT}}/README.md`.
3. Revisa en solo lectura lo que existe: entrada, reglas, memoria, decisiones, README e historial de Git. No leas ni inventaríes entornos virtuales, perfiles de navegador, dependencias instaladas ni datos de ejecución. No ejecutes scripts ni pruebas del proyecto sin preguntar antes.
4. Lee los componentes 04 y 05 de `{{RUTA_DEL_KIT}}/01_Inicio_Universal/`. En el caso (c), lee además en `{{RUTA_DEL_KIT}}/CHANGELOG.md` las entradas entre la versión declarada y la vigente. En el caso (b) no recorras el changelog: contrasta el proyecto directamente con esos componentes vigentes.
5. Presenta la propuesta en el chat, sin escribir todavía:
   - Caso (a): el contenido de `INICIO_PROYECTO.md`, `AGENTS.md` (plantilla breve `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md`) y la memoria persistente. Marca qué proviene de archivos y qué solo de lo que el usuario contó; lo que no se sepa queda como pendiente, no se inventa.
   - Casos (b) y (c): una tabla con lo que el proyecto ya cumple, lo que falta y el cambio concreto que propones en cada archivo. Conserva las reglas, decisiones y nombres propios del proyecto; las reglas del kit se suman, no reemplazan las suyas. Si una regla propia contradice una del kit, muéstralo y deja que el usuario decida. No añadas una sección por adopción al archivo de reglas: sus reglas vigentes forman un solo bloque, que se actualiza; si adopciones anteriores dejaron secciones acumuladas, propón fundirlas, mostrando el texto resultante.
   - En los tres casos: si el proyecto no tiene `CLAUDE.md`, incluye en la propuesta el de respaldo del perfil P-02 de `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md`, que solo importa `AGENTS.md`. Si ya tiene uno, comprueba que lo importe y no lo reemplaces.
   - En los tres casos: revisa los archivos que se cargan en cada sesión, es decir, reglas, entrada y `CLAUDE.md`. Señala las instrucciones escritas para la primera recepción que quedaron como permanentes, por ejemplo lecturas iniciales extensas, y si el estado del proyecto, incluida una pausa, no consta en ellos. Propón la línea de estado del componente 05, con estado y decisión. Si el archivo de reglas lleva versiones de entregables, cortes o historia, propón sacarlos a la memoria. Si el proyecto repite el estado o la versión del kit en otros documentos, propón sustituir esas repeticiones por un enlace a la memoria.
   - En los tres casos, como cambios aparte que el usuario puede aceptar o no: si la memoria no empieza con un estado vigente breve, propón separarlo y pasar lo fechado a un archivo de historia, mostrando cómo queda el estado; si el registro de fuentes guarda instrucciones del responsable, propón moverlas a decisiones; si no hay Git, propón Git local en vez de carpetas de respaldo. Renombrar lo existente según la convención de nombres del componente 03 se propone solo si el usuario lo pide, con la lista de cambios y los enlaces y comandos que los nombran.
6. No muevas, renombres ni borres nada sin aceptación. Escribe solo después de que el usuario acepte, y registra en la memoria persistente la versión del kit adoptada, la fecha y qué se dejó sin adoptar. Si hay Git, el commit previo a la adopción es el respaldo; sin Git, un solo respaldo de los archivos que cambian, sin manifiestos de huellas.

Al terminar: si lo siguiente es `/kit-revisar`, el nivel sigue siendo el más capaz; si es retomar el trabajo, el intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
