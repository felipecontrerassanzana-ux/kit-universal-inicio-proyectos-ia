# Continuidad del paquete posterior a 3.27.1

Estado: aplicado; entrega 4.0.0 autorizada en DK-103 / MK-331, tras preparación MK-327, ensayo MK-328, propuesta MK-329 y aplicación MK-330. Origen: RK-88, RK-192 y RK-193. La publicación y etiqueta se comprueban en Git; las observaciones humanas y por cliente conservan sus registros. Los cortes inferiores son antecedentes fechados.

Actualización 2026-11-29, DK-097 / MK-320: Etapa 1 implementada, con evidencia sintética de cobertura completa y rechazo de casos inseguros; observación real acotada en VS Code. Se verifican lecturas explícitas con resultados completos y se rechazan los envoltorios ambiguos o recortados. Cuatro puntos de higiene y los puntos de entrada de otras dos pruebas corregidos. Comandos Codex reinstalados. Terminal y escritorio conservan validación real pendiente; OpenCode manual. Cambio PARCHE en Sin publicar; sin puente, Etapa 2, publicación ni etiqueta. La descripción anterior del mandato conserva el alcance del cierre MK-319; DK-097 autoriza esta implementación posterior.

## Corte vigente — 2026-11-30, MK-331

DK-103 autoriza publicación MAYOR 4.0.0 y su etiqueta. Cabeceras, adopción y límites conciliados con unidad.py; publicación/etiqueta se verifican por separado en Git. RK-193 se cierra por implementación y entrega; lectura externa y actualización interactiva conservan los pendientes ya registrados. No se repiten suites válidas por publicar.

C-85 diagnostica el gancho: hilo real de VS Code, contexto observado >265k y ejecución directa correcta en 0,12 s. Rutas reparadas, pero solo consta trusted_hash de SessionStart, no de UserPromptSubmit. Falta de aprobación como causa probable; no se acredita ejecución automática de consumo. La revisión del cliente corresponde al responsable y no se escribe por archivo. La salida del evento entra como contexto para la IA, sin garantizar una ventana visible. Conviene terminar la entrega y continuar en conversación nueva tras el cierre solicitado.

Conservar respaldos de MK-330; proyectos usuarios adoptan en su propia sesión, sin renombrar por rutina. Sigue RK-187: aprobación/observación del gancho y comparación controlada; RK-194, apertura/cierre corregidos en OpenCode; lectura humana externa y actualización en vivo. El agotamiento de la revisión automática interrumpió una orden antes de ejecutarse; la reanudación verifica el estado parcial y reintenta por la misma vía.

## Corte vigente — 2026-11-30, MK-330

DK-102 recoge la autorización expresa de aplicar la estructura ensayada y los textos 2D, e integrar el cambio MAYOR, manteniendo publicación/etiqueta aparte. Motor y mapa aplicados al kit activo: inventario de 336 archivos Git, 250 renombres puros separados del contenido y 271 entradas de plan, sin restos ni avisos. C-84 registra operación y límites. 4.0.0 se propone por las rutas incompatibles; no se asigna número ni se llama a publicar/etiquetar. La propuesta de PARCHE 3.27.3 queda absorbida por este alcance; 3.27.2 sigue siendo la última entrega distribuida sin puente.

Preservación real: 723 ignorados afectados (3.525.883 bytes) copiados a respaldo persistente fuera del árbol, verificación independiente PowerShell de todos los SHA-256 y comprobación concurrente antes de retirar cada origen. Se restauraron los 612 logs en las rutas traducidas con sus huellas y exclusión Git comprobadas; 111 cachés se conservan en respaldo. Se retiraron solo carpetas antiguas vacías. Plan, transacción, manifiesto, originales y evidencia están en `~/.kit-universal/respaldos/estructura-2026-11-30-bbb8672faf154dc4a7a2952b0b47ca5c/`; no se borra ese respaldo. Reparación personal: settings.json, hooks.json y dos lanzadores existentes, con sus respaldos propios, sin ampliar activación/permisos ni tocar proyectos usuarios. Los 36 comandos se reinstalaron en sus tres perfiles y sus versiones se contrastaron; dos pasadas siguientes de reparación no propusieron cambios.

Edición aplicada: portada breve con nota de cambios Sin publicar, doce comandos y cuatro capas; diagramas operativos en manual e inventario/QA en arquitectura; cobertura y ganchos conciliados, 5.9 añadido y plantilla breve neutral. CONTRIBUTING concilia los nuevos destinos sin alterar el versionado. Captura antigua omitida de portada; guía vigente textual sin esa imagen, SVG sin cambios. DK-021 conserva nombres naturales y excepciones técnicas: no regla universal contra guiones bajos. La lectura humana externa sigue pendiente.

Verificación del árbol real: 157 archivos de código/configuración idénticos a los hashes del plan ensayado y 14 scripts recuperables con bytes originales; no nuevas huellas. Comparación independiente de cinco históricos ajustados sin cambios fuera de destinos ni en código en línea. Análisis global y comprobación documental correctos; selección complementaria de guardia de dependencias, raíz y Guías correcta: 5/5 grupos en 23,9 s, Guías 9/9 en PS 5.1/7. Se conserva la corrida transversal MK-328 y la revisión editorial de MK-329; no se repiten suites válidas solo por integrar. La comprobación final de registros y contenido figura en MK-330.

Siguiente: decidir publicación de la MAYOR propuesta 4.0.0 y etiqueta de distribución por separado, conciliar cabeceras con unidad.py solo si se autoriza, retirar la nota de cambios Sin publicar de la portada y describir en Para adoptarla la reapertura para cualquier copia anterior sin puente, incluida 3.27.2. Los proyectos usuarios adoptan en su propia sesión, sin renombrar por rutina. Observar actualización en vivo y lectura externa; no presentarlas como comprobadas por análisis o pruebas de copia. Sin Actions. La autorización actual incluye la integración; no ejecuta el cierre de sesión.

## Corte vigente — 2026-11-30, MK-329

El responsable pide continuar antes de cerrar la sesión. Bajo DK-015/058/099 se prepara la [propuesta editorial 2D](PROPUESTA_EDITORIAL_ETAPA_2D.md), con README completo y cambios concretos del manual, arquitectura y plantilla breve; no se aplica a los documentos distribuidos. El modelo intermedio conserva la elección previa para estas tandas. La aplicación activa, integración MAYOR y publicación/etiqueta siguen esperando su decisión.

Verificación documental: copia completa temporal sin remoto con las rutas candidatas y los textos propuestos; 0 problemas en 150 documentos, comandos/versiones/enlaces/anclas/picture correctos. Guías 9/9 en PS 5.1 y 7, también después de agregar 5.9; seis pares de SVG enlazados, sin etiquetas antiguas que obliguen a regenerar. Portada de 28.981 a 7.345 caracteres; detalle trasladado, no eliminado. Una repetición entre los tres documentos antes y después: frase de continuidad compartida en alt de dos diagramas, conservada. Revisión editorial y automática efectuadas; lectura humana externa pendiente. Captura inspeccionada: indica 3.6.0 y omite filas actuales de requisitos, por lo que se propone omitirla de la nueva portada y renovar la guía. Ningún original del aporte cambiado; hash de 04 coincide. Sin código modificado ni nuevas suites transversales.

Nuevo corte de ignorados, solo nombres/metadatos: 851 rutas totales (varía con las ejecuciones); 723 bajo las carpetas que movería el mapa, de ellas 111 cachés Python (2.718.663 bytes) y 612 logs (807.220 bytes). No se encontró otra categoría afectada; el único archivo sin seguimiento actual es el nuevo borrador y no cambia de ruta. No se leyeron los textos de los logs ni se borró o movió ningún original.

Tratamiento propuesto antes de una aplicación activa, sujeto a su autorización: repetir inventario, crear fuera del árbol un respaldo de todos los ignorados afectados con manifiesto de rutas/tamaños/SHA-256 y verificarlo de forma independiente. Retirar del origen únicamente los respaldados y verificados, de modo que el plan limpio siga bloqueando cualquier resto nuevo. Aplicar el plan autorizado y restaurar los logs en sus destinos traducidos, sin sobrescribir archivos versionados y comprobando sus huellas. Conservar los cachés en el respaldo para permitir regenerarlos en las nuevas rutas, sin descartarlos silenciosamente. El respaldo permanece hasta comprobar la migración y decidir su retiro. No desactivar la guardia del motor ni interpretar esta propuesta como permiso para limpiar carpetas.

El parche previo del puente sigue Sin publicar; decidir su entrega y la migración activa con sus condiciones antes de distribuir una MAYOR. La propuesta 2D mantiene DK-021: no aprueba una regla universal contra guiones bajos. El siguiente paso es revisar y autorizar el conjunto concreto preparado, no repetir el ensayo ni cerrar por rutina. La copia de previsualización se elimina al terminar; los bloques y resultados quedan en el borrador y MK-329.

## Corte vigente — 2026-11-30, MK-328

DK-101 autoriza el ensayo 2C en copia completa. C-83 registra dos clones temporales sin remoto: 334 archivos Git, 250 renombres y 271 entradas de plan. El mapa definitivo aplica con cero restos y cero segmentos pendientes; renombres puros y contenido quedan separados en dos commits locales de ensayo. Los originales y el árbol activo conservan su estructura.

El ensayo descubrió rutas partidas, claves antiguas que necesita el puente, barra incorrecta al mover un archivo suelto a subcarpeta y falsos positivos por nombres cortos. Motor y mapa ahora permiten literales de compatibilidad con motivo y ajustes por archivo con conteo exacto; se vigilan también prefijos. El selector distingue rutas Python partidas y homónimos y omite comentarios de bloque PowerShell. Las expectativas de orden se calculan ordenadas y dos fixtures crean el padre del iniciador. Nada del código adjunto se importó.

Evidencia: corrida transversal local de 41 grupos en 949,8 s, 39 aprobados inicialmente; siete expectativas/guardia y dos fixtures fallaron. Complemento de 69 pruebas del selector y los dos casos de sesión aprobado en la copia; los otros 39 grupos no se repiten. En el árbol actual pasan esos mismos casos más los once del motor. Análisis global de la copia sin problemas, incluido PowerShell 5.1/7; núcleo Windows conserva sus bytes. Revisión independiente de cinco históricos ajustados sin diferencias fuera de destinos de enlaces ni código en línea. No se encontró manifiesto de cortes congelados entre los archivos Git; eso no autoriza transformar datos ajenos al inventario. README revisado; alcance público sigue siendo 3.27.2 y carpetas actuales.

Ignorados: 849 rutas del árbol activo, 129 pyc; solo inventariados. Copiar un pyc a la copia bloqueó la aplicación, sin alterarlo; se retiró únicamente ese archivo de prueba. No se decide borrar ni mover los originales. Antes de una migración activa se debe repetir el inventario y resolver cada resto afectado, regenerar el plan y obtener autorización. Recuperación por fallo/terminación conserva la evidencia de MK-327 y once pruebas vigentes del motor; no se provocó una caída de actualización real.

Siguiente decisión: aplicar la estructura candidata al kit activo e integrar la MAYOR son reservados a Felipe. También quedan separados 2D, publicación/etiqueta, instalación personal con rutas futuras y observación de actualización en vivo desde una versión distribuida. Pruebas de instalación/reparación usan destinos temporales; no acreditan conducta humana en clientes. Las copias se eliminan al cerrar el ensayo; el detalle reproducible y resultados quedan en MK-328 y C-83.

## Corte vigente — 2026-11-30, MK-327

DK-100 aprueba 2A y 2B; implementadas sin mover el kit activo y sin modificar configuraciones personales reales. Motor reimplementado con plan Git persistido, huellas, guardia AST, bloqueo de restos/segmentos pendientes y recuperación con transacción externa. Puente de actualización externo con copia del motor y auxiliares, parámetros de los pasos 13/04/05, directorio estable y bloqueo de la ventana anterior al requerir reapertura. Reparación explícita de referencias con respaldo, destino existente, aislamiento e idempotencia; se omite por completo sobre la estructura anterior.

Pruebas locales: nueve casos del motor, incluida terminación abrupta y corte durante reemplazo atómico; instalación y reparación sintéticas; guardia de raíz futura y de dependencias; mantenimiento 20/20, pasos 24/24 y ventana 8/8 en PowerShell 7 y 5.1. Puente con motor real copiado y pasos sintéticos correcto en ambos; SoloCargar comprueba los controles bloqueados en ambos. Análisis estático y comprobación documental antes de integrar, con resultado final en MK-327. No se acredita ejecución sobre la copia completa del kit ni aceptación visual/humana de una actualización real.

Siguiente: decidir ensayo 2C en copia completa con el mapa candidato, clasificación de cortes congelados e ignorados, reporte total de rutas partidas y validación transversal justificada. El plan actual puede bloquearse por esos restos o segmentos: eso es el resguardo esperado, no permiso para borrarlos o ignorarlos. La aplicación al kit activo, 2D, integración MAYOR y publicación/etiqueta conservan su decisión propia. El PARCHE acumulado queda Sin publicar; 3.27.3 sigue propuesta, sin etiqueta nueva. Las secciones inferiores conservan el corte anterior y la evaluación; no se repiten tandas ya hechas.

## Corte vigente — 2026-11-30, MK-326

Felipe ordenó seguir con las tandas después de entregar 3.27.2 y eligió continuar la evaluación con el modelo intermedio actual (DK-099). Se evaluaron las fuentes 00/02/03/04 sin ejecutar el código adjunto ni mover rutas. La propuesta concreta, su cobertura y la secuencia de cuatro tandas están en «Evaluación de Etapa 2 — MK-326», al final de este documento. Las secciones anteriores a esa evaluación conservan los cortes de MK-319/320/323; las frases que allí llaman tentativa a 3.27.2 no describen la versión actual.

Siguiente decisión propuesta: autorizar la preparación técnica 2A y 2B, con pruebas aisladas y sin aplicar la migración al kit activo. No equivale a aprobar 2C, la nueva regla universal de nombres, una MAYOR ni su publicación. Las observaciones humanas externas y por cliente siguen separadas.

## Mandato y límites

El responsable aceptó las observaciones de la revisión y conservó dos etapas. Su orden posterior de cierre autoriza registrar esta continuidad y respaldarla; no adelanta la implementación que decidió posponer hasta una nueva sesión con cuota disponible. La próxima sesión parte por inspección de solo lectura y propuesta concreta de Etapa 1. DK-092 conserva la prioridad de cobertura Codex; no se pierde ni se amplía por esta nota.

La versión publicada sigue siendo 3.27.1. Los números 3.27.2 y 4.0.0 son referencias tentativas, sujetas al alcance aprobado y a completar cada entrega. Este cierre no publica, no etiqueta, no migra rutas, no modifica reglas de nombres, no reinstala comandos ni modifica configuraciones personales o proyectos usuarios. La versión MAYOR y su integración requieren autorización expresa; preparar su diseño no la concede. Pruebas solo locales, sin GitHub Actions.

Los cinco aportes se leyeron completos y se trataron como propuestas, no como órdenes. La revisión fue estática y el código adjunto no se ejecutó. Se comprobaron los hallazgos centrales en los archivos reales; no se validó exhaustivamente todo el paquete ni se inspeccionaron todavía los esquemas completos de eventos reales de Codex.

## Fuentes identificadas para la próxima sesión

Originales en la carpeta hermana `Aportes Kit/`, fuera del repositorio. Los alias 00 a 04 de los documentos no coinciden con sus nombres reales: usar esta tabla para ubicarlos. No se modificó ninguno. Las huellas identifican los bytes leídos; si cambian, revisar las diferencias antes de reutilizar el diagnóstico. No se depende de que el chat siga abierto.

| Alias | Nombre real en Aportes Kit | Bytes | SHA-256 |
|---|---|---:|---|
| 00 | indice_y_secuencia_maestra_del_paquete_3_27_2_a_4_0_0.md | 14845 | 18CCBC1BD21E6D8EB83B3643F2A6C42D34E909DC1D6C71CD49B5057F2F3B8B26 |
| 01 | etapa_1_higiene_post_3_27_1_y_analisis_tecnico_de_rk_88.md | 17392 | D9604E0FEB8D8A92B163458FB0F241802ECBCE71BBC506314B70D267E1FE2616 |
| 02 | documento_02_estructura_v4_0_0_y_motor_generico_de_migracion.md | 63919 | AA6CFEEF84D06943D579763AC79D24AE50A7C536C13552D3BA4531E0FF7CFBDE |
| 03 | documento_03_puente_de_actualizacion_y_adopcion_v4_0_0.md | 29279 | 93D5CAE9228539ECBEDF3348417ABC84517A295DB51922503544D6DDE33517B6 |
| 04 | documento_04_redisenio_editorial_de_readme_manual_y_arquitectura_v4_0_0.md | 21116 | 3994E881E56667FAE377FE5D32F6EEB31F42EE337A77BF85DA941EE1D7BB4812 |

El documento 01 permanece intacto. Los ajustes de 00/02/03/04 quedan definidos abajo para una ronda posterior; este cierre no edita esos originales. La autoría del código de referencia no fue verificada: no importarlo como código del kit sin resolver su procedencia; el diagnóstico y los requisitos sí quedan registrados como aportes y acuerdo humano.

## Etapa 1: próxima sesión, primera prioridad

Agente de mantenimiento; inicio en nivel intermedio, con inspección acotada y propuesta antes de escribir implementación. Destinos: RK-88 para cobertura y RK-192 para higiene. No repetir tandas anteriores ya aplicadas.

### Higiene confirmada en 3.27.1

1. En `Mantenimiento/Herramientas/comprobar_kit.py`, falta `Mantenimiento/Casos_de_traspaso/` en SIN_REPETICIONES y el registro de casos en INDICES. No añadirlo a ciegas: comprobar el formato del tramo activo y del índice, porque comprobar_indices exige la línea literal de cada encabezado. Probar el comportamiento afectado.
2. En `Mantenimiento/Banco_de_pruebas/pruebas/test_lanzar_prueba.py`, IdentidadDelBanco está después de unittest.main(): descubrimiento y ejecución directa no recogen las mismas clases. Moverla antes del punto de entrada y verificar ambas modalidades pertinentes.
3. La fila 1 de Secuencia vigente de los aportes en ROADMAP_KIT.md aún dice que MK-314 está sin publicar; ya forma parte de 3.27.1. Conciliar al implementar la higiene; conservar la historia.
4. En MEMORIA_HISTORIA_KIT.md faltan líneas en blanco antes de los encabezados de 2026-11-28 y 2026-10-17. Ajustar solo la separación, sin reescribir entradas históricas.

Estos cuatro puntos se registran como pendientes; no se corrigen en este cierre para no confundir registro con ejecución de Etapa 1.

### Cobertura Codex: inspección y propuesta

1. Identificar por CODEX_THREAD_ID/CODEX_SESSION_ID la sesión actual; no elegir registros por fecha ni reutilizar los de Claude. Inspeccionar metadatos y estructura de llamadas/resultados de registros reales identificados, distinguiendo VS Code de CLI. No copiar conversaciones al repositorio; fixtures sintéticos.
2. Comprobar tipos de eventos, argumentos, relación llamada/resultado, código de salida, resultados pendientes y truncamiento. Incluir las llamadas anidadas de esta aplicación mediante functions.exec y los recortes de salida agregada; una llamada al comando no prueba que todo su resultado llegó al contexto.
3. Separar validación de identidad/proyecto de token_count. Una sesión puede haber leído antes de emitir uso compatible. Rechazar carpeta distinta, registros ajenos, forks/subagentes y formatos no reconocidos; SIN_REGISTRO con motivo explícito ante imposibilidad de atribución.
4. Conservar la capa común de requisitos y rangos de lecturas.json y aislar el adaptador de eventos Codex. No acreditar importaciones de CLAUDE.md en Codex. AGENTS automático solo cuenta con evidencia fiable de carga y sus límites; en su defecto, lectura explícita.
5. Cerrar el falso positivo confirmado: segmentos() separa tuberías y lecturas() acredita Get-Content como entero sin interpretar el recorte posterior. Get-Content con TotalCount/First/Head/Tail y Select-Object Skip/First, equivalentes POSIX, salidas truncadas, llamadas fallidas o sin resultado nunca deben producir COMPLETA injustificado. Unir rangos realmente entregados, sin huecos; búsqueda y listado no equivalen a lectura.
6. Admitir solo sintaxis determinista comprobable; no construir un intérprete general de PowerShell o shell. Variables, bucles, alias y Python directo requieren evidencia y un límite explícito; casos no soportados se declaran para lectura verificable alternativa.
7. Actualizar el perfil generado por instalar.py y los documentos afectados solo al existir soporte validado; conservar Claude y el banco aislados y OpenCode manual. Reinstalar los comandos si se modifican sus fuentes y separar instalación de observación conductual real.
8. Presentar archivos concretos a tocar, diseño, riesgos y pruebas seleccionadas. Cobertura completa, omitida, parcial, truncada, fallida, sesión ajena y aislamiento Claude/OpenCode deben tener evidencia. Verificar dependencias declaradas, guarda de iniciar en raíz del kit y observación real por cliente sin generalizar CLI a VS Code.

La prueba de cobertura acredita documentos entregados y rangos; no comprensión ni cumplimiento integral. Comunicar alcance antes de verificar, usar selector como ayuda y no repetir suites válidas. Evaluar antes de una publicación eventual si conviene preparar el puente mínimo del documento 03; aún no se eligió incorporarlo a Etapa 1 ni se autorizó publicar.

## Etapa 2: evaluar después, sin implementación aprobada

Destino RK-193; agente prepara evaluación y responsable decide alcance. El diseño de estructura y la revisión editorial integral corresponden al nivel más capaz; no cambiar de modelo automáticamente. Antes de convertirlo en plan, contrastar documentos revisados y código vigente posterior a Etapa 1.

### Decisiones separadas y fuentes 00/03

- Evaluar por sí misma la estructura corta del kit: Inicio, Metodos, Modulos y Recursos, con su mapa de subcarpetas y traslado del iniciador. Es una migración con compatibilidad externa, no un cambio meramente visual.
- Separar cualquier nueva regla universal de nombres. Prohibir guiones bajos en proyectos usuarios y revisar DK-021 son decisiones metodológicas diferentes, todavía no aprobadas; contemplar paquetes Python, convenciones de frameworks y otras excepciones técnicas. Los casos de fallos por espacios/tildes no demuestran un fallo causado por guiones bajos.
- Adoptar una versión futura no debe renombrar automáticamente carpetas de proyectos usuarios. Contrastar allí criterios propios y nuevos; cualquier reorden se decide en la sesión de ese proyecto.

### Motor, fuente 02

- Partir del inventario de archivos seguidos por Git con git ls-files -z, sin reescribir archivos locales ignorados o ajenos. Eliminar el recorrido indiscriminado de os.walk como autoridad del conjunto editable.
- Antes de git mv, inventariar restos ignorados dentro de las carpetas, incluido __pycache__. Verificarlos y definir tratamiento; no borrar otros restos por asumir que son regenerables. Limpiar solo con alcance de borrado identificado y autorizado.
- La simulación debe generar inventario SHA-256; aplicar debe consumir ese plan y comprobar que los archivos afectados no cambiaron desde él. No recalcular un plan distinto en silencio.
- Implementar y probar recuperación automática ante fallo intermedio en movimientos y escrituras. Incluir pruebas de fallo inyectado; recuperar contenido, rutas e índice según el contrato que se acuerde, sin perder cambios previos ni tocar originales ajenos. El código de referencia actual no la implementa.
- Mantener historial sustantivo y reparar solo destinos de enlaces en históricos; preservar BOM y saltos de línea. Los dos commits favorecen detección de renombrados: retirar la garantía absoluta de conservar el 100 % del seguimiento Git.
- Mantener motor y pruebas con nombres sintéticos para no generar falsos positivos de referencias_entre_herramientas; no ocultar dependencias reales ni agregar excepciones para lograr verde.
- Revisar rutas completas y partidas, incluidos modulos_python.json en instalar.py y plan.ps1, residuos de nombres antiguos, src/srcset, iniciador, raíz del kit y diagramas. El mapa y la suite adjuntos son referencia pendiente de prueba, no herramienta aceptada.

### Actualización y entorno, fuente 03

- El plan actual guarda rutas de pasos antes de actualizar el árbol: comprobado. Evaluar puente fuera del árbol que resuelva archivos de la estructura vigente; definir compatibilidad y reapertura de la ventana antigua.
- Detectar estructura por archivos reales, tanto en 13-actualizar-kit.ps1 como en el puente. Una carpeta antigua puede sobrevivir con __pycache__; su mera existencia no identifica la estructura activa.
- Asegurar que el directorio actual del proceso no bloquee el movimiento o eliminación de carpetas durante la actualización en Windows; contrastar motor, hijos y ventana, no solo el comando Git.
- Toda reparación parcial o conflicto en comandos, hooks.json, settings.json o accesos debe quedar visible al usuario. No declarar éxito completo si hubo avisos sin resolver; distinguir repositorio actualizado de entorno reparado.
- Acotar reparaciones a esta copia del kit y destinos existentes; respaldo previo, escritura atómica, idempotencia y preservación de configuraciones ajenas. JSON dañado no se sobrescribe. Pruebas con destino temporal nunca tocan configuraciones ni escritorio reales.
- Contemplar equipos que pasen por el puente previo y los que salten directamente desde 3.27.1 o anterior. La contingencia de reapertura debe ser comprobada y comunicada; no está validada por la revisión estática.

### Documentos para personas, fuente 04

- README como portada breve; manual para operar y arquitectura para el detalle. Conservar visibles en README los límites que afectan a quien empieza, con enlace al detalle por cliente.
- Sustituir «sin servicios externos» por una explicación exacta: los archivos del proyecto se mantienen en local; el uso involucra asistentes de IA y GitHub para gestionar y actualizar el kit. No confundir almacenamiento local con ausencia de servicios externos.
- Actualizar rutas, cabeceras, comandos, iniciador y textos de los SVG desde el generador. Revisar capturas y decidir actualizar u omitir las vencidas; no presentar inspección textual como revisión visual.
- Conservar contratos automáticos de versión y comandos sin convertir ejemplos tentativos en hechos publicados. La lectura humana externa sigue separada de revisión IA.

## Criterio de continuidad al retomar

1. Leer memoria, roadmap y este plan al llegar al encargo; ubicar el documento 01 real mediante la tabla y comprobar su huella. No exigir adjuntar otra vez lo que sigue accesible.
2. Comenzar por la inspección de eventos de Etapa 1 y una propuesta acotada de higiene + RK-88. No ejecutar código de referencia adjunto ni migraciones por su mera presencia.
3. En una ronda posterior, evaluar ajustes de 00/02/03/04 y sus resguardos. No dar por editados esos originales ni aprobada la implementación de Etapa 2.
4. Conservar pendientes anteriores del roadmap: lectura editorial externa de 3.27.1 y observaciones en otros proyectos/clientes no se cierran por aceptar este diseño.

## Comprobación del registro de cierre

Este registro cambia solo documentación de mantenimiento. Riesgo: perder un acuerdo, ampliar permisos o romper enlaces/índices. Comprobar correspondencia entre decisión, memoria, roadmap y plan; huellas de fuentes intactas; enlaces, formato y diff. No ejecutar suites de código ni volver a probar las tandas publicadas. El resultado final de comprobación y respaldo se informa al cerrar; el estado de Git se consulta en Git, no se fija aquí.

## Propuesta de PARCHE 3.27.2 — MK-323

2026-11-29. Estado: preparada, pendiente de decisiones separadas de publicación y etiqueta por Felipe. Su orden «haz el 1» autoriza registrar la retoma real y preparar esta propuesta. La versión publicada permanece en 3.27.1; las entradas siguen en Sin publicar.

- **Alcance:** reunir MK-319 a MK-323: continuidad y límites de las dos etapas, cobertura Codex y rechazo de lecturas parciales de MK-320, higiene e índices de casos, puntos de entrada de pruebas, corrección del medidor aislado de MK-321, cierre MK-322 y observación real MK-323. Clasificación PARCHE por herramientas y comandos distribuidos; los registros no agregan obligaciones al núcleo.
- **Evidencia:** conservar las selecciones locales, regresiones, análisis y comprobaciones documentales de MK-320/321. C-81 añade COMPLETA real en conversación nueva de VS Code con las seis lecturas obligatorias, rangos completos y rechazo de dos salidas recortadas. La comprobación acredita entrega de texto, no comprensión ni cumplimiento integral; CLI/escritorio y OpenCode conservan sus límites.
- **Adopción propuesta:** los proyectos existentes no necesitan reorganizarse ni adoptar una obligación nueva. Una vez publicada y etiquetada, «Actualizar el kit» recibe la versión y reinstala los comandos seleccionados. La instalación personal previa de Codex no acredita distribución a otros equipos ni cambia proyectos usuarios.
- **Si Felipe autoriza publicar:** conciliar versión y cabeceras con unidad.py publicar, revisar referencias vigentes y README/manual/arquitectura, registrar la publicación, comprobar contenido afectado sin repetir suites válidas e integrar mediante revisión. Reinstalar los perfiles seleccionados y contrastar sus versiones.
- **Si además autoriza etiquetar:** tras integrar, comprobar main limpio e igual al remoto y usar unidad.py etiquetar --empujar; contrastar el destino remoto. La etiqueta fija la distribución y es distinta de preparar e integrar esta propuesta. Sin Actions.
- **Límites conservados:** lectura editorial humana externa de RK-191 y RK-46; comparación controlada y aviso de longitud de RK-187; observaciones de otros clientes/proyectos. No incluyen implementación de Etapa 2, motor, puente, migración, regla de nombres ni versión MAYOR. El posible puente mínimo se pospone a la evaluación de RK-193: este PARCHE no mueve rutas ni introduce la estructura futura que lo necesitaría.

Verificación de esta unidad: solo documentación, sin cambio ejecutable. Selector sin pruebas de código pertinentes antes de editar; comprobar enlaces, índices, formato, preservación del estado anterior en historia y correspondencia entre caso, roadmap, memoria y propuesta. README revisado: ya distingue Sin publicar, observación en VS Code y clientes pendientes; no necesita cambiar su versión ni su contenido en esta preparación. Resultado final de las comprobaciones y respaldo, en el registro de MK-323 y Git.

## Actualización 2026-11-30 — entrega 3.27.2 y OpenCode

DK-098 autoriza continuar la entrega y publicar si hace falta; publicación y etiqueta se ejecutan y verifican como pasos distintos. MK-324 incorpora la corrección del modo reducido a partir del relato C-82 de OpenCode. MK-325 formaliza 3.27.2, con MK-319 a MK-324, conserva la evidencia local de Etapa 1 y concilia referencias vigentes. Resultado de integración y etiqueta en Git; no se acredita distribución solo por preparar los archivos. Las descripciones anteriores de falta de autorización son el corte histórico de MK-323.

Siguiente: evaluar RK-193, con elección del alcance 00/02/03/04 por Felipe y nivel más capaz para el diseño, sin implementación ni MAYOR aprobadas. En paralelo se conserva RK-194, observar apertura/cierre en OpenCode con la instrucción corregida, junto a las observaciones por cliente de RK-88/184/185/186, lectura editorial externa RK-191/46 y comparación/longitud RK-187. No repetir tandas ni pruebas ya válidas.

## Evaluación de Etapa 2 — MK-326

2026-11-30. Origen RK-193, DK-096/099. Propuesta para revisión del responsable; sin implementación autorizada por este documento. El diseño se hace con el modelo intermedio por elección expresa de Felipe. Todo código futuro se reimplementa desde requisitos: la autoría del código adjunto no está verificada y no se importa.

### Cobertura, corte y resultados comprobados

- Fuentes 00 y 04 leídas enteras. Del 02 se leyeron diagnóstico, invariantes, mapa JSON completo, secuencia, planificación, movimientos y aplicación; se buscaron las funciones y pruebas. Del 03 se leyeron dependencias, diseño/puente PowerShell, compatibilidad, contrato de reparación, escenarios y adopción; su bloque Python no se auditó entero. No se presenta una auditoría exhaustiva del código de referencia ni una prueba del motor.
- SHA-256 de las cuatro fuentes 00/02/03/04 coincide con la tabla de este plan. Ningún original modificado. Las piezas del kit se contrastaron en el árbol de 3.27.2: plan, pasos 04/05/06/13, raíz y detección de comandos, arranque del motor, reparación de mudanza, comparador, adopción, plantilla breve y pasajes afectados de arquitectura.
- Lectura de git ls-files -z: 324 archivos seguidos; el JSON del aporte contiene 30 reglas. Traducción independiente por prefijo más largo: 244 archivos cambiarían de ruta; todos los orígenes tienen archivos seguidos y no aparecen destinos duplicados ignorando mayúsculas. Ningún componente de carpeta distribuible resultante contiene guion bajo ni caracteres fuera de ASCII. Es coherencia del mapa de rutas, no simulación funcional de movimientos/contenidos ni compatibilidad demostrada.
- Se encontraron archivos ignorados __pycache__ bajo las carpetas afectadas. No se borraron: antes de git mv se necesita inventariar y decidir su tratamiento, porque los directorios físicos no equivalen al inventario Git.
- La cobertura nueva de Codex hereda el traslado a Recursos/Herramientas/Sesion mediante la regla de su carpeta. Sus pruebas se conservan; esto no demuestra que importaciones y segmentos de rutas funcionen tras moverla.

### Diagnóstico y ajustes al paquete

1. **Motor:** el aporte 02 usa os.walk para construir el conjunto editable y aplicar_plan mueve y escribe secuencialmente sin rollback ni comprobación de huellas contra un plan persistido. El reporte JSON no sustituye ese contrato. Debe partir de Git, separar plan aprobado de aplicación, comprobar origen/contenido y recuperar un fallo intermedio. El motor común mover_archivos.py no cubre por sí solo este salto de código/configuración; su bucle por_ruta también sustituye citas documentales sin excluir históricos, y escribe UTF-8 sin conservar BOM. Se reutilizan criterios y casos; no se fuerza una dependencia de COMANDOS a MUDANZA.
2. **Puente previo:** 3.27.2 está entregada sin puente. No se vuelve a preparar ni se reetiqueta esa versión. Si se aprueba 2B, su entrega será un PARCHE posterior, tentativamente 3.27.3, con publicación y etiqueta decididas al terminar. La contingencia de salto directo incluye todas las copias sin puente, también 3.27.2; instalar un puente previo no garantiza que todos los equipos lo hayan recibido.
3. **Actualización en vivo:** plan.ps1 conserva rutas de los pasos 04/05 antes de ejecutar 13. instalador.ps1 arranca el motor sin WorkingDirectory explícito; el motor invoca pasos y conserva una ruta al registrador de propiedad dentro del árbol. Además de resolver 04/05, hay que verificar todos los procesos que sobreviven al cambio: directorio actual, archivos auxiliares y ventana. No se observó todavía un bloqueo real de actualización en Windows ni se asegura que 13 siempre termine bien. Definir directorio de trabajo estable fuera de las carpetas movidas y capturar el diagnóstico de cada fallo.
4. **Reparación externa:** mover_carpeta.py ofrece precedente de respaldo y comprobación de cambio concurrente, pero atiende una mudanza de raíz y también puede tocar proyectos vecinos; no debe invocarse entero para una reorganización interna. La reparación futura se acota a ganchos/lanzadores existentes de esta copia y a destinos reales, con parámetro de entorno de pruebas y activación explícita. El paso 06 deja intactos los archivos de ayuda existentes: regenerarlo no los repara. Contraste adicional: los .cmd actuales usan chcp 65001 y UTF-8 sin BOM; el aporte 03 pide ASCII. Preservar los bytes/codificación adecuados, incluidas rutas con tildes, en lugar de recodificar a ASCII.
5. **Historia y copias congeladas:** conservar prosa, bloques y código en línea; reparar solo destinos de enlaces que realmente navegan. Clasificar cortes congelados por sus manifiestos y dejarlos intactos, también sus enlaces. No tratar todo Borradores como vigente ni todo como historia sin distinguir el estado de cada documento. Dos commits ayudan a reconocer renombres, pero no garantizan al 100 % git log --follow.
6. **Nombres y edición:** recomendar la estructura corta del kit como alcance independiente. Mantener DK-021 para proyectos usuarios; el paquete no demuestra un fallo causado por guiones bajos que justifique prohibirlos universalmente. La adopción actual ya exige contraste y aceptación y no reorganiza por rutina. La futura adopción actualizará referencias al kit, sin renombrar carpetas del proyecto. README breve es adecuado, conservando límites operativos y contratos de versión/comandos. No usar «sin servicios externos»: el trabajo con asistentes y las actualizaciones de GitHub deben explicarse con precisión. Captura vencida: verificarla visualmente y actualizarla u omitirla, sin pedir por defecto una imagen al usuario si puede obtenerse localmente.

### Secuencia propuesta, archivos y aceptación

| Tanda | Resultado propuesto | Archivos o áreas afectadas | Criterio de aceptación y límite |
|---|---|---|---|
| 2A · Preparación del motor | Motor reimplementado y mapa versionado, sin aplicarlo al kit activo | Mantenimiento/Herramientas/migrar_estructura.py, mapa_v4.json y pruebas sintéticas; mapa de alcance solo si dependencias reales lo necesitan | Inventario Git -z; plan con huellas y destinos; aplicar consume exactamente ese plan y rechaza cambios posteriores, colisiones o rutas fuera de raíz; bytes/BOM/saltos e historia protegidos; recuperación ensayada de movimientos, escrituras e índice. Casos de fallos inyectados antes/durante escrituras y git mv; no reset --hard ni limpieza indiscriminada. Simulación puede escribir un reporte pedido fuera del árbol, pero no modificar el repositorio. Motor permanece fuera del instalador de usuario. |
| 2B · Compatibilidad antes de mover | Puente externo, reparación acotada y señal clara de reapertura/conflicto | modulos/plan.ps1, instalador.ps1, pasos/13-actualizar-kit.ps1 y 04/05, detección/raíz; instalar.py y un módulo de reparación si conviene; pruebas del instalador/comandos | Planificación pura; puente fuera del árbol con ruta por ejecución y validación de su destino; detectar estructura por archivos; conservar parámetros de 04/05; procesos en directorio estable. JSON dañado/ajeno o modificado concurrentemente no se sobrescribe. Respaldo, escritura atómica e idempotencia. Pruebas temporales sin home/escritorio real; PowerShell 5.1/7, salto desde copia con puente y contingencia desde copia sin él. Resultado parcial visible; no éxito global ante reparación pendiente. Este parche no mueve rutas. |
| 2C · Migración y compatibilidad | Aplicar mapa validado y conciliar referencias en una copia completa; después proponer aplicación al kit activo | Iniciador y cuatro capas distribuibles; Python/PowerShell/JSON/CMD/YAML, plantillas/skills, raíz permitida y mapa de pruebas | Antes: reporte completo, inventario de ignorados y recuperación probada. En copia: dos commits con movimientos puros separados del contenido; revisar rutas partidas, manifiestos, importaciones, src/srcset, raíz y reinstalación. Pruebas transversales justificadas por el cambio real; Windows 5.1/7 pertinentes; huellas solo tras validar scripts modificados. Aplicar en el kit activo, integrar MAYOR y publicar/etiquetar requieren sus decisiones expresas; no escribir en proyectos usuarios. |
| 2D · Cierre editorial y adopción | Portada breve, manual operativo y arquitectura técnica sobre las rutas ya acordadas | README, manual, arquitectura, plantilla breve, guía/visor, generador de diagramas y SVG afectados | Esquema y texto concreto revisables antes de integrar; 12 comandos y contratos de cabecera/versionado conservados, enlaces/alt coherentes; revisión visual de SVG y captura/visor. Límites reales por cliente visibles; lectura humana externa se conserva como aceptación pendiente. No aprobar regla universal de nombres ni dar 4.0.0 por publicada en ejemplos. |

Orden: 2A y 2B se preparan antes de 2C; 2D se redacta contra el mapa estable y se verifica sobre el resultado de 2C. No migrar primero para descubrir después que el actualizador anterior no puede terminar. Conservar las pruebas previas cuando el riesgo y el contenido que cubren no cambiaron; suites completas solo con justificación transversal explícita, nunca por publicar. Sin GitHub Actions.

### Próxima decisión concreta

Se propone autorizar 2A y 2B como preparación técnica, con reimplementación y pruebas en destinos temporales, sin aplicar migración al kit activo ni modificar configuraciones personales reales. Su alcance no incluye todavía 2C, 2D, nueva obligación de nombres, publicación ni etiqueta. El siguiente informe debe traer motor/puente revisables y evidencia local antes de decidir aplicación y entrega. Si cambia el alcance al implementarlos, volver a contrastarlo con DK-015/058/096 y este plan.

Verificación de MK-326: solo registros y evaluación; no código del kit modificado ni ejecutado el código adjunto. Revisar enlaces, índices, formato, preservación del estado anterior y concordancia entre plan, memoria, roadmap y C-82. No correr suites ejecutables por esta documentación. El mapa se contrastó por lectura de JSON y Git con código independiente de inspección; no se ejecutó el motor propuesto.
