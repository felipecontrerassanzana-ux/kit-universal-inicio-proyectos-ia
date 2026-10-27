# Kit Universal de Inicio de Proyectos con IA

**Una metodología para iniciar, organizar, desarrollar y retomar proyectos con inteligencia artificial, conservando evidencia, decisiones y contexto fuera del chat.**

Un proyecto que se trabaja con una IA suele guardar sus decisiones dentro de las conversaciones. Allí una idea se confunde con un requisito aprobado, la información vieja se reutiliza como si siguiera vigente y el contexto se pierde al cambiar de sesión o de herramienta.

El kit resuelve esto escribiendo el trabajo en los archivos del proyecto y no en el chat. Define el propósito y el alcance, separa lo comprobado de lo supuesto y registra cada decisión. Deja además el estado por escrito, de modo que otra sesión, otra persona u otra IA pueda retomar el proyecto sin reconstruirlo.

**Versión metodológica: 3.5.0 · 2026-10-26 · Repositorio privado, de uso no comercial ([licencia](LICENSE)).**

[Inicio rápido](#inicio-rápido) · [Manual de usuario](MANUAL_USUARIO.md) · [Los comandos](#los-comandos) · [Qué incluye](#qué-incluye) · [Estado y límites](#estado-y-límites) · [Cambios](CHANGELOG.md)

## Para quién es

Es para quien trabaja con una IA y quiere hacerlo de forma ordenada y verificable. Sirve para una investigación, un informe, la evaluación de una solución, un sitio web, el análisis de un proceso o una intervención técnica. Cada proyecto usa solo las partes del kit que necesita.

Hace falta una IA que trabaje sobre la carpeta del proyecto: que lea y escriba archivos y ejecute comandos, como Claude Code, ChatGPT Codex u OpenCode. Un chat que solo funciona en el navegador no sirve, porque no puede llevar los archivos. Los comandos del kit necesitan además Python, y se recomienda Git.

El kit no garantiza resultados comerciales ni técnicos. Tampoco evita por sí solo que se pierda contexto: eso depende de aplicar y validar los métodos en cada proyecto.

## Qué obtienes

Al aplicar el kit, cada proyecto cuenta con:

- Un diagnóstico de lo que realmente existe, antes de escribir o construir.
- Objetivos, usuarios, límites y resultados definidos para cada etapa.
- Hechos, supuestos, candidatos y decisiones por separado, para no tomar una fuente antigua por vigente.
- Una estructura de carpetas propia, que se revisa cuando el proyecto crece.
- Una memoria con el estado vigente, un registro de decisiones y un roadmap.
- Pausas y traspasos que conservan el historial, para que una IA nueva sepa qué está autorizado y qué falta.

## Inicio rápido

En Windows, el camino más corto tiene tres pasos.

1. **Instala.** Abre `Instalador del kit.cmd`, que está en la carpeta del kit. Revisa tu equipo, instala Git y Python si faltan y tú lo aceptas, y deja los comandos del kit en la aplicación de IA que elijas. No hace nada sin que marques una casilla y aceptes lo que se hará. La [guía del instalador](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/Guía%20del%20instalador.md) explica cada pantalla.
2. **Empieza.** Abre tu aplicación en la carpeta del proyecto y escribe `/kit-iniciar` si es nuevo, o `/kit-adoptar` si ya existe. En OpenCode, los comandos se escriben con `@` en lugar de `/`.
3. **Trabaja y cierra.** Cada sesión empieza con `/kit-retomar` y termina con `/kit-cierre`. El estado queda en los archivos, no en la conversación.

El ciclo completo se ve así. Un proyecto nuevo o uno existente entran por un comando distinto y, desde entonces, todas las sesiones siguen el mismo recorrido.

```mermaid
flowchart TD
    N["Proyecto nuevo<br/>/kit-iniciar"] --> T
    E["Proyecto existente<br/>/kit-adoptar"] --> T
    subgraph ciclo ["Cada sesión siguiente"]
        R["/kit-retomar<br/>lee el estado de los archivos"] --> T["Trabajar<br/>la IA propone, tú apruebas"]
        T --> C["/kit-cierre<br/>deja el estado escrito"]
        C --> L["/clear<br/>conversación vacía"]
        L --> R
    end
```

El estado vive en los archivos del proyecto y la conversación se descarta. Por eso es seguro empezar de nuevo con `/clear` después de cerrar.

Fuera de Windows, la instalación se hace con `python instalar.py`, que explica la [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md). Si prefieres no instalar nada, copia el bloque del [archivo de inicio](00_INICIADOR_PARA_ORQUESTADOR.md) en el chat y pide «lee y aplica este iniciador para comenzar». Los requisitos y los primeros pasos, con más detalle, están en el [manual](MANUAL_USUARIO.md#antes-de-empezar).

## Los comandos

Se escriben en el chat de tu aplicación y solo se ejecutan cuando tú los pides. Cada uno indica qué nivel de modelo le conviene.

| Comando | Cuándo usarlo |
|---|---|
| `/kit-iniciar` | Una carpeta de proyecto nuevo |
| `/kit-adoptar` | Un proyecto existente que no sigue el kit, o sigue una versión anterior |
| `/kit-recibir` | Un proyecto que conducía otra aplicación |
| `/kit-revisar` | Tras recibir un proyecto y antes de trabajarlo |
| `/kit-retomar` | Al empezar una sesión en un proyecto ya recibido |
| `/kit-cierre` | Al terminar una sesión de trabajo |
| `/kit-pausar` y `/kit-reactivar` | Cuando decides detener un proyecto y cuando decides levantar la pausa |
| `/kit-informe` | Para entregar un informe a alguien de fuera del trabajo |

La [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) describe qué hace cada uno. Claude Code cuenta además con un [adaptador](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md) que bloquea la escritura en los proyectos pausados, crea accesos directos y calcula las horas dedicadas a cada uno.

## Cómo trabaja la IA con tu proyecto

**Pregunta antes de actuar.** Pedir una opinión no autoriza a crear archivos ni a desarrollar una solución. El kit separa conversar, investigar sin modificar nada, documentar y ejecutar, y las decisiones necesitan tu acuerdo. Las reglas que la IA sigue están escritas una sola vez, en el [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y cada proyecto lleva un resumen en su `AGENTS.md`.

**Dice lo que puede hacer.** Al empezar, la IA declara qué herramientas tiene, a cuáles accede de verdad y qué está autorizada a hacer. El [método común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) explica cómo.

**Trata tus archivos como material, no como órdenes.** Los PDF, imágenes y planillas que le entregas van a una bandeja del proyecto y se analizan. Solo tu indicación explícita les da autoridad. Las reglas están en [organización y recepción de aportes](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md).

**Deja todo escrito.** La [memoria persistente](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md) guarda el estado vigente. La [reanudación y pausa](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) permiten continuar con otra sesión o con otra IA. Para copiar un proyecto a otra carpeta o aplicación existe el [módulo de migración](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md).

**Cuida que se pueda leer.** Los documentos se escriben para leerse de corrido, y la organización de carpetas se revisa cuando el proyecto crece. Los criterios están en los métodos de [narrativa y continuidad](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md), [organización](02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md) y [representaciones](02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md).

Cuando recibe un proyecto, la IA deja por escrito varios documentos adaptados a él: el diagnóstico, la matriz inicial, el esquema de carpetas, la memoria, las decisiones, las preguntas pendientes, el roadmap y las reglas. El [manual](MANUAL_USUARIO.md#qué-queda-en-la-carpeta-de-un-proyecto) describe qué contiene cada uno.

## Qué incluye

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

- **Informe sobre un tema:** núcleo, investigación, análisis de fuentes y módulo documental. No requiere HTML.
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
