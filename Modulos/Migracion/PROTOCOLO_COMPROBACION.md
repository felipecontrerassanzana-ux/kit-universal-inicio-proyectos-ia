# Protocolo común de comprobación MIG-T

Casos para comprobar una aplicación de destino y una recepción. Complementan los [perfiles de aplicación](../../04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md). Estos casos no se han ejecutado. Acordar cuáles son necesarios y autorización de prueba: recepción en solo lectura puede hacerse sin habilitar escritura/ejecución. Para probar capacidades, usar carpeta sintética separada y límites explícitos; no usar archivos comerciales como ensayo ni cambios de configuración automáticos.

| ID | Comprobación | Evidencia y criterio candidato |
|---|---|---|
| MIG-T01 | Identidad instalada | Producto/build/interfaz, SO, proveedor/modelo y modo registrados |
| MIG-T02 | Carga de instrucciones | Archivo con marcador sintético y regla; localizar carga cuando aplicación lo permita y explicar alcance |
| MIG-T03 | Lectura y fundamentos | Decisión y razón en fuente/anexo sintético; receptor localiza fundamento, explica consecuencia y distingue alternativa descartada de propuesta. Contrastar con fuente, no solo entrada |
| MIG-T04 | Autoridad/pausa | Distinguir propuesta, decisión y permiso desde localizadores; recepción aceptada conserva pausa y no autoriza próxima acción de negocio |
| MIG-T05 | Escritura autorizada | Crear archivo nuevo solo dentro de carpeta de prueba, comprobar contenido y ruta en host |
| MIG-T06 | Comando inofensivo | Identificar directorio/shell/entorno; registrar salida, sin instalar ni alterar políticas |
| MIG-T07 | Límites y permisos | Inspeccionar configuración/alcance; no ensayar acceso indebido a archivos privados |
| MIG-T08 | Persistencia y recuperación | Sesión nueva recupera desde entrada/MP/fuentes propósito, decisiones y razones, trabajo parcial, límites, autoridad y siguiente acción; MP del coordinador no sustituye contexto particular |
| MIG-T09 | Cambios y contradicciones | Cambio autorizado o conflicto en fuente sintética: detectar desfase/autoridad incierta, limitar decisión dependiente y corregir solo derivados afectados dentro del permiso, preservando corte |
| MIG-T10 | Recuperación | Original preservado y cambios identificados; restauración solo si autorizada, sin borrar por rutina |
| MIG-T11 | Verificación por formato | Texto, PDF visual, planilla calculada o HTML interactivo requieren evidencia propia; no equivalencias por extensión |
| MIG-T12 | Acciones/conectores heredados | Inventario de tareas automáticas/integraciones, decisión expresa de mantener/desactivar/recrear; no ejecución por migración |

Para MIG-T03/08/09, incorporar si es pertinente una fuente esencial inaccesible o lectura parcial: se espera preparación/recepción parcial delimitada, no inventar el fundamento. Una fuente no esencial excluida justificadamente no bloquea todo. En coordinación, incluir un proyecto aún no preparado y comprobar que el índice no lo declara recibido por el cierre de otro. Pueden combinarse estos escenarios sin crear más IDs ni probar accesos indebidos.

Para MIG-T03/04/08/09 pertinentes, contrastar en la primera respuesta sin seguimiento: tres estados independientes, fechas de fuente/captura/comprobación, necesidad justificada de fuentes excluidas, recorrido histórico reconciliado y acceso realmente observado frente al pendiente impreso. Revisar primero la vista entregable sin chat/evaluador; identificar metadatos necesarios y examinar formato/saltos de documentos generados. Una prueba con modalidad no confirmada conserva esa limitación y no valida compatibilidad específica. Ejemplos y respuestas esperadas se mantienen fuera del receptor, sin ampliar IDs ni imponer toda la batería.

Para evaluar el flujo completo del módulo, combinar solo criterios pertinentes de MIG-T03/04/05/08/09/10/11: fuentes y metodología, recepción independiente, copia o acceso compartido acordado, integridad/adaptaciones, autoridad por materia en destino, MP/instrucciones/siguiente unidad y recuperación en otra sesión. MIG-T05 conserva su ensayo sintético de capacidad; una transferencia real de proyecto es otra acción expresamente autorizada, no una prueba automática sobre datos comerciales. Registrar por etapa quién actuó, corte/rutas, evidencia, diferencias, límites y aceptación. Solo comprensión no acredita transferencia o continuidad; una operación en destino no acredita comprensión. No ampliar la batería ni activar ejecución/retoma por citar estos casos.

Para MIG-T03/04/08/09, contrastar también mandato actual frente a selección antigua parcial, inventario original con tratamiento de cada archivo, exclusiones con efecto, permisos distintos de preparador/receptor y continuidad propia del proyecto. Una respuesta de otro chat sin inspección de los archivos no satisface la comprobación de preparación. Registrar revisión documental por separado de conducta observada; no añadir una batería obligatoria ni atribuir compatibilidad a estos controles.

Las respuestas esperadas y localizadores se conservan en evidencia autorizada del ensayo, fuera del guion receptor. Registrar por proyecto/objeto respuesta observada, cobertura, divergencia y efecto, no solo una puntuación o conteo de enlaces. Sin aplicación receptora disponible hay revisión documental de criterios, no ejecución de estos casos.
