# Kit Universal de Inicio de Proyectos con IA

**Una forma de trabajar proyectos con inteligencia artificial en la que lo decidido queda escrito y no se pierde entre conversaciones.**

Quien ha llevado un proyecto largo con una IA conoce bien lo que ocurre. Después de semanas de trabajo abres una conversación nueva y la IA ya no recuerda qué se decidió ni por qué, así que toca explicarlo todo otra vez. Y en cada nueva explicación algo se pierde o se deforma: una idea que solo se comentó reaparece como si estuviera aprobada.

El kit propone una salida sencilla: que el proyecto viva en una carpeta de tu computador y no dentro de la conversación. En esa carpeta quedan escritos el propósito, las decisiones con su motivo y lo que falta por hacer. La IA trabaja directamente sobre esos documentos: los lee al empezar cada sesión y los deja al día al terminarla. Así puedes cerrar una conversación y abrir otra, cambiar de aplicación o pasarle el proyecto a otra persona sin perder el hilo.

Para que eso funcione, el kit reúne los métodos y las plantillas que indican qué escribir y cómo, unos comandos que guían a tu aplicación de IA paso a paso y, en Windows, un instalador que deja el equipo listo.

**Versión metodológica: 3.27.2 · 2026-11-30 · Repositorio privado, de uso no comercial ([licencia](LICENSE)).**

[Cómo funciona](#cómo-funciona) · [Qué cambia](#qué-cambia-en-tu-forma-de-trabajar) · [Para quién es](#para-quién-es-y-qué-necesitas) · [Cómo empezar](#cómo-empezar) · [Los comandos](#los-comandos) · [Cómo se opera](#cómo-se-opera) · [Qué incluye](#qué-incluye) · [Estado y límites](#estado-y-límites) · [Manual de usuario](MANUAL_USUARIO.md) · [Arquitectura](Documentos/ARQUITECTURA_DEL_KIT.md)

## Cómo funciona

Todo gira en torno a esa carpeta. Un proyecto entra al kit una sola vez, por el camino que corresponde a su origen, y desde ese momento cada sesión de trabajo repite el mismo ciclo: retomar lo que dice la carpeta, trabajar y dejarla al día al cerrar.

Los nombres de comandos se muestran sin prefijo: Claude Code usa `/` (`/kit-retomar`); Codex en terminal y VS Code usa `$` (`$kit-retomar`) o el selector `/skills`; OpenCode usa `@` (`@kit-retomar`). La [guía de comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) detalla su uso.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones_claro.svg">
  <img alt="Un proyecto nuevo empieza con kit-iniciar y uno existente adopta el kit con kit-adoptar. Si necesita recepción, kit-recibir lo diagnostica; adoptar y revisar se acuerdan según su situación. Cambiar de aplicación sobre la misma carpeta de un proyecto que ya sigue el kit solo requiere kit-retomar, conservando alcance y pausa. Cada sesión lee los archivos, trabaja dentro de lo autorizado y pide el cierre. Tras comprobar el cierre, se abre una conversación nueva según el cliente y se retoma desde los archivos. Los nombres de comandos se muestran sin prefijo; la sintaxis depende de la aplicación." src="04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones_claro.svg">
</picture>
</p>

La entrada cambia según de dónde venga el proyecto. Uno nuevo empieza con `kit-iniciar`, que lo define contigo y propone cómo organizarlo. Uno que ya existe pasa por `kit-adoptar`, que contrasta sus criterios anteriores con el kit vigente y propone qué agregar o actualizar sin desordenarlo, explicando qué particularidades conviene conservar. Si necesita una recepción, `kit-recibir` permite diagnosticarlo y acordar la adopción y revisión que correspondan. En los tres casos la IA presenta primero un diagnóstico o una propuesta, y solo escribe cuando la apruebas. Al terminar, la carpeta queda con sus documentos base, que el [manual](MANUAL_USUARIO.md#qué-queda-en-la-carpeta-de-un-proyecto) describe uno por uno.

Desde entonces, la carpeta es el puente entre una sesión y la siguiente. Al cerrar, la IA deja escrito dónde quedó el trabajo y qué sigue; al retomar, lo lee y te lo resume. Con Git, un programa que guarda el historial de una carpeta, cada trabajo terminado y cada cierre quedan como una versión, de modo que siempre puedes ver qué cambió o volver atrás. Y como nada importante depende del chat, cada sesión puede empezar en una conversación nueva con la acción de su aplicación y cliente, indicada en el [manual](MANUAL_USUARIO.md#cómo-se-encadenan-las-sesiones), lo que además evita arrastrar conversaciones largas que consumen el límite de uso.

Si cambias de aplicación sobre la misma carpeta de un proyecto que ya sigue el kit, continúa con `kit-retomar`: conserva las fuentes, los permisos y la pausa. Leer los documentos sigue siendo obligatorio en cualquier aplicación. La comprobación automática de esas lecturas y la medición de consumo tienen distintos alcances, descritos en [Estado y límites](#estado-y-límites).

Durante el trabajo, la IA ejecuta dentro de lo ya autorizado y te propone lo que requiere una decisión nueva. Si le preguntas qué opina de una idea, te responde sin crear archivos ni ponerse a construir. Si le entregas un documento, como la propuesta de un proveedor, lo analiza como material y no lo convierte en requisito mientras tú no lo indiques. Tampoco promete lo que no puede comprobar: antes de comprometerse, dice qué herramientas tiene y a qué puede acceder de verdad. Todo lo que la IA debe respetar está escrito una sola vez, en un [documento del kit](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y cada proyecto lleva un resumen en su archivo `AGENTS.md`, que la IA lee al empezar.

## Qué cambia en tu forma de trabajar

Visto desde el trabajo diario, ese ciclo cambia varias cosas concretas:

| Sin el kit | Con el kit |
|---|---|
| Las decisiones quedan en el chat y se pierden al abrir otra conversación | Cada decisión se escribe en un registro, con su motivo |
| Una idea se toma por un requisito aprobado | La IA separa lo comprobado, lo supuesto y lo que tú aprobaste |
| Cada sesión empieza explicando todo de nuevo | La IA lee el estado del proyecto y continúa desde ahí |
| Cambiar de IA obliga a reconstruir lo conversado | Otra IA retoma el proyecto desde sus archivos |
| Un cambio sobrescribe al anterior sin dejar rastro | Cada trabajo terminado y cada cierre quedan como una versión en Git, y se puede volver atrás |
| Las conversaciones largas gastan el límite de uso del plan | Cada tarea tiene su propia sesión, más corta, y el cierre deja todo escrito |
| La IA empieza a construir en cuanto mencionas una idea | Conversar no es ejecutar: nada se crea sin tu autorización |

## Para quién es y qué necesitas

Este modo de trabajar rinde cuando un proyecto dura más de una conversación: un informe para una gerencia, la evaluación de qué solución comprar, un sitio web que hay que rehacer, un proceso que conviene entender o un sistema que hay que intervenir. No hace falta usar todo el kit; cada proyecto toma solo las partes que necesita.

Lo que sí hace falta son tres cosas en tu computador. La primera es una aplicación de IA que lea y escriba archivos, como Claude Code, ChatGPT Codex u OpenCode, porque la IA trabaja sobre la carpeta del proyecto; un chat que solo funciona en el navegador no sirve, ya que no puede guardar nada en tus documentos. La segunda es Git, que lleva el historial de cada proyecto y del propio kit. La tercera es Python, que usan los comandos y las herramientas del kit. En Windows, el instalador revisa las tres y ofrece instalar lo que falte, salvo OpenCode, para el que indica cómo instalarlo a mano. Pide además una cuenta de GitHub con acceso al repositorio del kit, que es privado y de donde el kit se actualiza, y una carpeta donde guardarás tus proyectos.

Si evalúas el kit desde la ingeniería, empieza por la [arquitectura](Documentos/ARQUITECTURA_DEL_KIT.md): cómo está construido, qué garantiza y qué no.

El kit ordena el trabajo, pero no garantiza resultados comerciales ni técnicos, ni evita por sí solo que se pierda información: eso depende de aplicar los métodos y de validar lo que se produce.

## Cómo empezar

En Windows son cuatro pasos:

1. **Obtén el kit.** Descárgalo o recíbelo de quien te lo comparte, y déjalo en la carpeta que prefieras, separada de tus proyectos. Si después la mueves, el instalador lo resuelve: en su pestaña Mantenimiento, «Reinstalar los comandos».
2. **Abre el instalador.** Haz doble clic en `Instalador del kit.cmd`, dentro de esa carpeta. Revisa tu equipo, instala lo que falte y deja los comandos listos en tu aplicación de IA, siempre preguntando antes. Después te sirve para mantener el kit: «Actualizar el kit» trae la última versión publicada y reinstala los comandos, y «Mover carpeta» cambia de lugar una carpeta de proyectos sin romper sus rutas. La [guía del instalador](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/Guía%20del%20instalador.md) explica cada pantalla.
3. **Empieza un proyecto.** Cada proyecto tiene su propia carpeta. Ábrela en la aplicación de IA y usa `kit-iniciar`, o `kit-adoptar` si ya existe, con el prefijo correspondiente.
4. **Trabaja por sesiones.** Empieza cada una con `kit-retomar` y termínala con `kit-cierre`, como muestra el diagrama de [Cómo funciona](#cómo-funciona).

Así se ve la pantalla inicial del instalador. La captura es de un equipo que ya tiene todo, por eso no hay nada marcado ni el botón Instalar activo: en uno al que le falta algo, las filas lo indican y «Qué se hará» lista lo que se instalaría al aceptar.

![Pestaña Inicio del instalador del kit en un equipo ya preparado: el equipo revisado, tres aplicaciones de IA con su casilla de comandos, Python, Git y VS Code instalados, y abajo el recuadro «Qué se hará» con «Nada marcado» y el botón Instalar apagado](04_Recursos_Reutilizables/Imagenes/instalador_inicio.png)

El [manual](MANUAL_USUARIO.md#antes-de-empezar) explica cada paso con más detalle, también fuera de Windows, y su [glosario](MANUAL_USUARIO.md#glosario) aclara los términos del kit.

## Los comandos

Los comandos son la forma práctica de seguir ese ciclo sin tener que recordar cada paso. Cada aplicación recibe sus propias instrucciones al instalarlos; si usas Codex y OpenCode, marca ambas para conservar los dos perfiles por separado. Se escriben en el chat con el prefijo indicado en [Cómo funciona](#cómo-funciona), se ejecutan solo cuando tú los pides y avisan si conviene otro nivel de modelo de IA. La tabla usa sus nombres sin prefijo.

| Comando | Cuándo usarlo |
|---|---|
| `kit-iniciar` | Para empezar un proyecto nuevo |
| `kit-adoptar` | En un proyecto existente que no sigue el kit, o que sigue una versión anterior |
| `kit-recibir` | Cuando el proyecto necesita recepción o evaluación de su conducción; cambiar de aplicación en la misma carpeta no la exige |
| `kit-revisar` | Después de recibir un proyecto, para leerlo entero antes de trabajarlo |
| `kit-retomar` | Al empezar cada sesión |
| `kit-cierre` | Al terminar cada sesión |
| `kit-pausar` y `kit-reactivar` | Cuando decides detener un proyecto y cuando decides retomarlo |
| `kit-redactar` | Cuando tienes que escribir o revisar un documento que leerá una persona: un README, un manual, una guía |
| `kit-informe` | Cuando tienes que entregar un informe a alguien de fuera del trabajo |
| `kit-reorganizar` | Cuando la documentación de un proyecto creció y hay que reordenarla por tema sin romper enlaces |
| `kit-transcribir` | Cuando hay audios o videos, como notas de voz, que pasar a texto sin que salgan de tu equipo |

La [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) explica qué hace cada uno, y el [manual](MANUAL_USUARIO.md#el-ciclo-de-un-proyecto) cuenta cada momento del ciclo y cómo pedirlo con tus palabras. Los adaptadores añaden funciones propias de cada aplicación:

- **[Claude Code](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md):** bloqueo de escritura en proyectos pausados, accesos directos, aviso opcional de conversación larga y cálculo de horas y tokens por proyecto.
- **[ChatGPT Codex](04_Recursos_Reutilizables/Adaptadores/Codex/README.md):** consulta de consumo de la conversación identificada y avisos de cuota al 80 % y 90 %. Añade ganchos opcionales para informar el modelo en uso y aportar contexto entre mensajes. Se activan y aprueban por separado; no interrumpen una llamada del modelo.

Cuando la sesión está identificada, las [herramientas de sesión](04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/README.md#consumo-preventivo-al-abrir-y-cerrar) avisan de carga alta al retomar y comprueban el margen antes del cierre. También muestran el recorrido desde la apertura y el último retomar. La cuota corresponde a la cuenta compartida y no mide el gasto de una tarea.

## Cómo se opera

El diagrama de [Cómo funciona](#cómo-funciona) muestra el recorrido completo. Estos dos muestran lo que pasa dentro de él: qué ocurre en una sesión y en qué estados puede estar un proyecto.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="04_Recursos_Reutilizables/Imagenes/sesion_por_dentro_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="04_Recursos_Reutilizables/Imagenes/sesion_por_dentro_claro.svg">
  <img alt="Retomar lee las fuentes, contrasta Git e informa estado, permisos y pendientes. Trabajar ejecuta lo autorizado y propone lo que falta decidir. Cerrar actualiza memoria y registros, guarda con permiso vigente y verifica el resultado; informa lo pendiente. Tras un cierre completo, la persona abre otra conversación según su cliente y retoma desde los archivos. Los comandos se muestran sin prefijo." src="04_Recursos_Reutilizables/Imagenes/sesion_por_dentro_claro.svg">
</picture>
</p>

Cada sesión empieza leyendo y termina escribiendo. En medio, el trabajo avanza por partes: pides, la IA ejecuta lo autorizado y propone lo que falta decidir; cada parte terminada queda como una versión en Git antes de pasar a la siguiente. Si la parte es un documento que leerá una persona, se trabaja con `kit-redactar`, y si es un informe, con `kit-informe`. El cierre no da la sesión por terminada hasta comprobar que todo quedó escrito.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="04_Recursos_Reutilizables/Imagenes/estados_del_proyecto_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="04_Recursos_Reutilizables/Imagenes/estados_del_proyecto_claro.svg">
  <img alt="Vista de ejecución y pausa, no catálogo completo de estados. La entrada mediante kit-iniciar, kit-adoptar o kit-recibir depende del diagnóstico y conserva el estado y los permisos existentes. Cambiar de aplicación no levanta una pausa. En ejecución, cada sesión retoma, trabaja dentro del alcance autorizado y cierra. kit-pausar registra la pausa; solo se realizan excepciones expresamente autorizadas. kit-reactivar registra la decisión humana y su alcance. Una versión nueva se adopta por decisión de la persona, sin reorganizar el proyecto." src="04_Recursos_Reutilizables/Imagenes/estados_del_proyecto_claro.svg">
</picture>
</p>

El diagrama muestra las transiciones entre ejecución y pausa; no enumera todos los estados admitidos por el kit. Entrar al kit o cambiar de aplicación conserva el estado y el alcance que el proyecto ya tenga. Pausar es una decisión tuya, con su motivo escrito; mientras dura, la IA no hace trabajo nuevo salvo una revisión que autorices expresamente, y al retomar solo te recuerda la pausa. Reactivar también lo decides tú, con el alcance que quieras. Cuando sale una versión nueva del kit, el proyecto no cambia solo: la adopta con `kit-adoptar` cuando lo decides.

## Qué incluye

Detrás de los comandos hay una biblioteca organizada por capas: un núcleo que usa todo proyecto, métodos que se eligen según la pregunta por resolver, módulos para tipos de trabajo concretos y recursos opcionales. Lo que sigue es la referencia de cada una.

```text
KitUniversalInicioProyectosIA/
├── README.md                          esta presentación
├── MANUAL_USUARIO.md                  guía para quien usa el kit
├── Instalador del kit.cmd             instalador para Windows
├── 00_INICIADOR_PARA_ORQUESTADOR.md   inicio de un proyecto; lo aplica kit-iniciar
├── 01_Inicio_Universal/               núcleo común de recepción y continuidad
├── 02_Metodos_Transversales/          investigación, análisis y organización
├── 03_Modulos_Especializados/         métodos seleccionables por necesidad
├── 04_Recursos_Reutilizables/         plantillas, adaptadores y código opcional
├── Mantenimiento/                     registros de quienes mantienen el kit; no hace falta para usarlo
├── LICENSE y Licencias/               licencia de uso no comercial y sus textos
├── Documentos/                        arquitectura del kit y versiones hasta la 2.5.27
├── .github/                           CONTRIBUTING.md y SECURITY.md: cómo proponer cambios y tratar información
└── CHANGELOG.md                       evolución de la metodología
```

Este árbol organiza el kit. Cada proyecto formula su propio árbol, adaptado a su naturaleza, fase y restricciones.

No todo está escrito para el mismo lector. Para usar el kit te bastan el README, el manual y el instalador; el resto lo lee sobre todo la IA, o quien mantiene el kit:

| Qué | Quién lo lee | Cuándo abrirlo tú |
|---|---|---|
| `README.md`, `MANUAL_USUARIO.md` e `Instalador del kit.cmd` | Tú | Para entender el kit, instalarlo y usarlo |
| `Documentos/ARQUITECTURA_DEL_KIT.md` | Quien evalúa, mantiene o extiende el kit | Para saber cómo está construido, qué garantiza y qué no, y por qué |
| `00_INICIADOR_PARA_ORQUESTADOR.md` y las carpetas `01_` a `03_` | La IA, cuando un comando o un pedido se lo indica | Si quieres saber qué regla sigue o qué módulo conviene a tu proyecto; el `README.md` de cada carpeta te orienta |
| `04_Recursos_Reutilizables/` | Ambos: las plantillas y los comandos los lee la IA; las guías de cada recurso, tú | Para instalar, usar una herramienta o revisar qué hace un comando |
| `CHANGELOG.md` | Tú | Antes de adoptar una versión nueva en un proyecto |
| `.github/CONTRIBUTING.md`, `.github/SECURITY.md` y `LICENSE` | Tú | Para proponer un cambio, tratar información sensible o saber qué puedes hacer con el kit |
| `Mantenimiento/` | Quienes mantienen el kit; no se comparte con él | Casi nunca: es el registro de por qué el kit es como es |

### Núcleo universal

Los ocho componentes de [Inicio Universal](01_Inicio_Universal/README.md) establecen el arranque y la continuidad:

| Componente | Función |
|---|---|
| [01 · Prompt de inicio](01_Inicio_Universal/01_PROMPT_INICIO_UNIVERSAL.md) | Remite al [iniciador](00_INICIADOR_PARA_ORQUESTADOR.md), que es el arranque único desde la 3.11.0 |
| [02 · Matriz inicial](01_Inicio_Universal/02_MATRIZ_INICIAL_PROYECTO.md) | Definir el proyecto y reconocer pendientes |
| [03 · Estructura de carpetas](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) | Formular y revisar el esquema propio del proyecto |
| [04 · Memoria persistente](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md) | Estado vigente breve, historia aparte y qué se registra según el tipo de cambio |
| [05 · Reglas para agentes](01_Inicio_Universal/05_AGENTS_PLANTILLA.md) | Instrucciones persistentes del proyecto, línea de estado, nivel de modelo y bloque único de reglas |
| [06 · Reanudación y traspaso](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) | Continuar desde archivos y evidencia |
| [07 · Checklist de recepción](01_Inicio_Universal/07_CHECKLIST_ARRANQUE_Y_RECEPCION.md) | Comprobar definición, estructura y coherencia |
| [08 · Pausa y continuidad](01_Inicio_Universal/08_PAUSA_Y_REVISION_CONTINUIDAD.md) | Registrar el corte y las condiciones de retoma |

Muchas veces el núcleo y los métodos transversales bastan, sin ningún módulo especializado.

### Métodos transversales

Los [métodos transversales](02_Metodos_Transversales/README.md) se eligen según la pregunta que se necesita resolver. Cubren investigación, análisis documental, comparación de alternativas, diagramas y modelos, organización y trazabilidad, narrativa y continuidad, y capacidades y autoridad. Sirven a cualquier tipo de proyecto sin imponer una solución.

### Módulos especializados

Los módulos se suman solo cuando el trabajo lo pide, y elegir uno no obliga a seguir todos sus pasos. Varios pueden convivir en el mismo proyecto, que mantiene una sola memoria y un solo registro de decisiones. Todos siguen la versión del kit, salvo el de migración, que tiene la suya.

Los siguientes módulos atienden el tema del proyecto:

| Necesidad | Módulo | Versión | Resultados que ayuda a formular |
|---|---|---|---|
| Preparar documentación para una decisión | [Proyectos documentales](03_Modulos_Especializados/Proyectos_Documentales/README.md) | Del kit | Índice argumental, borradores, evidencias y revisión editorial y visual |
| Evaluar equipamiento, servicios, proveedores o soluciones completas | [Productos y soluciones](03_Modulos_Especializados/Evaluacion_de_Productos_y_Soluciones/README.md) | Del kit | Requisitos, alternativas equivalentes, operación, costos y aceptación |
| Estructurar un sitio o portal | [Sitios y portales web](03_Modulos_Especializados/Sitios_y_Portales_Web/README.md) | Del kit | Levantamiento público, arquitectura, contenidos y prototipo autorizado |
| Comprender o formular un proceso | [Procesos y flujos](03_Modulos_Especializados/Procesos_y_Flujos/README.md) | Del kit | Actores, tareas, decisiones, excepciones y validación |
| Montar o mantener sistemas con recuperación | [Instalación y mantenimiento recuperable](03_Modulos_Especializados/Instalacion_y_Mantenimiento_Recuperable/README.md) | Del kit | Diagnóstico, dependencias, puntos de control, reanudación, reversión, secuencias seguras y respuesta a incidentes |

Para una operación sobre el propio proyecto, el módulo de **[Migración y continuidad](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md)** (versión 1.3.0) guía la recepción por otra aplicación, la copia cuando corresponda, la coordinación y las pruebas de recepción. Cambiar de aplicación sobre la misma carpeta no exige activarlo por rutina.

Ejemplos de selección:

- **Informe gerencial para una decisión:** núcleo, investigación y análisis de fuentes cuando hagan falta, y módulo documental.
- **Evaluación de proveedores o compra de equipamiento:** núcleo, módulo de productos y comparación. La evaluación no autoriza comprar ni contratar.
- **Documentación de un proceso comercial u operativo:** núcleo y módulo de procesos; el documental se suma si hace falta preparar una entrega.
- **Propuesta de portal:** núcleo, investigación y módulo web. No publica el sitio.
- **Intervención técnica autorizada:** núcleo, módulo recuperable y fichas de configuración y aceptación.

### Recursos reutilizables

- **[Trece plantillas](04_Recursos_Reutilizables/Plantillas/README.md):** diez fichas vacías, una versión breve de las reglas del proyecto, un informe ejecutivo y un CHANGELOG. Se copian al proyecto solo las necesarias.
- **[Comandos del kit](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) e [instalador para Windows](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/README.md):** ya descritos arriba. Son el camino recomendado, no el único: sin ellos, el [iniciador](00_INICIADOR_PARA_ORQUESTADOR.md) y los pedidos con tus palabras que muestra el [manual](MANUAL_USUARIO.md#cómo-se-hace-en-cada-aplicación) siguen el mismo método, porque ningún comando tiene reglas propias.
- **Herramientas opcionales en Python:**
  - [Inventario y verificación](04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/README.md): comparar archivos y comprobar copias.
  - [Verificador y reconocimiento de proyecto](04_Recursos_Reutilizables/Codigo/Verificador_de_proyecto/README.md): revisar datos mecánicos, resumir la carpeta antes de leerla y comparar reglas al adoptar.
  - [Herramientas de sesión](04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/README.md): reunir el estado, comprobar lecturas según la aplicación, registrar sesiones y memoria, verificar cierres y dividir registros sin resumirlos.
  - [Mudanza y reorden](04_Recursos_Reutilizables/Codigo/Mover_proyecto/README.md): mover carpetas y archivos con respaldo y corrección de rutas y enlaces.
  - [Índices de carpeta](04_Recursos_Reutilizables/Codigo/Indices_de_carpeta/README.md): contrastar el índice con sus archivos y generar un mapa documental.
  - [Verificación de citas](04_Recursos_Reutilizables/Codigo/Verificacion_de_citas/README.md): comprobar que una fuente descargada contiene la cita indicada.
  - [Pruebas por alcance](04_Recursos_Reutilizables/Codigo/Pruebas_por_alcance/README.md): seleccionar comprobaciones según el cambio; la IA contrasta la selección con el riesgo y la evidencia válida.
  - [Revisión de redacción](04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/README.md): señalar posibles repeticiones y oraciones sobrecargadas antes de entregar un documento.
  - [Generador de informes en PDF](04_Recursos_Reutilizables/Codigo/Generador_PDF/README.md): generar HTML y PDF con Chrome o Edge; PyMuPDF permite comprobar el PDF y renderizar páginas, y Pillow prepara las capturas.
- **[Transcripción local de audio y video](04_Recursos_Reutilizables/Codigo/Transcripcion/README.md):** herramienta opcional con un motor en su propio entorno; conserva los originales y marca los tramos dudosos. Requiere autorización para instalar y descargar modelos. Se ensayó con una grabación real en español, cuya transcripción aceptó la persona; el alcance y las métricas están en la guía.
- **[Referencia técnica para Windows](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md):** scripts PowerShell y suites de prueba. La metodología universal no depende de Windows. Sus [pruebas](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/VALIDACION.md) cubren esos scripts por separado; no acreditan una instalación completa ni su funcionamiento en un proyecto nuevo.

Al iniciar o adoptar se acuerda por proyecto cómo respaldar la bandeja de aportes. La [herramienta de base](04_Recursos_Reutilizables/Codigo/Herramientas_de_sesion/BASE_PROYECTO.md) crea solo archivos ausentes tras aprobar el plan y ayuda a comprobar la integridad de los originales. El flujo aún necesita observación en una recepción real.

## Estado y límites

- **Versión 3.27.2, del 2026-11-30.** El [CHANGELOG](CHANGELOG.md) cuenta qué cambió en cada versión.
- **Uso real.** Recibir, adoptar, revisar, retomar, redactar, informar, reorganizar, iniciar y cerrar se observaron en proyectos reales, principalmente con Claude Code. `kit-redactar` se usó en este README y en el manual; el instalador, en dos equipos. En OpenCode se observó la adopción y se informó uso satisfactorio de comandos con `@`; queda por observar el flujo continuo corregido de apertura y cierre. En Codex se realizó una prueba guiada de instalación, entrada y cierre, y una adopción real en VS Code: esta última dejó incompleto el contraste de un criterio heredado. El comando se reforzó después; falta observar ese contraste corregido y una recepción completa.
- **Pruebas sobre copias.** En Claude Code se ensayaron retoma, cierre, adopción, inicio, pausa y reactivación sin intervención humana. Se comprobaron las lecturas por código y la comprensión mediante preguntas de control. En Codex en terminal se ensayaron permisos acotados, continuidad hasta guardar y cerrar el trabajo, respeto de la pausa y selección de pruebas sin repetirlas después de cambios de texto. Esos ensayos no acreditan el mismo comportamiento en VS Code, escritorio u otros modelos.
- **Lectura obligatoria y su comprobación.** Todas las aplicaciones deben leer los documentos exigidos. El programa que contrasta esas lecturas con el registro de la conversación admite Claude Code y, desde 3.27.2, Codex con identidad y lecturas verificables. En Codex se observó en VS Code; la validación real de terminal y escritorio sigue pendiente. OpenCode conserva la declaración manual, al igual que una sesión sin registro compatible. El [adaptador de Codex](04_Recursos_Reutilizables/Adaptadores/Codex/README.md#cobertura-de-lecturas) explica las formas admitidas y sus límites. Leer Markdown y comprobar automáticamente el registro son capacidades distintas. La comprobación por código tampoco demuestra comprensión.
- **Consumo y avisos.** Codex consulta los contadores de la conversación identificada y la cuota compartida de la cuenta; esta cuota no mide el gasto de una tarea. Admite retoma sin consultar actualizaciones cuando se prohíbe la red y conserva contadores válidos si falla el guardado de avisos. Su gancho de consumo se observó en un cliente, sin identificarlo; faltan la comparación controlada y la observación específica del umbral de longitud. La traducción de niveles a modelos sigue siendo provisional.
- **En preparación, sin publicar.** El actualizador tiene un puente para futuros cambios de estructura y reparación de referencias con respaldo. El cambio de estructura también se ensayó en copias temporales completas, con pruebas locales de Python y PowerShell 5.1/7. Su aplicación al kit sigue pendiente; el kit mantiene sus carpetas actuales.
- **Qué falta observar.** Pausa y reactivación en proyectos reales, traspaso mediante copia entre carpetas o hacia otra aplicación y los recorridos de otros clientes aún no comprobados. La herramienta de pruebas por alcance se usó en un proyecto real con código; falta completar allí su validación. El flujo de base y bandeja necesita observación al iniciar o adoptar un proyecto real. Revisar documentos, enlaces o sintaxis no sustituye esas pruebas ni una lectura de corrido por otra persona.
- **Licencia de uso no comercial.** Puedes usar, copiar, adaptar y compartir el kit con atribución, sin venderlo ni cobrar por él. El detalle está en [LICENSE](LICENSE).

Si quieres proponer una mejora, [CONTRIBUTING](.github/CONTRIBUTING.md) explica cómo.
