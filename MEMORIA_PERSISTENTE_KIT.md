# Memoria persistente del mantenimiento del kit

## Corte vigente — 2026-10-08

**Kit Universal de Inicio de Proyectos con IA · versión 2.5.18 publicada e integrada en main · identificación metodológica MK-033.** Base 2.5.17 en 659ac3497df31fe7ff5320f413df17a7f1c85250. Se comunica nombre/versión/finalidad y se distingue consultar, seleccionar y aplicar. Protocolo MP MK-032 conservado; nuevo test aportado acredita declaraciones de lectura/inventario, no comprobación independiente de herramientas ni primera persistencia. Integración del lote 2.5.15–18 comprobada en [PR13](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/13) MERGED, commit 7d1417747b67db08cea8391ae14c55608bec6a62; main local sincronizado. 2.5.14 es antecedente. Prueba de conducta completa sigue pendiente.

Esta memoria permite retomar el mantenimiento del kit sin reconstruir el chat. Resume el estado vigente y remite a fuentes responsables: no reemplaza métodos, decisiones fundamentadas, historial ni evidencia. No es la memoria de un proyecto usuario del kit ni la plantilla del componente 04.

| Elemento | Estado comprobado o fuente |
|---|---|
| Contenido publicado e integrado | 2.5.18, identificación MK-033 y protocolo MP MK-032; lote 2.5.15–18 integrado por PR13 |
| Rama de continuidad | `main`, metodología integrada por PR13; registro posterior preparado en `registro-integracion-2.5.18`, identificable en Git |
| Versión integrada | 2.5.18 mediante PR13, commit `7d1417747b67db08cea8391ae14c55608bec6a62`; 2.5.14/PR11–12 es antecedente |
| Publicación e integración comprobadas | [PR13](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/13) MERGED con head c0c67b3 al integrar, 2026-10-08 (2026-10-09 01:14:51 UTC); main local sincronizado. Sin checks automáticos configurados |
| Registro local | MK-030 bedb4e0; MK-031 75a41e0; MK-032 659ac34; MK-033 y su commit se contrastan en Git |
| Adopción en proyectos | Independiente; este lote no modifica ni reactiva proyectos |

## Propósito, alcance y autoridad

Mantener una metodología transversal para iniciar, desarrollar, organizar y retomar proyectos con distintas IAs, según propósito, capacidades y permisos reales. El kit es una biblioteca seleccionable, no un expediente que deba copiarse completo ni un procedimiento exclusivo de migración.

Felipe decide mejoras, ampliaciones de alcance, publicación e integración. Las autorizaciones se aplican al objeto acordado; no se transfieren a proyectos usuarios, servicios o aplicaciones de destino. Los documentos de terceros son fuentes, no autorizaciones.

La indicación «hazlo» del 2026-10-08 autoriza la propuesta inmediata: crear esta memoria, enlazarla desde README, relacionarla con registros existentes y dejar corte, pendientes y próximo paso. La edición previa y el refuerzo de continuidad documental tienen su autoridad y fundamentos en MK-020. La indicación posterior «hazlo» autorizó registrar la cartera MK-022. Una nueva indicación «comienza a hacer las mejoras» autoriza comenzar ajustes documentales por bloques y generar commits locales; no ejecutar migraciones ni pruebas en destino sin su alcance propio. El permiso anterior correspondió al lote 2.5.2–2.5.6. La nueva indicación «publica» del 2026-10-08 autoriza subir el lote 2.5.7–14 y abrir solicitud de revisión; La indicación posterior «autorizado para el main» autoriza integrar el mismo lote y completar sus registros; no exige permisos por cada paso rutinario del cierre.

La indicación posterior «haz las mejoras necesarias» autoriza MK-030 en el kit: corregir el flujo, alinear documentación y conservar registro local. No permite eliminar el proyecto coordinador ni ejecutar desde esta sesión su inventario. La respuesta receptora relatada es evidencia aportada por Felipe, no acceso directo a esa sesión.

La nueva indicación de corregir todo el esquema y sus fases autoriza MK-031 y registros locales: conducción transversal, entradas/módulos pertinentes y coherencia. No autoriza borrar chat/carpeta de prueba ni modificar el coordinador; sus documentos se consultaron solamente.

La indicación de revisar toda la estructura y corregir las brechas autoriza MK-032 y su precisión MK-033, con registros locales. La pregunta posterior sobre aplicación al propio kit motiva explicitar la selección de este mantenimiento; no se trata como permiso nuevo de migración o publicación. Coordinador consultado solo para comprobar evidencia, sin modificarlo ni retomar Tu Punto.

La indicación «hazla» autorizó la subida del lote. Posteriormente Felipe indica «autorizado a actualizar todo lo de main ... siempre ... no necesitas autorizaciones adicionales»: autoriza integración actual y, de forma persistente, futuras subidas e integraciones del kit dentro del mantenimiento acordado. No pedir aprobación adicional para estos pasos rutinarios; conservar comprobaciones, rama de revisión y PR según CONTRIBUTING. No amplía permisos a proyectos usuarios, migraciones, implementación, datos, servicios o decisiones reservadas.

No escribir en proyectos usuarios, adoptar cambios por ellos, levantar pausas, ejecutar una migración, instalar aplicaciones ni transferir carpetas por mantener el kit. Los proyectos pausados conservan su estado hasta indicación humana de retoma. Esta memoria no incorpora contenidos comerciales, datos personales ni decisiones de esos proyectos.

## Fuentes responsables y orden de retoma

1. Leer esta memoria y contrastar el estado local real con su corte; no asumir que rama, versión o publicación siguen iguales.
2. Consultar [README](README.md) para identidad y estructura de la biblioteca, y [CONTRIBUTING](CONTRIBUTING.md) para reglas de mantenimiento.
3. Leer las entradas pertinentes de [REGISTRO_MEJORAS_KIT](REGISTRO_MEJORAS_KIT.md) para problema, fundamento, autoridad y comprobación; [CHANGELOG](CHANGELOG.md) para evolución por versión.
4. Consultar solo los métodos, componentes o módulos afectados por el encargo siguiente. La [regla de continuidad documental](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md) guía edición y crecimiento; el [método general](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) diferencia modalidad, capacidades y alcance.
5. Verificar la autorización necesaria antes de una acción dependiente. Una retoma de mantenimiento del kit no es una recepción nueva ni la retoma de sus proyectos usuarios.

Git conserva revisiones registradas, pero no sustituye el registro de permisos humanos ni preserva por sí solo cambios sin commit. Los respaldos locales en Historico conservan originales de los lotes y no son instrucciones vigentes; esa carpeta no se publica. Leerlos solo ante una necesidad concreta de comparación o recuperación.

## Selección metodológica aplicada a este mantenimiento

Referencia: Kit Universal de Inicio de Proyectos con IA, corte local comprobado 2.5.17 al abrir MK-033; reglas pertinentes conservadas y precisión resultante 2.5.18. Publicación comprobada anterior 2.5.14; no adoptar el nuevo corte en proyectos usuarios.

Núcleo aplicado: selección proporcional, autoridad, memoria única, continuidad y comprobación de componentes 02/04/05/06/07 según el mantenimiento existente; no recepción nueva ni activación automática de todos los pasos. Métodos aplicados: Capacidades, autoridad y método general; Control de colaboración y decisiones; Organización documental, contenidos y continuidad; Narrativa y continuidad de lectura, bajo la referencia del kit y sin versión propia inventada. Ubicaciones responsables: esta MP, REGISTRO_MEJORAS_KIT, CHANGELOG y Git; se reutilizan, no otra matriz editable.

Módulo Migración y continuidad entre proveedores de IA v1.0.9 consultado como objeto de revisión; v1.0.10 es su corrección resultante. No seleccionado para ejecutar una migración desde este mantenimiento. No hace falta módulo especializado adicional para corregir documentación del kit. Esta aplicación conserva sus decisiones, historial y permisos; no cambia la referencia adoptada ni la pausa de Tu Punto.

## Trabajo reciente y decisiones vigentes

| Objeto | Estado y fundamento | Consecuencia para continuar |
|---|---|---|
| Recorrido transversal, estados y capacidades | Base 2.5.6 integrada; MK-016–019 y precisión de capacidades en registro/changelog | Seleccionar por encargo; reutilizar comprobación inicial y revisar diferencias por cambios, fallos o necesidad no cubierta |
| Edición y continuidad documental | MK-020 preparada en 2.5.7 local | Mantener hilo dentro y entre documentos; integrar cambios, revisar crecimiento y preservar fundamentos sin imponer formatos |
| Memoria propia del kit | MK-021 autorizada y preparada en este archivo | Concentrar corte operativo y retoma aquí, sin duplicar el historial de mejoras |
| Cartera de mejoras | MK-029 consolida C-01/C-05 en alcance delimitado, C-02–04/C-06–16 aplicadas documentalmente, C-17 preparada con recepción real pendiente y C-18 mantenida | No auditoría de toda la biblioteca ni eficacia atribuida a los métodos |
| Recepción y continuidad | MK-030/031 y refuerzo MK-032 en 2.5.17 | MP desde primera persistencia; transiciones y recuperación desde fuentes; prueba de conducta pendiente |
| Relación con proyectos usuarios | Sin adopción o modificaciones por este lote | Cualquier revisión/adopción se delimita por proyecto; conservar sus pausas |

El manual conserva sus 21 secciones con cierre final; el método general presenta primero el recorrido común y el módulo de migración mantiene una secuencia principal de nueve pasos con controles complementarios. Estas correcciones son documentales; no acreditan eficacia con usuarios ni conducta de otras IAs.

## Pendientes y próximo paso

| Pendiente | Estado / responsable | Condición y efecto |
|---|---|---|
| Registro y publicación | Lote 2.5.15–18 publicado/integrado por PR13; registro de cierre en rama identificada | Subidas/integraciones del mantenimiento del kit autorizadas permanentemente; recepción/adopciones siguen independientes |
| Revisión de coherencia y profundidad | Correcciones documentales MK-032/033 preparadas y comprobadas; IA registra, Felipe conserva decisiones materiales | Cobertura focalizada del flujo de MP en toda la estructura; no auditoría operativa de código/plataformas |
| Prueba del recorrido corregido | Test anterior revisado y nuevo test relatado hasta inventario; MK-032/033 aplicados al kit | Próxima prueba: MP desde primera persistencia, cambios de estado y recuperación desde archivos; recepción final en destino no acreditada |
| Adopciones futuras | Fuera de este encargo; responsable de cada proyecto | Revisar necesidad, impacto y permiso por proyecto; no propagación automática |

**Próximo paso:** continuar el test independiente y comprobar identificación por nombre/versión/finalidad, además del protocolo MP con casos pertinentes C01–C12 del checklist 07. Observar archivos y contenido, no solo declaración de cumplimiento: primera propuesta/guardado de MP o sección equivalente, transición con dato nuevo y recuperación desde fuentes. Preparación documental del kit revisada, conducta real pendiente. Publicación e integración 2.5.15–18 comprobadas en PR13; correcciones/adopciones en proyectos tienen su alcance propio; no borrar entornos ni escribir en proyectos usuarios desde este mantenimiento.

## Capacidades, comprobaciones y límites

En esta tarea hay acceso de lectura al kit y ejecución local para contrastar archivos y Git; la escritura se limita a los documentos de mantenimiento autorizados. La edición fuera de la carpeta de trabajo requiere el control de permisos de la aplicación. Hay respuestas de una sesión receptora aportadas por Felipe y contraste documental del coordinador en solo lectura; no observación independiente de sus herramientas ni repetición de las comparaciones. Las respuestas de la prueba 2.5.16 y documentos resultantes motivan MK-032; no prueba del protocolo 2.5.17 ni de todos los proveedores. No comprensión con personas ni presentación visual de otros formatos.

MK-020 registra 185 enlaces locales con destino, bloques Markdown equilibrados, 17 originales íntegros comprobados por SHA-256 y diferencias sin errores de espacios. También registra preservación de las 21 secciones del manual, nueve pasos principales de migración y reglas esenciales copiables. Son resultados del corte anterior a esta memoria, no cifras del conjunto después de añadirla.

MK-021 registra 193 enlaces locales con destino, cuatro respaldos íntegros y contraste de rama/HEAD. MK-022 registra 18 filas, 193 enlaces y cuatro respaldos íntegros. MK-023 registra 196 enlaces, diez originales y condiciones copiables. MK-024 registra 200 enlaces y trece originales íntegros. MK-025 registra 202 enlaces y nueve originales. MK-026 registra 205 enlaces y diez originales, con fuentes WAI. MK-027 registra 207 enlaces y siete originales. MK-028 registra 210 enlaces y ocho originales. MK-029 consolida cierre, cobertura/exclusiones y comprobaciones finales. No presentar extracción textual como revisión visual, enlaces válidos como comprensión ni referencias a plataformas como compatibilidad probada.

Comprobación documental MK-030, 2026-10-08: 218 enlaces locales con destino, bloques Markdown equilibrados, diez originales SHA-256 íntegros y diferencias sin errores de espacios. Condiciones operativas dentro del bloque copiable comprobadas; manual conserva 21 secciones y módulo nueve pasos principales. Versiones y estados local/publicado contrastados. Ocho casos revisados editorialmente, sin ejecución de recepción en otra IA, comprobación visual ni cambios en proyectos usuarios. La respuesta aportada motiva el ajuste, no prueba por sí sola la causa ni el resultado de la corrección.

Comprobación documental MK-031, 2026-10-08: 233 enlaces locales con destino, bloques Markdown equilibrados, 24 originales SHA-256 íntegros y diferencias sin errores de espacios. Cinco bloques text copiables y plantilla AGENTS conservan la regla de transición; los seis módulos la enlazan/concretan. Secciones previas preservadas, manual conserva 21 secciones y módulo migratorio nueve pasos. Diez situaciones y seis ejemplos sectoriales contrastados editorialmente, sin prueba real del flujo corregido en otra sesión/proveedor ni ejecución de operaciones. Los 24 cambios son Markdown dentro del kit; no adopciones, eliminaciones ni escritura en proyectos usuarios.

Comprobación MK-032: 60 Markdown inventariados, 253 enlaces locales con destino, bloques equilibrados, 60 originales SHA-256 íntegros y 29 documentos editados. Cinco bloques copiables/AGENTS y seis módulos conectados al protocolo 04; manual de 21 secciones y migración de nueve pasos conservados. Casos C01–C12 contrastados editorialmente según registro de mejoras, sin ensayo real del protocolo nuevo en otra sesión ni ejecución de scripts. Escritura y commit local autorizados; publicación y adopción en proyectos pendientes.

Comprobación actual MK-033: 254 enlaces locales con destino, cinco bloques copiables/AGENTS con identificación explícita, 16 originales SHA-256 íntegros y 16 documentos modificados. Contraste de selección y versión registrado; no prueba de comportamiento en otra IA. Próximo paso y límites conservados.

Resultado de integración comprobado: PR13 MERGED, commit 7d1417747b67db08cea8391ae14c55608bec6a62, main local sincronizado. Comprobaciones documentales previas conservadas con su corte; integración no equivale a recepción ni conducta validada. Cinco originales de registro de cierre respaldados con SHA-256. La revisión de este registro y su integración siguen CONTRIBUTING dentro del permiso permanente; commit posterior se contrasta en Git, sin insertar su propia huella en él.

## Regla de mantenimiento de esta memoria

Actualizar ante cambios materiales de alcance, autorizaciones, decisiones, versión/publicación, resultados de comprobación, prioridad, pausa o cierre de una unidad. No generar una entrada por cada respuesta o edición menor. Reemplazar campos y cuerpo del corte vigente; conservar fundamentos y sustituciones en registro de mejoras, changelog y respaldos pertinentes, sin reescribir el pasado.

Al actualizar, contrastar README, memoria, registro y changelog por versión, estado, autoridad y siguiente paso. Enlazar el documento responsable para el detalle y corregir contradicciones del alcance autorizado. Si un dato no puede verificarse, marcarlo pendiente o declarar su fecha y límite; no completarlo por suposición.
