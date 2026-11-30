# Continuidad del paquete posterior a 3.27.1

Estado: Etapa 1 aplicada en MK-320; observaciones por cliente y Etapa 2 abiertas. Origen: RK-88, RK-192 y RK-193; registro MK-319 y decisión DK-096, 2026-11-29. Lo confirmado pasa a DECISIONES_KIT.md y al roadmap; cada implementación futura se registra en su propia unidad. Este documento conserva el diagnóstico y los criterios pendientes; no aprueba por sí solo código ni una versión MAYOR.

Actualización 2026-11-29, DK-097 / MK-320: Etapa 1 implementada, con evidencia sintética de cobertura completa y rechazo de casos inseguros; observación real acotada en VS Code. Se verifican lecturas explícitas con resultados completos y se rechazan los envoltorios ambiguos o recortados. Cuatro puntos de higiene y los puntos de entrada de otras dos pruebas corregidos. Comandos Codex reinstalados. Terminal y escritorio conservan validación real pendiente; OpenCode manual. Cambio PARCHE en Sin publicar; sin puente, Etapa 2, publicación ni etiqueta. La descripción anterior del mandato conserva el alcance del cierre MK-319; DK-097 autoriza esta implementación posterior.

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
