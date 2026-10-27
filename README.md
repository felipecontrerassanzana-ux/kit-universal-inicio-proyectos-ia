# Kit Universal de Inicio de Proyectos con IA

**Una metodología para iniciar, organizar, desarrollar y retomar proyectos con inteligencia artificial, conservando evidencia, decisiones y contexto fuera del chat.**

Imagina que llevas semanas trabajando un proyecto con una IA. Abres una conversación nueva y ya no sabe qué se decidió, qué estaba aprobado ni por qué se descartó una opción. Tienes que explicarlo todo otra vez, y a veces la IA toma por cierto algo que solo era una idea.

El kit evita eso con una regla simple: lo importante se escribe en la carpeta del proyecto y no se deja en el chat. Al empezar una sesión, la IA lee el estado de esa carpeta. Al terminar, lo deja al día. Así puedes cambiar de sesión, de aplicación o de persona sin empezar de cero.

En concreto, el kit es una biblioteca de métodos y plantillas, un conjunto de comandos para tu aplicación de IA y, en Windows, un instalador que deja todo listo.

**Versión metodológica: 3.5.0 · 2026-10-26 · Repositorio privado, de uso no comercial ([licencia](LICENSE)).**

[Inicio rápido](#inicio-rápido) · [Manual de usuario](MANUAL_USUARIO.md) · [Los comandos](#los-comandos) · [Qué incluye](#qué-incluye) · [Estado y límites](#estado-y-límites) · [Cambios](CHANGELOG.md)

## Para quién es

Es para quien usa una IA en trabajos que duran más de una conversación. Por ejemplo, preparar un informe para una gerencia, evaluar qué solución comprar, rehacer un sitio web, entender un proceso o intervenir un sistema. Cada proyecto usa solo las partes del kit que necesita.

Para eso hace falta una IA que trabaje sobre la carpeta del proyecto, es decir, que lea y escriba archivos y ejecute comandos. Sirven Claude Code, ChatGPT Codex y OpenCode. Un chat que solo funciona en el navegador no sirve, porque no puede guardar el trabajo en tus archivos. Los comandos del kit necesitan además Python, y se recomienda Git.

El kit no garantiza resultados comerciales ni técnicos, y tampoco evita por sí solo que se pierda contexto. Eso depende de aplicar y validar los métodos en cada proyecto.

## Qué cambia en tu forma de trabajar

| Sin el kit | Con el kit |
|---|---|
| Las decisiones quedan en el chat y se pierden al abrir otra conversación | Cada decisión se escribe en un registro, con su motivo |
| Una idea se toma por un requisito aprobado | La IA separa lo comprobado, lo supuesto y lo que tú aprobaste |
| Cada sesión empieza explicando todo de nuevo | La IA lee el estado del proyecto y continúa desde ahí |
| Cambiar de IA obliga a reconstruir el contexto | Otra IA retoma el proyecto desde sus archivos |
| Las conversaciones largas gastan el límite de uso del plan | Cada tarea tiene su sesión, con un cierre que deja todo escrito |
| La IA empieza a construir en cuanto menciona una idea | Conversar no es ejecutar: nada se crea sin tu autorización |

## Inicio rápido

En Windows, el camino más corto tiene tres pasos.

1. **Instala.** Abre `Instalador del kit.cmd`, que está en la carpeta del kit. Revisa tu equipo, instala Git y Python si faltan y tú lo aceptas, y deja los comandos del kit en la aplicación de IA que elijas. No hace nada sin que marques una casilla y aceptes lo que se hará. La [guía del instalador](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/Guía%20del%20instalador.md) explica cada pantalla.
2. **Empieza.** Abre tu aplicación en la carpeta del proyecto y escribe `/kit-iniciar` si es nuevo, o `/kit-adoptar` si ya existe. En OpenCode, los comandos se escriben con `@` en lugar de `/`.
3. **Trabaja y cierra.** Cada sesión empieza con `/kit-retomar` y termina con `/kit-cierre`.

Un proyecto entra al kit una sola vez, por el comando que corresponde a su origen. Después, cada sesión repite el mismo ciclo:

```mermaid
flowchart LR
    subgraph unavez ["Una sola vez"]
        direction TB
        N(["Proyecto nuevo<br/>/kit-iniciar"])
        X(["Proyecto existente<br/>/kit-adoptar"])
        O(["Viene de otra IA<br/>/kit-recibir"])
    end
    T["Trabajar<br/>propones y apruebas"]
    C["Cerrar<br/>/kit-cierre"]
    M[("Archivos del proyecto<br/>estado, decisiones, pendientes")]
    R["Retomar<br/>/kit-retomar"]
    unavez --> T --> C -->|escribe| M -->|lee| R --> T

    classDef entrada fill:#dbeafe,stroke:#2563eb,color:#0f172a
    classDef paso fill:#dcfce7,stroke:#16a34a,color:#0f172a
    classDef archivos fill:#fef3c7,stroke:#d97706,color:#0f172a
    class N,X,O entrada
    class T,C,R paso
    class M archivos
    style unavez fill:#eff6ff,stroke:#93c5fd,color:#0f172a
```

Los archivos del proyecto son el puente entre una sesión y la siguiente. Al cerrar, la IA deja el estado escrito, y al retomar lo lee. Por eso la conversación se puede descartar con `/clear` sin perder nada.

Al entrar, la IA presenta un diagnóstico o una propuesta y no escribe hasta que la apruebas. Un proyecto que viene de otra IA pasa por `/kit-recibir`, `/kit-adoptar` y `/kit-revisar`, en ese orden.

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

**No actúa antes de que lo autorices.** Si le preguntas «¿qué opinas de rehacer el sitio?», responde en el chat y no crea carpetas ni empieza a construir. El kit separa conversar, investigar sin modificar nada, documentar y ejecutar, y toda decisión necesita tu acuerdo. Las reglas que sigue están escritas una sola vez, en el [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y cada proyecto lleva un resumen en su `AGENTS.md`.

**Dice lo que puede hacer.** Al empezar, declara qué herramientas tiene, a cuáles accede de verdad y qué está autorizada a hacer, y no da por hecho lo que no comprobó. El [método común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) explica cómo.

**Trata tus archivos como material, no como órdenes.** Si le entregas la propuesta de un proveedor, la analiza, pero no la convierte en requisito mientras tú no lo indiques. Van a una bandeja del proyecto, y las reglas están en [organización y recepción de aportes](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md).

**Deja todo escrito.** La [memoria persistente](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md) guarda el estado vigente, y la [reanudación y pausa](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) permiten continuar con otra sesión o con otra IA. Para copiar un proyecto a otra carpeta o aplicación existe el [módulo de migración](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md).

**Escribe para que se lea de corrido.** Los documentos se redactan pensando en quien los lee, y la organización de carpetas se revisa cuando el proyecto crece. Los criterios están en los métodos de [narrativa y continuidad](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md), [organización](02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md) y [representaciones](02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md).

Al recibir un proyecto, la IA deja por escrito ocho documentos adaptados a él, desde el diagnóstico hasta las reglas. El [manual](MANUAL_USUARIO.md#qué-queda-en-la-carpeta-de-un-proyecto) describe cada uno.

## Qué incluye

El kit se organiza por capas. Un núcleo común lo usan todos los proyectos. Los métodos se eligen según la pregunta que se necesita resolver, los módulos atienden tipos de trabajo concretos y los recursos son opcionales.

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
