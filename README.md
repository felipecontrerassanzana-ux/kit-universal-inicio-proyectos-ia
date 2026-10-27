# Kit Universal de Inicio de Proyectos con IA

**Una forma de trabajar proyectos con inteligencia artificial en la que lo decidido queda escrito y no se pierde entre conversaciones.**

Quien ha llevado un proyecto largo con una IA conoce bien lo que ocurre. Después de semanas de trabajo abres una conversación nueva y la IA ya no recuerda qué se decidió ni por qué, así que toca explicarlo todo otra vez. Y en cada nueva explicación algo se pierde o se deforma: una idea que solo se comentó reaparece como si estuviera aprobada.

El kit propone una salida sencilla: que el proyecto viva en una carpeta de tu computador y no dentro de la conversación. En esa carpeta quedan escritos el propósito, las decisiones con su motivo y lo que falta por hacer. La IA trabaja directamente sobre esos documentos: los lee al empezar cada sesión y los deja al día al terminarla. Así puedes cerrar una conversación y abrir otra, cambiar de aplicación o pasarle el proyecto a otra persona sin perder el hilo.

Para que eso funcione, el kit reúne los métodos y las plantillas que indican qué escribir y cómo, unos comandos que guían a tu aplicación de IA paso a paso y, en Windows, un instalador que deja el equipo listo.

**Versión metodológica: 3.5.0 · 2026-10-26 · Repositorio privado, de uso no comercial ([licencia](LICENSE)).**

[Cómo funciona](#cómo-funciona) · [Para quién es](#para-quién-es-y-qué-necesitas) · [Cómo empezar](#cómo-empezar) · [Los comandos](#los-comandos) · [Qué incluye](#qué-incluye) · [Estado y límites](#estado-y-límites) · [Manual de usuario](MANUAL_USUARIO.md)

## Cómo funciona

Todo gira en torno a esa carpeta. Un proyecto entra al kit una sola vez, por el camino que corresponde a su origen, y desde ese momento cada sesión de trabajo repite el mismo ciclo: retomar lo que dice la carpeta, trabajar y dejarla al día al cerrar.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones_claro.svg">
  <img alt="Ciclo de trabajo con el kit: el proyecto entra una vez con /kit-iniciar, /kit-adoptar o /kit-recibir, lo que crea sus documentos en la carpeta; después cada sesión retoma leyendo la carpeta, trabaja y cierra escribiendo en ella" src="04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones_claro.svg">
</picture>

La entrada cambia según de dónde venga el proyecto. Uno nuevo empieza con `/kit-iniciar`, que lo define contigo y propone cómo organizarlo. Uno que ya existe pasa por `/kit-adoptar`, que propone qué agregarle sin desordenar lo que tiene. Y uno que conducía otra IA se recibe, se adopta y se revisa entero antes de seguir. En los tres casos la IA presenta primero un diagnóstico o una propuesta, y solo escribe cuando la apruebas. Al terminar, la carpeta queda con sus documentos base, que el [manual](MANUAL_USUARIO.md#qué-queda-en-la-carpeta-de-un-proyecto) describe uno por uno.

Desde entonces, la carpeta es el puente entre una sesión y la siguiente. Al cerrar, la IA deja escrito dónde quedó el trabajo y qué sigue; al retomar, lo lee y te lo resume. Con Git, cada cierre queda guardado como una versión, de modo que siempre puedes ver qué cambió o volver atrás. Y como nada importante depende del chat, cada sesión puede empezar en una conversación nueva (en Claude Code, con `/clear`), lo que además evita arrastrar conversaciones largas que consumen el límite de uso.

Mientras se trabaja rige la misma regla de la entrada: la IA propone y tú decides. Si le preguntas qué opina de una idea, te responde sin crear archivos ni ponerse a construir. Si le entregas un documento, como la propuesta de un proveedor, lo analiza como material y no lo convierte en requisito mientras tú no lo indiques. Tampoco promete lo que no puede comprobar: antes de comprometerse, dice qué herramientas tiene y a qué puede acceder de verdad. Estas reglas están escritas una sola vez, en el [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y cada proyecto lleva un resumen en su archivo `AGENTS.md`.

## Qué cambia en tu forma de trabajar

Visto desde el trabajo diario, ese ciclo cambia varias cosas concretas:

| Sin el kit | Con el kit |
|---|---|
| Las decisiones quedan en el chat y se pierden al abrir otra conversación | Cada decisión se escribe en un registro, con su motivo |
| Una idea se toma por un requisito aprobado | La IA separa lo comprobado, lo supuesto y lo que tú aprobaste |
| Cada sesión empieza explicando todo de nuevo | La IA lee el estado del proyecto y continúa desde ahí |
| Cambiar de IA obliga a reconstruir lo conversado | Otra IA retoma el proyecto desde sus archivos |
| Un cambio sobrescribe al anterior sin dejar rastro | Cada cierre queda como una versión en Git y se puede volver atrás |
| Las conversaciones largas gastan el límite de uso del plan | Cada tarea tiene su propia sesión, más corta, y el cierre deja todo escrito |
| La IA empieza a construir en cuanto mencionas una idea | Conversar no es ejecutar: nada se crea sin tu autorización |

## Para quién es y qué necesitas

Este modo de trabajar rinde cuando un proyecto dura más de una conversación: un informe para una gerencia, la evaluación de qué solución comprar, un sitio web que hay que rehacer, un proceso que conviene entender o un sistema que hay que intervenir. No hace falta usar todo el kit; cada proyecto toma solo las partes que necesita.

Lo que sí hace falta son tres cosas en tu computador. La primera es una aplicación de IA que lea y escriba archivos, como Claude Code, ChatGPT Codex u OpenCode, porque la IA trabaja sobre la carpeta del proyecto; un chat que solo funciona en el navegador no sirve, ya que no puede guardar nada en tus documentos. La segunda es Git, que lleva el historial de cada proyecto y del propio kit. La tercera es Python, que usan los comandos y las herramientas del kit. En Windows, el instalador revisa las tres y ofrece instalar lo que falte.

El kit ordena el trabajo, pero no garantiza resultados comerciales ni técnicos, ni evita por sí solo que se pierda información: eso depende de aplicar los métodos y de validar lo que se produce.

## Cómo empezar

Si el kit te sirve, en Windows bastan cuatro pasos:

1. **Consigue el kit.** Clónalo con Git desde GitHub, en una carpeta propia y separada de tus proyectos; así podrás actualizarlo después. Si todavía no tienes Git, descarga el ZIP para empezar: el instalador lo instala en el paso siguiente.
2. **Instala.** Abre `Instalador del kit.cmd`, que está en esa carpeta. Revisa tu equipo, instala Git y Python si faltan y tú lo aceptas, y deja los comandos del kit en la aplicación de IA que elijas. No hace nada sin que marques una casilla y aceptes lo que se hará; la [guía del instalador](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/Guía%20del%20instalador.md) explica cada pantalla.
3. **Empieza un proyecto.** Abre tu aplicación de IA en la carpeta del proyecto (si es nuevo, créala vacía) y escribe `/kit-iniciar`, o `/kit-adoptar` si el proyecto ya existe. En OpenCode, los comandos se escriben con `@` en lugar de `/`.
4. **Trabaja por sesiones.** Empieza cada una con `/kit-retomar` y termínala con `/kit-cierre`, como muestra el diagrama.

Fuera de Windows, la instalación se hace con `python instalar.py`, como explica la [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md). Y si prefieres no instalar los comandos, puedes copiar en el chat el bloque del [archivo de inicio](00_INICIADOR_PARA_ORQUESTADOR.md) y pedir «lee y aplica este iniciador para comenzar». El [manual](MANUAL_USUARIO.md#antes-de-empezar) detalla los requisitos y los primeros pasos.

## Los comandos

Los comandos son la forma práctica de seguir ese ciclo sin tener que recordar cada paso. Se escriben en el chat de tu aplicación, se ejecutan solo cuando tú los pides y cada uno avisa si le conviene un modelo de IA más capaz o uno más rápido.

| Comando | Cuándo usarlo |
|---|---|
| `/kit-iniciar` | Para empezar un proyecto nuevo |
| `/kit-adoptar` | En un proyecto existente que no sigue el kit, o que sigue una versión anterior |
| `/kit-recibir` | En un proyecto que conducía otra aplicación de IA |
| `/kit-revisar` | Después de recibir un proyecto, para leerlo entero antes de trabajarlo |
| `/kit-retomar` | Al empezar cada sesión |
| `/kit-cierre` | Al terminar cada sesión |
| `/kit-pausar` y `/kit-reactivar` | Cuando decides detener un proyecto y cuando decides retomarlo |
| `/kit-informe` | Cuando tienes que entregar un informe a alguien de fuera del trabajo |

La [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) explica qué hace cada uno. Claude Code tiene además un [adaptador](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md) que bloquea la escritura en los proyectos pausados, crea accesos directos y calcula las horas dedicadas a cada proyecto.

## Qué incluye

Detrás de los comandos hay una biblioteca organizada por capas: un núcleo que usa todo proyecto, métodos que se eligen según la pregunta por resolver, módulos para tipos de trabajo concretos y recursos opcionales. Lo que sigue es la referencia de cada una.

```text
KitUniversalInicioProyectosIA/
├── README.md                          esta presentación
├── MANUAL_USUARIO.md                  guía para quien usa el kit
├── Instalador del kit.cmd             instalador para Windows
├── 00_INICIADOR_PARA_ORQUESTADOR.md   mensaje listo para copiar
├── 01_Inicio_Universal/               núcleo común de recepción y continuidad
├── 02_Metodos_Transversales/          investigación, análisis y organización
├── 03_Modulos_Especializados/         métodos seleccionables por necesidad
├── 04_Recursos_Reutilizables/         plantillas, adaptadores y código opcional
├── Mantenimiento/                     registros de quienes mantienen el kit
├── LICENSE y Licencias/               licencia de uso no comercial y sus textos
├── CONTRIBUTING.md y SECURITY.md      cómo proponer cambios y tratar información
└── CHANGELOG.md                       evolución de la metodología
```

Este árbol organiza el kit. Cada proyecto formula su propio árbol, adaptado a su naturaleza, fase y restricciones.

### Núcleo universal

Los ocho componentes de [Inicio Universal](01_Inicio_Universal/README.md) establecen el arranque y la continuidad:

| Componente | Función |
|---|---|
| [01 · Prompt de inicio](01_Inicio_Universal/01_PROMPT_INICIO_UNIVERSAL.md) | Encargo, recepción y condiciones en bloques copiables |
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

| Necesidad | Módulo | Versión | Resultados que ayuda a formular |
|---|---|---|---|
| Preparar documentación para una decisión | [Proyectos documentales](03_Modulos_Especializados/Proyectos_Documentales/README.md) | Del kit | Índice argumental, borradores, evidencias y revisión editorial y visual |
| Evaluar productos o soluciones completas | [Productos y soluciones](03_Modulos_Especializados/Evaluacion_de_Productos_y_Soluciones/README.md) | Del kit | Requisitos, configuraciones, operación, costos y aceptación |
| Estructurar un sitio o portal | [Sitios y portales web](03_Modulos_Especializados/Sitios_y_Portales_Web/README.md) | Del kit | Levantamiento público, arquitectura, contenidos y prototipo autorizado |
| Comprender o formular un proceso | [Procesos y flujos](03_Modulos_Especializados/Procesos_y_Flujos/README.md) | Del kit | Actores, tareas, decisiones, excepciones y validación |
| Montar o mantener sistemas con recuperación | [Instalación y mantenimiento recuperable](03_Modulos_Especializados/Instalacion_y_Mantenimiento_Recuperable/README.md) | Del kit | Diagnóstico, dependencias, checkpoints, reanudación, reversión, secuencias seguras y respuesta a incidentes |
| Traspasar contexto entre aplicaciones de IA | [Migración y continuidad](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md) | 1.3.0 | Recepción de un proyecto por otra aplicación; copia, coordinación y pruebas de recepción |

Ejemplos de selección:

- **Informe sobre un tema:** núcleo, investigación, análisis de fuentes y módulo documental.
- **Propuesta de portal:** núcleo, investigación y módulo web. No publica el sitio.
- **Evaluación de una solución técnica:** núcleo, módulo de productos y comparación. No autoriza una compra.
- **Intervención técnica autorizada:** núcleo, módulo recuperable y fichas de configuración y aceptación.

### Recursos reutilizables

- **[Doce plantillas](04_Recursos_Reutilizables/Plantillas/README.md):** diez fichas vacías, una versión breve de las reglas del proyecto y un informe ejecutivo. Se copian al proyecto solo las necesarias.
- **[Comandos del kit](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) e [instalador para Windows](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/README.md):** ya descritos arriba. Opcionales; no contienen reglas propias, cada comando remite al núcleo.
- **Herramientas opcionales sin dependencias:** [inventario y verificación](04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/README.md) de los archivos de un proyecto, [revisión de redacción](04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/README.md) para antes de entregar un documento y [generador de informes en PDF](04_Recursos_Reutilizables/Codigo/Generador_PDF/README.md).
- **[Referencia técnica para Windows](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md):** scripts PowerShell y suites de prueba. La metodología universal no depende de Windows. Su [validación](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/VALIDACION.md) corresponde al núcleo aislado y no acredita una instalación completa ni el funcionamiento en un proyecto nuevo.

## Estado y límites

- **Versión 3.5.0 (2026-10-26).** Los archivos de reglas de los proyectos ya no llevan la ubicación del kit, porque cambia en cada equipo. En su lugar remiten a `.kit-universal/ruta.txt`, que escribe el instalador de los comandos. Todas las versiones están en el [CHANGELOG](CHANGELOG.md).
- **Qué se probó.** Recibir y adoptar proyectos con los comandos se observó en casos reales, y el instalador se probó en un equipo. Falta probar un traspaso con copia entre carpetas o hacia otra aplicación, y el uso de los comandos en ChatGPT Codex. Las revisiones de documentos, enlaces y sintaxis no equivalen a probar la metodología con otros usuarios, aplicaciones o entornos.
- **Los proyectos no se actualizan solos.** Actualizar el kit no cambia los proyectos ya iniciados: cada uno adopta la versión nueva con `/kit-adoptar`, cuando está integrada en la rama principal. Qué versión está publicada se comprueba en Git.
- **Cómo usar una copia.** Hay tres formas. Como referencia local, el kit queda separado y en solo lectura, y el proyecto anota la versión y los módulos que usa. Como biblioteca completa, se conserva el árbol de componentes con sus rutas relativas. Como paquete seleccionado, se incluyen el núcleo, los módulos que elijas y sus dependencias. Se adapta el índice para no apuntar a partes ausentes y después se comprueban los enlaces.
- **Licencia de uso no comercial.** Puedes usar, copiar, adaptar y compartir el kit con atribución, sin venderlo ni cobrar por él. La documentación va con Creative Commons Atribución-NoComercial 4.0 y el código con PolyForm Noncommercial 1.0.0. El resumen está en [LICENSE](LICENSE) y los textos en [Licencias](Licencias/). El núcleo de Windows conserva sus [atribuciones](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/Metadatos_Procedencia/ATRIBUCIONES.md). No se otorgan permisos nuevos sobre aportes ajenos.
- **Colaborar.** El repositorio es privado y usa la rama `main`. Incluye plantillas de incidencias y de solicitudes de revisión, y no ejecuta automáticamente el código técnico. Antes de proponer cambios, lee [CONTRIBUTING](CONTRIBUTING.md); para el tratamiento de la información, [SECURITY](SECURITY.md).

## Para quienes mantienen el kit

Estos registros son de quienes mantienen la biblioteca; un proyecto que usa el kit no necesita leerlos.

- [Memoria persistente del kit](Mantenimiento/MEMORIA_PERSISTENTE_KIT.md): estado vigente del mantenimiento, alcance autorizado y pendientes; lo fechado, en su [historia](Mantenimiento/MEMORIA_HISTORIA_KIT.md).
- [Decisiones](Mantenimiento/DECISIONES_KIT.md) del responsable, con la delegación del mantenimiento y lo que sigue reservado.
- [Roadmap](Mantenimiento/ROADMAP_KIT.md): mejoras propuestas y todavía no aplicadas, con su evidencia y prioridad.
- [Casos reales](Mantenimiento/CASOS_DE_TRASPASO.md): qué funcionó y qué falló cada vez que un comando se usó sobre un proyecto. Registro interno, no distribuible.
- [Registro de mejoras](Mantenimiento/REGISTRO_MEJORAS_KIT.md): criterios generalizables y comprobaciones.
- [Continuidad del mantenimiento](Mantenimiento/CONTINUIDAD_2026-10-13.md) y [revisión integral](Mantenimiento/REVISION_INTEGRAL_2026-10-13.md): qué se quería, qué se hizo y por qué. El [relevo MK-042](Mantenimiento/RELEVO_MANTENIMIENTO_KIT.md) queda como antecedente de la etapa anterior.
