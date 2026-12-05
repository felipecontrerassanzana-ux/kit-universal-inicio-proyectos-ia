# Arquitectura del Kit Universal de Inicio de Proyectos con IA

Versión del kit 4.0.0 · 2026-11-30. Este documento explica cómo está construido el kit y por qué. Es para quien quiera entender qué implica adoptarlo: una persona de ingeniería que evalúa si confiar en él, quien lo mantiene, o quien lo quiere extender. No enseña a usarlo: para eso están el [README](../README.md) y el [manual de usuario](../MANUAL_USUARIO.md). El inventario de capas y componentes está en la sección 3; los cambios de cada entrega, en el [CHANGELOG](../CHANGELOG.md).

Autoría: Felipe Contreras, con Claude.

El estado del proyecto se comparte entre aplicaciones; el adaptador describe capacidades y el contexto efectivo identifica aplicación, cliente y sesión. Cambiar de cliente no duplica la memoria ni amplía permisos. Una comprobación de cobertura o consumo solo acredita la sesión identificada de su aplicación; sin soporte, se declara el límite.

## 1. El problema que resuelve

Una consulta suelta a una IA no muestra sus límites. Un proyecto que dura semanas, abarca muchos archivos o toca sistemas reales sí los muestra, y son tres:

1. **Olvida entre conversaciones.** Una sesión nueva no sabe por qué se descartó una alternativa, confunde una idea explorada con un requisito aprobado y propone rehacer lo ya decidido.
2. **No cumple de forma confiable lo que se le pide en un prompt.** «Lee todos los documentos», «no modifiques nada en pausa» o «anota la hora exacta» se cumplen a veces. Se observó que un modelo se queda con el resumen de una herramienta y no abre los documentos, inventa horas, ejecuta por su cuenta un script durante una revisión de solo lectura, o pasa por alto una restricción en un archivo largo.
3. **Las conversaciones largas se encarecen sin que se note.** En las aplicaciones de agentes, cada mensaje vuelve a enviar todo el historial. Una sesión que se alarga acumula un consumo de entrada desproporcionado frente a varias sesiones cortas, y agota el límite de uso de una cuenta en pocos días. La reacción natural, no cerrar nunca la conversación para no perder el hilo, empeora el problema.

El kit responde a los tres a la vez con una sola decisión de diseño: **el estado del proyecto vive en archivos bajo Git, no en el chat; y lo que se pueda comprobar con código no se le pide a la IA como obediencia.** La conversación pasa a ser desechable.

## 2. Principio rector: quién hace qué

La arquitectura reparte el trabajo en tres, y cada tarea va a quien la hace mejor:

| Código local | La IA | La persona |
|---|---|---|
| Contar, medir, comparar huellas SHA-256, leer el reloj del sistema | Comprender el propósito del proyecto y cruzar fuentes | Fijar el objetivo, las prioridades y los límites |
| Comprobar en el registro de la sesión que se abrieron de verdad los archivos obligatorios | Detectar contradicciones reales entre documentos | Aprobar, ajustar o descartar cada propuesta antes de escribir |
| Rotar el estado vigente a la historia y avisar si un pendiente se perdió | Redactar el estado nuevo y los informes | Autorizar pausas, reactivaciones, entregas y cambios de rumbo |
| Medir horas y tokens por proyecto; vigilar el tamaño de la conversación | Proponer mejoras conexas, numeradas | Decidir cuándo cerrar una sesión; intervenir sistemas externos, publicar o gastar |

El código es determinista, no consume contexto y no alucina. La IA aporta juicio donde no hay una respuesta calculable. La autoridad sobre qué se decide y qué se hace con efectos fuera del proyecto es siempre de la persona. Una regla que depende solo de que el modelo la recuerde se considera débil; la defensa buena es la que falla en voz alta cuando el modelo no la cumple.

## 3. Anatomía: las capas

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../Recursos/Imagenes/capas_del_kit_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="../Recursos/Imagenes/capas_del_kit_claro.svg">
  <img alt="Capas del kit, de arriba abajo: la persona escribe un comando y decide; los comandos del kit, procedimientos instalados para Claude Code, ChatGPT Codex y OpenCode, llaman a las herramientas locales, en Python y PowerShell; algunas usan motores opcionales; las herramientas leen y escriben los archivos del proyecto bajo Git, la única fuente de verdad (reglas, memoria, decisiones, registros y entregables). A un lado, las reglas y el método, texto que lee la IA: el núcleo común, los métodos transversales y los módulos por tipo de trabajo" src="../Recursos/Imagenes/capas_del_kit_claro.svg">
</picture>
</p>

- **Núcleo, métodos y módulos.** Texto que la IA lee. El núcleo es lo que usa todo proyecto: iniciar, recibir, retomar, pausar, el control de colaboración y decisiones. Los métodos son transversales (investigar, analizar fuentes, comparar alternativas, trazabilidad). Los módulos se eligen según el tipo de trabajo: documental, evaluación de productos, sitios web, procesos, instalación y mantenimiento recuperable, migración entre proveedores de IA.
- **Comandos.** Procedimientos con el estándar de skills, que se instalan y se adaptan a tres aplicaciones: Claude Code, ChatGPT Codex y OpenCode. Una persona los invoca; la IA no los dispara sola.
- **Herramientas.** Cumplen lo que el texto solo pide. Se describen en la sección 5.
- **Instalador.** Una ventana de Windows que prepara el equipo (Git, Python, VS Code), detecta las aplicaciones, instala los comandos, crea los accesos, mantiene el kit y mueve carpetas de proyectos. Pide como requisitos el acceso al repositorio del kit en GitHub y una carpeta de proyectos; el kit se actualiza hasta su última versión publicada (la etiqueta `vX.Y.Z`, no la punta de `main`) y los comandos se reinstalan en el mismo paso.

La metodología no depende de Windows ni de una aplicación. El instalador y el núcleo recuperable sí son de Windows. Algunas herramientas de medición leen hoy los registros que guarda Claude Code (sección 8).

### Núcleo universal

Los ocho componentes de [Inicio Universal](../Inicio/README.md) establecen el arranque y la continuidad:

| Componente | Función |
|---|---|
| [01 · Prompt de inicio](../Inicio/01_PROMPT_INICIO_UNIVERSAL.md) | Remite al [iniciador](../Inicio/INICIADOR.md), que es el arranque único desde la 3.11.0 |
| [02 · Matriz inicial](../Inicio/02_MATRIZ_INICIAL_PROYECTO.md) | Definir el proyecto y reconocer pendientes |
| [03 · Estructura de carpetas](../Inicio/03_ESTRUCTURA_BASE_CARPETAS.md) | Formular y revisar el esquema propio del proyecto |
| [04 · Memoria persistente](../Inicio/04_MEMORIA_PERSISTENTE_PLANTILLA.md) | Estado vigente breve, historia aparte y qué se registra según el tipo de cambio |
| [05 · Reglas para agentes](../Inicio/05_AGENTS_PLANTILLA.md) | Instrucciones persistentes del proyecto, línea de estado, nivel de modelo y bloque único de reglas |
| [06 · Reanudación y traspaso](../Inicio/06_PROMPT_REANUDACION_Y_TRASPASO.md) | Continuar desde archivos y evidencia |
| [07 · Checklist de recepción](../Inicio/07_CHECKLIST_ARRANQUE_Y_RECEPCION.md) | Comprobar definición, estructura y coherencia |
| [08 · Pausa y continuidad](../Inicio/08_PAUSA_Y_REVISION_CONTINUIDAD.md) | Registrar el corte y las condiciones de retoma |

Muchas veces el núcleo y los métodos transversales bastan, sin ningún módulo especializado.

### Métodos transversales

Los [métodos transversales](../Metodos/README.md) se eligen según la pregunta que se necesita resolver. Cubren investigación, análisis documental, comparación de alternativas, diagramas y modelos, organización y trazabilidad, narrativa y continuidad, y capacidades y autoridad. Sirven a cualquier tipo de proyecto sin imponer una solución.

### Módulos especializados

Los módulos se suman solo cuando el trabajo lo pide, y elegir uno no obliga a seguir todos sus pasos. Varios pueden convivir en el mismo proyecto, que mantiene una sola memoria y un solo registro de decisiones. Todos siguen la versión del kit, salvo el de migración, que tiene la suya.

Los siguientes módulos atienden el tema del proyecto:

| Necesidad | Módulo | Versión | Resultados que ayuda a formular |
|---|---|---|---|
| Preparar documentación para una decisión | [Proyectos documentales](../Modulos/Documentales/README.md) | Del kit | Índice argumental, borradores, evidencias y revisión editorial y visual |
| Evaluar equipamiento, servicios, proveedores o soluciones completas | [Productos y soluciones](../Modulos/Productos/README.md) | Del kit | Requisitos, alternativas equivalentes, operación, costos y aceptación |
| Estructurar un sitio o portal | [Sitios y portales web](../Modulos/Web/README.md) | Del kit | Levantamiento público, arquitectura, contenidos y prototipo autorizado |
| Comprender o formular un proceso | [Procesos y flujos](../Modulos/Procesos/README.md) | Del kit | Actores, tareas, decisiones, excepciones y validación |
| Montar o mantener sistemas con recuperación | [Instalación y mantenimiento recuperable](../Modulos/Recuperable/README.md) | Del kit | Diagnóstico, dependencias, puntos de control, reanudación, reversión, secuencias seguras y respuesta a incidentes |

Para una operación sobre el propio proyecto, el módulo de **[Migración y continuidad](../Modulos/Migracion/README.md)** (versión 1.3.0) guía la recepción por otra aplicación, la copia cuando corresponda, la coordinación y las pruebas de recepción. Cambiar de aplicación sobre la misma carpeta no exige activarlo por rutina.

Ejemplos de selección:

- **Informe gerencial para una decisión:** núcleo, investigación y análisis de fuentes cuando hagan falta, y módulo documental.
- **Evaluación de proveedores o compra de equipamiento:** núcleo, módulo de productos y comparación. La evaluación no autoriza comprar ni contratar.
- **Documentación de un proceso comercial u operativo:** núcleo y módulo de procesos; el documental se suma si hace falta preparar una entrega.
- **Propuesta de portal:** núcleo, investigación y módulo web. No publica el sitio.
- **Intervención técnica autorizada:** núcleo, módulo recuperable y fichas de configuración y aceptación.

### Recursos reutilizables

- **[Trece plantillas](../Recursos/Plantillas/README.md):** diez fichas vacías, una versión breve de las reglas del proyecto, un informe ejecutivo y un CHANGELOG. Se copian al proyecto solo las necesarias.
- **[Comandos del kit](../Recursos/Adaptadores/Comandos/README.md) e [instalador para Windows](../Recursos/Herramientas/Instalador/README.md):** con instalación y operación descritas en sus guías. Son el camino recomendado, no el único: sin ellos, el [iniciador](../Inicio/INICIADOR.md) y los pedidos con tus palabras que muestra el [manual](../MANUAL_USUARIO.md#cómo-se-hace-en-cada-aplicación) siguen el mismo método, porque ningún comando tiene reglas propias.
- **Herramientas opcionales en Python:**
  - [Inventario y verificación](../Recursos/Herramientas/Inventario/README.md): comparar archivos y comprobar copias.
  - [Verificador y reconocimiento de proyecto](../Recursos/Herramientas/Verificador/README.md): revisar datos mecánicos, resumir la carpeta antes de leerla y comparar reglas al adoptar.
  - [Herramientas de sesión](../Recursos/Herramientas/Sesion/README.md): reunir el estado, comprobar lecturas según la aplicación, registrar sesiones y memoria, verificar cierres y dividir registros sin resumirlos.
  - [Mudanza y reorden](../Recursos/Herramientas/Mudanza/README.md): mover carpetas y archivos con respaldo y corrección de rutas y enlaces.
  - [Índices de carpeta](../Recursos/Herramientas/Indices/README.md): contrastar el índice con sus archivos y generar un mapa documental.
  - [Verificación de citas](../Recursos/Herramientas/Citas/README.md): comprobar que una fuente descargada contiene la cita indicada.
  - [Pruebas por alcance](../Recursos/Herramientas/Pruebas/README.md): seleccionar comprobaciones según el cambio; la IA contrasta la selección con el riesgo y la evidencia válida.
  - [Revisión de redacción](../Recursos/Herramientas/Redaccion/README.md): señalar posibles repeticiones y oraciones sobrecargadas antes de entregar un documento.
  - [Generador de informes en PDF](../Recursos/Herramientas/Informes/README.md): generar HTML y PDF con Chrome o Edge; PyMuPDF permite comprobar el PDF y renderizar páginas, y Pillow prepara las capturas.
- **[Transcripción local de audio y video](../Recursos/Herramientas/Transcripcion/README.md):** herramienta opcional con un motor en su propio entorno; conserva los originales y marca los tramos dudosos. Requiere autorización para instalar y descargar modelos. Se ensayó con una grabación real en español, cuya transcripción aceptó la persona; el alcance y las métricas están en la guía.
- **[Referencia técnica para Windows](../Recursos/Herramientas/Windows/README.md):** scripts PowerShell y suites de prueba. La metodología universal no depende de Windows. Sus [pruebas](../Recursos/Herramientas/Windows/VALIDACION.md) cubren esos scripts por separado; no acreditan una instalación completa ni su funcionamiento en un proyecto nuevo.

Al iniciar o adoptar se acuerda por proyecto cómo respaldar la bandeja de aportes. La [herramienta de base](../Recursos/Herramientas/Sesion/BASE_PROYECTO.md) crea solo archivos ausentes tras aprobar el plan y ayuda a comprobar la integridad de los originales. El flujo aún necesita observación en una recepción real.

## 4. El estado de un proyecto: modelo de datos

Un proyecto gobernado por el kit mantiene unos pocos archivos con roles distintos. Esa separación es lo que permite retomar rápido sin perder historia.

| Archivo | Rol | Se lee | Se escribe |
|---|---|---|---|
| Reglas del proyecto (`AGENTS.md`) | Cómo se trabaja aquí; lleva la **línea de estado** (ejecución, pausa) al inicio | Siempre, al abrir la sesión | Al cambiar una regla o el estado |
| Memoria, apartado **Estado vigente** | Dónde está el proyecto hoy y qué sigue | Entero, en cada apertura | Se **reemplaza** en cada cierre; tiene un tope de unos 10 KB |
| Historia de la memoria, decisiones, registro de cambios, bitácora | Qué pasó y por qué | Solo el tramo que hace falta | Solo se **agrega**: nunca se resume ni se recorta |
| Plan o roadmap | Pendientes operativos | Al retomar | A medida que avanzan |
| Entregables | El trabajo del proyecto | Según la tarea | Según la tarea |

Tres propiedades sostienen el modelo:

- **El estado vigente es corto a propósito** y distingue lo comprobado de lo que no. Lleva marcas explícitas: `[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]` y `[vence AAAA-MM-DD]`. Al retomar, una herramienta las lista aparte para que la IA verifique lo dudoso o vencido antes de apoyarse en ello. Lo comprobado puede decir quién lo respalda (`[verificó: persona]` o `[verificó: IA]`) y una corrección de un dato ya escrito se anota en la historia, que no se reescribe, en lugar de cambiarlo en silencio.
- **La historia no se comprime.** Un resumen automático deforma las decisiones pasadas. Cuando un registro pasa de unos 200 KB, `dividir_registro.py` lo parte en un índice de una línea por entrada y tramos de unos 40 KB, sin cambiar una palabra, y comprueba en disco que todas las entradas estén antes de sustituir el archivo original.
- **Git es requisito**, no una opción: da la historia exacta de cada cambio, permite revertir y es lo que hace desechable a la conversación.

La bandeja de aportes distingue originales y registros de revisión. Cada proyecto acuerda si versiona los originales revisados o mantiene un índice en Git con respaldo externo declarado. El registro conserva fecha, ruta, tamaño y SHA-256; declarar un respaldo no acredita su integridad. La [herramienta de base](../Recursos/Herramientas/Sesion/BASE_PROYECTO.md) crea solo archivos ausentes desde un plan aprobado y permite contrastar copias locales; no reemplaza esa decisión ni modifica archivos existentes.

## 5. Los subsistemas

### 5.1. Ciclo de una sesión

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../Recursos/Imagenes/sesion_codigo_e_ia_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="../Recursos/Imagenes/sesion_codigo_e_ia_claro.svg">
  <img alt="El código reúne estado, Git y lectura obligatoria. La cobertura automática exige lector compatible e identidad de sesión; sin ellos, la IA declara la lectura manual. Las mediciones dependen del adaptador, de la identidad y del acceso; no hay aviso automático universal de longitud. La IA lee, contrasta y ejecuta dentro del permiso vigente; propone lo que requiera decisión. Al cerrar, el código cruza pendientes, archiva el estado y verifica el cierre; la IA registra resultados y pendientes y guarda con el permiso vigente. Tras un cierre completo, la persona abre otra conversación según su cliente y retoma desde los archivos. Los comandos se muestran sin prefijo." src="../Recursos/Imagenes/sesion_codigo_e_ia_claro.svg">
</picture>
</p>

`sesion.py` reúne lo mecánico en cada extremo. Al retomar: ubicación del proyecto, lista de lectura obligatoria, estado vigente, marcas de lo no comprobado, estado de Git y estado del propio kit frente a GitHub y de los comandos instalados (al día, atrasado o sin acceso). Al cerrar: la marca de que el cierre empezó, el reemplazo del estado, el archivo de lo anterior, el registro de la sesión y una verificación final. El consumo depende de un lector compatible, la identidad de la sesión y el acceso. Los diagramas muestran los nombres de comandos sin prefijo; se invocan con la sintaxis de cada aplicación.

Dos propiedades de seguridad del cierre:

- **Cruce de pendientes.** Antes de reemplazar el estado, el código extrae los identificadores (decisiones, casos, mejoras) y las líneas marcadas como pendientes del estado anterior y los cruza con el nuevo y con el resto de los documentos. Si un pendiente desaparece sin quedar anotado en otro lugar, avisa antes de cerrar.
- **Idempotencia y recuperación.** Ejecutar el cierre dos veces no duplica ni la historia ni la bitácora. Una marca fuera del repositorio permite detectar que una sesión anterior se cortó a mitad del cierre; la siguiente retoma lo informa antes que nada.

### 5.2. Lectura comprobada y bloqueo en pausa

- **Cobertura de lectura.** Un manifiesto declara qué documentos exige leer cada comando de entrada (retomar, iniciar, recibir, adoptar, revisar), sumando los que el propio proyecto nombra en su sección de arranque. Antes de informar, la IA ejecuta `sesion.py cobertura`, que, con un lector compatible y la sesión identificada, comprueba que cada documento se haya abierto con la herramienta de lectura, en el modo exigido (entero, por sección, estado vigente). Una búsqueda por palabra no cuenta como lectura. El resultado es `COMPLETA`, `INCOMPLETA` (con lo que falta y desde qué línea) o `SIN_REGISTRO`. El adaptador Codex incorporado en 3.27.2 separa identidad, eventos y consumo; la capa común calcula requisitos y rangos. Solo acredita resultados atribuibles y texto entregado coincidente con el archivo vigente; rechaza recortes, errores y sintaxis no reconocida. Se observó en VS Code; los demás clientes requieren observación propia. OpenCode y las sesiones sin registro compatible conservan declaración manual, sin acreditar registros ajenos.
- **Pausa con candado técnico.** Pausar un proyecto registra el acta y cambia la línea de estado. Además, en Claude Code se puede colocar una regla de permisos que deniega cualquier edición. Retirarla para reactivar es un acto manual de la persona.

### 5.3. Economía de contexto y medición

- **Aviso de longitud en Claude Code.** Un gancho opcional en cada mensaje mide cuántos tokens de contexto leyó la última respuesta. El diseño es que, por debajo de 150.000 tokens (configurable), no añada nada al chat; al cruzarlo, avisa que conviene cerrar con `/kit-cierre` y limpiar con `/clear`. Que por debajo del umbral no inyecte nada en uso real se dedujo del registro y de las pruebas; no se distinguió de que el gancho no corriera. El aviso no es universal; cada cliente conserva su alcance y condiciones.
- **Avisos en Codex.** Los ganchos opcionales `aviso_modelo.py` y `aviso_consumo.py` aportan información del modelo y del consumo entre mensajes, cuando el cliente los admite y su configuración está aprobada. La consulta de consumo usa la conversación identificada y distingue sus contadores de la cuota compartida de la cuenta. Configurar un gancho o ejecutarlo directamente no prueba que el cliente lo dispare. Los avisos no interrumpen una llamada del modelo en curso; el margen para cerrar debe revisarse antes de iniciarla.
- **Identificación del modelo sin aviso.** `sesion.py modelo --aplicacion codex` valida hilo, proyecto y turno abierto y lee su modelo/esfuerzo antes de preguntar. No usa el modelo predeterminado de configuración ni un turno anterior y no activa ganchos. Su formato interno puede cambiar: una incompatibilidad devuelve SIN_DATOS. La traducción a niveles sigue siendo provisional y la lectura no acredita capacidad ni aprobación del gancho.
- **Medición por proyecto.** `tiempo_por_proyecto.py` calcula las horas de trabajo activo (una pausa mayor de 15 minutos no cuenta) y `consumo_por_proyecto.py` los tokens por proyecto, sesión y comando. Ambos leen los registros de Claude Code, reconocen los registros de mudanza para no contar dos veces una conversación copiada y unen bajo la ubicación actual la historia de un proyecto que cambió de carpeta.
- **Delegar en agentes no abarata por sí solo.** En una medición (una sola, con documentos distintos), repartir la lectura de tres documentos en tres agentes en paralelo costó 3,2 veces más entrada que leerlos en línea, porque cada agente arranca con su propio contexto y cada informe que vuelve hace releer la conversación principal. El kit no usa agentes para lecturas paralelizables; el adaptador de Claude Code resume qué hereda y cuánto cuesta cada mecanismo de delegación (`MODELOS.md`).
- **No se recorta la lectura inicial.** Se probó y recortarla perdía contexto con un ahorro marginal. Lo que el kit ataca es el alargamiento de las sesiones.

### 5.4. Reconocimiento y verificación en solo lectura

Antes de que la IA explore un proyecto existente, el código hace dos pasadas, sin escribir nada:

- **Reconocimiento.** Comprueba primero que la carpeta abierta sea un solo proyecto, y se detiene si es el kit o una carpeta que agrupa varios. Luego entrega una radiografía de pocos kilobytes: peso por carpeta, estado de Git, archivos del kit presentes, versión adoptada, esquema de encabezados de los documentos grandes y copias o huérfanos probables.
- **Verificador en diez frentes.** Existencia y tamaño del archivo de reglas y su línea de estado; marcadores de ruta sin resolver; estado vigente y registros dentro de sus topes; datos con vigencia vencida; documentos de la raíz con una versión distinta de la de la memoria; registros históricos; secretos en texto; carpetas de credenciales sin ignorar en Git; enlaces relativos rotos; y bytes (saltos de línea CRLF y LF mezclados, `.ps1` con caracteres no ASCII sin BOM, `.cmd` y `.bat` no ASCII o con LF).

### 5.5. Mudanza transaccional de carpetas

Mover un proyecto, o una carpeta con muchos, cambia rutas absolutas y enlaces relativos dentro de los archivos. El motor de mudanza no renombra a ciegas:

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../Recursos/Imagenes/mudanza_verificada_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="../Recursos/Imagenes/mudanza_verificada_claro.svg">
  <img alt="Mudanza verificada en cinco pasos: comprobar (manifiesto del origen y previsión de restos), copiar sin seguir enlaces simbólicos, verificar byte por byte con código independiente, reescribir rutas absolutas y enlaces relativos con respaldo, y barrer los restos de la ruta antigua. Si no queda ninguno, la mudanza queda completa y se puede borrar el original; si queda alguno, queda incompleta y se bloquea el borrado" src="../Recursos/Imagenes/mudanza_verificada_claro.svg">
</picture>
</p>

1. **Comprobar.** Calcula el manifiesto del origen (tamaño, fechas, atributos, huella SHA-256 por archivo) y prevé los restos de la ruta antigua que habría; si alguno bloquea, lo dice antes de copiar.
2. **Copiar** el árbol sin seguir enlaces simbólicos ni uniones de dependencias.
3. **Verificar** con código independiente que la copia es idéntica byte por byte.
4. **Reescribir** las rutas absolutas en los proyectos movidos y en sus vecinos, recalcular los enlaces relativos de Markdown y HTML que cruzan la frontera de lo movido, y actualizar los archivos del escritorio y la configuración de la aplicación, con respaldo previo.
5. **Barrer** los restos. Si queda una sola referencia a la ruta antigua sin resolver, la mudanza queda `INCOMPLETA` y se bloquea el borrado del original.

Después de una mudanza, el instalador permite revisar y reparar las rutas que hayan quedado. Cada mudanza deja un registro en el equipo, fuera del repositorio.

Reordenar archivos dentro de un proyecto sigue otro camino, porque se repite cada vez que la documentación crece. Cada movimiento se anota en una tabla versionada en el proyecto, que nunca se reescribe y cuyo estado sale del disco, así que aplicarla dos veces no hace nada. La herramienta corrige los enlaces y las citas por ruta en todos los archivos, también en los registros históricos, donde cambia solo el destino del enlace. Antes de escribir calcula cómo quedará cada referencia y se niega si alguna que funcionaba dejaría de hacerlo.

### 5.6. Banco de pruebas

Para probar los comandos sin tocar un proyecto real, el banco clona un proyecto en una carpeta temporal, reproduce sus cambios sin guardar y sus archivos borrados, quita el remoto de Git y las carpetas de credenciales, y lanza una sesión autónoma de IA. Al terminar, verifica por código la cobertura de lectura y reabre la misma sesión con las herramientas desactivadas para hacerle un cuestionario de control sobre lo que leyó. Una prueba sobre copias no equivale a un uso real, y el kit las distingue al informar.

### 5.7. Redacción para personas

Muchos proyectos terminan en documentos que lee una gerencia o un cliente. El kit separa el estilo denso que lee la IA de la prosa que lee una persona: un método de narrativa con criterios editoriales, un revisor automático (`revision_redaccion.py`) que marca repeticiones y oraciones sobrecargadas, una plantilla de informe ejecutivo con variantes (cierre, avance, decisión) y un generador de HTML y PDF con un navegador local. La revisión del PDF usa PyMuPDF y la preparación de capturas, Pillow.

### 5.8. Pruebas ligadas al código

Desde la 3.21.0 el núcleo trae una regla para los proyectos con código: declaran en `pruebas.json` qué pruebas protegen qué código, y mientras trabajan corren solo las que corresponden a lo que cambió. `pruebas_por_alcance.py`, una herramienta opcional sin dependencias, lee esa declaración y el diff de Git, elige los grupos afectados y los que dependen de ellos, y corre todo cuando no puede saber qué cambió: ante la duda no omite nada. Una guardia compara lo declarado con las importaciones del código Python para que el mapa no envejezca.

La regla común exige pruebas y análisis técnicos exclusivamente locales en todos los proyectos. La plantilla breve la conserva y los tres perfiles de comandos la recuerdan al invocarlos. Antes de una operación remota se revisan también los disparadores de pruebas; instrucciones instaladas y flujos efectivamente desactivados son controles distintos. Cada proyecto incorpora la regla y concilia su configuración en su propia sesión, sin exigir CI remoto para integrar evidencia local.

El mantenimiento del propio kit usa un mapa aparte (`alcance_del_flujo.py`) para seleccionar verificaciones locales según los cambios y el riesgo. Las pruebas remotas de GitHub están desactivadas; subir e integrar archivos no requiere ejecutarlas. La herramienta común ya se observó en un proyecto real con código, pero pasar a ella desde el mapa propio sigue pendiente de completar su validación.

### 5.9. Actualización de la estructura del kit

El actualizador prepara un puente fuera de las carpetas que una actualización puede reemplazar. Ese puente conserva el motor, sus auxiliares y los parámetros, y resuelve los pasos de actualización y reinstalación en la estructura que encuentre. La ventana anterior puede requerir reapertura; la presencia de un directorio antiguo vacío no demuestra que sus scripts sigan disponibles.

Al reinstalar, la reparación explícita revisa referencias existentes de esta copia en ganchos y lanzadores. Exige destinos reales, respalda antes de escribir y comunica los conflictos; no activa ganchos ni amplía permisos. Las instalaciones con destino de prueba omiten por completo el entorno personal.

El motor interno de migración pertenece al mantenimiento del kit: parte del inventario Git, persiste el plan y las huellas y usa una transacción externa para recuperar archivos e índice ante un fallo. Sus ensayos no autorizan mover un proyecto usuario. Preparación, migración del kit activo, integración de una versión MAYOR y publicación tienen decisiones separadas; la evidencia sobre copias no certifica una actualización en vivo.

## 6. Qué garantiza y qué no

Este es el contrato real del kit. Conviene leerlo antes de depender de él.

| Garantiza | No garantiza |
|---|---|
| Que las lecturas exigidas se contrastan con un registro compatible de Claude Code o Codex y la sesión identificada; sin él, se declaran manualmente según 5.2 | Que la IA **entienda** bien lo que leyó: eso se comprueba con preguntas de control, no con el código |
| Que cerrar no pierde un pendiente anotado ni duplica registros | Que el contenido del nuevo estado vigente sea acertado: lo redacta la IA y lo revisa la persona |
| Que una mudanza no borra el original si queda una referencia a la ruta antigua | Que no queden referencias en binarios o en formatos que el barrido no lee; esas se avisan y se corrigen a mano |
| Que un proyecto pausado no se edita en Claude Code mientras esté el candado | Lo mismo en otras aplicaciones, que no tienen ese mecanismo |
| Que nada de lo decidido se resume ni se recorta | Que los modelos pequeños sigan el procedimiento completo: los comandos de entrada piden el nivel más capaz |

## 7. Cómo evoluciona: gobernanza por fallos observados

La regla de evolución del repositorio es estricta: **no se agrega una regla sin un fallo observado que la justifique.** Cada defensa de este documento nació de algo que falló en trabajo real o en una prueba controlada. Estos son los tipos de fallo que dejaron una pieza permanente:

| Fallo observado | Por qué no bastaba el enfoque anterior | Defensa que quedó |
|---|---|---|
| Un modelo de nivel intermedio recibió un proyecto y dejó archivos sin abrir, y afirmó una contradicción inexistente | Seguía los pasos, pero sin capacidad para el cruce de fuentes | Nivel de modelo recomendado por tarea: el más capaz para iniciar, recibir, adoptar y revisar |
| Un borrado en un sitio web comprometido arrastró contenido ajeno al usuario borrado | Se pidió confirmación, pero no se mostró qué más se perdería | Vista previa obligatoria por tipo de contenido y secuencias seguras de respaldo y actualización |
| Se abrió la carpeta que agrupa varios proyectos y la IA propuso inicializar uno solo que los absorbiera | Nada comprobaba qué carpeta era | Comprobación automática al inicio del reconocimiento |
| Una retoma leyó solo el resumen de la herramienta y propuso sin abrir el roadmap | La instrucción de leer no se podía verificar | Manifiesto de lecturas y verificador de cobertura |
| Una mudanza real dejó enlaces relativos rotos en un proyecto vecino, y la copia se bloqueaba si el origen estaba abierto | Se reescribían rutas absolutas pero no relativas; el control de uso mezclaba copiar y borrar | Recálculo de enlaces relativos, barrido de restos que frena el borrado, y controles de uso separados |
| Una retoma ejecutó por su cuenta un verificador del proyecto durante una lectura | El texto decía «solo lectura» pero nada lo hacía cumplir | Regla explícita de proponer y no ejecutar, comprobada en pruebas posteriores |

Una segunda IA que audite el repositorio no se acepta a ciegas: cada hallazgo se contrasta con el código y con la documentación oficial vigente de la herramienta, se adoptan los defectos confirmados y se descarta con números lo demás.

**Cómo se versiona.** Cambiar una obligación del núcleo requiere una versión MENOR; cambiar instaladores, comandos o herramientas distribuidos requiere un PARCHE. Las correcciones editoriales y los registros no cambian por sí solos la versión. Los cambios se acumulan en «Sin publicar» hasta una publicación autorizada; las reglas completas están en [CONTRIBUTING](../.github/CONTRIBUTING.md). Este documento describe el diseño, así que su contenido se edita cuando cambia el diseño, no con cada herramienta. Su cabecera lleva «Versión del kit X»: el comprobador de coherencia la cruza con el CHANGELOG y la herramienta que publica versiones la actualiza sola. Esa actualización es mecánica y no prueba que el contenido siga vigente: releerlo al publicar una versión que toca el núcleo es parte de cerrarla.

## 8. Alcance y límites

**Dominio.** El kit no es un marco solo para programadores. Gobierna de la misma manera todo proyecto cuya información deba sobrevivir y crecer con rigor: investigación y documentación con separación entre hecho verificado, declaración del responsable e inferencia; evaluación de productos y compras con alternativas comparadas sobre una base equivalente; sitios y procesos; instalación, mantenimiento y respuesta a incidentes, con diagnóstico previo, puntos recuperables y credenciales fuera del repositorio y del chat.

**Límites actuales.** Esta sección reúne el alcance observado y los límites; la portada enlaza aquí:

- **Asimetría entre aplicaciones.** Los comandos se instalan en las tres aplicaciones. La medición de horas lee registros de Claude Code. La cobertura admite Claude Code y el adaptador Codex incorporado en 3.27.2, observado en VS Code; OpenCode conserva declaración manual. Codex tiene lector de consumo por hilo identificado, avisos de cuota compartida y ganchos opcionales de modelo y contexto entre mensajes. Configurarlos y ejecutarlos directamente no acredita que un cliente los dispare; requieren aprobación y observación en ese cliente. La traducción de modelos de Codex sigue siendo provisional.
- **Uso real frente a pruebas.** Recibir, adoptar, revisar, retomar, redactar y cerrar tienen rodaje real, casi todo en Claude Code. Otros flujos se validaron en sesiones autónomas sobre copias y esperan su primer recorrido en un encargo real.
- **Adopción gradual.** Una versión nueva del kit nunca se impone a un proyecto en marcha: la adopta la persona cuando decide, con `kit-adoptar`. Los proyectos pueden seguir en versiones anteriores.
- **Plataforma.** El instalador y el núcleo recuperable son de Windows. Las herramientas Python declaran sus dependencias y límites en la guía de cada recurso.

| Capacidad | Claude Code | Codex | OpenCode |
|---|---|---|---|
| Comandos del kit | Perfil instalado y usos reales | Perfil propio; usos y ensayos acotados por cliente | Perfil propio y usos informados con @ |
| Lectura obligatoria | Siempre exigida | Siempre exigida | Siempre exigida |
| Contraste automático del registro de lecturas | Lector compatible con identidad y cobertura | Adaptador desde 3.27.2; observado en VS Code, terminal/escritorio pendientes | Declaración manual |
| Consumo y longitud | Lectores y aviso opcional descritos en su adaptador | Consumo por hilo identificado y cuota compartida; ganchos entre mensajes, observación específica del umbral pendiente | Sin medición acreditada por el kit |
| Pausa | Acta y candado de escritura opcional | Acta y alcance documental | Acta y alcance documental |

La matriz describe capacidades y evidencia acotadas. La instalación de un perfil no certifica la conducta de todos sus comandos; una prueba sobre copia tampoco sustituye el uso real ni la aceptación de otra persona.

- **Uso real.** Recibir, adoptar, revisar, retomar, redactar, informar, reorganizar, iniciar y cerrar se observaron en proyectos reales, principalmente con Claude Code. `kit-redactar` se usó en este README y en el manual; el instalador, en dos equipos. En OpenCode se observó la adopción y se informó uso satisfactorio de comandos con `@`; también se inspeccionaron recepción, adopción, reactivación y revisión reales en 2.4.4, con fallos y correcciones durante el uso. Las instrucciones reforzadas de reactivación y revisión y el flujo continuo corregido de apertura y cierre conservan observación pendiente. En Codex se realizó una prueba guiada de instalación, entrada y cierre, y una adopción real en VS Code: esta última dejó incompleto el contraste de un criterio heredado. El comando se reforzó después y Felipe confirmó que el contraste corregido se hace bien. Una recepción completa conserva su observación pendiente.
- **Pruebas sobre copias.** En Claude Code se ensayaron retoma, cierre, adopción, inicio, pausa y reactivación sin intervención humana. Se comprobaron las lecturas por código y la comprensión mediante preguntas de control. En Codex en terminal se ensayaron permisos acotados, continuidad hasta guardar y cerrar el trabajo, respeto de la pausa y selección de pruebas sin repetirlas después de cambios de texto. Esos ensayos no acreditan el mismo comportamiento en VS Code, escritorio u otros modelos.
- **Lectura obligatoria y su comprobación.** Todas las aplicaciones deben leer los documentos exigidos. El programa que contrasta esas lecturas con el registro de la conversación admite Claude Code y, desde 3.27.2, Codex con identidad y lecturas verificables. En Codex se observó en VS Code; la validación real de terminal y escritorio sigue pendiente. OpenCode conserva la declaración manual, al igual que una sesión sin registro compatible. El [adaptador de Codex](../Recursos/Adaptadores/Codex/README.md#cobertura-de-lecturas) explica las formas admitidas y sus límites. Leer Markdown y comprobar automáticamente el registro son capacidades distintas. La comprobación por código tampoco demuestra comprensión.
- **Consumo y avisos.** Codex consulta los contadores de la conversación identificada y la cuota compartida de la cuenta; esta cuota no mide el gasto de una tarea. Admite retoma sin consultar actualizaciones cuando se prohíbe la red y conserva contadores válidos si falla el guardado de avisos. Su gancho de consumo se observó en un cliente, sin identificarlo; faltan la comparación controlada y la observación específica del umbral de longitud. La traducción de niveles a modelos sigue siendo provisional.
- **Estructura y actualización, desde 4.0.0.** Las cuatro capas están en Inicio/, Metodos/, Modulos/ y Recursos/. El actualizador incluye puente externo y reparación acotada de referencias con respaldo. La migración se ensayó en copias y se aplicó al kit con verificación local; conserva respaldos y recuperación. Una actualización interactiva desde una entrega anterior requiere su observación propia. Las copias sin puente, incluida 3.27.2, pueden necesitar reabrir Instalador del kit.cmd después de descargar los cambios.
- **Qué falta observar.** Pausa y reactivación en proyectos reales, traspaso mediante copia entre carpetas o hacia otra aplicación y los recorridos de otros clientes aún no comprobados. La herramienta de pruebas por alcance se usó en un proyecto real con código; falta completar allí su validación. El flujo de base y bandeja necesita observación al iniciar o adoptar un proyecto real. Revisar documentos, enlaces o sintaxis no sustituye esas pruebas ni una lectura de corrido por otra persona.

**Respaldo de pruebas.** Las pruebas se ejecutan localmente según el riesgo del cambio y la evidencia válida de las tandas anteriores; las que afectan comportamiento de PowerShell se comprueban en Windows PowerShell 5.1 y PowerShell 7. El flujo remoto de GitHub Actions permanece desactivado. Publicar o etiquetar no exige repetir pruebas ya válidas ni activa comprobaciones remotas.

## 9. Por qué este diseño y no otro

Las alternativas habituales resuelven una parte y pierden otra:

- **Bases vectoriales de memoria** trocean los documentos y pierden la visión de conjunto; el kit prefiere un estado corto que se lee entero y una historia que no se trocea.
- **Resúmenes automáticos de la conversación** deforman las decisiones pasadas; el kit solo agrega y nunca resume lo ya decidido.
- **Especificaciones pensadas para generar código** gobiernan la primera pasada y dejan de gobernar después; el cierre obligatorio del kit busca que el estado siga al trabajo, aunque esto no se ha probado con otras personas.
- **Más instrucciones en el prompt** no escalan: el núcleo creció hasta exigir leer cientos de kilobytes de reglas, con un mismo bloque repetido en varios archivos, hasta que se separó lo que el código puede hacer de lo que solo la IA puede.

Lo que el kit consolidó es un camino propio: **fidelidad documental, desconfianza verificada por código e independencia del proveedor.** Como la inteligencia del proyecto está en archivos abiertos bajo Git, la conversación es desechable y la aplicación de IA, intercambiable, sin que el proyecto pierda memoria ni rigor.
