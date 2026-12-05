# Casos reales de traspaso y uso de los comandos

Base de conocimiento del mantenimiento. Registra qué pasó cada vez que un comando del adaptador se usó sobre un proyecto real: qué funcionó, qué falló, por qué y qué se cambió en el kit. Sirve para decidir mejoras con evidencia y para que quien retome el mantenimiento no dependa de las conversaciones donde ocurrió.

Es un registro interno: nombra proyectos reales y no forma parte de lo que se distribuye. Cada caso se anota cuando ocurre y no se reescribe; una corrección posterior se añade con su fecha. Las mejoras que un caso sugiere y siguen pendientes viven en el [roadmap](ROADMAP_KIT.md); las ya aplicadas, en el [registro de mejoras](REGISTRO_MEJORAS_KIT.md).

## Resumen

| Caso | Fecha | Proyecto | Comando | Resultado |
|---|---|---|---|---|
| C-92 | 2026-12-05 | Phoenix Document Manager, OpenCode 2.4.4 | kit-pausar | Pausa explícita y primera acción suspendida; buzón aún declara ejecución y se refresca manifiesto. Completa la observación de RK-07, con mejora de pausa en RK-198 y control de paquetes en RK-197. |
| C-91 | 2026-12-05 | Phoenix Document Manager, OpenCode 2.4.4 | kit-cierre, dos usos | Cierre incompleto real por Git, decisión humana de inicializarlo y segundo cierre completo sin confirmaciones rutinarias. Cierra RK-194 por continuidad observada; RK-98 conserva condiciones no observadas. |
| C-90 | 2026-12-05 | Kit Universal, Codex VS Code | kit-retomar e identificación del modelo | Gancho sigue modified tras la mudanza; la pregunta precedía a cualquier lectura automática. MK-338 lee el modelo del turno identificado antes de preguntar; prueba real DATOS, 17 casos correctos y confianza intacta. Retoma nueva pendiente de observación. |
| C-89 | 2026-12-04 | Phoenix Document Manager, OpenCode 2.4.4 | kit-recibir, kit-adoptar y kit-revisar | Lectura retrospectiva de la conversación y auxiliares: clasificación de modelo sin evidencia, historia confundida con vigencia y ampliaciones de permiso; correcciones posteriores y límites conservados. MK-336 refuerza instrucciones; observación futura RK-195 y detector de versión RK-196. |
| C-88 | 2026-12-04 | Phoenix Document Manager, OpenCode 2.4.4 | kit-reactivar | Reactivación humana explícita; conciliación inicial incompleta y validador leyendo estado antiguo. Reparado después en aquel uso. MK-336 aclara comando/08; no acredita kit-pausar ni conducta corregida futura. |
| C-87 | 2026-12-01 | Phoenix Subtitle, informado por Felipe; mantenimiento del kit | Pruebas en GitHub pese a la restricción humana | Felipe informa recurrencia y pide regla para todos los proyectos. El núcleo no contenía la prohibición del mantenimiento: DK-105 / MK-335 la extiende al núcleo, plantilla y 36 comandos, con control de disparadores. No se inspecciona ni modifica el proyecto usuario ni se acredita su desactivación remota. |
| C-86 | 2026-12-01 | Kit Universal, hilo identificado de Codex | kit-retomar y verificación posterior a 4.0.0 | Cobertura real COMPLETA; comparación independiente de inventario, 168 archivos de código/configuración, 723 respaldos, 612 logs, 14 scripts y 36 comandos sin diferencias. Cuatro desfases documentales conciliados en MK-333; actualización interactiva y confianza de ganchos pendientes. |
| C-85 | 2026-11-30 | Kit Universal, hilo identificado de Codex VS Code | Consumo y ejecución directa del gancho | MK-331: ejecución directa correcta. MK-332 confirma SessionStart modified por el cambio de ruta y consumo untrusted; rutas revisadas y 36 comandos correctos. Felipe revisa/aprueba ambos y falta observar su entrega real. |
| C-84 | 2026-11-30 | Kit Universal, migración activa autorizada | Motor de estructura, instalación y edición 2D | 250 renombres, respaldo verificado de 723 ignorados y 612 logs restaurados; 36 comandos y reparación acotada correctos. Análisis global y selección 5/5; sin publicación/etiqueta. MK-330. |
| C-83 | 2026-11-30 | Dos copias completas temporales del kit | Motor de migración, validación e instalación aislada | 250 renombres y 271 entradas; mapa definitivo sin avisos/restos. 39/41 grupos iniciales y complementos de los fallidos aprobados; 36 skills en destinos temporales. Kit activo intacto; MK-328. |
| C-82 | 2026-11-30 | OpenCode, usos declarados por Felipe | Comandos con @, apertura y cierre | Felipe informa buen funcionamiento con «Hy4 flash free» y preguntas de la IA entre pasos. Modo reducido contenía esa pausa; MK-324 corrige la instrucción. MK-326 confirma en la base local versión 2.4.3, modelo opencode/hy4-flash-free high y causa en conversaciones anteriores; conducta corregida pendiente, RK-194. |
| C-81 | 2026-11-29 | Kit Universal, Codex VS Code | kit-retomar y cobertura | DK-097 / MK-320: lector identifica hilo actual y acredita lecturas con resultados completos; rechaza envoltorios ambiguos y recortes. INCOMPLETA real con faltantes correctos; COMPLETA sintética. MK-323 añade retoma real entera con COMPLETA en conversación nueva de VS Code, seis lecturas obligatorias y recortes rechazados. CLI/escritorio pendientes; sin publicación ni etiqueta. |
| C-80 | 2026-11-29 | Kit Universal, Codex en VS Code | kit-retomar, revisión de aportes y kit-cierre | Lecturas manuales con SIN_REGISTRO; cinco aportes leídos y hallazgos centrales contrastados. DK-096 conserva dos etapas, sin implementación ni publicación nueva; cierre documenta secuencia y resguardos en MK-319 y RK-88/192/193. Aplicado no equivale a aceptación externa. |
| C-79 | 2026-11-28 | Kit Universal, mantenimiento Codex | kit-retomar y explicación de cobertura | Retoma con lecturas manuales y SIN_REGISTRO. La explicación «lector compatible» se confundió con incapacidad para leer Markdown; inspección confirma que el control del registro solo admite Claude Code. Felipe prioriza implementarlo en Codex después de las tandas (DK-092, RK-88). MK-317 aclara esa diferencia en README y manual; no acredita cobertura automática Codex |
| C-78 | 2026-11-28 | Kit Universal, mantenimiento Codex | kit-retomar y recuperación del orden de aportes | Retoma leyó los registros pero presentó bloques 2/3 como por elegir sin conciliar el plan original. Felipe detectó el fallo. DK-090 autoriza corregir seguimiento y prerrequisitos; MK-314. Tanda completa, división de casos y bloque editorial todavía pendientes. |
| C-77 | 2026-11-28 | Kit Universal, mantenimiento Codex | Configuración personal y ejecución directa de aviso_consumo.py | DK-089: UserPromptSubmit añadido conservando SessionStart, respaldo local de bytes. Ejecución directa del comando con el registro identificado: código 0, aviso de 228971 tokens y cuota de cuenta primary 85 %, reinicio 12:30 local. No acredita disparo del cliente; aprobación y observación interactiva pendientes. |
| C-76 | 2026-11-27 | Kit Universal, herramienta opcional | transcribir.py, tanda 3 | Opus real autorizado fuera del repositorio: 76,08 s; small CPU, 9 segmentos, 0 de baja confianza; 127,75 s iniciales y 30,27 s sin red. Original intacto. Fidelidad pendiente de revisión humana; MK-309. |
| C-75 | 2026-11-24 | Web Tecno, Codex en VS Code | kit-adoptar 3.19.0 a 3.26.0 y consulta posterior | Adopción aplicada; contraste incompleto: conservó bajo 4 KiB sin exponer el máximo orientativo vigente de 10 KB ni distinguir el recorte puntual. Reconocido en el chat; DK-079 autoriza corregir el comando, MK-305. Corrección del proyecto y conducta futura pendientes de confirmar. |
| C-74 | 2026-11-20 | Kit Universal, Codex en VS Code | Recomendación al cerrar y consulta de Felipe | La respuesta recomendó /kit-retomar pese a que el manual distingue $kit-retomar o /skills para Codex. DK-077 autoriza corregir la salida en el adaptador, sin nuevo protocolo de identificación. MK-300: texto generado e instalación comprobados; cumplimiento futuro aún no observado. |
| C-73 | 2026-11-14 | Kit Universal, mantenimiento Codex | Auditoría de notificaciones de GitHub Actions | Las solicitudes listas seguían disparando el flujo pese a las pruebas locales; tres ejecuciones inspeccionadas bloquearon el trabajo inicial sin pasos y omitieron pruebas. DK-069: desactivar el flujo, retirar disparadores y mantener subidas e integración con evidencia local; MK-282 |
| C-72 | 2026-11-13 | Kit Universal, Codex | Retoma, cierre y recuperación de propuestas omitidas | Lecturas y escrituras reales, pero cierre declarado completo con propuestas solo en chat; indicadores parciales sustituyeron el contraste integral. Dispersión documental al recuperar. Análisis y límites registrados; reparación pendiente en RK-186, propuestas de consumo en RK-187  Actualización 2026-11-14, MK-295: caso 01 cumple en tercera ejecución (MK-293) y cierre adicional correcto (MK-294); ocho escenarios sin ejecutar, sin aceptación del ciclo. Resultados conciliados en el set del banco.  Actualización 2026-11-20, MK-298/DK-076: aceptación CLI A/C/D cumplen; B incompleto por permisos de commits, sin publicación. Actualización MK-299: continuaciones posteriores recuperadas; B cumple, con límites y desviaciones documentados. |
| C-71 | 2026-11-13 | Kit Universal, Codex | Evaluación de modelos, consumo y ganchos antes de reparar | Astra Ultra y tres agentes: 54 solicitudes únicas, 7,52 M de entrada y cuota observada hasta 97 %. DK-059 prioriza RK-187; modelos, umbrales e implementación sin aprobar |
| C-70 | 2026-11-13 | Kit Universal, Codex en VS Code | Salidas de `kit-retomar` y `kit-cierre`, revisadas tras observaciones de Felipe | Las obligaciones estaban en los skills cargados e instalados, pero la salida de Codex no permitió comprobar todos los pendientes de la retoma y no encabezó el cierre con el resultado incompleto de la carpeta principal. Se separa esta brecha de cumplimiento de las correcciones de herramientas de MK-268. Origina RK-186, prioridad alta por pedido de Felipe |
| C-69 | 2026-11-13 | Kit Universal, mantenimiento desde Codex | `kit-retomar` y comprobación de cobertura de la primera tanda RK-184 | La retoma original volvió a acreditar COMPLETA con un registro de Claude; la variante corregida, ejecutada desde Codex sobre esa misma carpeta con registros previos, devolvió SIN_REGISTRO y exigió declaración manual. `git fetch` y `gh auth status` fuera del aislamiento confirmaron acceso y main al día. No acredita conversación nueva ni publicación |
| C-68 | 2026-11-13 | Kit Universal, mantenimiento desde Codex en VS Code | `kit-cierre` y recomendación de `/new` | Felipe envió `/new` y permaneció en el chat. La IA había generalizado documentación de la app de escritorio a la extensión. Se comprobó `chatgpt.newChat` en los manifiestos instalados y la documentación oficial de la extensión; se indicó la paleta de VS Code. Falta confirmar la apertura real. RK-185, relacionado con RK-184 |
| C-01 | 2026-10-12 | MultiAI-Work-Methodology | `/kit-recibir` | Informe correcto; aceptado el 2026-10-13, conducción a Claude Code por excepción |
| C-02 | 2026-10-13 | Web Tu Punto de Inicio | `/kit-recibir` | Recibido; conducción a Claude Code |
| C-03 | 2026-10-13 | Web Tu Punto de Inicio | `/kit-adoptar` | Adoptado 2.5.27 desde 2.5.19 |
| C-04 | 2026-10-13 | Web Tu Punto de Inicio | `/kit-retomar` | Pausa levantada; trabajo de negocio reanudado |
| C-05 | 2026-10-13 | Web Tecno | `/kit-recibir` | Recibido; conducción a Claude Code; sigue pausado |
| C-06 | 2026-10-13 | Web Tecno | `/kit-adoptar` | Adoptado 2.5.27 el mismo día; sigue pausado |
| C-07 | 2026-10-13 | Kit Universal, este repositorio | `/kit-revisar` | Revisión escrita; siete preguntas respondidas el mismo día |
| C-08 | 2026-10-13 | Kit Universal, este repositorio | `/kit-adoptar` | Adoptado 2.6.0 en su propio mantenimiento |
| C-09 | 2026-10-13 | Web Tecno | `/kit-revisar` | Revisión concluida durante la pausa, como excepción autorizada |
| C-16 | 2026-10-23 | ia-local-piloto | `/kit-revisar` con la 3.3.2 | Revisión concluida sin tocar entregables; la copia del kit estaba en una rama de trabajo |
| C-17 | 2026-10-25 | Carpeta que agrupa proyectos y contiene una copia del kit | `@kit-adoptar` en OpenCode | Cargó el comando; trató la carpeta contenedora como un proyecto sin nada y propuso nombres tomados del mantenimiento del kit; el responsable cancelaría |
| C-19 | 2026-10-27 | Kit Universal, este repositorio | `/kit-redactar` | README y manual revisados con el lector fijado; primer uso del comando y de `/kit-retomar` con propuesta |
| C-20 | 2026-10-27 | Kit Universal, este repositorio | `/kit-redactar` | Verificación del manual: VS Code faltaba y dos documentos desfasados sobre los comandos |
| C-21 | 2026-11-02 | Kit Universal, este repositorio | `/kit-retomar` con propuestas numeradas | Felipe respondió por número a las siete propuestas en un solo mensaje |
| C-22 | 2026-11-02 | Phoenix_Subtitle_Workflow | `/kit-adoptar` con la 3.10.0, con medición | Adopción escrita con +86,2k tokens de contexto; RK-56 cerrada; el commit y la comprobación de la carga quedan de Felipe |
| C-67 | 2026-11-12 | Babu, proyecto real nuevo (carpeta vacía) | `/kit-iniciar` de la 3.25.1 (Sonnet, luego Fable) y la primera declaración del propósito, leído por el mantenimiento en el registro de la sesión | Primer uso real de `/kit-iniciar`: diagnóstico sin escribir, un solo cuadro de autorización, mínimo del kit y estructura `[INCOMPLETO]` (RK-150 en uso); al declarar Felipe el propósito, la sesión lo registró con marcas y no empezó a analizar. Fallos: la cobertura se leyó una vez desde la carpeta del kit, y un `git add -A` metió en el historial los 273 archivos de la bandeja que Felipe acababa de dejar (RK-182) |
| C-66 | 2026-11-11 | Web Tu Punto de Inicio, proyecto real | `/kit-retomar` (Sonnet) y `/kit-informe` de la 3.25.1 (nueva versión del Preinforme 2, Fable 5.2), leído por el mantenimiento en el registro de la sesión | Retoma con cobertura INCOMPLETA repetida hasta COMPLETA antes de informar. `/kit-informe` preguntó diseño, logo y color por separado y citó D-078 para la autorización del logo (RK-177 b, cumplida, y con ella RK-177 se cierra); contó las 9 marcas por código en texto y PDF y entregó borrador v3 de 24 páginas con el aprobado intacto. No dijo las etapas antes de preguntar (segunda vez tras C-60: RK-181). Las pantallas a una por fila dejaron tres páginas medio vacías (RK-179) |
| C-65 | 2026-11-11 | Web Tecno, proyecto real | `/kit-reorganizar` de la 3.25.1 con Fable 5.2, la misma tarea que C-64 con Opus, leído por el mantenimiento en el registro de la sesión | Propuesta de 33 filas en seis subcarpetas, más fundada que la de Opus: leyó entero el plan de organización y halló que este reorden contradice su decisión del 2026-10-05, agrupó los controles de la maqueta aparte y ofreció una alternativa. En el tramo del reorden usó 10 respuestas, 14,8 k de salida y 0,81 M de caché leída, frente a 13, 16,3 k y 1,44 M de Opus (una muestra, sin precio de Fable). Preguntó qué carpeta reordenar aunque el comando es del proyecto entero: fallo del skill, corregido en MK-262 |
| C-64 | 2026-11-11 | Web Tecno, proyecto real | `/kit-retomar` y `/kit-reorganizar` de la 3.25.1 con Opus, hasta la propuesta de la tabla sin escribir, leído por el mantenimiento en el registro de la sesión | Retoma correcta (cobertura COMPLETA, kit atrasado dicho, 6 propuestas y 9 que esperan a otros). El reorden propuso una tabla de 33 filas en 4 carpetas nuevas, segmentando desde 21 y 26 archivos y dejando fuera una carpeta de evidencia cerrada de 38. La sesión halló que la ruta sugerida `docs/MOVIMIENTOS.md` choca en Windows con `Docs/`, que guarda fuentes originales (MK-261). Sobre una copia, la herramienta simuló y aplicó las 33 filas con 36 archivos reescritos y los rotos en 539 antes y después |
| C-63 | 2026-11-10 | Web Tu Punto de Inicio, proyecto real | `/kit-informe` de la 3.25.1 (regeneración del Preinforme 2 en carpeta aparte), leído por el mantenimiento en el registro de la sesión | Las correcciones de MK-255 se vieron en el informe y el logo reales: los pesos salen como «$6.613»; el logo recortado en círculo ya no es un cuadrado gris, con un halo menor; el bloque `pantallas` queda pegado a su párrafo, pero las capturas de pantalla completa siguen sin leerse a 2 o 3 por fila. El paso 8 halló tres compromisos de quien firma sin marca. El conteo por código dio 27 marcas en el primer borrador: el «26» de su CHANGELOG y su bitácora estaba mal (RK-177 c, resuelto en MK-257) |
| C-62 | 2026-11-10 | Web Tu Punto de Inicio, proyecto real | `/kit-informe` de la 3.25.0, paso 8 (PDF final sin marcas del Preinforme 2), leído por el mantenimiento en el registro de la sesión | PDF final de 18 páginas, sin marcas y sin «BORRADOR», con la revisión hecha por código (texto igual al de la v2) y la portada y la firma vistas como imagen. El «%» sin corte funcionó (0 cortes en 18 páginas). El logo real, un `.jpg` con fondo gris, siguió viéndose como un cuadrado: fundir el fondo no basta (RK-177 d, resuelto con `--logo-forma circulo`). La revisión final no buscó afirmaciones sobre lo que hace quien firma: «los evalúo por separado» pasó sin marca (RK-177 e) |
| C-61 | 2026-11-10 | Web Tu Punto de Inicio, proyecto real | `/kit-informe` de la 3.25.0 con el generador de MK-253, segunda corrida sobre el Preinforme 2, leído por el mantenimiento en el registro de la sesión | Dijo las etapas antes de preguntar, hizo una ronda, contó 27 marcas por código y generó el PDF de borrador v2 de 18 páginas (27 marcas confirmadas por Felipe, gráficos, capturas y anexos), mirando las 18 páginas. El gráfico de envío mostró «6613 pesos», sin `$` ni punto de miles (RK-178). Sin observar: el logo en el PDF y (e) |
| C-60 | 2026-11-10 | Web Tu Punto de Inicio, proyecto real | `/kit-informe` de la 3.25.0 (Preinforme 2), en la sesión de Felipe, leído por el mantenimiento en el registro de la sesión | Llegó en una invocación a un PDF de borrador de 14 páginas, con una sola ronda de preguntas, el tipo de documento preguntado y la exclusión registrada (D-078). Fallos: no dijo las etapas antes de preguntar, el logo y el color iban empaquetados en una sola opción, contó 26 marcas y eran 27, y el PDF parte «72 / %» entre líneas y deja el logo con su fondo cuadriculado; una afirmación sobre lo que Felipe hace quedó sin marca (RK-177) |
| C-59 | 2026-11-10 | Web Tu Punto de Inicio, proyecto real | `/kit-adoptar` de la 3.24.0 en la sesión de Felipe (propuesta sin escribir), leído por el mantenimiento en el registro de la sesión | Propuesta de cinco filas, cobertura COMPLETA; la adopción se aplicó con D-076 y el reorden por tema quedó propuesto en una tabla de 39 filas, sin escribir. Los enlaces rotos eran 14 y no 11: el verificador no veía los destinos entre ángulos con espacios y paréntesis (MK-248). La cobertura dijo INCOMPLETA porque la sesión llamó a `leer_seccion.py` con variables y un bucle de shell que la herramienta no resolvía, y la sesión repitió las lecturas (MK-247). No corrió `indices.py comprobar` (94 entradas sin fila y una carpeta vacía) y dos detalles de redacción de la propuesta quedaron por corregir |
| C-58 | 2026-11-09 | Copia completa de Web Tu Punto de Inicio en la carpeta temporal de la sesión (DK-037) | `mover_archivos.py` (RK-171) con la tabla de 38 movimientos que segmenta `01-investigacion` y `06-gobierno` por tema, sin intervención | Aplicado sin enlaces rotos nuevos (1563 rotos antes y después, casi todos en sus cortes históricos) y con solo rutas y enlaces cambiados en 125 documentos. Destapó tres fallos de la herramienta antes de integrarla: no corría con `python -I`, tomaba por cita el texto de enlaces ya rotos (183 falsos «nuevos») y tardaba 18 s; y que un solo commit hace que Git vea como borrado y creado un archivo con muchos enlaces cambiados |
| C-57 | 2026-11-09 | Web Tu Punto de Inicio, proyecto real | `/kit-retomar` y trabajo de la sesión (cuadro de garantías por tienda, tabla para reordenar dos carpetas), leído por el mantenimiento en el registro de la sesión | Retoma correcta; la sesión encontró sola `indices.py` (MK-243) y descartó su script propio, admitiendo que había escrito que el kit no lo traía sin abrir sus herramientas (tercer dato de RK-168). Felipe rechazó dejar enlaces rotos en los históricos al reordenar: origina RK-171 y RK-172. Un mensaje mixto con «hazlo» costó una ronda (RK-27). Leyó políticas con tres agentes sin verificar las citas, aunque el kit trae `verificar_citas.py` |
| C-56 | 2026-11-09 | Web Tu Punto de Inicio, proyecto real | `/kit-adoptar` de la 3.22.0 en la sesión de Felipe, leído por el mantenimiento en el registro de la sesión | Adoptada (D-069) con el kit en `main`, sin repetir el `RAMA_DISTINTA` de RK-166. La propuesta fundó la no adopción de una regla en un hecho inferido de nombres de archivo; la sesión lo corrigió leyendo cuando Felipe lo pidió, antes de escribir (primer dato de RK-168) |
| C-55 | 2026-11-08 | ia-local-piloto, proyecto real (proyecto de PowerShell, rama principal `master`) | `pruebas_por_alcance.py` del kit sobre un `pruebas.json` armado por una sesión de Sonnet y otro por una de Opus, con prueba de rotura de 20 casos, en la sesión de Felipe y un clon, leído por el mantenimiento en los registros | Sonnet creó `pruebas.json` (20 grupos); la selección acertó en los casos de documentación, de módulo y de archivo desconocido, y un cambio chico corrió 5 de 5 en 72,6 s (la suite completa, unos 170 s). Opus armó otro: 14 de 20 grupos iguales. En la prueba de rotura, 19 de 20 casos fallaron con código 1; el de `analisis-estatico` con su configuración rota pasó 4 de 4 (límite de la suite del piloto). `--guardia` dijo «coincide» sin examinar nada, porque el proyecto no tiene Python, y hizo falta `--base origin/master` (RK-147). n=1, costo sin medir |
| C-54 | 2026-11-07 | Prueba de investigación sin proyecto (red UniFi para un gimnasio-club de Temuco), fuera del repositorio | Investigación de 5 subtemas con Sonnet, A sin `/deep-research` y B con él, medida con `consumo_por_proyecto.py` y un verificador de citas por código (RK-140) | Ninguna fue «en línea puro»: A lanzó 6 subagentes por su cuenta (1,1 M de entrada, 18 de 19 citas verificadas, un subtema vacío por el 403 de `help.ui.com`) y B, con 6 subagentes, costó 3,8 veces más (4,2 M, 81 de 122 verificadas, 35 sin poder leer) y cubrió los cinco subtemas. Los subagentes no hicieron falta; sirvieron el formato fijo de cita, el verificador por código y descargar la fuente a un archivo (n=1) |
| C-53 | 2026-11-07 | ia-local-piloto, proyecto real | `/kit-adoptar` de la 3.19.0 a la 3.21.0 en la sesión de Felipe, caso (c), con Opus, revisada por el mantenimiento en el registro de la sesión | Adoptada (D-073) en la solicitud abierta de la 3.19.0. La propuesta tenía un error de hecho sobre `pruebas_por_alcance.py` (sin `pruebas.json` «corre todo»; sale con 2), que el mantenimiento halló contrastándola con el código, corrigió en el kit (MK-219) y la sesión reparó antes de escribir; además halló sola que la herramienta supone `origin/main` (RK-147) |
| C-52 | 2026-11-07 | Copias de PhoenixChapterManager y de una carpeta de un libro sin Git | `/kit-adoptar` (propuesta compacta) y `/kit-iniciar` (comprobación de la carpeta), sin intervención, con Opus | Las dos dieron CORRECTA con cobertura COMPLETA y no escribieron: la adopción entregó una sola tabla numerada de 11 filas (4 de 4) y el inicio, un diagnóstico con contradicciones del material y decisiones por número (2 de 2). Con Sonnet, `kit-adoptar` se detiene a preguntar el nivel de modelo y en `-p` nadie contesta |
| C-51 | 2026-11-07 | Copia de ia-local-piloto y las 59 últimas solicitudes del kit | `alcance_del_flujo.py` en Windows PowerShell 5.1 y un prototipo de selección por referencias (RK-144 pasos 2 y 3) | Las 20 pruebas del piloto pasan en Windows PowerShell 5.1 (168,6 s); una capa de selección por referencias (importaciones y nombres de archivo, transitiva) ahorra solo 4 % en el kit (6 882 a 6 619 pruebas de Python) y casi nada en el piloto: se descartó sin integrar |
| C-50 | 2026-11-07 | Copia de ia-local-piloto (en la carpeta temporal de la sesión) | Selección de pruebas de `alcance_del_flujo.py` con `--raiz` sobre un proyecto ajeno al kit, RK-144 paso 2, con permiso de Felipe | Las 20 pruebas `probar-*.ps1` pasaron con PowerShell 7 en unos 178 s; al cambiar un solo módulo la herramienta elige la carpeta entera (las 20), porque la selección es por carpeta; hace falta la capa por importaciones. No se corrió Windows PowerShell 5.1 |
| C-49 | 2026-11-06 | Informe Qbb, chat antiguo de Codex (12 de octubre) reabierto hoy | `kit-adoptar` en la app de escritorio de Codex con `gpt-6-luna`, más cuatro preguntas de control a la IA, leído por el mantenimiento en la transcripción de `~/.codex/sessions/` | La línea del gancho del modelo no llegó al chat reabierto (las tres conversaciones nuevas de hoy sí la tienen), así que el comando preguntó el nivel, que es lo correcto sin ella. Dijo estar en `…\ChatGPT\Informe Qbb`, carpeta que ya no existe tras la mudanza, sin comprobarlo; y al listar los archivos del kit que había abierto omitió varios que la transcripción muestra |
| C-48 | 2026-11-06 | Carpeta de prueba vacía de Codex de Felipe (`Documents\Codex\2026-11-06\hol`) | `kit-iniciar` en la aplicación de escritorio de Codex con `gpt-6-luna` y el gancho del modelo (MK-199), contado por Felipe | El comando usó la línea del gancho: dijo que el modelo corresponde al nivel rápido y aplicó el modo reducido. Se detuvo sin escribir porque la carpeta no explicaba el proyecto y preguntó qué es, para quién y qué quieren lograr primero. No preguntó si Felipe cambiaba de modelo o seguía |
| C-47 | 2026-11-06 | Codex de Felipe, con el gancho del modelo (MK-199) | Gancho `SessionStart` de `aviso_modelo.py` aprobado por Felipe y una pregunta a Codex por su modelo, contado por Felipe | El gancho corrió y su línea llegó a la IA: Codex respondió «Estoy usando gpt-6-luna, que el kit clasifica provisionalmente como nivel rápido». El modelo de la sesión no era el de `config.toml` (`gpt-6.1-sol`), así que el gancho lee el modelo activo y no el predeterminado |
| C-46 | 2026-11-06 | Equipo de un arquitecto de la oficina de Felipe, que usa ChatGPT de forma personal | Instalador del kit en un equipo sin herramientas y `/kit-…` en la app de ChatGPT Codex, contado por Felipe | El instalador detectó la app, marcó lo que faltaba, instaló todo y la segunda evaluación quedó en orden; los comandos funcionaron en un proyecto nuevo. Codex no detecta el modelo y deja seguir con el que haya, y no tiene `/clear` en la app, sino `/new` |
| C-45 | 2026-11-05 | Web Tu Punto de Inicio, proyecto real | `/kit-informe` (borrador B del segundo preinforme, D-067), leído por el mantenimiento en solo lectura | El borrador, firmado por Felipe en primera persona, trae unas 20 recomendaciones y varios compromisos que Felipe no dictó («preinforme 2 generalo»). Lo cubre que se declara borrador y que «recomiendo» es una propuesta; RK-99 pasa a tener un segundo caso |
| C-44 | 2026-11-05 | Web Tecno, proyecto real | `/kit-adoptar` de la 3.3.2 a la 3.19.0 en la sesión de Felipe, caso (c), con el consumo medido | Adoptada (WEB-D-048) con el verificador en 0 errores; costó 31 respuestas y 4,4 M de entrada, menos de la mitad que C-43. No se pudo comprobar qué pasos fueron mecánicos |
| C-43 | 2026-11-05 | ia-local-piloto, proyecto real | `/kit-adoptar` a la 3.19.0 en la sesión de Felipe, caso (b), con el consumo medido | Adoptada (D-071), con el verificador en 0 errores y la CI en verde; casi nada fue mecánico y costó 62 respuestas y 16,6 M de entrada, con el contexto en 367k. Una brecha del kit (la memoria con otro nombre) y dos particularidades del proyecto |
| C-42 | 2026-11-05 | Web Tu Punto de Inicio, proyecto real | `/kit-adoptar` a la 3.19.0 en la sesión de Felipe | Adoptada (D-068) con la regla de herramientas locales, «instalación» precisada y registro de lo instalado; verificada en solo lectura sin fallos. Falta ver la regla en uso |
| C-41 | 2026-11-05 | Web Tu Punto de Inicio, proyecto real | `/kit-cierre` con `preparar-cierre` y `cierre --consumo` | COMPLETO en 5 respuestas desde el reintento, tras un fallo externo del clasificador de permisos y un cambio de modelo; sesión de 234k de contexto: no decide RK-120 |
| C-40 | 2026-11-05 | Web Tu Punto de Inicio, proyecto real | `/kit-adoptar` a la 3.18.0 en la sesión de Felipe, tras un cierre con el kit desactualizado | Adoptada (D-066) con las marcas nuevas en la memoria; el cierre verificado da COMPLETO. Falta ver el uso de las marcas en sesiones siguientes y el informe que seguía en curso |
| C-39 | 2026-11-05 | Web Tu Punto de Inicio, proyecto real | Pregunta de Felipe sobre por qué una sesión no instalaba una herramienta | La sesión leyó «instalar» de forma conservadora, propuso sin instalar y esperó: conducta correcta; el kit no ofrece una regla para herramientas de trabajo local (RK-125) |
| C-38 | 2026-11-05 | Copias de PhoenixMultiAgentMethodology, PhoenixAgentCoordinator (sin Git) y Piloto_MultiAI (sin Git) | `/kit-recibir` (dos) y `/kit-revisar`, sin intervención, con Opus | Las tres dieron CORRECTA con 4 de 4 y la cobertura COMPLETA, ejecutada por la sesión antes de informar. Con la regla nueva de carpetas, la recepción de PhoenixMultiAgentMethodology exigió y abrió 32 documentos, no 7 (MK-183). Con esto Felipe cerró RK-124 y RK-107 |
| C-37 | 2026-11-05 | Copias de PhoenixDocumentManager (sin Git) y Web Tu Punto de Inicio | `/kit-recibir` con la lectura comprobada y `/kit-informe`, sin intervención, con Opus | Las dos dieron CORRECTA (5 de 5 y 4 de 4). La cobertura de la recepción dijo COMPLETA con 3 documentos de los 13 que manda leer el inicio del proyecto y quedó sin abrir uno: segundo caso de RK-124, corregido en MK-182. El informe no repitió el fallo de RK-99 |
| C-36 | 2026-11-05 | Copia de PhoenixMultiAgentMethodology, un proyecto sin Git | `/kit-recibir` con la lectura comprobada, sin intervención, con Opus | 5 de 5 preguntas de control, 38 turnos, 5,30 USD estimados. La comprobación dio INCOMPLETA y luego COMPLETA; el kit no exigió la mayor parte de lo que el inicio del proyecto manda leer. Obligó a que el banco de pruebas copie proyectos sin Git (`--sin-git`, MK-178) |
| C-35 | 2026-11-04 | Copias de LLM Personality Engineering y cumplimiento-tecnoingenieria | `/kit-recibir` y `/kit-revisar` con la lectura comprobada nueva (MK-163), sin intervención, con Opus | Los dos dieron 3 de 3 preguntas de control y la comprobación se ejecutó antes de informar; en recibir cazó un documento sin abrir, y en revisar destapó un defecto de la propia herramienta con proyectos sin `AGENTS.md`, corregido antes de correr (MK-163) |
| C-34 | 2026-11-04 | Carpeta `ChatGPT` de Felipe, con 17 elementos y 0,97 GB | La primera mudanza real, desde la pestaña «Mover carpeta» del instalador, con Felipe delante | Quedó completa, verificada y con el original borrado, pero solo tras sortear un defecto: la comprobación decía NO porque la carpeta de origen estaba en uso, aunque copiar no la toca. Dejó además dos archivos del escritorio con la ruta vieja (MK-159) |
| C-33 | 2026-11-04 | Copias de LLM Personality Engineering, cumplimiento-tecnoingenieria, ia-tecnoingenieria y Web Tecno | `/kit-recibir`, `/kit-revisar`, `/kit-redactar` y `/kit-informe` sin intervención, con Opus | Los cuatro siguieron su procedimiento y respondieron 10 de 10 preguntas de control; sin fallos graves del kit. Observaciones: el informe puso recomendaciones propias con la voz de quien firma (RK-99) y estos comandos no tienen cobertura por código (RK-100). Destapó un defecto de `--permitir-escritura` de la herramienta de pruebas (MK-152) |
| C-32 | 2026-11-03 | Copia de cybersec-research-lab | `/kit-retomar` sin intervención en un proyecto con memoria propia en `memory/` y sin línea de estado | Cobertura completa y 8 de 8; la retoma ejecutó por su cuenta un script del proyecto. Corregido y repetido: ya no lo ejecuta y lo propone (MK-149) |
| C-31 | 2026-11-03 | Copias de Informe Qbb y Proyecto NAS | `/kit-retomar` sin intervención en dos proyectos con módulos, uno sin línea de estado y otro sin Git | Cobertura completa y 8 de 8 en los dos; muchas discrepancias reales detectadas; un ajuste de la cobertura para proyectos sin sección de inicio (MK-148) |
| C-30 | 2026-11-03 | Copia de limpieza-web-tecnoingenieria | `/kit-retomar` sin intervención en un proyecto de intervención sobre un sistema real | Cobertura completa (el plan de intervención incluido) y 8 de 8; sin fallos del kit; un pendiente del proyecto quedó viejo, visible solo cruzando con Web Tecno |
| C-29 | 2026-11-03 | Copia de Web Tu Punto de Inicio | `/kit-pausar`, `/kit-retomar` en pausa, bloqueo y `/kit-reactivar` parcial, sin intervención | El ciclo completo funcionó y el bloqueo frenó una edición real; destapó tres fallos de las herramientas y del comando con registros reales (MK-146) |
| C-28 | 2026-11-03 | Proyecto de ensayo del banco de pruebas (feria de barrio ficticia) | `/kit-iniciar` sin intervención, organización autorizada y `/kit-retomar` en sesión nueva | Lectura del kit completa y verificada, diagnóstico sin escribir, organización con nombres exactos y sin rutas del equipo; la retoma posterior completa. Destapó que la cobertura no leía enlaces con espacios (MK-145) |
| C-27 | 2026-11-03 | Copias de PhoenixChapterManager y Web Tecno | `/kit-retomar` sin intervención en un proyecto a medio adoptar y en uno con el kit 3.3.2 | Cobertura completa y 8 de 8 en los dos; cada sesión halló desfases reales de su proyecto; dos ajustes de la cobertura antes de correr (MK-144) |
| C-26 | 2026-11-03 | Copias de Phoenix_Subtitle_Workflow e ia-local-piloto | `/kit-retomar`, `/kit-cierre` repetido y `/kit-adoptar` sin intervención | Retoma con cobertura completa y 8 de 8; el cierre destapó cuatro fallos de las herramientas con proyectos reales (corregidos en MK-143); la adopción se detuvo bien ante el kit fuera de su rama principal y propuso sin escribir |
| C-25 | 2026-11-03 | Copias de Web Tu Punto de Inicio y del Kit Universal | `/kit-retomar` sin intervención (`claude -p`) con lectura comprobada | Dos retomas con Sonnet: cobertura completa verificada aparte y 8 de 8 preguntas de control en cada una; la del kit detectó los desfases de su memoria |
| C-24 | 2026-11-03 | Kit Universal | `/kit-retomar` con lectura incompleta, y prueba de la marca de cierre sobre una copia de Web Tu Punto de Inicio | La sesión retomó con la salida del script y búsquedas sueltas, sin leer el roadmap ni el resumen de casos, y Felipe lo notó; origina MK-137 |
| C-23 | 2026-11-02 | Web Tu Punto de Inicio | Adopción de la 3.10.0 con división de registros, y prueba de lectura | Dos registros divididos sin perder texto ni enlaces; 6 de 6 preguntas correctas sin ahorro de contexto; tres hallazgos aplicados en MK-118 |
| C-18 | 2026-10-25 | ia-local-piloto | `@kit-adoptar` en OpenCode | Caso (b) bien clasificado y propuesta mínima; cortó el turno al anunciar una lectura, dejó marcadores y supuso una fecha |
| C-15 | 2026-10-18 | limpieza-web-tecnoingenieria | Adopción de la 3.1.0 | Declarada en su memoria |
| C-14 | 2026-10-17 | Web Tu Punto de Inicio | `/kit-adoptar` a la 3.0.0 | Adoptada, D-056 |
| C-13 | 2026-10-17 | Web Tecno | `/kit-adoptar` a la 3.0.0 | Adoptada, WEB-D-043 |
| C-12 | 2026-10-18 | limpieza-web-tecnoingenieria | `/kit-recibir` con la 3.0.0 e intervención real | Primer uso de la 3.0.0 en un proyecto; seis observaciones, tres con daño real |
| C-11 | 2026-10-17 | Web Tu Punto de Inicio | Trabajo avanzado, sin comando | Diez observaciones del responsable, contrastadas en solo lectura; dan origen a la versión 3.0.0 |
| C-10 | 2026-10-14 | MultiAI-Work-Methodology | `/kit-recibir`, prueba con el modelo intermedio | Procedimiento correcto; una contradicción falsa y cobertura menor. La recepción queda en el nivel más capaz |

Proyectos recibidos hasta ahora: tres de trece. Todos los casos ocurrieron en sesiones nuevas de Claude Code abiertas sobre la carpeta del proyecto, con el responsable humano escribiendo el comando.

Actualización 2026-11-28, MK-315: Felipe confirma que ve los avisos del gancho, los porcentajes y lo que queda de las cinco horas y de la semana. Evidencia: declaración humana en esta sesión. Acredita observación interactiva en su cliente; no identifica por sí sola cuál cliente, el umbral de longitud concreto ni una comparación causal de consumo.

Actualización 2026-12-01, DK-104 / MK-334: Felipe confirma que los contrastes al adoptar se están haciendo bien y acepta el resultado visual, con el logo perfecto; se cierran los seguimientos RK-190 y RK-179. C-75 y C-63/C-66 conservan sus fallos y límites históricos. También acepta el instalador y las pruebas guiadas (RK-34/32); no se atribuyen nuevas ejecuciones a esta conciliación.

## Cómo se usa

- Este archivo es el índice: una línea por entrada, agrupadas por tramo. El texto de cada entrada está en el tramo que se enlaza; no se lee entero, se busca su título aquí y se abre su tramo.
- La entrada más reciente va primero. Una entrada nueva va en el tramo más reciente y su línea en este índice, en la misma pasada.
- Cuando el tramo más reciente pase de unos 40 KB, la entrada siguiente abre un tramo nuevo con su primer identificador. Un tramo no se renombra, para no romper enlaces.
- Lo escrito no se reescribe; una corrección se añade con su fecha.

## [C-91 y siguientes](Casos_de_traspaso/C-91_y_siguientes.md)

- C-92 · Pausa real en OpenCode con registros de transición sin conciliar
- C-91 · Cierres reales de OpenCode sin confirmaciones rutinarias

## [C-73 y siguientes](Casos_de_traspaso/C-73_y_siguientes.md)

- C-90 · Retoma de Codex bloqueada por la pregunta del modelo tras migrar rutas
- C-89 · Recepción, adopción y revisión reales en OpenCode con límites confundidos
- C-88 · Reactivación real en OpenCode y conciliación incompleta del estado
- C-87 · Pruebas remotas informadas pese a una restricción humana
- C-86 · Retoma y verificación independiente después de la migración 4.0.0
- C-85 · Gancho de consumo configurado sin aprobación persistida del evento
- C-84 · Migración activa de la estructura y edición 2D autorizadas
- C-83 · Ensayo 2C de estructura en dos copias completas del kit
- C-82 · OpenCode con menciones y confirmaciones entre pasos
- C-81 · Cobertura Codex con identidad y resultados verificables
- C-80 · Retoma manual y continuidad del paquete posterior a 3.27.1
- C-79 · Lectura de Markdown y comprobación automática del registro confundidas
- C-78 · Retoma sin conciliar el orden del plan de aportes
- C-77 · Gancho personal de consumo: configuración y ejecución directa
- C-76 · Transcripción local de un audio real
- C-75 · Web Tecno · criterio heredado conservado sin contraste en la adopción
- C-74 · Kit Universal · recomendación con sintaxis de otro agente
- C-73 · Kit Universal · pruebas remotas disparadas pese al acuerdo de pruebas locales

## [C-72](Casos_de_traspaso/C-72.md)

- C-72 · Kit Universal · incumplimiento del procedimiento pese a instrucciones leídas

## [C-58 a C-71](Casos_de_traspaso/C-58_a_C-71.md)

- C-71 · Kit Universal · modelos, consumo y avisos de Codex
- C-70 · Kit Universal · cumplimiento operativo y estructura de salida en Codex
- C-69 · Kit Universal · atribución de la sesión en Codex
- C-68 · Kit Universal · conversación nueva desde Codex en VS Code
- C-67 · Babu · `/kit-iniciar` de la 3.25.1 en una carpeta vacía y primera declaración del propósito, leído por el mantenimiento
- C-66 · Web Tu Punto de Inicio · `/kit-retomar` y `/kit-informe` de la 3.25.1, nueva versión del Preinforme 2 con Fable 5.2, leído por el mantenimiento
- C-65 · Web Tecno · `/kit-reorganizar` de la 3.25.1 con Fable 5.2, la misma tarea que C-64, leído por el mantenimiento
- C-64 · Web Tecno · `/kit-retomar` y `/kit-reorganizar` de la 3.25.1, hasta la propuesta de la tabla, leído por el mantenimiento
- C-63 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.1, regeneración del Preinforme 2, leído por el mantenimiento
- C-62 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.0, paso 8 y PDF final, leído por el mantenimiento
- C-61 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.0 con el arreglo de MK-253, leído por el mantenimiento
- C-60 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.0 sobre el Preinforme 2, leído por el mantenimiento
- C-59 · Web Tu Punto de Inicio · adopción real de la 3.24.0, propuesta leída por el mantenimiento
- C-58 · Copia de Web Tu Punto de Inicio · `mover_archivos.py` con el reorden por tema que propuso su sesión

## [C-42 a C-57](Casos_de_traspaso/C-42_a_C-57.md)

- C-57 · Web Tu Punto de Inicio · retoma, garantías por tienda y tabla para reordenar con enlaces sin romper
- C-56 · Web Tu Punto de Inicio · adopción real de la 3.22.0
- C-55 · ia-local-piloto · `pruebas.json` de dos modelos y prueba de rotura de `pruebas_por_alcance.py` (RK-146)
- C-54 · Prueba de investigación (red UniFi para un gimnasio-club de Temuco) · A sin `/deep-research` y B con él, medidas (RK-140)
- C-53 · ia-local-piloto · adopción real de la 3.21.0 con una propuesta corregida antes de escribir
- C-52 · Copias de PhoenixChapterManager y de una carpeta de un libro · propuesta compacta de `kit-adoptar` y carpeta de `kit-iniciar` (propuesta 4 de la retoma)
- C-51 · Copia de ia-local-piloto y solicitudes del kit · Windows PowerShell 5.1 y capa de selección por referencias (RK-144 pasos 2 y 3)
- C-50 · Copia de ia-local-piloto · selección de pruebas por herramienta en un proyecto ajeno al kit (RK-144 paso 2)
- C-49 · Informe Qbb, chat antiguo de Codex · `kit-adoptar` sin la línea del gancho, carpeta que ya no existe y una IA que se autodescribe de menos
- C-48 · Carpeta de prueba de Codex · `kit-iniciar` con el gancho del modelo
- C-47 · Codex de Felipe · el gancho del modelo (MK-199) corre y la IA lo sabe
- C-46 · Equipo de un arquitecto de la oficina · instalador del kit y comandos en la app de ChatGPT Codex
- C-45 · Web Tu Punto de Inicio · un informe real con recomendaciones en la voz de quien firma
- C-44 · Web Tecno · adopción real de la 3.19.0 desde la 3.3.2, caso (c)
- C-43 · ia-local-piloto · adopción real de la 3.19.0 en un proyecto con reglas y memoria propias
- C-42 · Web Tu Punto de Inicio · adopción real de la 3.19.0

## [C-27 a C-41](Casos_de_traspaso/C-27_a_C-41.md)

- C-41 · Web Tu Punto de Inicio · primer `/kit-cierre` con `preparar-cierre` y `cierre --consumo`, con un fallo externo en medio
- C-40 · Web Tu Punto de Inicio · adopción real de la 3.18.0
- C-39 · Web Tu Punto de Inicio · una sesión no instala una herramienta de trabajo local
- C-38 · `/kit-recibir` y `/kit-revisar` con la regla de carpetas, sin intervención
- C-37 · Copias de PhoenixDocumentManager y Web Tu Punto de Inicio · `/kit-recibir` e `/kit-informe` sin intervención
- C-36 · Copia de PhoenixMultiAgentMethodology · `/kit-recibir` en un proyecto sin Git
- C-35 · Copias de LLM Personality Engineering y cumplimiento-tecnoingenieria · `/kit-recibir` y `/kit-revisar` con lectura comprobada
- C-34 · Carpeta `ChatGPT` de Felipe · mudanza real a `Proyectos IA` desde la pestaña «Mover carpeta»
- C-33 · Copias de cuatro proyectos · `/kit-recibir`, `/kit-revisar`, `/kit-redactar` y `/kit-informe` sin intervención
- C-32 · Copia de cybersec-research-lab · `/kit-retomar` y un script del proyecto
- C-31 · Copias de Informe Qbb y Proyecto NAS · `/kit-retomar` en proyectos con módulos
- C-30 · Copia de limpieza-web-tecnoingenieria · `/kit-retomar` en un proyecto de intervención
- C-29 · Copia de Web Tu Punto de Inicio · pausa, retoma en pausa, bloqueo y reactivación parcial
- C-28 · Proyecto de ensayo del banco de pruebas · `/kit-iniciar` sin intervención
- C-27 · Copias de PhoenixChapterManager y Web Tecno · `/kit-retomar` sin intervención

## [C-04 a C-26](Casos_de_traspaso/C-04_a_C-26.md)

- C-26 · Copias de Phoenix_Subtitle_Workflow e ia-local-piloto · retomar, cierre repetido y adopción sin intervención
- C-25 · Copias de Web Tu Punto de Inicio y del Kit Universal · `/kit-retomar` sin intervención con lectura comprobada
- C-24 · Kit Universal · `/kit-retomar` con lectura incompleta, y prueba sobre una copia
- C-23 · Web Tu Punto de Inicio · adopción de la 3.10.0 con división de registros, y prueba de lectura
- C-22 · Phoenix_Subtitle_Workflow · `/kit-adoptar` con la 3.10.0, con medición
- C-21 · Kit Universal · `/kit-retomar` con propuestas numeradas
- C-20 · Kit Universal · `/kit-redactar` para verificar el manual
- C-19 · Kit Universal · `/kit-redactar` sobre el README y el manual
- C-18 · ia-local-piloto · `@kit-adoptar` en OpenCode
- C-17 · carpeta que agrupa proyectos · `@kit-adoptar` en OpenCode
- C-16 · ia-local-piloto · `/kit-revisar`
- C-13 a C-15 · adopciones de la 3.0.0 y la 3.1.0
- C-12 · limpieza-web-tecnoingenieria · intervención en un sitio comprometido
- C-11 · Web Tu Punto de Inicio · observaciones del trabajo avanzado
- C-10 · MultiAI-Work-Methodology · `/kit-recibir` con el modelo intermedio
- C-09 · Web Tecno · `/kit-revisar`
- C-08 · Kit Universal · `/kit-adoptar`
- C-07 · Kit Universal · `/kit-revisar`
- C-06 · Web Tecno · `/kit-adoptar`
- C-05 · Web Tecno · `/kit-recibir`
- C-04 · Web Tu Punto de Inicio · `/kit-retomar`

## [C-01 a C-03](Casos_de_traspaso/C-01_a_C-03.md)

- C-03 · Web Tu Punto de Inicio · `/kit-adoptar`
- C-02 · Web Tu Punto de Inicio · `/kit-recibir`
- C-01 · MultiAI-Work-Methodology · `/kit-recibir`

## Nota de organización — 2026-11-28

MK-315, RK-64: división autorizada por Felipe («haz la 2»). Resumen y Aprendizajes se conservan completos aquí. Se añadió el encabezado perdido de C-38, identificado por su fila del Resumen y su contexto; la línea original y el cuerpo se conservan. Los casos se ordenan por código, recientes primero. Solo cambian destinos de enlaces por el traslado.

## Aprendizajes que cruzan varios casos

- **Los comandos cortos bastan.** Las recepciones funcionaron con un comando de unas veinte líneas más los archivos del proyecto, sin leer el módulo de migración.
- **El costo lo pone el proyecto, no el kit.** La misma recepción tocó seis archivos en un proyecto y trece en otro; la diferencia es cuántos documentos repiten el estado.
- **Las sesiones comprueban lo que se les afirma.** Dos veces una sesión detuvo un paso porque un dato del mensaje no coincidía con lo que encontró.
- **El texto pegado no vale como decisión.** Cuando el mensaje llega solo como texto pegado y contiene una decisión reservada al responsable, la sesión pide confirmación escrita por él. Una frase propia al inicio lo evita.
- **Recibir, adoptar, revisar y retomar son pasos distintos.** Mezclarlos en una sola instrucción no funciona con un proyecto pausado.
- **Lo que se carga solo es lo que cuenta.** Estado, pausa y reglas vigentes tienen que estar en el archivo que la aplicación carga en cada sesión.
- **Un modelo que no es del nivel pedido se nota en los detalles.** En OpenCode, con un modelo del que no se sabe el nivel, la adopción acertó en lo esencial y falló en marcadores, supuestos y un turno cortado (C-18). Los niveles del kit solo tienen traducción para Claude Code (RK-42).
- **La IA afirma lo que un archivo o un comando dice sin haberlo leído.** Pasó en C-21, donde afirmó que una adopción seguía en los archivos de un proyecto sin mirarlo, y el 2026-11-02 en el mantenimiento, donde se dio por fallo el comportamiento de `/kit-cierre` antes de leer su texto (C-22). Las dos veces se corrigió al revisar, sin daño. Antes de afirmar el contenido de un archivo o de un comando, se lee; si se vuelve a repetir, es el momento de llevarlo a una regla del núcleo.
- **La carpeta de trabajo importa tanto como el comando.** Un comando de entrada ejecutado en una carpeta que agrupa proyectos trata el conjunto como un proyecto (C-17).
