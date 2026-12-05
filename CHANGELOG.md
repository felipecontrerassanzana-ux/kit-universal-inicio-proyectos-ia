# Cambios del kit

Este archivo registra los cambios notables de cada versión del kit, la más reciente primero. Sigue el formato de [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/): una entrada por versión con su fecha, y los cambios agrupados por tipo (Agregado, Cambiado, Obsoleto, Eliminado, Corregido y Seguridad). La numeración `MAYOR.MENOR.PARCHE` es la del kit y se explica en [CONTRIBUTING](.github/CONTRIBUTING.md#numeración-de-versiones): mide qué le cambia a un proyecto que ya sigue el kit.

Cada versión dice además qué tiene que hacer un proyecto para adoptarla y cómo se comprobó. Los cambios de una tanda se acumulan sin número nuevo en «Sin publicar» con una línea que enlaza su entrada del [registro de mejoras](Mantenimiento/REGISTRO_MEJORAS_KIT.md), y pasan juntos a la versión que corresponda por su efecto cuando se publique, según la tabla de CONTRIBUTING.

Las entradas desde la 2.6.0 hasta la 3.6.1 conservan el formato con que se escribieron. Las versiones anteriores y las unidades sin cambio de versión hasta el 2026-11-02 están, sin cambios, en [cambios anteriores](Documentos/CHANGELOG_ANTERIOR.md).

## [Sin publicar]

### Agregado

- Verificador de paquetes de traspaso por dimensiones, `verificar_paquete.py`: corte, paquete, vigencia y cobertura por separado y sin «OK» global (MK-341, RK-197) ([MK-341](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Regla común de pruebas exclusivamente locales para todos los proyectos, con control de disparadores y recordatorio en los tres perfiles de comandos (cambio MENOR sin publicar) ([MK-335](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Registra los casos C-91 y C-92 de OpenCode (dos cierres y una pausa reales), cierra RK-194 y RK-07 por observación y propone RK-198 para conciliar los registros del proyecto al pausar ([MK-339](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Concilia los pendientes cubiertos por los casos reales y registra la mejora de verificación de paquetes ([MK-337](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Concilia cuatro seguimientos aceptados y separa los pendientes particulares de proyectos usuarios ([MK-334](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Identifica automáticamente el modelo del turno de Codex antes de preguntar cuando falta el aviso del gancho ([MK-338](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Aclara reactivación y revisión desde dos casos reales de OpenCode, con conciliación de estado, historia, permisos y niveles de modelo ([MK-336](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Concilia cuatro desfases de las guías de comandos y ahorro de contexto tras verificar la migración 4.0.0 ([MK-333](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Precisado el diagnóstico de los ganchos tras la migración: confianza anterior del modelo invalidada por el cambio de ruta y consumo todavía sin aprobar ([MK-332](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

## [4.0.0] - 2026-11-30

Por qué MAYOR: reorganiza las rutas distribuibles del núcleo, métodos, módulos y recursos, incluido el iniciador; requiere adaptar referencias y compatibilidad de actualización

### Agregado

- Propuesta editorial 2D verificada en copia y clasificación de ignorados antes de decidir la migración activa ([MK-329](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Prepara motor de migración con plan verificable y recuperación, y puente externo de actualización con reparación acotada de referencias; sin cambiar la estructura activa ([MK-327](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Aplica la nueva estructura y edición 2D con respaldo verificado, reparación acotada y comandos reinstalados; cambio MAYOR ([MK-330](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Evalúa las cuatro tandas de Etapa 2 y confirma en el historial local la causa de las pausas anteriores de OpenCode, sin implementar migración ([MK-326](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Aclara la revisión del gancho Codex cuando no llega el aviso y distingue ejecución directa de recepción por el cliente ([MK-331](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Ensayo completo de migración y corrección de rutas partidas, literales de compatibilidad y guardias del mapa candidato ([MK-328](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Actualiza el kit y reinstala los comandos de tus aplicaciones. Las copias anteriores sin puente, incluida 3.27.2, pueden necesitar cerrar el instalador y volver a abrir Instalador del kit.cmd tras descargar los cambios para continuar la reinstalación. La reparación acotada conserva respaldos de ganchos y lanzadores existentes y comunica conflictos; no activa ganchos ni cambia sus permisos. Codex puede exigir revisar y aprobar de nuevo un gancho cuya ruta cambió. Comprueba las referencias indicadas antes de considerar completa la actualización. Cada proyecto adopta con kit-adoptar en su propia sesión; no renombres sus carpetas por rutina. La migración del kit conserva respaldos de ignorados y transacción de recuperación.

### Comprobación

Evidencia local MK-327 a MK-330: ensayo completo en copias con complementos aprobados; motor y recuperación, puente e instalación/reparación, PowerShell 5.1/7. En el árbol real: plan sin restos/avisos, respaldo independiente de 723 ignorados, 612 logs restaurados, 36 comandos reinstalados, código/configuración idéntico al plan ensayado, núcleo intacto e históricos preservados. Análisis global correcto; selección real 5/5 y Guías 9/9 en ambos PowerShell. Conciliación editorial y comprobación documental de la entrega; no se repiten suites válidas por publicar. Lectura humana externa y actualización interactiva desde una entrega distribuida pendientes. Sin GitHub Actions.

## [3.27.2] - 2026-11-30

Por qué PARCHE: Cobertura Codex, medidor, higiene y continuidad de los comandos; corrige el modo reducido sin agregar obligaciones al núcleo.

### Agregado

- Cobertura Codex por identidad y resultados verificables, con rangos y límites explícitos por cliente ([MK-320](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Formaliza 3.27.2 y concilia sus referencias y perfiles instalados ([MK-325](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Registra la retoma real completa en Codex VS Code y prepara la propuesta del PARCHE 3.27.2, sin publicarla ([MK-323](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Continuidad al cerrar Etapa 1, con observaciones reales de cobertura y publicación pendientes ([MK-322](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Registra el acuerdo de dos etapas, sus resguardos y la próxima inspección de cobertura Codex, sin implementar ni publicar ([MK-319](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Modo reducido continuo entre pasos autorizados, con decisiones y permisos conservados; observación declarada de OpenCode registrada ([MK-324](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Entrada aislada del medidor Codex con su validación compartida ([MK-321](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Lecturas parciales de PowerShell, control de casos divididos y puntos de entrada de tres pruebas ([MK-320](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos existentes no necesitan reorganizarse ni adoptar una obligación nueva. Actualizar el kit recibe la etiqueta publicada y reinstala los comandos seleccionados. En OpenCode, abrir una conversación nueva para cargar las instrucciones vigentes; se conservan sus permisos y las decisiones pendientes.

### Comprobación

Evidencia local de MK-320/321 conservada; C-81 aporta retoma real completa en VS Code. MK-324: selector sin pruebas ejecutables pertinentes, comprobador documental sin problemas y diff revisado; observación corregida en OpenCode pendiente. Sin GitHub Actions.

## [3.27.1] - 2026-11-29

Por qué PARCHE: Reúne las reparaciones de herramientas distribuidas de MK-314 y la conciliación documental y de registros de MK-315 a MK-317; no cambia obligaciones del núcleo

### Cambiado

- Concilia la publicacion autorizada del PARCHE acumulado 3.27.1 ([MK-318](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Completa la revision documental del bloque 3 y concilia la validacion de huellas Windows ([MK-317](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Prioriza la cobertura automatica de lecturas en Codex despues de las tandas actuales ([MK-316](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Divide el registro de casos sin resumir sus entradas y completa el bloque 2 ([MK-315](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Prerrequisitos de registros y recuperación de la secuencia pendiente de aportes ([MK-314](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Actualizar el kit desde el instalador recibe esta versión y reinstala los comandos. No exige cambios en proyectos usuarios; su siguiente adopción conserva las decisiones propias. La comprobación automática de lecturas en Codex aún no está implementada

### Comprobación

Se conserva la evidencia local de MK-314 y MK-317: pruebas pertinentes, núcleo Windows y visor en PowerShell 5.1 y 7, regresiones acotadas del comprobador, análisis estático y revisión visual de diagramas. Para publicar se concilian versiones, cabeceras, contenido y enlaces; no se repiten suites válidas ni se ejecuta GitHub Actions. La lectura editorial externa y la cobertura automática de Codex siguen pendientes

## [3.27.0] - 2026-11-28

Por qué MENOR: La politica de bandejas por proyecto cambia una obligacion del nucleo; se publican juntas las mejoras acumuladas MK-307 a MK-312.

### Agregado

- Política de bandejas por proyecto y generación de base desde un plan aprobado ([MK-311](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Transcripción local opcional preparada y validada técnicamente; aceptación e integración pendientes ([MK-309](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Publicacion de 3.27.0 y configuracion personal del gancho, con observacion del cliente separada ([MK-313](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Aceptación del ensayo real de transcripción registrada y pendiente de RK-183 cerrado ([MK-310](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Completa el recorrido de consumo desde las referencias guardadas y evita que una fecha fuera de rango aborte el gancho opcional ([MK-312](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Completa la tanda 2 de identidad, consumo preventivo y herramientas locales ([MK-308](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Perfiles de comandos por aplicación, selección de bitácoras vigentes y diagnóstico de actualización sin acceso remoto ([MK-307](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos adoptan la nueva politica de bandeja al abrirse en su propia sesion con kit-adoptar; no se modifican desde el mantenimiento. Actualizar el kit recibe esta version y reinstala los comandos. El gancho personal requiere configuracion y aprobacion separadas en el cliente.

### Comprobación

Evidencia local de MK-307 a MK-312 conservada: pruebas Python seleccionadas, scripts pertinentes del instalador en PowerShell 5.1 y 7, ensayo de audio aceptado y base/inventario comprobados. Al publicar se revisan referencias, enlaces, comandos reinstalados y distribucion por etiqueta; sin repetir suites validas ni ejecutar GitHub Actions. Observacion interactiva del gancho y del flujo de bandejas, otros clientes y revision externa conservan sus limites.

## [3.26.1] - 2026-11-24

Por qué PARCHE: Corrige los comandos de adopción y las recomendaciones por agente, junto con ajustes editoriales y registros acumulados, sin cambiar obligaciones del núcleo.

### Cambiado

- Publicación del PARCHE 3.26.1 con referencias de versión y distribución conciliadas ([MK-306](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Continuidad del mantenimiento con propuestas de depuración identificadas y conservadas sin ejecutarlas ([MK-303](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Contraste de criterios anteriores y adecuaciones en kit-adoptar ([MK-305](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Pendientes documentales del mantenimiento depurados, con cierres acotados y límites conservados ([MK-304](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Diagramas y explicación del ciclo de sesiones conciliados con los permisos, cierre y soporte por aplicación vigentes ([MK-302](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Estados y pendientes del mantenimiento conciliados, con implementación y observación por cliente diferenciadas ([MK-301](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Recomendaciones de comandos con la sintaxis del agente que ejecuta ([MK-300](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Evidencia local reutilizada de MK-300 a MK-305: tres métodos pertinentes del instalador y variantes de tres aplicaciones correctos en MK-305; revisión visual de diagramas conservada en MK-302. Referencias y coherencia verificadas sin análisis de código; comandos reinstalados con la versión nueva. No acredita conducta futura, aceptación actual de los diagramas ni otros clientes. Sin pruebas remotas.

## [3.26.0] - 2026-11-20

Por qué MENOR: La tanda cambia obligaciones del núcleo sobre continuidad entre aplicaciones, autorización y selección razonada de verificaciones; reúne los cambios acumulados desde 3.25.1.

### Agregado

- Evaluación de aceptación Codex CLI con tres grupos cumplidos y continuidad incompleta por permisos de commits ([MK-298](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Evaluación del primer escenario de aceptación, con observaciones abiertas y evidencia conservada ([MK-289](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Preparación de aceptación por cliente con entradas ficticias y criterios previos; ejecución y aceptación pendientes ([MK-285](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Lector experimental del consumo y cuota observada de una sesión Codex ([MK-277](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Diseño de medición y aceptación operativa de Codex ([MK-276](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Evidencia de ejecución de cierre ante una pregunta y criterios de reparación ([MK-275](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Plan de equivalencia operativa Claude–Codex para la próxima tanda ([MK-274](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Prioridad alta para investigar y validar el cumplimiento operativo de Codex en retoma y cierre ([MK-270](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso y pendiente de documentación para abrir una conversación según el cliente de Codex ([MK-267](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Plan de adaptación para continuidad operativa entre Claude Code, Codex y OpenCode ([MK-266](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-67: primer uso real de `/kit-iniciar` (Babu); RK-182 anotada (la bandeja de aportes y Git) ([MK-265](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-66: `/kit-informe` de la 3.25.1 con Fable en una corrida real, con diseño, logo y color preguntados por separado; RK-177 cerrada y RK-181 anotada (decir las etapas antes de preguntar) ([MK-264](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El instalador del kit instala PyMuPDF (requisito del kit) con el paso de Python y su casilla de Inicio (RK-180, DK-057) ([MK-258](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- PyMuPDF pasa a ser requisito del kit (DK-057): `entorno.py` lo detecta (`PYMUPDF`, y `pymupdf` en `requiere:`) y el manual lo lista; falta que el instalador lo instale (RK-180)
- `contar_marcas.py` del generador de informes y los pasos 7 y 8 de `/kit-informe`, que cuentan las marcas «[a confirmar …]» por código (RK-177 c, C-63) ([MK-257](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Registro de consulta de cierre correcta con diferencias respecto del escenario congelado ([MK-297](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Cierre adicional del ensayo verificado y continuidad orientada a trabajo real sin repeticiones por rutina ([MK-294](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso de retoma con doce pendientes validado en tercera ejecución; siguiente escenario preparado ([MK-293](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Evaluación de repetición de retoma: mejoras técnicas observadas y fallo de agrupación pendiente ([MK-291](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Continuidad de cierre y propuesta de publicación conciliadas ([MK-281](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Criterio registrado para justificar y acotar revisiones ([MK-280](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Integración e instalación verificadas de los adaptadores del ciclo ([MK-279](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Modelos y consumo de Codex como prioridad previa a reparaciones ([MK-271](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-reorganizar` manda nombrar por patrón, en los índices de carpeta, los registros que cambian en cada sesión, para que no queden vencidos en cada retoma y cierre (C-65) ([MK-263](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Los módulos de Python que el kit necesita (PyMuPDF y Pillow) tienen una lista única, `Codigo/modulos_python.json`, y se dejan instalados al instalar el kit: el instalador de Windows y `instalar.py` (con `--instalar-modulos`) los instalan, `entorno.py` los detecta y `/kit-informe` solo lo confirma en silencio (DK-057) ([MK-260](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- PyMuPDF deja de ser opcional en la práctica: `/kit-informe` lo comprueba al empezar y lo instala con autorización, `contar_marcas.py --pdf` y `--paginas-png` fallan si falta, e `instalar.py` avisa y, con `--instalar-pymupdf`, lo instala (DK-057) ([MK-259](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-informe` pregunta el diseño, el logo y el color cada uno por separado y la autorización del logo aparte (RK-177 b) ([MK-258](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Aceptación del set Codex CLI conciliada con las continuaciones que completaron la continuidad y sus commits, conservando límites y desviaciones ([MK-299](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Conciliación de continuidad entre aplicaciones y de reparaciones comprobadas frente a aceptación pendiente ([MK-296](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Estados del banco y resumen de casos conciliados con las evaluaciones ya realizadas ([MK-295](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Agrupación de retoma aclarada por total de pendientes, con prioridad sobre la enumeración individual ([MK-292](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Retoma sin consulta remota y contadores conservados ante fallos en la reserva de avisos; repetición de aceptación preparada ([MK-290](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Ubicación del primer ensayo de aceptación fuera de Temp, con acceso desde el cliente aún pendiente ([MK-288](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Autorización general de aceptación y publicación aclarada; lo pendiente es completar ejecución y criterios ([MK-287](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Continuidad de aceptación preparada, acceso al cliente pendiente y distinción de avisos de modelo, cuota y conversación larga ([MK-286](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Clasificación de la tanda como propuesta MENOR 3.26.0 y distinción entre preparar, subir, integrar, publicar y etiquetar ([MK-284](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Pruebas proporcionales con motivo previo, selección concreta y reutilización de evidencia; conciliadas las instrucciones que exigían suites por rutina ([MK-283](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Pruebas del mantenimiento solo locales, sin disparadores automáticos de Actions; subidas y revisión de archivos preservadas ([MK-282](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Atribución de sesiones y conexión del medidor Codex con avisos persistentes ([MK-278](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Registro de incumplimientos del cierre y consolidación de propuestas en sus registros responsables ([MK-273](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Registro de propuestas omitidas del cierre y decisión de Sol Medium predeterminado ([MK-272](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Procedencia explicita de las contribuciones de Codex en continuidad, propuestas y casos de uso ([MK-269](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Primera tanda de continuidad entre aplicaciones: atribución de lectura y consumo, consultas sin acceso y orientación de conversación por cliente ([MK-268](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-reorganizar` ya no pregunta qué carpeta reordenar: sin indicación, reordena el proyecto entero; `MODELOS.md` dice que una sesión con Fable cuenta como nivel más capaz (C-65) ([MK-262](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-reorganizar` y el README de `Mover_proyecto` ya no sugieren `docs/MOVIMIENTOS.md` sin mirar que en Windows `docs/` y `Docs/` son la misma carpeta (C-64) ([MK-261](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Ejecutar /kit-adoptar en la propia sesión de cada proyecto para incorporar las reglas del núcleo. Actualizar el kit y reinstalar los comandos; no se modifican proyectos consumidores desde este mantenimiento. Los límites de observación por cliente y de cobertura manual se conservan.

### Comprobación

Evidencia local previa de herramientas reutilizada; set A/B/C/D de Codex CLI con Sol Medium contrastado por eventos propios, huellas, Git y contenido. B completado en continuaciones recuperadas, con desviaciones documentadas. Contenido y enlaces comprobados localmente. Sin suites repetidas ni GitHub Actions; sin acreditar otros clientes, comparación causal de modelos o aviso automático de longitud.

## [3.25.1] - 2026-11-10

Por qué PARCHE: Los cambios de MK-253 a MK-255 (generador de informes y /kit-informe) no llegaban a quien actualiza con el instalador, que recibe hasta la última etiqueta.

### Agregado

- `--logo-forma circulo` en el generador y `columnas:` en el bloque `pantallas`; `/kit-informe` busca afirmaciones sin marca en la revisión final (MK-255, RK-177 y RK-169) ([MK-255](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-60, el primer uso real de /kit-informe 3.25.0, y RK-177 con las mejoras que mostró (MK-252) ([MK-252](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- `/kit-informe` pregunta si el documento es un borrador, un preinforme o entrega de avance, o el informe final, proponiéndolo según los informes anteriores del proyecto (MK-251) ([MK-251](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- El generador de informes da formato chileno a las cifras de los gráficos (`$6.613`, `1.234,5`) y no usa notación científica (MK-255, RK-178) ([MK-255](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El generador de informes une un número y su «%» con un espacio sin corte y funde el fondo blanco del logo en la portada visual (RK-177 d) ([MK-253](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

41 pruebas del generador, ruff, comprobar_kit.py y el flujo local en verde (4 de 4).

## [3.25.0] - 2026-11-10

Por qué MENOR: La regla del mensaje mixto del bloque 05, de la plantilla 11 y del método de control de colaboración cambia (MK-250, RK-27): una orden es un verbo dirigido a la IA y un plan en primera persona no lo es; en un mensaje mixto se hace lo ordenado y se responde lo preguntado. Lo demás (comandos, herramientas y registros) no sube la versión.

### Cambiado

- La regla del mensaje mixto distingue una orden (un verbo dirigido a la IA) de un plan en primera persona: se hace lo ordenado y se responde lo preguntado, sin pedir un «sí» aparte (RK-27, MK-250) ([MK-250](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-informe` hace todas las preguntas en una sola ronda, incluidas las de la parte gráfica, y entrega con el primer borrador un PDF de borrador con las marcas visibles (RK-176, MK-250) ([MK-250](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-reorganizar` pide el más capaz para leer y decidir por tema y muestra la tabla completa, fila por fila (MK-248) ([MK-248](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-adoptar`, `/kit-retomar` y `/kit-revisar` piden fundar una conclusión en haber leído el hecho, y `/kit-adoptar` propone poner al día los índices de carpeta (MK-247, RK-168) ([MK-247](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `mover_archivos.py aplicar` no se niega por su propia tabla de movimientos sin guardar, y la simulación explica por qué su total de enlaces rotos difiere del de `comprobar` (MK-249, C-59) ([MK-249](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El verificador de proyecto cuenta como rotos los enlaces con destino entre ángulos, espacios y paréntesis (MK-248, C-59) ([MK-248](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La cobertura de lectura reconoce `leer_seccion.py` llamado con variables de shell o dentro de un bucle (MK-247, C-59) ([MK-247](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Comprobador de coherencia sin problemas; flujo local completo y pruebas que protegen lo cambiado (ver el registro MK-250).

## [3.24.0] - 2026-11-09

Por qué MENOR: La regla de estructura del bloque 05 y de la plantilla 11 nombra la tabla de movimientos, mover_archivos.py y /kit-reorganizar (MK-246, RK-173): un reorden se hace con la herramienta que no deja enlaces rotos aunque el responsable no la nombre. El comando nuevo y los demás cambios sin publicar son herramientas y comandos y salen en la misma versión.

### Agregado

- `/kit-reorganizar`: reordena archivos de un proyecto por tema con la tabla de movimientos y `mover_archivos.py`, sin enlaces rotos, y deja los índices de carpeta al día (RK-173, MK-246) ([MK-246](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- La regla de estructura del bloque 05 y de la plantilla 11 nombra la tabla de movimientos, `mover_archivos.py` y `/kit-reorganizar` para mover o reordenar archivos, aunque el responsable no los nombre ([MK-246](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

C:/Program Files/Git/kit-adoptar actualiza la regla de estructura del bloque de reglas y de la plantilla breve del proyecto (una frase). Para recibir /kit-reorganizar, reinstala los comandos con el instalador del kit o instalar.py.

Nota 2026-11-28: la ruta `C:/Program Files/Git/kit-adoptar` de la línea anterior es una errata de conversión de ruta al registrar esta versión; léase el comando `kit-adoptar`, con el prefijo de la aplicación. Se conserva la línea original como registro histórico.

### Comprobación

Las dos órdenes que el comando manda ejecutar corren con su sintaxis; 27 pruebas de instalar.py, incluida la de que las rutas de los comandos existen; comprobador de coherencia sin problemas. No se observó el comando en un reorden real.

## [3.23.0] - 2026-11-09

Por qué MENOR: MK-244 precisó una regla del núcleo (RK-172): un registro histórico protege su contenido y no sus enlaces; si un archivo se mueve se corrige solo el destino del enlace y un reorden no se cierra con enlaces rotos que causó él. Las demás unidades sin publicar (MK-237 a MK-243) son herramientas y comandos y salen en la misma versión por la regla de agrupar.

### Agregado

- `mover_archivos.py`: mueve archivos dentro de un proyecto desde una tabla de movimientos versionada y corrige enlaces y citas en todos sus archivos, registros históricos incluidos; se niega antes de escribir si quedaría un enlace roto nuevo (RK-171, MK-244) ([MK-244](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Índices de carpeta con control mecánico (`Codigo/Indices_de_carpeta/indices.py`): contrasta cada `INDICE.md` con su carpeta, sella las descripciones con huellas aparte y arma el mapa total de la documentación; la retoma y el cierre lo avisan solos (RK-170, MK-243) ([MK-243](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Tema visual opcional del generador de informes (`--tema visual`): portada, tarjetas de cifras, cajas de color, gráficos de barras, recorridos y pantallas, pedidos desde el Markdown; `--paginas-png` para revisar todas las páginas (MK-241) ([MK-241](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py cierre` avisa cuando el kit queda fuera de su rama principal (MK-239, RK-166); la línea `requiere:` ignora un paréntesis explicativo ([MK-239](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py retomar` cruza la línea `requiere:` de la memoria del proyecto con el entorno detectado y avisa de lo que falta (RK-162, MK-238) ([MK-238](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Bloque de reglas del componente 05, plantilla 11 y AGENTS.md: un registro histórico protege su contenido y no sus enlaces; si un archivo se mueve se corrige solo el destino del enlace, y un reorden no se cierra con enlaces rotos que causó él (RK-172, MK-244) ([MK-244](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-informe` propone y consulta la parte gráfica del informe (diseño, portada, cifras graficables, capturas, logo y su autorización) antes de generar el PDF (MK-242) ([MK-242](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py cierre` del kit sale incompleto si el kit queda fuera de `main`, salvo `--rama-a-proposito "motivo"` (MK-240, RK-166) ([MK-240](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `mover_proyecto.py` no corría con `python -I`, como el kit manda correr sus herramientas (MK-244) ([MK-244](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-retomar`: el informe acotado recorta el estado, no las propuestas; estas incluyen todo lo registrado, agrupado cuando pasa de ocho (MK-237) ([MK-237](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

En el AGENTS.md del proyecto, agregar a la viñeta de los registros históricos la precisión de la plantilla 11: protege su contenido, no sus enlaces; si un archivo se mueve se corrige solo el destino del enlace, sin cambiar una palabra, el movimiento se anota en la tabla de movimientos del proyecto y un reorden no se cierra con enlaces rotos que causó él. Con el bloque de reglas copiado, la misma frase va en su viñeta de los registros del proyecto. Nada más cambia: la tabla de movimientos se crea al primer reorden. Para recibir los comandos al día, ejecutar de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o instalar.py.

### Comprobación

Flujo local completo en verde (17 de 17, con PowerShell 7 y 5.1), comprobar_kit.py sin problemas, 23 pruebas de mover_archivos.py (las 12 previstas y once más) y las 176 de Mover_proyecto. mover_archivos.py se aplicó sobre una copia completa de un proyecto real con 38 movimientos: 125 documentos corregidos, cero enlaces rotos nuevos y solo rutas y enlaces cambiados (C-58). No observado: el reorden real en la sesión de un proyecto.

## [3.22.0] - 2026-11-09

Por qué MENOR: MK-227 agregó una regla al componente 03 (si la persona no tiene clara la estructura de carpetas, se sigue con un mínimo y el acuerdo queda pendiente con [INCOMPLETO]; la aplican el iniciador y /kit-iniciar). Las demás unidades, de MK-226 y MK-228 a MK-235, son herramientas, comandos y registros del mantenimiento y salen en la misma versión por la regla de agrupar.

### Agregado

- `sesion.py retomar` trae el bloque «Entorno disponible», detectado por código (WSL y sus distribuciones, Python, Git, `gh`, PowerShell 7 y 5.1, PSScriptAnalyzer y ruff), y `kit-retomar` lo mira antes de proponer «ver qué hay» (RK-159) ([MK-233](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `verificar_citas.py`: verifica sin red que las citas de una investigación aparezcan en sus fuentes ya descargadas a archivos (RK-154) ([MK-229](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Regla de mantenimiento «Cuándo se sube a GitHub»: la cuota gratuita de Actions se agotó en noviembre y se sube solo cuando es estrictamente necesario, con una solicitud por tanda (DK-056) ([MK-228](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `comprobar_kit.py` avisa de un archivo en la raíz que no esté en la lista «Raíz del kit» de AGENTS.md (RK-151) ([MK-227](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Método provisional de investigación con muchas fuentes: formato fijo de cita, fuentes en archivo, verificación por código y agentes solo si la persona los pide (RK-140) ([MK-227](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Los comandos preguntan si se cambia de modelo con el cuadro de opciones y dicen que el cambio lo ejecuta la persona con `/model`; el informe de `/kit-retomar` dice solo lo que pide una acción o decisión (RK-163) ([MK-235](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo local compara siempre contra la última corrida verde (sin marca, contra la rama principal) y `--base` ya no deja la marca; el YAML y `.gitattributes` hacen correr todo solo en GitHub, y en el equipo corre la prueba que contrasta el YAML con la herramienta; `.gitignore` no corre pruebas (RK-160) ([MK-234](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- README de los módulos: la sigla «MP» se define en su primer uso y se corrigió una errata (RK-33, en parte) ([MK-232](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo de GitHub corre en Linux el comprobador, ruff y las pruebas de Python, y en Windows solo los `probar-*.ps1` y el analizador de PowerShell; ya no corre en la etiqueta de versión (RK-156 C y F) ([MK-231](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo local compara con la última corrida local en verde y corre solo lo que el cambio puede romper (RK-157) ([MK-230](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- README de las carpetas del kit revisados como lector: lista de los documentos del núcleo, lista uniforme de métodos, herramientas y plantillas descritas, y datos desactualizados corregidos (RK-33, en parte) ([MK-229](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `pruebas_por_alcance.py --local` detecta la rama principal del remoto (`origin/HEAD`, `origin/main` u `origin/master`) y dice cuál usó, en vez de suponer `origin/main` (RK-147) ([MK-229](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo de GitHub no arranca los trabajos de Windows que no tienen nada que correr ni corre en una solicitud en borrador: un primer trabajo en Linux decide qué corresponde (`alcance_del_flujo.py plan`) (DK-056, RK-143) ([MK-228](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `--guardia` de `pruebas_por_alcance.py` dice «nada que comprobar» cuando ningún grupo tiene código Python, y su README explica cómo validar `pruebas.json` (C-55) ([MK-227](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Si la persona no tiene clara la estructura de carpetas, el iniciador y `/kit-iniciar` siguen con un mínimo, dejan el acuerdo pendiente con `[INCOMPLETO]` y vuelven a proponerla con un mapa de rutas que la persona autoriza (RK-150) ([MK-227](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Regla de los borradores: pueden nombrar el proyecto evaluado, no personas ni empresas, con una tabla de nombres neutros (DK-054, MK-226) ([MK-226](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Comprobador de coherencia en 0 problemas y pruebas locales por alcance en verde. El flujo de GitHub no corrió por la cuota agotada hasta el 2026-12-01 (DK-056): se integra con el resultado local por indicación expresa de Felipe.

## [3.21.1] - 2026-11-08

Por qué PARCHE: MK-222 cambió rutas que leen el instalador (pestaña Guías) y el verificador de proyecto; sin publicar, los equipos que actualizan el kit no las reciben. No cambia ninguna regla del núcleo (DK-051).

### Cambiado

- Cada borrador del mantenimiento abre con su cabecera de estado: tres abiertos y cinco aplicados, que se leen como historia (RK-152) ([MK-224](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Los borradores de investigación y diseño del mantenimiento pasan a `Mantenimiento/Borradores/`, con una regla: cada uno abre con su estado (abierto, aplicado o descartado) y uno aplicado o descartado se lee como historia ([MK-223](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La raíz del kit queda con lo que una persona o una aplicación busca ahí: `ARQUITECTURA_DEL_KIT.md` y `CHANGELOG_ANTERIOR.md` pasan a `Documentos/`, y `CONTRIBUTING.md` y `SECURITY.md`, a `.github/`; el instalador, el verificador de proyecto y las herramientas del mantenimiento buscan las rutas nuevas ([MK-222](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La prueba de RK-140 (investigación con y sin `/deep-research`) queda registrada como caso C-54 y RK-140 pasa a «prueba hecha», a la espera de decidir si el método se escribe ([MK-221](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- RK-145 se descarta la medición de forks y flujos de trabajo (no se lanzan desde `-p` y no hay fallo que la pida); consejero y predeterminado pasan a RK-148 y la duda del contabilizador a RK-149 ([MK-220](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- README, manual y arquitectura suman lo que cambió desde la 3.19: requisitos del instalador, actualizar el kit y mover carpetas, pruebas ligadas al código, Codex y el flujo de GitHub en Windows (MK-218) ([MK-218](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Adaptador de Claude Code: `MODELOS.md` suma la tabla «Delegar sin releer» con lo que hereda y cuesta cada mecanismo de delegación (RK-145) ([MK-217](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `pruebas_por_alcance.py` dice que falta `pruebas.json` y su README explica que, sin él, no corre nada y el proyecto corre sus pruebas con su propia orden (RK-146) ([MK-219](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir las rutas nuevas, actualiza el kit con el instalador (pestaña Mantenimiento, «Actualizar el kit», que reinstala también los comandos).

### Comprobación

Comprobador de coherencia en 0 problemas y las pruebas del flujo según lo que cambió, en Windows PowerShell 5.1 y PowerShell 7.

## [3.21.0] - 2026-11-07

Por qué MENOR: Se agrega una regla al núcleo: los proyectos con código ligan sus pruebas a lo que protegen (RK-144), con una herramienta común. Lo que un proyecto con código debe tener cambia, así que es MENOR; MK-214 (MODELOS.md) sale junto.

### Agregado

- Regla «Pruebas ligadas al código» en el bloque de reglas y en la plantilla breve, y la herramienta opcional `pruebas_por_alcance.py` (RK-144) ([MK-215](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- `MODELOS.md` explica cuánto cuesta cambiar de modelo a mitad de sesión y deja los equipos de agentes apagados (RK-145) ([MK-214](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Un proyecto con código y pruebas puede declarar un pruebas.json y usar pruebas_por_alcance.py del kit; /kit-adoptar propone la regla nueva. Los demás no necesitan cambiar nada.

### Comprobación

31 pruebas de la herramienta nueva, ruff, comprobador de coherencia en 0 problemas y las pruebas del flujo según lo que cambió, en Windows PowerShell 5.1 y PowerShell 7.

## [3.20.1] - 2026-11-07

Por qué PARCHE: Salen juntas MK-210 a MK-212, de flujo de GitHub, pruebas por herramienta y corrección del instalador; ninguna cambia una regla del núcleo. Una tanda, un solo parche (DK-051).

### Cambiado

- Las pruebas del flujo de GitHub y del equipo se eligen por herramienta y con sus dependencias, con una guardia que impide que el mapa envejezca; corren también los `probar-*.ps1` del instalador y del núcleo, en PowerShell 7 y 5.1, y cada corrida dice qué corrió y por qué (RK-144) ([MK-211](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo de GitHub corre solo en Windows, en trabajos paralelos y solo lo que corresponde a lo que cambió la solicitud; la suite de mudanza monta su árbol de ejemplo una vez (DK-053, RK-143) ([MK-210](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- El instalador ya no cae en los pasos 00 y 14 cuando el kit está en HEAD separado, y lo avisa; la prueba de los accesos ya no exige VS Code instalado ([MK-212](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

comprobar_kit.py y alcance_del_flujo.py todos --local --correr en el equipo; el flujo de GitHub en Windows.

## [3.20.0] - 2026-11-07

Por qué MENOR: MK-208 cambia una regla del núcleo (el tope del estado vigente sube de 8 a 10 KB, DK-052) y salen con ella las unidades sin publicar de comandos, herramientas e instalador: el acceso a GitHub como requisito y el estado del kit frente a GitHub (MK-205), la carpeta de proyectos y las etiquetas de versión (MK-207, DK-051).

### Agregado

- Borrador de la optimización de los tiempos del flujo de comprobación, con la medición por paso y por suite y siete fórmulas (RK-143) ([MK-209](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-209](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Etiquetas de versión `vX.Y.Z`: `unidad.py etiquetar` las pone tras integrar la publicación, y «Actualizar el kit» y el aviso de la retoma comparan contra la última etiqueta y no contra la punta de `main`. ([MK-207](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-207](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El estado del kit frente a GitHub y a los comandos instalados, en `/kit-retomar` y al abrir el instalador, y el paso «Acceso a GitHub» como requisito de la instalación (MK-205, DK-050) ([MK-205](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- El tope del estado vigente de la memoria sube de unos 8 KB a unos 10 KB en las herramientas de sesión, el verificador y la plantilla de memoria (DK-052) ([MK-208](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El instalador pide como requisitos, en Inicio, el acceso a GitHub y la carpeta de proyectos (con Examinar, obligatoria, que crea y guarda en `~/.kit-universal/carpeta_proyectos.txt`); los botones de Mantenimiento se ajustan al ancho; `/kit-iniciar` propone crear el proyecto dentro de esa carpeta y `/kit-retomar` y `/kit-adoptar` avisan si el proyecto está fuera de ella. ([MK-207](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-207](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- «Actualizar el kit» del instalador trae el kit y reinstala los comandos en un solo botón (MK-205) ([MK-205](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `Obtener-EstadoGitKit` fallaba con Windows PowerShell 5.1 si `origin/HEAD` no estaba definido (MK-205) ([MK-205](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

comprobar_kit.py en verde, 183 y 77 pruebas de Python en verde en las herramientas de sesión y el verificador, flujo de GitHub en verde en Windows y Ubuntu, comandos reinstalados con instalar.py; la ventana del instalador se vio renderizada en 1000 y 760 px, sin verla en uso.

## [3.19.1] - 2026-11-06

Por qué PARCHE: Salen juntas las unidades sin publicar (MK-189 a MK-204), todas de comandos, herramientas y registros; ninguna cambia una regla del núcleo. Excepción decidida por Felipe (DK-049), con el criterio de DK-048, para que los equipos sepan qué versión de los comandos tienen.

### Agregado

- Caso C-49: kit-adoptar en un chat antiguo de Codex, leído en la transcripción de la sesión. Detalle en el registro de mejoras, MK-203 ([MK-203](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-48: `kit-iniciar` en Codex usa la línea del gancho del modelo. Detalle en el registro de mejoras, MK-202 ([MK-202](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-47: el gancho del modelo de Codex se vio funcionar en el equipo de Felipe. Detalle en el registro de mejoras, MK-200 ([MK-200](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Gancho `SessionStart` de ChatGPT Codex que le dice a la IA el modelo en uso (`Adaptadores/Codex/aviso_modelo.py`), con su activación en el README del adaptador; los comandos instalados para Codex y OpenCode lo usan si está y preguntan si no. Sin observar dentro de Codex. Detalle en el registro de mejoras, MK-199 ([MK-199](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Traducción provisional de los niveles de modelo del kit a los modelos de ChatGPT Codex, en `Adaptadores/Codex/MODELOS.md`, y la tabla de cómo abrir una conversación nueva en cada aplicación; caso C-46, el kit en la app de Codex ([MK-197](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-44, adopción de la 3.19.0 en un proyecto con el kit 3.3.2 declarado, con su consumo medido (MK-194) ([MK-194](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Caso C-43, primera adopción de la 3.19.0 en un proyecto con reglas y memoria propias, con su consumo medido, y RK-127 y RK-128 en el roadmap (MK-193) ([MK-193](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `verificar_proyecto.py` mira los bytes de los archivos (`bytes`): saltos de línea mezclados, `.ps1` sin BOM y `.cmd` con tildes o LF; `reconocer_proyecto.py --contenedor` saca el tablero de los proyectos de una carpeta. Cierra RK-84 y RK-96 ([MK-192](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo de GitHub corre ruff (errores reales de Python) y Dependabot mantiene al día las acciones del flujo ([MK-191](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El flujo de GitHub corre PSScriptAnalyzer sobre todos los scripts de PowerShell con la configuración del kit ([MK-190](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- kit-adoptar presenta una propuesta compacta, una tabla numerada que se acepta por número, y kit-iniciar propone crear la carpeta del proyecto cuando no existe (MK-204) ([MK-204](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El mensaje de cierre de los comandos instalados para Codex y OpenCode ofrece el botón «New chat» o Ctrl+N si el menú no muestra `/new`; documentadas las condiciones en que la aplicación de escritorio de Codex ofrece `/new`. Detalle en el registro de mejoras, MK-201 ([MK-201](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El comando `/kit-informe` marca «[a confirmar por quien firma]» lo que el responsable no dictó (RK-99), y el README y el diagrama de la sesión nombran `/new` para Codex y OpenCode; los ganchos de Codex reciben el modelo (RK-130). Detalle en el registro de mejoras, MK-198 ([MK-198](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Los comandos instalados para Codex y OpenCode dicen `/new`, no `/clear`, para abrir una conversación nueva ([MK-197](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El comprobador de coherencia corre también ruff y PSScriptAnalyzer en local, y avisa si falta alguno ([MK-196](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-196](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Casos C-41 y C-42 anotados y RK-120 con su segunda muestra, sin decidir; la 3.19.0 integrada en main ([MK-189](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `verificar_proyecto.py`, `reconocer_proyecto.py` (informe y tablero) y `comparar_reglas.py` hallan la memoria que nombra la línea de estado, y la versión del kit se lee también de «Kit: 3.3.2» ([MK-195](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md)) ([MK-195](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

comprobar_kit.py en 0 problemas, 27 pruebas de los comandos y reinstalación de los 10 comandos; sin ver kit-iniciar ni kit-adoptar correr en una ventana real.

## [3.19.0] - 2026-11-05

Por qué MENOR: Agrega al bloque de reglas del núcleo la instalación de herramientas de trabajo local (MK-188, RK-125): una IA puede instalar utilidades para producir o verificar entregables, sin administrador y desde la fuente oficial, sin que una restricción de alcance que diga «instalar» la frene; reúne además las herramientas de la unidad MK-187 (ejecutor de comandos resumido, cierre en dos llamadas, capa común de registros).

### Agregado

- Regla de herramientas de trabajo local en el bloque de reglas y en la plantilla breve: una IA puede instalar utilidades para producir o verificar entregables sin administrador, desde la fuente oficial y sin enviar datos a terceros, y el producto, las cuentas, las credenciales y publicar siguen fuera de alcance (RK-125, C-39) ([MK-188](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py preparar-cierre` y `sesion.py cierre --consumo`: la marca y la vista de Git del comienzo del cierre, y la medición al final, en una llamada cada uno (RK-120, en prueba) ([MK-187](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `ejecutar_resumido.py`: ejecuta un comando y devuelve su salida sin colores, progreso ni repeticiones, conservando íntegras las líneas de error y la salida completa en disco (RK-117) ([MK-187](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- `tiempo_por_proyecto.py` y `consumo_por_proyecto.py` comparten `registros_claude.py` en vez de repetir las funciones sobre los registros de sesión (RK-122); el anexo de migración declara «referencia kit 3.18.0» (RK-121) ([MK-187](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Un proyecto que ya sigue el kit adopta la regla con /kit-adoptar en su propia sesión: se agrega la regla «Herramientas de trabajo local» a su bloque de reglas. Para recibir el /kit-cierre modificado, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o instalar.py.

### Comprobación

Comprobador de coherencia sin problemas; pruebas automáticas de las nueve carpetas del flujo de GitHub, con python -I, en la unidad MK-187 (la regla nueva es solo texto). No se observó que una IA aplique la regla con una restricción de proyecto que diga «instalar».

## [3.18.0] - 2026-11-05

Por qué MENOR: Agrega a la memoria de los proyectos quién respalda un dato comprobado y una forma fija para dejar la corrección de un dato ya escrito (MK-185, RK-69); reúne además las herramientas y correcciones sin publicar (MK-176 a MK-184), ninguna de las cuales cambia una regla del núcleo

### Agregado

- Quién respalda un dato comprobado en el estado vigente (`[verificó: persona]` o `[verificó: IA]`) y una forma fija para dejar en la historia la corrección de un dato ya escrito; las preguntas sin responder siguen en los pendientes con quién las responde (RK-69, MK-185) ([MK-185](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La revisión de rutas de una mudanza dice «Revisando N de M: proyecto…» mientras barre, y el instalador muestra cada línea al instante (MK-184) ([MK-184](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Tres diagramas en SVG claro y oscuro para `ARQUITECTURA_DEL_KIT.md`, generados por `generar_diagramas.py` ([MK-180](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-180](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `ARQUITECTURA_DEL_KIT.md`: cómo está construido el kit, qué garantiza y qué no, y por qué; también en la pestaña Guías del instalador ([MK-179](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-179](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El banco de pruebas copia a propósito proyectos sin Git con `--sin-git` (RK-107) ([MK-178](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La pestaña «Mover carpeta» del instalador revisa y repara las rutas de la última mudanza (RK-112) ([MK-178](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Al retomar un proyecto movido, `sesion.py` audita en solo lectura si sus archivos siguen apuntando a la carpeta anterior (RK-110) ([MK-177](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La comprobación previa de la mudanza de carpetas prevé los restos de la ruta antigua antes de copiar y dice NO si habría alguno que bloquea (RK-109) ([MK-176](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Los diagramas del README y de la arquitectura van centrados, y el visor de la pestaña Guías ignora las etiquetas que los centran ([MK-181](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-181](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El barrido de restos de la mudanza descarta antes los textos sin enlaces y la comprobación avisa por qué proyecto va (RK-111) ([MK-177](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- La cobertura de lectura exige los documentos de una carpeta que la lista de lectura del inicio cita (MK-183, RK-124) ([MK-183](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La cobertura de lectura reconoce el encabezado «Instrucción inicial» del inicio de un proyecto y exige su lista numerada (MK-182, RK-124 en parte) ([MK-182](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada: las marcas y la entrada de corrección son opcionales. Para recibirlas, ejecuta /kit-adoptar en cada proyecto, que ajusta su bloque de reglas, y reinstala los comandos desde el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o con instalar.py

### Comprobación

Pruebas de Python de Mover_proyecto (153) y de las herramientas de sesión (141); probar-mover.ps1 13 de 13 en pwsh y en powershell.exe; parser y PSScriptAnalyzer sin hallazgos en el módulo cambiado; comprobar_kit.py sin problemas. No observado: el uso de las marcas nuevas por una IA en un proyecto real, ni la línea de avance de la revisión de rutas en la ventana del instalador

## [3.17.0] - 2026-11-04

Por qué MENOR: Agrega el gancho de aviso de largo de conversación para Claude Code (MK-171) y reúne las herramientas y correcciones sin publicar (MK-172 a MK-174); ninguna cambia una regla del núcleo

### Agregado

- Gancho `UserPromptSubmit` que avisa cuando una conversación de Claude Code pasa de 150k tokens de contexto y no escribe nada antes (`aviso_conversacion.py`, con ejemplo de configuración y pruebas) ([MK-171](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- El flujo de GitHub corre también las pruebas de los adaptadores de Claude Code y de los comandos (RK-123) y `/kit-cierre` suma una línea con el total de tokens del proyecto, sin las horas (RK-80) ([MK-174](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- Horas y tokens por proyecto ya no cuentan dos veces las sesiones que copió la mudanza de carpetas ni dejan un proyecto en dos filas (MK-173, RK-119) ([MK-173](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Siete defectos de herramientas y documentos hallados por una revisión externa: el registro de unidades ya no depende de frases fijas de la memoria, cinco herramientas deciden la codificación de salida por la del flujo, el reconocimiento de versión acepta «Kit Universal X.Y.Z», el manual y el README dicen lo vigente, y el comprobador cruza la cabecera de versión del manual ([MK-172](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Pruebas de Python de todas las carpetas en verde, comprobar_kit.py sin problemas y CI en verde en Ubuntu y Windows

## [3.16.0] - 2026-11-04

Por qué MENOR: El tope del estado vigente de la memoria sube de unos 4 KB a unos 8 KB y el reemplazo avisa de lo que sale sin lugar en otro documento (MK-169, DK-046), cambio de una regla del núcleo; con él salen la mudanza que recalcula los enlaces relativos y no se da por completa con restos de la ruta antigua (MK-168).

### Cambiado

- El tope del estado vigente de la memoria sube de unos 4 KB a unos 8 KB, y `sesion.py estado` avisa de los identificadores y las marcas de pendiente que salen del estado sin tener lugar en otro documento (DK-046) ([MK-169](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- La mudanza de carpetas recalcula los enlaces relativos que rompe y no se da por completa con restos de la ruta antigua; orden `restos_de_ruta.py` para auditar o reparar una mudanza ya hecha ([MK-168](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

137 pruebas de las herramientas de sesión, 56 del verificador de proyecto y 141 del módulo de mudanza; comprobar_kit.py sin problemas; probar-mover.ps1 11 de 11 en PowerShell 7 y en Windows PowerShell 5.1; CI en verde en Ubuntu y Windows.

## [3.15.0] - 2026-11-04

Por qué MENOR: Con un registro histórico dividido, si lo encontrado no basta se abre el tramo que falta o se dice qué no se leyó (MK-165, RK-63), cambio de una regla del núcleo; con él salen la lectura comprobada en recibir y revisar (MK-163), el aviso de versiones del verificador (MK-164) y el registro de proyectos para probar (MK-166).

### Agregado

- Registro interno de los proyectos para probar los comandos (MK-166) ([MK-166](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El verificador de proyecto avisa si un documento de la raíz declara una versión distinta de la del estado vigente de la memoria (MK-164, RK-94 en parte) ([MK-164](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py cobertura` comprueba también `recibir` y `revisar`, con el mínimo de arrancar en el proyecto; los dos comandos lo ejecutan antes de informar (MK-163, RK-100) ([MK-163](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Con un registro histórico dividido, si lo encontrado no basta se abre el tramo que falta o se dice qué no se leyó, en vez de responder como si estuviera completo (MK-165, RK-63; núcleo, va en una versión MENOR) ([MK-165](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit pueden seguir como están. Para recibir la regla nueva del registro dividido, ejecutar /kit-adoptar; para los comandos modificados, volver a ejecutar el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o instalar.py.

### Comprobación

Comprobador de coherencia y pruebas de Python de todas las carpetas, como el flujo de GitHub, en Windows y Ubuntu. No comprobado: que una IA siga la regla nueva del registro dividido ni el aviso de versiones con un proyecto real.

## [3.14.0] - 2026-11-04

Por qué MENOR: El estado vigente de la memoria distingue lo comprobado de lo que no (marcas de certeza y de vencimiento), y la mudanza de carpetas lleva solo lo elegido, reescribe lo del equipo y ya no se bloquea por la carpeta de origen (MK-159 a MK-162).

### Agregado

- Marcas en el estado vigente de la memoria: `[INFERIDO]`, `[INCOMPLETO]`, `[PREVISTO]` y `[vence AAAA-MM-DD]`; `sesion.py retomar` las lista y el verificador de proyecto avisa los datos vencidos (MK-162, RK-69) ([MK-162](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La mudanza de carpetas puede llevar solo algunos proyectos (`--solo`, `--listar-json`) y la pestaña «Mover carpeta» deja elegir cuáles, con las rutas reescritas proyecto por proyecto y no por prefijo (MK-161, RK-105) ([MK-161](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Pestaña «Mover carpeta» en el instalador, que comprueba qué carpetas están en uso y mueve todo lo que hay dentro de una carpeta a otra con las rutas de los proyectos al día (MK-157, RK-102) ([MK-157](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- La mudanza de carpetas reescribe la ruta del kit de `~/.claude/CLAUDE.md` y las claves de proyecto de `~/.claude.json`, con respaldo, en vez de solo avisar (MK-160, RK-106) ([MK-160](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La mudanza de carpetas copia, verifica archivo por archivo (SHA-256) y deja el original intacto; borrarlo es un paso aparte y solo si no cambió, y todo queda en un registro por mudanza (MK-158, DK-044) ([MK-158](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- La mudanza de carpetas ya no se bloquea porque la carpeta de origen esté en uso al copiar (solo avisa; al borrar el original sí lo exige antes de borrar nada), reescribe las rutas de «Actualizar accesos.cmd» y «Horas por proyecto.cmd» del escritorio y la ventana dice si está lista y por qué (MK-159, C-34) ([MK-159](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El recorrido de proyectos sin Git del reparador de rutas ya no entra en enlaces ni uniones (MK-158)
- El borrado de árboles de la mudanza deja a las carpetas el permiso de entrar al quitar la protección de escritura; lo destapó Linux en el flujo de GitHub (MK-158) ([MK-158](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

/kit-adoptar actualiza la línea de reglas del proyecto sobre las marcas del estado vigente; para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o instalar.py. Sin marcas, el proyecto sigue como está: son opcionales y nada falla por no usarlas.

### Comprobación

Pruebas de Python de todas las carpetas y las siete suites del instalador en Windows PowerShell 5.1 y en PowerShell 7, sin fallos; comprobar_kit.py sin problemas. No se observó el uso de las marcas por una IA en un proyecto real.

## [3.13.1] - 2026-11-04

Por qué PARCHE: Corrige el valor de una regla publicada horas antes: el umbral para dividir un registro histórico queda en unos 200 KB y no en 150, sin agregar obligaciones (DK-043).

### Corregido

- El umbral para dividir un registro histórico queda en unos 200 KB y no en 150: hay registros de 190 KB en uso y no hay evidencia de que dividirlos ahorre contexto (MK-156, DK-043) ([MK-156](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Pruebas automáticas de todas las herramientas en verde, comprobador de coherencia en 0 problemas y flujo de GitHub en Windows y Linux; el ahorro de dividir un registro de 190 KB sigue sin medirse.

## [3.13.0] - 2026-11-04

Por qué MENOR: Cambia una regla del núcleo: un registro histórico solo se divide a partir de unos 150 KB, porque a 66 KB dividir no ahorró contexto (DK-041).

### Agregado

- Herramienta para mover una carpeta que agrupa proyectos y rehacer todo lo que dependía de su ruta, con simulación previa (MK-155, RK-101) ([MK-155](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El comprobador de coherencia y las pruebas de Python corren en GitHub Actions en cada solicitud de revisión (DK-040, MK-153) ([MK-153](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El lanzador de pruebas pasa argumentos al comando, y los cuatro comandos que faltaban se observaron sobre copias de proyectos (caso C-33) (MK-152) ([MK-152](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Herramientas del banco de pruebas para copiar un proyecto con fidelidad y lanzar una prueba sin intervención, con su limpieza (MK-151) ([MK-151](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El verificador de proyecto avisa de carpetas y archivos con nombre de credenciales que Git versiona o no ignora, y `sesion.py retomar` dice hace cuántos días hay cambios sin guardar (MK-150) ([MK-150](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- El umbral para dividir un registro histórico sube de unos 60 a unos 150 KB: por debajo, dividir no ahorró contexto y arriesgaba perderlo (MK-154, DK-041) ([MK-154](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- README, manual y guías describen la lectura comprobada, el cierre seguro y la reactivación parcial, y separan lo probado sobre copias del uso real (MK-147) ([MK-147](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- El reparador de rutas reescribe los scripts de módulos de JavaScript y avisa de los textos con una extensión que no reconoce (MK-153)
- `dividir_registro.py` compara rutas resueltas y `mover_proyecto.py` rotula bien las rutas de macOS y Linux; los dos fallos los destapó la primera corrida del flujo de GitHub (MK-153) ([MK-153](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `--permitir-escritura` del lanzador de pruebas ahora permite Edit y Write; antes solo quitaba su negación y en modo `dontAsk` no escribían (MK-152) ([MK-152](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-retomar` no ejecuta scripts ni pruebas del proyecto sin preguntar, y la cobertura reconoce las lecturas condicionadas a la tarea (MK-149) ([MK-149](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La cobertura toma la lectura que manda un AGENTS.md sin sección de inicio y describe mejor una memoria con otro nombre (MK-148) ([MK-148](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `estado` sigue el formato de la historia del proyecto (índice numerado, encabezados de nivel 3, título y fecha) y `/kit-reactivar` escribe la línea de estado con los cuatro valores del kit (MK-146) ([MK-146](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La cobertura lee los enlaces con espacios entre ángulos, el formato del kit para esas rutas (MK-145) ([MK-145](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La cobertura reconoce lecturas «cuando sean pertinentes» y exige entera una memoria sin apartado «Estado vigente» (MK-144) ([MK-144](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Bitácora en lista, sesión sin cambios (`cierre --sin-cambios`), cierre con pendientes (`CIERRE_PENDIENTE`) y memoria con otro nombre en la cobertura (MK-143) ([MK-143](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Pruebas automáticas de todas las herramientas en verde y en Windows y Linux en GitHub Actions, comprobador de coherencia en 0 problemas, reparador de rutas probado sobre copias de nueve proyectos reales y simulación de la mudanza real de la carpeta de proyectos; el ahorro de dividir registros de 176 y 190 KB sigue sin medirse.

## [3.12.0] - 2026-11-03

Por qué MENOR: Retomar sin el contexto completo fue un fallo crítico observado (C-24): la lectura que decide cómo seguir se lee entera, se declara y se comprueba por código, y la plantilla breve recibe las reglas del bloque que le faltaban.

### Agregado

- La plantilla breve trae las catorce reglas del bloque del componente 05 que le faltaban (MK-141) ([MK-141](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Lectura comprobada: manifiesto `lecturas.json` y `sesion.py cobertura`, que compara lo que un comando exige leer con lo que la sesión abrió (MK-141) ([MK-141](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Marca de cierre en curso: `sesion.py cierre --iniciar`, y `retomar` avisa de un cierre interrumpido (MK-137) ([MK-137](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Detector de repeticiones en el comprobador del kit (`--repeticiones`), como aviso (MK-136) ([MK-136](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- Al iniciar, retomar o adoptar se lee entero lo que decide cómo seguir, se declara y se comprueba; una herramienta no reemplaza una lectura y una comprobación posible se hace (MK-141, DK-038) ([MK-141](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `/kit-adoptar` lee completo el bloque de reglas y avisa que el comparador no ve lo que la plantilla breve no trae (MK-140) ([MK-140](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-retomar` exige leer los documentos de la sección de inicio y declarar «Leído» y «No leído»; `sesion.py retomar` los lista (MK-139) ([MK-139](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Repetir el cierre ya no duplica la historia ni la bitácora (MK-138) ([MK-138](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que siguen el kit adoptan la 3.12.0 con /kit-adoptar: suma a su AGENTS.md la lectura entera de lo que decide cómo seguir, la regla de comprobar lo que se puede comprobar y las reglas de la plantilla breve que faltaban. Para recibir los comandos, ejecuta de nuevo el instalador del kit o instalar.py.

### Comprobación

111 pruebas de las herramientas de sesión, pruebas del instalador, del verificador y del mantenimiento, comprobador en 0 problemas, y dos /kit-retomar sin intervención sobre copias con cobertura completa y 8 de 8 preguntas de control (C-25).

## [3.11.0] - 2026-11-03

Por qué MENOR: el bloque de reglas del componente 05 queda completo y sin secciones que lo repitan, y el arranque de un proyecto queda en un solo lugar, el iniciador, con una lectura más corta.

### Agregado

- `leer_seccion.py`, que entrega solo la sección pedida de un documento; `comparar_reglas.py`, que al adoptar dice qué reglas del proyecto están al día con la plantilla breve y trae solo los cambios del kit entre versiones; y `consumo_por_proyecto.py --actual`, que mide la conversación en curso ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py estado`, que reemplaza el estado vigente de la memoria y pasa el anterior a su historia sin que la IA la lea, y `sesion.py bloqueo`, que coloca la regla de escritura de la pausa ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `consumo_por_proyecto.py`, en el adaptador de Claude Code: tokens por proyecto, por sesión y por comando del kit, leídos de los registros de la aplicación; es el instrumento para medir un comando antes y después de cambiarlo ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `unidad.py`, herramienta del mantenimiento que registra una unidad de trabajo en todos sus lugares y publica una versión, comprobando el resultado y restaurando todo si algo queda mal ([MK-132](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `sesion.py ubicacion`, `retomar` y `cierre`, en las herramientas de sesión: detectan por código que un proyecto cambió de carpeta, entregan la lectura mecánica para abrir una sesión y verifican el cierre ([MK-131](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `mover_proyecto.py`: una herramienta opcional que reescribe por código las rutas absolutas escritas en los archivos de un proyecto al moverlo de carpeta, con simulación primero ([MK-130](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- `/kit-adoptar`, `/kit-iniciar` y `/kit-recibir` leen por secciones y `/kit-adoptar` usa el comparador de reglas; `/kit-cierre` informa el consumo de la sesión ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Un solo arranque: el iniciador 00 recibe lo que solo traía el prompt 01, que ahora remite a él, y una recepción nueva lee los componentes 02 a 06 y 08 y tres secciones del 07, sin el README; métodos, módulos y comandos remiten a su lugar único en vez de repetir reglas ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El bloque de reglas del componente 05 queda completo: recibe las reglas que solo estaban en sus secciones previas, que salen, y una regla de primera respuesta que también entra a la plantilla breve ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-135](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-cierre`, `/kit-pausar` y `/kit-reactivar` escriben el estado y el bloqueo con esas órdenes; `/kit-adoptar` y `/kit-recibir` comprueban la carpeta con la primera línea del reconocimiento, que ahora dice si es la de un solo proyecto ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-retomar` ejecuta primero la lectura mecánica y avisa si el proyecto cambió de carpeta; `/kit-cierre` verifica el cierre con una herramienta en vez de a mano ([MK-131](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- `sesion.py retomar` y `cierre` buscan la memoria en la que nombra la línea de estado; antes solo reconocían `MEMORIA_PERSISTENTE.md` y no hallaban una con otro nombre ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)) ([MK-134](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El índice de la historia del kit recoge las entradas de la sesión, que no estaban, y el comprobador de coherencia verifica ahora que cada entrada del tramo reciente tenga su línea; el CHANGELOG llama «PARCHE» al nivel de versión, como el kit ([MK-132](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Un proyecto que ya sigue el kit puede sumar a su AGENTS.md la línea nueva de «Inicio de cada sesión» de la plantilla breve, sobre la primera respuesta; /kit-adoptar la propone con el comparador de reglas. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit o instalar.py.

### Comprobación

pruebas automáticas de todas las herramientas en verde con Python 3.14, comprobador de coherencia sin problemas y comandos reinstalados para Claude Code, Codex y OpenCode; la lectura más corta se midió por tamaño en disco, no en una sesión real

## [3.10.2] - 2026-11-03

Por qué PARCHE: se agregan herramientas opcionales y se ajustan comandos y documentos, sin una regla nueva en el núcleo.

### Agregado

- `reconocer_proyecto.py`, en el verificador de proyecto: un informe previo por código, de unos 4 a 10 KB, que `/kit-adoptar`, `/kit-recibir` y `/kit-revisar` leen antes que nada para decidir qué leer entero ([MK-128](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Verificador de proyecto, una herramienta opcional que comprueba sin IA y solo en lectura la línea de estado, el tamaño de la memoria y de los registros, los secretos y los enlaces de un proyecto ([MK-123](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Herramientas de sesión, una herramienta opcional que escribe la línea de la bitácora con la fecha y la hora leídas del reloj del equipo ([MK-125](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `dividir_registro.py`, en las herramientas de sesión: aplica la regla 8 en código y comprueba la lectura de cada tramo antes de reemplazar el original ([MK-126](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- El README, el manual y la guía de comandos dicen cómo se invocan los comandos en Codex, con `$`, según su documentación y sin observar ([MK-124](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- `/kit-adoptar`, `/kit-recibir` y `/kit-revisar` ejecutan primero el reconocimiento por código y lo leen antes que nada; el verificador de proyecto trata como aviso los enlaces rotos de las carpetas históricas ([MK-128](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- Los perfiles de aplicación suman una observación en Claude Code 2.1.296, el tope de 32 KiB de `AGENTS.md` en Codex y lo leído de la documentación de OpenCode ([MK-127](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-cierre` escribe la línea de la bitácora con la herramienta de sesión y no a mano, con la hora del reloj del equipo; si no hay Python, la escribe con la hora consultada, como antes ([MK-125](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Los proyectos que ya siguen el kit no necesitan cambiar nada. Para recibir los comandos modificados, ejecuta de nuevo el instalador del kit (pestaña Mantenimiento, «Reinstalar los comandos») o `instalar.py`.

### Comprobación

Comprobador de coherencia sin problemas en 116 documentos; 17 pruebas del comprobador, 36 del verificador y el reconocimiento, 31 de las herramientas de sesión y 26 de `instalar.py`, sin fallos. El reconocimiento se ejecutó, en solo lectura, sobre seis proyectos reales. No se ha medido cuántos tokens ahorra ni se han usado los comandos modificados en una adopción real. Detalle en el [registro de mejoras, MK-129](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-129--versión-3102-publica-las-herramientas-y-los-ajustes-acumulados-desde-la-3101--2026-11-03). Autoría: Claude, por indicación de Felipe.

## [3.10.1] - 2026-11-03

Por qué PARCHE: se corrige una plantilla y se aclaran reglas de ahorro de contexto, sin una regla nueva en el núcleo.

### Agregado

- Procedimiento para medir un comando en un proyecto real, en la regla 7 de `AHORRO_DE_CONTEXTO.md` ([MK-117](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

- Comprobador de coherencia del kit y banco de pruebas de los comandos, herramientas del mantenimiento ([MK-119](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Cambiado

- El README dice quién lee cada parte del kit, y el manual suma un «por dónde empezar», la división de registros grandes y lo que revisa `/kit-adoptar` en las reglas del proyecto. El comprobador de coherencia verifica que el README y el manual nombren los comandos que existen ([MK-121](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `CONTRIBUTING.md` y `AGENTS.md` recogen la historia dividida, las herramientas y el banco de pruebas ([MK-120](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- `/kit-adoptar` busca en el archivo de reglas un marcador sin resolver, como el de la ruta del kit, y propone reemplazarlo ([MK-119](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).
- La regla 8 de `AHORRO_DE_CONTEXTO.md` dice qué pasa con los enlaces relativos cuando los tramos quedan en una subcarpeta y que un corte congelado no se toca ([MK-118](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Corregido

- La plantilla breve 11 ya no escribe `[RUTA_DEL_KIT]` en la línea de ahorro de contexto, en línea con la regla de la 3.5.0 ([MK-118](Mantenimiento/REGISTRO_MEJORAS_KIT.md)).

### Para adoptarla

Un proyecto que adoptó el kit con la plantilla breve 11 anterior puede tener `[RUTA_DEL_KIT]` escrito en la línea de ahorro de contexto de su archivo de reglas: `/kit-adoptar` lo busca y propone reemplazarlo por la redacción vigente. Un proyecto sin ese marcador no necesita cambiar nada.

### Comprobación

Comprobador de coherencia sin problemas en 113 documentos, con sus 13 pruebas; 26 pruebas de `instalar.py` sin fallos. No se observó la línea nueva de `/kit-adoptar` en un proyecto real. Detalle en el [registro de mejoras, MK-122](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-122--versión-3101-publica-lo-acumulado-desde-la-3100--2026-11-03). Autoría: Claude, por indicación de Felipe.

## [3.10.0] - 2026-11-02

Por qué MENOR: se agrega una regla al núcleo.

### Agregado

- Regla de ser propositivo en el bloque de reglas y la plantilla breve: al terminar una unidad de trabajo, la IA revisa qué otras partes debían moverse con ella y qué brechas vio, las presenta juntas, numeradas y con su fundamento, sin esperar a que el responsable las pida, y agrupa lo que va junto en una sola entrega. Proponer no es ejecutar. Reemplaza la regla anterior, que solo pedía proponer mejoras sin ejecutarlas.
- `/kit-cierre` deja entre los pendientes las mejoras conexas que se vieron y no se hicieron, para que la próxima sesión las proponga.

### Cambiado

- Reglas del mantenimiento del kit: una versión se publica al cerrar la unidad o la sesión y no por cada cambio, acumulando lo intermedio en «Sin publicar»; y antes de integrar un cambio al núcleo se revisa qué más debe moverse con él. No afecta a los proyectos.

### Para adoptarla

`/kit-adoptar` actualiza la línea del bloque de reglas del proyecto. Nada más cambia.

### Comprobación

Enlaces sin rotos y pruebas de `instalar.py` sin fallos. No se observó en una sesión de un proyecto real: se verá si, al terminar una unidad, la IA presenta propuestas conexas sin que se las pidan. Detalle en el [registro de mejoras, MK-116](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-116--versión-3100-el-kit-pide-proponer-por-iniciativa-y-agrupar--2026-11-02). Autoría: Claude, por indicación de Felipe.

## [3.9.0] - 2026-11-02

Por qué MENOR: se agrega una regla al núcleo y una variante a una plantilla.

### Agregado

- Variante documental del CHANGELOG de un proyecto: es el registro de cambios del proyecto, con la estructura de Keep a Changelog, tipos adaptados (Agregado, Cambiado, Corregido, Retirado) y cada línea nombrando el documento o tema que cambió. Está en la plantilla [13_CHANGELOG.md](Recursos/Plantillas/13_CHANGELOG.md), que trae además cómo volver atrás con Git.
- Etiqueta de Git por entrega en los proyectos con CHANGELOG: la IA la propone al cerrar una entrega y no la crea ni la sube sin autorización. La cita la entrada y permite recuperar un documento tal como estaba. Está en el bloque de reglas, la plantilla breve 11, `/kit-cierre`, `/kit-adoptar`, `/kit-iniciar` y el manual.

### Para adoptarla

`/kit-adoptar` propone la variante que corresponde al proyecto, para las entradas nuevas, y no reescribe lo ya escrito. Un proyecto sin versiones ni entregas no está obligado a tener CHANGELOG ni etiquetas.

### Comprobación

El comando para recuperar un documento desde una etiqueta se probó en un repositorio de prueba. Enlaces sin rotos y pruebas de `instalar.py` sin fallos. No se observó en un proyecto real. Detalle en el [registro de mejoras, MK-115](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-115--versión-390-changelog-documental-y-etiquetas-de-entrega--2026-11-02). Autoría: Claude, por indicación de Felipe.

## [3.8.0] - 2026-11-02

Por qué MENOR: se agrega una regla al núcleo y una plantilla.

### Agregado

- Formato del CHANGELOG de un proyecto: Keep a Changelog 1.1.0, con una entrada por versión o entrega, la más reciente primero, con fecha, agrupada por tipo y sin volcados de commits. Está en el bloque de reglas del componente 05, en la plantilla breve 11, en el árbol del componente 03 y en la plantilla nueva [13_CHANGELOG.md](Recursos/Plantillas/13_CHANGELOG.md), con las reglas para escribirlo. `/kit-iniciar` y el iniciador la usan en un proyecto con versiones o entregas.
- `/kit-adoptar` propone ese formato para las entradas nuevas de un proyecto que tiene otro, o que no tiene CHANGELOG y lo necesita.

### Para adoptarla

`/kit-adoptar` actualiza la línea del bloque de reglas y propone el formato como cambio aparte, que el responsable acepta o no. Lo ya escrito en el CHANGELOG del proyecto no se reescribe ni se borra. Un proyecto sin versiones ni entregas no está obligado a tener CHANGELOG.

### Comprobación

Enlaces sin rotos; pruebas de `instalar.py` sin fallos. No se observó en un proyecto real. Detalle en el [registro de mejoras, MK-114](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-114--versión-380-formato-del-changelog-de-los-proyectos--2026-11-02). Autoría: Claude, por indicación de Felipe.

## [3.7.0] - 2026-11-02

Por qué MENOR: se agrega una regla al núcleo.

### Agregado

- Un registro histórico de un proyecto (historia de la memoria, decisiones, changelog o bitácora) no se resume ni se recorta para que pese menos: cuando pasa de unos 60 KB se divide en un índice de una línea por entrada y tramos con el texto sin cambios, y desde entonces se busca en él en vez de leerlo entero. Está en el bloque de reglas del componente 05, la plantilla breve 11 y el componente 04; el procedimiento y su comprobación, en la regla 8 de `AHORRO_DE_CONTEXTO.md`. `/kit-adoptar` propone la división cuando encuentra un registro así.

### Cambiado

- Este CHANGELOG sigue Keep a Changelog. Lo anterior a la 2.6.0 y las líneas de unidades sin cambio de versión se trasladaron sin cambios a [cambios anteriores](Documentos/CHANGELOG_ANTERIOR.md); el registro de mejoras del kit ya estaba dividido de la misma forma (MK-111).

### Para adoptarla

`/kit-adoptar` actualiza la línea de ahorro de contexto del bloque de reglas del proyecto y, si algún registro histórico pasa de unos 60 KB, propone dividirlo, como cambio aparte que el responsable acepta o no. Nada más cambia.

### Comprobación

Cada sección del CHANGELOG anterior está, completa y una sola vez, en este archivo o en el de cambios anteriores; enlaces sin rotos; pruebas de `instalar.py` sin fallos. La regla nueva no se ha observado en un proyecto real. Detalle en el [registro de mejoras, MK-113](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-113--versión-370-registros-que-crecen-en-índice-y-tramos-y-changelog-según-keep-a-changelog--2026-11-02). Autoría: Claude, por indicación de Felipe.

## 2026-11-02 — v3.6.1 — iniciador al día y lectura según el tamaño en todo el núcleo

Por qué PARCHE. Según la regla de numeración de CONTRIBUTING, se corrige una contradicción entre reglas del núcleo sin agregar obligaciones: el iniciador, el componente 01, el README de `01_Inicio_Universal/` y el método general mandaban leer los componentes 01 a 08 «íntegros», y el bloque de reglas pide desde la 3.4.0 leer según el tamaño.

Qué cambia. Los cuatro documentos remiten a la lectura según el tamaño. El iniciador se reescribe en pasos numerados para la IA y recoge lo que ya era regla en otros lugares: Git como requisito (3.6.0), la ubicación del kit en `.kit-universal/ruta.txt` (3.5.0), la carpeta de un solo proyecto (C-17), la plantilla breve de `AGENTS.md` y el `CLAUDE.md` de respaldo, y la memoria con estado vigente. Detalle en el [registro de mejoras, MK-112](Mantenimiento/Registro_mejoras/MK-111_y_siguientes.md#mk-112--versión-361-iniciador-al-día-y-lectura-según-el-tamaño-en-el-núcleo--2026-11-02).

Qué se conserva. Todas las reglas del iniciador anterior, el nombre del archivo y su bloque para copiar, que `/kit-iniciar` sigue aplicando.

Qué hace un proyecto que la adopta. Nada obligatorio: el iniciador solo se usa al empezar un proyecto, y el bloque de reglas no cambia.

Cómo se comprobó y límites. Contraste regla por regla con el iniciador anterior y enlaces sin rotos. No se observó en un proyecto real: `/kit-iniciar` sigue sin uso (RK-07). Autoría: Claude, por indicación de Felipe.

## 2026-10-27 — v3.6.0 — Git como requisito y revisión editorial de los documentos para personas

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se cambian reglas del núcleo: Git pasa de recomendado a requisito, y el bloque de reglas pide la revisión editorial en todo documento que lee una persona.

Qué cambia. Git local es requisito del kit (componentes 03, 04, 05, 07 y 08, plantilla 11, manual, instalador); si falta, la IA lo resuelve en el momento con autorización, con el instalador del kit o instalándolo ella misma, e inicializa el repositorio; solo si el responsable lo posterga queda como pendiente (DK-031 y DK-032). El método de narrativa distingue los documentos para personas de los que lee la IA y trae un proceso de revisión editorial con diez criterios. Comando nuevo `/kit-redactar`; `/kit-informe` remite a ese proceso. `/kit-retomar` propone cómo seguir y con qué nivel de modelo. Detalle en el [registro de mejoras, MK-099](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-099--versión-360-git-como-requisito-revisión-editorial-y-kit-retomar-que-propone--2026-10-27).

Qué se conserva. Todo lo de 3.5.0. Un proyecto cuyo responsable posterga Git sigue funcionando, con el pendiente anotado.

Qué hace un proyecto que la adopta. `/kit-adoptar` actualiza las líneas de Git y de revisión editorial del bloque de reglas y, si el proyecto no tiene Git, ofrece resolverlo antes de escribir. Los comandos se toman reinstalándolos.

Cómo se comprobó y límites. Pruebas de `instalar.py` y del instalador en PowerShell 7; en 5.1, dos casos de tildes que ya fallaban antes. No se observó en un proyecto real. Autoría: Claude, por indicación de Felipe.

## 2026-10-26 — v3.5.0 — el proyecto remite a la ubicación del kit en vez de escribirla

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, cambia lo que un proyecto debe tener: la línea «Metodología» de su archivo de reglas ya no lleva la ruta del kit.

Qué cambia. La plantilla breve y el componente 05 piden referenciar el kit por su nombre y sin ruta, y remiten a `.kit-universal/ruta.txt`, dentro de la carpeta personal del usuario. El instalador de los comandos escribe ese archivo con la ubicación del kit en cada equipo. Motivo y evidencia en el [registro de mejoras, MK-091](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-091--ubicación-del-kit-portable-y-vs-code-en-el-instalador--2026-10-26).

Qué se conserva. Todo lo de 3.4.0. Los comandos ya resolvían la ruta al instalarse y siguen igual.

Qué hace un proyecto que la adopta. `/kit-adoptar` sustituye la ruta escrita por la referencia sin ruta; en cada equipo basta haber ejecutado el instalador de los comandos una vez. Un proyecto que conserva su ruta sigue funcionando en el equipo donde se escribió.

Cómo se comprobó y límites. 25 pruebas del instalador de comandos; contraste de versión con `git grep`. No se vio funcionar en un proyecto ni en un segundo equipo; OpenCode y Codex leen la misma carpeta de comandos, pero no se probó que lean `ruta.txt`. Autoría: Claude, por indicación de Felipe.

## 2026-10-26 — v3.4.0 — ahorro de contexto en el bloque de reglas

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agrega una regla al núcleo: el bloque de reglas ahora pide cuidar el contexto de la conversación.

Qué cambia. El bloque de reglas del componente 05 y la plantilla breve suman una regla: una sesión, una tarea; mirar el tamaño de un documento antes de leerlo (hasta unos 20 KB entero si hace falta, más grande por secciones); y avisar en una línea, sin cerrar por cuenta propia, cuándo conviene guardar el estado y seguir en una conversación nueva. El detalle sigue en `AHORRO_DE_CONTEXTO.md` de los adaptadores. Motivo y evidencia en el [registro de mejoras, MK-090](Mantenimiento/Registro_mejoras/MK-090_a_MK-110.md#mk-090--ahorro-de-contexto-en-el-bloque-de-reglas--2026-10-26).

Qué se conserva. Todo lo de 3.3.2. No se recortó ninguna regla.

Qué hace un proyecto que la adopta. `/kit-adoptar` suma la regla a su archivo de reglas; no reorganiza nada.

Cómo se comprobó y límites. Contraste de versión en los documentos vigentes con `git grep`. La regla no se ha visto funcionar en un proyecto; no se midió su costo con `/context`, solo el tamaño en bytes (unos 500 bytes en cada plantilla). Autoría: Claude, por indicación de Felipe.

## 2026-10-20 — v3.3.2 — GitHub como un servicio remoto entre otros

Por qué PARCHE. Según la regla de numeración de CONTRIBUTING, se corrige texto del núcleo que nombraba GitHub como si fuera el único servicio remoto, sin agregar obligaciones.

Qué cambia. El componente 03, el bloque de reglas, el método de narrativa, el índice de módulos y el manual hablan de un repositorio remoto, como GitHub o GitLab. El manual aclara que Git funciona en el equipo, sin cuenta ni internet.

Qué se conserva. Todo lo de 3.3.1.

Qué hace un proyecto que la adopta. Nada obligatorio; se toma en la siguiente adopción.

Cómo se comprobó y límites. Enlaces locales; ninguna sección enlazaba el título que cambió. Decisión DK-024. Autoría: Claude, por indicación humana.

## 2026-10-20 — v3.3.1 — el kit requiere una IA con acceso a archivos; manual común

Por qué PARCHE. Según la regla de numeración de CONTRIBUTING, se corrige texto del núcleo que contradecía la decisión DK-022 sobre el alcance del kit, sin agregar obligaciones.

Qué cambia.

- Iniciador y componente 05: se retira el uso del kit pegado en un chat que no lee archivos. El iniciador declara que el kit requiere una IA que lea y escriba los archivos del proyecto.
- README: el requisito va al comienzo, con las tres aplicaciones que tendrán guía: Claude Code, ChatGPT Codex y OpenCode.
- Módulo de migración y README: se quita el caso de llevar un proyecto a una aplicación sin acceso al disco, que no venía de un uso real. Ninguna sección del anexo servía solo a ese caso.
- Manual de usuario reescrito, independiente de la aplicación: qué es el kit y qué se necesita, qué queda en la carpeta de un proyecto, el ciclo de un proyecto con cómo se hace cada paso en Claude Code y con palabras propias, cómo pedir y cómo revisar, organización y nombres, modelos y un glosario.

Qué se conserva. Todo lo de 3.3.0. Ninguna regla del bloque cambia.

Qué hace un proyecto que la adopta. Nada obligatorio; se toma en la siguiente adopción.

Cómo se comprobó y límites. Enlaces locales y revisión automática de redacción del manual, que pasó de 17 hallazgos a 2, ambos deliberados. Los pedidos con palabras propias y las aplicaciones ChatGPT Codex y OpenCode no se han probado con el kit. Autoría: Claude, por indicación humana.

## 2026-10-20 — v3.3.0 — convención de nombres de archivos y carpetas

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agrega una regla al bloque del núcleo sin obligar a reorganizar un proyecto.

Qué cambia.

- Componente 03: lo nuevo lleva nombre natural, con espacios, en todo lo que lee una persona, incluidos carpetas y documentos de trabajo. Llevan tildes y ñ, con la advertencia de que algunos sistemas antiguos de correo o ZIP los alteran. Nombre técnico, sin espacios, tildes ni ñ, solo donde rompen algo: archivos que una aplicación o el kit buscan por nombre exacto, código y scripts, lo que se publica en la web o se sube por FTP, y lo que un comando usa por ruta. Los enlaces Markdown a rutas con espacios van entre ángulos, y en proyectos con Git se recomienda `core.quotepath` en `false`.
- El árbol de ejemplo del componente 03 y de los módulos cumple la convención: `Documentos/02 Diseño/`, `Entregables/`. Antes mezclaba cinco estilos. La bandeja de aportes pasa a `Documentos/00 Aportes del usuario/`.
- Bloque de reglas y plantilla breve: una línea con la convención.
- Plantilla 12 y `/kit-informe`: el entregable final con nombre natural y fecha.
- Comandos: las rutas que se completan van entre comillas; `/kit-adoptar` propone renombrar lo existente solo si el usuario lo pide.

Qué se conserva. Todo lo de 3.2.0. Los nombres que el kit o una aplicación buscan por nombre exacto no cambian, ni las carpetas del kit.

Qué hace un proyecto que la adopta. Actualizar su bloque de reglas o su plantilla breve. No renombra nada, salvo que el responsable lo pida al adoptar.

Cómo se comprobó y límites. Observación y criterio del responsable en el caso C-12: nombres con guion bajo y mayúsculas en todo, incluido un entregable para la gerencia, y un árbol del kit que enseñaba esa mezcla. Las tres herramientas de Python, de inventario, revisión de redacción y generación de PDF, se probaron con rutas y nombres con espacios, logo incluido. No se revisaron los scripts de PowerShell del núcleo recuperable. Las tildes y la ñ funcionaron en Git, en el generador y en ZIP con Windows PowerShell 5.1, PowerShell 7 y Python; no se probaron FTP, correo ni Mac. Autoría: Claude, por indicación humana.

## 2026-10-18 — v3.2.0 — redacción para terceros, mensajes mixtos, credenciales y avisos entre proyectos

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agregan reglas al bloque del núcleo sin obligar a reorganizar un proyecto.

Qué cambia.

- Bloque de reglas y plantilla breve: un mensaje que trae una instrucción nueva y una pregunta de opinión se trata entero como conversación; en proyectos que intervienen sistemas reales, credenciales en un archivo local fuera de Git, evidencia preservada antes de borrar y la autorización del responsable separada del modo de permisos; un hecho que cambia en un proyecto y que otro registra se avisa sin escribir en el otro.
- Componente 04: avisos entre proyectos relacionados, y la delegación no cambia los controles de la aplicación.
- Método de narrativa: control de redacción del documento completo antes de entregarlo a terceros, y una guía de informes según quién firma y quién lee. Método de control de colaboración: mensajes mixtos.
- Módulo recuperable: credenciales y controles en una intervención real; el anexo de respuesta a incidentes suma registros del servidor como paso urgente, la causa humana fuera del sistema, la revisión hacia afuera con SPF, DKIM y DMARC, y el endurecimiento.
- Recursos: plantilla 12 de informe ejecutivo; herramientas de revisión automática de redacción y de generación de PDF, con sus pruebas.

Qué se conserva. Todo lo de 3.1.0. Las reglas sobre preguntas laterales durante un trabajo ya autorizado no cambian.

Qué hace un proyecto que la adopta. Actualizar su bloque de reglas o su plantilla breve. Nada más es obligatorio.

Cómo se comprobó y límites. Todo viene de un solo caso, el C-12, el mismo que originó la 3.1.0, y de un solo tipo de sistema. Nada de él se copió al kit: ni nombres, ni identidad visual, ni cifras. Las dos herramientas tienen pruebas automáticas, y un PDF de prueba generado con la plantilla se revisó visualmente. Las reglas no se han observado en uso. Autoría: Claude, por indicación humana.

## 2026-10-18 — v3.1.0 — intervenciones, borrados y respuesta a incidentes

Por qué MENOR. Según la regla de numeración de CONTRIBUTING, se agrega una regla al núcleo, sobre la memoria en intervenciones, sin obligar a reorganizar un proyecto.

Qué cambia. Componente 04: en una intervención o un incidente, los pendientes operativos van al plan de la intervención y no a la memoria, y el tamaño del estado vigente se revisa al cerrar cada unidad; el bloque de reglas y la plantilla breve lo recogen. Módulo de instalación y mantenimiento recuperable: la vista previa de un borrado lista todo lo que arrastra, secuencias seguras para claves, respaldos y actualizaciones, y un anexo de respuesta a incidentes de seguridad. Adaptador de Claude Code: una delegación del proyecto no cambia el modo de permisos, y para intervenir sistemas remotos conviene el modo Manual, avisado al planificar; los comandos indican el atajo para cambiar de modelo solo en la sesión.

Qué se conserva. Todo lo de 3.0.0.

Qué hace un proyecto que la adopta. Nada obligatorio salvo que intervenga sistemas: entonces llevar sus pendientes operativos en un plan de intervención. Si usa la plantilla breve, actualizar su línea de memoria; si usa el bloque completo, actualizarlo.

Cómo se comprobó y límites. Observaciones del trabajo real en un proyecto de intervención sobre un sitio comprometido, caso C-12, contrastadas en solo lectura con sus archivos. Documentación oficial de permisos de Claude Code consultada el 2026-10-18. Las secuencias seguras y el anexo vienen de ese único caso y no se reprodujeron. Enlaces locales y pruebas. Autoría: Claude, por indicación humana.

## 2026-10-17 — v3.0.0 — memoria con estado vigente, registro mínimo y delegaciones

Por qué MAYOR. Según la regla de numeración de CONTRIBUTING, cambia la forma de llevar estado y memoria: un proyecto con memoria larga o con el estado repetido en muchos documentos tiene que reorganizarse para cumplirla.

Qué cambia.

- Componente 04: la memoria empieza con un único estado vigente, que se reemplaza en cada cambio, con un tamaño máximo propuesto de unos 4 KB; lo fechado pasa a un archivo de historia. Una tabla dice dónde se registra cada tipo de cambio: una decisión, en decisiones, en la memoria y en el documento afectado, y el changelog la enlaza; la cobertura, solo en cierres de fase y adopciones. Se quita la obligación de recorrer todos los documentos que repiten un dato. Las instrucciones humanas van en decisiones y el registro de fuentes queda para fuentes citables. Delegaciones amplias por tema, vigentes hasta nuevo aviso, con oferta, publicación, gasto y terceros reservados. Git local como forma recomendada de conservar el historial.
- Componente 05: el archivo de reglas lleva solo reglas y una línea de estado con estado y decisión; la versión del kit, las versiones de entregables y los cortes van en la memoria. El bloque de reglas recoge lo anterior y las etiquetas de clasificación solo en evidencia.
- Componentes 03, 07 y 08 y métodos de organización, narrativa, capacidades y control de colaboración, alineados.
- Método de investigación: consultas públicas de solo lectura, sin cuenta y en volumen bajo, que se detienen ante credenciales o bloqueos; los resúmenes hechos por otro modelo no son evidencia.
- Módulo de sitios web: trampas conocidas del navegador. Método común: la trampa de saltos de línea en Windows y un índice de las demás.
- Adaptador de Claude Code: comando nuevo `/kit-reactivar`; `/kit-retomar` solo abre la sesión y sugiere reactivar si encuentra una pausa; los demás comandos siguen estas reglas.

Qué se conserva. Las reglas de permisos, pausa, autoridad, aceptación y nivel de modelo no cambian de sentido. Los módulos de dominio, el de migración y las fichas no cambian.

Qué hace un proyecto que la adopta. Con `/kit-adoptar`: dejar la línea de estado con estado y decisión, y pasar a la memoria la versión del kit, las versiones de entregables y los cortes que lleve el archivo de reglas; separar el estado vigente de la memoria y pasar lo fechado a un archivo de historia. Proponer, sin obligación, mover a decisiones las instrucciones humanas que estén en fuentes, sustituir por enlaces el estado repetido y adoptar Git local.

Cómo se comprobó y límites. Las observaciones vienen del trabajo real en un proyecto con trabajo avanzado, contrastadas en solo lectura con sus archivos; caso C-11. Las trampas de verificación no las reprodujo el mantenimiento. Enlaces locales y pruebas del adaptador y del inventario. No observado: ninguna regla ni comando de esta versión en uso. Autoría: Claude, por indicación humana.

## 2026-10-14 — v2.7.0 — nivel de modelo según la tarea

Qué cambia. El componente 05 suma la sección «Nivel de modelo según la tarea», con tres niveles sin nombres de producto: el más capaz para leer un proyecto entero y decidir, el intermedio para procedimientos acotados y para cerrar una sesión, el rápido para consultar. El bloque de reglas y la plantilla breve suman una regla: la IA dice qué nivel conviene solo si el modelo en uso es de otro, pregunta si se cambia y no cambia por su cuenta; al terminar sugiere el del paso siguiente. El adaptador de Claude Code suma `MODELOS.md`, la única tabla con nombres de modelos y cómo cambiarlos, y cada comando declara su nivel. El manual suma una sección de recomendaciones con la tabla por tarea y tres hábitos para ahorrar sesiones; el README la enlaza en una línea. El README y el manual se reescribieron en prosa clara y con sus secciones ordenadas, sin cambiar ninguna otra regla.

Qué hace un proyecto que la adopta. Si usa la plantilla breve, sumar su línea nueva; si usa el bloque completo, actualizarlo. Nada más.

Cómo se comprobó y límites. Documentación oficial de Claude Code consultada el 2026-10-14. Una recepción de prueba con el modelo intermedio, caso C-10, que llevó la recepción al nivel más capaz. Enlaces locales y pruebas del adaptador y del inventario. No observado: los comandos con su aviso de nivel en una sesión real. Autoría: Claude, por indicación humana.

## 2026-10-13 — v2.6.0 — un solo bloque de reglas, línea de estado y traspasos fuera del núcleo

Qué cambia. Las reglas de trabajo, que estaban copiadas en el iniciador 00, dos veces en el componente 01, en el 05, en el 06 y en parte en un método, quedan en un único [bloque de reglas](Inicio/05_AGENTS_PLANTILLA.md); los iniciadores y prompts lo nombran y piden pegarlo cuando la IA no puede leer archivos. El archivo de reglas de cada proyecto lleva una línea de estado con el estado, la decisión que lo sustenta y la versión del kit: ese dato se escribe ahí y en la memoria, y los demás documentos enlazan. Adoptar una versión actualiza el bloque de reglas del proyecto y esa línea, sin añadir una sección por adopción. El contenido de traspasos sale del prompt de reanudación, del checklist 07, del método común y del manual, y pasa al módulo de migración 1.3.0, cuyo README queda como ruta corta, con un [anexo](Modulos/Migracion/ANEXO_COPIA_Y_COORDINACION.md), un checklist, una guía de usuario y el protocolo MIG-T en archivos propios. Los perfiles de aplicación pasan a `04_Recursos_Reutilizables/Adaptadores/`, versión 0.6. El árbol de referencia del componente 03 suma `docs/07-evidencias/` y `prototypes/`. Los comandos del adaptador siguen estas reglas.

Qué se conserva. Ninguna regla de permisos, autoridad, pausa, memoria, cobertura o aceptación cambia de sentido: cambia dónde está escrita y cuántas veces. El texto movido al módulo de migración se trasladó completo, sin recortes. Los métodos y módulos de dominio y las fichas 01 a 10 no cambian.

Qué hace un proyecto que la adopta. Añadir la línea de estado a su archivo de reglas y registrar la versión ahí y en su memoria. Nada más es obligatorio. Fundir secciones acumuladas de adopciones anteriores y sustituir por enlaces las repeticiones del estado son mejoras que `/kit-adoptar` propone por separado.

Cómo se comprobó y límites. Enlaces locales, bloques y codificación de toda la documentación; pruebas del instalador, del inventario y de horas; contraste de tamaño entre el texto retirado y el trasladado. Fundamento: revisión integral y decisiones del responsable del 2026-10-13; detalle en MK-055 del registro. No observado: ningún iniciador ni comando de esta versión se ha usado todavía en una sesión real, y el pegado del bloque en un chat sin archivos no se probó. Autoría: Claude, por indicación humana.

