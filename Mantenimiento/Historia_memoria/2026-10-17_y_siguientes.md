# Historia de la memoria del mantenimiento del kit — desde 2026-10-17

Tramo de la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md). La entrada más reciente va primero.

## 2026-11-05 · Documento de arquitectura del kit (MK-179)

Felipe aportó un borrador formulado con Claude (versión 3.16.0) y pidió integrarlo como base de lectura para ingeniería. Se partió en lo estable y lo que caduca, se contrastaron las cifras con el repositorio y se dejó sin inventario ni casos con nombre. Va en la raíz, enlazado desde el README y la pestaña Guías. Felipe delegó el versionado en el esquema de CONTRIBUTING: no sube la versión.

Estado que dejó de ser vigente: Kit 3.17.0 con la #198 integrada en main y MK-176 a MK-178 sin publicar; sin documento de arquitectura. Quedaba por decidir el versionado de esas unidades, y Felipe lo delegó en el esquema de CONTRIBUTING: no suben la versión.

## 2026-11-05 · Versión 3.17.0, mudanza con previsión y revisión de rutas, RK-107 en un proyecto sin Git

Este apartado se reemplaza en cada cambio y no pasa de unos 8 KB (DK-046). Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.16.0** publicada el 2026-11-04 (MK-168 a MK-170). Núcleo: el estado vigente cabe en unos 8 KB y `sesion.py estado` avisa de lo que sale sin lugar en otro documento (MK-169, DK-046). Herramientas: la mudanza de carpetas recalcula los enlaces relativos y hace un barrido final que la deja `INCOMPLETA` si queda algo sin resolver (MK-168). Comandos instalados en 3.16.0.
- Sin publicar: **MK-173, RK-119 y DK-047**: `tiempo_por_proyecto.py` y `consumo_por_proyecto.py` cuentan una sola copia por sesión y unen las sesiones anteriores a la mudanza con la carpeta nueva (horas de 124:19 a 75:51, sin cambio de versión). RK-116 descartada: se mantienen la lectura entera y el tope de 8 KB; **MK-174, RK-123 y RK-80**: el flujo de GitHub corre las pruebas de `Adaptadores/Claude_Code/pruebas` y `Adaptadores/Comandos_del_kit/pruebas`, y `consumo_por_proyecto.py --actual` agrega la línea «proyecto entero», que `/kit-cierre` dice sin las horas; Versión **3.17.0** publicada el 2026-11-04 con MK-171 a MK-175 (el aviso de largo de conversación, las correcciones de herramientas, la mudanza sin doble conteo y las pruebas de los adaptadores en el flujo); **MK-176 y RK-109**: «Comprobar» de la mudanza prevé los restos de la ruta antigua antes de copiar (3 pruebas; probar-mover.ps1 11 de 11 en las dos PowerShell); con una carpeta grande tarda minutos (RK-111); **MK-177, RK-110 y RK-111**: `sesion.py ubicacion` y `retomar` auditan en solo lectura un proyecto movido (línea `restos:`); el barrido de restos descarta antes los textos sin enlaces (de 12,7 s a 5,8 s sobre seis carpetas reales) y la comprobación muestra el avance; **MK-178, RK-112 y RK-107**: el instalador revisa y repara las rutas de la última mudanza (botones nuevos, sin pulsar en una ventana real) y el banco copia proyectos sin Git con `--sin-git`; `/kit-recibir` observado en una copia de PhoenixMultiAgentMethodology (C-36: 5 de 5, cobertura INCOMPLETA y luego COMPLETA, 5,30 USD).
- Sin publicar, ambas integradas en `main`: **MK-171, RK-115**, aviso automático de largo de conversación: gancho `UserPromptSubmit` (`Adaptadores/Claude_Code/aviso_conversacion.py`) que no escribe nada bajo 150k tokens de contexto y, desde ahí, una línea que recomienda `/kit-cierre` y `/clear`; 11 pruebas nuevas. Gancho **activo desde el 2026-11-04 en `~/.claude/settings.json` de Felipe**, fuera del repositorio (el sistema bloquea que Claude edite ese archivo). La documentación oficial confirma el texto plano por stdout, `transcript_path` y los 30 s; no confirma `hookSpecificOutput.additionalContext` (no se usó) ni si se dispara con `/clear`. **Observado el 2026-11-04** en esta conversación: el aviso llegó con 165k y 168k tokens de contexto, la IA lo transmitió y Felipe lo vio; en los diez mensajes bajo 150k el registro no tiene ningún evento del gancho. `[INFERIDO]` Que la salida vacía no inyecte nada se deduce de esa ausencia y de las 11 pruebas; no se distingue de que el gancho no corriera. **MK-172, RK-118 y RK-113**: siete correcciones de herramientas y documentos de una revisión externa, sin cambio de versión. `unidad.py registrar` ya no depende de frases fijas de la memoria; cinco herramientas deciden la codificación de salida por la del flujo; el reconocimiento de versión acepta «Kit Universal X.Y.Z» y prefiere la línea de estado; manual (200 KB) y README al día; el banco de pruebas comprueba la lectura de `recibir` y `revisar`; `comprobar_kit.py` cruza la cabecera de versión del manual. Pruebas de Python y `comprobar_kit.py` en verde, y el flujo de GitHub.
- RK-121 (baja): el anexo de migración dice «referencia kit 3.6.0» y su README 3.16.0; confirmar si sigue valiendo y decidir si `comprobar_kit.py` cruza «referencia kit X» (hoy no, para no marcar en rojo una referencia quizá deliberada).
- Auditoría externa de Gemini, 2026-11-04 (dos rondas, contrastadas): se descartó volcar las lecturas de la retoma por la salida de `sesion.py` (Bash trunca a 30.000 caracteres y repetiría el fallo de C-24). Con la caché leída a 0,1 veces, el arranque entero pesa unos 70k tokens equivalentes y quitar un turno ahorra unos 14k: no justifica tocar la retoma. Felipe descartó el índice de RK-116 y dejó la lectura entera y el tope de 8 KB (DK-047); se reabre si el estado pasa de unos 7,5 KB en una sesión real. Cierre agrupado anotado como RK-120 (baja, medir primero). Cada afirmación de Gemini sobre los ganchos se verifica en la documentación: falló una vez.
- Ahorro de tokens, medición del 2026-11-04: el primer turno trae 46 a 48k de contexto fijo; la lectura de una retoma suma unos 39k; tres sesiones largas llegaron a 540k a 920k de contexto, contra 13 a 21 millones de entrada acumulada en las de 100 a 150 turnos. La entrada acumulada es sobre todo caché leída, más barata.
- Reparados los 124 enlaces rotos de Migración IA que dejó la mudanza `ChatGPT` a `Proyectos IA` (C-34); quedan dos claves viejas en `~/.claude.json`, sin permisos: MK-160 no se aplicó al archivo real porque Claude Code lo reescribe mientras corre.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-047. DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA`. DK-042: notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Sin observar: que una IA siga la regla del registro dividido (RK-63); el aviso de MK-169 en un cierre real con estado grande; la ventana del instalador con una mudanza `INCOMPLETA` y la mudanza sobre una carpeta real (MK-168); la ventana de la mudanza con una persona delante (MK-159, MK-161); el uso de las marcas de MK-162 por una IA; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`; el gancho en `~/.claude/settings.json`.
- Pedido de Felipe, 2026-11-04: `Horas por proyecto.cmd` llama a `tiempo_por_proyecto.py` por ruta y ya calcula sin doble conteo (MK-173). Queda ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre`, sin las horas (RK-80).
- Qué sigue, en orden: (1) RK-115 observada: decidir con Felipe si MK-171 a MK-173 salen en una versión (no cambian reglas del núcleo, así que no la exigen) y proponer RK-123. (2) RK-80, la línea de tokens del proyecto en `/kit-cierre`, con las cifras ya sin doble conteo. (3) RK-109, que «Comprobar» de la mudanza prediga los restos (alta); después RK-112, RK-110 y RK-111. (4) RK-107, sobre una copia: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (5) De Felipe: decidir RK-69. MK-162 ya hizo la vigencia y las etiquetas de certeza; quedan el campo de «quién verificó» y los archivos de correcciones y preguntas abiertas, que el kit cubre en parte (`[INFERIDO]`, correcciones con fecha, marcas y roadmap). Recomendación de Claude: esperar un caso (una retoma que se apoyó en un dato generado como verificado, o una corrección perdida) y cerrarla con un DK si Felipe lo confirma. (6) RK-99 espera un segundo caso. (7) Sin prioridad: RK-117, RK-120, RK-121, RK-122 (capa común de lectura de registros), RK-103 y RK-61. RK-123 (media): el flujo de GitHub no corre las pruebas del adaptador de Claude Code.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · RK-119 aplicada, RK-116 descartada y aviso de RK-115 observado

Este apartado se reemplaza en cada cambio y no pasa de unos 8 KB (DK-046). Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.16.0** publicada el 2026-11-04 (MK-168 a MK-170). Núcleo: el estado vigente cabe en unos 8 KB y `sesion.py estado` avisa de lo que sale sin lugar en otro documento (MK-169, DK-046). Herramientas: la mudanza de carpetas recalcula los enlaces relativos y hace un barrido final que la deja `INCOMPLETA` si queda algo sin resolver (MK-168). Comandos instalados en 3.16.0.
- Sin publicar: **MK-173, RK-119 y DK-047**: `tiempo_por_proyecto.py` y `consumo_por_proyecto.py` cuentan una sola copia por sesión y unen las sesiones anteriores a la mudanza con la carpeta nueva (horas de 124:19 a 75:51, sin cambio de versión). RK-116 descartada: se mantienen la lectura entera y el tope de 8 KB.
- Sin publicar, ambas integradas en `main`: **MK-171, RK-115**, aviso automático de largo de conversación: gancho `UserPromptSubmit` (`Adaptadores/Claude_Code/aviso_conversacion.py`) que no escribe nada bajo 150k tokens de contexto y, desde ahí, una línea que recomienda `/kit-cierre` y `/clear`; 11 pruebas nuevas. Gancho **activo desde el 2026-11-04 en `~/.claude/settings.json` de Felipe**, fuera del repositorio (el sistema bloquea que Claude edite ese archivo). La documentación oficial confirma el texto plano por stdout, `transcript_path` y los 30 s; no confirma `hookSpecificOutput.additionalContext` (no se usó) ni si se dispara con `/clear`. `[INCOMPLETO]` Sin observar: que el aviso llegue a la conversación y que la IA lo transmita, y que la salida vacía no inyecte nada. **MK-172, RK-118 y RK-113**: siete correcciones de herramientas y documentos de una revisión externa, sin cambio de versión. `unidad.py registrar` ya no depende de frases fijas de la memoria; cinco herramientas deciden la codificación de salida por la del flujo; el reconocimiento de versión acepta «Kit Universal X.Y.Z» y prefiere la línea de estado; manual (200 KB) y README al día; el banco de pruebas comprueba la lectura de `recibir` y `revisar`; `comprobar_kit.py` cruza la cabecera de versión del manual. Pruebas de Python y `comprobar_kit.py` en verde, y el flujo de GitHub.
- RK-121 (baja): el anexo de migración dice «referencia kit 3.6.0» y su README 3.16.0; confirmar si sigue valiendo y decidir si `comprobar_kit.py` cruza «referencia kit X» (hoy no, para no marcar en rojo una referencia quizá deliberada).
- Auditoría externa de Gemini, 2026-11-04 (dos rondas, contrastadas): se descartó volcar las lecturas de la retoma por la salida de `sesion.py` (Bash trunca a 30.000 caracteres y repetiría el fallo de C-24). Con la caché leída a 0,1 veces, el arranque entero pesa unos 70k tokens equivalentes y quitar un turno ahorra unos 14k: no justifica tocar la retoma. Felipe descartó el índice de RK-116 y dejó la lectura entera y el tope de 8 KB (DK-047); se reabre si el estado pasa de unos 7,5 KB en una sesión real. Cierre agrupado anotado como RK-120 (baja, medir primero). Cada afirmación de Gemini sobre los ganchos se verifica en la documentación: falló una vez.
- Ahorro de tokens, medición del 2026-11-04: el primer turno trae 46 a 48k de contexto fijo; la lectura de una retoma suma unos 39k; tres sesiones largas llegaron a 540k a 920k de contexto, contra 13 a 21 millones de entrada acumulada en las de 100 a 150 turnos. La entrada acumulada es sobre todo caché leída, más barata.
- Reparados los 124 enlaces rotos de Migración IA que dejó la mudanza `ChatGPT` a `Proyectos IA` (C-34); quedan dos claves viejas en `~/.claude.json`, sin permisos: MK-160 no se aplicó al archivo real porque Claude Code lo reescribe mientras corre.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-046. DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA`. DK-042: notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Sin observar: el aviso de RK-115; que una IA siga la regla del registro dividido (RK-63); el aviso de MK-169 en un cierre real con estado grande; la ventana del instalador con una mudanza `INCOMPLETA` y la mudanza sobre una carpeta real (MK-168); la ventana de la mudanza con una persona delante (MK-159, MK-161); el uso de las marcas de MK-162 por una IA; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`; el gancho en `~/.claude/settings.json`.
- Pedido de Felipe, 2026-11-04: `Horas por proyecto.cmd` llama a `tiempo_por_proyecto.py` por ruta y ya calcula sin doble conteo (MK-173). Queda ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre`, sin las horas (RK-80).
- Qué sigue, en orden: (1) Observar el aviso de RK-115 en la próxima conversación larga y publicar con él la versión que corresponda. (2) RK-80, la línea de tokens del proyecto en `/kit-cierre`, con las cifras ya sin doble conteo. (3) RK-109, que «Comprobar» de la mudanza prediga los restos (alta); después RK-112, RK-110 y RK-111. (4) RK-107, sobre una copia: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (5) De Felipe: decidir RK-69 (ver el análisis de la sesión). (6) RK-99 espera un segundo caso. (7) Sin prioridad: RK-117, RK-120, RK-121, RK-122 (capa común de lectura de registros), RK-103 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · RK-118 aplicada: siete correcciones de una revisión externa (MK-172)

Este apartado se reemplaza en cada cambio y no pasa de unos 8 KB (DK-046). Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.16.0** publicada el 2026-11-04 (MK-168 a MK-170). Núcleo: el estado vigente cabe en unos 8 KB y `sesion.py estado` avisa de lo que sale sin lugar en otro documento (MK-169, DK-046). Herramientas: la mudanza de carpetas recalcula los enlaces relativos y hace un barrido final que la deja `INCOMPLETA` si queda algo sin resolver (MK-168). Comandos instalados en 3.16.0.
- Sin publicar: **MK-171, RK-115**, aviso automático de largo de conversación: gancho `UserPromptSubmit` (`Adaptadores/Claude_Code/aviso_conversacion.py`) que no escribe nada bajo 150k tokens de contexto y, desde ahí, una línea que recomienda `/kit-cierre` y `/clear`. 11 pruebas nuevas; comprobado contra el registro real de la sesión. Integrado en `main`. Gancho **activo desde el 2026-11-04 en `~/.claude/settings.json` de Felipe**, fuera del repositorio; el sistema bloquea que Claude edite ese archivo, así que lo pegó él. La documentación oficial de los ganchos confirma el texto plano por stdout, `transcript_path` y los 30 s de límite; no confirma `hookSpecificOutput.additionalContext` en texto literal (no se usó) ni si se dispara con `/clear`. `[INCOMPLETO]` Sin observar: que el aviso llegue a la conversación y que la IA lo transmita, y que la salida vacía no inyecte nada; MK-172, RK-118 y RK-113 aplicadas en una sola solicitud (siete correcciones de herramientas y documentos; sin cambio de versión).
- Auditoría externa de Gemini, 2026-11-04 (dos rondas, contrastadas): se descartó volcar las lecturas de la retoma por la salida de `sesion.py` (Bash trunca a 30.000 caracteres, máximo 150.000, y repetiría el fallo de C-24). Con la caché leída a 0,1 veces, el arranque entero pesa unos 70k tokens equivalentes y quitar un turno ahorra unos 14k: no justifica tocar la retoma. Recomendación de Claude: descartar el índice de RK-116 y mantener la lectura entera y el tope de 8 KB; decide Felipe. Cierre agrupado anotado como RK-120 (baja, medir primero). Lo de Gemini sobre los ganchos falló una vez (decía lo contrario de `PostToolUse`): cada afirmación suya se verifica en la documentación.
- Ahorro de tokens, medición del 2026-11-04: el primer turno trae 46 a 48k de contexto fijo; la lectura de una retoma suma unos 39k; tres sesiones largas llegaron a 540k a 920k de contexto y 136 a 371 millones de entrada acumulada, contra 13 a 21 millones en las de 100 a 150 turnos. La entrada acumulada es sobre todo caché leída, más barata; no se convirtió a costo.
- Reparados el 2026-11-04 los 124 enlaces rotos de Migración IA que dejó la mudanza `ChatGPT` a `Proyectos IA` (C-34); quedan dos claves viejas en `~/.claude.json`, sin permisos: MK-160 no se aplicó al archivo real porque Claude Code lo reescribe mientras corre.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-046. DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA`. DK-042: notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Sin observar: el aviso de RK-115 (arriba); que una IA siga la regla del registro dividido (RK-63); el aviso de MK-169 en un cierre real con estado grande; la ventana del instalador con una mudanza `INCOMPLETA` y la mudanza sobre una carpeta real (MK-168); la ventana de la mudanza con una persona delante (MK-159, MK-161); el uso de las marcas de MK-162 por una IA; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`; el gancho en `~/.claude/settings.json`.
- Pedido de Felipe, 2026-11-04, aplazado por él para cuidar el uso semanal (68 % usado; se reinicia el viernes 6 a las 8:00) `[PREVISTO]`: revisar `Horas por proyecto.cmd` (en `Desktop\Proyectos IA`; lo corre `tiempo_por_proyecto.py`) y comprobar si calcula bien; y ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre` (RK-80), sin las horas. Va junto con RK-119.
- Qué sigue, en orden: (1) Observar el aviso de RK-115 en la próxima conversación larga y publicar con él la versión que corresponda. (2) RK-119, el doble conteo de horas y tokens tras la mudanza (confirmarlo ejecutando las herramientas; incluye la capa común de lectura de registros, hoy repetida en `tiempo_por_proyecto.py`, `consumo_por_proyecto.py`, `cobertura.py`, `mover_proyecto.py`, `mover_carpeta.py` y `mudanza_verificada.py`). (3) RK-109, que «Comprobar» de la mudanza prediga los restos (alta); después RK-112, RK-110 y RK-111. (4) RK-107, sobre una copia: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (5) De Felipe: decidir RK-116 (recomendación: descartar) y RK-69. (6) RK-99 espera un segundo caso. (7) Sin prioridad: RK-117, RK-120, RK-103 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · RK-115 aplicada: aviso de largo de conversación (MK-171), auditoría de Gemini contrastada y RK-120 anotada

Este apartado se reemplaza en cada cambio y no pasa de unos 8 KB (DK-046). Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.16.0** publicada el 2026-11-04 (MK-168 a MK-170). Núcleo: el estado vigente de la memoria cabe en unos 8 KB y `sesion.py estado` avisa de los identificadores y las marcas de pendiente que salen sin lugar en otro documento (MK-169, DK-046, RK-114). Herramientas: la mudanza de carpetas recalcula los enlaces relativos que rompe y hace un barrido final (fase 7b) que la deja `INCOMPLETA`, sin permitir borrar el original, si queda algo sin resolver; orden suelta `restos_de_ruta.py` para auditar o reparar (MK-168). Los comandos están instalados en 3.16.0.
- Hecho en 3.15.0 y vigente: marcas en el estado vigente (MK-162); regla del registro dividido (MK-165, RK-63); `sesion.py cobertura` también para `recibir` y `revisar` (MK-163, RK-100); aviso de versiones distintas en el verificador de proyecto (MK-164); [`PROYECTOS_PARA_PRUEBAS.md`](../PROYECTOS_PARA_PRUEBAS.md) (MK-166).
- Ahorro de tokens, sesión del 2026-11-04 (solo lectura y roadmap, sin cambio de versión): Felipe trajo un brief de Gemini sobre arneses de ahorro de tokens. Se contrastó: la documentación oficial de los ganchos (code.claude.com/docs/en/hooks, un tramo solo resumido) dice que `PreToolUse` puede cambiar el comando (`updatedInput`), que `PostToolUse` puede sustituir la salida, también de Bash (`updatedToolOutput`), y que `UserPromptSubmit` corre en cada mensaje e inyecta un aviso (`additionalContext`); Gemini decía lo contrario del segundo punto. Licencias comprobadas con `gh`: rtk, headroom, Aider y Letta Apache-2.0, LLMLingua MIT, jcodemunch-mcp sin licencia estándar. Medición sobre ocho sesiones de este proyecto: el primer turno trae 46 a 48k de contexto fijo; la lectura de una retoma suma unos 39k; tres sesiones largas llegaron a 540k a 920k de contexto y 136 a 371 millones de entrada acumulada, contra 13 a 21 millones en las de 100 a 150 turnos. Conclusión acordada con Felipe: no seguir buscando repositorios; lo prioritario es el aviso de largo de conversación (RK-115). Anotadas en el roadmap RK-116 (retoma de dos niveles, decisión de Felipe porque cambia la regla de lectura entera) y RK-117 (ejecutor de comandos, espera una medición). La entrada acumulada es sobre todo lectura de caché, más barata: no se convirtió a costo.
- Reparados el 2026-11-04 los 124 enlaces rotos de Migración IA que dejó la mudanza (sin Git). La mudanza `ChatGPT` a `Proyectos IA` es de ese día (C-34); quedan dos claves viejas en `~/.claude.json`, sin permisos: no se aplicó MK-160 al archivo real porque Claude Code lo reescribe mientras corre.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-046. DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA`. DK-042: excepción para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Sin observar: que una IA siga la regla del registro dividido (RK-63); el aviso de lo que sale en un cierre real con un estado grande (MK-169); la ventana del instalador con una mudanza `INCOMPLETA` y la mudanza nueva sobre una carpeta real (MK-168); la ventana de la mudanza con una persona delante (MK-159, MK-161); el uso de las marcas de MK-162 por una IA; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`.
- Resuelto el 2026-11-04, sin corregir aún: el reconocimiento decía que Web Tu Punto de Inicio declara la 3.5.0 porque su expresión no reconoce «Kit Universal 3.10.0» y toma «D-063 kit 3.5.0»; es un defecto de la herramienta (RK-118, punto c), no del proyecto.
- Pedido de Felipe, 2026-11-04, aplazado por él para cuidar el uso semanal (68 % usado; se reinicia el viernes 6 a las 8:00) `[PREVISTO]`: revisar `Horas por proyecto.cmd` (en `Desktop\Proyectos IA`; lo corre `tiempo_por_proyecto.py`) y comprobar si calcula bien; y ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre` (RK-80), sin las horas.
- Qué sigue, en orden: (1) RK-115, aviso automático de largo de conversación con un gancho `UserPromptSubmit` (umbral de 150k de contexto a calibrar; probar que el aviso llega); alta y la prioridad entre las mejoras de ahorro; abrirla en una sesión nueva. (1b) RK-118, una sola solicitud con siete correcciones de herramientas y desfases de documentación que dejó una revisión externa ya contrastada, y RK-119, el doble conteo de horas y tokens tras la mudanza (confirmarlo ejecutando las herramientas); Felipe pidió dejarlas para la sesión siguiente. (2) RK-109, que «Comprobar» de la mudanza prediga los restos antes de copiar (alta); después RK-112, RK-110, RK-113 y RK-111. (3) RK-107, sobre una copia: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (4) De Felipe: RK-116 (decidir si la retoma pasa a dos niveles) y RK-69, cuya utilidad no le quedó clara. (5) RK-99 espera un segundo caso. (6) Sin prioridad: RK-117, RK-103 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Ahorro de tokens: brief de Gemini contrastado, medición del arranque y RK-116/RK-117

Este apartado se reemplaza en cada cambio y no pasa de unos 8 KB (DK-046). Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.16.0** publicada el 2026-11-04 (MK-168 a MK-170). Núcleo: el estado vigente de la memoria cabe en unos 8 KB y `sesion.py estado` avisa de los identificadores y las marcas de pendiente que salen sin lugar en otro documento (MK-169, DK-046, RK-114). Herramientas: la mudanza de carpetas recalcula los enlaces relativos que rompe y hace un barrido final (fase 7b) que la deja `INCOMPLETA`, sin permitir borrar el original, si queda algo sin resolver; orden suelta `restos_de_ruta.py` para auditar o reparar (`--registro`, `--solo`, `--reparar` con respaldo) (MK-168). Los comandos están instalados en 3.16.0.
- Hecho en 3.15.0 y vigente: marcas en el estado vigente (`[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]`, `[vence AAAA-MM-DD]`, MK-162); regla del registro dividido (MK-165, RK-63); `sesion.py cobertura` también para `recibir` y `revisar` (MK-163, RK-100); aviso de versiones distintas en el verificador de proyecto (MK-164); [`PROYECTOS_PARA_PRUEBAS.md`](../PROYECTOS_PARA_PRUEBAS.md) (MK-166).
- Reparados el 2026-11-04 los 124 enlaces rotos de Migración IA que dejó la mudanza (sin Git; respaldo en `~/.kit-universal/respaldos/20261104-194833/restos`). La mudanza `ChatGPT` a `Proyectos IA` es de ese día (C-34); quedan dos claves viejas en `~/.claude.json`, sin permisos: no se aplicó MK-160 al archivo real porque Claude Code lo reescribe mientras corre.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-046. DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA`. DK-042: excepción para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Sin observar: que una IA siga la regla del registro dividido (RK-63); el aviso de lo que sale en un cierre real con un estado grande (MK-169); la ventana del instalador con una mudanza `INCOMPLETA` y la mudanza nueva sobre una carpeta real (MK-168); la ventana de la mudanza con una persona delante y una mudanza parcial real (MK-159, MK-161); el uso de las marcas de MK-162 por una IA; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`.
- Hallazgo para contrastar (sin hacer): el reconocimiento dice que Web Tu Punto de Inicio declara la 3.5.0 y C-23 anotó una adopción de la 3.10.0 `[INFERIDO]`.
- Pedido de Felipe, 2026-11-04, para la próxima retoma `[PREVISTO]`: revisar `Horas por proyecto.cmd` (en `Desktop\Proyectos IA`; lo corre `tiempo_por_proyecto.py`) y comprobar si calcula bien; y ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre` (RK-80), sin las horas.
- Qué sigue, en orden: (1) RK-115, aviso automático de largo de conversación con un gancho de Claude Code (umbral de 150k de contexto a calibrar; antes, consultar la documentación vigente de los ganchos y probar que el aviso llega); es de prioridad alta y Felipe lo dejó para una charla nueva. (2) RK-109, que «Comprobar» de la mudanza prediga los restos antes de copiar (alta); después RK-112 (sección del instalador para revisar y reparar rutas), RK-110 (aviso al retomar un proyecto movido), RK-113 (`unidad.py` falla al escribir la memoria) y RK-111 (velocidad del barrido). (3) RK-107, sobre una copia: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (4) De Felipe: RK-69, cuya utilidad no le quedó clara. (5) RK-99 espera un segundo caso (Web Tu Punto de Inicio, Web Tecno o Proyecto NAS). (6) Sin prioridad: RK-103 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Versión 3.16.0: tope de 8 KB del estado vigente y mudanza sin restos (MK-168 a MK-170)

Este apartado se reemplaza en cada cambio y no pasa de unos 8 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.15.0** publicada el 2026-11-04 (MK-148 a MK-167). Núcleo: marcas en el estado vigente (`[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]`, `[vence AAAA-MM-DD]`, MK-162) y regla del registro dividido (MK-165, RK-63). Los comandos están instalados en 3.15.0.
- Sin publicar (MK-168, PR #182, integrada en `main`): la mudanza de carpetas recalcula los enlaces relativos que rompe y hace un barrido final (fase 7b) que la deja `INCOMPLETA`, sin permitir borrar el original, si queda algo sin resolver; orden suelta `restos_de_ruta.py` para auditar o reparar (`--registro`, `--solo`, `--reparar` con respaldo). Reparados los 124 enlaces rotos de Migración IA (sin Git; respaldo en `~/.kit-universal/respaldos/20261104-194833/restos`). Probado: 141 pruebas del módulo, `probar-mover.ps1` 11/11 en pwsh 7 y PowerShell 5.1, CI en verde. Sin observar: la ventana del instalador con una mudanza `INCOMPLETA` y la mudanza nueva sobre una carpeta real; la auditoría de la carpeta real tarda unos 3,5 minutos.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-046. DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA`. DK-042: excepción para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Mudanza `ChatGPT` a `Proyectos IA` hecha el 2026-11-04 (C-34). Quedan dos claves viejas en `~/.claude.json`, sin permisos: no se aplicó MK-160 al archivo real porque Claude Code lo reescribe mientras corre.
- Sin observar: la ventana de la mudanza con una persona delante y una mudanza parcial real (MK-159, MK-161); el uso de las marcas de MK-162 por una IA en un proyecto real; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`.
- Hallazgo para contrastar (sin hacer): el reconocimiento dice que Web Tu Punto de Inicio declara la 3.5.0 y C-23 anotó una adopción de la 3.10.0 `[INFERIDO]`.
- Pedido de Felipe, 2026-11-04, para la próxima retoma `[PREVISTO]`: revisar `Horas por proyecto.cmd` (en `Desktop\Proyectos IA`; lo corre `tiempo_por_proyecto.py`) y comprobar si calcula bien; y ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre` (RK-80), sin las horas.
- Qué sigue, en orden: (1) RK-114, que aplica DK-046 (tope de la memoria a 8 KB y comprobación de lo que sale al recortar; Felipe lo decidió el 2026-11-04) y RK-115 (aviso de largo de conversación con un gancho); (2) RK-109, que «Comprobar» de la mudanza prediga los restos antes de copiar (alta); después RK-112 (sección del instalador para revisar y reparar rutas), RK-110 (aviso al retomar un proyecto movido), RK-113 (`unidad.py` falla al escribir la memoria) y RK-111 (velocidad). (3) RK-107, sobre una copia: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (4) De Felipe: RK-69, cuya utilidad no le quedó clara. (5) RK-99 espera un segundo caso (Web Tu Punto de Inicio, Web Tecno o Proyecto NAS). (6) Sin prioridad: RK-103 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Tope del estado vigente a 8 KB y aviso de lo que sale (MK-169)

Felipe preguntó si recortar siempre el estado vigente a unos 4 KB podía perder contexto. Se comprobó que sí, en la práctica: el cierre del mismo día dejó sin lugar vigente una comprobación pendiente y una decisión. Con el costo estimado (unos 1.200 tokens más por sesión, cerca del 2,5 % de la apertura) Felipe decidió subir el tope a 8 KB (DK-046) y que el reemplazo avise de lo que sale. Se aplicó el mismo día como RK-114.

Estado que dejó de ser vigente: El estado vigente debía caber en unos 4 KB y nada comprobaba qué se perdía de vista al recortarlo.

## 2026-11-04 · Mudanza: enlaces relativos y barrido final de restos (MK-168), Migración IA reparada

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.15.0** publicada el 2026-11-04 (MK-148 a MK-167, PR #162 a #179, todo integrado en `main`). Núcleo: marcas en el estado vigente de la memoria, `[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]` y `[vence AAAA-MM-DD]` (MK-162); con un registro dividido, si lo encontrado no basta se abre el tramo que falta o se dice qué no se leyó (MK-165, RK-63). Herramientas: la mudanza de carpetas copia, verifica archivo por archivo y deja el original intacto (DK-044), reescribe lo del equipo y lleva solo lo elegido (MK-159 a MK-161). Los comandos están instalados en 3.15.0.
- Hecho en 3.15.0: `sesion.py cobertura` comprueba también `recibir` y `revisar` (MK-163, RK-100, C-35; `/kit-redactar` y `/kit-informe` quedan sin cobertura por código, a propósito); el verificador de proyecto avisa si un documento de la raíz declara otra versión que la memoria (MK-164, RK-94 en parte), visto solo con casos sintéticos: en los proyectos de la carpeta no dio ningún aviso; [`PROYECTOS_PARA_PRUEBAS.md`](../PROYECTOS_PARA_PRUEBAS.md), con qué probar en cada proyecto (MK-166). Sin observar: que una IA siga la regla nueva del registro dividido.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-045 en el [registro](../DECISIONES_KIT.md). DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA` (sustituye a DK-001). DK-042: excepción, solo del mantenimiento, para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Mudanza `ChatGPT` a `Proyectos IA` hecha el 2026-11-04 (C-34, RK-104). Quedan dos claves viejas en `~/.claude.json`, sin permisos: no se aplicó MK-160 al archivo real porque Claude Code lo reescribe mientras corre.
- Sin observar: la ventana de la mudanza con una persona delante, incluido «Elegir qué se lleva…» y una mudanza parcial con proyectos reales (MK-159, MK-161); el uso de las marcas de MK-162 por una IA en un proyecto real; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real y no de prueba (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos, con commits y los 4 con remoto subidos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`.
- Sin publicar (MK-168): la mudanza recalcula los enlaces relativos que rompe y hace un barrido final (fase 7b) que la deja `INCOMPLETA`, sin permitir borrar el original, si queda algo sin resolver; orden suelta `restos_de_ruta.py` para auditar o reparar. Reparados el 2026-11-04 los 124 enlaces rotos de Migración IA (sin Git; respaldo en `~/.kit-universal/respaldos/20261104-194833/restos`). Sin observar: la ventana del instalador con una mudanza `INCOMPLETA`, y la mudanza nueva sobre una carpeta real.
- Hallazgos para contrastar (sin hacer): el reconocimiento dice que Web Tu Punto de Inicio declara la 3.5.0 y C-23 anotó una adopción de la 3.10.0 `[INFERIDO]`.
- Pedido de Felipe, 2026-11-04, para la próxima retoma `[PREVISTO]`: revisar el `.bat` de horas por proyecto que está en `Desktop\Proyectos IA` y comprobar si calcula bien (lo corre `tiempo_por_proyecto.py`); y ver si conviene una línea con el total de tokens del proyecto en `/kit-cierre` (RK-80), sin las horas, que Felipe prefiere como herramienta aparte.
- Qué sigue, en orden: (1) RK-109, que «Comprobar» de la mudanza prediga los restos antes de copiar (prioridad alta); después RK-112 (sección del instalador para revisar y reparar rutas), RK-110 (aviso al retomar un proyecto movido), RK-113 (`unidad.py` falla al escribir la memoria) y RK-111 (velocidad). (2) RK-107, sobre una copia de un proyecto elegido en `PROYECTOS_PARA_PRUEBAS.md`: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (3) De Felipe: RK-69 («quién verificó» y archivo de correcciones), cuya utilidad no le quedó clara. (4) RK-99 espera un segundo caso, y los candidatos son Web Tu Punto de Inicio, Web Tecno y Proyecto NAS, que tienen informes. (5) Sin prioridad: RK-103 y RK-61. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Mudanza de carpetas: enlaces relativos y barrido final de restos (MK-168)

Al retomar se halló que la mudanza de ChatGPT a Proyectos IA dejó enlaces relativos rotos en Migración IA. Felipe pidió que el mantenedor lo resolviera por código y se anticipara a los fallos, no que se fueran hallando de a uno. Se invirtió el criterio: en vez de listar formas de la ruta, se busca todo lo que apunta a la ruta antigua y se clasifica. Dos defectos propios aparecieron al probar: confundir la ruta nueva con la antigua cuando una contiene a la otra, y dar por sano un enlace que aún llegaba al original en modo copiar. La auditoría real dio primero 1315 hallazgos con falsos positivos y 124 después de corregirlos.

Estado que dejó de ser vigente: La mudanza solo reescribía rutas absolutas y se daba por completa sin comprobar lo que quedaba apuntando a la ruta antigua.

## 2026-11-04 · Publicada la 3.15.0: regla del registro dividido, aviso de versiones, registro de proyectos para probar

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.15.0** publicada el 2026-11-04 (MK-148 a MK-167; la publicación va en su solicitud de revisión hasta integrarse). Núcleo: marcas en el estado vigente de la memoria, `[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]` y `[vence AAAA-MM-DD]` (MK-162); con un registro dividido, si lo encontrado no basta se abre el tramo que falta o se dice qué no se leyó (MK-165, RK-63). Herramientas: la mudanza de carpetas copia, verifica archivo por archivo y deja el original intacto (DK-044), reescribe lo del equipo y lleva solo lo elegido (MK-159 a MK-161). Los comandos están instalados en 3.15.0.
- Hecho en 3.15.0: `sesion.py cobertura` comprueba también `recibir` y `revisar` (MK-163, RK-100, C-35; `/kit-redactar` y `/kit-informe` quedan sin cobertura por código, a propósito); el verificador de proyecto avisa si un documento de la raíz declara otra versión que la memoria (MK-164, RK-94 en parte), visto solo con casos sintéticos: en los proyectos de la carpeta no dio ningún aviso; [`PROYECTOS_PARA_PRUEBAS.md`](../PROYECTOS_PARA_PRUEBAS.md), con qué probar en cada proyecto (MK-166). Sin observar: que una IA siga la regla nueva del registro dividido.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-045 en el [registro](../DECISIONES_KIT.md). DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA` (sustituye a DK-001). DK-042: excepción, solo del mantenimiento, para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Mudanza `ChatGPT` a `Proyectos IA` hecha el 2026-11-04 (C-34, RK-104). Quedan dos claves viejas en `~/.claude.json`, sin permisos: no se aplicó MK-160 al archivo real porque Claude Code lo reescribe mientras corre.
- Sin observar: la ventana de la mudanza con una persona delante, incluido «Elegir qué se lleva…» y una mudanza parcial con proyectos reales (MK-159, MK-161); el uso de las marcas de MK-162 por una IA en un proyecto real; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); `cobertura recibir` y `revisar` en un uso real y no de prueba (RK-107); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos, con commits y los 4 con remoto subidos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito; registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas`.
- Qué sigue, en orden: (1) RK-107, sobre una copia de un proyecto elegido en `PROYECTOS_PARA_PRUEBAS.md`: por ejemplo `/kit-recibir` con PhoenixMultiAgentMethodology. (2) De Felipe: RK-69 («quién verificó» y archivo de correcciones), cuya utilidad no le quedó clara. (3) RK-99 espera un segundo caso, y los candidatos son Web Tu Punto de Inicio, Web Tecno y Proyecto NAS, que tienen informes. (4) Sin prioridad: RK-103 y RK-61. Las credenciales de Informe Qbb se dejan: es un proyecto cerrado.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Estado antes de la lectura comprobada en recibir y revisar (MK-163)

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.14.0** integrada en `main` (#162 a #175, MK-148 a MK-162). Núcleo: marcas en el estado vigente de la memoria, `[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]` y `[vence AAAA-MM-DD]`; `sesion.py retomar` las lista y el verificador avisa los datos vencidos (MK-162, RK-69 en parte). Herramientas: la mudanza de carpetas copia, verifica archivo por archivo y deja el original intacto (DK-044); copiar no se bloquea por la carpeta de origen en uso y borrar el original sí exige todo libre (MK-159); reescribe los `.cmd` del escritorio, `~/.claude/CLAUDE.md` y las claves de `~/.claude.json` (MK-159, MK-160); lleva solo lo elegido con `--solo` y el botón «Elegir qué se lleva…» (MK-161). Los comandos están instalados en 3.14.0.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-045 en el [registro](../DECISIONES_KIT.md). DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA` (sustituye a DK-001). DK-042: excepción, solo del mantenimiento, para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Hecho el 2026-11-04 (C-34, RK-104): Felipe movió `ChatGPT` a `Proyectos IA` desde la pestaña «Mover carpeta»: copia sin diferencias (6.370 archivos, 70 s), original borrado con verificación. El kit está en `Documentos\Proyectos IA\KitUniversalInicioProyectosIA`; `ruta.txt`, comandos, historial de Claude Code, accesos del escritorio y la línea 39 de `~/.claude/CLAUDE.md`, al día. La carpeta `ChatGPT` ya no existe. Quedan dos claves viejas en `~/.claude.json`, sin permisos: no se aplicó MK-160 al archivo real porque Claude Code lo reescribe mientras corre.
- Observado el 2026-11-04: `/kit-recibir`, `/kit-revisar`, `/kit-redactar` e `/kit-informe` con Opus sobre copias, 10 de 10 preguntas de control (C-33).
- Sin observar: la ventana de la mudanza con una persona delante, incluido «Elegir qué se lleva…» (se probó con la ventana cargada, no con clics) y una mudanza parcial con proyectos reales (MK-159, MK-161); el uso de las marcas de MK-162 por una IA en un proyecto real; `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); lectura comprobada en recibir y revisar (RK-100); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos, con commits y los 4 con remoto subidos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito (registros y dependencias); registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas` (la real, `20261104-124530`).
- Qué sigue, en orden: (1) De Felipe: de RK-69 quedan el campo «quién verificó» y el archivo de correcciones, que tocan formatos del núcleo; mi opinión es dejarlos hasta ver las marcas en uso. (2) Mejoras: RK-99, RK-100, RK-103. (3) De Felipe, en cada proyecto: las notas de su bandeja (Informe Qbb: credenciales versionadas y dos copias). (4) De Felipe, sin cambios: RK-63 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Mudanza real de ChatGPT a Proyectos IA, su corrección y las tres mejoras que seguían (MK-159 a MK-162)

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.13.1** integrada en `main` (#162 a #170, MK-148 a MK-158; después, #171). Núcleo: un registro histórico se divide solo desde unos 200 KB (DK-041 y DK-043). Herramientas: el verificador avisa de credenciales no ignoradas por Git y la retoma dice hace cuántos días hay cambios sin guardar (RK-90, RK-91); el banco de pruebas copia proyectos y lanza pruebas sin intervención (RK-92, RK-93); el flujo de GitHub corre el comprobador y las pruebas en Windows y Linux (DK-040, RK-65); la mudanza de carpetas copia, verifica archivo por archivo (SHA-256) y deja el original intacto, con registro completo y borrado verificado aparte, también en la pestaña «Mover carpeta» del instalador (DK-044, RK-101, RK-102). Los comandos están instalados en 3.13.1.
- Integrado tras la 3.13.1, sin cambio de versión (#171, MK-159): al copiar, la carpeta de origen en uso ya no bloquea; borrar el original la exige libre antes de borrar nada; la mudanza reescribe `Actualizar accesos.cmd` y `Horas por proyecto.cmd` del escritorio; la ventana dice LISTA o NO LISTA con el motivo. También el caso C-34, DK-045 y RK-106.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-045 en el [registro](../DECISIONES_KIT.md). DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA` (sustituye a DK-001). DK-042: excepción, solo del mantenimiento, para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Hecho el 2026-11-04 (C-34, RK-104): Felipe movió `ChatGPT` a `Proyectos IA` desde la pestaña «Mover carpeta». Copia sin ninguna diferencia (6.370 archivos, 70 s), 63 archivos reescritos y original borrado con verificación (8.173 elementos). El kit está en `Documentos\Proyectos IA\KitUniversalInicioProyectosIA`; `ruta.txt`, los comandos (3.13.1) y el historial de Claude Code, al día; los accesos del escritorio, regenerados; la línea 39 de `~/.claude/CLAUDE.md`, corregida. Quedan dos entradas viejas en `~/.claude.json`, sin permisos (RK-106). La carpeta `ChatGPT` ya no existe.
- Observado el 2026-11-04: `/kit-recibir`, `/kit-revisar`, `/kit-redactar` e `/kit-informe` con Opus sobre copias, 10 de 10 preguntas de control (C-33).
- Sin observar: los textos nuevos de la ventana de la mudanza con una persona delante (MK-159); `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); lectura comprobada en recibir y revisar (RK-100); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos, con commits y los 4 con remoto subidos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito (registros y dependencias); registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas` (la real, `20261104-124530`). Los proyectos ya están en sus rutas nuevas: una conversación vieja que apunte a `ChatGPT` debe corregirse.
- Qué sigue, en orden: (1) De Felipe: si se construye la selección de proyectos a mudar (RK-105). (2) RK-69, las cuatro ideas de proyectos parecidos: mi opinión es hacer la vigencia de los datos y las etiquetas `[INFERRED]` y similares, y dejar el campo «quién verificó» y el archivo de correcciones. (3) Mejoras: RK-99, RK-100, RK-103, RK-105, RK-106. (4) De Felipe, en cada proyecto: las notas de su bandeja (Informe Qbb: credenciales versionadas y dos copias). (5) De Felipe, sin cambios: RK-63, RK-69 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-04 · Mudanza real de ChatGPT a Proyectos IA y corrección de la mudanza (MK-159)

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.13.1** integrada en `main` (#162 a #170, MK-148 a MK-158). Núcleo: un registro histórico se divide solo desde unos 200 KB (DK-041 y DK-043). Herramientas: el verificador avisa de credenciales no ignoradas por Git y la retoma dice hace cuántos días hay cambios sin guardar (RK-90, RK-91); el banco de pruebas copia proyectos y lanza pruebas sin intervención (RK-92, RK-93); el flujo de GitHub corre el comprobador y las pruebas en Windows y Linux (DK-040, RK-65); la mudanza de carpetas copia, verifica archivo por archivo (SHA-256) y deja el original intacto, con registro completo y borrado verificado aparte, también en la pestaña «Mover carpeta» del instalador (DK-044, RK-101, RK-102). Los comandos están instalados en 3.13.1.
- Sin integrar, en la rama `mudanza-en-uso-y-accesos-2026-11-04` (MK-159, sin cambio de versión): al copiar, la carpeta de origen en uso ya no bloquea; borrar el original lo exige libre antes de borrar nada; la mudanza reescribe `Actualizar accesos.cmd` y `Horas por proyecto.cmd` del escritorio; la ventana dice LISTA o NO LISTA con el motivo. También el caso C-34, RK-106 y este estado. Se integra tras el flujo de GitHub en verde (DK-015).
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-045 en el [registro](../DECISIONES_KIT.md). DK-045: los proyectos pasan de `ChatGPT` a `Proyectos IA` (sustituye a DK-001). DK-042: excepción, solo del mantenimiento, para dejar notas de hallazgos en las bandejas de aportes de los proyectos de Felipe.
- Vigente: el kit se comparte solo con personas específicas (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Hecho el 2026-11-04 (C-34, RK-104): Felipe movió `ChatGPT` a `Proyectos IA` desde la pestaña «Mover carpeta». Copia sin ninguna diferencia (6.370 archivos, 70 s), 63 archivos reescritos y original borrado con verificación (8.173 elementos). El kit está en `Documentos\Proyectos IA\KitUniversalInicioProyectosIA`; `ruta.txt`, los comandos (3.13.1) y el historial de Claude Code, al día; los accesos del escritorio, regenerados; la línea 39 de `~/.claude/CLAUDE.md`, corregida. Quedan dos entradas viejas en `~/.claude.json`, sin permisos (RK-106). La carpeta `ChatGPT` ya no existe.
- Observado el 2026-11-04: `/kit-recibir`, `/kit-revisar`, `/kit-redactar` e `/kit-informe` con Opus sobre copias, 10 de 10 preguntas de control (C-33).
- Sin observar: los textos nuevos de la ventana de la mudanza con una persona delante (MK-159); `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` (RK-98); lectura comprobada en recibir y revisar (RK-100); el verificador en Codex y OpenCode (RK-88); deshacer o reanudar una mudanza (RK-103).
- Fuera del repositorio: notas de hallazgos en las bandejas de aportes de 12 proyectos, con commits y los 4 con remoto subidos; `ia-local` y `OpenCode/Informe Qbb` con cambios sin guardar a propósito (registros y dependencias); registros de mudanza en `%LOCALAPPDATA%\KitUniversal\mudanzas` (la real, `20261104-124530`). Los proyectos ya están en sus rutas nuevas: una conversación vieja que apunte a `ChatGPT` debe corregirse.
- Qué sigue, en orden: (1) De Felipe: si se construye la selección de proyectos a mudar (RK-105). (2) RK-69, las cuatro ideas de proyectos parecidos: mi opinión es hacer la vigencia de los datos y las etiquetas `[INFERRED]` y similares, y dejar el campo «quién verificó» y el archivo de correcciones. (3) Mejoras: RK-99, RK-100, RK-103, RK-105, RK-106. (4) De Felipe, en cada proyecto: las notas de su bandeja (Informe Qbb: credenciales versionadas y dos copias). (5) De Felipe, sin cambios: RK-63, RK-69 y RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

Estado que dejó de ser vigente: Estado vigente — 2026-11-04, cierre de la octava sesión

## 2026-11-04 · Octava sesión: versión 3.13.1, banco de pruebas, reparador de rutas, flujo de GitHub y mudanza de carpetas copiando y verificando

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit **3.12.0** integrada en `main` (#161, con MK-136 a MK-147). Cambia el núcleo: lo que decide cómo seguir se lee entero y se comprueba por código (`lecturas.json` y `sesion.py cobertura`), una herramienta nunca reemplaza una lectura y la plantilla breve recibió 14 reglas que le faltaban. Los comandos están instalados en 3.12.0 para Claude Code, Codex y OpenCode. Sin integrar, en la rama `cierre-2026-11-03-septima`: MK-148 y MK-149 (cobertura para proyectos sin sección de inicio; la retoma no ejecuta scripts del proyecto sin preguntar), casos C-30 a C-32, roadmap RK-90 a RK-98 y este cierre. Espera el «integra» de Felipe.
- Conducción: Claude, desde Claude Code. Felipe es la autoridad humana. Delegación en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento); decisiones DK-001 a DK-039 en el [registro](../DECISIONES_KIT.md). Nuevas: DK-037 (probar en copias de proyectos hechas en la carpeta temporal, nunca en originales), DK-038 (toda verificación posible se hace antes de informar) y DK-039 (diseño de la lectura comprobada; otras aplicaciones, investigación posterior).
- Vigente: el kit se comparte solo con personas específicas, sin venderlo (DK-030); Git es requisito (DK-031, DK-032, DK-035); lo que queda de RK-49 es de Felipe (DK-033). Trato a Felipe: de tú.
- Observado el 2026-11-03: retomar, cerrar (también repetido), adoptar, iniciar, pausar, reactivar y el bloqueo, en sesiones de Claude Code sin intervención sobre copias de diez proyectos (casos C-24 a C-32). Cobertura completa y 8 de 8 preguntas de control en cada retoma válida. Salieron unos veinte fallos, todos corregidos con su prueba. El método está en el [banco de pruebas](../Banco_de_pruebas/README.md#pruebas-sin-intervención-con-copias-de-proyectos-reales); costó entre 0,2 y 4 dólares estimados por corrida.
- Sin observar: `CIERRE_PENDIENTE` e `CIERRE_INTERRUMPIDO` en una sesión real (RK-98); `/kit-informe`, `/kit-redactar`, `/kit-recibir` y `/kit-revisar` con este método; el uso real de `/kit-iniciar`, `/kit-pausar` y `/kit-reactivar`; el verificador en Codex y OpenCode (RK-88).
- Fuera del repositorio: los comandos en `.claude/skills` y `.agents/skills`; los accesos de `Proyectos IA` del escritorio; `~/.kit-universal/`; el borrador local `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md`, excluido de Git.
- Qué sigue, en orden: (1) De Felipe: decir «integra» para llevar la rama del cierre a `main`. (2) Mejoras de prioridad alta del [roadmap](../ROADMAP_KIT.md): RK-90, que el verificador avise de carpetas de credenciales no ignoradas por Git, y RK-91, que la retoma diga hace cuántos días hay cambios sin commit; después RK-92 y RK-93, herramientas para copiar proyectos de prueba y lanzarlas. (3) Repetir el método con los comandos sin observar. (4) De Felipe, en la ventana de cada proyecto: los hallazgos de C-26 a C-32 (commits pendientes, `99_Credenciales_Privadas` versionada en Informe Qbb, Git y adopción del kit en Proyecto NAS, aviso viejo en limpieza-web, adopción de la 3.12.0). (5) De Felipe, sin cambios: RK-62, RK-63, RK-65, RK-69, DK-001 con RK-61.
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-03 · Cierre de la sexta sesión, antes de la 3.12.0

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit 3.11.0 integrada en `main` (#158 con MK-134 y #159 con MK-135). Los diez comandos están instalados en 3.11.0 para Claude Code, Codex y OpenCode. Módulo de migración 1.3.0 y perfiles de aplicación 0.6. La 3.11.0: bloque de reglas del componente 05 completo y sin secciones que lo repitan, arranque único en el iniciador 00 (el 01 remite a él), repeticiones literales de métodos y módulos reemplazadas por remisiones, `leer_seccion.py`, `comparar_reglas.py` y el consumo de la sesión en `/kit-cierre`. Detalle en el [registro de mejoras](../REGISTRO_MEJORAS_KIT.md), un índice cuyos tramos se buscan; las cerradas, en [mejoras cerradas](../ROADMAP_CERRADAS.md).
- Conducción: Claude, desde Claude Code, con acceso a archivos, Git y GitHub. Felipe es la autoridad humana. Delegación del mantenimiento en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento), que no cubre escribir en proyectos usuarios; decisiones DK-001 a DK-036 en el [registro](../DECISIONES_KIT.md). Felipe autorizó cambiar o crear ramas; integrar pide su «integra». El 2026-11-03 aprobó el plan del análisis profundo, incluido quitar las repeticiones del núcleo.
- Vigente: el kit se comparte solo con personas específicas, sin venderlo ni cobrar (DK-030); lo que se comparte no lleva casos reales ni `Mantenimiento/`; lo extraído de otros proyectos entra adaptado, neutral y con procedencia. Git es requisito (DK-031, DK-032, DK-035). Lo que queda de RK-49 es de Felipe (DK-033). Las unidades se registran con `Mantenimiento/Herramientas/unidad.py`.
- Medido (MK-134 y MK-135): lo que más gasta es seguir en conversaciones largas. La lectura citada bajó de 202 a 140 KB en `/kit-iniciar` y de 143 a 86 KB en `/kit-adoptar`, por tamaño en disco, sin confirmar en una sesión real. Detalle en [el borrador de procesos](../BORRADOR_EVALUACION_PROCESOS_MECANICOS.md#análisis-profundo-del-kit-rk-79-2026-11-03).
- Adopción propia: el mantenimiento sigue el kit desde la 3.0.0. Proyectos: Web Tecno y Web Tu Punto de Inicio en la 3.0.0, Phoenix_Subtitle_Workflow en la 3.10.0 (commit pendiente de Felipe); los demás adoptan con `/kit-adoptar`, cada uno en su ventana. Veintitrés casos en [casos reales](../CASOS_DE_TRASPASO.md). Sin observar en sesión real: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar`, `/kit-informe`, `sesion.py bloqueo` y `estado` en un proyecto usuario, `comparar_reglas.py` en una adopción y `mover_proyecto.py`.
- Fuera del repositorio: los comandos en `.claude/skills` y en `.agents/skills`; los accesos de `Proyectos IA` del escritorio; `~/.kit-universal/proyectos.json`; el borrador local `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md` en la raíz, excluido de Git; el respaldo de Phoenix_OS en `scratchpad/respaldo_phoenix_os`.
- Qué sigue, en orden: (1) Medir con `consumo_por_proyecto.py` la próxima adopción o inicio reales y anotarlo como caso, para confirmar el ahorro estimado; un buen candidato es adoptar la 3.11.0 en un proyecto con `/kit-adoptar`, que Felipe empezó y interrumpió al cerrar esta sesión. (2) De Felipe: el commit de Phoenix_Subtitle_Workflow (C-22); la prueba en ia-local-piloto (RK-62, RK-63); RK-69; RK-65; revisar DK-001. (3) RK-83 a RK-85 (detector de repeticiones, saltos de línea y BOM, preámbulo de comandos desde una sola fuente), RK-77, RK-72 y los anteriores del [roadmap](../ROADMAP_KIT.md).
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-03 · Estado vigente previo al cierre de la sexta sesión

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit 3.11.0, publicada en la rama `reduccion-lectura-y-repeticiones-2026-11-03` y sin integrar; en `main` sigue la 3.10.2 con MK-134. Los diez comandos están instalados en 3.11.0 para Claude Code, Codex y OpenCode. Módulo de migración 1.3.0 y perfiles de aplicación 0.6. La 3.11.0 (MK-135): bloque de reglas del componente 05 completo y sin secciones que lo repitan, arranque único en el iniciador 00 (el 01 remite a él), repeticiones literales de métodos y módulos reemplazadas por remisiones, `leer_seccion.py`, `comparar_reglas.py` y el consumo de la sesión en `/kit-cierre`. Detalle en el [registro de mejoras](../REGISTRO_MEJORAS_KIT.md), un índice cuyos tramos se buscan y no se leen enteros; las cerradas del roadmap, en [mejoras cerradas](../ROADMAP_CERRADAS.md).
- Conducción: Claude, desde Claude Code, con acceso a archivos, Git y GitHub. Felipe es la autoridad humana. Delegación del mantenimiento en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento), que no cubre escribir en proyectos usuarios; decisiones DK-001 a DK-036 en el [registro](../DECISIONES_KIT.md). Felipe autorizó cambiar o crear ramas; integrar pide su «integra». El 2026-11-03 aprobó el plan del análisis profundo, incluido quitar las repeticiones del núcleo («integra 158, haz lo demás»). Lo que pregunta como opinión sobre una idea de desarrollo se ejecuta en una rama y después se le da la opinión, salvo lo reservado.
- Vigente: el kit se comparte solo con personas específicas, sin venderlo ni cobrar (DK-030); lo que se comparte no lleva casos reales ni `Mantenimiento/`; lo extraído de otros proyectos entra adaptado, neutral y con procedencia. Git es requisito (DK-031, DK-032, DK-035). Lo que queda de RK-49 es de Felipe (DK-033). Las unidades se registran con `Mantenimiento/Herramientas/unidad.py`.
- Medido (MK-134 y MK-135): lo que más gasta es seguir en conversaciones largas; la lectura citada bajó de 202 a 140 KB en `/kit-iniciar` y de 143 a 86 KB en `/kit-adoptar`, por tamaño en disco. Mediciones y plan en [el borrador de procesos](../BORRADOR_EVALUACION_PROCESOS_MECANICOS.md#análisis-profundo-del-kit-rk-79-2026-11-03).
- Adopción propia: el mantenimiento sigue el kit desde la 3.0.0. Proyectos: Web Tecno y Web Tu Punto de Inicio en la 3.0.0, Phoenix_Subtitle_Workflow en la 3.10.0 (commit pendiente de Felipe); los demás adoptan con `/kit-adoptar`, cada uno en su ventana. Veintitrés casos en [casos reales](../CASOS_DE_TRASPASO.md). Sin observar en sesión real: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar`, `/kit-informe`, `sesion.py bloqueo`, `comparar_reglas.py` en una adopción y `mover_proyecto.py`.
- Fuera del repositorio: los comandos en `.claude/skills` y en `.agents/skills`; los accesos de `Proyectos IA` del escritorio; `~/.kit-universal/proyectos.json`; el borrador local `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md` en la raíz, excluido de Git; el respaldo de Phoenix_OS en `scratchpad/respaldo_phoenix_os`.
- Qué sigue, en orden: (1) De Felipe: revisar la solicitud de revisión de la 3.11.0 y decir «integra». (2) Medir con `consumo_por_proyecto.py` la próxima adopción o inicio reales y anotarlo como caso, para confirmar el ahorro estimado. (3) De Felipe: el commit de Phoenix_Subtitle_Workflow (C-22); la prueba en ia-local-piloto (RK-62, RK-63); RK-69; RK-65; revisar DK-001. (4) RK-83 a RK-85, RK-77, RK-72 y los anteriores del [roadmap](../ROADMAP_KIT.md).
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-03 · Estado vigente del análisis profundo del kit (MK-134)

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit 3.11.0 en `main`, con los diez comandos instalados en 3.10.2 para Claude Code (los de Codex y OpenCode, con `instalar.py --aplicacion`). Módulo de migración 1.3.0 y perfiles de aplicación 0.6. Sin publicar, sin cambiar reglas: MK-130 a MK-134. MK-134, en la rama `analisis-profundo-kit-2026-11-03` sin integrar: `consumo_por_proyecto.py`, `sesion.py estado` y `bloqueo`, memoria por la línea de estado y línea de carpeta en el reconocimiento. Detalle en el [registro de mejoras](../REGISTRO_MEJORAS_KIT.md), un índice cuyos tramos se buscan y no se leen enteros; las cerradas del roadmap, en [mejoras cerradas](../ROADMAP_CERRADAS.md).
- Conducción: Claude, desde Claude Code, con acceso a archivos, Git y GitHub. Felipe es la autoridad humana. Delegación del mantenimiento en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento), que no cubre escribir en proyectos usuarios; decisiones DK-001 a DK-036 en el [registro](../DECISIONES_KIT.md). Felipe autorizó cambiar o crear ramas; integrar pide su «integra». Lo que pregunta como opinión sobre una idea de desarrollo se ejecuta en una rama y después se le da la opinión, salvo lo reservado, como las reglas del núcleo.
- Vigente: el kit se comparte solo con personas específicas, sin venderlo ni cobrar (DK-030); lo que se comparte no lleva casos reales ni `Mantenimiento/`; lo extraído de otros proyectos entra adaptado, neutral y con procedencia. Git es requisito (DK-031, DK-032, DK-035). Lo que queda de RK-49 es de Felipe (DK-033). Las unidades se registran con `Mantenimiento/Herramientas/unidad.py`.
- Análisis profundo (RK-79, cerrado en MK-134): con datos reales, lo que más gasta es seguir en conversaciones largas (`/kit-adoptar` se invocó con una mediana de 558k tokens de contexto ya cargados); la repetición literal entre documentos es poca (19,5 KB idénticos, 26 KB parecidos de 396) y la mayor es conceptual. Mediciones, repeticiones y plan en [el borrador de procesos](../BORRADOR_EVALUACION_PROCESOS_MECANICOS.md#análisis-profundo-del-kit-rk-79-2026-11-03).
- Adopción propia: el mantenimiento sigue el kit desde la 3.0.0. Proyectos: Web Tecno y Web Tu Punto de Inicio en la 3.0.0, Phoenix_Subtitle_Workflow en la 3.10.0 (commit pendiente de Felipe); los demás adoptan con `/kit-adoptar`, cada uno en su ventana. Veintitrés casos en [casos reales](../CASOS_DE_TRASPASO.md). Sin observar en sesión real: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar`, `/kit-informe`, `sesion.py bloqueo` y `mover_proyecto.py`.
- Fuera del repositorio: los comandos en `.claude/skills` y en las carpetas de OpenCode y Codex; los accesos de `Proyectos IA` del escritorio; `~/.kit-universal/proyectos.json`, donde quedó registrado el kit; el borrador local `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md` en la raíz, excluido de Git; el respaldo de Phoenix_OS en `scratchpad/respaldo_phoenix_os`.
- Qué sigue, en orden: (1) De Felipe: revisar la rama de MK-134 y decir «integra». (2) RK-80: que `/kit-cierre` informe el consumo de la sesión con el contador. (3) De Felipe: decidir RK-86, quitar las repeticiones del núcleo, los métodos y los módulos (versión MENOR). (4) RK-81 y RK-82, midiendo una adopción y un inicio reales antes y después. (5) De Felipe: el commit de Phoenix_Subtitle_Workflow (C-22); la prueba en ia-local-piloto (RK-62, RK-63); RK-69; RK-65; revisar DK-001. (6) RK-83 a RK-85, RK-77, RK-72 y los anteriores del [roadmap](../ROADMAP_KIT.md).
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-03 · Estado vigente del cierre de la quinta sesión

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](../MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit 3.10.2 en `main`, con los diez comandos instalados en 3.10.2 para Claude Code (los de Codex y OpenCode, con `instalar.py --aplicacion`). Módulo de migración 1.3.0 y perfiles de aplicación 0.6. La 3.10.2 reúne herramientas y ajustes sin una regla nueva del núcleo; Felipe decidió dejarla publicada (DK-036). Sin publicar, sin cambiar reglas: MK-130 a MK-133, `mover_proyecto.py`, `sesion.py ubicacion`, `retomar` y `cierre`, y `unidad.py` del mantenimiento. Detalle en la [historia](../MEMORIA_HISTORIA_KIT.md) y el [registro de mejoras](../REGISTRO_MEJORAS_KIT.md), un índice cuyos tramos se buscan y no se leen enteros. Las cerradas del roadmap, en [mejoras cerradas](../ROADMAP_CERRADAS.md).
- Conducción: Claude, desde Claude Code, con acceso a archivos, Git y GitHub. Felipe es la autoridad humana. Delegación del mantenimiento en [DK-015](../DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento), que no cubre escribir en proyectos usuarios; decisiones DK-001 a DK-036 en el [registro](../DECISIONES_KIT.md). Felipe autorizó cambiar o crear ramas; integrar pide su «integra». Desde esta etapa, lo que pregunta como opinión sobre una idea de desarrollo se ejecuta en una rama y después se le da la opinión (preferencia de trabajo, no regla del mantenimiento).
- Vigente: el kit se comparte solo con personas específicas, sin venderlo ni cobrar (DK-030); lo que se comparte no lleva casos reales ni `Mantenimiento/`; lo extraído de otros proyectos entra adaptado, neutral y con procedencia registrada. Git es requisito (DK-031, DK-032, DK-035). Lo que queda de RK-49 es de Felipe (DK-033). Las herramientas se registran con `Mantenimiento/Herramientas/unidad.py`.
- Adopción propia: el mantenimiento sigue el kit desde la 3.0.0. Proyectos: Web Tecno y Web Tu Punto de Inicio en la 3.0.0, Phoenix_Subtitle_Workflow en la 3.10.0 (commit pendiente de Felipe); los demás adoptan con `/kit-adoptar`, cada uno en su ventana. Veintitrés casos en [casos reales](../CASOS_DE_TRASPASO.md). Sin observar, con guion en el banco de pruebas: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar`, `/kit-informe`; tampoco las órdenes nuevas de `/kit-retomar` y `/kit-cierre`, el reconocimiento ni `mover_proyecto.py` en una sesión real.
- Fuera del repositorio, en el equipo de Felipe: los comandos en `.claude/skills` y en la carpeta de OpenCode y Codex; accesos y `Actualizar accesos.cmd` en `Proyectos IA` del escritorio; el registro de ubicaciones `~/.kit-universal/proyectos.json`; el borrador local `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md` en la raíz, excluido de Git a propósito; el respaldo de la conversación de Phoenix_OS en `scratchpad/respaldo_phoenix_os` (Felipe decide si se borra).
- Qué sigue, en orden: (1) Abrir la sesión siguiente con `/clear` y `/kit-retomar` **con el modelo más capaz (Opus)** para RK-79: el análisis profundo del kit completo (núcleo, métodos y módulos, unos 430 KB), con una sola pregunta: qué se puede leer por secciones sin perder reglas y qué hay duplicado o contradictorio entre los ocho componentes del núcleo; entrega un plan con tokens medidos, sin cambiar nada directo. La evidencia está en [el borrador de procesos](../BORRADOR_EVALUACION_PROCESOS_MECANICOS.md#lectura-fija-por-comando-medición-del-2026-11-03) y en RK-79. Antes, Felipe puede medir una adopción real con `/context` (procedimiento de MK-117). (2) De Felipe: el commit de Phoenix_Subtitle_Workflow (cerraría C-22); la prueba en ia-local-piloto (decide RK-62 y RK-63); los cuatro comandos sin observar. (3) Decisiones de Felipe: las cuatro ideas de RK-69, que cambian reglas o formatos del núcleo; RK-65; y si DK-001 (los proyectos siguen en `ChatGPT/` por las rutas absolutas) se revisa ahora que `mover_proyecto.py` las rehace. (4) Después del análisis: `leer_seccion.py` para leer por encabezado; RK-76 y RK-77 son de valor medio-bajo. (5) RK-72 espera el texto de `agent-handover`. (6) Anteriores: RK-64, RK-44, RK-42 parcial, RK-47, RK-60, RK-61, RK-39, RK-35 a RK-37, etapa 6 del instalador. Detalle en el [roadmap](../ROADMAP_KIT.md).
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Las sesiones se anotan en la [bitácora](../BITACORA_SESIONES.md). Para el porqué: la [historia](../MEMORIA_HISTORIA_KIT.md), la [continuidad](../CONTINUIDAD_2026-10-13.md) y la [revisión integral](../REVISION_INTEGRAL_2026-10-13.md).

## 2026-11-03 · Cierre de la quinta sesión

Con «integra la 156, hacemos un cierre, clear, retomar y un análisis profundo del kit completo» se integró la #156 y se cerró la sesión. Felipe decidió dejar la 3.10.2 publicada y mantener las comprobaciones, porque son herramientas (DK-036). Se midió la lectura fija de cada comando: `/kit-adoptar` cita 121 KB de documentos (unos 35k tokens) y `/kit-iniciar` 68 KB; el resto, mucho menos. Conclusión: casi no quedan procesos mecánicos que pasar a código; la carga que queda es leer reglas, y decidir qué se puede leer por secciones es juicio puro, para el modelo más capaz y en una sesión limpia (RK-79). La sesión integró las solicitudes #148 a #156: el reconocimiento previo y la versión 3.10.2, `mover_proyecto.py`, `sesion.py ubicacion`, `retomar` y `cierre`, `unidad.py` del mantenimiento y el comprobador de índices.

Estado que dejó de ser vigente: «Sin publicar: MK-130 y MK-131», «RK-76 a RK-78 en desarrollo» y la duda sobre si la 3.10.2 se deja publicada.

## 2026-11-03 · `unidad.py` y el índice de la historia al día

Con «integra 155 y continúa» se integró la #155 y se construyó RK-78: `unidad.py` registra una unidad en todos los lugares del mantenimiento y publica versiones desde un JSON, y restaura todo si el comprobador halla un problema nuevo. Al usar su orden `indices` sobre el repositorio, halló 9 entradas de la historia de esta sesión que no estaban en su índice, un descuido de la regla 8; se agregaron y el comprobador verifica ahora esa condición. También se corrigió «PATCH» por «PARCHE» en el CHANGELOG. Esta entrada se escribió con la propia herramienta. Queda una duda para Felipe: la 3.10.2 no cambia ninguna regla del núcleo, y la regla del mantenimiento dice que la versión sube solo cuando cambia una. Detalle en MK-132.

Estado que dejó de ser vigente: RK-78 en el roadmap y el índice de la historia sin las entradas de la sesión.

## 2026-11-03 · Ubicación, retomar y cierre en código; evaluación de procesos

Con «integra 154» se integró la #154. Felipe aclaró que mover un proyecto no se trata de los chats sino de las rutas fijas, y preguntó si la IA lo detecta sola o si el usuario debe avisar, y pidió evaluar qué otros procesos del kit pueden ser código. Pidió además que, cuando pregunte una opinión en esta etapa, se ejecute y después se le dé la opinión. Se construyó `sesion.py ubicacion`, `retomar` y `cierre`: la identidad de un proyecto es la huella de su primer commit y el equipo guarda dónde lo vio en `~/.kit-universal/proyectos.json`; si la carpeta registrada ya no existe, el proyecto se movió y la IA propone `mover_proyecto.py`. Se evaluaron los diez comandos en un borrador: RK-68 se cerró y se anotaron RK-76 a RK-78. Detalle en MK-131.

Estado que dejó de ser vigente: RK-68 en el roadmap.

## 2026-11-03 · `mover_proyecto.py`

Con «integra 153 y construye» se integró la #153 y se construyó RK-75: `mover_proyecto.py` rehace por código las rutas absolutas escritas en los archivos de un proyecto al moverlo, con simulación primero. Probado en simulación sobre tres proyectos reales y aplicando sobre una copia temporal de uno: 3 archivos y 4 líneas, sin cambiar el original. El recuento previo de rutas absolutas sobrestimaba el trabajo real. Felipe preguntó también si convenía usar un modelo más capaz que Sonnet: se respondió que para esta obra bastaba, y que conviene uno más capaz para decidir reglas del núcleo y para la primera adopción real. Detalle en MK-130.

Estado que dejó de ser vigente: «Nada sin publicar» tras la 3.10.2 y RK-75 en el roadmap.

## 2026-11-03 · Reconocimiento previo del proyecto y versión 3.10.2

Con «integra 152, RK-74 hazlo, lo demás hazlo» se integró la #152, se escribió `reconocer_proyecto.py` y se publicó la 3.10.2. El reconocimiento genera un informe de 4 a 10 KB que `/kit-adoptar`, `/kit-recibir` y `/kit-revisar` leen antes que nada. Probado en seis proyectos reales en solo lectura, mostró lo que las pruebas sintéticas no mostraron: cientos de enlaces rotos por diseño en carpetas históricas contados como errores y una copia histórica tomada por la memoria vigente; se corrigió. La 3.10.2 es PATCH porque lo acumulado no agrega una regla al núcleo; el número queda a corrección de Felipe. Detalle en MK-128 y MK-129.

Estado que dejó de ser vigente: «Nada sin publicar» tras la 3.10.1 y RK-74 en el roadmap.

## 2026-11-03 · Perfiles de aplicación y RK-70

Con «integra la 151 … y continúa con lo demás» se integró la #151. Al abrir RK-70 se vio que el perfil P-02 ya documentaba la lectura directa de `AGENTS.md` desde la 2.1.277 y por qué el respaldo se mantiene: la propuesta se había anotado sin leerlo. Se observó el comportamiento en Claude Code 2.1.296 (con solo `AGENTS.md` carga; con un `CLAUDE.md` que no lo importa, no), y se sumó el tope de 32 KiB de Codex y lo leído de OpenCode. RK-70 se cerró y RK-69 quedó en las cuatro ideas que requieren decisión; dos se descartaron. Detalle en MK-127.

Estado que dejó de ser vigente: RK-70 en el roadmap y RK-69 con seis ideas.

## 2026-11-03 · `dividir_registro.py`

Con «integra 150 y continúa» se integró la #150 y se escribió `dividir_registro.py`, la regla 8 en código: parte un registro grande en índice y tramos, relee del disco cada tramo antes de reemplazar el original y informa o reescribe los enlaces entrantes. Se probó con 19 pruebas y dividiendo en una carpeta temporal la historia del kit de antes de MK-119: 72 entradas, dos tramos, índice de 4 KB, con una comprobación independiente que halló las 72 idénticas. Detalle en MK-126.

Estado que dejó de ser vigente: «RK-68 con `estado` y `dividir` pendientes».

## 2026-11-03 · Herramienta de sesión: la bitácora con la hora real

Con «integra 149 y continúa» se integró la #149 y se siguió con RK-68. Se escribió `sesion.py bitacora`, que agrega la línea de la bitácora con la fecha y la hora del reloj del equipo y no admite otra, porque en esta misma sesión la IA inventó una hora. `/kit-cierre` la usa en su paso 4. Se probó con 12 pruebas y ejecutando la orden instalada desde bash, Windows PowerShell 5.1 y PowerShell 7. Detalle en MK-125.

Estado que dejó de ser vigente: «RK-68 con `bitacora`, `estado` y `dividir` pendientes».

## 2026-11-03 · Corrección sobre RK-66 y comandos en Codex

Tras integrar la #148, Felipe pidió continuar el desarrollo. Al empezar RK-66 se comprobó que el instalador ya escribe `agents/openai.yaml` con la invocación implícita apagada para Codex y OpenCode, con una prueba: el «hallazgo» de la entrada anterior («queda por verificar si Codex invoca solos los comandos») era un error de la búsqueda, que no incluyó ese archivo. RK-66 se descartó. Se leyó la documentación literal de Codex y se documentó cómo se invocan los comandos en esa aplicación (`$` o `/skills`); el comprobador pasó a validar los comandos contra la especificación Agent Skills (RK-67). Detalle en MK-124.

Estado que dejó de ser vigente: RK-66 en el roadmap y «En desarrollo con Felipe: RK-66».

## 2026-11-03 · Estándares abiertos, proyectos parecidos y verificador de proyecto

Felipe preguntó si el kit podía volverse software o un harness conectado y si algo así ya existía. Se investigó con búsquedas y subagentes que leyeron las especificaciones oficiales (`AGENTS.md`, Agent Skills, Claude Code, Codex, OpenCode) y seis proyectos parecidos con su licencia. Hallazgos principales: el instalador ya resuelve la portabilidad de los comandos entre aplicaciones; queda por verificar si Codex invoca solos los comandos (RK-66); ningún proyecto parecido reúne decisiones con motivo, pausa formal y módulos para proyectos que no son de software, lo que no prueba que no exista. Felipe pidió pasar a código lo que no necesita a la IA y tomar ideas según la licencia: se escribió el verificador de proyecto (MK-123), se guardó la investigación en un borrador y se anotaron RK-66 a RK-73. Corrección de lo dicho en la sesión: ai-memory no es un proyecto chico (15.000 estrellas).

Estado que dejó de ser vigente: «Nada sin publicar».

## 2026-11-03 · Versión 3.10.1 y documentación para personas

Con «haz todo» sobre cinco propuestas de documentación que leen personas: el README dice quién lee cada parte del kit, el manual suma «por dónde empezar», la división de registros y lo que revisa `/kit-adoptar`, y el comprobador verifica los comandos (MK-121; no se recortó el README, porque sus diagramas no están en el manual). Felipe leyó los documentos y los aprobó: se integraron las solicitudes #145 y #146. Con «autorizo las ramas y publica» se borraron las ramas integradas de la sesión y se publicó la 3.10.1 (MK-122), PATCH y no MENOR porque lo acumulado no agrega una regla al núcleo; el número queda a corrección de Felipe.

Estado que dejó de ser vigente: «Sin publicar: MK-117 a MK-119» y «MK-120 pendiente de integrar».

## 2026-11-03 · Cierre de la cuarta sesión

Retomada con Sonnet 5.5 y sin encargo. Felipe indicó leer en solo lectura `docs/06-gobierno/PRUEBA_DIVISION_DECISIONES.md` de Web Tu Punto de Inicio: la división de decisiones en dos tramos no perdió contexto (6 de 6) y no ahorró contexto con 66 KB. Se anotó como C-23. Se leyó ia-local-piloto en solo lectura (registros de 58 a 190 KB, decisiones D-0NN que se sustituyen) y se dejó la prueba equivalente preparada en un borrador local, `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md` en la raíz, que Felipe pidió excluir de Git porque es para uso interno; se excluyó en `.git/info/exclude`, solo en este equipo.

Se verificaron los tres hallazgos del aviso contra el kit y se aplicaron en MK-118, sin cambio de versión: dos líneas en la regla 8 (enlaces relativos en subcarpeta, cortes congelados) y la ruta `[RUTA_DEL_KIT]` fuera de la plantilla 11. RK-62 (umbral de 60 KB) y RK-63 (marcas en el índice) quedaron en el roadmap esperando la prueba de ia-local-piloto. Felipe autorizó con «haz los 3» aplicar, anotar e integrar la solicitud de revisión de `cierre-rk-56`.

Después, con «hazlos» sobre cinco mejoras que propuse (MK-119, rama `mejoras-coherencia-2026-11-03`): la historia del kit se dividió en índice y dos tramos de 34 KB, porque el kit no cumplía su propia regla 8; se escribió el comprobador de coherencia con 11 pruebas y se corrigieron dos falsos positivos de su primera versión; se armó el banco de pruebas con un proyecto ficticio para los cuatro comandos sin observar; `/kit-adoptar` busca marcadores sin resolver; y se quitó de la memoria una afirmación sobre el estado de una rama, que `CONTRIBUTING.md` prohíbe. Quedó pendiente el «integra» de Felipe para esa rama. Corrección del 2026-11-03, misma sesión: Felipe lo dio y esa rama se integró; después se actualizaron `CONTRIBUTING.md` y `AGENTS.md` y se anotaron RK-64 y RK-65 (MK-120).

Estado que dejó de ser vigente: MK-117 «sin integrar»; «veintidós casos»; el pendiente de observar la división de registros en otra adopción, que pasó a ser la prueba de ia-local-piloto con RK-62 y RK-63.

## 2026-11-02 · Cierre de la tercera sesión

Retomada tras `/clear` con Sonnet 5.5 y sin encargo; Felipe midió la adopción de la 3.10.0 en Phoenix_Subtitle_Workflow desde la ventana de ese proyecto, y aquí se contrastó en solo lectura. Antes de medir, Felipe reorganizó esa carpeta (era una subcarpeta de Phoenix_OS) y se comprobó con `git status` que quedaba igual. Cifras de la medición (C-22): contexto de 42,4k a 106,1k tras el análisis y a 128,6k tras escribir (+86,2k), sesión de 35 % a 44 %, 183 a 212 peticiones; `/usage` suma todas las sesiones de la máquina, así que sus puntos son un techo. Se verificó el resultado de la adopción (ocho archivos, sin rutas del equipo, imports de `CLAUDE.md`, `Iniciar_Phoenix.bat` borrado) y se corrigió el conteo de archivos del commit, que la IA dio como nueve y diez. Se ajustó con la documentación oficial de la extensión de Python el `settings.json` del proyecto, que fijaba el Python del sistema contra su propia regla; ese ajuste lo hizo la IA del proyecto con un texto redactado aquí.

Decisiones de Felipe: cerrar RK-56 (sin evidencia para recortar `/kit-adoptar`, sin probar el modelo intermedio) y registrar el procedimiento de medición, RK-60 y RK-61. En la rama `cierre-rk-56`: RK-56 cerrada y C-22 anotado, MK-117 (regla 7 de `AHORRO_DE_CONTEXTO.md`, sin cambio de versión), evidencia en RK-44 y RK-47, RK-60 anotada esperando un segundo caso y RK-61, la idea de Felipe de instalar solo lo que es kit en una carpeta fija, con redacción provisional. Corrección propia: se dio por fallo a `/kit-cierre` sin adopción antes de leer su texto; al leerlo, hacía lo que dice (C-22). Aprendizaje anotado en los casos: la IA afirma contenido sin haberlo leído (C-21 y este). Felipe autorizó cambiar o crear ramas en este repositorio.

Estado que dejó de ser vigente (el texto anterior de la memoria, resumido): la medición de RK-56 como pendiente de Felipe en Phoenix_OS; «veintiún casos»; la idea sin registrar de la carpeta fija, ahora RK-61; y el recuento de lo nuevo de la 3.6.1 a la 3.10.0 como novedad del día, que sigue en las entradas de la sesión anterior.

Mejoras conexas vistas y no hechas: la lista de siete tareas para Phoenix_Subtitle_Workflow (respaldo de `Historico/`, revisión de los cinco archivos de `phoenix/core/`, cifras de calidad, referencias a su ubicación, saltos de línea, la pestaña «Acerca de» y el primer trabajo de código) se entregó a Felipe para su ventana y no se aplicó desde aquí. Descartada: que `/kit-adoptar` diga el nivel de modelo antes de leer (sin consecuencia observada). A observar: que `/kit-adoptar` no comprueba una carpeta con un solo proyecto dentro de una subcarpeta, que era el caso de Phoenix_OS; no hay fallo documentado.

## 2026-11-02 · Cierre de la segunda sesión

Cerrada con Sonnet 5.5 tras usar Opus 5.5 para el registro, el iniciador y las reglas. En orden: registro de mejoras partido en índice y tramos (MK-111, RK-45); iniciador al día y corrección de «íntegros» (MK-112, 3.6.1); división de registros y CHANGELOG del kit (MK-113, 3.7.0, RK-06); CHANGELOG de los proyectos (MK-114, 3.8.0, RK-59); variante documental y etiquetas (MK-115, 3.9.0); regla de ser propositivo (MK-116, 3.10.0). Se sacó de Claude Code, sin borrarla, la conversación de la adopción de Phoenix_OS. La IA afirmó sin mirar que la adopción seguía en los archivos de Phoenix_OS y no era cierto; se corrigió (C-21).

Estado que dejó de ser vigente (el texto anterior de la memoria, resumido): la versión 3.6.0 como vigente; los comandos instalados en 3.6.0; «pueden adoptar la 3.6.0»; el seguimiento de MK-110 y de las pruebas del 2026-10-27, que se conservan en las entradas de esas fechas; y el detalle de las versiones 3.6.1 a 3.9.0, que está en sus entradas de esta fecha.

## 2026-11-02 · Versión 3.10.0, el kit pide proponer por iniciativa (MK-116)

Felipe preguntó si la conducta de proponer y agrupar era parte del kit o solo de la memoria de Claude; era lo segundo, y no llegaba a otras IA ni a los proyectos. Se llevó al bloque de reglas y a la plantilla breve, y al mantenimiento se le agregó publicar una versión por unidad o sesión.

Estado que dejó de ser vigente: versión 3.9.0; la conducta solo en la memoria automática.

## 2026-11-02 · Versión 3.9.0, CHANGELOG documental y etiquetas de entrega (MK-115)

Felipe propuso que en un proyecto documental el CHANGELOG sea el registro de cambios y que sirva para volver atrás. Claude aclaró que volver atrás es de Git y que el registro es el índice para encontrar el punto, con una etiqueta por entrega, y esperó la aprobación; Felipe la dio y pidió algo más: que Claude proponga por iniciativa propia las mejoras al núcleo y las agrupe, porque cuatro versiones en un día eran demasiadas. Quedó como conducta (memoria automática, «Proponer y agrupar cambios al núcleo»).

Estado que dejó de ser vigente: versión 3.8.0.

## 2026-11-02 · Versión 3.8.0, formato del CHANGELOG de los proyectos (MK-114)

Felipe preguntó si el formato llegaba a los módulos, a los proyectos nuevos y a las adopciones. La IA había dejado el formato como propuesta (RK-59) para esperar; Felipe respondió que una mejora al kit debe llegar a los proyectos nuevos y a los antiguos, no quedarse en el kit. Se aplicó en la 3.8.0 y RK-59 pasó a cerradas. Lección para el mantenimiento: una mejora transversal se aplica donde llega a los proyectos, y no se deja como idea para esperar sin un fallo que lo justifique.

Estado que dejó de ser vigente: versión 3.7.0; RK-59 abierta.

## 2026-11-02 · Versión 3.7.0, registros que crecen y CHANGELOG (MK-113)

Felipe aprobó las dos propuestas que quedaban en conversación y preguntó si llegarían a los proyectos al adoptar. Para que lleguen, la división de registros se escribió como regla del núcleo (versión MENOR) y no solo como recomendación en un recurso, y `/kit-adoptar` la propone. El CHANGELOG del kit es propio del mantenimiento y no viaja a los proyectos.

Estado que dejó de ser vigente: versión 3.6.1; RK-06 abierta; propuestas sin decidir sobre el CHANGELOG y los registros que crecen.

## 2026-11-02 · Versión 3.6.1, iniciador al día (MK-112)

Felipe preguntó si el iniciador para el orquestador seguía teniendo sentido o debía pasar al manual o al README, y pidió hacer las mejoras sustanciales «porque es parte del motor». Se conservó como archivo, porque `/kit-iniciar` lo aplica e `instalar.py` lo usa para reconocer el kit, y se reescribió en pasos numerados sin quitar reglas. Al hacerlo apareció una contradicción del núcleo: cuatro documentos mandaban leer los componentes 01 a 08 «íntegros». Se corrigió en la 3.6.1. En la misma conversación se respondieron, sin escribir, dos preguntas sobre el CHANGELOG y los registros que crecen; quedan como propuestas en «qué sigue».

Estado que dejó de ser vigente: versión 3.6.0.

## 2026-11-02 · Registro de mejoras en índice y tramos (MK-111)

Primera sesión con el `/kit-retomar` de MK-110: Felipe respondió por número a las siete propuestas (C-21). Pidió sacar de Claude Code la conversación de la adopción de Phoenix_OS para que no se retome y poder medir desde cero (RK-56); se movió a una carpeta temporal de la sesión, sin borrarla, advirtiendo que la adopción sigue en los archivos del proyecto y que las horas de ese proyecto dejan de contarse. Dejó para más adelante formular la medición que calibre los umbrales de RK-44. Subió a Opus 5.5 con `/model opus`, que cambia también el predeterminado, y se aplicó RK-45 en MK-111: el registro de mejoras es un índice y el texto está en tramos; las cerradas del roadmap, en su archivo.

Estado que dejó de ser vigente: «qué sigue» daba como siguiente observar el nuevo `/kit-retomar`, y RK-45 figuraba sin hacer.

Corrección del mismo día: no hace falta una copia anterior a la adopción. La carpeta de Phoenix_OS ya no tenía rastros del kit (C-21).

## 2026-11-02 · Git obligatorio y `/kit-retomar` con propuestas numeradas (MK-110)

Felipe respondió a la propuesta de `/kit-retomar`: la lectura de corrido del README por una persona ajena estaba lista; RK-48 funciona (el cierre termina y avisa que puede hacer `/clear`); la barra oscura quedó bien en Windows 11, que es el que usa; VS Code sin instalar y el instalador en un equipo limpio siguen sin probar. Descartó convertir el README a PDF en herramienta del kit (fue algo puntual). Pidió que los códigos como RK-56 se expliquen al citarlos y que las propuestas vayan numeradas, y decidió que Git es obligatorio (DK-035, RK-58). Phoenix_OS ya estaba adoptado, por lo que RK-56 necesita otro proyecto o una copia.

Estado que dejó de ser vigente: «qué sigue» daba la lectura ajena, RK-58 y RK-48 como pendientes.

## 2026-10-27 · Captura del instalador, barra oscura y ventana maximizada (MK-107 a MK-109)

Felipe preguntó si valía la pena una imagen del instalador en el README; se le recomendó una sola, en el inicio rápido, y aportó la captura (de un equipo ya preparado, aceptada así tras advertirlo). Se recortó la barra de título y se redujo a 1200 px (MK-107, solicitud 129). Después pidió la barra de título negra: se consultó la documentación de Microsoft (`DwmSetWindowAttribute`, desde Windows 11 compilación 22000) y se aplicó con falla silenciosa (MK-108, solicitud 130); lo vio en una ventana de prueba con PowerShell 7, y en Windows PowerShell 5.1 pasaron las pruebas de ventana y guías 8/8 que Felipe ejecutó porque el clasificador de permisos bloqueó dos veces el `-ExecutionPolicy Bypass` y no se evadió; abrió el instalador real y la vio bien. Por último, la ventana se abre siempre maximizada, opción elegida entre tres (MK-109, solicitud 131), vista por Felipe. La captura del README no se rehizo porque se recortó sin la barra. Sin decisión nueva ni cambio de versión.

Estado que dejó de ser vigente: la lista de MK integrados llegaba a MK-106.

## 2026-10-27 · Diagramas de operación y `/kit-cierre` funcional (MK-106, DK-034)

Siguiendo con `/kit-redactar` sobre el README, Felipe declaró `/kit-cierre` funcional por su uso repetido de cierre y retoma (DK-034) y pidió verificar el diagrama contra la operación. Se halló que Git guarda también cada trabajo terminado y que «Trabajar» escribe; Felipe planteó que un solo diagrama podía no bastar y, tras un malentendido (se entendió un diagrama de `/kit-redactar` y luego diagramas para el manual), aprobó el esquema de tres diagramas en el README. Hechos y vistos en claro y oscuro; la frase sobre Git se alineó en el manual, la guía y la ventana del instalador. Felipe pidió después el README en PDF para enviarlo a un amigo: se generó con el generador del kit más un script de la sesión (imágenes incrustadas, enlaces internos como texto) y se dejó en su escritorio; el script no se guardó en el kit.

Estado que dejó de ser vigente: «Sin observar» incluía la bitácora de `/kit-cierre` y el nuevo `/kit-retomar`.

## 2026-10-27 · Manual verificado y comandos al día (MK-105)

En la misma sesión, Felipe pidió `/kit-redactar` para verificar el manual; se cambió a Opus 5.5. VS Code se agregó al paso 2 y se fundió la repetición del ciclo de sesiones. Felipe preguntó si los comandos estaban en todos los documentos: se cruzaron con doce archivos y se corrigieron la guía de comandos (`/kit-redactar` observado) y `NIVELES_DE_MODELO.md` (`kit-redactar` y `kit-informe` en el nivel más capaz). Caso C-20.

Estado que dejó de ser vigente: «Uso real» contaba diecinueve casos.

## 2026-10-27 · VS Code visible en el instalador (MK-104)

Con Sonnet 5.5, tras `/kit-retomar` (sin encargo), Felipe preguntó por VS Code en el instalador y dijo que no aparecía entre las aplicaciones. La casilla existía desde MK-091 pero se ocultaba cuando VS Code ya estaba instalado, como en su equipo, y no había señal de detección. Primero se propuso mostrar el estado; Felipe pidió que se muestre siempre. Fila «VS Code» en «Herramientas», con «Instalado» o «Falta» y la casilla solo si falta; guía del instalador ajustada. Pruebas de ventana y aplicaciones en 7 y 5.1 sin fallos; no se vio la ventana abierta ni se instaló VS Code con la casilla.

Estado que dejó de ser vigente: «Pruebas de Felipe» listaba «la casilla de VS Code» sin precisar que estaba oculta si el editor ya estaba instalado.

## 2026-10-27 · RK-50 cerrado, README y manual revisados (MK-101 a MK-103)

Con Sonnet 5.5, tras `/kit-retomar`, Felipe cerró RK-50 y sacó de la cola lo que queda de RK-49 («eso lo decido yo cuándo y cómo»): DK-033, MK-101, solicitud 118. Después subió a Opus 5.5 para `/kit-redactar readme`, con el lector fijado en una persona invitada que usa la IA en el chat y revisión completa sin cambiar el orden. README (MK-102, solicitud 119): términos presentados en su primer uso, comandos como camino recomendado y no «opcionales», paso 1 sin carpeta fija (Felipe recordó que el instalador resuelve mover el kit; se comprobó en `instalar.py`, el paso 04 y la guía, no en uso), límites con lo no observado. A Felipe se le mostró el README en una rama antes de integrarlo; vio el diagrama en capturas de Edge con tema claro y oscuro y pidió las dos mejoras: los tres comandos de la entrada desde otra IA en orden y Git en la carpeta. Se cambió `generar_diagramas.py` y se regeneraron los SVG. Felipe pidió además integrar `/kit-redactar` en el README y el manual y revisar el manual: MK-103 (solicitud 120) corrigió OpenCode y Codex (comandos instalables, `@` en OpenCode, C-17 y C-18), el orden de los cinco pasos, la tabla de niveles de modelo, retomar que propone y cierre que verifica, y añadió «Comando» al glosario; solicitud 121, el README precisa que OpenCode se instala a mano. Pruebas de guías 8/8 en PowerShell 7; en 5.1 no se corrieron porque el permiso con `-ExecutionPolicy Bypass` se rechazó. No se vio el diagrama en GitHub ni en un teléfono. Las cuatro solicitudes, de la 118 a la 121, están integradas y solo queda `main`.

Estado que dejó de ser vigente: «Qué sigue (2)» listaba RK-50 y el resto de RK-49 entre los pasos de Felipe; «Sin observar» incluía `/kit-redactar`.

## 2026-10-27 · RK-57 y RK-48 (MK-100)

Con Sonnet 5.5, tras `/kit-retomar`, Felipe pidió «hace las rk»; se entendieron como las dos de la cola del nivel intermedio, RK-57 y RK-48, y se dejó fuera RK-58, que la memoria condiciona a su decisión. RK-57: la causa no era el instalador de PowerShell sino `instalar.py`, que omitía el UTF-8 si existía `PYTHONIOENCODING` aunque se lance con `-I`; en este equipo la sesión de Claude Code define esa variable. Se corrigió y se añadió una prueba de Python. RK-48: la documentación oficial de hooks no ofrece ninguno que bloquee `/clear`; `kit-cierre` recibió la verificación de solo lectura. Comandos reinstalados. Detalle y pruebas en MK-100.

Estado que dejó de ser vigente: «Qué sigue (3)» incluía RK-57 y RK-48, y «(1)» decía que no quedaba unidad a medias.

## 2026-10-27 · Versión 3.6.0

Con Opus 5.5, tras `/clear` y `/kit-retomar`, Felipe pidió hacer la unidad RK-53 + RK-54 + RK-55 en la rama `version-3.6.0` (MK-099): Git como requisito, revisión editorial con `/kit-redactar`, `/kit-informe` reducido y `/kit-retomar` que propone cómo seguir. Antes de reducir `/kit-informe` se leyó entero: la mitad era general y lo propio (firma, variantes, exclusiones, PDF) justificaba mantenerlo aparte; cita el proceso del método en vez de invocar a `/kit-redactar`. El criterio propio de que un proyecto sin Git siguiera con un pendiente anotado lo corrigió Felipe (DK-032): la falta de Git se resuelve en el momento, con el instalador del kit o instalándolo la IA. Windows PowerShell 5.1 se pudo ejecutar por primera vez en el equipo y mostró dos fallos de tildes que ya existían (RK-57); el instalador solo cambió el rótulo de Git (RK-58).

Estado que dejó de ser vigente: «Qué sigue (1)» era esta unidad.

## 2026-10-27 · Cola del modelo intermedio y un recorte revertido

Tras `/clear` y `/kit-retomar`, sin encargo del día, Felipe pidió seguir con el modelo intermedio. Se hizo RK-49 en parte (#106, MK-095: nombres neutralizados; las cinco pruebas del núcleo de Windows pasan en PowerShell 7, no en 5.1 por la política de ejecución del equipo), RK-52 (#108, MK-097, con una prueba nueva) y RK-46 (#109, MK-098, flujo en texto y tabla de qué vive dónde).

Un mensaje en inglés, enviado por un clic accidental en la sección de uso, pidió abaratar `/kit-adoptar` por un 25% de consumo que no se vio en ningún informe. Se mostraron tres cambios y, tras un «sigue y aplica» ambiguo, se aplicaron dos (leer menos) en la #107 (MK-096). Felipe dudó de que leer menos conservara la comprensión de la continuidad y pidió revertir; la reversión se integró y la copia instalada volvió al texto de la 3.5.0. Aprendizaje: ante una instrucción ambigua que toca un comando de entrada, preguntar el alcance antes de aplicar. RK-56 queda en medir antes de recortar.

Felipe aprobó el enfoque de RK-54: un proceso editorial único, `/kit-redactar` general y `/kit-informe` reducido a lo propio del informe. Se ejecuta con Opus 5.5.

## 2026-10-27 · Integración de la #103 y plan de sesiones

Tras `/clear` y `/kit-retomar`, Felipe aprobó integrar la #103 (hecho: README como presentación en `main`), confirmó el nombre `/kit-redactar` para RK-54 y pidió incluir RK-55 (que `/kit-retomar` proponga cómo seguir) en la misma unidad de la 3.6.0. Plan: esa unidad con el modelo más capaz; RK-49 y RK-50, y luego RK-52, RK-46 y RK-48, con el intermedio. El estado vigente trae el orden.

## 2026-10-27 · MK-093 y MK-094, cierre de sesión

Cierre de la sesión larga del 26 al 27 de octubre. Resuelto: `/clear` equivale a una ventana nueva (MK-092, medido con `/context`: 65,2k y 66,3k tokens). Licencia de uso no comercial, CC BY-NC 4.0 para la documentación y PolyForm Noncommercial 1.0.0 para el código (MK-093, DK-030, solicitud 102 integrada), con la aclaración de Felipe de que el núcleo de Windows parte de un archivo suyo que otra persona probó y mejoró. Dos reglas nuevas en `AGENTS.md` y `CONTRIBUTING.md`: lo que viene de otro proyecto entra adaptado, neutral y con procedencia registrada, y el README se revisa cuando cambia lo que ve una persona. README reescrito en cinco pasadas (MK-094, RK-51), con la lección de que acortar oraciones por la herramienta de redacción lo dejó entrecortado y de que el orden por las preguntas del lector y «cada sección prepara la siguiente» es lo que da hilo; el primer diagrama no se había contrastado con el manual y omitía el camino de otro origen. Diagrama SVG en versión clara y oscura, verificado con Chrome. Git pasa a requisito (DK-031). Quedaron fuera del README los registros internos y las tres formas de usar una copia, que pasan a `CONTRIBUTING.md`. Registradas RK-48 a RK-54. La solicitud 103 quedó abierta: el clasificador de permisos bloqueó su integración. Antes de este cierre, el estado vigente decía que MK-093 estaba en una rama.

## 2026-10-26 · MK-092

`/clear` equivale a una ventana nueva, por indicación de Felipe, que prefirió `/clear` para no acumular conversaciones y pidió comparar. Medido con `/context` tras `/kit-retomar`: 65,2k tokens tras `/clear` y 66,3k en ventana nueva, con la misma base fija (~35k). El motivo de «no con `/clear`» en `AGENTS.md` no constaba en ningún registro. `AGENTS.md`, el manual y `AHORRO_DE_CONTEXTO.md` quedan alineados; se anota RK-48. Antes de este cambio, el estado vigente decía que la 3.5.0 seguía en su rama; ya estaba en `main` (solicitud 100). Detalle en el registro de mejoras, MK-092.

## 2026-10-26 · MK-091

Ubicación del kit portable y VS Code en el instalador, versión 3.5.0 (MENOR), por indicación de Felipe, que pidió algo efectivo para que un proyecto se ejecute limpio sin importar la carpeta ni si llegó por GitHub o AnyDesk, y añadir VS Code al instalador. Decisión DK-029. RK-43 aplicado: el archivo de reglas referencia el kit por nombre y remite a `~/.kit-universal/ruta.txt`, que escribe `instalar.py` (y por tanto el instalador de Windows); `--versiones` avisa si falta o apunta a otra copia; `kit-adoptar` sustituye una ruta escrita y `kit-iniciar` no escribe la del equipo. VS Code: winget `Microsoft.VisualStudioCode`, documentado en la documentación de winget de Microsoft (la página de VS Code no lo menciona) y observado como instalador de usuario; casilla «Instalar VS Code» junto a los accesos, que esperan a ese paso. Comprobado: 25 pruebas de `instalar.py`; las seis suites del instalador en PowerShell 7 y 5.1 (la de guías falló una vez al cerrar con una excepción de DLL tras 7/7 y no se repitió); PSScriptAnalyzer limpio. No comprobado: instalación real de VS Code, la ventana con una persona, OpenCode y Codex leyendo `ruta.txt`, un segundo equipo. Felipe informó que ejecutó `instalar.py` al inicio de la sesión y que cerró la sesión anterior y retomó con `/clear` en la misma ventana; falta medir el peso con `/context` para decidir `/clear` frente a ventana nueva.

## 2026-10-26 · MK-090

Ahorro de contexto en el bloque de reglas, versión 3.4.0 (MENOR), por indicación de Felipe, que preguntó si el ahorro debía ser parte de la operativa del núcleo y no solo de los comandos. Medido en bytes: el bloque completo 15 KB y la plantilla breve 7 KB; la regla suma unos 500 bytes a cada una. Sin recortes: no hay evidencia en los casos de que alguna línea falle o sobre. Fusionadas las solicitudes de revisión 98 y 99 en `main`. En el roadmap: RK-46 con el formato decidido (texto, no Mermaid ni imagen, por el renderizador del instalador), RK-47 nuevo (contabilizador de consumo por proyecto, con la evidencia de que los registros de Claude Code traen los tokens) y RK-44 al día. Documentación consultada: conteo de tokens de Anthropic (gratuito, exige clave de API, estimación, tokenizador nuevo con cerca de un 30 % más de tokens). Comprobado: 21 pruebas del instalador de comandos y búsqueda de la versión anterior en lo vigente. No comprobado: la regla en un proyecto real ni su costo con `/context`. Quedó abierta la contradicción sobre `/clear` frente a una ventana nueva.

## 2026-10-25 · MK-087

- Felipe probó `@kit-adoptar` en OpenCode 2.1.3 en otro equipo, primero en una carpeta que agrupa proyectos y luego en el piloto de IA local. Mostró que en OpenCode los comandos se usan con `@` y no con `/`, y varios fallos de los comandos de entrada (C-17 y C-18). Se corrigieron los comandos y la documentación (MK-087). Quedan RK-42, perfil por aplicación y modelo, y RK-43, la ruta del kit portable en los proyectos.

## 2026-10-25 · MK-086

- La tanda 2 del piloto halló que un paso que escribía por stderr cortaba la lectura del motor y quedaba fallido aunque terminara bien. Se reprodujo en el motor del kit y se corrigió en el motor y en las llamadas a programas externos de los pasos, con una prueba para cada lugar que falla con el código anterior. La guía de instaladores ganó el criterio P13.

## 2026-10-25 · MK-085

- La evaluación del piloto con la guía halló dos defectos que el motor del kit compartía: la simulación no validaba que el script existiera y los parámetros con valor vacío se pasaban a los pasos. Se corrigieron en el motor, con una prueba para cada uno que falla con el código anterior.

## 2026-10-25 · MK-084

- Felipe pidió definir cómo construir bien un instalador y poder pedir a otro chat que evalúe con esa definición el de su proyecto. Se revisaron en solo lectura el instalador del piloto de IA local y el lanzador de Phoenix Chapter Manager y se escribió el borrador de la guía (DK-028): tres niveles, criterios comprobables y catálogo de fallas. Se aplicó el mismo día al instalador del piloto, en su sesión: lo clasificó en el nivel 3 con 11 hallazgos, y dejó seis correcciones a la guía y un hallazgo para el motor del kit (RK-40). El comando que la ejecuta espera la prueba real del instalador del kit y revisar Phoenix.

## 2026-10-25 · MK-083

- Felipe hizo la primera prueba real del instalador: cuatro pasos, cero fallos. Los logs mostraron tildes rotas en el paso 04 y un paso 01 contado como omitido aunque cambió `core.quotepath`. Pidió logs lo más completos posible, porque permiten evaluar el desempeño y lo que puede salir mal. Se enriquecieron el motor y los pasos 01 y 04. Codex y OpenCode comparten carpeta pero no se deduplican: OpenCode agrega metadatos propios.

## 2026-10-25 · MK-082

- Felipe encontró Inicio cargado de texto y pidió que la ventana se ajuste a la pantalla. Inicio pasó a filas con insignias y ayuda al pasar el mouse, lo opcional desplegable y una barra fija abajo; la ventana toma su tamaño del área útil de la pantalla.

## 2026-10-25 · MK-081

- Felipe vio que el instalador ofrecía comandos que Claude Code ya tenía y preguntó qué pasa en un equipo sin nada. Inicio pasó a «Qué necesitas»: cuatro niveles con su porqué, casillas por cosa, estado de los comandos por aplicación y bloqueos con su razón. La prueba en un equipo limpio queda descrita con Windows Sandbox.

## 2026-10-24 · MK-080

- Guía del instalador para personas, primera en la pestaña Guías. Al escribirla se vio que el aviso de `core.quotepath` no tenía casilla de aceptación cuando no había nada más que instalar; ahora cuenta como pendiente.

## 2026-10-24 · MK-079 y DK-027

- La aplicación de escritorio de OpenCode no deja el comando `opencode`; ahora se detecta por su entrada de desinstalación. Felipe propuso integrar Qwen Code con el modelo local de su piloto: queda como DK-027 y RK-37, condicionado a que el modelo pase la prueba de herramientas y a una prueba guiada.

## 2026-10-24 · MK-078

- Pestaña Guías para consulta: ocho documentos con formato, búsqueda en todos y enlaces. Para verla sin repetir el incidente de las teclas simuladas, la ventana se manejó con UI Automation sobre su propio proceso y se capturó con PrintWindow.

## 2026-10-24 · Caso C-16

- Anotada como caso la revisión de ia-local-piloto con `/kit-revisar` del 2026-10-23; el reflog del kit muestra que su copia estaba en la rama `instalador-etapa-2`. Fecha del estado vigente puesta al día.

## 2026-10-24 · MK-077

- Etapa 4b del instalador: aplicaciones de IA con el método que documenta su fabricante y accesos de los proyectos en el escritorio. La documentación oficial corrigió dos supuestos de DK-026: OpenCode no documenta `winget` y la aplicación de escritorio de ChatGPT es la que trae Codex. Al intentar desplazar la ventana con teclas simuladas, las teclas llegaron a otra ventana de Felipe; la captura se borró y el método se dejó de usar.

## 2026-10-24 · MK-076

- Etapas 4 y 5 del instalador: mantenimiento con sus comprobaciones, lanzador `Instalador del kit.cmd` y documentos al día. En el equipo de Felipe, la identidad de Git es por proyecto y no global: el aviso se rehízo para leer la que Git ve dentro del kit. Un `git checkout .` escrito por error, que habría descartado el trabajo sin confirmar, fue bloqueado por el control de permisos; después se confirmó el trabajo en la rama como punto seguro.

## 2026-10-24 · DK-026

- Felipe aprobó ampliar el instalador: instalar las aplicaciones de IA que falten y elegir con cuáles trabajar, más seis comprobaciones salidas de lo vivido (rama del kit, comandos de otra copia, accesos del escritorio, Git, modelo predeterminado y registro de lo instalado). Al roadmap: cambiar de aplicación (RK-35) y mover proyectos de equipo (RK-36). Lo que vio en ia-local-piloto fue, por las fechas, la copia del kit en la rama `instalador-etapa-2` durante su revisión del 2026-10-23; no está escrito en ese proyecto.

## 2026-10-24 · MK-075

- Etapa 3 del instalador: ventana WPF con tema oscuro y seis pestañas, que diagnostica al abrir y ejecuta los pasos con el motor del núcleo. Antes, Felipe preguntó si un instalador afecta a las sesiones que usan el kit; la respuesta, en el chat, fue que no: ningún comando lo lee, no cambia reglas y escribe fuera del kit.

## 2026-10-24 · MK-074

- Etapa 2 del instalador completa: pasos 02 (Python con el gestor oficial, DK-025) y 03 (detección de aplicaciones), y módulo de detección que no ejecuta los accesos de `WindowsApps`. La solicitud de revisión 74 se integró antes. Felipe pasó la sesión al modelo más capaz con `/model opus`, que cambia también el predeterminado.

## 2026-10-21 · MK-073

- Etapa 2 del instalador, parcial: pasos 00, 01, 01b, 04 y 05 en `Codigo/Instalador_del_kit/`, con su suite de 12 casos en 5.1 y 7. Quedaron para el nivel más capaz el paso 02 (Python) y el 03 (aplicaciones). La etapa 1 se integró antes, en la solicitud de revisión 73.

## 2026-10-20 · MK-072

- Etapa 1 del instalador: los comandos y `instalar.py` pasaron a `Adaptadores/Comandos_del_kit/`; cada comando instalado lleva la versión del kit; `--versiones` y `--retirar-obsoletos` (RK-17 cerrada). Comandos reinstalados en Claude Code.

## 2026-10-20 · Revisión de los registros

- A pedido de Felipe se revisó que todo quedara registrado. Se actualizaron el título del estado vigente, la versión recomendada para los proyectos, lo no observado, los comandos instalados y la adopción propia; se añadió la entrada de MK-065 que faltaba en el registro de mejoras y se actualizó RK-28.

## 2026-10-20 · MK-071

- DK-024 corrige DK-023: Git y su hook siempre; GitHub CLI o GitLab CLI según la cuenta. Versión 3.3.2: GitHub como un servicio remoto entre otros.

## 2026-10-20 · DK-023

- Felipe decidió el lanzador, Git solo con cuenta de GitHub, tema oscuro y el hook donde haya Git.

## 2026-10-20 · Diseño del instalador

- Felipe propuso un instalador en PowerShell con pestaña de mantenimiento, tomando como patrón el de su proyecto ia-local-piloto. Diseño escrito para su revisión, en Opus.

## 2026-10-20 · MK-070

- Requisitos en tres niveles y primeros pasos en el manual, y primeros pasos de cada aplicación en el borrador de guías, por indicación de Felipe.

## 2026-10-20 · MK-069

- Instalador de los comandos para ChatGPT Codex y OpenCode y borrador de sus guías, por indicación de Felipe en DK-022.

## 2026-10-20 · MK-068

- Felipe aprobó la estructura del manual común. Versión 3.3.1 preparada para que la vea antes de integrarla.

## 2026-10-20 · DK-022

- Felipe definió el alcance del kit, agentes con acceso a archivos, y pidió un manual común con guías para Claude Code, ChatGPT Codex y OpenCode: DK-022 y RK-32.

## 2026-10-20 · MK-067

- Convención de nombres con el criterio de Felipe, DK-021. Felipe aprobó la 3.3.0 con tildes y ñ permitidas fuera de lo técnico, e indicó integrarla.

## 2026-10-18 · MK-066

- Tercer seguimiento del caso C-12: pertinencia de cada sección en informes a terceros, aprobado por Felipe en DK-020. Sin cambio de versión.

## 2026-10-18 · RK-30

- Felipe planteó que el criterio de tamaño de la memoria se fijó en una sesión extrema de la limpieza web. Anotado en el roadmap para observar, sin cambiar la regla.

## 2026-10-18 · MK-065

- Corrección: el estado vigente decía que ningún proyecto usuario había adoptado la 3.0.0. Web Tecno y Tu Punto la adoptaron el 2026-10-17 y la limpieza web declara la 3.1.0. Casos C-13 a C-15.

## 2026-10-18 · MK-064

- Felipe aprobó e indicó integrar la 3.2.0, y pidió `/kit-informe`: DK-019.

## 2026-10-18 · MK-063

- Segunda tanda de observaciones del caso C-12, con las prioridades de DK-018. Versión 3.2.0 preparada para que Felipe la vea antes de integrarla.

## 2026-10-18 · MK-062

- Felipe trajo seis observaciones de la intervención en el sitio del proyecto de limpieza web, caso C-12, y decidió prioridades y la forma del recorrido de incidentes: DK-017. Versión 3.1.0, MENOR, integrada dentro de la delegación DK-015.

## 2026-10-17 · MK-061

- Las decisiones del responsable pasan a un registro propio, `DECISIONES_KIT.md`, extraídas de esta historia, de la continuidad y de los casos. El estado vigente las enlaza en vez de resumirlas.
- La autorización del mantenimiento queda registrada como delegación, DK-015, con la lista de lo reservado.
- Las unidades sin cambio de versión se anotan en el changelog con una línea que enlaza su entrada del registro de mejoras.

## 2026-10-17 · MK-059 y MK-060

- Felipe trajo diez observaciones de su trabajo en Web Tu Punto de Inicio, escritas por él; caso C-11. De ellas salió la versión 3.0.0, preparada en MK-059.
- Felipe indicó integrarla después de verla, lo que aprobó el número MAYOR que exige la regla de numeración, y reinstalar los comandos. Pidió además adoptarla en el propio kit; Tu Punto la adopta él desde su ventana, y Web Tecno cuando lo reactive.
- MK-060: adopción en el mantenimiento. La memoria se separó en este archivo y un estado vigente breve.
