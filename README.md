# Kit Universal de Inicio de Proyectos con IA

**Una forma de trabajar proyectos con inteligencia artificial en la que lo decidido queda escrito y no se pierde entre conversaciones.**

Quien ha llevado un proyecto largo con una IA conoce el problema. Después de semanas de trabajo abres una conversación nueva y la IA ya no recuerda qué se decidió, qué estaba aprobado ni por qué se descartó una opción. Hay que volver a explicarlo todo, y en el camino algo que solo era una idea termina tratado como si estuviera aprobado.

El kit parte de una solución sencilla: que el proyecto viva en una carpeta de tu computador y no en la conversación. En esa carpeta quedan escritos el propósito, las decisiones con su motivo y lo que falta por hacer, y la IA trabaja directamente sobre esos documentos. Los lee al empezar cada sesión y los actualiza al terminarla, de modo que puedes cerrar una conversación y abrir otra, cambiar de aplicación o pasarle el proyecto a otra persona sin perder el hilo.

Para lograrlo, el kit reúne tres cosas: los métodos y las plantillas que dicen qué escribir y cómo, unos comandos que guían a tu aplicación de IA en cada paso y, en Windows, un instalador que prepara el equipo.

**Versión metodológica: 3.5.0 · 2026-10-26 · Repositorio privado, de uso no comercial ([licencia](LICENSE)).**

[Cómo funciona](#cómo-funciona) · [Para quién es](#para-quién-es) · [Cómo empezar](#cómo-empezar) · [Los comandos](#los-comandos) · [Qué incluye](#qué-incluye) · [Estado y límites](#estado-y-límites) · [Manual de usuario](MANUAL_USUARIO.md)

## Cómo funciona

Todo el método gira en torno a esa carpeta. Un proyecto entra al kit una sola vez, por el camino que corresponde a su origen, y desde entonces cada sesión de trabajo sigue el mismo ciclo: retomar lo que dice la carpeta, trabajar y dejarla al día al cerrar.

![Ciclo de trabajo con el kit: el proyecto entra una vez con /kit-iniciar, /kit-adoptar o /kit-recibir, lo que crea sus documentos en la carpeta; después cada sesión retoma leyendo la carpeta, trabaja y cierra escribiendo en ella](04_Recursos_Reutilizables/Imagenes/ciclo_de_sesiones.svg)

La entrada depende de dónde viene el proyecto. Si es nuevo, `/kit-iniciar` lo define contigo y propone cómo organizarlo. Si ya existe, `/kit-adoptar` propone qué agregarle sin reorganizar lo que tiene. Y si lo conducía otra IA, primero se recibe, luego se adopta y por último se revisa entero antes de seguir. En los tres casos la IA presenta un diagnóstico o una propuesta y solo escribe cuando la apruebas. Al terminar, la carpeta tiene sus documentos base, desde el diagnóstico hasta las reglas del proyecto, que el [manual](MANUAL_USUARIO.md#qué-queda-en-la-carpeta-de-un-proyecto) describe uno por uno.

A partir de ahí, la carpeta hace de puente entre una sesión y la siguiente. Al cerrar, la IA deja escrito el estado del proyecto; al retomar, lo lee y te dice dónde quedó el trabajo y qué sigue. Como nada importante depende del chat, cada sesión puede empezar en una conversación nueva (en Claude Code, con `/clear`), y eso además evita arrastrar conversaciones largas que consumen el límite de uso.

Durante el trabajo rige la misma regla que en la entrada: la IA propone y tú decides. Si le preguntas qué opina de una idea, te responde sin crear archivos ni empezar a construir. Si le entregas un documento, como la propuesta de un proveedor, lo analiza como material y no lo convierte en requisito mientras tú no lo indiques. Y antes de comprometerse a algo, declara qué herramientas tiene y a qué puede acceder de verdad. Estas reglas están escritas una sola vez, en el [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y cada proyecto lleva un resumen en su archivo `AGENTS.md`.

## Qué cambia en tu forma de trabajar

En la práctica, ese ciclo cambia cosas concretas del trabajo diario:

| Sin el kit | Con el kit |
|---|---|
| Las decisiones quedan en el chat y se pierden al abrir otra conversación | Cada decisión se escribe en un registro, con su motivo |
| Una idea se toma por un requisito aprobado | La IA separa lo comprobado, lo supuesto y lo que tú aprobaste |
| Cada sesión empieza explicando todo de nuevo | La IA lee el estado del proyecto y continúa desde ahí |
| Cambiar de IA obliga a reconstruir el contexto | Otra IA retoma el proyecto desde sus archivos |
| Las conversaciones largas gastan el límite de uso del plan | Cada tarea tiene su propia sesión, más corta, y el cierre deja todo escrito |
| La IA empieza a construir en cuanto mencionas una idea | Conversar no es ejecutar: nada se crea sin tu autorización |

## Para quién es

Este modo de trabajar rinde en proyectos que duran más de una conversación: preparar un informe para una gerencia, evaluar qué solución comprar, rehacer un sitio web, entender un proceso o intervenir un sistema. No hace falta usar todo el kit; cada proyecto toma solo las partes que necesita.

Como la IA tiene que leer y escribir en la carpeta, necesitas una aplicación que trabaje con los archivos de tu computador, como Claude Code, ChatGPT Codex u OpenCode. Un chat que solo funciona en el navegador no sirve, porque no puede guardar nada en tus documentos. Los comandos del kit usan además Python, y Git, aunque es opcional, permite guardar cada versión del proyecto y volver atrás.

El kit ordena el trabajo, pero no garantiza resultados comerciales ni técnicos, y tampoco evita por sí solo que se pierda información: eso depende de aplicar los métodos y de validar lo que se produce.

## Cómo empezar

Si el kit te sirve, en Windows bastan cuatro pasos:

1. **Consigue el kit.** Clónalo con Git, que permite actualizarlo después, o descárgalo como ZIP desde GitHub. Déjalo en una carpeta propia, separada de tus proyectos.
2. **Instala.** Abre `Instalador del kit.cmd`, que está en esa carpeta. Revisa tu equipo, instala Git y Python si faltan y tú lo aceptas, y deja los comandos del kit en la aplicación de IA que elijas. No hace nada sin que marques una casilla y aceptes lo que se hará; la [guía del instalador](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/Guía%20del%20instalador.md) explica cada pantalla.
3. **Empieza un proyecto.** Abre tu aplicación de IA en la carpeta del proyecto (si es nuevo, créala vacía) y escribe `/kit-iniciar`, o `/kit-adoptar` si el proyecto ya existe. En OpenCode, los comandos se escriben con `@` en lugar de `/`.
4. **Trabaja por sesiones.** Empieza cada una con `/kit-retomar` y termínala con `/kit-cierre`.

Fuera de Windows, la instalación se hace con `python instalar.py`, como explica la [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md). Y si prefieres no instalar nada, puedes copiar en el chat el bloque del [archivo de inicio](00_INICIADOR_PARA_ORQUESTADOR.md) y pedir «lee y aplica este iniciador para comenzar». El [manual](MANUAL_USUARIO.md#antes-de-empezar) detalla los requisitos y los primeros pasos.

## Los comandos

Los comandos son la forma práctica de seguir el ciclo sin tener que recordar cada paso. Se escriben en el chat de tu aplicación, solo se ejecutan cuando tú los pides, y cada uno avisa si le conviene un modelo de IA más capaz o uno más rápido.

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

Detrás de los comandos hay una biblioteca organizada por capas: un núcleo que usa todo proyecto, métodos que se eligen según la pregunta por resolver, módulos para tipos de trabajo concretos y recursos opcionales.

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

Se eligen por necesidad; seleccionar uno no activa todos sus pasos, y se combinan dentro de una organización única, sin duplicar memorias ni decisiones. Siguen la versión del kit, salvo el de migración, que declara la suya.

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
