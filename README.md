# Kit Universal de Inicio de Proyectos con IA

**Una metodología para iniciar, organizar, desarrollar y retomar proyectos con inteligencia artificial, conservando evidencia, decisiones y contexto fuera del chat.**

Cuando un proyecto se trabaja con una IA, lo que se decidió suele quedar disperso en conversaciones: se confunde una idea con un requisito aprobado, se reutiliza información antigua y se pierde el contexto al cambiar de sesión o de herramienta. El kit propone una forma de trabajar para que el proyecto viva en sus archivos y no en el chat: define el propósito y el alcance, separa lo comprobado de lo supuesto, registra las decisiones y deja el estado escrito para que otra sesión, otra persona o otra IA pueda retomarlo.

**Versión metodológica: 3.5.0 · 2026-10-26 · Repositorio privado, de uso no comercial ([licencia](LICENSE)).**

[Inicio rápido](#inicio-rápido) · [Manual de usuario](MANUAL_USUARIO.md) · [Los comandos](#los-comandos) · [Qué incluye](#qué-incluye) · [Estado y límites](#estado-y-límites) · [Cambios](CHANGELOG.md)

## Para quién es

Es para quien trabaja proyectos con una IA y quiere que el trabajo sea ordenado, verificable y retomable: investigaciones, documentación, evaluación de soluciones, sitios y portales, análisis de procesos o intervenciones técnicas. Cada proyecto elige las herramientas que necesita; el kit no obliga a usar una tecnología ni todos sus módulos.

**Requisito:** una IA que trabaje sobre la carpeta del proyecto, que lea y escriba archivos y ejecute comandos, como Claude Code, ChatGPT Codex u OpenCode. Un chat que solo funciona en el navegador no sirve, porque no puede llevar los archivos del proyecto. Para los comandos y las herramientas hace falta además Python, y se recomienda Git.

**No es** un producto que garantice resultados comerciales o técnicos, ni evita por sí solo la pérdida de contexto: el resultado depende de aplicar y validar los métodos en cada proyecto.

## Qué obtienes

- Revisar lo que realmente existe antes de escribir o implementar.
- Definir objetivos, usuarios, límites y resultados de cada etapa.
- Separar hechos comprobados, declaraciones, inferencias, candidatos y decisiones, y no tomar una fuente previa por vigente o aprobada.
- Una estructura de carpetas propia del proyecto, que se revisa cuando el proyecto crece.
- Una memoria con el estado vigente breve y la historia aparte, un registro de decisiones y un roadmap.
- Pausas y traspasos que conservan el historial, de modo que una IA nueva entienda desde los archivos qué está autorizado y qué falta.

## Inicio rápido

En Windows:

1. **Abre `Instalador del kit.cmd`**, en la carpeta del kit. Revisa el equipo, instala Git y Python si faltan y tú lo aceptas, detecta Claude Code, ChatGPT Codex y OpenCode, y deja los comandos del kit en las que elijas. No instala nada sin que marques una casilla y aceptes lo que se hará. Cómo se usa: la [guía del instalador](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/Guía%20del%20instalador.md). Para quien prefiere la línea de comandos, o en otro sistema, `python instalar.py`, que explica la [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md).
2. **Abre tu aplicación de IA en la carpeta del proyecto** y escribe `/kit-iniciar` si es un proyecto nuevo, o `/kit-adoptar` si ya existe. En OpenCode los comandos se escriben con `@` en lugar de `/`.
3. **Trabaja y cierra cada sesión.** Empieza con `/kit-retomar` y termina con `/kit-cierre`; el estado queda en los archivos del proyecto, no en la conversación.

Sin instalar los comandos, el kit también funciona pidiendo en tus palabras «lee y aplica este iniciador para comenzar» con el [iniciador](00_INICIADOR_PARA_ORQUESTADOR.md), que lleva un bloque listo para copiar. Los requisitos y los primeros pasos, con más detalle, están en el [manual](MANUAL_USUARIO.md#antes-de-empezar).

## Los comandos

Se escriben en el chat de tu aplicación, solo cuando tú los pides. Cada uno dice qué nivel de modelo le conviene.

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

Qué hace cada uno: [guía de los comandos](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md). Para Claude Code hay además un [adaptador](04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md) con un bloqueo de escritura para proyectos pausados, accesos directos por proyecto y el cálculo de horas por proyecto.

## Cómo trabaja la IA con tu proyecto

- **Conversar no es ejecutar.** Pedir opinión no autoriza crear archivos ni desarrollar una solución. El kit distingue conversación, investigación de solo lectura, documentación y ejecución; las decisiones requieren tu acuerdo con un alcance definido. Las reglas que la IA debe seguir están una sola vez, en el [componente 05](01_Inicio_Universal/05_AGENTS_PLANTILLA.md), y resumidas en el `AGENTS.md` de cada proyecto.
- **Tus aportes son material para analizar, no reglas.** Los PDF, imágenes y planillas que reúnes van a una bandeja del proyecto; solo tu indicación explícita les da autoridad. Ver [organización y recepción de aportes](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md).
- **Declara qué puede hacer.** Al empezar, la IA dice qué herramientas tiene, a qué tiene acceso comprobado y qué está autorizada a hacer. Ver el [método común](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md).
- **Todo queda escrito.** La [memoria persistente](01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md) guarda el estado vigente, y la [reanudación y pausa](01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) permiten continuar con otra sesión o con otra IA. Para copiar un proyecto a otra carpeta o aplicación está el [módulo de migración](03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md).
- **Los documentos se leen de corrido** y la organización se revisa cuando el proyecto crece: [narrativa y continuidad](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md), [organización](02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md) y [representaciones](02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md).

Tras la recepción de un proyecto quedan, adaptados a él: un diagnóstico, una matriz inicial del proyecto, un esquema de carpetas propio, la memoria persistente, el registro de decisiones, las preguntas pendientes, un roadmap, y las reglas y el iniciador del proyecto. Lo que cada uno contiene está en el [manual](MANUAL_USUARIO.md#qué-queda-en-la-carpeta-de-un-proyecto).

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

Los [métodos transversales](02_Metodos_Transversales/README.md) se eligen por la pregunta que se necesita resolver: investigación, análisis documental, comparación de alternativas, diagramas y modelos, organización y trazabilidad, narrativa y continuidad, y capacidades y autoridad. Apoyan distintos tipos de proyecto sin imponer una solución sectorial.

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

- **Informe de investigación:** núcleo, investigación, análisis de fuentes y módulo documental. No requiere HTML.
- **Propuesta de portal:** núcleo, investigación y módulo web. No publica el sitio.
- **Evaluación de una solución técnica:** núcleo, módulo de productos y comparación. No autoriza una compra.
- **Intervención técnica autorizada:** núcleo, módulo recuperable y fichas de configuración y aceptación.

### Recursos reutilizables

- **[Doce plantillas](04_Recursos_Reutilizables/Plantillas/README.md):** diez fichas vacías, una versión breve de las reglas del proyecto y un informe ejecutivo. Se copian al proyecto solo las necesarias.
- **[Comandos del kit](04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md) e [instalador para Windows](04_Recursos_Reutilizables/Codigo/Instalador_del_kit/README.md):** ya descritos arriba. Opcionales; no contienen reglas propias, cada comando remite al núcleo.
- **Herramientas opcionales sin dependencias:** [inventario y verificación](04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/README.md) de los archivos de un proyecto, [revisión de redacción](04_Recursos_Reutilizables/Codigo/Revision_de_Redaccion/README.md) para antes de entregar un documento y [generador de informes en PDF](04_Recursos_Reutilizables/Codigo/Generador_PDF/README.md).
- **[Referencia técnica para Windows](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md):** scripts PowerShell y suites de prueba. La metodología universal no depende de Windows. Su [validación](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/VALIDACION.md) corresponde al núcleo aislado y no acredita una instalación completa ni el funcionamiento en un proyecto nuevo.

## Estado y límites

- **Versión 3.5.0 (2026-10-26).** Los archivos de reglas de los proyectos dejan de llevar la ruta del kit, que es de cada equipo, y remiten a `.kit-universal/ruta.txt`, que deja el instalador de los comandos. La evolución de todas las versiones está en el [CHANGELOG](CHANGELOG.md).
- **Qué se ha probado.** La recepción y la adopción de proyectos con los comandos se observaron en casos reales; el instalador se probó en un equipo. No se ha probado un traspaso con copia entre carpetas o hacia otra aplicación, ni el uso de los comandos en ChatGPT Codex. Las revisiones de documentación, enlaces y sintaxis tienen un alcance acotado y no equivalen a probar la metodología con distintos usuarios, aplicaciones de IA o entornos.
- **Cómo usar una copia.** Como referencia local, el kit permanece separado y en solo lectura y el proyecto registra la versión y los módulos que usa. Como biblioteca completa, se mantiene el árbol de componentes vigentes con sus rutas relativas. Como paquete seleccionado, se incluyen el núcleo, los módulos elegidos y todas sus dependencias, se adapta el índice para no apuntar a módulos ausentes y se comprueban los enlaces.
- **Actualizar el kit no actualiza los proyectos ya iniciados.** Un proyecto adopta una versión con `/kit-adoptar`, cuando está integrada en la rama principal. Qué versión está publicada se comprueba en Git.
- **Licencia de uso no comercial.** Puedes usarlo, copiarlo, adaptarlo y compartirlo con atribución, sin venderlo ni cobrar por él. La documentación va con Creative Commons Atribución-NoComercial 4.0 y el código con PolyForm Noncommercial 1.0.0; el resumen está en [LICENSE](LICENSE) y los textos en [Licencias](Licencias/). El núcleo de Windows conserva sus [atribuciones](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/Metadatos_Procedencia/ATRIBUCIONES.md). No se otorgan permisos nuevos sobre aportes ajenos.
- **Para colaborar.** El repositorio es privado y usa la rama `main`; incluye plantillas de incidencias y de solicitudes de revisión, y no ejecuta automáticamente el código técnico. Antes de proponer cambios, [CONTRIBUTING](CONTRIBUTING.md); para el tratamiento de información, [SECURITY](SECURITY.md).

## Para quienes mantienen el kit

Estos registros son de quienes mantienen la biblioteca; un proyecto que usa el kit no necesita leerlos.

- [Memoria persistente del kit](Mantenimiento/MEMORIA_PERSISTENTE_KIT.md): estado vigente del mantenimiento, alcance autorizado y pendientes; lo fechado, en su [historia](Mantenimiento/MEMORIA_HISTORIA_KIT.md).
- [Decisiones](Mantenimiento/DECISIONES_KIT.md) del responsable, con la delegación del mantenimiento y lo que sigue reservado.
- [Roadmap](Mantenimiento/ROADMAP_KIT.md): mejoras propuestas y todavía no aplicadas, con su evidencia y prioridad.
- [Casos reales](Mantenimiento/CASOS_DE_TRASPASO.md): qué funcionó y qué falló cada vez que un comando se usó sobre un proyecto. Registro interno, no distribuible.
- [Registro de mejoras](Mantenimiento/REGISTRO_MEJORAS_KIT.md): criterios generalizables y comprobaciones.
- [Continuidad del mantenimiento](Mantenimiento/CONTINUIDAD_2026-10-13.md) y [revisión integral](Mantenimiento/REVISION_INTEGRAL_2026-10-13.md): qué se quería, qué se hizo y por qué. El [relevo MK-042](Mantenimiento/RELEVO_MANTENIMIENTO_KIT.md) queda como antecedente de la etapa anterior.
