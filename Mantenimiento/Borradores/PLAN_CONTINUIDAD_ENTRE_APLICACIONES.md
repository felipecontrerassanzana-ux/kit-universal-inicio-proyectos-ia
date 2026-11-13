# Plan de adaptación para continuidad entre aplicaciones

Estado: abierto; primera tanda autorizada el 2026-11-13, en implementación y verificación local; publicación pendiente.
Fecha: 2026-11-13. Origen: RK-184; reúne las brechas de RK-32 (uso en las tres aplicaciones), RK-42 (perfiles ejecutables), RK-88 (cobertura) y RK-130 (identificación del modelo).
Destino de lo confirmado: núcleo de continuidad, adaptadores, comandos y herramientas afectados; resultados en el registro de mejoras y casos del mantenimiento.

Procedencia actualizada el 2026-11-13: plan y auditoría preparados por Codex en sesiones anteriores; primera tanda implementada y comprobada por Codex en VS Code con gpt-6.1-sol. El responsable humano solicitó el plan, autorizó continuar y decidió la conducción neutral. El trabajo previo de Claude conserva su procedencia; las pruebas de la tanda no equivalen a aceptación interactiva o publicación. Los detalles históricos y límites están en MK-266 a MK-269 y C-68/C-69 del mantenimiento.

## Resultado buscado

el responsable humano debe poder abrir un mismo proyecto con Claude Code, Codex u OpenCode y continuar desde sus archivos. La aplicación selecciona su adaptador y declara sus capacidades reales. El proyecto conserva una memoria, sus decisiones, sus permisos y su historial; cambiar de aplicación sobre esa misma carpeta no exige copiar contexto ni realizar una recepción completa por rutina.

el responsable humano autorizó continuar esta tanda y precisó la conducción independiente de aplicación en DK-058. Se implementan las etapas 1 a 4 y sus pruebas locales; los recorridos interactivos y la publicación conservan sus condiciones de aceptación. La prioridad actual es completar Codex sin romper Claude Code ni OpenCode. La cuenta Plus es el recurso disponible para trabajar, pero no define reglas ni dependencias permanentes del kit.

## Punto de partida comprobado

- Los once skills instalados en `~/.agents/skills/` coinciden con la salida del instalador para Codex. `kit-transcribir` existe en el avance local y todavía no está instalado. Comparación de contenido realizada en esta sesión.
- La retoma ejecutada desde Codex declaró cobertura completa consultando un registro de Claude. `cobertura.py`, función `ubicar_registro`, selecciona el último JSONL de Claude para esa carpeta sin identificar esta sesión.
- `sesion.py`, función `consumo_de_la_sesion`, llama al contabilizador del adaptador de Claude. El cierre adaptado conserva esa llamada y puede atribuir cifras de otra aplicación.
- La consulta restringida informó GitHub sin sesión y WSL sin distribuciones. Las consultas autorizadas fuera del aislamiento confirmaron sesión de GitHub y Ubuntu instalado. Falta distinguir acceso denegado de ausencia.
- La plantilla breve y el manual conservan una instrucción antigua sobre mensajes que mezclan orden y pregunta. El componente 05 contiene el criterio posterior. La regla de versiones de `AGENTS.md` tampoco está conciliada con DK-051, que permite parches por tandas de herramientas y comandos.
- La conducción vigente y DK-015 nombran a Claude. El objetivo neutral del kit no permite ampliar por inferencia las excepciones de mantenimiento.
- El comprobador dio cero problemas en 133 documentos. En una copia temporal del árbol actual, las 39 ejecuciones del flujo completo pasaron en 499,9 segundos, incluidas las suites de PowerShell 7 y 5.1. Eso no acredita los recorridos interactivos de Codex ni la ausencia de contradicciones documentales.

La revisión fue transversal y las pruebas cubrieron el árbol actual. No fue una revisión manual línea por línea de todo el código. Las revisiones delegadas se interrumpieron por el límite de uso; sus hallazgos se contrastaron directamente cuando sustentan este plan. Los logs temporales no son evidencia durable para futuras sesiones: conservar el resumen anterior y volver a ejecutar cuando cambie el código afectado.

## Diseño propuesto

Separar tres objetos: el estado del proyecto, el perfil de la aplicación y el contexto efectivo de la sesión. El modelo elegido es un dato adicional; no identifica por sí solo la aplicación ni sus permisos.

| Objeto | Fuente y función | Regla de continuidad |
|---|---|---|
| Proyecto | Reglas, memoria, decisiones, roadmap y Git existentes | Una fuente responsable por materia, compartida entre aplicaciones |
| Aplicación | Adaptador de Claude Code, Codex u OpenCode | Declara mecanismos y capacidades soportados; no repite las reglas del núcleo |
| Sesión | Evidencia del entorno, aplicación, cliente, carpeta y sesión actuales | Selecciona el adaptador y limita qué resultados pueden atribuirse a esta ejecución |
| Modelo | Aviso actual del cliente o mecanismo verificado del adaptador | Se actualiza si cambia; una configuración predeterminada no prueba el modelo activo |

Ampliar las piezas existentes antes de crear otro sistema de configuración. La interfaz concreta se decidirá en la etapa 2: evaluar un parámetro explícito de aplicación y los datos verificables del entorno. No elegir la aplicación por el nombre del modelo, por la última conducción de la memoria ni por la existencia de registros antiguos. Ante ambigüedad, preguntar solo lo necesario y continuar las lecturas independientes.

La identificación automática es selección técnica, no autorización. Los permisos del proyecto mantienen su alcance; las delegaciones personales ambiguas se aclaran con el responsable humano una vez. Los permisos de la aplicación siguen operando aparte.

## Etapas y criterios de salida

| Etapa | Acciones y archivos probables | Resultado y condición para avanzar |
|---|---|---|
| 1. Acordar continuidad y autoridad | Precisar retoma en la misma carpeta frente a recepción o migración. Conciliar componentes 04/05/06, plantilla 11, manual y reglas del mantenimiento. Localizar DK-015 y decisiones posteriores sin reescribirlas. | Propuesta de texto y alcance aprobados; ninguna transferencia automática de permisos reservados. Revisar la contradicción de publicación con DK-051. |
| 2. Definir el perfil de ejecución | Revisar `Adaptadores/PERFILES_DE_APLICACION.md`, adaptadores e interfaz de `sesion.py`. Consultar documentación oficial vigente y comprobar los mecanismos disponibles en este cliente. | Aplicación, cliente, modelo y sesión diferenciados; origen y límites visibles; aplicación desconocida tratada sin suposiciones. No fijar todavía un formato nuevo por defecto. |
| 3. Corregir atribución y capacidades | Ajustar `cobertura.py`, `sesion.py`, `entorno.py` y adaptadores. Impedir que Codex use registros de Claude para acreditar su lectura o consumo. | Ningún resultado se atribuye a otra sesión o aplicación. Acceso denegado, ausencia y consulta no realizada tienen efectos distintos. Lectura declarada manualmente cuando no haya soporte fiable. |
| 4. Adaptar comandos y skills | Revisar los doce skills fuente y `instalar.py`; generar variantes en una carpeta temporal y comparar. Examinar las referencias a lectura, cierre, pausa, modelo, tiempo y consumo. | Los comandos usan capacidades del adaptador correspondiente. La instalación conserva los skills ajenos. Solo reinstalar copias reales cuando se apruebe la implementación y pase la prueba temporal. |
| 5. Probar continuidad | Ejecutar pruebas automáticas y recorridos en un proyecto de ensayo. Probar una sesión nueva sobre los mismos archivos, con cambio de aplicación, pausa y cierre interrumpido. | La nueva sesión recupera decisiones y pendientes sin el chat anterior ni expediente de traspaso obligatorio; conserva las restricciones. Declarar por aplicación qué se observó realmente. |
| 6. Entregar y publicar | Conciliar README, manual, arquitectura, perfiles y registros. Correr comprobador y flujo local apropiado. Revisar diferencias y preparar una tanda. | Evidencia localizada, límites y siguiente acción registrados; solicitud y publicación según permisos y cuota vigentes. Volver a la rama principal al cerrar la unidad mediante un procedimiento que preserve todo cambio previo. |

Las etapas se ordenan por dependencia, no por fechas prometidas. Una unidad por sesión permite ajustar el esfuerzo con la evidencia. Usar el modelo más capaz para el diseño y la revisión final; el intermedio para implementar decisiones acotadas y ejecutar verificaciones. No delegar lecturas simples por rutina.

## Prioridad dentro de la implementación

La primera entrega debe impedir resultados falsos de cobertura y consumo. Para operar no hace falta construir de inmediato un contabilizador completo para las tres aplicaciones: si no hay datos fiables, se informa que esa medición no está disponible. No convertir una estimación de tokens en cuota restante de Plus ni garantizar uso durante todo el mes.

Después se incorpora comprobación automática de lectura en Codex solo si sus registros y la identidad de sesión son accesibles y fiables. El soporte de consumo y tiempo se desarrolla por separado con fuentes verificadas. La falta de esas mediciones no impide cerrar documentalmente un trabajo comprobado.

El bloqueo técnico de pausa se declara por aplicación. No prometer equivalencia con el candado de Claude: mientras no exista y se pruebe otro mecanismo, la pausa sigue siendo una restricción del proyecto que el agente debe respetar. Una herramienta opcional o un conector disponible en Codex puede apoyar una tarea, pero no se convierte en requisito del núcleo universal.

## Pruebas mínimas de aceptación

| Escenario | Resultado exigido |
|---|---|
| Codex abre una carpeta con registros previos de Claude | La cobertura y el consumo no acreditan esta sesión con aquellos registros |
| Dos sesiones de una aplicación en la misma carpeta | No se toma simplemente la más reciente como prueba de la sesión actual |
| No se puede identificar la sesión o leer el registro | Se declara el límite; no se emite una certificación de lectura completa |
| Cambia el modelo dentro de la conversación | La identificación vigente no queda subordinada a un aviso antiguo de inicio |
| Una herramienta existe, pero el aislamiento impide consultarla | Se informa falta de acceso comprobable, sin concluir que deba instalarse o iniciar sesión |
| Se retoma el mismo proyecto desde otra aplicación | Se leen las fuentes comunes y continúa el alcance autorizado sin duplicar memoria |
| El proyecto está pausado o tiene alcance parcial | El cambio de aplicación conserva esa restricción y no la reactiva |
| La sesión anterior terminó durante un cierre | Se conservan el corte válido y los cambios parciales; no se repiten escrituras por suposición |
| Se regeneran skills para las tres aplicaciones | Se conserva el procedimiento común y cada variante elimina dependencias incompatibles |
| Hay originales y cambios previos sin confirmar | No se incorporan con un agregado indiscriminado ni se alteran para facilitar las pruebas |

Las pruebas con datos sintéticos protegen la lógica; las observaciones interactivas verifican el cliente real. No declarar OpenCode probado por generar su variante: si no se dispone de una sesión para recorrerlo, registrar ese límite y mantener las comprobaciones existentes.

## Comando de conversación según el cliente de Codex

RK-185 / C-68, observado el 2026-11-13: el responsable humano envió `/new` y permaneció en esta conversación. La IA había generalizado instrucciones de la aplicación de escritorio a la extensión de VS Code. Es un fallo de orientación; no demuestra que el comando falle en todos los clientes de Codex.

Comprobado en los manifiestos de las extensiones instaladas 26.1106.51428 y 26.1111.21308: existe `chatgpt.newChat`, con el título «New Chat in ChatGPT Sidebar». La vía indicada para VS Code es Ctrl+Shift+P → «Codex: New Chat in ChatGPT Sidebar». Ctrl+N está condicionado al contexto `chatgpt.supportsNewChatKeyShortcut`; fuera de él puede abrir un archivo del editor. El manifiesto acredita la definición del comando, no su ejecución: falta que el responsable humano confirme que abrió el chat nuevo.

Fuente oficial consultada: [comandos de la extensión](https://learn.chatgpt.com/docs/ide/commands). La [referencia de la aplicación de escritorio](https://learn.chatgpt.com/docs/reference/slash-commands) describe `/new` con disponibilidad condicionada. No transferir esa instrucción a la extensión ni a la terminal sin comprobar el cliente y la versión.

Incluir en etapas 2, 4 y 5: identificar el cliente antes de recomendar una acción; mostrar el nombre, ruta de menú o atajo que corresponda. Si no se conoce el cliente, preguntar lo mínimo en vez de afirmar que `/new` o `/clear` son universales. Distinguir conversación nueva, compactación del contexto y borrado de historial; cerrar con el kit no realiza ninguna de esas acciones de interfaz. El caso observado exige priorizar la corrección del skill de cierre y la memoria, y después conciliar manual, perfiles y niveles de modelo. Probar que la acción abrió una conversación distinta sin heredar el chat anterior; conservar las fuentes comunes del proyecto.

## Organización del trabajo y decisiones pendientes

El avance de transcripción, RK-183, ya tiene cambios preparados. Antes de implementar esta adaptación hay que acordar cómo aislar ambas unidades. Las opciones son finalizar e integrar aquella con autorización, o preparar una copia de trabajo separada a partir del estado que corresponda. No cambiar de rama, guardar cambios en un stash ni incluirlos en un commit por comodidad sin examinar su procedencia. Este plan no altera ese avance.

el responsable humano autorizó continuar la primera tanda y eligió la conducción por cualquier agente que ejecute el kit, con los mismos límites (DK-058). La implementación local se prepara en una copia de trabajo separada; los cambios previos de transcripción no se incorporan. La publicación, las cuentas, el gasto, terceros y las excepciones para proyectos usuarios se rigen por sus decisiones vigentes; este plan no las amplía.

Recomendación: aprobar una primera tanda formada por las etapas 1 a 4, con las pruebas pertinentes de la etapa 5. El primer criterio observable será que una retoma en Codex nunca declare lectura o consumo de esta sesión a partir de un registro de Claude. Después, realizar el ciclo interactivo de cierre y nueva retoma antes de publicar la tanda.

## Cobertura editorial y estado del plan

Primera tanda autorizada y preparada localmente; falta la aceptación interactiva por cliente y la publicación. Revisión editorial y enlaces relativos se comprueban al entregar esta versión. La comprensión por una persona ajena y la aceptación interactiva siguen pendientes. No se cambió la versión publicada del kit.
