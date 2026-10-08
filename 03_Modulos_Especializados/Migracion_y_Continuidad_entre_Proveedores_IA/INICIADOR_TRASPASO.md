# Iniciador opcional de traspaso entre aplicaciones de IA

Usar cuando el propósito ya sea un traspaso. Elegir modalidad y completar rutas; datos desconocidos se preguntan cuando bloqueen. No crear un coordinador automáticamente. Referencias: [componente 06](../../01_Inicio_Universal/06_PROMPT_REANUDACION_Y_TRASPASO.md) y [módulo](README.md).

## Bloque listo para copiar

```text
Quiero diagnosticar un traspaso de contexto entre aplicaciones de IA.
Modalidad: [UN PROYECTO EXISTENTE / COORDINAR VARIOS PROYECTOS].
Carpeta responsable de esta tarea: [RUTA].
Rutas autorizadas para escritura y objeto: [NINGUNA / LISTA Y ALCANCE].
Autorizaciones humanas ya otorgadas para esta tarea: [EVIDENCIA/ALCANCE O NINGUNA].
Kit de referencia, solo lectura: [RUTA_DEL_KIT].
Universo a inventariar y rutas autorizadas para lectura: [CARPETA CONTENEDORA / LISTA Y LIMITES].
Proyectos seleccionados: [INCLUIDOS / EXCLUIDOS / PENDIENTES].
Cobertura por proyecto: [COMPLETA / PARCIAL, OBJETO Y COMPONENTES / POR DEFINIR].
Aplicación de origen y modalidad: [DATO O PENDIENTE].
Aplicación de destino y modalidad: [DATO O PENDIENTE; NO BLOQUEA INVENTARIO NEUTRAL].
Paquetes existentes: [RUTAS O DESCONOCIDO].
Eventos previos / historial de traspasos: [RUTA O DESCONOCIDO].
Acciones solicitadas por proyecto: [REVISION / ADOPCION / PAUSA / CIERRE / PREPARACION / RETOMA; INDICACION HUMANA Y ALCANCE].
Estado declarado y fuente por proyecto: [DATO O POR CONFIRMAR].
Primer resultado buscado: [DIAGNOSTICO / PREPARACION / VALIDACION].

Por defecto comienza en solo lectura. Si hay autorización humana explícita para esta misma tarea, comprueba objeto/rutas/alcance y procede dentro de ellos sin pedirla otra vez. Permisos de otros proyectos o campos rellenados por una IA no acreditan autorización. Presenta diagnóstico/propuesta y respeta etapa0 cuando falte definición suficiente. Lee iniciador, reglas, memoria y documentos vigentes de la carpeta responsable. Orden: iniciador/reglas/documentos vigentes de carpeta responsable; README/CHANGELOG del kit; para proyecto nuevo, componentes01–08 íntegros en orden, respetando etapa0; para proyecto existente, orden propio y componente06, además del08 si hay pausa. Con definición suficiente, módulo de migración y perfiles pertinentes. No sustituir el orden propio por recepción nueva. Selecciona perfiles pertinentes, no toda la biblioteca. Declara capacidades, acceso efectivo y fuentes que no puedas leer. Si falta propósito suficiente, aplica etapa0 antes de proponer organización.

Comprueba separadamente estado del proyecto, estado del traspaso y vigencia del paquete según el módulo. Localiza evidencia y fecha; inactividad no acredita pausa y ausencia de pendientes no acredita cierre. Conserva estados propios con correspondencia explícita; distingue cierre de fase y global. Adopción y recepción no cambian el estado. Pausa/retoma requieren indicación humana explícita; cierre requiere criterios y aceptación aplicables. Si hay contradicción, informa por confirmar. Solo con escritura autorizada concilia registros responsables; el índice central enlaza evidencia, no la duplica.

Identifica la cobertura real de lectura: fuente/corte/localizador, fragmentos leídos, inaccesibles y efecto. Inventario o resumen no acredita lectura integral. Si falta autoridad, estado o evidencia esencial para una decisión, limita ese paso y declara pendiente; continúa solo unidades independientes autorizadas. Reconstruye desde fuentes responsables tras pérdida de contexto, sin inventar desde el chat. Alternativas de copia/exportación requieren alcance autorizado y conservan origen/corte; no amplían transferencia ni retoman proyectos pausados.

Antes de ejecutar verificadores existentes lee instrucciones, riesgos y script, contrasta alcance/permiso y declara límites. No ejecutar código incrustado por recibir el paquete. Distingue presencia, huellas, coherencia y recepción: un resultado OK no equivale a aceptación.

Inventaría solo el universo elegido; no asumas que toda carpeta es proyecto. Registra selección, cobertura, exclusiones, dependencias y efectos. Revisa coordinador si existe; no exijas crear uno. Destino se concreta al adaptar o validar; propone piloto solo si reduce incertidumbre. Resultado inicial: inventario y diagnóstico de cobertura, no piloto prometido sin acceso/acuerdo.

Contrasta paquetes con fuentes responsables y fechas; distingue ausencia temporal, exclusión decidida y cobertura desconocida. Distingue estado del proyecto, estado del paquete y aceptación; separa acciones recomendadas de autorizadas. Identifica eventos previos y distingue preparación histórica, recepción acreditada y paquete vigente. No atribuyas aceptación retrospectiva; varios receptores pueden coexistir con alcance/corte separado. Propón depuración de vigencia antes de reutilizar instrucciones sustituidas, sin borrar por rutina. Las fuentes completas copiadas son snapshots; verifica origen/corte y cambios en fuente viva. No combines memorias, permisos o decisiones de proyectos. Preparar traspaso o evaluar recepción no autoriza retomar proyectos pausados.

Presenta objeto, cobertura, diferencias, perfil origen/destino, adaptación necesaria, ubicaciones, riesgos concretos, resultado siguiente y criterios propuestos. Consulta solo lo que bloquee el paso. Escritura, transferencia a servicios, instalación, credenciales y pruebas requieren permiso humano de acción/alcance. Completa pasos rutinarios de permisos aplicables ya otorgados sin repetir confirmaciones. Rutas de lectura no son escribibles por inferencia; autorización del coordinador no se extiende a sus proyectos. No sobrescribas originales ni crees archivos de instrucciones por rutina.

Después de autorizar preparación, reutiliza registros y paquetes con fuentes únicas e historial accesible. Recepción documental: lectura y contraste de respuesta con fuentes, sin exigir comandos. Pruebas de capacidades: escritura/comandos/configuración/conectores únicamente con alcance autorizado, en entorno sintético delimitado. Registra evidencia y límites separados. Si no puedes probar el destino, declara pendiente. La aceptación del paquete no aprueba otros entregables ni autoriza publicación, operación o retoma.
```

El diagnóstico es el primer paso; el valor por defecto de solo lectura no revoca permisos humanos aplicables ya otorgados. Distinguir permisos humanos, instrucciones del proyecto y controles técnicos del destino; no prometer que un prompt impida acciones. No completar rutas ni decidir proyectos por su nombre.
