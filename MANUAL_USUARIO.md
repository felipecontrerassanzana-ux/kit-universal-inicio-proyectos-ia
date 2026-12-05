# Manual de usuario del Kit Universal de Inicio de Proyectos con IA

Versión del kit 4.0.0 · 2026-11-30. Este manual explica cómo conducir un proyecto con una IA usando el kit, sea cual sea la aplicación que uses. No hace falta programar.

Por dónde empezar, según lo que necesites:

- **Es tu primera vez:** lee «Qué es el kit y qué necesitas», «Antes de empezar» y «El ciclo de un proyecto».
- **Ya tienes un proyecto en marcha:** ve a «Recibir un proyecto que viene de otra aplicación» o a «Actualizar un proyecto a una versión nueva del kit».
- **Quieres pedir mejor o revisar lo que hace la IA:** «Cómo pedir las cosas» y «Cómo revisar lo que hace la IA».
- **Se te agota el límite de uso:** «Modelos y ahorro de sesiones».
- **Un término no te suena:** el «Glosario», al final.

## Qué es el kit y qué necesitas

El kit es una forma de trabajar con una IA en proyectos que duran más de una conversación. Su idea central es que el proyecto vive en sus archivos, no en el chat. Las reglas, el estado, las decisiones y lo que falta quedan escritos en su carpeta. Así puedes cerrar una sesión, abrir otra días después, o cambiar de aplicación, y la IA retoma desde donde quedó sin que tengas que volver a explicarlo.

El kit no se copia al proyecto. Queda en su propia carpeta y la IA lo lee como referencia.

Para usarlo necesitas una IA que trabaje sobre tu equipo: que abra la carpeta del proyecto, lea y escriba archivos y ejecute comandos. Un chat que solo funciona en el navegador no sirve, porque no puede llevar los archivos del proyecto. El kit tiene guía de inicio para tres aplicaciones:

| Aplicación | Guía |
|---|---|
| Claude Code, de Anthropic | [Comandos del kit](Recursos/Adaptadores/Comandos/README.md) y [adaptador para Claude Code](Recursos/Adaptadores/Claude/README.md) |
| ChatGPT Codex, de OpenAI | Guía en preparación; ver el [adaptador para Codex](Recursos/Adaptadores/Codex/README.md). En terminal y VS Code, los comandos se escriben con `$` (`$kit-retomar`) o se eligen con `/skills` |
| OpenCode | En preparación. Los comandos del kit ya se instalan en ella y se escriben con `@` en lugar de `/` |

Otras aplicaciones con acceso a archivos pueden funcionar, pero no tienen guía todavía. Sus capacidades están en los [perfiles de aplicación](Recursos/Adaptadores/PERFILES_DE_APLICACION.md); lo observado y lo pendiente de probar, en [Estado y límites del README](README.md#estado-y-límites).

## Antes de empezar

### Requisitos

| Nivel | Qué | Para qué |
|---|---|---|
| Obligatorio | Una de las tres aplicaciones, con su cuenta | Todo |
| Obligatorio | Git | Llevar el historial de cada proyecto: cada trabajo terminado y cada cierre de sesión quedan como una versión, y se puede ver qué cambió o volver atrás. Funciona en tu equipo, sin cuenta ni internet |
| Obligatorio para actualizar el kit | Una cuenta de GitHub con acceso al repositorio del kit | El kit se obtiene de un repositorio privado y se actualiza desde ahí; sin esa cuenta no hay actualizaciones. El instalador abre el inicio de sesión y no pide ni guarda tu contraseña |
| Para los comandos y las herramientas | Python 3.9 o posterior, con los módulos PyMuPDF y Pillow (el instalador los instala con la casilla de Python; a mano, `python -m pip install pymupdf pillow`); Chrome o Edge para generar PDF | Instalar los comandos del kit, hacer inventarios, revisar la redacción y generar informes en PDF |

Sin Python, el método funciona igual con pedidos en tus palabras, pero pierdes los comandos y las herramientas.

### Cinco pasos

1. **Copia el kit a una carpeta de tu equipo,** la que prefieras, por ejemplo dentro de `Documentos`. Si después la mueves, el instalador lo resuelve: en su pestaña Mantenimiento, «Reinstalar los comandos».
2. **Verifica los requisitos.** En Windows, lo más corto es abrir `Instalador del kit.cmd`, en la carpeta del kit. Lo abres tú, desde la carpeta; la sesión de IA no lo ejecuta. El instalador:

   - revisa el equipo y muestra qué falta;
   - instala, solo si lo aceptas, Git y Python, y también Claude Code o ChatGPT con Codex si faltan;
   - deja los comandos del kit en las aplicaciones que elijas;
   - te pide la carpeta de tus proyectos y la guarda;
   - después te sirve para mantener el kit: «Actualizar el kit», «Mover carpeta» y reparar rutas;
   - si quieres, crea en el escritorio un acceso por proyecto que lo abre en VS Code, el editor, y lo instala si falta.

   Cómo se usa está en la [guía del instalador](<Recursos/Herramientas/Instalador/Guía del instalador.md>). Si prefieres hacerlo a mano, o no usas Windows, abre la aplicación de IA en cualquier carpeta y pídele que lo verifique:

   > Antes de empezar, verifica los requisitos del kit. Comprueba que puedes escribir en esta carpeta y leer el kit en [ruta del kit], y qué versiones de Git y Python hay instaladas. Si falta algo, dime qué es y cómo instalarlo, sin instalar nada todavía.

   En Windows, a mano, Git se instala con `winget install -e --id Git.Git` y Python con su gestor oficial: `winget install -e --id Python.PythonInstallManager` y después `pymanager install default`. Después, la guía de tu aplicación dice cómo instalar los comandos del kit.
3. **Crea tu carpeta de proyectos,** por ejemplo `Proyectos IA`, y dentro una por proyecto, con un nombre natural: `Sitio web de la empresa`. Si usas el instalador, ya la eligió contigo: `kit-iniciar` propone crear cada proyecto nuevo dentro de ella, y `kit-retomar` avisa si abres un proyecto que está fuera.
4. **Abre la carpeta del proyecto en la aplicación.** Cada sesión trabaja un solo proyecto: no abras dos a la vez. Cómo se abre depende de la aplicación y está en su guía.
5. **Inicia,** como se explica más abajo, en «El ciclo de un proyecto».

## Quién decide qué

Tú decides: el propósito, las prioridades, los límites y todo lo que cambie el rumbo del proyecto. La IA investiga, analiza, propone y ejecuta lo que autorizaste. Puede recomendar, pero no aprobar sus propias propuestas.

No necesitas saberlo todo al empezar. Basta con explicar qué quieres conseguir y para quién; los detalles se van definiendo por etapas.

## Qué queda en la carpeta de un proyecto

Al iniciar un proyecto con el kit, la IA te propone una organización y, cuando la apruebas, crea unos pocos archivos que sostienen la continuidad:

| Archivo | Para qué sirve |
|---|---|
| `AGENTS.md` | Las reglas que la IA sigue en este proyecto. Empieza con una línea de estado: si el proyecto está en ejecución o pausado, y por qué decisión |
| `CLAUDE.md` | Solo en Claude Code: una línea que le indica leer `AGENTS.md`. ChatGPT Codex y OpenCode leen `AGENTS.md` directamente |
| `INICIO_PROYECTO.md` | El orden en que la IA lee el proyecto al empezar cada sesión |
| Memoria persistente | El estado vigente, breve: qué se hizo, qué falta y qué sigue. Lo antiguo pasa a un archivo de historia, que no se reescribe |
| Decisiones | Lo que tú decidiste, con su fecha y su motivo |
| Bitácora de sesiones | Una línea por sesión: cuándo y qué se hizo |
| Bandeja de aportes | La carpeta donde dejas tus documentos, por ejemplo `Documentos/00 Aportes del usuario/` |

Los registros que solo crecen (la historia de la memoria, las decisiones, el registro de cambios y la bitácora) no se resumen ni se recortan. Cuando uno pasa de unos 200 KB, la IA te propone dividirlo en un índice y tramos, sin cambiar una palabra de su texto, para no tener que leerlo entero en cada sesión. Solo lo hace si lo autorizas.

Además, el proyecto lleva su historial en Git, aunque no sea de programación: cada trabajo terminado y cada cierre quedan como una versión de los archivos, y se puede volver atrás. Si el proyecto lleva un registro de cambios (`CHANGELOG.md`), cada entrega queda anotada con los documentos que cambió; la IA te propone una etiqueta de Git para esa entrega, y con ella se puede recuperar un documento tal como estaba. Si falta Git, la IA lo resuelve en el momento, con tu permiso: si Git no está instalado, puedes usar el instalador del kit o pedirle que lo instale ella; si la carpeta todavía no tiene repositorio, lo inicia.

El resto de la estructura se adapta a cada proyecto. No hay un número obligatorio de carpetas, y la organización crece cuando la información lo necesita.

## El ciclo de un proyecto

Un proyecto pasa por estos momentos. En cada uno puedes usar el comando de tu aplicación, si lo tiene, o pedirlo con tus palabras.

En este manual se muestran los nombres sin prefijo. Para escribirlos, añade `/` en Claude Code (`/kit-retomar`), `$` en Codex en terminal o VS Code (`$kit-retomar`), o `@` en OpenCode (`@kit-retomar`). En Codex también puedes elegirlos con `/skills`.

### Sesiones y estados

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Recursos/Imagenes/sesion_por_dentro_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="Recursos/Imagenes/sesion_por_dentro_claro.svg">
  <img alt="Retomar lee las fuentes, contrasta Git e informa estado, permisos y pendientes. Trabajar ejecuta lo autorizado y propone lo que falta decidir. Cerrar actualiza memoria y registros, guarda con permiso vigente y verifica el resultado; informa lo pendiente. Tras un cierre completo, la persona abre otra conversación según su cliente y retoma desde los archivos. Los comandos se muestran sin prefijo." src="Recursos/Imagenes/sesion_por_dentro_claro.svg">
</picture>
</p>

Cada sesión empieza leyendo y termina escribiendo. En medio, el trabajo avanza por partes: pides, la IA ejecuta lo autorizado y propone lo que falta decidir; cada parte terminada queda como una versión en Git antes de pasar a la siguiente. Si la parte es un documento que leerá una persona, se trabaja con `kit-redactar`, y si es un informe, con `kit-informe`. El cierre no da la sesión por terminada hasta comprobar que todo quedó escrito.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Recursos/Imagenes/estados_del_proyecto_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="Recursos/Imagenes/estados_del_proyecto_claro.svg">
  <img alt="Vista de ejecución y pausa, no catálogo completo de estados. La entrada mediante kit-iniciar, kit-adoptar o kit-recibir depende del diagnóstico y conserva el estado y los permisos existentes. Cambiar de aplicación no levanta una pausa. En ejecución, cada sesión retoma, trabaja dentro del alcance autorizado y cierra. kit-pausar registra la pausa; solo se realizan excepciones expresamente autorizadas. kit-reactivar registra la decisión humana y su alcance. Una versión nueva se adopta por decisión de la persona, sin reorganizar el proyecto." src="Recursos/Imagenes/estados_del_proyecto_claro.svg">
</picture>
</p>

El diagrama muestra las transiciones entre ejecución y pausa; no enumera todos los estados admitidos por el kit. Entrar al kit o cambiar de aplicación conserva el estado y el alcance que el proyecto ya tenga. Pausar es una decisión tuya, con su motivo escrito; mientras dura, la IA no hace trabajo nuevo salvo una revisión que autorices expresamente, y al retomar solo te recuerda la pausa. Reactivar también lo decides tú, con el alcance que quieras. Cuando sale una versión nueva del kit, el proyecto no cambia solo: la adopta con `kit-adoptar` cuando lo decides.

Al reactivar, la IA comprueba que la memoria y los registros operativos exigidos por el proyecto reflejen tu decisión. El acta de pausa se conserva como historia. Si pides una revisión, la IA contrasta las fuentes vigentes y propone correcciones: una pausa antigua no es por sí sola una contradicción, y revisar no autoriza cambiar código o manifiestos.

### Iniciar un proyecto nuevo

Con la carpeta abierta en la aplicación, aunque esté vacía, pide el inicio. Si no explicas el propósito, la IA te pregunta brevemente qué quieres hacer, para quién y qué resultado buscas primero. Con eso lee el kit y te presenta un diagnóstico y una propuesta de organización. No escribe nada hasta que lo apruebes.

Si todavía solo quieres explorar una idea, dilo:

> Quiero conversar sobre una idea para [necesidad]. Todavía no hay nada decidido. Ayúdame a entender alternativas y responde en el chat, sin crear archivos.

### Recibir un proyecto que viene de otra aplicación

Una recepción corresponde cuando hay que comprender y evaluar un proyecto todavía no recibido, o cuando el encargo pide revisar su conducción. El recorrido es recibir, acordar la adopción y realizar la revisión que corresponda a su situación:

1. **Recibir:** la IA inventaría la carpeta, lee las reglas, la memoria y las decisiones que encuentre, y te informa en qué estado está. No cambia nada.
2. **Adoptar:** te propone, en una tabla, qué le falta al proyecto para seguir el kit y qué criterios anteriores conviene actualizar, sin reorganizarlo. Contrasta las particularidades del proyecto con el método vigente y te explica cuáles recomienda conservar y por qué; tú decides las diferencias antes de que escriba.
3. **Revisar:** lee el proyecto entero y escribe una revisión, para que quien lo conduce tenga una visión completa y no solo el último corte.

Si solo cambias de aplicación sobre la misma carpeta de un proyecto que ya sigue el kit, basta con `kit-retomar`: conserva la memoria, las decisiones, el alcance autorizado y la pausa. No hace falta recibirlo de nuevo.

### Actualizar un proyecto a una versión nueva del kit

Primero está el kit mismo. Cuando sale una versión nueva, el instalador lo avisa al abrirse y `kit-retomar` también. En la pestaña Mantenimiento del instalador, «Actualizar el kit» trae la última versión publicada y reinstala los comandos; solo funciona si el kit se copió con Git y tu cuenta de GitHub tiene acceso a su repositorio.

Una actualización puede cambiar las carpetas internas del kit. Si el instalador pide reabrir la ventana, ciérrala y vuelve a ejecutar `Instalador del kit.cmd` desde la raíz del kit. Si tu copia anterior no tenía el puente de actualización y falla al continuar después de descargar los cambios, vuelve a abrir ese mismo archivo y revisa el resultado. Un aviso de reparación pendiente indica qué referencias necesitan atención; compruébalas antes de considerar la actualización completa. Los ganchos existentes conservan su activación y sus permisos.

Actualizar el kit no cambia los proyectos ya iniciados: cada uno adopta la versión nueva cuando tú lo decides, con el mismo paso de adoptar. La IA lee qué cambió en el kit desde la versión que declara el proyecto y te propone solo lo necesario, sin renombrar ni reorganizar lo existente. Entre lo que revisa están la ruta del kit o un marcador sin resolver que haya quedado escrito en las reglas del proyecto, y los registros históricos que ya pasan de unos 200 KB.

También distingue las decisiones que siguen vigentes de los criterios heredados de una versión anterior y de los pedidos para una entrega concreta. Si antes pediste recortar una memoria, ese pedido no se convierte por sí solo en un límite permanente: la adopción contrasta su alcance con el máximo orientativo vigente y te propone el criterio que conviene usar. La memoria puede crecer si necesita conservar contexto actual, sin alargarla para llenar ese máximo.

### Retomar una sesión

Al empezar cada sesión, la IA lee enteros, sin importar su tamaño, los documentos que deciden cómo seguir: el estado vigente, el plan y lo que el proyecto manda leer al inicio. Un programa del kit reúne antes los datos mecánicos, como si cambiaste la carpeta de lugar o qué quedó guardado en Git.

Después de leer, la IA pide al programa que compruebe si abrió todos los archivos obligatorios. El programa examina el registro de la conversación: admite Claude Code y, desde la versión 3.27.2, Codex con la sesión identificada y resultados de lectura verificables. En Codex se observó en VS Code. Una lectura recortada o que no se pueda atribuir debe completarse; OpenCode y las sesiones sin registro compatible declaran qué leyeron entero, en parte o no pudieron leer. Los otros clientes de Codex conservan observación propia pendiente. Comprobar aperturas tampoco demuestra comprensión. El [adaptador de Codex](Recursos/Adaptadores/Codex/README.md#cobertura-de-lecturas) explica las formas admitidas.

La IA contrasta lo leído con los archivos y con lo último guardado en Git. Informa las lecturas que no pudo completar y el efecto de cualquier comprobación pendiente; después presenta las diferencias, el trabajo habilitado y cómo seguir. Si el proyecto está pausado, no lo retoma por su cuenta.

### Trabajar

Durante la sesión pides, apruebas y revisas. Las secciones «Cómo pedir las cosas» y «Cómo revisar lo que hace la IA» explican cómo hacerlo.

Puedes pedir una parte concreta, revisar su propuesta y aprobar los cambios correspondientes. Si entregas antecedentes, indica qué son y qué autoridad tienen; la sección [Aportar documentos](#aportar-documentos) explica cómo guardarlos. La IA conserva las decisiones y te informa qué resultado obtuvo, cómo lo comprobó y qué sigue pendiente.

Las pruebas y los análisis técnicos se ejecutan solo en tu equipo, en todos los proyectos. La IA no debe activar ni reintentar pruebas en GitHub Actions. Antes de subir o integrar, comprueba también los automatismos: una subida puede disparar pruebas aunque no se lance una orden manual. Los flujos de pruebas deben quedar desactivados con los permisos correspondientes; el resultado local sirve como evidencia para revisar e integrar. Una copia antigua del proyecto incorpora esta regla al adoptar; cambiar el texto no desactiva por sí solo sus flujos existentes.

**Si tu proyecto incluye programación y pruebas automáticas**, la IA declara en un archivo `pruebas.json` qué pruebas protegen qué código y corre solo las que corresponden a lo que cambió. Antes explica qué podría fallar y qué pruebas lo detectarían; aprovecha los resultados anteriores que sigan siendo válidos. Publicar o entregar no obliga por sí solo a repetir todas: una revisión completa necesita un motivo concreto. Se apoya en la herramienta opcional de [pruebas por alcance](Recursos/Herramientas/Pruebas/README.md); un proyecto que ya sigue el kit adopta esta regla con `kit-adoptar`.

### Cerrar la sesión

Antes de terminar, pide el cierre. La IA deja al día el estado vigente de la memoria, registra las decisiones de la sesión y añade la línea a la bitácora. Si hay Git, guarda los cambios o te propone hacerlo. Al final comprueba que todo quedó escrito y guardado, y te dice si ya puedes abrir una conversación nueva. Pedir el cierre dos veces no duplica nada. Si una sesión se corta a mitad del cierre, la próxima vez que retomes la IA te lo avisa antes de seguir. Lo mismo si el cierre queda con algo pendiente, como un commit que espera tu confirmación. La próxima sesión depende de este paso: un cierre bien hecho permite retomar sin el chat anterior.

### Pausar y reactivar

Pausar es una decisión tuya y se pide expresamente. La IA deja escrito por qué se pausa, qué condición tiene que cumplirse para volver y cómo retomar. Un proyecto que lleva tiempo sin tocarse no está pausado por eso.

En Claude Code, al pausar la IA puede ofrecerte un bloqueo que le impide escribir en la carpeta. Para reactivar, tú lo quitas a mano: la IA no puede hacerlo, y te dirá qué borrar. En las otras aplicaciones, la pausa conserva su obligación aunque no exista ese bloqueo técnico.

Para reactivarlo, indica con qué alcance: todo el proyecto o solo una parte. La IA lo registra como decisión. Si reactivas solo una parte, el proyecto queda en ejecución con ese alcance escrito, y lo demás sigue suspendido hasta que lo indiques.

### Escribir un documento para personas

Un README, un manual, una guía o una propuesta los lee alguien que no estuvo en el trabajo. Antes de redactar, la IA acuerda contigo quién lo lee y qué necesita entender o decidir. Si el documento es nuevo, te muestra primero el esquema. Después comprueba cada afirmación en su fuente, lo relee entero y te muestra cada versión antes de darla por integrada. Al final falta tu parte: que lo lea de corrido alguien ajeno al trabajo. Los criterios están en el [método de narrativa](Metodos/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md#revisión-editorial).

### Preparar un informe

Cuando hay que informar a alguien de fuera del trabajo, como una gerencia, un dueño o un cliente, se sigue el mismo proceso. Además, la IA acuerda contigo quién firma, quién lee y qué decisión se busca, y el tipo de informe: de cierre, de avance o una propuesta para decidir. Revisa la redacción en cada versión y genera el PDF con la identidad que aporte el proyecto. La estructura está en la [plantilla de informe ejecutivo](Recursos/Plantillas/12_INFORME_EJECUTIVO.md).

### Cómo se hace en cada aplicación

Los nombres de la tabla llevan el prefijo de tu aplicación, indicado al comienzo de [El ciclo de un proyecto](#el-ciclo-de-un-proyecto).

| Momento | Comando del kit | Pedido con tus palabras, en cualquier aplicación |
|---|---|---|
| Iniciar | `kit-iniciar` | «Lee íntegramente [ruta del kit]/Inicio/INICIADOR.md y aplícalo para iniciar un proyecto en esta carpeta» |
| Recibir | `kit-recibir` | «Recibe este proyecto según el kit: inventaría, lee sus reglas y su memoria, e infórmame su estado sin cambiar nada» |
| Adoptar o actualizar | `kit-adoptar` | «Propón cómo adoptar la versión vigente del kit en este proyecto, sin escribir hasta que lo apruebe» |
| Revisar entero | `kit-revisar` | «Haz una revisión integral de este proyecto y propón dónde escribirla» |
| Retomar | `kit-retomar` | «Retoma el proyecto desde sus archivos, según el componente 06 del kit» |
| Cerrar la sesión | `kit-cierre` | «Cierra la sesión: deja al día el estado vigente de la memoria, las decisiones y la bitácora» |
| Pausar | `kit-pausar` | «Pausa el proyecto según el componente 08 del kit» |
| Reactivar | `kit-reactivar` | «Levanta la pausa con este alcance: [alcance]» |
| Documento para personas | `kit-redactar` | «Escribe [documento] para [lector] con la revisión editorial del método de narrativa del kit» |
| Informe | `kit-informe` | «Prepara un informe para [destinatario] según la plantilla 12 del kit» |
| Reordenar archivos | `kit-reorganizar` | «Reordena [carpeta] por tema sin romper enlaces» |
| Pasar audios a texto | `kit-transcribir` | «Transcribe los audios de [carpeta] con la herramienta de transcripción del kit, sin tocar los originales» |

Los comandos siguen cada paso sin que tengas que recordarlo. Los pedidos con tus palabras funcionan porque las reglas del proyecto están en `AGENTS.md`, pero dependen más de cómo los pidas. El instalador deja los comandos en las aplicaciones que elijas; la [guía de comandos](Recursos/Adaptadores/Comandos/README.md) explica su instalación.

## Cómo pedir las cosas

### Di qué tipo de trabajo quieres

| Lo que necesitas | Cómo pedirlo | Qué recibes |
|---|---|---|
| Opinión | «¿Qué opinas de esta idea? Solo conversemos.» | Una valoración con sus límites y alternativas, en el chat |
| Comparación | «Compara estas opciones con lo que te entregué; no escribas archivos.» | La comparación y las dudas relevantes |
| Investigación | «Investiga fuentes públicas para responder estas preguntas, sin guardar nada todavía.» | Fuentes y hallazgos en el chat |
| Propuesta | «Presenta una propuesta para revisar, todavía sin ejecutarla.» | Alcance, fundamento, resultado esperado y pendientes |
| Documentación | «Crea estos documentos en esta carpeta.» | Los archivos y la memoria al día |
| Prototipo | «Implementa esta maqueta local aprobada, sin conectar servicios ni publicar.» | El prototipo y lo que se comprobó |

Investigar y guardar son dos acciones distintas; si quieres ambas, pídelas juntas. Publicar o implementar se autoriza aparte.

Si en un mensaje das una orden explícita y además preguntas una opinión, la IA hace lo ordenado dentro de su alcance y responde la pregunta. Si preguntas si conviene hacerlo, responde primero y espera tu decisión.

### Explica el encargo

Cuando los tengas, da estos seis datos. Los que falten pueden quedar pendientes; la IA pregunta solo lo que le impide avanzar.

1. **Objetivo:** qué problema resolver o qué decisión hacer posible.
2. **Destinatario:** quién usará el resultado.
3. **Insumos:** qué material tienes y qué falta.
4. **Tipo de trabajo:** conversar, investigar, documentar o ejecutar.
5. **Límites:** qué acciones, cuentas, datos o carpetas quedan fuera.
6. **Resultado:** qué esperas recibir y cómo sabrás que está bien.

### Aprueba con claridad

«Me gusta» sirve para seguir conversando, pero no le dice a la IA qué archivos cambiar. «Hazlo» basta cuando se refiere a una acción concreta que la IA acaba de describir. Si había varias alternativas, di cuál:

> Apruebo la alternativa B para la estructura. Crea ahora las carpetas y los documentos indicados, sin redactar contenidos finales. Después dime qué creaste y qué quedó pendiente.

Una vez aprobado algo, no necesitas aprobar cada archivo de esa misma tarea. La IA vuelve a preguntarte solo si el alcance cambia o si aparece una decisión que te corresponde.

Las decisiones conviene escribirlas tú. Si pegas un texto preparado en otra conversación y contiene una decisión que te corresponde, como pausar o adoptar, la IA te pedirá confirmarla con tus palabras. Una frase tuya antes del texto, por ejemplo «estas son mis decisiones», evita esa ida y vuelta.

## Cómo revisar lo que hace la IA

### Sus propuestas

Pide que explique por qué recomienda algo, qué lo respalda, qué supone y qué falta comprobar. Frases útiles:

> Eso es una propuesta, no una decisión. Compárala con lo que habíamos acordado antes de cambiarlo.

> ¿Qué comprobaste y qué estás infiriendo? Dime de dónde lo sacaste.

> Mantén el alcance aprobado. Deja esta mejora anotada para conversarla, sin ejecutarla.

Una respuesta larga no prueba que el trabajo sea riguroso. Que varias IAs coincidan tampoco prueba que tengan razón.

### Sus comprobaciones

Pide que separe lo que hizo, lo que comprobó y lo que no pudo comprobar. Abrir un archivo no es revisarlo, generar una página no prueba que funcione y entregar un texto en el chat no significa que quedó guardado. Si la IA dice «listo», debe poder decir cómo lo comprobó.

### Si la IA se adelanta

Si hace algo que no pediste, detenla:

> Detén los cambios. Yo había pedido una opinión. Dime qué leíste, qué creaste o modificaste y qué entendiste como autorización. No reviertas nada todavía; primero propón cómo volver al estado anterior sin perder otros cambios.

Revisar antes de revertir evita daños mayores. Que algo se pueda deshacer no lo convierte en autorizado.

Durante un trabajo ya autorizado, una pregunta tuya al margen no lo cancela. Si quieres detenerlo para conversar, dilo: «Pausa la ejecución; ahora solo quiero evaluar esta alternativa».

### Si propone mejoras

Puedes pedirle que sea propositiva: «Si ves una mejora relevante, explica qué aporta y conversemos antes de aplicarla; mientras tanto, sigue con lo acordado». Conversar una mejora no la autoriza a aplicarla ni a guardarla como decisión.

## Aportar documentos

Pide a la IA la ruta de la bandeja de aportes. Allí puedes dejar PDF, imágenes, planillas o notas. Avisa cuando agregues algo, porque la aplicación puede no notarlo sola.

Explica qué es cada aporte. Un documento es, por defecto, un antecedente para evaluar, no una orden:

> Este PDF es una propuesta de un proveedor. Rescata las ideas útiles, pero no tomes sus afirmaciones como aprobadas.

Si una parte es obligatoria, dilo con precisión: «La sección 3 de este documento es una regla aprobada para este entregable».

### Bandeja de aportes al iniciar o adoptar

Antes de agregar originales a Git, elige cómo respaldarlos: en Git después de revisarlos, o fuera de Git con un respaldo declarado y comprobado. El índice de recepción permanece versionado en ambos casos. La IA conserva los originales y registra su huella SHA-256 para comprobar integridad. La [guía de base y aportes](Recursos/Herramientas/Sesion/BASE_PROYECTO.md) explica la simulación y la creación de archivos ausentes; tus archivos existentes requieren una propuesta de conciliación.

No dejes contraseñas ni claves en la bandeja ni en ningún archivo del proyecto.

## Organización y nombres

La estructura de carpetas es del proyecto, no se copia entera del kit. Pide a la IA un árbol propio que distinga lo que ya existe, lo que se necesita ahora y lo que se prevé. Cuando el contenido crezca, pídele revisar si sigue siendo fácil encontrar las cosas; la respuesta puede ser dejarlo como está. Si se reordena, la IA anota cada movimiento en una tabla del proyecto y lo aplica con una [herramienta](Recursos/Herramientas/Mudanza/README.md) que corrige los enlaces, también los de los registros históricos sin cambiarles una palabra, y que no deja ninguno roto.

Los nombres nuevos son naturales, con espacios, tildes y ñ, como `02 Diseño/` o «Informe de avance 2026-10-20.pdf». Van sin espacios, tildes ni ñ solo donde eso rompería algo. Son los archivos que una aplicación busca con un nombre fijo, como `AGENTS.md`; el código y los scripts; lo que se publica en la web o se sube por FTP, y lo que un comando usa por ruta. Lo existente no se renombra salvo que lo pidas. El detalle está en el [componente 03](Inicio/03_ESTRUCTURA_BASE_CARPETAS.md).

Si mueves una carpeta completa, sus enlaces internos conservan la relación entre archivos. Las rutas absolutas que apuntaban al lugar anterior necesitan corrección; también los enlaces relativos que cruzan el límite de lo movido, por ejemplo hacia otro proyecto. La ruta al kit debe seguir apuntando a su ubicación vigente. Pide a la IA que use la [herramienta para mover proyectos](Recursos/Herramientas/Mudanza/README.md): primero muestra qué cambiaría, y recién cuando lo apruebas lo reescribe. Después hay que regenerar los accesos directos y abrir de nuevo la carpeta en tu aplicación.

En Windows también puedes mover una carpeta entera con sus proyectos desde la pestaña «Mover carpeta» del instalador. Copia, comprueba que la copia es idéntica y corrige las rutas, y solo te deja borrar el original si no quedó ninguna referencia a la ruta antigua. Si algo quedó mal después, la pestaña tiene una opción para revisar y reparar las rutas.

Si usas un servicio remoto, como GitHub o GitLab, guardar en tu equipo, subir a un repositorio y publicar un producto son tres acciones distintas, y cada una se autoriza por separado.

## Modelos y ahorro de sesiones

Muchas aplicaciones dejan elegir entre modelos de distinta capacidad. El más capaz consume más del límite de uso de tu cuenta. El kit recomienda tres niveles:

| Tarea | Nivel |
|---|---|
| Iniciar, recibir, adoptar o revisar entero un proyecto; decidir su estructura; resolver una contradicción entre documentos | Más capaz |
| Escribir un documento para personas: el esquema, el primer borrador y la revisión final | Más capaz |
| Retomar, cerrar la sesión, pausar, aplicar cambios ya decididos, corregir un documento entre versiones | Intermedio |
| Consultar el estado o hacer una pregunta puntual | Rápido |

Recibir un proyecto va en el nivel más capaz por una prueba real. Con el intermedio, una recepción siguió el procedimiento, pero dejó archivos sin leer y afirmó una contradicción que no existía. La IA te avisa al empezar si la tarea pide otro nivel, y seguir con el que tienes es una decisión válida. Qué modelo corresponde a cada nivel depende de la aplicación: para Claude Code está en [MODELOS.md](Recursos/Adaptadores/Claude/MODELOS.md); para las demás aplicaciones, los niveles por capacidad, cómo cambiar de modelo y el modo reducido para modelos o contextos chicos están en [NIVELES_DE_MODELO.md](Recursos/Adaptadores/NIVELES_DE_MODELO.md).

El modo reducido acota las lecturas y operaciones, pero continúa los pasos que ya autorizaste. La IA se detiene cuando necesita una decisión, un permiso o información imprescindible, o si tú has pedido confirmar cada paso. Esto no modifica los permisos que pide la aplicación.

En Codex, si falta el aviso del modelo, el comando intenta identificarlo automáticamente en el registro del turno actual antes de preguntarte. Con datos compatibles puedes retomar sin declarar el modelo a mano. Esa lectura no cambia tu selección ni aprueba los ganchos; si no puede identificar el turno de forma fiable, lo informa y te consulta cuando haga falta.

Tres hábitos ahorran más que elegir bien el modelo (las reglas completas, con lo observado y lo que no se adopta, están en [AHORRO_DE_CONTEXTO.md](Recursos/Adaptadores/AHORRO_DE_CONTEXTO.md)):

- **Cierra y abre sesiones en vez de alargarlas.** Cada mensaje de una conversación larga vuelve a cargar todo lo anterior. Al terminar una tarea, cierra la sesión y empieza la siguiente en una nueva: el proyecto se retoma desde sus archivos.
- **Revisa un proyecto entero solo cuando vas a trabajarlo.** Es de lo más caro que hace el kit.
- **Escribe tú las decisiones en vez de pegarlas,** para evitar la confirmación.

En Claude Code puedes activar además un [aviso opcional](Recursos/Adaptadores/Claude/README.md#aviso-de-conversación-larga) que te dice cuándo la conversación ya pasó de 150.000 tokens de contexto y conviene cerrar y empezar otra.

### Cómo se encadenan las sesiones

Una conversación nueva recupera lo que quedó guardado en los archivos del proyecto. Antes de abrirla, pide el cierre y comprueba su resultado. El ciclo es:

1. **Retomar:** `kit-retomar` lee las fuentes obligatorias, contrasta el estado y propone qué sigue, conservando permisos y pausas.
2. **Trabajar** una tarea dentro del alcance autorizado. La IA propone lo que requiera una decisión nueva.
3. **Pedir el cierre:** `kit-cierre` actualiza memoria y registros, guarda con los permisos vigentes y comprueba el resultado. Si queda algo incompleto, lo informa para resolverlo antes de continuar.
4. **Abrir una conversación nueva**, con la acción de tu aplicación y cliente, y volver a `kit-retomar`. Cerrar con el kit no abre el chat por ti. La [lista por cliente](Recursos/Adaptadores/NIVELES_DE_MODELO.md#cómo-abrir-una-conversación-nueva-en-cada-aplicación) indica la acción correspondiente.

```text
Retomar desde archivos → trabajar una tarea → pedir cierre
                                                ↓
                                  comprobar resultado y pendientes
                                                ↓
                              cierre completo: conversación nueva
                                  con la acción de tu cliente
                                                ↓
                                     retomar desde archivos
```

Qué vive dónde, y qué pasa con ello al empezar una conversación nueva:

| Qué | Dónde vive | En la conversación nueva |
|---|---|---|
| Reglas del proyecto | `AGENTS.md` y, si existe, `CLAUDE.md` | Se cargan según el mecanismo de entrada configurado para la aplicación |
| Estado, decisiones y pendientes | Memoria y registros responsables del proyecto | Los lee `kit-retomar`; el cierre debe dejarlos al día |
| Cuándo y qué se hizo en cada sesión | Bitácora | Siguen ahí |
| Cambios del proyecto | Archivos y versiones en Git, requisito del kit | Siguen ahí |
| Una idea conversada o una decisión sin registrar | Solo la conversación | No pasa automáticamente a los archivos; pide registrarla cuando corresponda, distinguiendo propuesta y decisión |

El modelo se elige en la aplicación; los documentos del proyecto no lo cambian. En Claude Code se usa `/model` (ver [MODELOS.md](Recursos/Adaptadores/Claude/MODELOS.md)). En ChatGPT Codex se elige con el control bajo el cuadro de texto o con `/model` en terminal (ver los [modelos de Codex](Recursos/Adaptadores/Codex/MODELOS.md)). Los comandos del kit recomiendan un nivel; tú decides si cambias o sigues con el actual.

Para otra tarea, abre una conversación nueva y retoma desde los archivos, con la acción de tu cliente indicada en el paso 4. Reabrir el chat anterior trae su contexto; compactarlo resume y continúa en él; borrar el historial es otra acción. Cerrar con el kit guarda la continuidad, pero no realiza ninguna de esas acciones por ti.

## Glosario

| Término | Qué significa |
|---|---|
| Núcleo | Los componentes de [Inicio](Inicio), que valen para todo proyecto |
| Bloque de reglas | Las reglas de trabajo de la IA, en el [componente 05](Inicio/05_AGENTS_PLANTILLA.md). El `AGENTS.md` de cada proyecto las lleva |
| Comando | Una instrucción del kit que se escribe en el chat: `/kit-retomar` en Claude Code, `$kit-retomar` en Codex en terminal o VS Code, `@kit-retomar` en OpenCode. Guía a la IA paso a paso con las reglas del kit |
| Iniciador | El texto con que se arranca un proyecto nuevo cuando la aplicación no tiene comandos: [Inicio/INICIADOR.md](Inicio/INICIADOR.md) |
| Orquestador | La IA que conduce el proyecto |
| Memoria persistente | El archivo con el estado vigente del proyecto. Lo antiguo pasa a su historia |
| Corte | El estado del proyecto en un momento dado, tal como queda escrito en la memoria |
| Método transversal | Una forma de trabajar que sirve en cualquier proyecto, como comparar alternativas o escribir con hilo conductor |
| Módulo | Un método para un tipo de proyecto, como sitios web o procesos. Se elige solo si hace falta; muchas veces basta el núcleo |
| Recepción | Tomar un proyecto que conducía otra IA, en su lugar y sin copiarlo |
| Adopción | Sumar a un proyecto lo que pide el kit, o actualizarlo a una versión nueva, sin reorganizarlo |

## Alcance de este manual

Este manual explica cómo usar el kit. Lo que la IA debe seguir está en el bloque de reglas del [componente 05](Inicio/05_AGENTS_PLANTILLA.md) y en el `AGENTS.md` de cada proyecto. Seguir estas prácticas no garantiza que toda IA obedezca siempre, y no reemplaza revisar lo que entrega. Cada aplicación puede imponer sus propios permisos.

Para profundizar:

- el [README del kit](README.md);
- el [control de colaboración](Metodos/CONTROL_COLABORACION_Y_DECISIONES.md);
- la [narrativa y continuidad de lectura](Metodos/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md);
- la [pausa](Inicio/08_PAUSA_Y_REVISION_CONTINUIDAD.md);
- la [seguridad](.github/SECURITY.md);
- para copiar un proyecto a otra carpeta, la [guía de traspasos](Modulos/Migracion/GUIA_USUARIO_TRASPASOS.md).
