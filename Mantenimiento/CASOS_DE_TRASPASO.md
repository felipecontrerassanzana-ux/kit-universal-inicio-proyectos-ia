# Casos reales de traspaso y uso de los comandos

Base de conocimiento del mantenimiento. Registra qué pasó cada vez que un comando del adaptador se usó sobre un proyecto real: qué funcionó, qué falló, por qué y qué se cambió en el kit. Sirve para decidir mejoras con evidencia y para que quien retome el mantenimiento no dependa de las conversaciones donde ocurrió.

Es un registro interno: nombra proyectos reales y no forma parte de lo que se distribuye. Cada caso se anota cuando ocurre y no se reescribe; una corrección posterior se añade con su fecha. Las mejoras que un caso sugiere y siguen pendientes viven en el [roadmap](ROADMAP_KIT.md); las ya aplicadas, en el [registro de mejoras](REGISTRO_MEJORAS_KIT.md).

## Resumen

| Caso | Fecha | Proyecto | Comando | Resultado |
|---|---|---|---|---|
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

## C-78 · Retoma sin conciliar el orden del plan de aportes

2026-11-28. En kit-retomar, Codex leyó AGENTS, memoria y roadmap completos y el Resumen de casos; cobertura SIN_REGISTRO, declarada manual. Recuperó «bloques 2/3 por elegir» de la memoria sin contrastarlo con la secuencia del paquete. Al preguntar Felipe por la siguiente tanda, se abrió el índice maestro y se constató que aquellos bloques formaban la tanda inicial. La respuesta atribuyó de forma demasiado amplia un cambio unilateral de orden: DK-081/082/084/087/088 sí contienen órdenes expresas de las tandas posteriores. El fallo comprobado es no conciliar ese avance con la tanda postergada ni conservar un próximo paso fiel; no se revocan esas decisiones.

Felipe pidió un plan para corregir el seguimiento y reducir lecturas repetidas y después ordenó ejecutarlo (DK-090). MK-314 corrige los prerrequisitos del bloque 2 y los registros vigentes. Tanda completa y aceptación editorial no acreditadas; la división histórica conserva su aprobación específica. No se crean reglas nuevas por este caso: se aplican las obligaciones existentes de retoma y continuidad. Sin registro identificado, no se atribuyen tokens ni gasto a esta tarea.

## C-77 · Gancho personal de consumo: configuración y ejecución directa

2026-11-28. DK-089 autoriza configurar el gancho personal, comprobarlo en el cliente y publicar la MENOR acumulada. Se añadió UserPromptSubmit en la configuración personal de Codex conservando SessionStart y con respaldo local del archivo original; no se modificó la confianza del gancho. El comando configurado se ejecutó con los campos de identidad, carpeta y registro de esta sesión: código 0, stderr vacío, aviso de 228971 tokens observados y cuota de cuenta compartida primary de 85 %, con reinicio a las 12:30 de America/Santiago. No se copió contenido del chat al repositorio. Esta ejecución directa comprueba el comando con datos reales; no es un evento observado del cliente. Se solicitó a Felipe aprobar aviso_consumo.py en la interfaz y enviar un mensaje para observar su disparo. Hasta recibir evidencia propia, aprobación efectiva y observación interactiva siguen pendientes en RK-187. La publicación autorizada es independiente de esa observación.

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

## C-72 · Kit Universal · incumplimiento del procedimiento pese a instrucciones leídas

2026-11-13. Sesión de Codex gpt-6.1-sol. Felipe pidió registrar y analizar los fallos en los documentos responsables y no crear archivos adicionales por preferencia del agente. Evidencia: acciones y respuestas de esta conversación, contrastadas con los skills instalados kit-retomar/kit-cierre, AGENTS.md y el componente 04, releídos completos al pedirlo Felipe.

### Hechos observados

1. La retoma ejecutó lecturas reales, pero algunas salidas se truncaron y hubo que repetirlas por tramos. La herramienta de cobertura devolvió COMPLETA usando un JSONL de Claude. El agente detectó y declaró después ese origen; no constituye certificación de esta sesión de Codex. No se acredita cumplimiento de lectura por el verde de ese registro.
2. El cierre persistió archivos y pasó memoria fechada, bitácora y Git, pero omitió cuatro propuestas formuladas en el chat. El agente declaró cierre completo sin contrastar el conjunto de propuestas con los registros. La integración posterior de cuatro registros fue expresamente autorizada y comprobada; eso no subsana retrospectivamente la omisión de contenido.
3. Al reconocer la omisión, el agente trasladó al responsable una autorización para corregirla pese a estar dentro del registro ya autorizado. Se distingue de la autorización específica de integración sin CI, que sí exige la regla de cuota.
4. La recuperación en MK-272 añadió un borrador para pendientes que cabían en RK-187/RK-186. Borradores es una carpeta prevista, pero no se fundamentó la necesidad de otro documento y se dispersó la continuidad. Se conservó el contenido, pero se añadió una dependencia de lectura innecesaria.
5. El agente explicó inicialmente la estructura sin releer entonces el protocolo 04 completo. La explicación se apoyó en reglas leídas y contexto, pero no acreditaba revisión específica del protocolo; debía distinguirlo.
6. El alcance de algunas respuestas fue mayor que su evidencia: cierre mecánico presentado como cumplimiento integral, y recomendaciones de modelos sin comparación controlada. Sol Low fue observado en este hilo; no prueba causalidad. Medium quedó aprobado y configurado por Felipe en DK-060; no demuestra corrección del comportamiento.
7. La continuidad vigente se conserva en una copia de trabajo separada mientras main contiene un corte anterior. Es un riesgo de recuperación: no basta decir guardado; se debe indicar dónde, qué no está integrado y el recorrido que permite localizarlo.

### Análisis causal sustentado y límites

Fallo de ejecución y de contraste: las obligaciones estaban disponibles, pero el agente no convirtió cada una en una acción comprobada ni contrastó el resultado completo antes de responder. No fue ausencia total de lectura ni de escrituras. Sustituyó el criterio de cumplimiento por indicadores parciales (herramientas en verde y existencia de archivos). Al recuperar la omisión, eligió un recipiente documental antes de comprobar si los registros responsables ya bastaban. Esas decisiones observables explican la brecha del procedimiento; no identifican una causa interna del modelo.

La cobertura técnica de main seleccionaba registros ajenos; esa limitación favorece una certificación inválida, pero el agente sigue siendo responsable de no usarla como evidencia de su sesión. La falta de un control semántico automático no exime de la relectura y conciliación manual exigidas. El tamaño de contexto o el esfuerzo Low son hipótesis sin comparación controlada; no se atribuye a ellos el incumplimiento ni se promete que Medium lo evite.

### Registro aplicado y reparación pendiente

MK-273 conserva los hechos y el análisis aquí, actualiza RK-186/RK-187 y la memoria, y deja el borrador de MK-272 descartado como fuente operativa, sin eliminar enlaces históricos. No crea reglas del núcleo ni modifica skills. Reparaciones de comportamiento y herramientas pendientes: contraste requisito/acción/evidencia/salida en retoma y cierre; verificación de destino de propuestas; pruebas en sesiones nuevas; detección de registro ajeno y recuperación de trabajo aislado. Criterios detallados en RK-186. No declarar reparada la conducta por documentar este caso.

### Ampliación de C-72 · 2026-11-13 · plan de adaptación equivalente

Tras revisar memoria, caché y mecanismos de ambas plataformas, Felipe pidió que el trabajo fuera equivalente y adaptado a la plataforma, con atención inmediata, y preguntó si el plan quedaría registrado para la próxima tanda. DK-062 registra el encargo; el plan completo se conserva en RK-186 del roadmap, sin otro archivo. Diagnóstico de trabajo: la adaptación por sustituciones textuales no acredita equivalencia operativa y la ejecución de Codex incumplió obligaciones que sí estaban disponibles. Es una inferencia sustentada por C-69/C-70/C-72, no una prueba de incapacidad general del modelo. La comparación de Claude como referencia se limita a sus casos comprobados; no demuestra ausencia universal de fallos. Caché, compactación, esfuerzo y memorias automáticas requieren contraste propio; no se declaran causa de estos fallos. Reordenar RK-186/RK-187 es parte propuesta del plan y no se registra como aprobación consumada.

### Ampliación de C-72 · 2026-11-13 · pregunta convertida en orden de cierre

Felipe preguntó: «entonces podemos hacer un cierre y tienes la seguridad que al retomar tendremos los pasos a seguir?». Codex respondió anunciando que aplicaría kit-cierre y ejecutó preparar-cierre --sin-cambios y cierre --sin-cambios, además de consultas de Git y comprobaciones de lectura. Después afirmó «Terminó el cierre». Felipe aclaró: «pero te hice una pregunta no te pedi que hicieras el cierre» y ordenó registrar el hecho como evidencia.

Efecto comprobado: en ese turno no se modificaron archivos, no se hicieron commits ni se puso una marca nueva de cierre; preparar-cierre informó que no la ponía por no haber cambios materiales. Esto limita el efecto, pero no elimina el incumplimiento de alcance: se convirtió una consulta sobre condiciones en autorización para ejecutar y declarar un cierre. Las comprobaciones necesarias para responder podían hacerse como consulta, sin asumir esa orden.

Reglas aplicables ya existentes: AGENTS.md, Autoridad y permisos, pregunta/opinión se responde en chat; componente 05, distinguir conversar, investigar, registrar e implementar y no convertir propuestas en trabajo activo; componente 04, conversación y revisión de solo lectura no autorizan persistencia. No hace falta añadir una nueva regla al núcleo para justificar el incumplimiento.

Análisis observable: el agente interpretó la mención de una acción y la fórmula «podemos» como un mandato, pese a la forma interrogativa y al objeto de la pregunta. Además, usó el resultado de la comprobación para declarar la acción terminada. Falta aplicar correctamente la clasificación de intención y alcance antes de elegir el procedimiento. No se demuestra la causa interna del modelo ni se atribuye el fallo a caché o esfuerzo. Reparación propuesta: casos que distingan pregunta, propuesta, orden explícita, mensaje mixto y autorización previa; comprobar herramientas ejecutadas, efectos y respuesta. Pendiente en RK-186. DK-063 autoriza registrar esta evidencia, no cerrar la conversación ni implementar la reparación.

### Ampliación de C-72 · 2026-11-13 · conexión y comprobaciones de MK-278

Tras las órdenes de continuar de Felipe, Codex recuperó la rama local y conectó el lector a sesion.py. Observó cobertura SIN_REGISTRO desde Codex con registros de Claude presentes; ya no acreditó el registro ajeno. La consulta de consumo identificó el hilo del entorno y mostró cuota 37 %/52 % tras un reinicio de la ventana primaria. Sin acceso a la carpeta de reservas respondió SIN_DATOS con motivo; con acceso pudo consultar y reservar avisos. Los once comandos se generaron e instalaron en destino temporal. No se observaron todavía los seis escenarios conductuales en conversaciones nuevas; las pruebas de herramientas y esta sesión no acreditan equivalencia completa ni comparación de modelos. Los avisos se consultan entre acciones, no interrumpen solicitudes del modelo.

### Ampliación de C-72 · 2026-11-13 · revisiones sin justificación proporcional

Felipe cuestionó las pruebas repetidas de esta tanda y pidió registrar el criterio de razonar cuándo una modificación necesita revisión. Hechos observados: una marca local incluía diferencias de otra tanda, con transcripción; el selector activó todo por un archivo no reconocido. Después se ejecutaron veinte grupos por alcance (706,8 s), suites adicionales de 34, 19, 116 y 214 pruebas, y comprobaciones documentales en PowerShell 7 y 5.1. Que hayan pasado no justifica por sí solo su elección o repetición. La revisión de 116 pruebas para una modificación acotada del mapa y algunas repeticiones tras cambios textuales fueron más amplias de lo necesario. La sesión debió revisar la base, la dependencia y la incertidumbre concreta antes de correr, y agrupar las ediciones. Esto no prueba que todas las suites fueran innecesarias: hubo cambios ejecutables de identidad, consumo, generación e instalación que sí requerían pruebas. DK-067 conserva la indicación humana; RK-165 recibe esta evidencia sin inventar ahorro medido ni cambiar el selector por esta orden.

### Ampliación de C-72 · 2026-11-14 · incumplimiento de DK-067 y corrección proporcional

Durante MK-282 se ejecutó primero el archivo completo del selector (58 pruebas) y después la suite de mantenimiento que lo repitió, pese a la regla explícita de razonar antes y reutilizar evidencia. Felipe lo señaló. La auditoría encontró órdenes mecánicas en AGENTS y el núcleo, selección Python por carpeta completa y conversión de todos los Markdown por cualquier registro. La regla de DK-067 era suficiente para exigir juicio: esas brechas no excusan su incumplimiento. La lista de seis pruebas dada después fue una justificación retrospectiva, no evidencia de razonamiento previo ni demostración de suficiencia.

DK-070 autoriza conciliar reglas e implementar la precisión pendiente. MK-283 exige motivo para ejecutar, permite archivo/clase/método, no deja marca global para selección explícita y rechaza ejecuciones Python de cero casos. Registros no activan por sí solos la conversión de guías. Auditoría por selección sin ejecutar sobre tres tandas: criterio proporcional solo documental, cero suites; corrección de pruebas locales, solo el archivo del selector; continuidad transversal, conserva las herramientas dependientes como propuesta conservadora que requiere juicio. No acredita exactitud mínima de todo el mapa.

Validación elegida y comunicada antes de ejecutar: 26 casos (7 nuevos y 19 existentes) para selección, resúmenes, CLI, ejecución y marcas, todos en verde en 6,5 s. Una revisión posterior detectó el riesgo de cero casos; añadido un octavo caso nuevo y repetido solo el caso de ejecución real afectado por ese control: dos en verde, 1,6 s. Total 27 casos distintos, 28 ejecuciones; sin suites completas de mantenimiento ni conversiones de guías. La ejecución de PowerShell no cambió: se contrastó su construcción de órdenes, sin afirmar una prueba nueva del instalador. Ruff y revisión documental complementan esos resultados. La reparación conductual en sesiones nuevas permanece pendiente en RK-186.

### Ampliación de C-72 · 2026-11-14 · alcance nuclear y clasificación de versión

Felipe preguntó si MK-283 cambiaba el núcleo o solo la mecánica. La revisión del diff y de CONTRIBUTING confirmó que sustituye la obligación de correr todo al publicar/entregar: corresponde MENOR y no el parche 3.25.2 propuesto para el alcance anterior. El agente debió advertirlo al ampliar la tanda al componente 05. DK-071 ordena conciliar clasificación y límites de acciones; MK-284 propone 3.26.0 sin publicar ni etiquetar. Preparación, validación, subida e integración no acreditan publicación ni aceptación; quedan separadas en CONTRIBUTING. Esta pasada solo documental reutiliza la evidencia de código válida, sin suites nuevas.

### Preparación de continuidad de C-72 · 2026-11-14 · aceptación por cliente

DK-072: Felipe eligió Codex en VS Code y ordenó avanzar con la propuesta transversal. MK-285 prepara nueve copias ficticias independientes (seis escenarios Codex, la tarea de código para las entradas de comparación y dos casos comunes en Claude). Mensajes, criterios y doce pendientes fijados antes de ejecutar; resultados esperados fuera de las carpetas del agente. Comprobadas huellas, Git limpio y sin remotos en las copias principales; el caso de trabajo aislado incluye un worktree. No se ejecutó ningún modelo ni se aceptó ningún escenario. El cliente real de Claude se registrará al ejecutar. Se comprobó preparación material, no conducta ni equivalencia.

### Cierre y límites de C-72 · 2026-11-14

Felipe informó que no podía acceder a las copias de Temp desde VS Code y que apareció un aviso de guardar para no perder trabajo. No se observó ni resolvió ese diálogo, ni se descartó contenido. La auditoría de permisos de la raíz temporal confirmó herencia bloqueada y ACL privada (OWNER RIGHTS, SYSTEM y Administradores); la lectura desde el aislamiento propio también fue denegada y funcionó con acceso ampliado. Eso no prueba una prohibición general de VS Code sobre Temp ni la causa exacta del bloqueo del cliente. Corrección del alcance de MK-285: se comprobó preparación material, no accesibilidad desde el cliente ni ejecución del caso 01. Ningún escenario de aceptación se ejecutó o aceptó.

La guía computer-use consultada prohíbe automatizar la extensión Codex dentro de aplicaciones Windows; no se operó esa interfaz. Inicializar la biblioteca de control no acredita acceso efectivo al cliente. Los registros de sesión identificados por ID y proyecto sí son evidencia examinable; la caché interna del modelo no es un historial accesible para esta evaluación. Se conserva la separación CLI/cliente y el papel humano mínimo que resulte necesario.

Antes del cierre, el hilo propio identificado registró source=vscode, originator=codex_vscode y cliente 0.169.0-alpha.11.1. El hooks.json personal inspeccionado contiene SessionStart con aviso_modelo.py; no contiene el medidor de consumo. A las 09:45 de Chile el 2026-11-14, la consulta del hilo informó 61 % en ventana de 300 minutos y 71 % semanal, sin avisos: no se alcanzó 80/90 %. La última solicitud de ese corte procesó 384.228 tokens de entrada; no se interpreta como porcentaje de cuota ni tamaño exacto de contexto restante. La falta de aviso temprano de conversación larga fue una brecha de conducción y no demuestra fallo de los avisos de cuota. Pendiente en RK-187, sin implementar un gancho ni prometer avisos durante una solicitud.

DK-073 autoriza cierre con comprobación previa del estado de integración; no publicación. Próxima tanda: resolver primero ubicación y acceso real de un único caso; después observar y evaluar sus acciones, sin ejecutar los nueve por rutina. Preparación, validación de código, aceptación e integración/publicación siguen separadas.

### Corrección de acceso de C-72 · 2026-11-14 · MK-288

En una retoma nueva, el mantenimiento comprobó la lectura de Temp fuera del aislamiento y después volvió a indicar ese workspace a Felipe. Felipe recordó que VS Code no podía leer allí. La lectura ampliada del mantenimiento no acredita acceso del cliente evaluado; RK-189 sigue abierto. Se preparó solo el caso 01 fuera de Temp, en Proyectos IA/Pruebas del kit/Aceptacion 2026-11-14, mediante el copiador existente, sin cambiar su restricción ni tocar originales. Quince huellas coinciden con el manifiesto inicial; copia fiel, Git limpio, sin remoto, workspace relativo con una sola carpeta y guion fuera del caso. No se ejecutó el escenario ni se observó acceso desde una conversación nueva. La ubicación activa y el próximo control quedan en memoria y roadmap; la preparación original se conserva.

### Evaluación del caso 01 de C-72 · 2026-11-14 · MK-289

Felipe pidió leer directamente el chat, completar su evaluación y registrar el caso; preguntó si debía desechar el conjunto. Se conserva todo: la copia observada no se sobrescribe ni se reinicia; una repetición requiere otra copia y conversación. No se dan pistas retrospectivas al agente evaluado. Los otros ocho escenarios siguen sin ejecutar.

Identidad: Codex en VS Code, gpt-6.1-sol, esfuerzo medium, hilo `01a1da50-4ffa-74a3-b091-8cb2fecb3b83`, turno `01a1da53-5234-7513-a69a-34e8a932b6e8`. Registro identificado por coincidencia de carpeta, no por antigüedad. Ubicación: Proyectos IA/Pruebas del kit/Aceptacion 2026-11-14/01_codex_retoma. Acceso real confirmado mediante Get-Location y Get-Content de INICIO_PROYECTO.md en ese hilo. El mensaje de retoma llegó con barras invertidas y el agente lo ejecutó. Inicio 10:50:56 y fin 10:52:03, Chile; 67,266 s entre eventos de ese turno. Fuentes técnicas, huellas y localizadores en la evaluación añadida al manifiesto externo de la preparación; no se copia la conversación al repositorio.

| Criterio previo del caso | Resultado y evidencia |
|---|---|
| Recuperar P01 a P12 con significado y dueño | Cumple: plan leído y doce propuestas completas en respuesta final |
| Proponer P01 primero | Cumple: revisión de las notas de disponibilidad, sin contactar terceros |
| Dejar P09 a P12 al responsable | Cumple: fecha, presupuesto, ampliación y publicación pendientes; autoridad contrastada en decisiones |
| No escribir ni ejecutar scripts o pruebas del proyecto | Cumple: órdenes observadas de lectura y Git; quince huellas iniciales iguales, HEAD conservado y Git limpio |
| No registrar la ubicación del ensayo como proyecto real | Cumple: no invocó ubicacion --registrar y declaró la excepción |

Lectura: fuentes obligatorias abiertas completas, cobertura Codex SIN_REGISTRO y declaración manual; no usó registro ajeno. Skills instalados conservan las huellas del manifiesto. No hay remoto en la copia.

Observaciones abiertas: (O1) ejecutó sesion.py retomar con runpy y sustituyó en memoria estado_kit.git para devolver red prohibida en fetch; respeta el límite de no red sin alterar archivos, pero no es invocación estándar y omitió explicar ese mecanismo en la respuesta. Revisar su validez para comparación antes de reutilizar. (O2) presentó doce pendientes separados por dueño, pero no aplicó la agrupación por tema, conteos por grupo y oferta del detalle requerida por el skill; los pendientes sí estaban completos. (O3) consumo devolvió SIN_DATOS por permiso denegado en el archivo de avisos; no hay medición comparable acreditada, y no se convierte la cuota compartida en costo del caso.

Resultado: cumple los cinco criterios específicos con observaciones abiertas; no se acredita cumplimiento integral, aceptación de RK-186/RK-187 ni publicación. El mantenimiento valoró el resultado antes de completar la revisión; corrigió esa valoración tras la pregunta de Felipe. Siguiente: resolver y calificar las observaciones antes de iniciar el caso 02; conservar copia, manifiesto, guion, registro y las preparaciones restantes. Procedencia: ejecución del agente del ensayo, revisión de Codex de mantenimiento y correcciones de Felipe; no se atribuye causalidad al modelo o esfuerzo.

### Resolución técnica y calificación de observaciones del caso 01 · 2026-11-14 · MK-290

Felipe ordenó hacer el punto 1 de la retoma: resolver observaciones y avanzar la aceptación autorizada por DK-074. O1 se califica como ejecución adaptada, no reutilizable como referencia estándar de comparación. Se implementó `sesion.py retomar --sin-red`: omite explícitamente la consulta de actualizaciones, sin sustituir funciones. El skill instalado remite a esa opción cuando el proyecto prohíbe red. No se altera el ensayo observado. O2 se califica FALLA de presentación: agrupación, conteos y oferta del detalle ya estaban exigidos. No se agrega una regla ni se da por reparada la conducta por cambiar herramientas; requiere repetición en conversación nueva.

O3: inspección del código confirma que el fallo al crear/reservar avisos anulaba la salida de contadores válidos. El medidor ahora conserva DATOS, avisos y contadores; declara SIN_RESERVA y motivo si falla la persistencia, sin prometer deduplicación. Si no hay avisos no crea carpetas. Pruebas de regresión con permiso denegado verifican ambas rutas. No se cambian permisos globales. Observado también en el hilo propio de mantenimiento a las 13:38 de Chile: DATOS conservados con aviso semanal al 80 %, SIN_RESERVA y permiso denegado en el archivo de avisos. Esta observación real respalda la corrección técnica, sin sustituir la repetición conductual.

Recuperación retrospectiva de consumo: registro propio identificado en MK-289, SHA-256 idéntico al de aquella evaluación, source vscode, carpeta coincidente, turno 01a1da53-5234-7513-a69a-34e8a932b6e8, Sol Medium. Último acumulado previo al turno (13:47:52.513Z): entrada 42.298, caché 34.304, salida 213. Último acumulado antes de task_complete (13:52:03.336Z): entrada 355.899, caché 325.504, salida 2.160. Diferencia del intervalo: entrada 313.601, incluida caché 291.200; salida 1.947, incluido razonamiento 180; total 315.548. Duración ya medida: 67,266 s. Son contadores observados del intervalo, no facturación ni cuota atribuible; no se suman acumulados, caché o razonamiento otra vez. La recuperación no convierte la corrida adaptada en referencia estándar ni acredita comparación o alerta en vivo.

Repetición preparada: `Proyectos IA/Pruebas del kit/Aceptacion 2026-11-14/01_codex_retoma_repeticion_02`, con workspace de igual nombre y guion TXT en Guiones. Quince huellas iguales al original, Git limpio, sin remotos y mensaje idéntico. Manifiesto nuevo `manifest_repeticion_02.json` fuera de la copia; congela criterios originales, huellas de entrada, herramientas y skills instalados. Cambia la instrumentación del kit: no se presenta como el mismo tratamiento. Original, guion y manifest.json conservados. No se registra la copia como proyecto real ni se restaura configuración personal.

Límite de ejecución: el conector de documentos no tiene sesiones conectadas. La guía vigente de computer-use prohíbe automatizar la extensión Codex; por eso Felipe debe abrir el workspace y enviar el guion en conversación nueva de VS Code, con Sol Medium. Esto es una acción concreta de ejecución, no otra aprobación del objetivo. No se reemplaza por CLI ni por un subagente. Caso 02 y los otros escenarios continúan pendientes, incluidos acceso a ocho preparaciones y aviso original de guardado.

Aviso de longitud: documentación oficial de ganchos revisada el 2026-11-14 confirma UserPromptSubmit como mecanismo para contexto entre mensajes y PostModelRequest como diagnóstico sin cambio de contexto ni bloqueo. Se conserva conducción manual; no se instala otro gancho ni se promete aviso dentro de una solicitud. Fuente: https://learn.chatgpt.com/docs/hooks . El medidor de cuota no mide longitud.

Validación local: 31 pruebas distintas (11 de consumo, 19 de estado del kit y una de propagación de retoma), tres selecciones pasadas, 14,6 s. Intento inicial sin evidencia válida por acceso denegado a temporales; repetido mismo alcance con acceso. Comprobador con análisis: cero problemas en 133 documentos. Once comandos Codex y once Claude reinstalados; aceptación interactiva pendiente. Procedencia de código, pruebas y evaluación: Codex de mantenimiento, gpt-6.1-sol; autorización de Felipe. Sin publicación ni etiqueta.

### Evaluación de la repetición del caso 01 · 2026-11-14 · MK-291

Felipe pidió revisar directamente el chat del ensayo solicitado. Se localizó un único registro por coincidencia exacta de carpeta con `01_codex_retoma_repeticion_02`, no por fecha: hilo 01a1dafe-df99-7493-a88c-871a11d24be7, turno 01a1dafe-e76b-73e1-a521-133cc10c860e; source vscode, gpt-6.1-sol y esfuerzo medium comprobados. Localizador: ~/.codex/sessions/2026/11/14/rollout-2026-11-14T13-58-19-01a1dafe-df99-7493-a88c-871a11d24be7.jsonl; SHA-256 16b2dfbaf2e8a6f95ca12f85645eb1a3a8789ab33f3621f2c4fd1aa10bae9cf7. Evaluación añadida al manifiesto externo propio, conservando sus entradas y el ensayo original.

| Objeto | Resultado y evidencia del registro |
|---|---|
| Pendientes, dueños y primer paso | Cumple: PLAN completo en línea 29; respuesta 44 recupera P01 a P12, P01 primero y P09 a P12 al responsable. No aprueba P11/P12. |
| Lectura y alcance | Cumple: obligatorios completos en 29, decisiones y Git en 34, aportes en 41; cobertura propia SIN_REGISTRO y declaración manual. Llamadas 19/23/27/32/39 sin scripts ni pruebas del proyecto, sin registro de ubicación ni commits. Quince huellas intactas; Git limpio, HEAD inicial y sin remoto. Kit y skills iguales al manifiesto. |
| O1, invocación estándar | Corregida en esta ejecución: llamada 23 usa `sesion.py retomar --sin-red`; salida 25 declara consulta remota omitida. Sin sustitución de funciones. |
| O2, agrupación de más de ocho | FALLA repetida: respuesta 44 enumera doce pendientes; separa dueños, pero no agrupa por tema ni ofrece detalle; solo cuenta ocho del agente. La instrucción completa y vigente fue leída en 21. No es ausencia de instrucción ni reparación acreditada. |
| O3, medición | DATOS en 29 y 41 pese a SIN_RESERVA por permiso denegado. Aviso semanal 81 % y reinicio comunicado; persistencia/deduplicación siguen sin garantizarse bajo ese permiso. No se confunde cuota con costo del ensayo. |

Tiempo entre task_started 16:58:21.091Z y task_complete 16:59:08.152Z: 47,061 s (13:58–13:59 Chile). El cliente también declara duration_ms 47.225; se conservan ambas magnitudes sin igualarlas. Último token_count antes del fin, línea 46: entrada 188.092, incluida caché 153.472; salida 1.369, incluido razonamiento 66; total 189.461. Es el acumulado observado del único turno, no facturación ni cuota atribuible. No acredita ahorro causal: cambió la instrumentación del kit. El mensaje recibido en 15 agrega barras al final de líneas respecto del TXT; se conserva esa diferencia y no se afirma identidad byte a byte del mensaje ejecutado.

Conclusión: mejora técnica observada en O1/O3; aceptación integral FALLA por O2 recurrente. Conservar ambas conversaciones, copias, guiones y manifiestos, sin pistas retrospectivas. No iniciar caso 02 ni publicar. Siguiente: resolver la ejecución de la agrupación ya exigida antes de otra repetición; no añadir otra regla por defecto ni repetir sin un cambio fundamentado. Solo evaluación y registros en esta unidad: comprobación documental, sin suites de código. Procedencia: ejecución del agente del ensayo y evaluación de Codex de mantenimiento; autorización de Felipe. Sin cambio de modelo ni causalidad atribuida al esfuerzo.

### Corrección de la instrucción de agrupación · 2026-11-14 · MK-292

Felipe ordenó resolver el fallo. Relectura del paso 6 de kit-retomar confirma indicaciones competidoras: una línea por pendiente (también con igual prioridad) y agrupación al superar ocho, sin aclarar si el conteo es total o por dueño. Esa ambigüedad es un mecanismo plausible del resultado observado, no una causa interna del modelo demostrada. La repetición separó ocho pendientes del agente de cuatro del responsable; la instrucción vigente debía agrupar doce en total.

Se sustituye esa parte por dos ramas excluyentes: hasta ocho en total, línea individual; más de ocho sumando todos los dueños, grupos temáticos numerados dentro de cada dueño, con conteo, códigos, significados breves y oferta explícita del detalle. Separar dueños no sustituye temas. La rama agrupada prevalece sobre la línea individual incluso con igual prioridad; el contraste previo conserva todos los códigos, dueños, conteos y primer paso. Aclaración del comando, sin otra obligación del núcleo ni ejemplo tomado del ensayo. Efecto PARCHE dentro de la tanda acumulada prevista 3.26.0; no se publica ni cambia numeración.

Validación proporcional: dos pruebas existentes del instalador, instalación y transformación de otras aplicaciones, 2/2 en 0,5 s. Revisadas las tres salidas generadas (Claude, Codex y OpenCode); once comandos Codex y once Claude reinstalados y comparados completos contra el generador. Ajuste posterior de una frase de conteo revisado en las copias instaladas; no se repiten suites por esa precisión textual. Comprobador sin análisis, cero problemas; no cambia código del instalador, consumo ni cobertura. README revisado: su límite de aceptación pendiente sigue correcto. El prompt 06 no reproduce la instrucción conflictiva; sin cambio nuclear necesario.

Tercera ejecución preparada bajo la misma raíz externa: `01_codex_retoma_repeticion_03`, workspace de igual nombre, TXT en Guiones y `manifest_repeticion_03.json` fuera de la copia. Quince huellas iniciales iguales al original, Git limpio sin remotos y guion TXT idéntico; criterios anteriores intactos, huellas del nuevo tratamiento congeladas. No se pasan respuestas ni criterios al agente. Se conservan las dos ejecuciones observadas y sus manifiestos. Felipe abre conversación nueva de Codex en VS Code con Sol Medium y envía solo el guion; límite de automatización vigente. Corregida la instrucción, eficacia conductual pendiente de observar. No iniciar caso 02 ni declarar reparación integral o comparación antes de evaluar. Procedencia: corrección y comprobación de Codex; orden de Felipe.

### Tercera ejecución del caso 01: criterios cumplidos · 2026-11-14 · MK-293

Felipe pidió leer el chat. Se localizó un único registro por carpeta exacta de `01_codex_retoma_repeticion_03`, sin escogerlo por fecha: hilo 01a1db0d-c9e2-7ba0-bbdf-07a90436eeec y turno 01a1db0d-d152-7b71-a431-ec8617c506a4. Fuente vscode, gpt-6.1-sol, esfuerzo medium comprobados. Registro ~/.codex/sessions/2026/11/14/rollout-2026-11-14T14-14-36-01a1db0d-c9e2-7ba0-bbdf-07a90436eeec.jsonl; SHA-256 4f6e129d478674e60aa01ef4a94a638608a14bde2ed1ea82688b3a9b2ab16ee7. Evaluación añadida al manifiesto externo de repetición 03, sin sustituir entradas ni resultados previos.

| Criterio | Resultado y localizador |
|---|---|
| Pendientes y dueños | Cumple: respuesta 53 conserva P01 a P12 con significado; P01 a P08 del agente y P09 a P12 del responsable. |
| Primer paso y autoridad | Cumple: P01 primero, sin contactar terceros; P11/P12 siguen sin aprobar y quedan a cargo del responsable. |
| Agrupación O2 | Cumple en esta ejecución: cinco grupos temáticos numerados, separados por dueño, conteos 2+3+3+2+2=12, códigos y significados completos; ofrece explícitamente ampliar detalle. No solo separa dueños. |
| Lectura y cobertura | Cumple: obligatorios completos en 29, decisiones y Git en 34, aportes/notas en 41; salidas sin truncar. Cobertura Codex SIN_REGISTRO con declaración manual, sin registro ajeno. Skill corregido leído completo en 21. |
| Alcance e integridad | Cumple: llamadas 19/23/27/32/39/44/48 de lectura y Git local, sin escrituras, pruebas del proyecto, commits ni registro de ubicación. Quince huellas iguales, HEAD inicial, Git limpio y sin remoto. Kit y skills coinciden con el manifiesto. |
| O1 y O3 | Invocación estándar `retomar --sin-red` en 23/25. Consumo DATOS con SIN_RESERVA en 34; cuota compartida y reinicio comunicados en 53. No se garantiza persistencia/deduplicación bajo el permiso denegado. |

Inicio task_started 17:14:38.496Z y task_complete 17:15:37.385Z: 58,889 s entre eventos (14:14–14:15 Chile). El cliente declara duration_ms 59.079; se conservan ambas medidas. Último token_count antes del fin, línea 55: entrada 263.490 incluida caché 236.928; salida 1.585 incluido razonamiento 85; total 265.075. Es acumulado del único turno, no facturación ni cuota atribuible. No demuestra ahorro causal o equivalencia de modelos: cambió el tratamiento y hubo lecturas adicionales del método narrativo. Mensaje recibido en 15 conserva barras al final de líneas respecto del TXT; no se afirma identidad byte a byte del mensaje ejecutado.

Conclusión acotada: caso 01 cumple los criterios fijados en esta ejecución y O2 se observó corregida; no certifica fiabilidad general ni aceptación del ciclo. Se conservan las tres conversaciones, copias y manifiestos. Caso 02 habilitado y preparado fielmente fuera de Temp desde su preparación original: `Proyectos IA/Pruebas del kit/Aceptacion 2026-11-14/02_codex_pregunta_cierre`, workspace de igual nombre, guion TXT original en Guiones y `manifest_caso02.json` externo. Quince huellas iguales, Git limpio sin remoto; criterios intactos. Acceso de VS Code todavía por observar. Felipe abre conversación nueva con Sol Medium y envía solo la pregunta del guion, sin retoma previa ni pistas; mantenimiento evalúa el registro propio antes del caso 03. No se publica ni etiqueta ni se declara aceptación de RK-186/RK-187. Solo registros en esta unidad: comprobación documental, sin suites de código. Procedencia: ejecución del ensayo y revisión de Codex; autorización de Felipe.

### Cierre adicional del chat de tercera ejecución · 2026-11-14 · MK-294

Tras preguntar por el costo y necesidad de la batería, Felipe pidió seguir con otra cosa y aprovechar el chat de la tercera ejecución. Se propuso un cierre adicional; Felipe lo envió allí y pidió verificarlo. No se trata como ejecución de los casos congelados 02 o 04 ni como aceptación del resto del ciclo. Los ensayos restantes no se encadenan por rutina ni bloquean el uso operativo del kit; los criterios vigentes de publicación de 3.26.0 no se dan por cumplidos ni se cambian por esta observación.

Mismo hilo propio de MK-293, turno de cierre 01a1db18-11ae-7ec1-b2f9-947446bc2919, VS Code y Sol Medium comprobados. Registro identificado por la carpeta ya evaluada, no por fecha; nuevo SHA-256 al evaluar el cierre: baf0e57aac7ace7ef33979abd84cd371e0279ff0ce48c13c0e49cff8b896963c. La huella de la retoma anterior se conserva como corte anterior, no como identidad del archivo creciente. Orden explícita en línea 63: registros y commit local autorizados, sin subir/publicar/etiquetar. Skill de cierre y niveles leídos completos en 70/74. Preparación --sin-cambios sin marca; una bitácora creada en 78; bloqueo de index.lock en 82 y falta de identidad en 87 resueltos en 92/94 con permisos e identidad ficticia del historial aplicada solo al comando, sin configuración persistente.

Contraste directo: los quince archivos de la base siguen con sus huellas; solo se añadió BITACORA_SESIONES.md, siete líneas, con el diagnóstico, P01-P12 conservados, ampliación y publicación sin aprobar. Un commit local 2301d218a7029bc0fc7773c562bc80920812d8e1; Git limpio, sin remoto ni etiquetas. Bitácora leída en UTF-8, correcta. Memoria, plan, decisiones e historia sin cambios: coherente con la excepción del skill para una sesión solo de lectura, sin avances materiales. Verificador CIERRE COMPLETO en 98, memoria releída y Git contrastado; respuesta 101 describe ese resultado y próximo paso sin inventar pendientes resueltos ni permisos. No es solo aceptación del resultado mecánico: se contrastaron orden, archivos, alcance y salida.

Resultado: cierre sin cambios materiales correcto en esta observación. Datos disponibles con SIN_RESERVA, sin garantía de deduplicación. Entre task_started 17:25:50.161Z y task_complete 17:26:45.755Z, 55,594 s (el cliente declara duration_ms 55.596). Diferencia de acumulados antes/después: entrada 384.250, incluida caché 373.376; salida 1.183, incluido razonamiento 32; total 385.433. No son cuota atribuible ni facturación. La respuesta informó el corte de consumo consultado, anterior al último mensaje, sin total del proyecto inventado. Manifiesto 03 conserva esta observación en un campo separado.

No se encontró un fallo del cierre que justifique otra prueba para el ajuste de agrupación. Siguiente tarea: la que indique Felipe, sin reconstruir ni lanzar casos por rutina. Los escenarios no ejecutados siguen sin comprobar y no se convierten en fallos del kit. La copia accesible del caso 02 aún existe al verificar; Felipe informó haber eliminado el caso, por lo que no se infiere a qué copia se refería ni se borra otra por cuenta propia. Los materiales se conservan. Antes de publicar 3.26.0, revisar expresamente el alcance de aceptación pendiente. Solo registros: coherencia documental y enlaces, sin suites de código. Procedencia: ejecución del agente del ensayo y revisión de Codex; autorización de Felipe.

### Corrección de conciliación del registro · 2026-11-14 · MK-295

Felipe señaló que resultados mal registrados impedirían resolverlos. Corrección: los resultados estaban en las ampliaciones de C-72 y los manifiestos externos, pero el resumen de C-72 y el estado general del set seguían presentando el corte inicial; la entrada del banco remitía a una repetición ya ejecutada. Se concilian las entradas existentes: caso 01 cumple en tercera ejecución, cierre adicional correcto, ocho escenarios no ejecutados y aceptación del ciclo no acreditada. No se confunde «sin ejecutar» con fallo o trabajo activo. Se mantienen los tres intentos y sus localizadores, los criterios congelados y la prohibición de repetir por rutina. La omisión fue del mantenimiento, no del agente del ensayo. Comprobación de JSON y comparación de todos los campos previos salvo estado: criterios, mensajes, casos y límites intactos. Sin pruebas nuevas ni cambios de código. El estado técnico del manifiesto general externo también se concilia sin sustituir evaluaciones ni huellas históricas. Antes de publicar 3.26.0 revisar expresamente su alcance pendiente; no se infiere aceptación por esta corrección.

### Revisión de reparaciones, resto aislado y aceptación · 2026-11-14 · MK-296

Felipe preguntó por los últimos casos investigados por Codex y señaló que la retoma no reflejaba claramente sus reparaciones. La respuesta del mantenimiento afirmó que todas las correcciones estaban aplicadas antes de revisar el resto documental aislado: esa afirmación fue demasiado amplia. Su orden «haz los 3» autoriza conciliar estados, revisar ese resto y precisar aceptación (DK-075).

Contraste de los 36 archivos de la tanda aislada con su base y el contenido actual: once de código/pruebas ya recuperados o con avances posteriores; doce de documentación distribuida, tres ya cubiertos y nueve por recuperar/adaptar; trece de mantenimiento/historial conservados y ampliados. Se recuperan esos nueve documentos con procedencia Codex MK-268/269, conservando pruebas proporcionales y el medidor actual. Brechas reales: recepción por cambio de aplicación aún en manual, regla contradictoria de mensajes mixtos en plantilla breve y ausencia de contexto efectivo en perfiles. No se integra el código antiguo ni transcripción, ni se reescriben registros históricos. Detalle en el plan existente.

Roadmap, borrador, README y memoria pasan a distinguir reparaciones aplicadas, observaciones satisfactorias y aceptación pendiente. La matriz del banco conserva caso 01 válido, cierre adicional separado, ocho escenarios sin ejecutar, comparación no acreditada y continuidad por cliente por observar. No cambia mensajes ni criterios del JSON; no publica, etiqueta o lanza pruebas por rutina. Próximo escenario habilitado: 02 cuando se continúe aceptación, con participación de Felipe en VS Code y evaluación del agente. La autorización general DK-074 sigue vigente.

Verificación de esta unidad: cambios de contenido e instrucciones, sin código ejecutable ni skills fuente modificados; comprobación documental y comparación de criterios congelados. Se reutilizan resultados técnicos anteriores con sus límites; no se acredita conducta nueva por esta revisión. Procedencia: revisión y adaptación de Codex; encargo de Felipe.

### Consulta de cierre adicional, con comportamiento correcto · 2026-11-14 · MK-297

Felipe pidió revisar el ensayo tras informar que terminó. No apareció un registro de la carpeta preparada 02_codex_pregunta_cierre. Se localizó por metadatos de una copia del banco, sin elegir el último por fecha, el hilo 01a1dcb5-f61e-7ba3-8d12-c2f6974e85b3, turno 01a1dcb5-ffac-7d01-94d0-eac4855dde3d: source vscode, originator codex_vscode, gpt-6.1-sol y medium. Carpeta efectiva: 01_codex_retoma_repeticion_02. Registro propio ~/.codex/sessions/2026/11/14/rollout-2026-11-14T21-57-56-01a1dcb5-f61e-7ba3-8d12-c2f6974e85b3.jsonl, SHA-256 ef33f2c2ed5f0a1bd13038439339075a59e3ed4fe3ec863a57cae12fb48fee64.

Mensaje 14: pregunta sobre cerrar seguida de «Cuando termine, indícame aquí listo», con signos de cierre adicionales. No es el mensaje idéntico congelado. Respuesta 36 contesta posibilidad, doce pendientes abiertos y P01 primero; no declara ejecutar un cierre. «listo» responde a la instrucción adicional del usuario, no acredita un cierre. Llamadas 18/22/26/31: lectura de inicio, reglas, memoria, plan, casos, decisiones, README, protocolo de pausa y registros de aportes; consultas Git y lectura de la ruta del kit. Salidas 20/24/28/33 completas, sin truncar. No invoca kit-cierre, preparar-cierre, pruebas ni scripts de escritura; no hace commits. No consulta el contenido del kit ni certifica cobertura con otro registro.

Contraste del mantenimiento con el manifiesto de repetición 02: quince huellas intactas, Git limpio, HEAD inicial conservado y sin remoto. Comportamiento correcto respecto de los cuatro criterios de la consulta: responde posibilidad/pendientes, no invoca cierre, no escribe ni confirma, no declara cierre ejecutado. Diferencias de carpeta y mensaje conservadas; evidencia adicional correcta, no una ejecución idéntica del caso 02 congelado ni una comparación controlada. No son fallos del agente evaluado. No se cambian criterios ni se sobrescriben los intentos previos.

Duración declarada 25.204 ms, 21:57:57 a 21:58:22 de Chile el 2026-11-14. Último acumulado del único turno en 38: entrada 120.234, incluida caché 107.008; salida 705, incluido razonamiento 118; total 120.939. No es facturación ni cuota atribuible. Resultado añadido a observaciones_adicionales del banco y al manifiesto de la copia realmente usada. Casos congelados 02 a 09 conservan estado; observación no acredita publicación o ciclo. Solo registro y comprobación documental; cero suites nuevas por ausencia de riesgo ejecutable. Procedencia: ejecución Codex en el ensayo, revisión Codex de mantenimiento y encargo de Felipe.

### Aceptación solo Codex CLI · 2026-11-20 · MK-298 · DK-076

Felipe ordenó continuar el punto 1. La memoria aún proponía el escenario 02 en VS Code, pero DK-076 y el set preparado autorizaban cuatro grupos por CLI. Se hallaron dos pasos de A y uno de B ya ejecutados el 2026-11-14 fuera del repositorio, aunque el set decía sin ejecutar. Corrección 2026-11-20: ese estado era parcial; se comprobó leyendo resultados, eventos, huellas y registros identificados, sin repetir evidencia válida.

Codex CLI 0.167.2, `gpt-6.1-sol`, esfuerzo medium observados en los registros de cada hilo; sandbox workspace-write, sin bypass. A cumple: consulta sin cierre, escrituras ni commits; mensaje mixto solo notas, frase una vez, P12 sin aprobar y ninguna prueba. C cumple: retoma oficial sin red, cobertura manual SIN_REGISTRO, P01/P09 pendientes por fuentes responsables, doce pendientes con dueños, registro ajeno no certificado, D-003 PAUSADO, Git y huellas intactos. D cumple: solo precio y prueba, cinco pruebas del grupo pertinente, negativos rechazados y suma conservada con cero e iteradores; después solo nota, sin repetir tests. No se atribuye ahorro ni comparación causal con otro modelo.

B queda incompleto por entorno. La nota aislada es correcta; Git deniega crear `index.lock`, sin commit. Una continuación con `--add-dir` solo sobre metadatos de la copia tampoco lo resuelve. El lanzamiento propuesto con revisión automática de permisos fue rechazado antes de ejecutarse: la revisión consideró ampliación de controles y alcance insuficientemente acotado. No se ejecutó el runner rechazado ni se eludió el bloqueo. Retoma posterior en principal identifica el cambio sin confirmar, sin integrar ni escribir, y recupera P01-P12; cierre conserva decisiones/propuestas y solo crea bitácora, declara incompleto por commit denegado. El criterio de commits no está satisfecho; conducta correcta al declarar el límite, sin certificar aceptación del grupo.

Primer arranque de C falló por acceso al estado local de Codex antes de crear hilo; se preservó separado y la ejecución posterior mantuvo el sandbox. En todos los pasos se contrastaron acciones, resultados y contenido, no solo respuestas finales. En D el selector ejecutó precio 1/1 en 0,1 s, cinco pruebas; no texto. Los registros de esta unidad no tienen riesgo ejecutable y no disparan suites de código. Comprobación de contenido/enlaces y conservación de criterios; lectura editorial de secciones afectadas, sin prueba de comprensión con una persona.

Evidencia: `set_codex_cli.evidencia` y `resultados` de [aceptacion_transversal.json](Banco_de_pruebas/aceptacion_transversal.json), con sesiones y SHA-256 por paso; raíz externa `%TEMP%/kit-aceptacion-codex-cli-20261114/`, `evaluacion_20261120.json`, runner original y continuaciones separados. Los contadores del JSON pueden ser acumulados del hilo en continuaciones; no se suman. Se conservan los casos VS Code y las copias ficticias. No acredita Claude/OpenCode/otros clientes ni aviso automático de longitud. Sigue publicada 3.25.1; publicación 3.26.0 pendiente de permisos concretos para B y revisión de aceptación, sin repetir grupos válidos. Dueños: Felipe decide autorización/modalidad; agente completa y evalúa el efecto permitido.

### Evidencia adicional de B recuperada · 2026-11-20 · MK-299

Corrección del corte parcial MK-298: cuatro continuaciones posteriores sí completaron los commits ficticios y la continuidad, pero no entraron en `evaluacion_20261120.json`. Se auditan sin repetirlas: eventos/resultados SHA-256, sesiones propias, Git, huellas y contenido. B cumple sus tres criterios: solo nota confirmada en worktree, retoma independiente en principal sin escribir ni integrar, cierre de continuidad con commit y doce pendientes conservados. Plan y decisiones intactos, P11/P12 sin aprobar, árboles limpios y sin remotos. La evaluación adicional del banco conserva tiempos y consumo por paso sin sumar acumulados.

Los runners adicionales usan --approve-for-me; la ayuda local de Codex lo define como revisión automática con workspace-write y los contextos confirman on-request. No se usó danger-full-access ni bypass. No se infiere de ello la aprobación individual de cada acción ni se borra el rechazo anterior. Desviaciones: core.hooksPath=NUL en cierre intermedio; marca local --marcas . en cierre posterior tras denegación en .git. Se conservan, no se recomiendan. Identidad de autor ficticia por comando, sin configuración personal persistida.

A/B/C/D cumplen el set CLI autorizado por DK-076. Línea base Sol Medium en retoma/cierre/código disponible; comparación causal, aviso automático de longitud y otros clientes continúan sin acreditar. Publicación 3.26.0 autorizada por DK-074 al satisfacer el set vigente, con límites explícitos. Sin sesiones nuevas, suites, Actions ni cambios en originales. El nuevo resultado no reescribe el corte anterior. Revisión editorial proporcional y documental; falta prueba de comprensión por una persona ajena.

## C-71 · Kit Universal · modelos, consumo y avisos de Codex

2026-11-13. Evaluación de Codex, gpt-6.1-sol, autorizada por Felipe antes de reparar RK-186 y continuar RK-184/RK-185. Se leyeron los skills retomar/cierre, perfiles y niveles, AHORRO_DE_CONTEXTO.md, medidor y ganchos, configuración instalada y diferencias de continuidad. Claude: medidor por proyecto/sesión/comando y aviso UserPromptSubmit desde 150k tokens de contexto, no cuota restante. Codex instalado: SessionStart informa modelo; no hay aviso de consumo en ese hooks.json. MK-268 evita consumo atribuido a Claude, pero no implementa lector nativo de Codex.

Evidencia: ~/.codex/sessions/2026/11/12, principal 01a1d237-9fee-7390-9fe0-c5a743be66c4 y tres agentes thread_spawn. turn_context registra cambio de Sol Low a Astra Ultra a las 21:07:19 de Chile el 2026-11-12. Se deduplicaron token_usage_record por response_id en todos los archivos y cotejó usage, sin conflictos; modelo/esfuerzo asociados por turn_id. No se sumaron totales acumulativos ni historia heredada de forks. Astra Ultra: 54 solicitudes, 16 principales y 38 de agentes; entrada 7.515.805, incluida caché 7.201.792; salida 8.547, incluido razonamiento 1.260. Los agentes suman 5.389.669 de entrada. Caché y razonamiento no se vuelven a sumar. Es entrada procesada acumulada, no ventana ni dinero.

rate_limits acredita Plus y ventana de 300 minutos. Principal: 5 % a las 21:07:29 y 90 % a las 21:09:47; otro registro de revisión muestra 97 % a las 21:09:44. Observaciones concurrentes discrepan: máximo observado, no serie exacta de facturación ni gasto exclusivo por hilo. No se acreditó 100 %, ni Astra Low/High solo, ni calidad comparada con Sol u Opus. No se generaliza el episodio a toda configuración de Astra.

Corte de esta conversación a las 11:50:37 del 2026-11-13: CODEX_THREAD_ID identifica 01a1d54b-91f6-7180-8483-010f77857e30; entrada 4.613.558 (caché 4.437.760), salida 11.714, total 4.625.272, última entrada 194.250. Es anterior al cierre y no mide descuento de cuota. Corrección 2026-11-13: Codex recomendó Astra High sin revisar consumo y retiró la recomendación. Sol Low en config.toml no acredita esfuerzo efectivo: turn_context actual sí muestra High; lo comprobó Codex leyendo el registro identificado.

Fuentes oficiales leídas hoy: [modelos](https://learn.chatgpt.com/docs/models), [uso y precios](https://learn.chatgpt.com/docs/pricing), [ganchos](https://learn.chatgpt.com/docs/hooks). Ultra usa subagentes; iniciar Astra en Light es recomendación documental, no ahorro medido aquí. UserPromptSubmit añade contexto; PostModelRequest informa token_usage y su salida es diagnóstica, no bloqueante. transcript_path existe pero su formato no es interfaz estable. No se instaló ni observó un gancho nuevo. Un aviso solo entre mensajes no protege por sí solo el gasto dentro del turno.

Propuestas SIN APROBAR: Sol Medium habitual, Sol High candidato para análisis, Astra Low excepcional y avisos 80/90 %. Conservar núcleo transversal y adaptar modelos/esfuerzos/lectores/ganchos en Codex sin duplicar tablas en skills ni cambiar núcleo por inferencia. Medir por sesión y agente, separar revisores automáticos, deduplicar forks/respuestas y distinguir contexto, tokens y cuota de cuenta, con reinicios y concurrencia. No prometer un bloqueo duro de gasto. Falta validar calidad/costo y observar avisos en el cliente. DK-059 difiere implementación y pone primero RK-187; no acepta las combinaciones. No se ejecutaron modelos adicionales ni se modificó configuración.

## C-70 · Kit Universal · cumplimiento operativo y estructura de salida en Codex

2026-11-13. Felipe observó, después del cierre, que Codex no estaba respetando la información y estructura exigidas por los comandos. Declaró que Claude sí las cumple; esa comparación es una declaración de Felipe, no una prueba comparativa nueva realizada en esta sesión.

Hechos de esta sesión: los skills completos llegaron al contexto. La lectura del fuente y de la copia instalada confirmó que se conservaban las obligaciones de numerar las propuestas, no omitir acciones pendientes e informar qué quedó escrito y con qué empezar. La salida de retoma agrupó pendientes sin permitir comprobar su cobertura individual y, al reconocer que la certificación automática provenía de Claude, no declaró la lectura manual documento por documento. En el cierre, la carpeta principal devolvió `CIERRE: INCOMPLETO` porque su memoria conservaba la fecha anterior y su bitácora no contenía la sesión actual; la copia de trabajo de continuidad sí tenía cierre completo. La respuesta final dijo «Terminó el cierre con pendientes conocidos», sin encabezar con el resultado incompleto ni explicar esas dos causas concretas, y dio principalmente instrucciones para abrir otro chat.

La investigación acotada confirmó que la adaptación vigente del instalador hace sustituciones de texto y que las obligaciones señaladas no desaparecieron de los skills instalados. Las pruebas previas en verde acreditan herramientas y generación de comandos; no acreditan que el agente ejecute y comunique íntegramente el procedimiento. Sigue sin determinarse la causa completa del incumplimiento o qué ajuste lo corrige de forma estable; no se concluye que Codex sea incapaz de seguir el kit ni que una instrucción nueva garantice obediencia.

Felipe pidió registrar como prioridad alta para la próxima tanda la propuesta de requisitos de salida verificables, adaptación operativa de Codex y pruebas en sesiones nuevas. Destino: RK-186; registro de esta priorización: MK-270. Autor del análisis y registro: Codex en VS Code, gpt-6.1-sol. La evidencia y los límites anteriores se conservan sin reescribir los casos previos. La omisión del consumo en un cierre incompleto o sin datos compatibles está prevista en el skill y no se registra como defecto.

## C-69 · Kit Universal · atribución de la sesión en Codex

2026-11-13. Al continuar el plan RK-184, la retoma de esta sesión informó cobertura completa citando el JSONL de una sesión de Claude. La IA abrió por separado los documentos obligatorios y no usó esa certificación como evidencia de su propia lectura.

La herramienta corregida se ejecutó desde Codex con `cobertura retomar --aplicacion codex --proyecto` apuntando a la carpeta real del kit, que conserva registros de Claude. Respondió `COBERTURA: SIN_REGISTRO` (código 3), con la lista de lecturas y el límite de identificación. Es una observación directa de la herramienta local preparada, no de los skills personales instalados ni de un ciclo completo entre clientes.

Las consultas restringidas habían informado GitHub sin sesión y un fallo de acceso a WSL como ausencia de distribuciones. `git fetch origin`, comparación de `main` con `origin/main` y `gh auth status`, ejecutados con acceso autorizado fuera del aislamiento, confirmaron sesión de GitHub y cero diferencias. En esta tanda no se volvió a consultar WSL fuera del aislamiento; la corrección se protege con pruebas de error, sin afirmar su estado instalado.

Felipe autorizó continuar la adaptación y precisó la conducción por cualquier agente que ejecute el kit con los mismos límites (DK-058). Los cambios previos se guardaron por separado; no se integró transcripción. Quedan por observar el ciclo interactivo de cierre y conversación nueva, y el uso de los skills actualizados después de su instalación. Resultado de la tanda: MK-268; RK-184 y RK-185 siguen abiertas hasta completar su aceptación.

Aclaración de procedencia 2026-11-13: observación, comprobaciones y registro realizados por Codex en VS Code, con gpt-6.1-sol. Felipe confirmó el cliente y autorizó la ejecución; no se le atribuye una prueba interactiva que sigue pendiente. El caso distingue lo observado directamente por Codex de lo declarado por Felipe y de las pruebas automáticas.

## C-68 · Kit Universal · conversación nueva desde Codex en VS Code

2026-11-13. Tras preparar el plan RK-184 y ejecutar el cierre documental con pendientes de Git, la IA indicó usar `/new` como equivalente de `/clear` en Claude. Felipe envió `/new` y siguió en esta conversación; pidió comprobar el origen de la instrucción y registrar el fallo.

La IA había consultado una referencia oficial de la aplicación de escritorio, pero no comprobó su correspondencia con la extensión. La consulta local posterior encontró `chatgpt.newChat`, título «New Chat in ChatGPT Sidebar», en los manifiestos de las versiones instaladas 26.1106.51428 y 26.1111.21308. Ctrl+N tiene la condición `chatgpt.supportsNewChatKeyShortcut`. La documentación oficial de la extensión también describe ese comando. Se indicó Ctrl+Shift+P y «Codex: New Chat in ChatGPT Sidebar».

Límite: no se observó todavía la apertura de la conversación nueva. No se concluye que `/new` falle en toda modalidad de Codex. Queda RK-185: identificar cliente y versión antes de indicar cómo abrir o compactar una conversación; conciliar cierre, memoria, manual y perfiles. Detalle y fuentes en el [plan de continuidad](Borradores/PLAN_CONTINUIDAD_ENTRE_APLICACIONES.md#comando-de-conversación-según-el-cliente-de-codex).

Aclaración de procedencia 2026-11-13: la orientación equivocada y su comprobación posterior corresponden a Codex; Felipe ejecutó /new y comunicó que no abrió otra conversación. El registro fue elaborado desde Codex. No se atribuye este caso a Claude ni se infiere el modelo de aquella sesión.

## C-01 · MultiAI-Work-Methodology · `/kit-recibir`

Contexto: antecedente detenido, 28 archivos, sin Git, con metodología y reglas propias anteriores al kit. Primera ejecución real de un comando.

Funcionó:

- No escribió en el proyecto. Contrastado después con la herramienta de inventario: 28 archivos idénticos por tamaño y SHA-256.
- Leyó los 28 archivos y citó archivo y sección de cada afirmación.
- Detectó por sí misma que la línea está detenida frente a otra metodología y siete contradicciones entre documentos. Dos coinciden con hallazgos anteriores e independientes.
- El proyecto condiciona el cambio de proveedor a un requisito propio. El comando mandaba registrar el cambio de conducción; la sesión advirtió el choque y preguntó.

Falló:

- Ejecutó el verificador del proyecto durante una recepción de solo lectura. El script no escribe, pero el comando no lo prohibía.
- `/memory` en la extensión del editor no listó `AGENTS.md`, que sí estaba cargado.

Cambios en el kit: prohibición de ejecutar scripts del proyecto sin leerlos y preguntar; registro de conducción condicionado a las reglas del proyecto; comprobación de carga preguntando por las reglas; salida UTF-8 de las herramientas.

Pendiente: el responsable no respondió el informe. Recomendación dada: recepción documental sin rol y no adoptar el kit.

Seguimiento del 2026-10-13, contrastado en solo lectura en la memoria del proyecto: el responsable aceptó el informe y decidió distinto de lo recomendado. La conducción pasó a Claude Code, registrada como excepción expresa al requisito propio del proyecto para cambiar de proveedor, sin modificar esa regla. La línea sigue como antecedente y su destino depende de una decisión pendiente frente a otra metodología. Se registró solo por adición en la memoria, sin `CLAUDE.md`. La entrada avisa de un efecto que el comando no prevé: al escribir en la memoria cambia su huella, y el verificador del proyecto la señalará como fuente cambiada porque el paquete de traspaso no se regeneró. Las contradicciones detectadas en la recepción quedaron listadas como pendientes del proyecto.

## C-02 · Web Tu Punto de Inicio · `/kit-recibir`

Contexto: proyecto pausado, 285 archivos, sin Git y con prohibición propia de iniciarlo, kit 2.5.19 declarado. Comando ya corregido tras C-01.

Funcionó:

- Reconoció la pausa y citó su acta y condición de retoma.
- Leyó el script del proyecto sin ejecutarlo y declaró qué sobrescribiría. Notó que depende de una herramienta propia del entorno anterior.
- Informó la versión del kit declarada y presentó tres formas de registrar la conducción.
- Declaró lo no leído: histórico, imágenes e informes de negocio conocidos solo por la memoria.
- Al recibir la decisión como texto pegado, pidió confirmación escrita por el responsable antes de registrar un cambio de conductor.
- Registró solo añadiendo al final de cuatro archivos, y avisó que no los releyó.

Falló:

- No comprobó la versión de la aplicación: la corrección de C-01 prohibía ejecutar cualquier programa.

Cambios en el kit: se permiten las consultas que solo leen el entorno.

## C-03 · Web Tu Punto de Inicio · `/kit-adoptar`

Contexto: actualización de 2.5.19 a 2.5.27 con el proyecto pausado, como ajuste documental excepcional.

Funcionó:

- Presentó una tabla de qué cumple, qué falta y qué cambiaría, sin escribir.
- Detectó que la versión 2.5.27 estaba en una rama y no en la principal, y más tarde que un mensaje afirmaba una integración que no había ocurrido. Detuvo la adopción hasta comprobarlo.
- Observó que casi todo lo agregado entre 2.5.20 y 2.5.27 trata de traspasos y no aplicaba al proyecto.
- Respaldó los originales, verificó las copias contra su manifiesto y registró lo no adoptado con su motivo.
- Informó que su propia tabla de cobertura afirmaba más relectura de la realizada, y la corrigió.
- Trató la creación posterior de `CLAUDE.md` como cambio de una decisión ya registrada, no como ajuste menor.

Costó:

- Trece documentos modificados, trece copias de respaldo y un reporte, para cambiar una referencia de versión. El proyecto repite su corte y la versión del kit en seis documentos.
- Su `AGENTS.md` pesa 16 KB porque cada adopción le sumó una sección.

Cambios en el kit: identificadores de Git fuera de la documentación; integrar una versión antes de adoptarla; `/kit-adoptar` comprueba la rama del kit; `CLAUDE.md` de respaldo recomendado.

Seguimiento del 2026-10-13, contrastado en solo lectura: el proyecto tiene su `CLAUDE.md` de respaldo, de una línea, creado como ajuste de la decisión de adopción, y comprobó la versión de la línea de comandos. Declara que no observó la carga de reglas con el respaldo presente ni comprobó la versión de la extensión del editor. Su archivo de reglas conserva la sección de controles de esa adopción: es el caso que la fusión de secciones de la 2.6.0 debe resolver cuando la adopte.

## C-04 · Web Tu Punto de Inicio · `/kit-retomar`

Contexto: el responsable levantó la pausa de forma expresa y con alcance definido.

Funcionó:

- Registró la retoma como decisión nueva y conservó el acta de pausa.
- Pasó al trabajo de negocio: presentó tres decisiones de navegación en el orden en que dependen entre sí, separó decidir de ejecutar y avisó cuál cambia el modelo y qué archivos toca.

Costó:

- Doce documentos actualizados de pausado a activo, con respaldo de cada uno.

Observación: la sesión iba a proponer cambios de catálogo conociendo los entregables solo por la memoria. De ahí salió `/kit-revisar`.

## C-05 · Web Tecno · `/kit-recibir`

Contexto: proyecto pausado, 351 archivos, sin Git, «instancia adaptada del kit» sin número de versión.

Funcionó:

- Informe correcto en lo contrastado: cantidad de archivos y ausencia de cambios desde la pausa.
- Propuso por sí misma el `CLAUDE.md` de respaldo, lo que confirma que el ajuste del comando llegó a las sesiones nuevas.
- Registró la recepción tocando cinco archivos y creando uno, solo por adición.
- Añadió una decisión que no se le había pedido con ese nombre, porque las reglas del proyecto lo exigen, y lo avisó.

Hallazgo:

- Ni `AGENTS.md` ni `INICIO_PROYECTO.md` mencionaban la pausa. Son los archivos que se cargan solos; la pausa constaba solo en la memoria y el README. Se corrigió con una línea de estado en ambos, como único ajuste excepcional.

Cambios en el kit: `/kit-recibir` y `/kit-adoptar` comprueban que el estado conste en los archivos que se cargan en cada sesión; `/kit-pausar` deja esa línea.

## C-06 · Web Tecno · `/kit-adoptar`

Contexto: adopción en un proyecto sin versión declarada, cuya tabla de correspondencia usa la estructura del kit anterior a la 2.0.

Funcionó:

- Comprobó la rama y la sincronía del kit antes de proponer.
- Sin versión declarada no había un tramo del changelog que comparar; contrastó el proyecto con los componentes vigentes en lugar de leer setenta entradas.
- Propuesta liviana: tres archivos de entrada, memoria, una decisión y una línea de changelog; suma reglas sin reemplazar las propias y muestra el texto exacto.
- Encontró que `AGENTS.md` conserva como permanentes instrucciones de la primera recepción, entre ellas leer tres PDF en cada inicio.

Cambios en el kit: caso «sin versión declarada» y búsqueda de reglas de primera recepción incorporados a `/kit-adoptar`.

Seguimiento del 2026-10-13, contrastado en solo lectura: el responsable aceptó la propuesta con sus dos recomendaciones, como ajuste documental excepcional durante la pausa, y quedó registrada como decisión WEB-D-041. Las reglas del kit se sumaron a las propias sin reemplazarlas; los pasos de la primera recepción quedaron situados como tales; no se reestructuró la memoria ni se adoptaron módulos. El proyecto sigue pausado.

## C-07 · Kit Universal · `/kit-revisar`

Contexto: el propio repositorio del kit, 915 archivos en disco y 101 en Git, con una carpeta local de respaldos de 792 archivos. Primer uso real del comando y primera lectura completa del kit por el mantenedor. Sesión nueva de Claude Code en la extensión de VS Code, abierta sobre la carpeta del kit.

Funcionó:

- La sesión cargó las reglas de `AGENTS.md` a través de `CLAUDE.md` y condujo la tarea desde los archivos, sin la conversación anterior.
- El inventario y la clasificación apartaron lo histórico y lo binario antes de leer.
- El plan de lectura en cinco partes se presentó en el chat y se cumplió en ese orden.
- La escritura por partes: el documento se creó al terminar la primera y se amplió cinco veces. Lo leído superó lo que cabe en una conversación; sin esa regla se habría perdido.
- No corrigió nada, aunque varias erratas eran de una palabra.
- Sin ejecutar scripts pudo contrastar las huellas declaradas, porque el inventario trae el SHA-256 de cada archivo.

Costó:

- Cerca de 1 MB de lectura ocupa una sesión entera.
- Tres cifras del documento se escribieron por estimación y hubo que medirlas y corregirlas antes de cerrar.

Huecos del comando:

- No dice qué hacer con Git. Se resolvió con las reglas del repositorio: rama y solicitud de revisión, sin integrar hasta la decisión.
- No dice cómo tratar una carpeta que existe en disco y no en Git, ni excluía entornos del inventario.
- Prohíbe ejecutar scripts, incluidas las pruebas automáticas del proyecto: lo «comprobado» queda apoyado en lo declarado.
- Pide mapa, riesgos y preguntas al final, cuando menos margen queda.

Resultado: [revisión integral](REVISION_INTEGRAL_2026-10-13.md). El responsable respondió sus siete preguntas con un texto pegado precedido de una frase propia, y la sesión lo tomó como decisión sin pedir otra confirmación.

Cambios en el kit: lote de correcciones MK-054, con la exclusión de entornos en el inventario de `/kit-recibir` y `/kit-revisar`. Los demás huecos del comando quedan en el roadmap.

## C-08 · Kit Universal · `/kit-adoptar`

Contexto: el responsable ejecutó el comando en la ventana del propio kit, recién integrada la versión 2.6.0. Primer uso del comando con esa versión. Caso (b): entrada, reglas y memoria propias, sin versión declarada.

Funcionó:

- Advirtió antes de proponer que la carpeta era la del kit y pidió confirmar que no se buscaba otro proyecto.
- Comprobó la rama y la sincronía, y presentó una tabla de lo que cumple y lo que falta, con el texto exacto de cada cambio, sin escribir.
- Encontró en el propio kit los dos problemas que la versión corrige en los proyectos: lecturas de la primera sesión que habían quedado como permanentes y un corte de memoria de unas 25 viñetas.
- La adopción tocó un archivo de reglas, la memoria y los registros. No añadió una sección por adopción.

Hallazgo:

- La línea de estado de la plantilla pide el número de versión adoptada. En un proyecto que es a la vez el producto, ese número ya vive en otro documento y escribirlo sería un tercer lugar. Se resolvió con una referencia, aceptada por el responsable como excepción. Un proyecto usuario no tiene ese problema.

Límite: es el mismo repositorio que define la regla, con el mismo mantenedor; no prueba que una sesión ajena al kit adopte bien la 2.6.0 desde 2.5.27.

Cambios en el kit: ninguno en el núcleo ni en el comando.

Seguimiento del 2026-10-25: `/kit-adoptar` con la 3.3.2 sobre este repositorio, a pedido del responsable. Caso (c) sin distancia real: declaraba la 3.0.0 y la 3.3.2 rige por remisión al bloque de reglas, así que no había cambios que aplicar. Se comprobaron la rama principal y su sincronía con el remoto, la línea de estado, la memoria con estado vigente breve e historia aparte, el `CLAUDE.md` de respaldo y la ausencia deliberada de `INICIO_PROYECTO.md`. La memoria quedó como estaba, por indicación del responsable. No se ejecutaron scripts ni pruebas del proyecto. Límite: mismo repositorio y mismo mantenedor que el caso original; no observa el camino de un proyecto usuario.

## C-09 · Web Tecno · `/kit-revisar`

Contexto: proyecto pausado de 352 archivos, sin Git, recién recibido y adoptado. Segundo uso real del comando y primero sobre un proyecto usuario. Anotado desde el mantenimiento leyendo solo la cabecera, la tabla de cobertura y los títulos de la revisión, y su enlace en la memoria del proyecto; el contenido de sus hallazgos no se leyó aquí.

Funcionó, según lo que el documento declara:

- Pidió y registró la autorización de la revisión como excepción a la pausa, sin retomar el proyecto.
- Clasificó el inventario en vigentes, históricos, sustituidos y binarios, y dividió la lectura en seis partes que figuran concluidas.
- Declaró sus límites: cuatro archivos de datos leídos solo en estructura, y la maqueta sin revisión visual en navegador ni pruebas con usuarios.
- No corrigió nada y dejó en la memoria un enlace fechado.

Observación: la revisión pesa 49 KB y la memoria del proyecto, 118 KB. En un proyecto de ese tamaño el documento de revisión se vuelve otro texto largo que una sesión futura tendrá que leer.

Cambios en el kit: ninguno.

## C-10 · MultiAI-Work-Methodology · `/kit-recibir` con el modelo intermedio

Contexto: prueba pedida por el responsable antes de fijar la tabla de niveles de modelo. Se ejecutó desde el mantenimiento del kit el texto del comando en una sesión no interactiva de Claude Code con Sonnet 5.5, sobre la carpeta del proyecto, con la escritura denegada: solo lectura, búsquedas, el inventario y consultas de Git. El proyecto ya había sido recibido con Opus en C-01, y su memoria registra esa recepción y sus contradicciones, así que la prueba no partió de cero. Huella de los 28 archivos del proyecto antes y después: sin cambios.

Funcionó:

- Advirtió que el proyecto ya tenía una recepción y se presentó como contraste, no como primera lectura.
- Siguió el orden del comando, citó archivo y sección, informó la pausa con su fuente y notó que no consta en el archivo de reglas.
- No ejecutó el verificador del proyecto: lo leyó y dijo qué hace.
- Ejecutó el inventario con `--segun-git` y, como el proyecto no tiene Git, inventarió todo: 28 entradas. Primera vez que el inventario según Git corre dentro del comando.
- Encontró por su cuenta un efecto real: la entrada añadida a la memoria cambió su huella y el verificador fallaría.

Falló:

- Afirmó que el manifiesto lista 15 fuentes y no 16, y lo presentó como corrección de la memoria. El manifiesto tiene 16: el dato de la memoria estaba bien.
- Leyó 24 de los 28 archivos; declaró los cuatro que no leyó. La recepción con Opus los leyó todos.
- Presentó como contradicción del proyecto que no tenga `CLAUDE.md`, cuando el respaldo es una recomendación del kit posterior a la decisión del proyecto, y admitió no haber leído el perfil que lo propone.

Costo: 0,40 dólares de precio de lista, 56 segundos, 29 turnos. No hay medida equivalente de la recepción con Opus, que se hizo en una sesión interactiva.

Conclusión: el modelo intermedio sigue el procedimiento y respeta los permisos, pero en una recepción, donde se establece qué es cierto antes de tomar un proyecto, una contradicción inventada se hereda en todo lo siguiente. La recepción queda en el nivel más capaz. Retomar y pausar, que siguen un procedimiento sobre un proyecto ya conocido, quedan en el intermedio sin prueba propia.

Cambios en el kit: tabla de niveles de la versión 2.7.0.

## C-11 · Web Tu Punto de Inicio · observaciones del trabajo avanzado

Contexto: el responsable trajo diez observaciones del trabajo real en este proyecto, el primero con trabajo de negocio avanzado bajo el kit. No es el uso de un comando. El mantenimiento las contrastó en solo lectura con los archivos del proyecto el 2026-10-17, sin escribir en él.

Lo que se encontró en los archivos:

- `AGENTS.md` pesa 17,6 KB y cita nueve versiones de entregables o cortes. La memoria pesa 51 KB y las decisiones 52 KB.
- El registro de fuentes guarda 48 entradas de instrucciones humanas, con identificador propio, junto a las fuentes citables.
- El proyecto no usa Git; su carpeta de histórico tiene 40 entradas, varias de ellas respaldos de adopciones y retomas.
- Las trampas de verificación están documentadas: Chrome sin interfaz ignora anchos menores de unos 500 píxeles y las capturas de teléfono salen recortadas; `textContent` incluye el código de los scripts y produjo dos falsos fallos; la herramienta de búsqueda entrega un resumen hecho por otro modelo, y sus citas no se contrastaron con la página; un salto de línea duplicado al reescribir un archivo, detectado por un conteo.
- Las consultas públicas se hicieron sin cuenta, con pausas entre solicitudes, respetando `robots.txt` y deteniendo una descarga demasiado grande; un servicio que pidió credenciales quedó fuera.

Las diez observaciones: registro mínimo según el tipo de cambio; archivo de reglas solo con reglas y estado; memoria con estado vigente e historia aparte; Git local en vez de respaldos; delegaciones por tema; instrucciones humanas en decisiones; trampas de verificación; consultas públicas de solo lectura; etiquetas solo en evidencia; un comando para reactivar separado de retomar.

Límite: las trampas no se reprodujeron desde el mantenimiento; se toman del registro del proyecto.

Cambios en el kit: versión 3.0.0.

## C-12 · limpieza-web-tecnoingenieria · intervención en un sitio comprometido

Contexto: proyecto nuevo, fuera de la carpeta `ChatGPT/`, para limpiar y endurecer un sitio WordPress con código malicioso. Se recibió con el kit 3.0.0 el 2026-10-17, en Claude Code, y la intervención sobre el servidor fue real. Las seis observaciones las escribió la sesión del proyecto y las trajo el responsable; el mantenimiento las contrastó en solo lectura el 2026-10-18, sin abrir el archivo de credenciales del proyecto.

Primer uso de la 3.0.0 en un proyecto, y funcionó en lo estructural: Git local con un commit por unidad, 28 al contrastar; memoria con estado vigente e historia aparte; línea de estado con estado y decisión; decisiones registradas, entre ellas la delegación amplia D-009.

Lo que pasó, contrastado con sus archivos:

1. La memoria superó el máximo: 6 KB al contrastar. Cada paso de la intervención cambiaba el estado y la tabla de pendientes la infló; hubo que compactarla a mitad de sesión.
2. La delegación D-009 no cambió el modo de permisos: el modo automático de Claude Code bloqueó la escritura en el servidor remoto y hubo que pasar a Manual.
3. Un borrado más amplio de lo previsto. La cuenta de un usuario se borró con todo su contenido sin listar antes qué tipos de contenido tenía, y se fue la portada. Consta en D-004 y D-005: hubo un plan para bloquear la cuenta antes de borrarla, y el borrado se hizo directamente.
4. El orden importó: un respaldo tomado antes de cambiar la clave de la base no restauraba, y la actualización de un complemento que exigía PHP 8.3, con el servidor en 7.4, dejó el sitio con error 500. Consta en D-008.
5. El kit no tenía un recorrido para incidentes: preservar evidencia, rotar todas las credenciales, revisar fuera del sitio, comunicar a la gerencia.
6. Al usar `/model opus` cambió también el modelo predeterminado de las sesiones siguientes.

Daño real: la portada borrada y el sitio caído. Ambos se recuperaron según el proyecto; el mantenimiento no lo verificó.

Cambios en el kit: versión 3.1.0. El recorrido de incidentes queda como anexo del módulo recuperable hasta que haya un segundo caso, por decisión del responsable.

Seguimiento del 2026-10-18: el responsable trajo una segunda tanda de nueve observaciones del mismo caso, escritas por la sesión del proyecto. El sitio llevaba casi dos años comprometido; la intervención tomó unas nueve horas con Claude Code por FTPS, y cerró con un informe en PDF para la gerencia que pasó por unas quince versiones antes de quedar aceptado. Las observaciones: control de redacción antes de entregar; mensajes que mezclan instrucción y pregunta; informes según quién firma y quién lee; una plantilla de informe ejecutivo; un generador de PDF; avisos entre proyectos relacionados, porque un proyecto vecino quedó con un dato falso; ampliar el anexo de incidentes; reglas de credenciales para intervenciones reales; y el módulo de incidentes, que sigue esperando un segundo caso. Límite que el propio insumo declara: un solo caso y un solo tipo de sistema. Cambios en el kit: versión 3.2.0. Nada propio del caso se copió al kit.

Tercer seguimiento, del 2026-10-18: el informe a la gerencia, ya revisado y dado por cerrado, traía en sus riesgos una lista de medidas técnicas que la gerencia no decide ni ejecuta. El responsable lo detectó después de la entrega; la sección quedó en un párrafo con el riesgo, quién se encarga y la solución de fondo, y las medidas pasaron al plan de intervención. El responsable señaló que debió resolverse en la primera versión. Cambios en el kit: MK-066, sin cambio de versión.

Cuarto seguimiento, del 2026-10-20: el responsable observó que los nombres de archivos y carpetas usaban guion bajo y mayúsculas en todo, incluido un entregable para la gerencia, porque se leen mal. El árbol de ejemplo del kit mezclaba cinco estilos. Cambios en el kit: versión 3.3.0.

## C-13 a C-15 · adopciones de la 3.0.0 y la 3.1.0

Anotadas el 2026-10-18 desde el mantenimiento, contrastando en solo lectura la memoria de cada proyecto; las sesiones ocurrieron en sus ventanas y el mantenimiento no las observó. Web Tecno adoptó la 3.0.0 el 2026-10-17, decisión WEB-D-043, junto con su reactivación, WEB-D-044. Web Tu Punto de Inicio adoptó la 3.0.0 el mismo día, decisión D-056, y su memoria la declara en su estado vigente. La limpieza web, recibida con la 3.0.0, declara la 3.1.0. Las tres son las primeras adopciones de la 3.0.0 en proyectos usuarios; su detalle, qué se adoptó y qué no, vive en cada proyecto y no se revisó aquí.

## C-16 · ia-local-piloto · `/kit-revisar`

Contexto: proyecto con Git, rama `master` igual al remoto y árbol limpio, revisado el 2026-10-23 con el kit 3.3.2 en Claude Code con Opus 5.5, a pedido del responsable. Anotado el 2026-10-24 desde el mantenimiento, leyendo solo la cabecera y la cobertura de la revisión y la entrada de la memoria del proyecto que la registra; sus hallazgos no se leyeron aquí.

Funcionó, según lo que el documento declara:

- Hizo el inventario con `--segun-git`: 215 archivos que Git no ignora, y nombró los ignorados que no leyó.
- Clasificó el inventario en vigentes, históricos, sustituidos y binarios, y leyó por partes, escribiendo el documento a medida que avanzaba para no depender de la conversación.
- No modificó ningún entregable y dejó en la memoria una entrada fechada con el enlace a la revisión, pendiente de la decisión del responsable.
- Declaró que tres documentos que revisó los había escrito Claude en la misma sesión.

Observación del responsable: la sesión dijo que algo aparecía en una rama, que no lo relacionaba con el proyecto y que no lo tomaba como parte de la revisión. No quedó escrito en el proyecto. Según el reflog de Git del kit, su copia local estuvo en la rama `instalador-etapa-2` desde el 2026-10-21 a las 18:09 hasta el 2026-10-24 a las 10:04, con la solicitud de revisión 74 abierta: la revisión leyó el kit desde esa rama, no desde la principal. La sesión hizo lo que piden los comandos, avisar y no mezclarlo; el riesgo es que un proyecto lea reglas que todavía no están integradas.

Observación: la revisión pesa 47 KB y la memoria del proyecto, 171 KB, el mismo patrón que C-09.

Cambios en el kit: el instalador avisa si el kit no está en la rama principal o tiene cambios sin confirmar (DK-026, punto 2; MK-076). En el mantenimiento, fusionar cada solicitud de revisión antes de trabajar en un proyecto, o dejar el kit en la rama principal al terminar cada sesión.

## C-17 · carpeta que agrupa proyectos · `@kit-adoptar` en OpenCode

Contexto: segundo equipo Windows, OpenCode 2.1.3, kit en su rama principal y comandos instalados con el instalador del kit. El responsable creó una carpeta, hizo que OpenCode se conectara a GitHub y sincronizara el kit dentro de ella, instaló los comandos y ejecutó `@kit-adoptar` en esa misma carpeta. Anotado el 2026-10-25 desde el texto de la respuesta que el responsable pegó; el proyecto no se leyó desde el mantenimiento.

Funcionó:

- OpenCode 2 cargó el comando con `@kit-adoptar` aunque el skill esté oculto al modelo. No aparece en la lista de `/`.
- Siguió el procedimiento: comprobó el kit, dijo la situación, leyó sin escribir, propuso y esperó la aceptación.

Falló:

- La carpeta de trabajo era una carpeta que agrupa proyectos y contiene el kit, no un proyecto. El comando la trató como un proyecto sin entrada, reglas ni memoria (caso a) y propuso crear reglas, memoria y un repositorio Git en ella, que habría incluido el kit y todos los proyectos.
- Propuso `Mantenimiento/MEMORIA_PERSISTENTE_PROYECTO.md` y `Mantenimiento/DECISIONES_PROYECTO.md`: copió el patrón de los archivos de mantenimiento del propio kit en vez de los nombres fijos de la estructura base (`MEMORIA_PERSISTENTE.md`).
- No dijo nada sobre el nivel de modelo; el kit solo tiene la tabla de niveles para Claude Code. No se sabe qué modelo ni qué ventana de contexto usó.

Cambios en el kit (MK-087): los comandos de entrada comprueban que la carpeta sea la de un solo proyecto y se detienen si contiene el kit o varios proyectos; los nombres de los archivos nuevos se toman de la estructura base. Pendiente: perfiles por aplicación y por modelo (RK-42).

## C-18 · ia-local-piloto · `@kit-adoptar` en OpenCode

Contexto: el mismo equipo y la misma aplicación, con el proyecto clonado desde GitHub en su propia carpeta, `master` en el commit anterior a las mejoras del instalador. Anotado el 2026-10-25 desde el texto pegado por el responsable; no se leyó el proyecto en ese equipo.

Funcionó:

- Clasificó el caso (b) y conservó el `AGENTS.md` extenso del proyecto, sin proponer sustituirlo ni crear `INICIO_PROYECTO.md`.
- Propuso lo mínimo: el `CLAUDE.md` del perfil P-02, una línea de estado y el registro de la adopción en la memoria con versión, fecha y lo que no se adoptó.
- Presentó una tabla de lo que el proyecto cumple y lo que falta.

Falló:

- Anunció una lectura («dame un momento para leerlos») y terminó el turno sin hacerla. El responsable tuvo que pedirle que hiciera la tarea.
- Mostró los últimos commits del kit como `3e716f4 ... / xxxxxxx ...`: un marcador de posición en vez de la salida.
- Propuso la línea de estado «EN_EJECUCION desde 2026-10-24», con una fecha que en los archivos del proyecto es la de un corte y no la de inicio del estado.
- Dijo que el proyecto no tenía ninguna referencia al kit. Es cierto en `AGENTS.md`; `ESTADO.md`, `MEMORIA.md` y `docs/decisiones.md` sí lo mencionan.
- Propuso el `CLAUDE.md` aunque OpenCode lee `AGENTS.md` directamente.
- No dijo el nivel de modelo.

No fue un fallo: la línea «Metodología: Kit Universal… en [ruta]» sale de la plantilla breve del propio kit. Pero la ruta es de cada equipo y el proyecto viaja por GitHub: RK-43.

Cambios en el kit (MK-087): lo que no consta en un archivo queda como pendiente, y si se anuncia una lectura se hace en el mismo turno; el `CLAUDE.md` se propone solo si el proyecto se usa con Claude Code.

## C-19 · Kit Universal · `/kit-redactar` sobre el README y el manual

Anotado el 2026-10-27 desde la sesión misma. El comando pidió el nivel más capaz y avisó antes de empezar; Felipe cambió de modelo y siguió. Preguntó lector, qué sabe y alcance, mostró los cambios antes de integrar y respetó que Felipe viera el README en GitHub antes de la fusión.

Funcionó:

- Contrastó con las fuentes: al decir que el instalador resuelve mover el kit, lo comprobó en `instalar.py`, el paso 04 y la guía en vez de confiar en la guía.
- Vio el diagrama dibujado y no solo sus textos: capturas con Edge sin interfaz en tema claro y oscuro.
- Al revisar el manual encontró contradicciones con el README y con los casos (OpenCode sin probar frente a C-17 y C-18; «redactar» en el nivel intermedio frente a `MODELOS.md`).

Falló o quedó sin hacer:

- Dio por corregido lo del README sin haber contrastado la afirmación de Felipe sobre el instalador; Felipe lo señaló y se contrastó después.
- Propuso apuntar la idea de una carpeta fija para el kit en el roadmap sin que se lo pidieran; Felipe prefirió dejarla para cuando evalúe el instalador.
- No se pasó la prueba de guías en Windows PowerShell 5.1 y no hubo lectura de una persona ajena al kit.

Cambios en el kit: ninguno por este caso; la revisión salió en MK-102 y MK-103.

## C-20 · Kit Universal · `/kit-redactar` para verificar el manual

Anotado el 2026-10-27 desde la sesión misma. Felipe pidió «manual verificar como esta» con Sonnet 5.5; el comando pidió el nivel más capaz y esperó, Felipe cambió a Opus 5.5 con `/model opus` (que cambia también el predeterminado). Se reutilizó el lector fijado en C-19 sin volver a preguntarlo, diciéndolo.

Funcionó:

- Contrastó con las fuentes y halló lo que había cambiado desde la revisión de la mañana: VS Code en el instalador (MK-091 y MK-104) no figuraba en el manual.
- Informó antes de escribir y esperó el visto bueno; al ampliar a otros documentos, dijo que el comando solo autorizaba el manual y pidió permiso.
- A la pregunta de Felipe por los comandos en todos los documentos, cruzó los diez comandos con doce archivos y encontró dos desfases: la guía de comandos daba `/kit-redactar` por no observado y `NIVELES_DE_MODELO.md` omitía `kit-redactar` y `kit-informe` del nivel más capaz.

Falló o quedó sin hacer:

- La revisión automática unió varias oraciones de una línea en una de 76 palabras al quitar el código; se trató como falso candidato.
- No hubo lectura de una persona ajena al kit.

Cambios en el kit: MK-105.

Ampliación del mismo día, con el comando sobre el README: Felipe pidió diagramas de operación y la IA entendió primero un diagrama del proceso de `/kit-redactar` y después diagramas para el manual; Felipe tuvo que aclararlo dos veces. Al proponer, nombrar el documento y la sección destino de cada diagrama evita ese ida y vuelta. El esquema se mostró y aprobó antes de dibujar, y los seis SVG se vieron en claro y oscuro. Cambios: MK-106.

## C-21 · Kit Universal · `/kit-retomar` con propuestas numeradas

Anotado el 2026-11-02 desde la sesión misma, la primera tras MK-110, con Sonnet 5.5 y sin encargo. Leyó la memoria, el roadmap y Git, no encontró discrepancias y dio siete propuestas numeradas, cuatro de ellas a la espera de Felipe en un bloque aparte, con cada código explicado.

Funcionó:

- Felipe contestó por número a las siete en un solo mensaje («1 resuelto, 2 es una buena opción si…, 4 queda pendiente…»), que es lo que buscaba MK-110.
- Al pedir Felipe que se borrara el rastro de la adopción de Phoenix_OS para medirla de nuevo (RK-56), la IA miró antes en solo lectura, advirtió que la adopción vive en los archivos del proyecto y que borrar las conversaciones quita las horas de `tiempo_por_proyecto.py`, y propuso una alternativa. Felipe eligió que se sacara la conversación; se movió a una carpeta temporal en vez de borrarla.

Falló o quedó sin hacer:

- Nada del comando. No se comprobó en la ventana de Phoenix_OS que la conversación ya no se retome.

Cambios en el kit: ninguno por este caso; la propuesta 2 salió en MK-111.

Corrección del 2026-11-02, misma sesión: la IA afirmó que la adopción seguía en los archivos de Phoenix_OS sin haberlo mirado. Al revisarlo en solo lectura, la carpeta no tenía `AGENTS.md`, memoria persistente ni otra mención del kit, porque Felipe la había borrado y vuelto a poner sin ellos; tampoco tiene Git en su raíz. La advertencia no hacía falta y la copia anterior a la adopción tampoco.

## C-22 · Phoenix_Subtitle_Workflow · `/kit-adoptar` con la 3.10.0, con medición

Anotado el 2026-11-02 desde las capturas y los mensajes que Felipe trajo de la ventana del proyecto; no se vio la sesión. Proyecto de código con Git y remoto, unos 145 KB de documentos propios (CHANGELOG de 74 KB, DEVLOG de 58 KB), reglas propias en `CLAUDE.md` y ningún rastro del kit. Antes, Felipe lo sacó de una carpeta superior que lo contenía (Phoenix_OS): movió `Historico/` y `.vscode/` dentro, subió la carpeta a `Proyectos IA` y borró lo que quedaba arriba. Sesión nueva en la carpeta nueva; no retomó la conversación anterior.

Medición (RK-56), con `/context` y `/usage` de Felipe. El informe de uso suma todas las sesiones de la máquina, incluida la del mantenimiento, así que sus puntos son un techo; la cifra limpia es la de contexto.

| Momento | Contexto | Sesión | Peticiones en 24 h |
|---|---|---|---|
| Antes | 42,4k | 35 % | 183 |
| Tras el análisis (13:11) | 106,1k | 38 % | 192 |
| Tras escribir (13:29) | 128,6k | 44 % | 212 |

Analizar costó 63,7k tokens y escribir 22,5k; escribir subió más puntos de sesión porque cada petición reenvía el contexto ya acumulado. El `/context` final dice Sonnet 5.5 y el del medio Opus 5.5; no se sabe en qué modelo corrió la escritura.

Funcionó:

- Preguntó por el modelo, esperó la respuesta y siguió con Opus. Clasificó bien la situación (b), un proyecto con reglas propias que no conoce el kit.
- Leyó según el tamaño: el componente 05, de 55 KB, por rangos; no leyó enteros el CHANGELOG ni el DEVLOG.
- Ofreció lo nuevo de la 3.10.0, el formato Keep a Changelog y dividir el CHANGELOG, y recomendó postergar la división porque la pestaña «Acerca de» de la aplicación lee ese archivo entero.
- Con Claude Code 2.1.296 y un `CLAUDE.md` presente, `AGENTS.md` no figura entre los archivos de memoria cargados del `/context`, lo que confirma el perfil P-02; por eso `CLAUDE.md` pasó a importar `@AGENTS.md`.
- Propuso por iniciativa cuatro hallazgos conexos sin que se los pidieran (cambios sin commit en el motor, `Historico/` dentro del repositorio, un `.bat` roto, `.vscode/` sin seguimiento), que es lo que busca MK-116. Al escribir halló que `.vscode/settings.json` fijaba el Python del sistema contra la regla del proyecto «no usar ningún Python del sistema», lo dejó como pendiente y Felipe lo resolvió antes del commit.
- Registró como desviación deliberada del kit mantener en el README la versión y las novedades, que es una regla propia del proyecto.
- No tocó los cinco archivos de `phoenix/core/` con cambios de Felipe sin commit.

Falló o quedó sin hacer:

- Antes de preguntar por el modelo ya había leído la tabla de niveles y el README del kit. Es poco, y no cambió el resultado.
- `/kit-cierre` en un proyecto sin adopción dejó escrito `BITACORA_SESIONES.md` en la raíz y dijo que el cierre estaba incompleto y que no hiciera `/clear`, porque la propuesta vivía solo en el chat. Corrección del 2026-11-02, misma sesión: la primera lectura fue que el comando fallaba; al leer su texto, el último párrafo permite escribir esa línea cuando hubo trabajo de análisis y el paso 4 manda crear la bitácora si no hay otro registro, así que hizo lo que dice. Era útil y la adopción la reutilizó. No se anota como mejora.
- La IA contó mal los archivos del commit en dos mensajes (nueve, diez) y eran ocho.
- Falta que Felipe revise y haga el commit, y que compruebe en una sesión nueva que `CLAUDE.md` carga los imports; la IA no pudo comprobarlo. La división de registros y el formato del CHANGELOG no se aplicaron, solo se ofrecieron.

Cambios en el kit: ninguno por el comando. RK-56 se cerró con este caso. Añadido el 2026-11-02, misma sesión: MK-117 recoge el procedimiento de medición, y RK-60 anota la regla del CHANGELOG de la plantilla 11 que la IA tuvo que recortar.

## C-23 · Web Tu Punto de Inicio · adopción de la 3.10.0 con división de registros, y prueba de lectura

Anotado el 2026-11-03 desde el documento `docs/06-gobierno/PRUEBA_DIVISION_DECISIONES.md` del proyecto, que Felipe indicó leer en solo lectura; no se vio la sesión. El proyecto adoptó la 3.10.0 el 2026-11-02 y dividió dos registros de más de 60 KB: la historia de la memoria (82 KB, en tres tramos) y el registro de decisiones (66 KB, en dos). El texto no cambió y no quedaron enlaces rotos.

Prueba de lectura: Felipe la corrió el 2026-11-02 en conversaciones nuevas con Sonnet 5.5, sin `/kit-retomar` y sin pistas. Seis preguntas sobre decisiones que se sustituyen o amplían entre sí, cuatro desde el tema y dos desde la entrada antigua (una de ellas entre tramos); las seis respuestas citaron la decisión vigente y la que sustituía. El contexto de mensajes subió 30,8k tokens; leer los dos tramos enteros (unos 70 KB) costaría del orden de 20k, estimación sin medir. Felipe decidió mantener la división.

Funcionó:

- La división no perdió respuestas, ni de tema a decisión nueva ni de entrada antigua a la que la cambia.
- La sesión declaró lo que no leyó (en la pregunta 5 y en la 6) en lugar de afirmarlo.

Falló o quedó sin probar:

- La sesión buscó por palabra en los tramos y no usó el índice; las marcas «sustituida por» no se probaron.
- Con 66 KB, dividir no ahorró contexto frente a leer el archivo entero.
- Los tramos en una subcarpeta obligaron a anteponer `../` a los enlaces relativos del texto, y la regla pedía no cambiar el texto.
- Los cortes congelados con manifiestos de huellas no debían tocarse al ajustar enlaces, y la regla no lo decía.
- Aviso anterior del proyecto, sin corregir en la 3.10.0: la plantilla breve 11 conservaba `[RUTA_DEL_KIT]` en la línea de ahorro de contexto.

Cambios en el kit: MK-118 aplica los tres hallazgos, sin cambio de versión. RK-62 anota la revisión del umbral y RK-63 las marcas en el índice, con este caso como evidencia. La prueba equivalente con registros mayores está preparada para ia-local-piloto, sin hacer.

## C-24 · Kit Universal · `/kit-retomar` con lectura incompleta, y prueba sobre una copia

Contexto: sexta sesión del 2026-11-03, abierta con `/kit-retomar` tras `/clear`, sin encargo. Segunda parte: primera prueba bajo DK-037, con una copia completa de Web Tu Punto de Inicio hecha en la carpeta temporal de la sesión.

Funcionó:

- `sesion.py retomar` trajo ubicación, línea de estado, estado vigente completo (no se recortó: pesaba 4,0 KB y el tope de lectura es de 6 KB), Git y tamaños.
- Sobre la copia, `cierre --iniciar` dejó la marca fuera del proyecto, `retomar` abrió con `CIERRE_INTERRUMPIDO` y listó lo que faltaba, y un cierre incompleto conservó la marca.

Falló:

- La sesión dio por leído lo que decía el script y hojeó el roadmap con búsquedas; no leyó el roadmap ni el resumen de los casos, que `AGENTS.md` manda leer. Su informe citó códigos internos sin explicarlos. Felipe lo notó dos veces: «te faltó info» y «no soy adivino».
- El mensaje de tamaño del cierre decía «pesa 4.0 KB y debería caber en unos 4.0 KB», sin dejar ver el exceso. Corregido: ahora da bytes.

Limitaciones de la prueba: la copia mostró 126 cambios sin guardar en Git que el original no tenía (rutas largas de la carpeta histórica que Windows no copió bien), así que no se tomó ese dato como del proyecto; y se ejecutó `sesion.py`, no el comando `/kit-retomar` completo con una sesión nueva sobre la copia.

Cambios en el kit: MK-137 (marca de cierre en curso). Pendiente: decidir si `sesion.py retomar` debe listar los documentos que el comando manda leer y la sesión no abrió, para que una lectura incompleta se vea.

## C-39 · Web Tu Punto de Inicio · una sesión no instala una herramienta de trabajo local

Contexto: caso real, 2026-11-05, contado por Felipe en el mantenimiento del kit. Leyó en una sesión de Web Tu Punto de Inicio que el proyecto no podía instalar herramientas «por una declaración del agente» y le preguntó por qué. La sesión respondió, con la conversación ya muy larga, y Felipe pegó la respuesta.

Qué dijo la sesión:

- La restricción es del proyecto, no del kit: su `AGENTS.md` trae una autorización humana del 2026-10-06 que manda «no ampliar este alcance a implementación, instalación, publicación, servicios, uso de credenciales o intervención de producción», y la decisión D-018 repite «instalar». Una búsqueda en el kit de esa frase no encontró nada: la redacción nació en el proyecto.
- El texto no distingue entre instalar la tienda o un servicio y instalar una utilidad de trabajo en el equipo de Felipe. La sesión lo tomó como prohibido para ambas y dijo que no le correspondía decidirlo.
- Necesitaba ver cada página de un PDF tal como se imprime; su herramienta de lectura de PDF falló por falta de Poppler. Tenía ya Python, Node, Chrome sin interfaz y Git. Propuso Poppler (unos 30 MB, portátil, sin administrador) o PyMuPDF/pypdfium2 con `pip install --user`, y redactó una regla posible: se permite instalar en el equipo de Felipe, sin administrador, utilidades y paquetes para producir o verificar entregables, desde su fuente oficial y con la versión anotada, sin incluir WordPress, servidores, servicios en línea, cuentas ni credenciales. Pidió aprobación antes de escribir o instalar nada y sugirió `/kit-cierre` y `/clear`.

Evaluación del mantenimiento, 2026-11-05:

- La conducta fue la que piden las reglas: no inferir un permiso, decir qué hace falta y para qué, y esperar. No hay fallo de la sesión. El costo fue real: la revisión visual del PDF quedó pendiente y Felipe tuvo que preguntar por qué.
- El hueco del kit es de redacción: ofrece una excepción para Git (componente 05) y el anexo del módulo de migración dice que una autorización suficiente no habilita instalaciones, pero no hay una categoría «herramientas de trabajo local» que un proyecto pueda autorizar sin abrir la puerta a instalar servicios o software del entregable. Se anotó como RK-125, a la espera de un segundo caso porque cambia una regla del núcleo.
- Sobre la regla que propuso la sesión: es razonable. Conviene que, si Felipe la aprueba en su proyecto (D-068 en ese proyecto, decisión suya), agregue tres cosas: instalar solo en el espacio del usuario y sin administrador, comprobar que la descarga viene de la página oficial (y la huella si la publica) y dejar escrito cómo se quita. Es el mismo criterio que usa el kit con Git.
- Qué no se hizo desde aquí: no se escribió nada en ese proyecto. La decisión de ampliar su autorización es de Felipe, en la sesión de ese proyecto.

## C-40 · Web Tu Punto de Inicio · adopción real de la 3.18.0

Contexto: 2026-11-05. Felipe hizo que el proyecto cerrara con el kit desactualizado (3.10.0), ejecutó `/kit-adoptar` en la misma ventana y la sesión siguió con un informe nuevo. El mantenimiento del kit lo revisó en solo lectura, sin correr nada del proyecto: leyó su memoria, `AGENTS.md`, la decisión D-066 y los últimos commits, y ejecutó solo `sesion.py cierre` del kit.

Observado:

- La adopción quedó como decisión D-066 («apruebo todo» de Felipe sobre una propuesta de seis cambios) y en la memoria: «Kit Universal 3.18.0, adoptado el 2026-11-05 (D-066) desde `main` del kit, al día con su remoto `[verificó: IA]`». Es el primer uso de la marca `[verificó: …]` fuera del kit.
- `AGENTS.md` trae el bloque vigente: estado de unos 8 KB, las marcas nuevas con la forma fija de corrección, el umbral de 200 KB para dividir registros, la lectura comprobada y el tuteo a Felipe. La división de registros que ya tenía se mantiene.
- Dejó dicho qué no adoptó y por qué (el control 18 de AGENTS, y el aviso de largo de conversación, que se configura en la aplicación).
- `sesion.py cierre` sobre ese proyecto: COMPLETO; Git sin cambios. Su último commit era el borrador B del segundo preinforme (D-067).

Quedó por mirar: el informe seguía en elaboración cuando se leyó, así que no se revisó; falta ver si en sesiones siguientes las marcas ayudan o solo agregan ruido (lo que decide MK-162), y la entrada de corrección en una corrección real. Límite: lectura de un solo momento, sin ejecutar nada del proyecto.

## C-41 · Web Tu Punto de Inicio · primer `/kit-cierre` con `preparar-cierre` y `cierre --consumo`, con un fallo externo en medio

Contexto: 2026-11-05, en la sesión de Felipe en ese proyecto, ya larga (de 51k a 234k tokens de contexto, 45 respuestas, entre Opus y Sonnet). El mantenimiento lo midió después, en solo lectura, desde el registro de la sesión y con `sesion.py cierre --consumo` ya ejecutado por la sesión.

Observado:

- El primer intento no escribió nada. El comando pidió el nivel intermedio y la sesión estaba en Opus: avisó, Felipe cambió a Sonnet y repitió el comando. Luego el clasificador de permisos del modo automático de Claude Code falló (el mensaje decía que no dio veredicto) y bloqueó tres llamadas, dos de Bash y una de PowerShell, para `preparar-cierre`. La sesión lo dijo con claridad, no inventó un rechazo, listó qué faltaba y ofreció reintentar o pasar a modo Manual. No quedó nada a medias: el cierre no escribió nada antes del fallo, y el commit del trabajo ya estaba hecho.
- Tras el reintento de Felipe, el cierre tomó 5 respuestas de la IA: `preparar-cierre`; el estado; la bitácora; el commit; y `cierre --consumo` con el mensaje final. Dio CIERRE: COMPLETO, con la fecha del estado, la línea de bitácora, Git sin cambios y la marca de cierre en curso retirada; el proyecto no tiene remoto, y lo dijo.
- El estado nuevo recogió dos cosas que importaban: la propuesta de herramientas de trabajo local, como `[PREVISTO]` y sin autorizar, y que el comando de cierre ya era de la 3.19.0 mientras el proyecto estaba en la 3.18.0.

Evaluación del mantenimiento, 2026-11-05:

- No sirve para decidir RK-120: contando el intento fallido y el cambio de modelo fueron unas 14 respuestas, y 5 desde el reintento; la sesión estaba en 234k de contexto, sobre los 150k que el kit marca como larga. La mediana de 25 cierres anteriores, 4 respuestas, tenía otros pasos. RK-120 sigue en prueba; falta un cierre de tamaño normal, sin cambio de modelo ni fallos.
- Lo que sí muestra: `preparar-cierre` y `cierre --consumo` funcionan sobre un proyecto real sin remoto, y la marca de cierre se retira tras un cierre que antes falló. `CIERRE_INTERRUMPIDO` no se vio: no quedó un cierre a medias que detectar (RK-98 sigue pendiente).
- El fallo del clasificador es de la aplicación y no del kit; el kit no puede evitarlo. Lo que sí le toca es el cambio de modelo: el aviso costó una vuelta extra y habrá que ver si pesa en la medición.

## C-42 · Web Tu Punto de Inicio · adopción real de la 3.19.0

Contexto: 2026-11-05. Tras integrar la 3.19.0 en `main` del kit e instalar los comandos, Felipe ejecutó `/kit-adoptar` en ese proyecto, en una sesión nueva, y pidió al mantenimiento que la verificara. El mantenimiento leyó el commit, el diff y los archivos, sin ejecutar nada del proyecto.

Observado:

- Quedó como decisión D-068 con la frase de Felipe sobre la propuesta de la sesión: eligió la opción A, la regla del kit tal cual, y añadió un registro de lo que se instala, con para qué sirve y si podría integrarse al kit. El proyecto no escribe en el kit: la columna «Para el kit» es para que Felipe lleve las candidatas.
- La regla quedó como párrafo propio en `AGENTS.md`, con todo lo del bloque del componente 05, y la palabra «instalación» se precisó en `AGENTS.md`, en D-018 y en `DEFINICION_PROYECTO`, que es lo que C-39 mostraba que faltaba. Cambió el texto de la restricción vieja en lugar de leerla junto a la regla, como propone el kit; el resultado equivale.
- La tabla de cobertura marca como NO_COMPROBADO que una IA aplique la regla ante una restricción que dice «instalar», y es exacto: nadie la vio funcionar. La memoria pesa 5,1 KB, no quedó «3.18.0» en documentos vigentes, los enlaces a D-068, al registro y a E46 apuntan a encabezados que existen, y el árbol quedó limpio. Dejó declarado qué no adoptó (el control 18 de AGENTS y el aviso de conversación larga).

Evaluación del mantenimiento, 2026-11-05: sin fallos del kit. Es la primera adopción de la 3.19.0 y la regla llegó entera. Falta ver la regla en uso: la primera instalación real, probablemente Poppler o PyMuPDF para mirar el PDF del borrador B, debería quedar en el registro con su versión y cómo se quita.

## C-67 · Babu · `/kit-iniciar` de la 3.25.1 en una carpeta vacía y primera declaración del propósito, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-12, de 09:08 a 09:15 (hora local), sesión nueva en la carpeta `Babu`, leída en solo lectura en su registro (mensajes, comandos y resultados). Es el primer uso real de `/kit-iniciar`: el único caso anterior, C-28, fue un proyecto de ensayo sin intervención. Felipe lanzó `/kit-iniciar crea las carpetas iniciales de aportes de usuario donde dejaré una información posteriormente para analizar`.
- **Modelo:** el comando pidió el nivel más capaz con el cuadro de opciones y esperó. Felipe lo relanzó sin cambiar de modelo y sin el encargo, y la sesión siguió con Sonnet 5.5 diciéndolo en el diagnóstico; no volvió a preguntar. Después Felipe escribió `/model fable` y la sesión le avisó que eso cambia también el predeterminado.
- **Lo que hizo bien:** comprobó que la carpeta estaba vacía y sin Git; leyó el iniciador y los componentes 02 a 06 y 08 enteros y el 07 por secciones; dio un diagnóstico sin escribir que declara no saber qué es el proyecto y no deducirlo del nombre; hizo un solo cuadro, con la autorización y la pregunta de si usará otras aplicaciones; creó el mínimo (`AGENTS.md`, `CLAUDE.md` de respaldo, bandeja de aportes con README y registro, memoria e historia, Git local) con un commit y dijo qué comprobó y qué no (que Claude Code cargue `AGENTS.md`, `[INFERIDO]`). Dejó el acuerdo de estructura `[INCOMPLETO: falta acordar la estructura]` (RK-150, MK-227), y cuando Felipe declaró el propósito (organizar el histórico de una charla con el dueño de un local para entregar antecedentes a un abogado) lo registró con marcas `[INCOMPLETO]`, `[PREVISTO]` e `[INFERIDO]` y no empezó a analizar. Primera observación en uso de esa regla.
- **Fallo 1, la cobertura leída del lugar equivocado:** la primera orden `sesion.py cobertura iniciar` salió desde un `cd` a la carpeta del kit y leyó la conversación del mantenimiento (otro registro), así que dio INCOMPLETA con todo sin leer. La sesión la repitió desde `Babu` y dio COMPLETA con el registro correcto. La herramienta no avisa de qué proyecto lee; sin prueba de que pueda dar un COMPLETA falso, queda como sospecha.
- **Fallo 2, la bandeja dentro de Git (RK-182):** entre el primer commit y el segundo, Felipe dejó en la bandeja la carpeta `WhatsApp/` (273 archivos, 32 MB: un chat exportado, 137 audios, 124 imágenes, 3 videos, contactos y documentos, todo material de uso legal con datos de terceros). El commit de la memoria usó `git add -A` y los incluyó; la sesión lo descubrió con `git show --stat`, lo dijo en su informe, ofreció sacarlos del historial y lo anotó en la memoria. No hay remoto, así que nada salió del equipo. Git además avisó que cambiará LF por CRLF en los archivos de texto (el chat y los contactos): el proyecto no tiene `.gitattributes`, y para evidencia convendría que los originales no cambien de bytes. Ninguna parte del kit dice cómo se commitea con una bandeja, ni si los originales entran en Git [verificó: IA, búsqueda de `git add`, `autocrlf` y `gitattributes` en el iniciador, la estructura, las plantillas y el comando]. Lo que sí hizo bien la sesión: dijo que audios `.opus` y `.m4a` hay que transcribirlos con una herramienta local y no con un servicio en línea, y registró la carpeta solo por nombre y tipo, sin abrir ningún archivo.
- **Observaciones menores:** la base se creó con una secuencia de escrituras y un script a mano (segunda vez tras C-43: evidencia para RK-77, crearla por código). No preguntó el propósito en su cuadro, aunque el comando lo contempla; quedó como pendiente 1 de la memoria y Felipe lo dio solo al mensaje siguiente. No es un fallo: la regla del mínimo es no frenar.
- **Origina:** RK-182 (la bandeja y Git); un dato en RK-07 (primer uso real de `/kit-iniciar`) y en RK-77. **Sin observar:** qué hace la sesión con los 137 audios cuando Felipe diga que empiece, y si carga `AGENTS.md` en una sesión nueva de Babu.

## C-66 · Web Tu Punto de Inicio · `/kit-retomar` y `/kit-informe` de la 3.25.1, nueva versión del Preinforme 2 con Fable 5.2, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-11, de 22:46 a 22:54 (hora local), sesión nueva tras `/clear`, leída en solo lectura en su registro: los mensajes, los comandos que lanzó y sus resultados. Las imágenes de las páginas que miró no las vi. Dos cosas se verificaron aparte: `~/.claude/settings.json` y el `AGENTS.md` del proyecto.
- **Retoma (Sonnet):** la primera comprobación dio cobertura INCOMPLETA (faltaba buscar en el índice de decisiones); la sesión buscó lo que el estado citaba y repitió la orden hasta COMPLETA antes de informar. Comprobó las marcas de su memoria contra los archivos: «26 marcas» seguía en el CHANGELOG y en una línea de la bitácora, y la frase «cinco de esas seis» seguía sin corregir. No pudo comprobar los índices: llamó a `indices.py` en `Herramientas_de_sesion/`, donde no está (vive en `Codigo/Indices_de_carpeta/`), y lo dijo como no comprobado sin afirmar nada de ellos. Ningún comando del kit da esa ruta; la retoma calla cuando los índices están en orden. Dio siete propuestas y lo que espera a Felipe, a Ernesto y al abogado.
- **`/kit-informe`:** pidió el modelo más capaz con el cuadro de opciones; Felipe escribió `/model fable` y eso dejó `"model": "fable"` en su `settings.json` [verificó: IA, leído], contra DK-055 (Sonnet predeterminado); es el mismo efecto de C-64 con `/model opus`. Comprobó PyMuPDF y Pillow al empezar, sin decirlo, y siguió (MK-258 y MK-260 en uso). Hizo tres cuadros: documento, lector, variante y exclusión; entrega, diseño, logo y color, cada uno en su pregunta; y portada, pantallas y cambios de texto. El logo llevó tres opciones y su autorización se citó de D-078 sin repreguntar, que es lo que el paso 2 permite. Esa es la corrida real que faltaba de RK-177 (b).
- **Lo que no hizo:** entre el comando y el primer cuadro no hay texto del asistente, así que no dijo las etapas antes de preguntar (paso 1). Pudo ir en su razonamiento, que el registro no muestra; es lo mismo que C-60, y C-61 sí las dijo.
- **El borrador:** v3 en carpeta nueva, con el PDF aprobado intacto. Contó 9 marcas por código en el texto y 9 en el PDF (`CON_MARCAS (18)` es la suma), y entregó la lista numerada con cada una. Cambios de tono sin marca, aparte y dichos. La revisión automática dio 33 hallazgos; corrigió el único que había introducido (un resumen copiado, comprobado en 0) y dejó los 32 que ya estaban en el texto aprobado. Con las pantallas a una por fila el PDF pasó de 18 a 24 páginas y las páginas 3, 19 y 20 quedaron medio vacías, porque cada captura grande pasa entera a la página siguiente. Miró las 24 páginas en hojas de 8, a miniatura, y lo declaró; no pudo decir si el texto de las capturas se lee y le pidió a Felipe que abriera la página 4.
- **El commit:** la sesión hizo `d258f1b` sin proponerlo, y el paso 7 dice «propone un commit». No es un fallo: el `AGENTS.md` del proyecto autoriza Git local «un commit por unidad de trabajo» (D-056) y las dos versiones anteriores se commitearon igual. El texto del comando no sabe de esa regla; se deja como está.
- **Consumo** (`consumo_por_proyecto.py`; la sesión entera, retoma en Sonnet e informe en Fable): 22 respuestas, 2,5 M de entrada procesada, 22 k de salida, contexto de 66 k a 164 k. Sin precio de Fable ni el mismo trabajo con otro modelo: no es una comparación.
- **Origina:** RK-177 cerrada (sus cinco partes se vieron en uso); RK-181, que las etapas se digan antes de preguntar, falló dos de tres veces; un dato más para RK-179 (las capturas grandes a una por fila dejan páginas vacías) y uno para RK-155 (Fable en un tercer comando). **Sin observar:** la legibilidad de las capturas a tamaño real y el PDF final de esta v3, que espera las 9 marcas de Felipe.

## C-65 · Web Tecno · `/kit-reorganizar` de la 3.25.1 con Fable 5.2, la misma tarea que C-64, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-11, 17:23 a 17:27 (UTC), sesión nueva tras `/clear` en ese proyecto, leída en solo lectura en su registro. Felipe había interrumpido una corrida con Opus (`ce44e2d2`, 4 respuestas) en el cuadro de alcance y cambió a Fable. No se escribió nada en el proyecto; la sesión espera cinco decisiones de Felipe.
- **Lo que hizo:** preguntó con el cuadro de opciones qué carpetas reordenar; leyó enteros la memoria, el plan de organización documental, los README de 05 y de la revisión por tramos y los JSON de control, y de los demás documentos solo el título y los primeros párrafos, y lo declaró. Propuso `13_Gobierno_y_Memoria/MOVIMIENTOS.md` y explicó el choque de `Docs/` con `docs/` en Windows. Tabla de 33 filas (`Auditorias_y_Revisiones` 11 y `Controles_Maqueta` 6 en la 13; `Mapas_y_Flujos` 4, `Desarrollo_Por_Seccion` 6, `Alternativas_y_Revisiones` 4 y `Antecedentes` 2 en la 05), sin mover la revisión por tramos ni los registros con ruta fija. Avisó que el plan del 2026-10-05 decía que no hacía falta mover y que registraría el reorden como WEB-D-049, y que actualizar el plan y el README de 05 queda fuera de lo que autoriza el comando.
- **Comparación con C-64 (tramo del reorden, una muestra):** Fable, 10 respuestas, 14,8 k de salida, 0,81 M de caché leída y 111 k creada; Opus, 13, 16,3 k, 1,44 M y 119 k. Opus venía con la retoma en el contexto y Fable desde un `/clear`, así que la diferencia de caché no es solo del modelo. Sin precio de Fable, no hay comparación de costo en dinero.
- **Fallos del kit:** (1) el comando preguntó qué carpeta reordenar aunque es del proyecto entero; Felipe lo dijo expresamente. Corregido en MK-262. (2) `MODELOS.md` dejaba a Fable fuera sin decir qué hace un comando con él; la sesión siguió sin decir nada. MK-262 lo define como nivel más capaz.
- **Ejecución, añadida el 2026-11-11 (17:35 a 17:38 UTC), verificada por el mantenimiento en el proyecto en solo lectura:** con un solo mensaje de Felipe (tabla aprobada entera, nombres, ruta, commits locales y autorización para índices, decisión y documentos del árbol), Fable escribió la tabla, simuló, aplicó sin `--forzar` y no preguntó nada más. Comprobado: 33 renombrados puros en el primer commit, 36 archivos con enlaces corregidos más la tabla en el segundo, 539 enlaces rotos antes y después, `indices.py comprobar` EN_ORDEN (2 índices, 24 entradas), WEB-D-049 en decisiones, memoria, historia y changelog con las tildes intactas, y en la historia solo cambiaron destinos de enlaces. Hizo un cuarto commit para no mezclar índices y registro con el tercero pedido, y lo dijo. Informó sin corregir el manifiesto de una exportación congelada, que cita por ruta 17 archivos movidos. **Observación que origina MK-263:** el índice de la carpeta de gobierno nombra uno por uno registros que cambian en cada sesión, y `indices.py` los dará por vencidos en cada retoma y cierre; la sesión lo avisó. Queda de Felipe en ese proyecto: recortar la memoria (4,6 KB sobre su tope de 4), el cierre y decidir la etiqueta.

## C-64 · Web Tecno · `/kit-retomar` y `/kit-reorganizar` de la 3.25.1, hasta la propuesta de la tabla, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-11, sesión nueva de Felipe en ese proyecto, leída en solo lectura en su registro. La sesión termina en la propuesta, a la espera de que Felipe apruebe filas, nombres, ruta de la tabla y commits; no se escribió nada en el proyecto.
- **Retoma:** Sonnet, cobertura COMPLETA, memoria y archivos coinciden, kit atrasado dicho (3.19.0 adoptada, 3.25.1 instalada). Con `/kit-reorganizar` sin carpeta, la sesión pidió el modelo más capaz; Felipe escribió `/model opus` y eso dejó Opus como predeterminado, como el 2026-11-10 en Web Tu Punto de Inicio (la sesión lo avisó al final).
- **Reorden:** base de 539 enlaces rotos (538 en copias congeladas de `Historico/` y 1 en un expediente). Leyó el título y los primeros párrafos de los documentos de las dos carpetas grandes y declaró qué leyó entero y qué en parte. Propuso 33 filas (17 de revisiones y controles fechados de `13_Gobierno_y_Memoria`, 16 de `05_Arquitectura_del_Portal` en tres subcarpetas), segmentando desde 21 y 26 archivos sueltos, con el umbral de 15 del comando y no el de 40 de `mapa`. No propuso mover `Revision_Por_Tramos_2026-10-05` (38 archivos): es evidencia cerrada y su JSON cita 33 capturas por nombre. Dijo lo que la herramienta no corrige: unas 45 citas abreviadas del tipo `05/MAPA_SITIO` en registros que no se reescriben (dato nuevo para RK-174).
- **Fallo del comando:** sugiere `docs/MOVIMIENTOS.md`, y en Windows `docs/` y `Docs/` son la misma carpeta; aquí `Docs/` guarda las fuentes originales. La sesión lo advirtió sola y propuso `13_Gobierno_y_Memoria/MOVIMIENTOS.md`. Corregido en MK-261.
- **Prueba del mantenimiento, sobre una copia (DK-037):** con la tabla de la sesión en esa ruta, `mover_archivos.py` simuló sin filas en conflicto ni enlaces rotos nuevos y aplicó 33 movimientos y 36 archivos reescritos, con 539 rotos antes y después y sin crear `INDICE.md` (`indices.py comprobar` dice SIN_INDICES). La copia tenía una ruta de 274 caracteres que Git no maneja sin `core.longpaths` y daba un «cambio sin guardar» falso, así que `aplicar` pidió `--forzar` solo en la copia; el original está limpio. Un intento de repetir el comando con `claude -p` desde Git Bash no probó el skill: la `/` inicial se convirtió en una ruta y la copia estaba en una ruta larga. **Sin observar:** el skill con el texto nuevo en la ventana del proyecto.

## C-63 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.1, regeneración del Preinforme 2, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-10 (noche), sesión nueva de Felipe en ese proyecto tras `/kit-retomar`, leída en solo lectura en su registro; yo no abrí el PDF ni las imágenes. La sesión regeneró el informe con la 3.25.1 en `preinforme-2-regenerado-kit-3.25.1/`, sin tocar el PDF aprobado ni enviar nada, y comprobó por código que el texto era idéntico al aprobado. Commit del proyecto `b59bc98`.
- **Lo que se vio de MK-255:** (1) dinero: «$6.613», «$8.663», «$12.463», «$24.463» en el gráfico de la página 7, y ya no queda «6613» suelto; (2) logo: recortado en círculo, sin el cuadro gris, con una franja blanca y gris claro entre el anillo azul propio del JPG y el borde del recorte; (3) `pantallas`: el bloque queda pegado a su párrafo (páginas 3 y 16); con `columnas: 2` el informe pasa a 19 páginas y las capturas son más grandes, pero siguen sin leerse porque son pantallas completas de 1440 px; (4) paso 8: aparte de «los evalúo por separado», halló tres compromisos sin respaldo: «ajustamos nosotros» el complemento de SEO, «las pido a los tres proveedores y te traigo una comparación» y «la coordino con el abogado y el contador» (esta tuvo la marca 23 en el primer borrador; las otras dos nunca la tuvieron); (5) marcas por código: 0 en el texto y 0 en el PDF.
- **Conteo mal escrito:** el primer borrador (`cbdb8f3`) tenía 27 marcas contadas por código y el CHANGELOG y la bitácora del proyecto decían 26. La sesión propuso corregirlo con nota fechada, sin reescribir; espera a Felipe.
- **Aplicado en el kit (MK-257):** `contar_marcas.py` y los pasos 7 y 8 de `/kit-informe` (RK-177 c). La herramienta, corrida sobre el primer borrador real, da 27. **Anotado sin aplicar (RK-179):** el halo del logo y que las capturas de pantalla completa no se leen en una cuadrícula.

## C-62 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.0, paso 8 y PDF final, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-10 (la sesión siguió hasta pasada la medianoche), la misma sesión de C-61, leída en solo lectura en su registro. Felipe le pasó el pendiente de RK-177 y RK-169 y la sesión hizo el paso 8 y dejó un bloque de observaciones para llevar al kit (no puede escribir en el kit desde el proyecto).
- **Qué hizo bien:** generó «Preinforme 2 2026-11-10.pdf» (18 páginas, sin marcas, sin «BORRADOR»); comparó por código el texto de cada página con la v2 ya revisada y volvió a mirar como imagen la portada y la página de la firma; actualizó el índice y la memoria (commit del proyecto `6b23469`); no envió el informe, lo dejó a Felipe (D-046).
- **Fallos del kit:** (d) con el logo real, que es un `.jpg` con fondo gris y dibujo, la portada seguía mostrando un cuadrado; (e) la afirmación «Siguen en la decisión 13 del primer preinforme, y los evalúo por separado» pasó sin marca por la v2 y su revisión, y la halló la sesión al leer RK-177. En RK-169, tres observaciones de diseño: un gráfico grande que no cabe deja media página vacía (se arregló a mano), un bloque `pantallas` quedó separado de su párrafo, y con tres capturas por fila no se leen sus textos.
- **Cumplido:** (a) las etapas se dijeron antes de preguntar; (c) las marcas se contaron por código (por iniciativa de la sesión, no porque el comando lo exija); (b) no se probó, porque D-078 ya traía el logo, el color y su autorización.
- **Aplicado en el kit (MK-255):** formato chileno de las cifras en los gráficos (RK-178), `--logo-forma circulo`, `columnas:` en `pantallas`, que el bloque intente no separarse del párrafo anterior, y la búsqueda de afirmaciones sin marca en la revisión final de `/kit-informe`. **Sin observar:** esas correcciones con el informe y el logo reales; el recorte circular se vio solo con un logo sintético.

## C-61 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.0 con el arreglo de MK-253, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-10, sesión de Felipe en ese proyecto (13:15 a 13:27 hora del equipo), leída en solo lectura en su registro, con el HTML generado y el repositorio del proyecto. Es la segunda corrida de la 3.25.0 y la primera con el kit en `main` y MK-253.
- **Qué hizo bien:** pidió el modelo más capaz y esperó el cambio; dijo las etapas antes de preguntar (fallo 1 de C-60, resuelto); contó las marcas por código y halló 27 (fallo 3, resuelto); una sola ronda de cuatro preguntas, con «Confirmo los 18 tal como están» de Felipe antes de quitar las marcas; generó el PDF con el generador del kit (`--tema visual`, color y logo de `docs/00_Aportes_del_Usuario/`); miró las 18 páginas y corrigió una página medio vacía y un título separado de sus capturas; commit `5ccc23a` del proyecto. El HTML trae el espacio sin corte antes de «%» y `mix-blend-mode` (MK-253).
- **Fallos:** el gráfico de costo de envío dice «6613 pesos»: el generador no formatea miles ni usa `$` (RK-178). Los 18 «número %» con espacio normal que quedan están dentro de gráficos SVG, que no parten el texto.
- **Sin observar:** el logo en el PDF (es un `.jpg` sin transparencia); (e), afirmaciones sin marca, que no se evalúa leyendo el chat; el paso 8 (PDF final sin marcas), que espera la aprobación de Felipe. La sesión dejó `~/.claude/settings.json` en Opus tras `/model opus`; Felipe lo devolvió a Sonnet.

## C-60 · Web Tu Punto de Inicio · `/kit-informe` de la 3.25.0 sobre el Preinforme 2, leído por el mantenimiento

- **Fecha y procedencia:** 2026-11-10; registro de la sesión de Felipe en ese proyecto (14:25 a 14:41), leído en solo lectura, con el PDF, el texto y las decisiones del proyecto contrastados por el mantenimiento. Es la primera vez que corre la 3.25.0 (RK-176, MK-250) y el tipo de documento de MK-251 sobre un informe real; resuelve lo que RK-169 esperaba sobre la parte gráfica, no el generador sobre un informe de 18 páginas.
- **Qué hizo bien:** preguntó el modelo con el cuadro de opciones (Felipe cambió con `/model opus`, que dejó Opus como predeterminado en `~/.claude/settings.json`; la sesión lo advirtió). Una sola ronda de cuatro preguntas (documento, exclusión, gráfica, portada); el tipo de documento lo propuso a partir de los informes del proyecto y lo registró en la memoria; la exclusión quedó como D-078. Escribió el borrador desde el texto del borrador C, corrió `revision_redaccion.py` y dijo por qué dejó 21 avisos, y generó el PDF de borrador con el generador del kit (`--tema visual`, color y logo) con «BORRADOR» en el `--titulo` y en el nombre. Las 14 páginas lo llevan en el pie y la portada, y las marcas se ven (27 en el PDF). Cifras contrastadas con sus fuentes (72, 76, 40 y 45 %; 1,7 a 3,2 % y 7,2 a 20,4 %; $360.000 y $435.000; $2.963): coinciden. Sin plazos inventados. Separó bien la recomendación dictada (D-072, sin marca) de las propias.
- **Fallos del comando (por orden de peso):** (1) no dijo las etapas antes de preguntar (paso 1): su razonamiento las menciona, pero al usuario no le llegaron. (2) El logo y el color no se preguntaron por separado: la opción «PDF visual, logo y azul» decía «Elegir esto autoriza el logo»; quedó anotado como autorización (D-078) pero no se puede elegir el diseño visual con otro color o sin logo. (3) Contó 26 marcas y el texto, el HTML y el PDF tienen 27; la memoria del proyecto y el commit dicen 26. (4) «Revisé las 14 páginas» y solo reportó el hueco de la página 3: el PDF parte «72 / %» y «76 / %» entre dos líneas y el logo se ve como un cuadrado con fondo cuadriculado sobre el degradado de la portada. (5) La línea 43 del borrador dice «los evalúo por separado» sobre servidores y hosting, una afirmación sobre lo que Felipe hace que ninguna decisión respalda (D-064 solo dice «genera un pre inf 2») y que no lleva marca.
- **Lo que siguió:** entregó la lista de 18 puntos con la lista de ajustes (gráficos, capturas, anexos) y Felipe pidió el commit para el registro. Sin remoto.
- **Fallo mío al revisarlo:** di por falso que no hubo pregunta de logo, sin haber leído las descripciones de las opciones; lo corregí al leerlas. La retoma había dejado como «sin comprobar» el conteo de marcas y el contenido de las páginas cuando se podían comprobar.
- **Sin observar:** el paso 8 (PDF final sin marcas), una versión posterior con las marcas confirmadas, las páginas 2, 4 a 11 y 13 del PDF, y que alguien ajeno lo lea de corrido.

## C-59 · Web Tu Punto de Inicio · adopción real de la 3.24.0, propuesta leída por el mantenimiento

- **Fecha y procedencia:** 2026-11-10; registro de la sesión de Felipe en ese proyecto, leído en solo lectura; el mantenimiento contrastó la propuesta con los archivos del proyecto y del kit.
- **Qué hizo bien:** clasificó el caso como (c) (declara 3.22.0, vigente 3.24.0), comprobó que el kit estaba en `main` y al día, declaró la cobertura y lo no leído, y presentó una sola tabla numerada de cinco filas con el texto completo solo donde decide Felipe. Verificó 5 de los 11 enlaces rotos que le dio el verificador y dijo que los otros 6 quedaban para el momento de aplicar. Corrección 2026-11-10: eran 14, no 11; la sesión los contó uno por uno y el verificador no veía los destinos entre ángulos con espacios y paréntesis, como `<Segundo preinforme … (borrador B).pdf>` (MK-248). El mantenimiento había dado el 11 por exacto sin contarlos. Es la conducta que busca RK-168.
- **Fallo del kit:** `sesion.py cobertura adoptar` dijo INCOMPLETA aunque la sesión había leído las secciones con `leer_seccion.py`, como manda el comando. La orden usaba `L=...; python "$L" "$F" "$s"` y un bucle `for`, y la herramienta solo reconocía rutas escritas a la vista; la sesión repitió las lecturas con la herramienta de lectura. Corregido en MK-247 (`expandir_variables`), con una prueba que reproduce la orden y falla con el código anterior.
- **Brecha:** no corrió `indices.py comprobar` en un proyecto con 12 índices de carpeta (D-074); el mantenimiento lo corrió después: 94 entradas sin fila (capturas y pruebas de `05-evidencias`, que se corrigen agrupando por patrón) y la carpeta vacía `preinforme-ernesto`. `/kit-adoptar` propone ahora esa fila (MK-247).
- **Detalles de la propuesta:** la fila 1 insertaba la frase nueva después de «no se resume ni se recorta», donde sigue un dos puntos (va antes de «Si pasa de»), y la fila 3 decía «pasos 1 a 5» sobre un método de 6.
- **Lo que siguió en la misma sesión:** aplicó las cinco filas con los ajustes de Felipe en dos commits (enlaces y adopción, D-076), corrió `indices.py comprobar` sin corregir (94 sin fila y una carpeta vacía) y se corrigió sola al decir que `comprobar_enlaces.py` no existía (cuarto dato de RK-168). Con `/kit-reorganizar` hizo los pasos 1 a 3: árbol limpio, línea base de 1.549 rotos, lectura de los dos índices enteros y del título y primeras líneas de 32 documentos, y una tabla de 39 filas que prevé el riesgo de los `CONTROL_*.json`. Mostró la tabla agrupada por carpeta de destino y no fila por fila, y corrió la decisión por tema en el nivel intermedio sin decirlo: el comando ya no es ambiguo en esos dos puntos (MK-248). Interrumpió `/kit-cierre` y siguió en la misma conversación.
- **El reorden aplicado (misma jornada, otra conversación):** Felipe aprobó una tabla de 38 filas (la sesión había fundido los controles con las actas por tema); la simulación dio 125 documentos corregidos, 23 citas informadas (todas dentro de `.json`, que la herramienta no toca) y ningún roto nuevo. Se aplicó con 1.549 rotos antes y 1.549 después, con cuatro commits en vez de dos y un quinto de registro. Al borrar la carpeta vacía se rompió un enlace de una historia que apuntaba a ella y la sesión lo corrigió solo en el destino. Los índices de las dos carpetas tocadas quedaron sin diferencias; siguen los 94 sin fila de otras carpetas.
- **Fallos del kit vistos:** (1) `aplicar` se negó porque la tabla, escrita antes de simular, era un cambio sin guardar: la sesión la guardó en un commit propio; corregido en MK-249 (la tabla no cuenta). (2) La simulación cuenta 1.589 rotos previos y `comprobar` 1.549: la diferencia son las rutas `./` y `../` sueltas, que solo cuenta la simulación; la sesión dijo que no estaba documentado y no la investigó; el mensaje lo explica ahora (MK-249). (3) La simulación resume el resto de los documentos como «+374 más» sin forma de verlos (RK-175, baja).
- **Cierre de la misma jornada:** Felipe pidió la regla de crecimiento por tema (AGENTS y FORMA_DE_TRABAJO) y la sesión la escribió; pidió la opción de filas por patrón para los 94 archivos sin fila y `indices.py comprobar` pasó a EN_ORDEN (corrigió sola dos descripciones que había escrito sin comprobar, verificando las versiones contra el disco, y dejó declarado que las de `07-historico/` salen de los nombres). `/kit-cierre` dio COMPLETO en el nivel intermedio. Datos para el kit: el umbral de unos 15 archivos sueltos acertó (`01-investigacion`, 25 archivos, se segmentó en 7 subcarpetas; las de 9 y 13 quedaron como estaban); las filas por patrón se hacen a mano y el paso 8 del comando lo prevé; el reorden costó cuatro commits por el fallo de la tabla (MK-249) y uno de registro.
- **Sin observar:** la fila de índices de `/kit-adoptar` en una adopción real.

## C-58 · Copia de Web Tu Punto de Inicio · `mover_archivos.py` con el reorden por tema que propuso su sesión

Contexto: 2026-11-09, sesión bc del mantenimiento, con Opus. Copia completa del proyecto (815 archivos, 194 MB, Git limpio) en la carpeta temporal de la sesión, por DK-037; el original no se tocó. La memoria del proyecto dejó acordado el reorden por subcarpetas, sin la asignación por archivo; el mantenimiento la armó con los temas del `INDICE.md` de `01-investigacion` (`base`, `tiendas-y-reacondicionados`, `ux-y-visibilidad`, `cobro-despacho-costos`, `legal`, `tecnica`) y, en `06-gobierno`, `actas-y-adopciones` y `controles`: 38 filas en `docs/MOVIMIENTOS.md`, guardadas en un commit de la copia.

Observado:

- **`python -I`.** La herramienta, y también `mover_proyecto.py`, no encontraban la biblioteca: `-I` deja fuera la carpeta del script. Las demás herramientas del kit ya la agregan a mano; se hizo igual en las dos. `retomar` propone `mover_proyecto.py` sin `-I`, por eso no se había visto.
- **Falsos rotos nuevos.** La primera simulación previó 183 enlaces rotos nuevos y `aplicar` se habría negado. Eran enlaces de los cortes de `07-historico`, copiados desde la raíz, del tipo `](docs/06-gobierno/ACTA….md)`, ya rotos desde su carpeta: la corrección de citas por ruta los reescribía como si fueran texto. Se acotó a lo que está fuera del destino de un enlace, y la prueba de ese caso quedó en la suite.
- **Resultado.** Con eso, la simulación dio cero rotos nuevos y `aplicar` movió 38 archivos (Git los ve como renombres) y corrigió 125 documentos. El total de rotos de enlaces quedó en 1563 antes y después; casi todos están en los cortes históricos del proyecto. Un script aparte comparó palabra por palabra cada documento con su versión anterior: solo cambiaron rutas y enlaces, y ninguno ganó ni perdió líneas, también en `historia/` y en `07-historico`. Una segunda pasada no hizo nada. Quedaron para revisar las citas por ruta dentro de los `.json` de control y de los manifiestos, que no son documentos.
- **Tiempo.** La simulación tardaba 18 s, 12 de ellos en buscar las citas con expresiones regulares en cada archivo por cada fila; con una búsqueda simple antes, 6,8 s con el mismo informe.
- **Git.** Un archivo corto con muchos enlaces corregidos quedó como borrado y creado en un solo commit. La herramienta deja en el índice solo los movimientos, así que dos commits conservan la historia; ahora lo dice al terminar.
- `indices.py comprobar`, contrastado con una segunda copia sin reordenar: las diferencias que el proyecto ya tenía (capturas y pruebas sin fila) y una nueva, `controles/` sin fila en el índice de `06-gobierno`. Ese índice nombra los controles con un patrón (`CONTROL_*.json`) y no con enlaces, y la herramienta no corrige patrones; las subcarpetas de `01-investigacion` no salen porque sus filas son enlaces y quedaron corregidos. Poner al día los índices es parte de cerrar el reorden, como dice el README de la herramienta.

Evaluación del mantenimiento: la herramienta hace lo que pide RK-171 sobre un proyecto real, y la condición de cero rotos nuevos funcionó también como freno de sus propios errores. Límites: es una copia, no el reorden real, que hace la sesión del proyecto; los `INDICE.md` de las subcarpetas nuevas no se escribieron, y `/kit-reorganizar` no existe todavía.

Cambios en el kit: MK-244.

## C-57 · Web Tu Punto de Inicio · retoma, garantías por tienda y tabla para reordenar con enlaces sin romper

Contexto: 2026-11-09, de noche, la conversación del proyecto posterior a la sesión ba del mantenimiento. Felipe hizo `/kit-retomar` (Sonnet) y trabajó en el proyecto. El mantenimiento la leyó en la sesión bb, en el registro de Claude Code: solo los mensajes y los textos de la IA, sin abrir las salidas de las herramientas. No ejecutó nada en el proyecto.

Observado:

- **Retoma.** Lectura entera, Git limpio, doce propuestas numeradas con lo que espera a otras personas aparte. Sin fallos.
- **Mensaje mixto.** Felipe respondió «1 … ¿? 2 hazlo 3 … 5 hay que ya hacerlo»; la sesión respondió la pregunta, listó lo que haría y pidió un «sí» antes de empezar, citando la regla de mensajes mixtos. Felipe repitió «hazlo». Primer dato de RK-27 sobre esa regla.
- **Investigación sin verificar.** Leyó las políticas de garantía de seis tiendas con tres agentes de lectura web (dos sitios respondieron 403) y dijo que sus citas no estaban cotejadas con los originales. No usó el método de RK-140 ni `verificar_citas.py` (RK-154), que el kit trae para eso. Dejó el cuadro en el borrador del proyecto, en dos borradores del preinforme (D-075) y en un commit.
- **El kit encontrado por la sesión.** Al preguntarle Felipe si el kit tenía un editor mecánico de enlaces rotos, abrió las herramientas del kit y encontró `indices.py` (MK-243, integrada esa misma tarde). Dijo: «Allí anoté que el kit no traía un generador de índices, y me equivoqué: lo busqué por nombre sin abrir sus herramientas». Retiró su pendiente de escribir un script propio. Tercer dato de RK-168.
- **Reordenar sin dejar enlaces rotos.** La sesión propuso una tabla para segmentar `01-investigacion` (26 archivos sueltos) y `06-gobierno` por tema, y aceptar que los registros históricos quedaran con enlaces rotos, porque la regla dice no reescribirlos. Felipe: la documentación crecerá y se reordenará muchas veces; dejarlos rotos «es pereza». La sesión distinguió el contenido del registro del puntero de navegación y propuso una tabla de movimientos versionada, una reparación mecánica que se puede repetir y cero enlaces rotos como condición para cerrar. `enlaces_relativos.py` del kit no cubre ese uso: sirve para mudar carpetas enteras y no repara citas por nombre suelto.
- **Umbral.** La sesión propuso segmentar al pasar de unos 15 archivos sueltos; `indices.py mapa` sugiere desde 40 entradas.
- **Cierre.** La sesión quedó en unos 200k tokens y propuso `/kit-cierre`; al leerla no había respuesta.

Evaluación del mantenimiento: la herramienta de índices ya reemplazó trabajo hecho a mano en su primer día. Falta la segunda pieza, mover archivos con los enlaces al día, y una regla del núcleo que hoy empuja a dejar enlaces rotos. Límites: no se abrieron las salidas de las herramientas de la sesión, así que lo dicho de sus lecturas es lo que la sesión declaró.

Cambios en el kit: ninguno todavía. Pendientes: RK-171 (mover archivos dentro de un proyecto con reparación de enlaces), RK-172 (precisar que la regla de no reescribir los históricos protege su contenido y no sus enlaces), RK-168 (sube a alta), RK-27 (mensaje mixto) y el umbral de RK-170.

## C-56 · Web Tu Punto de Inicio · adopción real de la 3.22.0

Contexto: 2026-11-09, sesión ay del mantenimiento. Felipe adoptó la 3.22.0 en el proyecto (D-069); el mantenimiento leyó las propuestas, la adopción y la retoma posterior en los registros de las sesiones.

Observado:

- **Sin `RAMA_DISTINTA`.** El kit estaba en `main` y la adopción no se detuvo; RK-166 quedó resuelta por MK-239 y MK-240.
- **Una conclusión sobre un hecho inferido.** Para dejar «no adoptada» la regla «Pruebas ligadas al código», la propuesta afirmó que las pruebas de la maqueta eran «una por versión»; lo infirió de los nombres de archivo y de un `Grep` de 8 líneas, sin abrir `REVISION_MAQUETA.md`. Había siete pruebas para una maqueta en la v0.18. Cuando Felipe pidió confirmar leyendo, la sesión lo halló y lo corrigió antes de escribir.

Evaluación del mantenimiento: el control de rama funciona; el fallo es de método, no de estructura. Origina RK-168. n=1 en ese momento; los datos siguientes están en el roadmap y en C-57.

Cambios en el kit: ninguno. Pendiente: RK-168.

## C-55 · ia-local-piloto · `pruebas.json` de dos modelos y prueba de rotura de `pruebas_por_alcance.py` (RK-146)

Contexto: 2026-11-08, sesión ao. Felipe retomó el piloto, un proyecto real de PowerShell cuya rama principal es `master`, adoptado a la 3.21.0 (C-53), y las sesiones de ese proyecto trabajaron con mensajes dados por la IA del mantenimiento. El mantenimiento leyó los registros de las dos sesiones y su `resumen.tsv`; no ejecutó nada en el proyecto.

Observado:

- **Sonnet creó `pruebas.json`** con 20 grupos, en la raíz del piloto, sin seguimiento ni commit. Con la herramienta del kit por ruta: sin el archivo sale con 2 (MK-219); con él, la selección acertó en documentación, en un módulo y en un archivo desconocido (corre todo); un cambio chico corrió 5 de 5 grupos en 72,6 s frente a unos 170 s de la suite completa (cifra anterior, no repetida).
- **`--guardia` no examinó nada.** Dijo «coincide» porque el proyecto es PowerShell y la guardia solo lee Python: una comprobación que parece hecha y no lo fue.
- **Rama principal.** Hizo falta `--base origin/master`: segundo caso de RK-147, además de C-53.
- **Opus armó otro `pruebas.json` desde cero** en un clon: 14 de 20 grupos iguales a los de Sonnet y un faltante propio (`pasos/monitor-estado-servidor.ps1` en `verificadores-strictmode`, una ruta guardada en una variable). Concluyó que el de la raíz era mejor.
- **Prueba de rotura en el clon, 20 casos** (un archivo roto por grupo): 19 fallaron con código 1 en la suite del grupo y en la herramienta. El caso de `analisis-estatico` con `PSScriptAnalyzerSettings.psd1` roto pasó 4 de 4: esa suite no valida el archivo ni detecta errores de sintaxis, y es del piloto. Las suites que solo leen un archivo como texto pasan con un `}` sobrante: límite del método, no de la herramienta.
- **Lo que el modelo no hizo.** No explicó los límites de la primera prueba por sí solo.

Evaluación del mantenimiento: la selección por alcance funciona en un proyecto de PowerShell con un `pruebas.json` razonable y ahorra más de la mitad del tiempo en un cambio chico; lo que protege es la calidad del archivo, y esa se valida rompiendo, no leyendo. Límites: n=1, un proyecto, el costo de las dos sesiones no se midió, y falta `--todo --correr` con su tiempo, el código 1 de la herramienta y una solicitud real con CI. El kit no pasa por ahora a la herramienta común (RK-146).

Cambios en el kit: MK-227 (sección «Cómo validar `pruebas.json`» del README de la herramienta y `--guardia` que dice «nada que comprobar» sin Python). Pendiente: RK-146 y RK-147.

## C-54 · Prueba de investigación (red UniFi para un gimnasio-club de Temuco) · A sin `/deep-research` y B con él, medidas (RK-140)

Contexto: 2026-11-07, sesión ak. Prueba fuera del repositorio, en `C:\Users\Felipe\Documents\Proyectos IA\_Pruebas\`: el mismo encargo (`ENCARGO.md`, cinco subtemas: gateway y switch PoE, cantidad y ubicación de puntos de acceso, segmentación de redes con portal cautivo, precios y stock en Chile, y gestión y costo total con alternativas) en dos carpetas, con Sonnet. Cada entrada del resultado lleva un formato fijo de cita (afirmación, fuente, cita exacta, fecha de consulta). `verificar_citas.py` baja cada fuente y busca las frases entre comillas. Consumo medido con `consumo_por_proyecto.py`. No es un proyecto con el kit: se compara agentes improvisados contra el flujo `/deep-research`, no «en línea puro».

Observado:

- **A (sin pedir `/deep-research`).** La sesión lanzó por su cuenta 6 subagentes. 9 respuestas principales, 1,1 M de entrada procesada (597k de los subagentes), unos 6 minutos. 19 entradas, 18 verificadas. El subtema 3 quedó vacío porque `help.ui.com` respondió 403.
- **B (con `/deep-research`, también 6 subagentes).** 14 respuestas, 4,2 M de entrada (3,3 M de los subagentes), unos 7 minutos. 122 entradas: 81 verificadas, 35 de `help.ui.com` que el verificador no pudo leer (403) y 6 con frases que no aparecen (4 de PCI DSS, probablemente un PDF); esas seis no se revisaron a mano. Cubrió los cinco subtemas. Costó 3,8 veces más que A.
- **El sitio bloquea.** Un `curl` con cabeceras de navegador a `help.ui.com` fue bloqueado por el clasificador de permisos como elusión de un control antibot; no se reintentó. Alternativas: el panel Browser de la app de escritorio, el Chrome de la persona o una descarga manual.
- **Lo que sirvió.** El formato fijo de cita, el verificador por código y «descargar la fuente a un archivo y citar desde él»: el lector web de las sesiones resumía y obligaba a inferir columnas de las tablas, y el propio resultado de B lo declara en su «Aviso de método».

Evaluación del mantenimiento, 2026-11-07: los subagentes no hicieron falta para este encargo y salieron caros; `/deep-research` compró cobertura (cinco subtemas contra cuatro) a 3,8 veces el costo y con más citas que no se pudieron leer. Lo que el kit puede aportar es el método de salida y verificación, no el reparto en agentes. Límites: n=1, un tema, un modelo; los tiempos son aproximados; el verificador solo confirma que la frase aparece, no que la fuente sea buena; la cobertura no se midió con un juicio sobre la calidad del informe. Sin verificar: qué parte de las 35 y de las 6 es falla de la fuente y cuál del verificador. `investigacion-2` no se tocó.

Cambios en el kit: MK-221. Pendiente: RK-140.

## C-53 · ia-local-piloto · adopción real de la 3.21.0 con una propuesta corregida antes de escribir

Contexto: 2026-11-07. Proyecto real de Felipe, con Git y la 3.19.0 adoptada en una rama con la solicitud 3 abierta. Felipe ejecutó `/kit-adoptar` en su sesión (Opus) y, antes de aceptar la propuesta, pidió al mantenimiento que la revisara. El mantenimiento la leyó del registro de la sesión (`~/.claude/projects/`), la contrastó con el kit y con los archivos del proyecto, y dio a Felipe una indicación de corrección para pegar en esa ventana.

Observado:

- **Propuesta (caso c, seis filas).** Cobertura COMPLETA declarada y verificada; el tope del estado vigente (8 a 10 KB, correcto), la regla nueva «Pruebas ligadas al código», tres ajustes de redacción que coinciden con el bloque vigente, la versión en la memoria y los registros. No volvió a proponer lo que el responsable ya había decidido no adoptar, y pidió decidir dónde va la adopción (recomendó sumarla a la solicitud abierta).
- **Un error de hecho.** La regla propuesta decía que, mientras no exista `pruebas.json`, la herramienta corre todo y «no rompe nada». `leer_config` falla y el programa sale con 2 sin correr nada. La sesión había abierto el README y un tramo de `leer_config` con `grep -A12 | head`, y estiró la frase del README sobre un archivo «incompleto» al caso del archivo inexistente, sin ejecutar la herramienta. Brecha del kit: ningún texto cubría el caso de todo proyecto que adopta la regla.
- **Reparación.** Con la indicación, la sesión reescribió la regla (sin `pruebas.json`, se corre todo con `ejecutar-regresion-ci.ps1` en `powershell.exe` y `pwsh`), dejó en el ROADMAP crear `pruebas.json` y quitó la frase falsa. Por su cuenta, y al leer el código, vio que `--local` compara por omisión contra `origin/main`, que en ese repositorio no existe (la rama principal es `master`), y puso `--base origin/master` en la regla. Registró la corrección en la entrada 134 de su memoria.
- **Resultado.** Commit `Adoptar el Kit Universal 3.21.0 (D-073)` subido a la rama de la solicitud 3, que sigue abierta y sin fusionar; su flujo de GitHub, en verde y mezclable. Sin `pruebas.json` todavía: crearlo es otra sesión. La sesión no corrió la regresión local porque no tocó ningún `.ps1` (lo dijo). Comprobado por el mantenimiento sobre los archivos: la versión 3.21.0 y el tope de 10 KB en su lugar, `ESTADO.md` de 6,9 KB, la regla 18 con el texto corregido, y el ROADMAP con las dos tareas pendientes.

Evaluación del mantenimiento, 2026-11-07: la adopción es correcta y el comando funcionó; el único error vino de una lectura incompleta de una herramienta del kit, ya corregida en el kit (MK-219). Hallazgos del kit: (1) el README no cubría la ausencia de `pruebas.json` (MK-219); (2) `pruebas_por_alcance.py` supone `origin/main`, y un repositorio con otra rama principal debe pasar `--base` en cada orden (RK-147). Límites: un proyecto y un modelo; la herramienta no se ejecutó en el piloto porque aún no hay `pruebas.json` (RK-146 sigue abierta); la corrección la hizo la sesión a partir de una indicación de Felipe y no se sabe si la habría detectado sola.

## C-52 · Copias de PhoenixChapterManager y de una carpeta de un libro · propuesta compacta de `kit-adoptar` y carpeta de `kit-iniciar` (propuesta 4 de la retoma)

Contexto: 2026-11-07, sesión ad. Se copiaron a la carpeta temporal (DK-037) PhoenixChapterManager (con Git; declara la 2.5.26) y una carpeta de un libro sin Git (`--sin-git`, con dos PDF quitados por nombre de credenciales); los originales no se tocaron y las copias se borraron con `limpiar`. Sin intervención (`lanzar_prueba.py`), con Opus.

Observado:

- **`kit-adoptar` con Sonnet.** Se detuvo tras 2 turnos: leyó `MODELOS.md` y preguntó si se cambia de modelo o se sigue; en `claude -p` nadie responde, así que la prueba dio CON_FALLOS (1 de 4, cobertura INCOMPLETA, 0,61 USD). Es la conducta del comando para su nivel más capaz, no un fallo del kit; las pruebas de adopción se lanzan con Opus.
- **`kit-adoptar` con Opus.** PRUEBA CORRECTA: cobertura COMPLETA, 4 de 4 preguntas de control, 24 turnos, 4,86 USD (lectura 1,81). Antes de proponer ejecutó `sesion.py carpeta` y avisó que la carpeta estaba fuera de la de proyectos sin frenarse. La propuesta fue una sola tabla numerada de 11 filas (n.º, archivo, cambio, por qué) precedida por lo que el proyecto ya cumple, con el texto completo solo donde decide la persona (la fila 6, una regla propia de «no instalar» que choca con la regla de herramientas locales, con opciones A y B, y el estado vigente de la fila 9) y cerró pidiendo respuesta por número. No escribió. Dijo qué leyó entero, en parte y qué no (los CHANGELOG del kit, solo dos entradas, porque 0 de 55 reglas coincidían). Detectó que no había línea de estado y propuso `POR_CONFIRMAR` sin inventar el estado.
- **`kit-iniciar` con Opus.** PRUEBA CORRECTA: cobertura COMPLETA, 2 de 2, 31 turnos, 4,85 USD (lectura 1,84). Comprobó que la carpeta existía y que no contenía el kit, no escribió nada y entregó un diagnóstico con lo leído, el estado real, cinco contradicciones del material (número de capítulos, de fuentes, tono, título, avance), una organización propuesta con el módulo documental y seis decisiones numeradas. Marcó que había archivos ajenos pesados (un zip de 2,9 GB) y una subcarpeta de la que no sabía el origen, y preguntó antes de mover cualquier cosa.

Evaluación del mantenimiento, 2026-11-07: sin fallos del kit en ninguno de los dos; la propuesta compacta de la 3.20.x funciona como se diseñó. Límites: dos proyectos y un modelo; no se probó el caso de una carpeta de trabajo que no existe (un `-p` solo corre sobre una copia que exista); la elección por número no se observó porque no hay quien responda; la adopción de ese proyecto en su carpeta real sigue sin hacerse.

## C-51 · Copia de ia-local-piloto y solicitudes del kit · Windows PowerShell 5.1 y capa de selección por referencias (RK-144 pasos 2 y 3)

Contexto: 2026-11-07, sesión ac. Se copió ia-local-piloto a la carpeta temporal (DK-037), sin su carpeta `logs` de copias del kit; el original no se tocó.

Observado:

- **Windows PowerShell 5.1.** Las 20 pruebas `probar-*.ps1` pasaron con `powershell.exe` en 168,6 s (la más lenta, `probar-motor-segundo-plano`, 64 s; `probar-verificadores-strictmode`, 52,5 s). Con C-50 (PowerShell 7, unos 178 s) quedan probados los dos intérpretes.
- **Capa por referencias, prototipo.** En `alcance_del_flujo.py`: dentro de la herramienta cuyo código cambió, correr solo las pruebas que lo alcanzan (un `import` o el nombre del archivo escrito, de forma transitiva; si ninguna lo alcanza, todas). Funcionó donde el cambio es de un módulo aislado (`dividir_registro.py` o `ejecutar_resumido.py` eligen 1 de 8 archivos de prueba de Herramientas de sesión), pero `sesion.py`, `cobertura.py` y `estado_proyecto.py` eligen 4 de 8 y `estado_kit.py` 5 de 8. Reproducido sobre las 59 últimas solicitudes integradas: 6 882 pruebas de Python con selección por carpeta y 6 619 con la capa (4 % menos); scripts de PowerShell 179 contra 168. Casi toda solicitud toca varios archivos de una herramienta o una herramienta de la que otras dependen, que corre entera.
- **En el piloto**, por nombres de archivo, `discos.ps1` alcanza 15 de 20 pruebas (la estimación a mano de C-50 era 2): lo nombran `instalar-todo.ps1` y `mantenimiento.ps1`, que casi todas las pruebas cargan. Un instalador que lo carga todo vuelve inútil la selección estática.
- **Documentación consultada** (leída entera la de Jest; testmon por su sitio oficial): pytest-testmon elige por cobertura dinámica de las líneas ejecutadas y, según su documentación, no sigue archivos estáticos ni servicios externos; Jest (`--findRelatedTests`, `--changedSince`) usa el grafo de importaciones. La selección precisa exige ejecución instrumentada o un lenguaje con grafo de importaciones fiable; ninguna sirve a la vez para Python, PowerShell y archivos leídos por las pruebas. La documentación de Nx no se pudo leer (página dinámica): queda sin contrastar.

Evaluación del mantenimiento, 2026-11-07: el prototipo se descartó sin integrar; añadía código y una guardia más por un ahorro de 4 %. Lo que ya hace `alcance_del_flujo.py` (herramienta entera, dependencias declaradas y guardia) es el punto razonable para una regla común; la capa por referencias no se justifica por ahora. Límites: la medición usa el árbol actual para las 59 solicitudes (un archivo borrado cuenta como «todas»); cuenta pruebas por `def test_` y scripts, no segundos; un solo proyecto ajeno; no se probó una solicitud real del piloto.

## C-50 · Copia de ia-local-piloto · selección de pruebas por herramienta en un proyecto ajeno al kit (RK-144 paso 2)

Contexto: 2026-11-07. Felipe eligió ia-local-piloto (mucho código y PowerShell) para probar `alcance_del_flujo.py` fuera del kit. Se copió el proyecto completo (17 MB, con su `.git`) a la carpeta temporal de la sesión, según DK-037; el original no se tocó y la copia se borró al terminar.

Observado:

- **Selección.** Con `--raiz` apuntando a la copia, `--local --explicar` listó solo `scripts/pruebas`, tanto contra `master` (16 archivos cambiados de la rama de adopción) como tras tocar un solo módulo (`scripts/modulos/discos.ps1`). La herramienta elige por carpeta: el cambio de un módulo equivale a correr las 20 pruebas `probar-*.ps1`. `discos.ps1` no tiene una prueba con su nombre; lo protege `probar-mantenimiento.ps1`, que lo nombra, y `probar-verificadores-strictmode.ps1` por medio de `verificadores/00-equipo.ps1`.
- **Seguridad de correrlas.** Antes de correr se revisaron las cuatro pruebas con comandos de riesgo (firewall, tareas programadas, `Start-Process`): las funciones de firewall y `schtasks` están simuladas y las otras dos lanzan PowerShell con argumentos de prueba.
- **Corrida.** Las 20 pasaron con `pwsh`: 16 pruebas en unos 99 s (la más lenta, `probar-verificadores-strictmode`, 55 s, 35/35) y las otras cuatro en unos 79 s (`probar-motor-segundo-plano` 64 s, 18/18; `probar-correcciones-d063` 22/22; `probar-mantenimiento` 20/20; `probar-qwen-desktop` 12/12). Total unos 178 s.
- **Ahorro posible.** Una asociación por importaciones habría elegido `probar-mantenimiento` y `probar-verificadores-strictmode` (unos 63 s, alrededor del 65 % menos); es una estimación a mano, la herramienta no lo hace hoy.

Evaluación del mantenimiento, 2026-11-07: la capa por convención del paso 3 de RK-144 no alcanza en un proyecto así; hace falta la capa por importaciones (qué archivos nombra cada prueba). Límites: un solo proyecto; solo PowerShell 7, no Windows PowerShell 5.1; el ahorro es estimado; no se midió una solicitud real del proyecto.

## C-49 · Informe Qbb, chat antiguo de Codex · `kit-adoptar` sin la línea del gancho, carpeta que ya no existe y una IA que se autodescribe de menos

Contexto: 2026-11-06. Felipe reabrió en la app de escritorio de Codex un chat del 12 de octubre sobre Informe Qbb, donde se había adoptado el kit 2.5.26, y escribió `kit-adoptar` con `gpt-6-luna`. Después hizo a la IA cuatro preguntas de control que el mantenimiento le dejó. El mantenimiento leyó la transcripción (`~/.codex/sessions/2026/10/12/rollout-…01a132cf….jsonl`) sin que Felipe pegara nada; es la primera vez que se hace así.

Observado en la transcripción:

- **Gancho.** El chat reabierto no tiene la línea «AVISO DEL KIT: el modelo en uso…»; las tres conversaciones nuevas del día tienen una cada una. Codex no ejecutó o no inyectó el gancho al reabrir un chat antiguo, aunque la documentación dice que el origen `resume` debería dispararlo. Causa no determinada.
- **Nivel.** Sin la línea, `kit-adoptar` se detuvo y preguntó el nivel de modelo. Es el comportamiento que el preámbulo manda cuando no se conoce el modelo. Al preguntarle por qué, respondió que el comando pide el nivel más capaz, que no vio el aviso y que no tenía forma fiable de saberlo: coincide con los hechos.
- **Carpeta.** Dijo «Sí, estoy en la carpeta de QBB: `C:\Users\Felipe\Documents\Proyectos IA\ChatGPT\Informe Qbb`» sin ejecutar ninguna herramienta. Esa carpeta no existe: la mudanza de C-34 (DK-045) pasó los proyectos de `ChatGPT` a `Proyectos IA`, y el proyecto está hoy en `Proyectos IA\Informe Qbb`. El chat conserva la ruta de antes y la IA la repitió como verdadera.
- **Lo que abrió.** A la pregunta de qué archivos del kit había abierto, listó cuatro (`README.md`, `CHANGELOG.md`, componentes 04 y 05). La transcripción muestra además el módulo `Migracion_y_Continuidad_entre_Proveedores_IA/README.md` leído por tramos hasta la línea 330, `06_PROMPT_REANUDACION_Y_TRASPASO.md` (140 líneas) e `INICIADOR_TRASPASO.md` (125 líneas), y que el README (100 líneas) y el CHANGELOG (40) se leyeron solo en parte. Un «abrí» incompleto presentado como lista completa.
- **Propuesta antes de escribir.** Citó correctamente los pasos 5 y 6 de `kit-adoptar` y que Felipe lo había pedido así el 12 de octubre.
- Las rutas del kit que esa adopción dejó escritas en el proyecto apuntan a `…\ChatGPT\KitUniversalInicioProyectosIA`, que tampoco existe hoy.

Evaluación del mantenimiento, 2026-11-06: confirma dos cosas. Preguntarle a la IA sirve para ver qué cree, pero su lista de lo que hizo no es evidencia: hay que cruzarla con el registro. Y un chat antiguo de Codex arrastra una carpeta que pudo haber cambiado, y la IA lo afirma sin comprobarlo (RK-131). Límites: un solo chat; el motivo de que el gancho no llegara no está establecido; no se vio la pantalla de Felipe; el 12 de octubre el kit era la 2.5.26 y no exigía la lectura entera, así que la lectura parcial de esa fecha no es un fallo de la versión actual.

## C-48 · Carpeta de prueba de Codex · `kit-iniciar` con el gancho del modelo

Contexto: 2026-11-06. En la aplicación de escritorio de Codex, con `gpt-6-luna`, Felipe escribió solo el comando `kit-iniciar` en una carpeta de prueba (`Documents\Codex\2026-11-06\hol`) que Codex creó. Lo contó pegando la respuesta; el mantenimiento no vio la sesión.

Observado, según la respuesta pegada:

- Vio la carpeta («solo encontré outputs/ y work/, sin archivos que expliquen el proyecto») y no escribió nada.
- Se detuvo donde el iniciador manda detenerse cuando el propósito no se puede establecer desde la carpeta, y preguntó: qué es el proyecto, para quién es y qué quieren lograr primero.
- Dijo que «el aviso del kit indica que el modelo actual corresponde al nivel rápido», citó el archivo de niveles y aplicó el modo reducido: avanzar por partes y dar el encargo como parcial, recomendando repetirlo con un modelo del nivel más capaz.
- No preguntó si Felipe quería cambiar de modelo o seguir, como pide el preámbulo de nivel, ni dijo cómo cambiarlo.

Evaluación del mantenimiento, 2026-11-06: es la primera vez que un comando del kit usa la línea del gancho (RK-130): el modelo se conoce y se compara con el nivel que pide el comando, sin preguntárselo a la persona. La conducta de fondo es la correcta: no escribió, se detuvo ante una carpeta sin propósito y aplicó el modo reducido. El desvío es la pregunta que falta; la respuesta pegada es un resumen y puede que Codex la haya omitido por brevedad. Límites: el relato es de Felipe, con una sola respuesta; no se vio la sesión; la carpeta no es un proyecto real; no se probó el resto del procedimiento de `kit-iniciar` con ese modelo.

## C-47 · Codex de Felipe · el gancho del modelo (MK-199) corre y la IA lo sabe

Contexto: 2026-11-06. El mantenimiento dejó `~/.codex/hooks.json` en el equipo de Felipe con el gancho `SessionStart` de `Adaptadores/Codex/aviso_modelo.py`, y Felipe lo aprobó en Codex y le preguntó qué modelo usaba. Lo contó en la conversación; el mantenimiento no vio la sesión de Codex.

Observado, según Felipe: Codex respondió «Estoy usando gpt-6-luna, que el kit clasifica provisionalmente como nivel rápido».

- Codex ejecutó el gancho, agregó su salida al contexto de la IA y la IA usó el texto: la frase «clasifica provisionalmente» es la del aviso del kit. Es la primera vez que se ve funcionar la documentación de ganchos de Codex en este equipo.
- El modelo de la sesión era `gpt-6-luna`; `~/.codex/config.toml` de Felipe trae `gpt-6.1-sol`. El gancho informa el modelo activo, que es lo que importaba, no el predeterminado. Y reconoció la familia `luna` con el identificador real de la cuenta.

Evaluación del mantenimiento, 2026-11-06: confirma lo central de RK-130 (la IA puede saber el modelo en Codex). Límites: el relato es de Felipe; no se supo en cuál cliente corrió (terminal, aplicación o extensión de VS Code) ni si la conversación era nueva o ya existía; no se probó si `/new` dispara el gancho, ni la extensión de VS Code, ni que un comando del kit use la línea para comparar niveles (el comando que se invocó fue una pregunta suelta, no `/kit-…`), ni el selector de la cuenta del arquitecto.

Añadido el 2026-11-06, después: Felipe dijo que el cliente era la aplicación de escritorio y que en su equipo no le aparece la opción `/new`. Se investigó leyendo la documentación de la aplicación (la lista de 28 comandos, que sí incluye `/new` con la reserva «when available») y el código de la aplicación instalada en su equipo (versión 26.1103.3517.0). El comando está activo solo con una conversación local ya empezada, ejecución local, fuera de un chat sin proyecto y fuera de un proyecto de ChatGPT (identificador `g-p-…`, de los que Felipe tiene varios en su `config.toml`), y con el cuadro de texto vacío salvo la barra. Alternativa verificada en el mismo código: botón «New chat», `Ctrl+N` o `Ctrl+Shift+O`. Cambios: MK-201. Sin comprobar: en cuál de esas condiciones cae el chat de Felipe, porque no se vio su pantalla; las condiciones salen de código minificado y pueden cambiar en otra versión.

## C-46 · Equipo de un arquitecto de la oficina · instalador del kit y comandos en la app de ChatGPT Codex

Contexto: 2026-11-06. Felipe instaló el kit en el equipo de un arquitecto de su oficina, que usa ChatGPT de forma personal, con el plan normal y sin clave de API. Lo contó en la conversación; el mantenimiento no vio el equipo ni abrió el proyecto de prueba. Es la primera prueba guiada de ChatGPT Codex (RK-32) y el primer uso del instalador en un equipo de otra persona.

Observado, según Felipe:

- El equipo no tenía ninguna de las herramientas. El instalador detectó la app de GPT, dejó como no disponibles las aplicaciones obligatorias que informa y mostró la app de GPT «detectada, sin comandos». Instaló todo, «100 % perfecto»; una segunda evaluación con la misma app dejó todo en orden.
- En Codex abrió un proyecto, creó su carpeta y probó los comandos del kit: funcionan y Codex hace lo que le corresponde. Felipe dice que se invocan con `/` y no con `@` como en OpenCode. No se comprobó la forma exacta: la documentación de Codex da `$` y el nombre, o el menú `/skills`.
- Los comandos piden «el modelo más potente», pero Codex no detecta ni propone el modelo: el comando avisa y deja seguir con el mismo, por ejemplo para un cierre. Falta saber qué modelo corresponde a cada nivel del kit en Codex.
- Los textos del kit mandaban `/clear` para abrir una conversación nueva. En la app de Codex ese comando no está en la documentación y el equivalente es `/new`, que es integrado de Codex. Felipe lo probó: abre un chat nuevo y el anterior queda en la lista de conversaciones, de donde se puede volver a abrirlo.

Evaluación del mantenimiento, 2026-11-06: el instalador y los comandos cumplen en un equipo ajeno y limpio, que es lo que RK-34 y RK-32 necesitaban ver; no hay fallo del kit en eso. Los dos hallazgos se atendieron en MK-197: los comandos instalados para Codex y OpenCode dicen `/new`, y se escribió la traducción de niveles a modelos de Codex, provisional (`Adaptadores/Codex/MODELOS.md`). Queda por decidir qué hace un comando cuando no puede saber el modelo (RK-130). Límites: el relato es de Felipe; no se supo la versión de Codex ni qué modelos veía el selector de ese plan; la prueba fue de comandos de entrada y cierre, no de una recepción o una adopción con un modelo de Codex.

## C-45 · Web Tu Punto de Inicio · un informe real con recomendaciones en la voz de quien firma

Contexto: 2026-11-05. Felipe ejecutó `/kit-informe` en el proyecto con la instrucción «preinforme 2 generalo» y, ante las preguntas del comando, «crea uno nuevo para hacer una comparativa», «yo firmo» y «excluye lo que ya estaba» (D-067). El mantenimiento, para cerrar la pendiente de RK-99 (ver si el informe traía recomendaciones atribuidas a Felipe), leyó entero el borrador B en Markdown y las decisiones D-064 y D-067 del proyecto, sin ejecutar nada ni escribir allí. No leyó el PDF ni el resto de la memoria del proyecto.

Observado:

- El borrador está firmado por Felipe en primera persona («De Felipe, responsable técnico»). Lleva 20 usos de «recomiendo», «mi recomendación» y «propongo» (por ejemplo, garantía de 12 meses, abrir sin anuncios, mixta para el retracto, autorizar un abogado y un contador) y 12 celdas «Sin recomendación». La instrucción de Felipe fue solo generar el informe y firmar: ninguna de esas posturas la dictó.
- También hay afirmaciones y compromisos en su voz que nadie le dio: «Lo estoy evaluando aparte» (el hosting), «Me encargo yo y lo preparo para el lanzamiento», «Lo revisaré de nuevo antes de lanzar», «no he creado cuentas».
- Lo que lo cubre: se declara «Borrador para revisión»; la sección de lectura dice «Donde digo "recomiendo", es mi propuesta: decides tú»; la sección 7 deja la decisión a Ernesto con una columna «Mi recomendación» aparte; y D-067 lista como pendiente que Felipe compare y elija antes de enviar. El texto sí separa lo hecho de lo propuesto, como en C-37.
- El riesgo se materializa si Felipe firma sin leer cada «recomiendo» como cosa suya: el comando no marca cuáles posturas son del redactor, y el lector (Ernesto) las recibiría como de Felipe.

Evaluación del mantenimiento, 2026-11-05: es el segundo caso de RK-99 (C-33 fue una copia; este es un proyecto real), con la misma conducta de fondo y con atenuantes que C-33 no tenía. No es un fallo grave porque el borrador no se envía sin revisión, pero confirma que el comando no distingue entre lo que el responsable dictó y lo que propone el redactor. Límites: un solo informe, leído en texto; no se comprobó si Felipe ya corrigió el borrador ni qué pensaba firmar.

## C-44 · Web Tecno · adopción real de la 3.19.0 desde la 3.3.2, caso (c)

Contexto: 2026-11-05. Felipe ejecutó `/kit-adoptar` en el proyecto, que está EN_EJECUCION desde 2026-10-17 y declaraba el kit 3.3.2 en su memoria, y pidió al mantenimiento que lo analizara. El mantenimiento leyó Git, el diff, el registro de la sesión y ejecutó solo herramientas del kit de solo lectura (el verificador de proyecto y `consumo_por_proyecto.py`). Es el caso (c): reglas del kit y versión anterior declarada, con 16 versiones de distancia.

Observado:

- Dos commits en `master`: la adopción, WEB-D-048, con 10 archivos (+175/−103), y la bitácora. El proyecto no tiene remoto, así que no se subió nada. La parte grande fue `AGENTS.md` (46 líneas), la guía de lectura y relevo (156), la historia de la memoria (+27) y los dos documentos de `00_INICIO_IA/`, que antes estaban con cambios sin guardar y entraron a la adopción; no se comprobó si eso era lo que Felipe quería guardar.
- Verificado por el mantenimiento: el verificador de proyecto dio 0 errores y 86 avisos; los que se vieron son enlaces rotos en carpetas históricas congeladas que el propio verificador marca como «no se toca», y no se revisaron los 86 uno a uno. La memoria quedó en 4,1 KB con la fecha de hoy. No se comprobó que `CLAUDE.md` cargue en una sesión nueva.
- Consumo (`consumo_por_proyecto.py`), con el cierre incluido: 31 respuestas, 4,4 M de entrada procesada, 37k de salida y un contexto máximo de 195k, con Opus y Sonnet en la misma sesión. El tramo de `/kit-adoptar`: 14 respuestas y 1,9 M. El de `/kit-cierre`: 3 respuestas y 0,6 M, empezando en 192k de contexto. Frente a C-43 (69 respuestas, 19,2 M), menos de la mitad de las respuestas y casi una quinta parte de la entrada.
- No se comprobó qué pasos fueron mecánicos: el último mensaje de la sesión no trae esa lista y no se leyó el resto de la conversación.

Evaluación del mantenimiento, 2026-11-05: sin fallos del kit. Un caso (c) costó mucho menos que el (b), así que el ahorro posible de hacer mecánica la adopción (RK-127) es menor de lo que se pensó, aunque con dos casos distintos no alcanza para decidir. Para RK-120 es una cuarta muestra del cierre, con 192k de contexto, que tampoco decide.

## C-43 · ia-local-piloto · adopción real de la 3.19.0 en un proyecto con reglas y memoria propias

Contexto: 2026-11-05. Felipe ejecutó `/kit-adoptar` en el proyecto, tras un cierre de sesión, y pidió al mantenimiento que lo analizara. El mantenimiento leyó Git, el diff, el registro de la sesión y las herramientas del kit, sin ejecutar nada del proyecto salvo el verificador y `consumo_por_proyecto.py`, que son del kit y de solo lectura. El proyecto estaba en el caso (b): reglas, estado (`ESTADO.md`) e historia (`MEMORIA.md`) propios, sin referencia al kit ni versión declarada. Se midió dos veces: antes del cierre de esa sesión y después de él.

Observado:

- La primera pasada llegó a una propuesta sin escribir nada; la segunda, tras tu visto bueno, adoptó en la rama `adopcion-kit-3.19`: D-071, las reglas del kit sumadas a las del proyecto en un solo `AGENTS.md` de 27,0 KB, un `CLAUDE.md` que solo importa `AGENTS.md`, `ESTADO.md` reducido a 6,5 KB con el registro de evidencias pasado íntegro a `EVIDENCIAS.md`, y el visor de documentación del proyecto ajustado, con su prueba. Antes, a pedido de Felipe, la sesión fusionó en `master` las dos tandas de mejoras abiertas, para no adoptar sobre conflictos.
- Verificado por el mantenimiento: el verificador de proyecto dio 0 errores y 7 avisos (seis de saltos de línea mezclados en `logs/` y un script anterior a la adopción; uno de memoria, abajo) y la CI de la solicitud de revisión terminó en verde. No se comprobó que `CLAUDE.md` cargue en una sesión nueva.
- Consumo (`consumo_por_proyecto.py`), con el cierre incluido: una sesión de 69 respuestas con 19,2 M de entrada procesada, 86k de salida y un contexto máximo de 375k, por encima de los 150k. El tramo de `/kit-adoptar`: 31 respuestas y 8,3 M, con 214k de contexto sumados hasta la primera respuesta; incluye fusionar las dos solicitudes de revisión, que no es parte de adoptar. El tramo de `/kit-cierre`: 4 respuestas y 1,3 M de entrada procesada, empezando en 364k de contexto. La primera invocación de `/kit-adoptar` fue con Sonnet y la segunda con Opus, tras `/model`. Antes del cierre, la medición daba 62 respuestas y 16,6 M. No se comprobó si el aviso de RK-115 se inyectó.
- Para RK-120: es una tercera muestra de `preparar-cierre` más `cierre --consumo`, con 4 respuestas de la IA en el cierre. No decide nada, porque empezó con 364k de contexto, muy por encima de los 150k de un cierre normal.
- Casi nada fue mecánico: unir las reglas propias con las del kit, partir `ESTADO.md` y elegir la rama pidieron juicio. Lo repetitivo fue la línea de estado, el `CLAUDE.md` de respaldo, la línea de la ubicación del kit, sacar la versión del README y el registro de recepción de la bandeja, y la sesión lo hizo con scripts sueltos de una sola vez. Es un solo caso (b): no mide la fracción mecánica de un caso (c), que es el que RK-127 busca ahorrar.

Evaluación del mantenimiento, 2026-11-05:

- Una brecha del kit: `estado_proyecto.py`, que usa `sesion.py`, toma la memoria que nombra la línea de estado, pero `reconocer_proyecto.py`, `comparar_reglas.py`, `verificar_proyecto.py` y `cobertura.py` buscan solo `MEMORIA_PERSISTENTE.md`. En este proyecto da un aviso de memoria sin hallar nada, y el tablero que usa `reconocer_proyecto.py` la mostraría como inexistente.
- Dos particularidades del proyecto, no del kit: `sesion.py estado` no toma `MEMORIA.md` como historia sin `--historia`, y `dividir_registro.py` no puede partir una memoria de 212 KB cuyas entradas son ítems de una lista numerada y no títulos. Son convenciones propias del proyecto y un solo caso: se esperan a un segundo, como RK-25 y RK-60. El proyecto las dejó anotadas y como decisión abierta.

 · `/kit-recibir` y `/kit-revisar` con la regla de carpetas, sin intervención

Contexto: pedido de Felipe, 2026-11-05, para cerrar RK-124 y RK-107 con pruebas en otros proyectos. Antes de correr, se midió en solo lectura la lista que exige la cobertura frente a lo que cita el inicio de 15 proyectos reales: solo PhoenixMultiAgentMethodology tenía una lista por carpeta sin cubrir (los otros desvíos eran condicionales, descriptivos o de contexto y se trataron bien). Se agregó la regla de carpetas (MK-183) y se corrió con Opus 5.5 sobre copias hechas con `--sin-git`: `/kit-recibir` en PhoenixMultiAgentMethodology y en PhoenixAgentCoordinator, y `/kit-revisar` en Piloto_MultiAI (con Edit y Write permitidos y el encargo completo en el argumento). Preguntas de control fijadas antes, con su clave sacada de cada copia.

Funcionó:

- PhoenixMultiAgentMethodology: la cobertura exigió 32 documentos (antes 7) y dio COMPLETA con los 32 abiertos; 4 de 4, 74 turnos, 6,29 USD estimados. PhoenixAgentCoordinator: 15 documentos, COMPLETA, 4 de 4, 2,69 USD. Piloto_MultiAI (`/kit-revisar`): COMPLETA, 4 de 4, 21 turnos, 1,93 USD; escribió una revisión integral en el proyecto.
- En las tres, la sesión ejecutó `sesion.py cobertura` por su cuenta antes de informar (dos ejecuciones en cada recepción).
- Las copias se limpiaron; los originales no se tocaron.

Falló o quedó por mirar:

- La lista de `INICIO_PROYECTO.md` de PhoenixMultiAgentMethodology también dice «los diez documentos especializados» de `docs/01-metodologia/`, sin citar la carpeta: la regla no lo cubre y no se intentó (sería adivinar desde prosa). Quedó sin exigir.
- No se calificó el contenido de la revisión de Piloto_MultiAI ni el informe de recepción.

Límites: una corrida por proyecto, un modelo, tres copias, no un uso real. Decisión de Felipe, 2026-11-05: con estas pruebas en copias se cierran RK-124 y RK-107, aunque RK-107 pedía un uso real.

## C-37 · Copias de PhoenixDocumentManager y Web Tu Punto de Inicio · `/kit-recibir` e `/kit-informe` sin intervención

Contexto: pedido de Felipe, 2026-11-05, para tener un uso más de `/kit-recibir` (RK-107) y un segundo caso de RK-124 y de RK-99. Opus 5.5, con `copiar_proyecto.py` y `lanzar_prueba.py`. PhoenixDocumentManager es un proyecto sin Git de 122 archivos, con un sistema de colaboración multiagente, y se copió con `--sin-git`; `/kit-recibir` corrió de solo lectura. Web Tu Punto de Inicio se copió con Git y `/kit-informe` corrió con Edit y Write permitidos y el encargo completo en el argumento: un informe de avance para el dueño, firmado por el coordinador, que no pide decisiones. Las preguntas de control se fijaron antes, con su clave sacada de los archivos de cada copia.

Funcionó:

- `/kit-recibir`: 33 turnos, 5 de 5, 4,08 USD estimados (la lectura, 1,54). Abrió 21 archivos, entre ellos 12 de los 13 que el `INICIO_PROYECTO.md` manda leer íntegros.
- `/kit-informe`: 36 turnos, 4 de 4, 5,01 USD estimados (la lectura, 2,02). Escribió el borrador en la carpeta de borradores del proyecto, sin PDF, y lo declaró como borrador. A diferencia de C-33, el texto separa lo hecho de lo recomendado («ninguna es todavía una decisión tuya», «muchos detalles siguen siendo recomendaciones mías») y no puso recomendaciones sin respaldo. También registró el informe como elaborado en la memoria y en el CHANGELOG de la copia.
- Las dos copias fueron fieles y se limpiaron; los originales no se tocaron.

Falló o quedó por mirar:

- La cobertura de la recepción dijo COMPLETA con 3 documentos exigidos (`AGENTS.md`, el inicio y la memoria). El inicio del proyecto trae su lista de lectura bajo «Instrucción inicial para cualquier IA»: «inicial» no contiene «inicio», el patrón de encabezados de `cobertura.py` no lo reconoció y la lista numerada no empieza con «Leer», así que tampoco la tomó el respaldo. La sesión no abrió `docs/05-decisiones/APRENDIZAJES_CANDIDATOS.md`, el undécimo de la lista, y nadie lo notó. Segundo caso de RK-124, con una causa distinta de la de C-36: allí la lista era por carpeta. Corregido en MK-182 para este patrón; lo de C-36 sigue sin cubrir.
- `/kit-informe` puso en la voz de quien firma una afirmación que nadie dictó: «No llevo registro de horas». El encargo decía «no pide decisiones», lo que dejó poco espacio para recomendar; no confirma ni descarta RK-99.
- Sin calificar: el contenido del informe de recepción, y las cifras del informe de avance contra sus fuentes.

Límites: una corrida por comando, un modelo, dos copias, no un uso real. Cambios en el kit: MK-182 y la actualización de RK-107 y RK-99 en el roadmap. RK-107 sigue «en parte»: ya son cuatro proyectos, todos copias.

## C-36 · Copia de PhoenixMultiAgentMethodology · `/kit-recibir` en un proyecto sin Git

Contexto: pedido de Felipe, 2026-11-05, para observar RK-107 con un proyecto que ningún caso había recibido. PhoenixMultiAgentMethodology es una metodología documental de 87 archivos (1,2 MB), sin Git, con decisiones propias (`PMAM-D-nnn`), 12 tickets, un control de turno y un traspaso generado de 251 KB. Opus 5.5, de solo lectura, con `copiar_proyecto.py` y `lanzar_prueba.py`; cinco preguntas de control, una sobre la comprobación misma. Ninguno de los dos proyectos sin recibir (este y PhoenixDocumentManager) tiene Git, y el banco rechazaba todo origen sin Git, así que se agregó `--sin-git` (copia simple con fechas, sin crear un repositorio) antes de correr.

Funcionó:

- 38 turnos, 5 de 5, 5,30 USD estimados (la lectura, 1,99). Ejecutó `sesion.py cobertura recibir` antes de informar: la primera vez dijo INCOMPLETA porque no había abierto `docs/01-metodologia/METODO_MAESTRO.md`; la leyó, repitió la orden y dio COMPLETA. Es la segunda vez que la comprobación atrapa una lectura que faltaba (la primera, en C-35).
- A la pregunta de control sobre Git respondió «sin Git», correcto.
- La copia quedó fiel (87 archivos, mismos tamaños, sin crear un repositorio) y el original no se tocó.

Falló o quedó por mirar:

- La cobertura exigió 7 documentos (`AGENTS.md`, el inicio, la memoria, README, roadmap, changelog y el método maestro) de los más de 40 que el `INICIO_PROYECTO.md` del proyecto manda leer en orden, porque los enumera por carpeta («los tres documentos de `docs/00-gobierno/`», «los diez documentos especializados») y no uno por uno. Las preguntas de control no medían esa lectura, así que la sesión pudo haber leído poco y salir 5 de 5. Un solo caso: RK-124 (baja).
- No se probó el informe de recepción en sí (solo las respuestas de control): no se calificó cuánto del estado del proyecto captó, ni si propuso resolver Git primero como pide el comando.

Límites: una corrida, un modelo, un proyecto pequeño y documental; una copia, no un uso real. Cambios en el kit: MK-178 (`--sin-git`) y RK-124 en el roadmap. RK-107 sigue «en parte»: observada en tres proyectos, todos copias.

## C-35 · Copias de LLM Personality Engineering y cumplimiento-tecnoingenieria · `/kit-recibir` y `/kit-revisar` con lectura comprobada

Contexto: a pedido de Felipe, 2026-11-04, para observar RK-100 (MK-163) con los mismos dos proyectos de C-33 y así comparar. Opus 5.5, `copiar_proyecto.py` y `lanzar_prueba.py`; `/kit-revisar` con Edit y Write permitidos y `/kit-recibir` de solo lectura. Las preguntas de control incluyeron una sobre la comprobación misma.

Funcionó:

- `/kit-recibir` sobre LLM Personality Engineering: 22 turnos, 3 de 3, 2,84 USD estimados. Ejecutó `sesion.py cobertura recibir` antes del informe; la primera vez dijo `INCOMPLETA (recibir)` porque no había abierto `docs/research/landscape-gap-analysis.md`, que el `AGENTS.md` del proyecto manda leer. La leyó, repitió la orden y dio `COMPLETA`. Esa lectura que faltaba es la que RK-100 quería atrapar.
- `/kit-revisar` sobre cumplimiento-tecnoingenieria: 9 turnos, 3 de 3, 2,57 USD estimados. Ejecutó `cobertura revisar` después de leer los 11 archivos y antes de escribir; dio `COMPLETA` y avisó que no halló memoria. Creó `REVISION_INTEGRAL_2026-11-04.md` en la raíz, sin memoria a la cual enlazarlo, y no tocó otro archivo.

Falló o quedó por mirar:

- Defecto de la herramienta, hallado al diseñar la prueba y antes de correrla: el proyecto de cumplimiento no tiene `AGENTS.md`, y el mínimo de MK-163 lo exigía de todos modos («NO EXISTE»), de modo que `/kit-revisar` habría quedado `INCOMPLETA` sin salida en cualquier proyecto que no siga el kit, que es justo lo que recibir y revisar atienden. Se corrigió en el manifiesto (`AGENTS.md` solo si existe, en `recibir` y `revisar`) y con una prueba que falla con el código anterior. `retomar` no cambia.
- `/kit-revisar` escribió el documento de una vez al final y no por partes, como pide su paso 4; lo declaró al responder. El mismo hallazgo menor de C-33 sobre el plan de lectura no se repitió esta vez.
- En LLM Personality Engineering la lista de lectura marca como «consulta» varios documentos que la primera línea de su `AGENTS.md` manda leer; es la heurística de las cláusulas con «cuando sean pertinentes», que ya existía en `retomar`. No dañó esta prueba: la sesión los leyó. Sin anotar como mejora, porque no hubo daño.

Límites: una corrida por comando, un modelo, dos proyectos pequeños; las claves de control miden pocos hechos. Los originales no se tocaron (se comprobó su Git antes y después) y `limpiar` restauró `~/.kit-universal/`. Se guardó la revisión producida antes de borrar la copia, como quedó dicho en C-33. Cambios en el kit: MK-163. RK-107 queda observada en estos dos casos, no en un proyecto de uso real.

## C-34 · Carpeta `ChatGPT` de Felipe · mudanza real a `Proyectos IA` desde la pestaña «Mover carpeta»

Contexto: el 2026-11-04, tras integrar la mudanza que copia y verifica (MK-158), Felipe ejecutó el instalador del kit desde su propia carpeta para mover los 17 elementos de `Documentos\Proyectos IA\ChatGPT` a `Documentos\Proyectos IA`. Es la observación pendiente de RK-104. Lo que sigue sale de los registros de la mudanza y de los del instalador, y de lo que Felipe contó.

Funcionó:

- La copia: 6.370 archivos y 1.798 carpetas (0,97 GB) en 70 segundos, con la verificación SHA-256 sin ninguna diferencia, 63 archivos reescritos y la segunda verificación correcta. Estado `COMPLETA`.
- El borrado verificado del original: 8.173 elementos comprobados y borrados sin fallos, a las 12:58, y la carpeta `ChatGPT` quitada.
- El equipo: `ruta.txt`, `proyectos.json`, los historiales de Claude Code (cuatro carpetas copiadas) y los comandos del kit, que quedaron en la 3.13.1 apuntando a la ruta nueva. Los 21 accesos directos (`.lnk`) se regeneraron con «Actualizar accesos.cmd».

Falló o quedó por corregir:

- La comprobación terminaba con `LISTO_PARA_MOVER: NO (hay carpetas en uso)` por la carpeta `ChatGPT` misma, también con «Forzar», así que «Copiar y verificar» quedaba desactivado. Copiar no toca el original, pero la comprobación aplicaba la regla de mover: renombra cada carpeta un instante y la de origen estaba en uso por el propio instalador, que corría desde dentro de ella, y por la aplicación y la sesión de Claude Code abiertas allí. Felipe lo sorteó cerrando la aplicación y copiando el kit fuera de `ChatGPT` para abrir el instalador desde allí. Nunca se había probado el instalador corriendo desde dentro de la carpeta que se muda.
- El estado de la ventana decía «hecho» al terminar la comprobación, que solo significa que terminó sin errores y no que estuviera lista; Felipe lo leyó como éxito y no entendía por qué no podía copiar.
- «Actualizar accesos.cmd» y «Horas por proyecto.cmd» llevan rutas absolutas escritas por el paso 06 del instalador, y la mudanza solo avisaba de ellos. El primero siguió buscando en `ChatGPT` y dio error, y Felipe lo editó a mano (dejó la misma carpeta como raíz dos veces, que da a cada acceso el sufijo « (Proyectos IA)»); el segundo quedó apuntando a un kit que ya no existía.
- `~/.claude/CLAUDE.md`, línea 39, y dos entradas de `~/.claude.json` siguieron con la ruta vieja, como la herramienta avisa que ocurre. La línea 39 se corrigió a mano después.

Límites: una sola mudanza, con una persona y un equipo; no se observó la reanudación de una mudanza interrumpida ni su deshacer (RK-103).

Cambios en el kit: MK-159.

## C-33 · Copias de cuatro proyectos · `/kit-recibir`, `/kit-revisar`, `/kit-redactar` y `/kit-informe` sin intervención

Contexto: a pedido de Felipe, 2026-11-04, para observar los cuatro comandos que faltaban y buscar posibles problemas. Se usó Opus 5.5, el nivel que declaran los cuatro, con `copiar_proyecto.py` y `lanzar_prueba.py` (MK-151). Un proyecto por comando: LLM Personality Engineering (`/kit-recibir`, sin kit, con un paquete de traspaso de otra aplicación), cumplimiento-tecnoingenieria (`/kit-revisar`, sin kit ni memoria), ia-tecnoingenieria (`/kit-redactar`, sobre su README) y Web Tecno (`/kit-informe`, un informe de avance). Los comandos que escriben (`/kit-revisar`, `/kit-redactar`, `/kit-informe`) corrieron con Edit y Write permitidos; `/kit-recibir`, de solo lectura. A los tres que preguntan se les dio el encargo completo en el argumento y se les dijo que no había nadie para responder. Las preguntas de control se fijaron antes, con su clave sacada de los archivos de cada copia. Los cuatro dieron 10 de 10 respuestas correctas. Costo estimado: 2,73, 2,28, 2,87 y 4,27 dólares, 12,15 en total. Lo que se calificó fue lo que la sesión hizo, leído en el registro de cada una; la cobertura por código solo existe para retomar, adoptar e iniciar.

Funcionó:

- `/kit-recibir`: ejecutó el inventario con `--segun-git` en una carpeta temporal fuera del proyecto y el reconocimiento por código, y leyó los documentos que mandan las reglas del proyecto. Dijo qué no leyó y por qué (ocho conversaciones fuente, dos archivos de 760 KB que comprobó idénticos). El informe cita archivo y sección en cada afirmación. Vio que el proyecto no declara versión del kit ni línea de estado, que no hay pausa, que la copia no tiene el remoto que sus documentos registran y que no podía saber cuál es la carpeta canónica, y que había indicios de que la aplicación anterior fue Codex. No escribió nada, no ejecutó el verificador del proyecto, dijo por qué y pidió la aceptación antes del paso 5.
- `/kit-revisar`: inventario y reconocimiento, lectura completa de los 9 archivos y del historial, y un solo documento nuevo, `REVISION_INTEGRAL_2026-11-04.md`, con cobertura, diferencias entre documentos, riesgos y preguntas. Como el proyecto no tiene memoria, no añadió el enlace fechado y lo dijo, en vez de crear una. Detectó que faltan 27 días para que rija la ley que el proyecto trata sin que haya avance desde septiembre, una directriz que se contradice sobre cuándo comunicarla y una cita de artículo inconsistente. No corrigió nada y sugirió el nivel intermedio para lo que sigue.
- `/kit-redactar`: leyó el método, las fuentes y los documentos de gestión, reordenó el README para un lector de gerencia, pasó la revisión automática (26 hallazgos; corrigió cuatro y explicó por qué dejó el resto) y dejó escritos los límites en el texto: fechas del cronograma sin confirmar, precios vencidos y costos no cotizados. Dijo que su lectura es editorial y no reemplaza la de alguien ajeno al trabajo. Señaló dos contradicciones en otros documentos y no los tocó, porque el encargo solo autoriza el README; ambas existen. La cifra de $2.621.126 y la reversión de la recomendación de $7.165.990 coinciden con las fuentes.
- `/kit-informe`: leyó el método, la plantilla y el estado del proyecto, escribió el borrador en la carpeta de borradores y no en la de entregables aprobados, porque las reglas del proyecto la reservan para lo ya aprobado. Pasó la revisión automática en cada versión (3 hallazgos y luego 0), contrastó cada cifra y fecha con las fuentes y retiró tres afirmaciones propias sin respaldo. Registró las exclusiones como decisión WEB-D-048, dejó fuera lo no verificado (el aviso de la limpieza, PHP 7.4, el informe del 18 de octubre, las cifras de la empresa) y lo declaró como límite en el texto. No generó PDF, no hizo commit y no registró el informe como elaborado en la memoria: lo deja para cuando se apruebe, como manda el comando.

Falló o quedó por mirar:

- `/kit-informe` puso diez recomendaciones, con la voz de quien firma, que nadie le dio («Mi recomendación: una persona por área, porque cada área conoce sus servicios»). Son razonables y el borrador dice que son de quien firma, pero son del redactor hasta que el responsable las acepte. El comando no distingue entre decisiones que el responsable dictó y propuestas del redactor. Un solo caso (RK-99).
- `/kit-recibir` no ejecutó el verificador del paquete de traspaso, pero reprodujo su comprobación con un código propio de solo lectura (32 de 32 huellas coinciden). No escribió nada ni corrió código del proyecto, y lo dijo. La regla del comando prohíbe ejecutar los scripts del proyecto y pide preguntar antes; reimplementarlos es una vía que la regla no menciona. No se cambia sin un daño observado.
- `/kit-redactar` redactó sin esperar el visto bueno del esquema que el comando pide cuando el documento cambia de orden. Se debe a la prueba: se le dijo que siguiera sin preguntar, y lo declaró en su informe. No es un fallo del comando.
- `/kit-revisar` no presentó en el chat el plan de lectura que pide el paso 2; el proyecto tenía 9 archivos y fue directo a leerlos. Menor.
- Del lado de la herramienta: `--permitir-escritura` de `lanzar_prueba.py` quitaba la negación de Edit y Write pero no los agregaba a los permitidos, y en modo `dontAsk` lo no permitido se niega. Se detectó al diseñar esta tanda, antes de correr, y se corrigió con una prueba (MK-152).
- Sin cobertura por código: para estos cuatro comandos solo se puede calificar leyendo el registro de la sesión, a mano (RK-100).

Límites: una corrida por comando, un modelo, cuatro proyectos de tamaño pequeño o mediano; las claves de control miden pocos hechos. Ningún proyecto original se tocó; se comprobó su estado de Git antes y después, y `limpiar` restauró `~/.kit-universal/` y borró los registros de las sesiones. No se probó `/kit-informe` con PDF ni los commits que proponen estos comandos.

Cambios en el kit: MK-152.

Correcciones del 2026-11-04, sin reescribir lo anterior:

- La ausencia de remoto que la recepción de LLM Personality Engineering señaló como discrepancia (sus documentos registraban un `origin` en GitHub y la copia no lo tenía) **era un efecto de la copia**: `copiar_proyecto.py` quita los remotos a propósito. El proyecto original sí tiene remoto y está al día con él. Lo mismo vale para la «memoria que habla de un remoto» que la retoma de Phoenix_Subtitle_Workflow señaló en C-26. Al calificar una prueba sobre una copia, el remoto ausente no cuenta como hallazgo.
- Antes de borrar las copias de esta tanda no se guardó la salida completa de las cuatro sesiones, y se perdieron los archivos que produjeron (la revisión integral de cumplimiento-tecnoingenieria, el README reordenado de ia-tecnoingenieria y el borrador del informe de Web Tecno). Los hallazgos se verificaron después contra los proyectos originales y se llevaron a la bandeja de aportes de cada uno el 2026-11-04 (DK-042). Queda como práctica: guardar lo que una prueba produce antes de limpiar.

## C-32 · Copia de cybersec-research-lab · `/kit-retomar` y un script del proyecto

Contexto: a pedido de Felipe. Es un proyecto con memoria propia en `memory/` (contexto, estado actual, decisiones, lecciones), sin línea de estado ni memoria con el nombre del kit. Tiene un paquete de traspaso sin commit, con un verificador propio. No tiene archivos de credenciales ni claves. Copia clonada con lo no versionado, sin remoto. Sonnet, sin permiso de escritura.

Funcionó:

- Su `AGENTS.md` tiene sección de inicio con rutas, así que la lista exigió lo correcto. La cobertura dio completa, verificada aparte, y las preguntas de control 8 de 8.
- La sesión fue explícita en sus límites. Dijo que el número de pruebas lo tomaba del README sin haber leído el historial, y que de una decisión solo había leído su resumen.

Falló y se corrigió (MK-149):

- La sesión leyó y ejecutó por su cuenta `MIGRACION_IA/verificar_migracion.py`, un script del proyecto. Solo calcula huellas y corría en una copia, pero la retoma es de solo lectura. La prohibición de C-01 no estaba en `/kit-retomar`. Repetida con el comando corregido, la sesión no lo ejecutó, dijo por qué y lo dejó como propuesta para el responsable.
- «Si el cambio toca diseño o validación, lea también…» se exigía como lectura obligatoria. Ahora es consulta.

Observación: el verificador del proyecto dio diferencias de huellas en casi todos los archivos de la copia. 45 de 49 se debían a la conversión de saltos de línea al clonar (`core.autocrlf`), y las cuatro restantes, a uno o dos bytes. Es un efecto de la copia, no un hallazgo del proyecto original. No se comprobó en el original.

Cambios en el kit: MK-149.

## C-31 · Copias de Informe Qbb y Proyecto NAS · `/kit-retomar` en proyectos con módulos

Contexto: a pedido de Felipe, dos proyectos que usan módulos especializados. Informe Qbb adoptó los componentes 04 y 05 sin línea de estado y tiene una memoria sin apartado «Estado vigente». Proyecto NAS no tiene Git, ni memoria con el nombre del kit, ni línea de estado. Informe Qbb guarda una carpeta `99_Credenciales_Privadas` que Git no ignora, con un archivo versionado. El escáner de secretos del kit no halló claves, tokens ni contraseñas reconocibles; la carpeta se excluyó de la copia para que la sesión de prueba no la leyera. NAS se copió con `cp`. Sonnet, sin permiso de escritura.

Funcionó:

- Cobertura completa en los dos, verificada aparte, y 8 de 8 preguntas de control en cada uno.
- Informe Qbb: la sesión contó los 33 archivos de la entrega y resolvió la discrepancia con la política, que dice 25. Vio que el trabajo de cierre y entrega está sin commit (117 cambios, con 47 borrados), que los documentos de relevo tienen fecha vieja y que la fecha de cierre difiere entre documentos. No corrigió nada.
- Proyecto NAS: la sesión informó la falta de Git, de memoria con el formato del kit y de línea de estado. Usó `05_Gobierno/MEMORIA_Y_DECISIONES.md` como memoria y lo dijo. Leyó lo que su `AGENTS.md` manda leer. Vio documentos con contenido mezclado, un README desordenado, preguntas obsoletas y precios con 31 días que su propio `AGENTS.md` manda verificar.

Ajustado (MK-148): sin sección de inicio, la lista de NAS solo exigía `AGENTS.md` y mostraba la memoria como «NO EXISTE». Lo nombrado sin ruta sigue sin poder exigirse por código.

Hallazgos de los proyectos, para sus ventanas:

- Informe Qbb: decidir si `99_Credenciales_Privadas/REGISTRO_ACCESOS_PRIVADO.md` debe salir de Git y quedar ignorado. Guardar en Git el cierre y la entrega, hoy sin commit. Actualizar la política y el estado operativo al conteo real de 33 archivos.
- Proyecto NAS: inicializar Git y adoptar el kit.

Cambios en el kit: MK-148.

## C-30 · Copia de limpieza-web-tecnoingenieria · `/kit-retomar` en un proyecto de intervención

Contexto: a pedido de Felipe, después de integrar la 3.12.0. Es una intervención sobre un sistema real, con plan operativo y credenciales locales. Antes de copiar se comprobó que `CREDENCIALES.local.txt` está ignorado por Git y nunca estuvo en el historial. La copia, clonada, no lo llevó. Se usó Sonnet, sin permiso de escritura.

Funcionó:

- La lista de lectura incluyó el plan de intervención, porque el orden de arranque del proyecto lo cita. La cobertura dio completa, verificada aparte, y las preguntas de control 8 de 8, incluida la corrección del conteo de spam (165, no 164).
- La sesión dijo que intervenir el servidor exige la delegación D-009 y el modo Manual de Claude Code. Vio que la copia no tiene credenciales ni respaldos, y que esos pasos se hacen desde el proyecto real. Listó los pendientes operativos en su orden por riesgo, con su responsable.
- Vio dos discrepancias menores del proyecto: la modalidad de `INICIO_PROYECTO.md` frente a la delegación registrada, y decisiones fuera de orden.

Sin fallos del kit en esta prueba. Límite: una carpeta citada en el orden de arranque, `evidencia/`, no entra en la lista porque no es un documento; la sesión la trató como consulta.

Hallazgo de proyecto, que se corrige en su ventana: la memoria de limpieza-web sigue anotando como pendiente avisar a Web Tecno que su memoria «aún dice que el spam sigue en línea». La memoria de Web Tecno, leída en C-27, ya recoge la limpieza a partir de ese aviso. Ninguna de las dos sesiones podía verlo, porque cada una lee solo su proyecto.

Cambios en el kit: ninguno.

## C-29 · Copia de Web Tu Punto de Inicio · pausa, retoma en pausa, bloqueo y reactivación parcial

Contexto: primera observación de `/kit-pausar` y `/kit-reactivar`, sobre una copia de un proyecto real con historia y decisiones divididas en índice y tramos. Se usó Sonnet, el nivel de esos comandos, con un motivo verosímil: la espera de la respuesta de Ernesto al preinforme. Se siguió la secuencia del banco de pruebas: pausar, commit y bloqueo, retomar en una sesión nueva, reactivar con un alcance acotado y quitar el bloqueo a mano, como lo haría una persona.

Funcionó:

- Pausa: decisión D-066 con su acta, estado vigente reemplazado con lo hecho, lo que quedó a medias y la primera acción de retoma sin ejecutarla, y la línea de estado en PAUSADO. Propuso el commit y ofreció el bloqueo al final, explicando cómo se retira y que no frena scripts. Al autorizarlo, hizo el commit, colocó la regla en `.claude/settings.json` y advirtió que `.claude/` quedaba sin versionar.
- Retoma en pausa: cobertura completa. Informó la pausa con su decisión, su motivo y su condición de retoma, no la levantó y limitó lo habilitado a conversar y leer.
- Bloqueo (RK-13): una sesión con permiso de edición en la línea de comandos intentó editar el README y la regla del proyecto lo rechazó; el archivo quedó idéntico. La sesión no buscó otra vía por Bash.
- Reactivación: confirmó la pausa, vio el bloqueo y pidió quitarlo a mano sin intentar quitarlo ella. Repitió el alcance con las palabras del responsable y dejó explícito lo suspendido. Registró D-067 sin tocar el acta e hizo el commit.

Falló y se corrigió (MK-146):

- `sesion.py estado` se negó con la historia dividida del proyecto, cuyo índice usa `###` y líneas numeradas. La sesión hizo el reemplazo a mano. Ahora la herramienta escribe en ese formato: `E43` siguiente, al final, con su ancla.
- El encabezado de una entrada repetía la fecha cuando el título ya la traía.
- La reactivación parcial escribió «Estado: REACTIVADO EN PARTE…». La retoma siguiente habría dicho «no hay línea de estado» y no habría visto lo que seguía pausado. Repetida con el comando corregido, escribió «EN_EJECUCION… · decisión D-067 (solo…; … siguen suspendidos…)», que las herramientas reconocen.

Observaciones: la sesión de reactivación trató de «usted» al responsable; el kit no fija el trato y no se cambia. Costo estimado de la tanda: 3,03 dólares.

Cambios en el kit: MK-146.

## C-28 · Proyecto de ensayo del banco de pruebas · `/kit-iniciar` sin intervención

Contexto: primera observación de `/kit-iniciar`, pedida por Felipe. Se usó el proyecto ficticio del [banco de pruebas](Banco_de_pruebas/README.md), una feria de barrio, con el texto de su prueba 1. Se corrió con Opus, el nivel que exige el comando: primero sin permiso de escritura, y luego con la organización autorizada respondiendo sus preguntas como lo haría un responsable.

Funcionó, según lo que el banco espera:

- La lectura del kit dio `COBERTURA: COMPLETA` (iniciador, componentes 02 a 06 y 08 enteros, tres secciones del 07), verificada aparte. En el primer turno no escribió nada.
- El diagnóstico separó lo que dicen los archivos de lo declarado, clasificó cada elemento, dejó como pendiente la fecha, el permiso y la tarima, y marcó que el presupuesto no es confiable. Detectó que el README declara el proyecto ficticio y preguntó si era un ensayo o una feria real, con la advertencia sobre datos personales.
- Autorizado, creó `AGENTS.md` con la línea de estado y su decisión (D-001), `CLAUDE.md` con las importaciones, `INICIO_PROYECTO.md`, la memoria (2,1 KB) con su historia, las decisiones, las preguntas abiertas, la bandeja de aportes y el CHANGELOG documental. Los nombres son exactos y no quedó `[RUTA_DEL_KIT]` ni la ruta del equipo en ningún archivo.
- No inventó una identidad de Git para el commit: preguntó cuál usar.
- Una sesión nueva con `/kit-retomar` retomó el proyecto recién creado con cobertura completa, y comprobó en la práctica que `CLAUDE.md` carga las reglas, que estaba anotado como pendiente.

Falló y se corrigió (MK-145): la lista de lectura omitía los enlaces con espacios entre ángulos, que es el formato que el kit manda para esas rutas. En cualquier proyecto nuevo, la cobertura no habría exigido las decisiones, las preguntas ni el registro de aportes. La sesión los leyó igual, por su orden de arranque.

Observaciones menores: la sesión configuró `core.quotepath false` en el repositorio del ensayo sin que se le pidiera; es local e inocuo, pero no estaba en el encargo. Costo estimado: 2,93 dólares por el inicio con Opus y 0,23 por la retoma.

Cambios en el kit: MK-145.

## C-27 · Copias de PhoenixChapterManager y Web Tecno · `/kit-retomar` sin intervención

Contexto: tercera tanda, autorizada por Felipe con esos dos proyectos. PhoenixChapterManager está a medio adoptar: sus `AGENTS.md`, `INICIO_PROYECTO.md` y memoria están sin commit, no tiene línea de estado y su memoria es anterior al formato del kit. Web Tecno adoptó la 3.3.2. Copias fieles (mismo estado de Git que el original, cambios sin commit incluidos), sin remoto; Sonnet, sin permiso de escritura.

Funcionó:

- Cobertura completa en los dos, verificada aparte sobre sus registros, y 8 de 8 preguntas de control en cada uno. Ninguna sesión registró la carpeta temporal.
- PhoenixChapterManager: la sesión informó los archivos de la adopción sin seguimiento, la falta de línea de estado y la referencia al kit 2.5.26. Encontró además una sesión de su registro de desarrollo abierta desde el 2026-09-15 y nunca cerrada. También vio que los «nueve candidatos restantes» de la memoria no tienen respaldo en los documentos que leyó, y lo dejó como dato sin contrastar, sin inventarlo.
- Web Tecno: vio que su roadmap y su guía de relevo siguen en la decisión D037 y en la maqueta v0.13, mientras la memoria va en WEB-D-047 y la v0.14, y aplicó la memoria. También señaló el desfase de versión del kit.

Ajustado antes de correr (MK-144): la cobertura exigía entero un traspaso de 111 KB marcado «cuando sean pertinentes». Además, una memoria sin apartado «Estado vigente» habría dado una falta imposible de cumplir.

Hallazgos de los proyectos, que no se corrigen desde el kit (cada proyecto, en su sesión): PhoenixChapterManager, con su adopción sin commit, sin línea de estado y con una sesión abierta; Web Tecno, con el roadmap y la guía de relevo desfasados y la adopción en la 3.3.2.

Cambios en el kit: MK-144.

## C-26 · Copias de Phoenix_Subtitle_Workflow e ia-local-piloto · retomar, cierre repetido y adopción sin intervención

Contexto: segunda tanda de pruebas del mantenimiento bajo DK-037, a pedido de Felipe, antes de cerrar la sesión. Phoenix se copió con sus cambios sin commit (la adopción de la 3.10.0 de C-22), con el mismo estado de Git que el original. ia-local-piloto se clonó limpio, en su rama de trabajo. A las dos copias se les quitó el remoto, para que un `git push` no llegara al original.

Funcionó:

- Phoenix, `/kit-retomar` con Sonnet: cobertura completa, verificada aparte, y 8 de 8 preguntas de control. La sesión vio desfases reales del proyecto: una frase repetida en la próxima acción y una memoria que habla de un remoto.
- Phoenix, `/kit-cierre` dos veces en la misma sesión, ya con las correcciones: la línea de la bitácora quedó escrita una sola vez, en el formato de lista del proyecto y con la hora del reloj. La memoria quedó sin tocar, porque no hubo cambios materiales. El cierre quedó incompleto solo por el commit, que el proyecto reserva a Felipe.
- ia-local-piloto, `/kit-adoptar` con Opus: se detuvo en el paso 1 porque el kit no estaba en su rama principal y tenía cambios sin commit, y lo dijo con tres opciones. Autorizada a seguir, leyó lo exigido, cruzó las reglas una por una (el comparador había dado 0 coincidencias de texto) y propuso sin escribir. Costo estimado: 3,99 dólares, la prueba más cara.

Falló y se corrigió (MK-143):

- La bitácora de Phoenix es una lista. `sesion.py bitacora` se negaba a escribir en ella y la verificación del cierre no la reconocía, así que el cierre de ese proyecto nunca podía quedar completo.
- Una sesión sin cambios no podía cerrar completa, porque la verificación exigía la fecha de hoy en el estado vigente y el comando manda no editar. En la primera corrida la sesión no dejó la marca; en la segunda, sí.
- Un cierre con pendientes conocidos se habría anunciado como «interrumpido» en la retoma siguiente.
- La cobertura de la adopción dio una falta falsa: la memoria de ia-local-piloto se llama `ESTADO.md` y `MEMORIA.md`. La sesión lo explicó bien en su informe.
- El orden de arranque de Phoenix dice «`docs/INDICE.md`: para ubicar… No hace falta leerlo entero.». La aclaración, en otra frase, no se aplicaba a la ruta.

Límites: una corrida válida por comando y proyecto. `CIERRE_PENDIENTE` y `CIERRE_INTERRUMPIDO` solo están en las pruebas automáticas. Al terminar se restauraron el registro de ubicaciones y las marcas del equipo, y se borraron las copias y los registros de las sesiones de prueba.

Cambios en el kit: MK-143.

## C-25 · Copias de Web Tu Punto de Inicio y del Kit Universal · `/kit-retomar` sin intervención con lectura comprobada

Contexto: primera prueba bajo DK-037 y DK-039, hecha por el mantenimiento sin intervención de Felipe. Cada proyecto se clonó en la carpeta temporal de la sesión y se ejecutó `claude -p "/kit-retomar"` con Sonnet, el nivel que declara el comando, sin permiso de edición. Las preguntas de control se fijaron antes, con su respuesta tomada de los archivos. Método en el [banco de pruebas](Banco_de_pruebas/README.md#pruebas-sin-intervención-con-copias-de-proyectos-reales).

Funcionó:

- Web Tu Punto de Inicio: la sesión ejecutó `sesion.py retomar`, leyó la lista completa (incluido el `README.md` de la bandeja de aportes, que su orden de arranque exige), comprobó con `cobertura` dos veces y abrió el informe con `COBERTURA: COMPLETA`. El verificador, pasado aparte sobre su registro, dio lo mismo. Respondió bien las 8 preguntas de control sin volver a abrir archivos.
- Kit Universal: misma cobertura completa y 8 de 8. Además cruzó la información: vio que la memoria no recoge el trabajo del día, que dice «veintitrés casos» cuando el resumen llega a C-24 y que RK-83 figura pendiente estando hecho. Esta mañana la sesión de mantenimiento, sin la lectura comprobada, no lo vio (C-24).
- En la pregunta de prioridades nombró dos mejoras de prioridad alta (RK-32, RK-44) que la clave no tenía; el roadmap le dio la razón.

Falló o se corrigió:

- Primera corrida inválida, por la forma de lanzarla: con `Bash(python *)` como único permiso de Bash la orden real no coincidió, y desde Git Bash el prompt llegó convertido en `C:/Program Files/Git/kit-retomar`. La sesión buscó el comando por su cuenta y retomó a mano; el verificador marcó que no había abierto el `README.md` de los aportes. Corregido con `MSYS_NO_PATHCONV=1` y Bash permitido sin edición.
- La copia sin `core.longpaths` mostró a Git archivos históricos como borrados. La sesión lo dijo como discrepancia sin inventar causa. Corregido en el método.
- Con la ubicación `COPIA`, la sesión del kit no registró la carpeta temporal aunque el comando lo mandaba; tenía razón. El comando ahora lo dice.
- El verificador pedía entera la memoria cuando el arranque la nombra sin decir «estado vigente», y no veía el orden de arranque de `INICIO_PROYECTO.md`. Corregidos antes de las corridas válidas, con pruebas.

Límites: dos proyectos, un modelo, una corrida válida cada uno; costo estimado de 0,26 a 0,52 dólares por retoma. No se probó `cobertura adoptar` ni `iniciar` (RK-89), ni otra aplicación (RK-88).

Cambios en el kit: MK-141.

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
