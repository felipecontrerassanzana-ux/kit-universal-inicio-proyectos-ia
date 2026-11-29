# Casos reales de traspaso y uso de los comandos — C-73 y siguientes

Tramo del registro [Casos reales de traspaso y uso de los comandos](../CASOS_DE_TRASPASO.md). La entrada más reciente va primero. El texto de las entradas está sin cambios.

## C-81 · Cobertura Codex con identidad y resultados verificables

2026-11-29. Mantenimiento en Codex VS Code, hilo actual identificado por entorno y session_meta. Retoma original con SIN_REGISTRO y lectura manual; después de la propuesta y aprobación DK-097 se implementa MK-320. Tres registros VS Code inspeccionados sin copiar conversaciones. El lector real identifica el registro, acredita AGENTS y guías leídas con envoltorio literal y resultado completo, y devuelve INCOMPLETA con faltantes correctos por las lecturas anteriores no verificables. Lecturas en PowerShell 7 y 5.1 observadas; las salidas agregadas truncadas y .output proyectado no se certifican. COMPLETA y rechazos de casos inseguros comprobados con fixtures sintéticos; no se acredita una retoma real entera ni otros clientes. No se encontraron los dos registros CLI consultados del banco en la carpeta de sesiones. Doce comandos Codex reinstalados; sin publicación, etiqueta, Actions ni cambios en proyectos usuarios.

Ampliación 2026-11-29, MK-321: la comprobación final detectó que python -I consumo_sesion.py perdía el módulo compartido y devolvía SIN_DATOS. Corregida la ruta de importación, una regresión del proceso aislado pasa y la consulta real de este hilo devuelve DATOS. Se conserva el resultado anterior de cobertura, que no es una prueba del medidor.

## C-80 · Retoma manual y continuidad del paquete posterior a 3.27.1

2026-11-29. Codex en VS Code, identificado por originator/source del registro actual. kit-retomar leyó los documentos obligatorios y declaró lectura manual al obtener SIN_REGISTRO; no se acreditó cobertura automática. La consulta remota confirmó la referencia de main tras fallar fetch en aislamiento; no hubo pruebas del proyecto durante la retoma. Se aclaró que bloques 2/3 están aplicados en MK-315/317 y publicados en 3.27.1, con lectura editorial externa aún pendiente; el bloque 6 estaba incluido en MK-308 (tanda 2C del plan original). La frase inicial de que todas las tandas estaban terminadas era demasiado amplia: implementación y publicación no equivalen a aceptación externa.

Después se leyeron completos cinco aportes del paquete posterior a 3.27.1 y se contrastaron hallazgos centrales con el código. Revisión estática, sin ejecutar su código. El responsable aceptó dos etapas y resguardos, pospuso cambios y ordenó el cierre con registro íntegro: DK-096, MK-319, RK-88/192/193 y plan enlazado en el roadmap. El siguiente encargo es inspección real de eventos y propuesta de Etapa 1, no una migración aprobada. El cierre registra acuerdos; no edita originales de Aportes Kit ni acredita implementación, pruebas del motor o publicación nueva. Resultado final de cierre y respaldo se consulta en la evidencia del comando y Git.

## C-79 · Lectura de Markdown y comprobación automática del registro confundidas

2026-11-28. La retoma Codex ejecutó retomar y cobertura con aplicación explícita y declaró las lecturas manuales de los documentos obligatorios al obtener SIN_REGISTRO. Felipe preguntó por «lector compatible», por qué la obligación de leer Markdown parecía no poder cumplirse y si había un error de código. Las explicaciones iniciales no separaron con suficiente claridad la lectura de archivos del programa que interpreta el registro de la conversación.

La inspección de sesion.py confirma que registro_actual solo admite Claude Code; cobertura devuelve SIN_REGISTRO deliberadamente para Codex. No hubo un fallo de acceso a Markdown ni una cobertura automática válida. Felipe ordenó priorizar su implementación después de las tandas actuales: DK-092, RK-88 y MK-316. MK-317 explica directamente ambas capacidades en README y manual. La claridad del texto se revisó editorialmente; no acredita comprensión con otra persona ni la implementación pendiente de cobertura Codex.

## C-78 · Retoma sin conciliar el orden del plan de aportes

2026-11-28. En kit-retomar, Codex leyó AGENTS, memoria y roadmap completos y el Resumen de casos; cobertura SIN_REGISTRO, declarada manual. Recuperó «bloques 2/3 por elegir» de la memoria sin contrastarlo con la secuencia del paquete. Al preguntar Felipe por la siguiente tanda, se abrió el índice maestro y se constató que aquellos bloques formaban la tanda inicial. La respuesta atribuyó de forma demasiado amplia un cambio unilateral de orden: DK-081/082/084/087/088 sí contienen órdenes expresas de las tandas posteriores. El fallo comprobado es no conciliar ese avance con la tanda postergada ni conservar un próximo paso fiel; no se revocan esas decisiones.

Felipe pidió un plan para corregir el seguimiento y reducir lecturas repetidas y después ordenó ejecutarlo (DK-090). MK-314 corrige los prerrequisitos del bloque 2 y los registros vigentes. Tanda completa y aceptación editorial no acreditadas; la división histórica conserva su aprobación específica. No se crean reglas nuevas por este caso: se aplican las obligaciones existentes de retoma y continuidad. Sin registro identificado, no se atribuyen tokens ni gasto a esta tarea.

## C-77 · Gancho personal de consumo: configuración y ejecución directa

2026-11-28. DK-089 autoriza configurar el gancho personal, comprobarlo en el cliente y publicar la MENOR acumulada. Se añadió UserPromptSubmit en la configuración personal de Codex conservando SessionStart y con respaldo local del archivo original; no se modificó la confianza del gancho. El comando configurado se ejecutó con los campos de identidad, carpeta y registro de esta sesión: código 0, stderr vacío, aviso de 228971 tokens observados y cuota de cuenta compartida primary de 85 %, con reinicio a las 12:30 de America/Santiago. No se copió contenido del chat al repositorio. Esta ejecución directa comprueba el comando con datos reales; no es un evento observado del cliente. Se solicitó a Felipe aprobar aviso_consumo.py en la interfaz y enviar un mensaje para observar su disparo. Hasta recibir evidencia propia, aprobación efectiva y observación interactiva siguen pendientes en RK-187. La publicación autorizada es independiente de esa observación.

Actualización 2026-11-28, MK-315: Felipe confirma que ve los avisos del gancho, los porcentajes y lo que queda de las cinco horas y de la semana. Evidencia: declaración humana en esta sesión. Acredita observación interactiva en su cliente; no identifica por sí sola cuál cliente, el umbral de longitud concreto ni una comparación causal de consumo.

## C-76 · Transcripción local de un audio real

2026-11-27. Felipe autorizó la tanda 3, indicó un Opus externo y aprobó instalar el motor y descargar small (DK-084). faster-whisper 1.2.1 y av 18.1.1 quedaron en el entorno dedicado. El ensayo se ejecutó fuera del repositorio: audio de 76,08 s, 9 segmentos, ninguno marcado de baja confianza; código 0. Primera ejecución de 127,75 s (90,3 s de descarga/carga); segunda de 30,27 s con HF_HUB_OFFLINE=1, también con código 0. La huella del original se conservó. Audio, texto, JSON y logs permanecen fuera de Git; no se copia contenido ni nombres propios. La ausencia de marcas no acredita exactitud: falta revisión humana de fidelidad. No se observó el skill en otra conversación ni se acredita aceptación del comando. Registro técnico: MK-309.

Actualización registrada el 2026-11-28, DK-086: Felipe confirma «esta bien la transcripcion». Aceptada la fidelidad del audio de este ensayo; no se extiende a otras grabaciones ni acredita observación del skill. Integración y reinstalación de doce comandos realizadas y comprobadas en el cierre anterior; no se repiten.

## C-75 · Web Tecno · criterio heredado conservado sin contraste en la adopción

El mantenimiento leyó el chat identificado por su carpeta y metadatos: Codex en VS Code, hilo `01a20fc7-ba63-7d82-9973-f7c8fd2bf8bb`, registro local del 2026-11-24. Tramo de propuesta, aceptación y adopción: 23:00–23:10 UTC; consulta y rectificación: 23:11–23:13 UTC. Se contrastó con la memoria y la entrada de adopción WEB-D-050 de su historia, y con la orden original del 2026-11-11 conservada en Claude, hilo `ff502e64-d135-4c60-a3fa-8d15e7175083`.

La propuesta mostraba una contradicción de mensajes mixtos, pero no la diferencia de criterio de memoria. Tras la aceptación, el registro de adopción acreditaba «memoria bajo 4 KiB». Felipe preguntó por el aumento del kit. La respuesta primero trató el recorte anterior como límite propio; después reconoció que la orden de recortar una entrega no prueba una regla permanente y que faltó exponer la adecuación. El componente 04 propone unos 10 KB como máximo, no como tamaño ideal que deba llenarse. La memoria pequeña no incumple por tamaño; el contraste y su explicación fueron insuficientes.

La redacción anterior de kit-adoptar decía que las reglas del kit se suman y no reemplazan las propias. Ya exigía mostrar contradicciones y el núcleo exige contraste con evidencia: hubo un fallo de ejecución, favorecido por una instrucción de conservación demasiado general. No se atribuye causalidad al modelo ni se invalida toda la evidencia de la adopción.

Felipe llevará el ajuste de memoria a la sesión del proyecto y autoriza corregir aquí el comando (DK-079). MK-305 distingue origen, alcance y vigencia y exige exponer adecuaciones aun si el tamaño cumple ambos límites. Solo se leyeron los originales. Falta confirmar la corrección de Web Tecno en su sesión y observar una adopción con el comando corregido; seguimiento RK-190. No se acredita aceptación completa de Codex ni de otros clientes.

## C-74 · Kit Universal · recomendación con sintaxis de otro agente

2026-11-20. Al terminar la aceptación CLI, Codex recomendó `/kit-retomar`. Felipe preguntó por qué no se usaba la sintaxis de Codex y por la identificación del harness/interfaz. El manual ya distingue `$kit-retomar` o `/skills` para Codex CLI/VS Code y `@kit-retomar` para OpenCode. La sesión confirmó sus metadatos exactos `originator: codex_vscode`, `source: vscode`; Felipe confirmó VS Code. La respuesta confundió identificación técnica e interfaz y propuso después un procedimiento que Felipe consideró excesivo.

DK-077 autoriza solo adaptar las recomendaciones al agente actual y precisar cliente cuando cambie la acción. MK-300 añade esa indicación al preámbulo del instalador existente: Claude conserva la barra; la copia compartida por Codex/OpenCode explica ambas sintaxis. No añade una regla del núcleo, detector ni procedimiento de arranque. Referencias: manual, sección de aplicaciones, y [documentación oficial de skills](https://learn.chatgpt.com/docs/build-skills), consultada en esta sesión: CLI/IDE usa $ o /skills, ChatGPT usa @; no generalizar una interfaz a otra.

Comprobación: nueve pruebas existentes pertinentes de generación/instalación pasan; el primer intento aislado falló por permisos en temporales, no por una aserción, y se repitió el mismo alcance con acceso aprobado. Ruff del archivo sin problemas; comprobación de contenido y enlaces. Selección explícita conserva nueve pruebas aunque la base del reintento se amplíe; no deja marca global ni acredita suites ajenas. Revisión de instrucciones generadas e instalación personal; no se declara cumplimiento conductual futuro. La actualización es PARCHE acumulada en Sin publicar, sin nueva etiqueta autorizada.

## C-73 · Kit Universal · pruebas remotas disparadas pese al acuerdo de pruebas locales

2026-11-14. Felipe informó notificaciones y pidió verificar antes de seguir con versiones y aceptación. La auditoría de Actions encontró seis ejecuciones fallidas de pull_request entre el 13 y el 14 de noviembre. Se inspeccionaron los trabajos de las tres últimas: 43587999409 (14, 08:01 Chile), 43505230156 (13, 17:50) y 43504855345 (13, 17:47). En las tres, Alcance no ejecutó pasos y las pruebas quedaron omitidas. La última anotación informa bloqueo por pagos/límite; consistente con cuota agotada registrada, sin medir facturación ni afirmar minutos consumidos. La última ejecución precede a esta conversación; las consultas de esta sesión no la iniciaron.

Causa comprobada: comprobar.yml escuchaba opened, synchronize, reopened y ready_for_review; el filtro de borrador solo omitía trabajos hasta marcar lista la solicitud. Integrar con evidencia local no impedía ese disparo. Las reglas vigentes aún exigían confirmación remota y no materializaban la intención de probar solo localmente. No se atribuye a un fallo de las pruebas del kit.

Felipe ordenó corregir y confirmó que sí se deben subir los archivos modificados. DK-069 separa Git de Actions: pruebas en local y subidas/integración con evidencia local. Se desactivó el flujo remoto y se retiraron los eventos automáticos del YAML conservado. Implementación y validación de la corrección en MK-282. No se modifican notificaciones ni se borran ejecuciones históricas.
