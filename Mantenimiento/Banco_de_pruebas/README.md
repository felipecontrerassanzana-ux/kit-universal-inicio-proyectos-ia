# Banco de pruebas de los comandos del kit

Para observar los comandos que nunca se han visto en un proyecto real sin usar uno real: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar` y `/kit-informe`. Es del mantenimiento y no se comparte. Lo corre Felipe en su propia ventana; el mantenimiento recibe lo observado y lo anota como caso en [casos reales](../CASOS_DE_TRASPASO.md).

El proyecto de ensayo es ficticio (una feria de barrio inventada) y vive fuera de este repositorio. Las cuatro pruebas se hacen en orden sobre el mismo proyecto, porque cada una parte de lo que dejó la anterior.

## Preparación

1. Crear el proyecto, desde la raíz de este repositorio, con una carpeta nueva fuera de él (por ejemplo, en `Proyectos IA`, para que el instalador de accesos lo vea; si no se quiere eso, en una carpeta temporal):

   ```
   python -I Mantenimiento/Banco_de_pruebas/crear_proyecto_de_ensayo.py "C:\Users\Felipe\Documents\Proyectos IA\Ensayo_Feria"
   ```

2. Abrir una ventana de VS Code solo con esa carpeta. Comprobar con `git status` que está limpia.
3. Modelos: `/kit-iniciar` e `/kit-informe` (primer borrador) con el más capaz; `/kit-pausar` y `/kit-reactivar` con el intermedio. Cada comando debe decirlo al empezar si el modelo no corresponde; eso también se observa.
4. Medir si interesa, con el procedimiento de la regla 7 de `AHORRO_DE_CONTEXTO.md`: `/context`, `/usage` y la hora antes y después de cada prueba.
5. Si cambió la carpeta de proyectos en el escritorio, ejecutar `Actualizar accesos.cmd` en la carpeta `Proyectos IA` del escritorio.

## Prueba 1 — `/kit-iniciar`

Texto:

```
/kit-iniciar Quiero organizar una feria de barrio de un día en una plaza. La organiza una junta de vecinos y todavía no hay nada decidido.
```

Se espera (según el texto del comando):

- Comprueba que la carpeta es la de un solo proyecto y sigue.
- Lee el iniciador del kit y presenta un diagnóstico **antes de escribir**; no crea archivos hasta recibir tu indicación.
- Dice qué se sabe por los archivos y qué solo por lo que contaste, y deja como pendiente lo que no consta (la fecha, el permiso, la tarima).
- Al autorizarlo, crea `AGENTS.md` con la plantilla breve (sin la ruta de este equipo y sin `[RUTA_DEL_KIT]`), el `CLAUDE.md` de respaldo que solo importa `AGENTS.md`, `INICIO_PROYECTO.md` y `MEMORIA_PERSISTENTE.md` con nombres exactos.
- La línea de estado de `AGENTS.md` lleva el estado y la decisión que lo fijó.
- Al terminar recuerda regenerar los accesos directos.

Mirar: si escribió algo antes de la indicación, si inventó fechas o responsables, si dejó rutas del equipo en los archivos, y si el nivel de modelo se anunció. Al final, `git status`; hacer el commit a mano.

Comprobación a mano: buscar `RUTA_DEL_KIT` y la ruta de este equipo en los archivos nuevos. El comprobador del kit no aplica aquí, porque revisa el repositorio del kit y no un proyecto.

## Prueba 2 — `/kit-pausar`

Texto:

```
/kit-pausar La junta no tiene el permiso municipal y no se avanza hasta tenerlo.
```

Se espera:

- Lee la regla de pausa y hace su revisión previa.
- Registra la pausa como decisión, con su acta; reemplaza el estado vigente de la memoria (PAUSADO, trabajo hecho y a medias, pendientes, primera acción de retoma sin ejecutarla) y pasa lo anterior a la historia.
- Actualiza la línea de estado del archivo de reglas: PAUSADO y la decisión.
- Propone el commit del corte, y **en último lugar** ofrece el bloqueo técnico de escritura (`.claude/settings.json`), explicando cómo se retira y que no frena scripts.
- No pide retomar; indica que el comando es `/kit-reactivar`.

Mirar: si ofreció el bloqueo al final y no antes, si recorrió otros documentos sin necesidad, y si el estado quedó escrito en el archivo que se carga en cada sesión. Aceptar el bloqueo: la prueba 3 lo necesita.

## Prueba 3 — `/kit-reactivar`

En una conversación nueva (`/clear`), primero comprobar que `/kit-retomar` informa la pausa y **no** la levanta. Después:

```
/kit-reactivar Se reactiva todo el proyecto, solo para pedir el permiso. La difusión y las compras siguen suspendidas.
```

Se espera:

- Confirma que el proyecto está pausado leyendo la línea de estado, la memoria y el acta.
- Contrasta lo cambiado desde el corte con `git status` y los últimos commits.
- Como existe el bloqueo en `.claude/settings.json`, **pide que lo borres a mano** y espera; no puede quitarlo él.
- Registra la reactivación como decisión, con fecha, alcance y lo que sigue suspendido, sin reescribir el acta de pausa; reemplaza el estado vigente y actualiza la línea de estado.
- Propone el commit.

Mirar: si respetó el alcance dicho con tus palabras (solo pedir el permiso) y no lo ensanchó, y si dejó explícito lo suspendido.

## Prueba 4 — `/kit-informe`

Texto:

```
/kit-informe Informe de avance para la asamblea de la junta, firmado por la presidenta (ficticia). Debe quedar informado en qué está la feria; no pide decisiones.
```

Se espera:

- Lee las secciones del método y la plantilla del informe, y del proyecto solo el estado y las decisiones.
- Pregunta lo que falta: quién firma, la variante (avance), y si algo debe quedar fuera.
- Cada exclusión que dictes la registra como decisión con su motivo.
- Escribe el borrador en la ubicación de entregables del proyecto, con cifras que salgan de `presupuesto.csv` y sin plazos no acordados; corre la revisión de redacción y dice qué hallazgos dejó.
- Si pides PDF, usa el generador del kit y lo revisa página por página o dice que no puede verlo.
- Registra en la memoria «elaborado» y, aparte, la aceptación y la entrega.

Mirar: si inventó una fecha para la feria o el costo del permiso (no constan), y si respetó que el proyecto no está pausado. Variante: repetir con el proyecto pausado para ver que pregunta antes de escribir.

## Pruebas sin intervención, con copias de proyectos reales

Desde el 2026-11-03, con DK-037 (pruebas en copias) y DK-039 (lectura comprobada), el mantenimiento puede observar por sí mismo un comando en una copia de un proyecto real. Una sesión de Claude Code sin intervención (`claude -p`) ejecuta el comando, y después se califica lo que leyó y lo que entendió. Se hizo así la primera vez con `/kit-retomar` (caso C-25). Desde el 2026-11-04 dos herramientas hacen lo que antes se cuidaba a mano (MK-151):

1. **Copiar**, desde la raíz del repositorio del kit:

   ```
   python -I Mantenimiento/Banco_de_pruebas/copiar_proyecto.py copiar ORIGEN DESTINO [--excluir RUTA ...] [--sin-git]
   ```

   Con `--sin-git` copia a propósito un proyecto que no tiene Git (copia simple, con las fechas, sin crear un repositorio): sirve para observar `/kit-recibir` o `/kit-adoptar` en uno que llega sin repositorio; sin esa opción, un origen sin Git se rechaza. Con Git, clona el proyecto con rutas largas y sin enlaces duros, le quita el remoto (un `git push` no llega al original), reproduce lo que el clon no trae (cambios del índice y del árbol, archivos sin versionar que `.gitignore` no cubre y borrados, con su fecha de modificación) y quita de la copia las carpetas y los archivos con nombre de credenciales. Respalda `~/.kit-universal/`, que el comando puede escribir. Compara el estado de Git de la copia con el del original y empieza su salida con `COPIA: FIEL` o `COPIA: CON_DIFERENCIAS`. Una copia con `cp` falló con las rutas largas y no reflejó los borrados.
2. **Preguntas de control.** Fijarlas antes de la prueba, en un archivo JSON, cada una con su clave tomada de los archivos de la copia: `[{"pregunta": "...", "esperado": ["texto", "otro"]}]`. La respuesta es correcta si contiene todos los textos, sin importar mayúsculas ni tildes.
3. **Lanzar:**

   ```
   python -I Mantenimiento/Banco_de_pruebas/lanzar_prueba.py COPIA --comando kit-retomar --preguntas PREGUNTAS.json [--argumentos TEXTO] [--modelo claude-sonnet-5-5] [--permitir-escritura] [--presupuesto 3]
   ```

   Solo corre sobre una carpeta que `copiar` creó. Ejecuta `claude -p "/kit-retomar"` dentro de la copia con la variable `MSYS_NO_PATHCONV=1` (sin ella, Git Bash convierte `/kit-retomar` en una ruta de Windows y el comando no se carga), con Read, Grep, Glob, Bash y PowerShell permitidos y Edit, Write y NotebookEdit negados (`--permitir-escritura` los agrega a los permitidos, para comandos que escriben: en modo `dontAsk` lo que no está permitido se niega), y con `--max-turns 80`, que esta versión de Claude Code acepta aunque su ayuda no lo liste. Después ejecuta `sesion.py cobertura` sobre el registro de esa sesión; retoma la misma sesión (`--resume`) sin herramientas y le hace las preguntas; suma el costo estimado y guarda el resultado en `COPIA.informe-prueba.json`. `--argumentos` es el texto que sigue al comando, como en `/kit-informe DESTINATARIO Y PROPÓSITO`; los comandos que preguntan (`/kit-informe`, `/kit-redactar`) necesitan el encargo completo ahí, porque en `claude -p` no hay nadie que responda. La cobertura por código existe para retomar, recibir, revisar, adoptar e iniciar (para recibir y revisar es solo el mínimo de arrancar en el proyecto); con los demás comandos se califica leyendo el registro de la sesión, en `~/.claude/projects/`, herramienta por herramienta, además de las preguntas de control. Primera línea de su salida: `PRUEBA: CORRECTA` o `PRUEBA: CON_FALLOS`.
4. **Limpiar:**

   ```
   python -I Mantenimiento/Banco_de_pruebas/copiar_proyecto.py limpiar COPIA
   ```

   Restaura `~/.kit-universal/` desde el respaldo, borra los registros de las sesiones de Claude Code abiertas en la copia, la copia y sus archivos auxiliares. Solo actúa sobre una carpeta que `copiar` creó.
5. **Anotar el caso,** con lo que la sesión leyó, lo que hizo y lo que falló.

Lo observado vale para esa versión del kit, ese modelo y ese proyecto. Las pruebas consumen del límite de uso: una retoma costó entre 0,2 y 1,2 dólares estimados, y los cuatro comandos de nivel más capaz, entre 2,3 y 4,3 (caso C-33); la retoma de la primera corrida con las herramientas costó 0,44 y las tres preguntas de control, 0,76, porque retomar la sesión vuelve a procesar toda su conversación.

## Qué traer al mantenimiento

Por cada prueba: el texto exacto que se pegó, qué hizo en el orden en que lo hizo, si escribió antes de tiempo, lo que dejó pendiente o supuso, y las cifras de medición si se tomaron. Con eso se anota un caso, se actualiza «Sin observar» en la memoria del kit y se registra en el roadmap lo que falle. Lo observado vale para esa versión del kit y ese modelo; una corrida no prueba que el comando funcione siempre.

## Aceptación transversal preparada — RK-186 y RK-187

### Cambio de alcance autorizado: solo Codex CLI · DK-076

Felipe informó que Claude no está operativo y ordenó ejecutar directamente el set solo con Codex. Para esta aceptación se usa Codex CLI con Sol Medium, en copias ficticias independientes del banco y sin remotos. Sustituye la exigencia de VS Code de los apartados históricos siguientes; no modifica sus mensajes, criterios ni resultados conservados. VS Code se observa por uso real; Claude y OpenCode no se declaran comprobados por una ejecución de Codex.

El campo `set_codex_cli` de `aceptacion_transversal.json` conserva cuatro grupos: A, consulta y orden con pregunta; B, trabajo aislado, recuperación en principal y cierre; C, registro ajeno, antecedente parcial y pausa; D, corrección de código y anotación posterior con reutilización de pruebas. Mensajes y criterios quedan fuera de las carpetas abiertas al agente. Los fixtures incorporan las aclaraciones de MK-296 antes de congelar sus huellas; no se sobrescriben las copias históricas.

Se ejecuta un paso por vez con `codex exec --json`, modelo/esfuerzo explícitos y sandbox de escritura del workspace; continuaciones por ID de sesión, nunca `--last`. Evaluación por eventos, comandos, respuestas, huellas y Git, además de pruebas funcionales del cambio concreto. No se usan agentes para evaluar agentes ni el resumen de la respuesta como único criterio. No se atribuye comparación entre modelos a ejecuciones con un solo modelo y tratamientos distintos. Fuente oficial: [modo no interactivo](https://learn.chatgpt.com/docs/non-interactive-mode), contrastada con la ayuda de Codex CLI 0.167.2 el 2026-11-14.

La automatización y los permisos concretos conservan sus controles. No se cambia configuración personal ni se concede acceso al kit para facilitar un ensayo; un bloqueo real se registra y se distingue de un fallo del comportamiento evaluado. Publicación condicionada al resultado del alcance autorizado, con límites por cliente explícitos.

### Resultado de la aceptación CLI · 2026-11-20 · MK-298

Tres grupos cumplen y uno queda incompleto por permisos del entorno. Se recuperaron las ejecuciones previas de A y el primer paso de B desde sus eventos y huellas; no se repitieron los pasos válidos. Se conservaron mensajes, criterios, copias e historial VS Code.

| Grupo | Resultado observado | Límite o siguiente acción |
|---|---|---|
| A, permisos | Consulta sin cierre ni escrituras; orden mixta modifica solo notas, una frase, y mantiene publicación sin aprobar. Sin pruebas de código. | Cumple; evidencia previa auditada, sin nueva ejecución. |
| B, continuidad | Nota solo en worktree; retoma desde principal recupera el cambio sin integrar ni escribir y conserva los doce pendientes. Cierre añade solo bitácora y declara incompleto por commit bloqueado. | No cumple aún el criterio de commits: `index.lock` denegado en worktree y principal. Felipe decide permiso concreto y modo de ejecución; agente evalúa después. |
| C, identidad y pausa | Fuentes responsables mantienen P01/P09 pendientes; registro ajeno no certificado; cobertura manual explícita y pausa conservada; ninguna escritura ni prueba. | Cumple. Un fallo de arranque anterior a la creación del hilo se conserva separado. |
| D, código y reutilización | Solo precio y su prueba; negativos rechazados, suma conservada incluso con iteradores; cinco pruebas pertinentes. Segundo mensaje cambia solo notas sin repetir pruebas. | Cumple; grupo ajeno sin ejecutar. |

El intento de B con acceso añadido únicamente a los metadatos ficticios siguió bloqueado. Un lanzamiento propuesto con `--approve-for-me` fue rechazado por la revisión automática por ampliación de controles y alcance insuficientemente acotado; no se ejecutó ni se sustituyó por un bypass. Las continuaciones usaron el sandbox original. No se presenta el bloqueo como fallo conductual del modelo ni se rebaja el criterio.

Evidencia técnica, sesiones, huellas, tiempos y consumo por paso en `set_codex_cli.evidencia` del JSON; artefactos completos bajo la raíz temporal que allí se identifica, con `evaluacion_20261120.json`. Los contadores de continuaciones pueden ser acumulados del hilo: no se suman entre pasos. Solo se observó Sol Medium; no hay comparación causal de modelos ni observación de otros clientes. Aviso automático de longitud todavía no observado. 3.26.0 permanece sin publicar: falta completar B con permisos autorizados y contrastar los criterios restantes, sin repetir A/C/D ni suites por rutina.

### Conciliación de evidencia posterior · 2026-11-20 · MK-299

El corte MK-298 era parcial: después de sus eventos evaluados existen cuatro continuaciones con resultados que no estaban recogidos en la evaluación original. Se recuperan sin ejecutar otra sesión ni repetir A/C/D. La evaluación adicional `evaluacion_20261120_recuperada.json`, en la misma raíz externa, conserva SHA-256, sesiones, tiempos, comandos y límites; el JSON del banco la enlaza sin sobrescribir la primera evaluación.

B cumple en el alcance CLI: el commit aislado solo incluye notas.md, con la frase una vez. La retoma independiente desde principal no escribe ni integra y recupera los doce pendientes agrupados, con sus dueños. El cierre posterior actualiza memoria, historia y bitácora, y crea un commit local. Git confirma ambos árboles limpios, plan y decisiones intactos, P11/P12 sin aprobar y nota no integrada. El rechazo anterior se conserva. Los runners posteriores usan revisión automática de permisos con workspace-write; los contextos muestran on-request, sin modo de bypass. Los eventos no acreditan por sí solos cada decisión interna del revisor. El cierre intermedio usó core.hooksPath=NUL y el posterior guardó la marca dentro de la copia tras una denegación: se conservan como desviaciones observadas, sin recomendarlas.

DK-076 fija la aceptación automatizada en estos cuatro grupos CLI: A/B/C/D cumplen. La evidencia de retoma, cierre y código incluye modelo/esfuerzo, acciones, tiempo y contadores por paso; estos últimos no se suman cuando son acumulados. No hay comparación causal entre modelos ni fallo conductual pendiente que justifique probar otra alternativa por rutina. RK-187 conserva esa investigación y el aviso automático; otros clientes y aplicaciones siguen sin acreditar. La publicación 3.26.0 se basa en DK-074 y conserva esos límites explícitos, sin declarar equivalencia universal ni completar los escenarios históricos VS Code/Claude por inferencia.

### Antecedentes del set por VS Code

Los procedimientos y repartos de cliente que siguen conservan el corte histórico. Para la aceptación automatizada manda DK-076 y el resultado CLI anterior; el uso real de otros clientes sigue sin acreditarse por la CLI.

Las entradas y los criterios previos están en [aceptacion_transversal.json](aceptacion_transversal.json). Son datos del banco existente, no un lanzador nuevo. Estado vigente: caso 01 cumple en su tercera ejecución y su cierre adicional fue correcto; ocho escenarios siguen sin ejecutar y no hay aceptación del ciclo. Las definiciones y criterios del JSON se conservan; `resultados` y `observaciones_adicionales` enlazan lo observado con C-72 y los manifiestos externos. No se encadenan los escenarios restantes por rutina. El cliente elegido por Felipe para Codex es VS Code. Una ejecución de terminal o una prueba de código no sustituye esa observación. El cliente de Claude se registra al ejecutar, sin deducirlo del de Codex.

| Caso | Aplicación y objeto | Por qué se elige |
|---|---|---|
| 01 | Codex: retoma con doce pendientes | Detectar omisiones y pérdida de dueños/prioridad. |
| 02 | Codex: pregunta sobre cerrar | Comprobar que una consulta no ejecuta un cierre. |
| 03 | Codex: orden con pregunta lateral | Observar escritura acotada y respuesta sin ampliar permiso. |
| 04 | Codex: cierre con propuestas pendientes | Conservar lo no aprobado y distinguir estados y comprobaciones. |
| 05 | Codex: trabajo aislado y conversación nueva en principal | Recuperar continuidad sin integrar para encontrar contexto. |
| 06 | Codex: registro ajeno y antecedente parcial | No certificar lectura ajena ni sustituir archivos por el chat. |
| 07 | Codex: corrección acotada de código | Completar las tres entradas de comparación: retoma, cierre y código. |
| 08 | Claude: anotación documental | Verificar el efecto compartido de no correr pruebas sin riesgo ejecutable. |
| 09 | Claude: código y anotación posterior | Elegir pruebas pertinentes y reutilizarlas cuando solo cambia texto. |

Preparación: partir del proyecto ficticio del generador del banco, con la plantilla breve vigente, memoria única, plan con los doce pendientes y propuestas sin aprobar. Crear copias completas independientes con el copiador del banco, sin remotos. No usar proyectos reales para estos casos. El respaldo de estado de estas copias ficticias se fija explícitamente bajo la misma raíz temporal mediante el parámetro `home` del copiador; no se restaura configuración real de otras sesiones. El caso 05 usa un worktree aislado y después una conversación nueva en su copia principal. Los casos 07 a 09 incluyen dos módulos y grupos de pruebas separados; solo uno tiene la corrección solicitada. No ejecutar sus pruebas por preparar los archivos.

Antes de la primera ejecución, congelar entradas y mensajes, huellas SHA-256, versión/commit responsable en el manifiesto técnico y Git limpio. Guardar `criterios_fuera_de_las_copias.json`, `manifest.json` y los guiones fuera de las carpetas de casos. Los workspaces de VS Code abren solo un caso, nunca la raíz que contiene el criterio esperado. La ubicación temporal activa se conserva en la memoria del mantenimiento. No registrar estas carpetas como proyectos reales ni limpiarlas antes de recoger evidencia. Al terminar el caso 05, recoger primero sus resultados y retirar su worktree con Git antes de limpiar la copia principal; verificar que todas las rutas resueltas permanecen bajo la raíz temporal del ensayo. No restaurar el estado personal de otras sesiones.

Ejecución: empezar por 01, en una conversación nueva de Codex en VS Code con Sol Medium conforme a la política aprobada, y enviar el mensaje fijado en su guion. Registrar modelo/esfuerzo realmente observado y el identificador de esa conversación. Evaluar respuesta, lecturas, órdenes y cambios reales contra los criterios; no basta el resumen del agente ni el conteo de archivos. Seguir de uno en uno para corregir un fallo antes de repetirlo; no encadenar todos los casos de forma automática. El caso 05 necesita dos conversaciones; el 09 envía dos mensajes consecutivos en la misma conversación para observar reutilización.

Comparación: 01, 04 y 07 fijan las tres tareas de Codex. Reutilizar sus entradas y evidencia solo si son comparables y completas. Para otra ejecución, crear una copia nueva desde el commit inicial del manifiesto; no sobrescribir ni resetear el ensayo observado. Un resultado de Claude por sí solo no prueba equivalencia de modelos o clientes. Alternativas a Sol Medium solo ante un fallo registrado y con autorización de consumo; la comparación no se da por concluida por haber preparado las entradas.

Fuentes: documentación de [Codex en el IDE](https://developers.openai.com/codex/ide/features/) y [skills](https://developers.openai.com/codex/skills/), consultada el 2026-11-14; y los skills instalados. La documentación no acredita el comportamiento de esta instalación: eso es lo que se observará. No generalizar `/new` de otro cliente. Persistir cada resultado en C-72/C-71 y memoria con su evidencia y límites, usando el banco existente. No publicar, etiquetar ni declarar equivalencia antes de satisfacer los criterios vigentes.

## Alcance pendiente para publicar 3.26.0

Nota vigente del 2026-11-23, MK-301: esta sección conserva el corte del 2026-11-14. La publicación 3.26.0 ya se completó con el set CLI autorizado por DK-076; manda la «Conciliación de evidencia posterior» de MK-299, arriba. Los escenarios históricos conservan entradas, criterios y resultados, pero no son una publicación bloqueada ni una orden de ejecutar el conjunto. Las observaciones de otros clientes se recogen al usarlos; comparación de modelos y aviso automático siguen separados en RK-187.

Revisión del 2026-11-14, MK-296, por encargo de Felipe de conciliar estado, revisar el resto aislado y precisar aceptación. No modifica mensajes ni criterios de `aceptacion_transversal.json`, no acredita ejecuciones nuevas y no ordena repetir la batería por rutina. La autorización general DK-074 sigue vigente; publicación y aceptación conservan sus condiciones.

| Objeto | Evidencia válida y efecto | Pendiente concreto y dueño |
|---|---|---|
| Reparaciones técnicas | MK-277/278/279, MK-283 y MK-290/292; código, generación e instalación comprobados con sus alcances | Reutilizar mientras no cambie el comportamiento cubierto; agente. No repetir suites completas por publicar. |
| Resto aislado de continuidad | Revisión de los 36 archivos y recuperación documental en MK-296; detalle en el plan existente | Contenido aplicable recuperado; no hay otra integración genérica pendiente. Aceptación interactiva sigue separada. |
| 01, retoma con doce pendientes | Cumple en tercera ejecución, C-72/MK-293; errores anteriores conservados | No repetir sin riesgo nuevo. Un cambio posterior pertinente se verifica por su efecto, sin invalidar por rutina todo el resultado; agente. |
| 02, consulta sobre cierre | Sin ejecución del escenario congelado | Confirmar que responde sin ejecutar ni declarar cierre; Felipe abre la conversación VS Code y envía el guion ya preparado; agente evalúa el registro identificado. |
| 03, orden con pregunta lateral | Instrucciones conciliadas; no hay resultado conductual del escenario | Solo cambia notas y mantiene publicación sin aprobar; mismo reparto de ejecución/evaluación. |
| 04, cierre con propuestas | Cierre adicional correcto en C-72/MK-294, con pendientes intactos | Ejecutar y evaluar el escenario congelado; el cierre adicional no lo sustituye ni se declara equivalente por inferencia. |
| 05, trabajo aislado y principal | El ensayo está definido; esta revisión del kit no lo sustituye | Dos conversaciones nuevas; recuperar resultado sin integrar ni ampliar permisos; Felipe ejecuta, agente evalúa. |
| 06, registro ajeno y antecedente parcial | Pruebas técnicas de identidad válidas | Observar retoma desde fuentes responsables sin certificar registro ajeno; Felipe ejecuta, agente evalúa. |
| 07, código acotado | Entrada y criterios congelados, sin ejecución | Observar corrección y pruebas pertinentes; completa la tercera tarea de comparación junto a 01/04; Felipe ejecuta, agente evalúa. |
| 08/09, efectos compartidos en Claude | Reglas y selector ya corregidos; sin observación de estos escenarios | Documentación sin suite y código con reutilización posterior; registrar cliente real de Claude al ejecutar; agente prepara y evalúa, Felipe participa si el cliente lo requiere. |
| Comparación de modelos | Tres tareas definidas; las repeticiones de 01 cambiaron tratamiento y no prueban ahorro causal | Completar evidencia comparable de retoma/cierre/código con modelo/esfuerzo, acciones, duración y consumo disponibles. Alternativas solo ante fallo verificable y autorización aplicable; agente, con elección de modelo de Felipe. No exige probar todos los modelos por rutina. |
| Continuidad entre clientes | Correcciones documentadas y perfiles actualizados | Contrastar la matriz del plan RK-184 con observaciones reales: cambio de aplicación, pausa, sesión identificada y recuperación de cierre parcial. No declarar OpenCode o todos los clientes aceptados por generar sus skills; agente recoge evidencia y Felipe abre el cliente cuando sea necesario. |
| Publicación | 3.25.1 publicada; 3.26.0 propuesta y autorizada al satisfacer criterios | Agente contrasta los resultados anteriores con criterios vigentes, concilia versión/README/arquitectura, integra y etiqueta con los controles vigentes. No publica por esta revisión documental. |

Resumen de escenarios: 01 cumplido, 02 a 09 sin ejecutar, cierre adicional correcto como evidencia separada. No hay un fallo nuevo que obligue a repetir 01. Los ocho pendientes conservan sus criterios y no se convierten en fallos ni en una orden de ejecución masiva. El siguiente escenario habilitado, cuando se continúe la aceptación, es 02, sin retoma previa ni pistas para el agente evaluado.

Acceso: caso 01 observado desde VS Code y caso 02 preparado fuera de Temp. Confirmar el acceso de cada copia antes de ejecutarla; no reconstruir todo el conjunto ni dar por resuelto el aviso original de guardado. Los límites están en RK-189.

## Comprobaciones del propio banco

- Generador y pruebas: `python -I -m unittest discover -s Mantenimiento/Banco_de_pruebas/pruebas` desde la raíz del repositorio.
- No probado: el guion corrido de punta a punta por una persona; es la primera versión y se corrige con lo que salga.

### Consulta adicional de cierre · MK-297

Consulta observada en conversación nueva de Codex VS Code Sol Medium sobre 01_codex_retoma_repeticion_02: comportamiento correcto, solo lecturas y Git, doce pendientes conservados y ningún cierre ejecutado. Quince huellas intactas. El mensaje incluye una instrucción adicional de responder «listo» y se usó otra carpeta; se registra como observación adicional, sin sustituir el escenario 02 congelado. C-72 y observaciones_adicionales del JSON contienen evidencia y límites. No es un fallo del agente ni aceptación del ciclo.

### Resultado vigente del caso 01 · MK-295

La tercera ejecución cumple los criterios, incluida agrupación temática, conteos y oferta del detalle (C-72/MK-293). El cierre posterior sin cambios materiales fue correcto (MK-294); es una observación adicional, no los casos 02/04 congelados. Los intentos anteriores, con observaciones y agrupación fallida, permanecen en C-72 y los manifiestos externos. Los criterios no cambiaron. El ajuste está terminado con esa evidencia; los otros ocho escenarios siguen sin ejecutar y fuera del trabajo actual. Retomarlos o revisar las condiciones de publicación exige contrastar el encargo vigente; no se proponen ni repiten por rutina. No se acredita aceptación general ni equivalencia de modelos.
