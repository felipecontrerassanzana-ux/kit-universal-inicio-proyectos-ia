# Colaboración en el kit

## Alcance

Mejorar métodos y recursos neutrales. No incorporar nombres, información, decisiones o permisos de proyectos particulares en las instrucciones generales. Conservar atribuciones del código en sus metadatos cuando corresponda.

## Flujo de cambios

1. Explicar necesidad, alcance y archivos afectados antes de una ampliación.
2. Elegir ubicación por función: núcleo, método, módulo o recurso. Reutilizar registros en vez de duplicar plantillas.
3. Trabajar en una rama de cambio; preservar el núcleo común y la selección opcional de módulos.
4. Revisar instrucciones copiables, coherencia de permisos, tratamiento de datos, rutas y efecto sobre otros documentos.
5. Actualizar CHANGELOG y versión cuando corresponda. No alterar el historial como si decisiones anteriores no hubieran existido.
6. Presentar cambios y comprobaciones en una solicitud de revisión antes de integrar.

## Verificaciones

Comprobar enlaces relativos, bloques Markdown, separación de estados y ausencia de dependencias de otros proyectos. Para scripts, conservar requisitos de plataforma, hacer análisis estático y ejecutar pruebas proporcionales en entorno controlado y autorizado. Documentar resultados y límites; no presentar simulación como operación real. Para cambios del flujo común comprobar bloques copiables, primera persistencia, transiciones y recuperación, incluidos documentos no editados que reproduzcan datos cambiados. Usar casos pertinentes del checklist 07, separando resultados esperados de conducta realmente observada.

Si cambia el código Windows, actualizar huellas tras probar la versión nueva; no modificar hashes solo para ocultar discrepancias. Las reglas de bytes/BOM deben conservarse. No subir logs, temporales, secretos ni Historico.

Antes de cerrar una modificación, aplicar el control nuclear 04: contrastar requisitos afectados con artefactos finales y evidencia localizada en el registro existente. Incluir documentos no editados que reproduzcan datos cambiados, organización declarada frente a real y bloques entregables frente a controles reservados. No declarar coherencia global a partir de enlaces, huellas o revisión de una parte; corregir y revalidar o delimitar pendientes.

La edición de organización se comprueba con casos de proyecto mínimo, existente, mixto y publicable: función/ruta/estado y transiciones, fuentes/MP únicas, permisos y exclusiones. Conservar ejemplos como candidatos y no exigir Git o árboles completos. Revisar tabla de módulos después del commit que modifica sus carpetas.

Antes de cerrar una actualización del kit, buscar referencias vigentes a su versión y a las versiones de módulos en toda la documentación registrada, incluidos iniciadores no editados. Contrastar cabecera, cuerpo, bloques copiables e índice; distinguir historia de referencia activa y corregir lo afectado. La tabla de módulos no acredita por sí sola esa conciliación. En documentos generados, comprobar el formato final y preservar los bytes de originales; no afirmar validación en otra IA desde revisión editorial.

Para cambios de continuidad entre espacios, contrastar recepción documental, copia por receptor/coordinación/persona, acceso compartido, destino existente, exclusión esencial, sucesión/coexistencia, pausa y recuperación sin chat. Revisar reglas sobre snapshots frente a fuentes responsables y bloques copiables; no normalizar toda migración como copia ni cerrar flujo completo con evidencia parcial. Casos editoriales son distintos de ensayos observados en destino.

## Derechos

No añadir una licencia o declarar permisos sobre contribuciones ajenas sin confirmar autoridad. La falta de LICENSE no equivale a dominio público. Antes de una redistribución abierta, resolver los permisos del código y documentación.

## Referencias de versiones en el README

Cuando cambie un módulo, contrastar su versión declarada, ruta y último cambio Git con su fila en el README principal. Actualizar fecha/enlace de revisión sobre el commit que modificó el módulo; si ese commit aún no existe, dejar pendiente el dato y conciliarlo antes de cerrar el registro del lote. No usar fecha de copia del archivo ni inventar versiones. Si cambia la versión del kit, actualizar también las referencias de los módulos sin numeración propia, aunque sus carpetas no hayan cambiado. Mantener el README como fotografía vigente, CHANGELOG como evolución e historial Git como revisiones exactas; no propagar adopciones a proyectos usuarios. Cambios meramente editoriales del índice no incrementan por sí solos la versión metodológica.

## Seguimiento de mejoras

Usar [REGISTRO_MEJORAS_KIT.md](Mantenimiento/REGISTRO_MEJORAS_KIT.md) para relacionar problema, regla existente, brecha, propuesta, archivos y comprobación. Conservar estados y fundamentos. Separar preparación local, integración y publicación; la adopción en cada proyecto requiere su propio alcance y autorización.

## Memoria de mantenimiento

Consultar [MEMORIA_PERSISTENTE_KIT.md](Mantenimiento/MEMORIA_PERSISTENTE_KIT.md) al retomar mantenimiento y contrastar su corte con los archivos y Git reales. Actualizarla ante cambios materiales, autorizaciones, publicación, pausa o cierre de unidad; no por cada edición menor. El registro de mejoras conserva fundamentos y comprobaciones, el changelog la evolución de versiones y la memoria el estado operativo enlazado. Mantener coherencia sin duplicar estos registros ni modificar memorias de proyectos usuarios por adoptar cambios en el kit.

Cuando exista autorización de registro local, guardar bloques coherentes y comprobados en commits descriptivos, con documentos de continuidad alineados. Un commit no acredita aceptación ni publicación. Enlazar su identificador al preparar la unidad siguiente o el corte de entrega, sin intentar insertar en un commit su propia huella. Subir o integrar remotamente según alcance humano vigente, sin imponer una frecuencia universal.

## Control del mandato frente al material entregado

Inspeccionar los artefactos finales, inventario y fuentes esenciales antes de recomendar su uso. Contrastar el objetivo humano vigente con el alcance real, selecciones heredadas, exclusiones, actores/permisos y continuidad. Un informe de otro chat no sustituye esa revisión. Registrar cobertura y efecto de discrepancias; los conteos y huellas prueban sus controles, no adecuación global. Aplicar los casos de alcance del checklist 07 sin presentarlos como ensayos observados.
