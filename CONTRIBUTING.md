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

Si cambia un comando en `04_Recursos_Reutilizables/Adaptadores/Claude_Code/skills/`, ejecutar `instalar.py` para actualizar la copia instalada, y sus pruebas. Si cambia el código Windows, actualizar huellas tras probar la versión nueva; no modificar hashes solo para ocultar discrepancias. Las reglas de bytes/BOM deben conservarse. No subir logs, temporales ni secretos.

Antes de cerrar una modificación, aplicar el control nuclear 04: contrastar requisitos afectados con artefactos finales y evidencia localizada en el registro existente. Incluir documentos no editados que reproduzcan datos cambiados, organización declarada frente a real y bloques entregables frente a controles reservados. No declarar coherencia global a partir de enlaces, huellas o revisión de una parte; corregir y revalidar o delimitar pendientes.

La edición de organización se comprueba con casos de proyecto mínimo, existente, mixto y publicable: función/ruta/estado y transiciones, fuentes/MP únicas, permisos y exclusiones. Conservar ejemplos como candidatos y no exigir Git o árboles completos.

Antes de cerrar una actualización del kit, buscar con `git grep` el número de la versión anterior en todo lo vigente, fuera de `Mantenimiento/` y del CHANGELOG, y corregir cada cabecera que la cite como referencia aunque su archivo no haya cambiado; las menciones históricas se conservan. Buscar también las referencias vigentes a su versión y a las versiones de módulos en toda la documentación registrada, incluidos iniciadores no editados. Contrastar cabecera, cuerpo, bloques copiables e índice; distinguir historia de referencia activa y corregir lo afectado. La tabla de módulos no acredita por sí sola esa conciliación. En documentos generados, comprobar el formato final y preservar los bytes de originales; no afirmar validación en otra IA desde revisión editorial.

Para cambios de continuidad entre espacios, contrastar recepción documental, copia por receptor/coordinación/persona, acceso compartido, destino existente, exclusión esencial, sucesión/coexistencia, pausa y recuperación sin chat. Revisar reglas sobre snapshots frente a fuentes responsables y bloques copiables; no normalizar toda migración como copia ni cerrar flujo completo con evidencia parcial. Casos editoriales son distintos de ensayos observados en destino.

## Derechos

No añadir una licencia o declarar permisos sobre contribuciones ajenas sin confirmar autoridad. La falta de LICENSE no equivale a dominio público. Antes de una redistribución abierta, resolver los permisos del código y documentación.

## Referencias de versiones en el README

Cuando cambie un módulo, contrastar su versión declarada y su ruta con su fila en el README principal. Si cambia la versión del kit, actualizar también las referencias de los módulos sin numeración propia, aunque sus carpetas no hayan cambiado. Mantener el README como fotografía vigente, CHANGELOG como evolución e historial Git como revisiones exactas; no propagar adopciones a proyectos usuarios. Cambios meramente editoriales del índice no incrementan por sí solos la versión metodológica.

## Datos que viven en Git, no en la prosa

No escribir en la documentación vigente identificadores de commit, números de solicitud de revisión, fechas de integración ni afirmaciones sobre el estado de una rama. Esos datos cambian con cada integración, obligan a un commit adicional para conciliarlos y, cuando quedan atrasados, afirman algo falso; se consultan con Git. La documentación dice qué versión es y qué contiene. La memoria de mantenimiento dice qué se hizo, qué se comprobó y qué falta, y puede nombrar la rama en la que se trabaja mientras no esté integrada. Las entradas históricas del CHANGELOG, del registro y de la memoria conservan los identificadores que ya tienen.

Integrar una versión en la rama principal antes de adoptarla en un proyecto usuario o de afirmar que está publicada.

## Seguimiento de mejoras

Usar [REGISTRO_MEJORAS_KIT.md](Mantenimiento/REGISTRO_MEJORAS_KIT.md) para relacionar problema, regla existente, brecha, propuesta, archivos y comprobación. Conservar estados y fundamentos. Separar preparación local, integración y publicación; la adopción en cada proyecto requiere su propio alcance y autorización.

## Casos y roadmap

Cada uso de un comando sobre un proyecto real se anota en [casos reales](Mantenimiento/CASOS_DE_TRASPASO.md) cuando ocurre: contexto, qué funcionó, qué falló y qué cambió en el kit. Una mejora propuesta y no aplicada se anota en el [roadmap](Mantenimiento/ROADMAP_KIT.md) con el caso que la sostiene, y sale de ahí cuando se aplica o se descarta. No dejar una mejora propuesta solo en una conversación.

## Memoria de mantenimiento

Consultar [MEMORIA_PERSISTENTE_KIT.md](Mantenimiento/MEMORIA_PERSISTENTE_KIT.md) al retomar mantenimiento y contrastar su corte con los archivos y Git reales. Actualizarla ante cambios materiales, autorizaciones, publicación, pausa o cierre de unidad; no por cada edición menor. El registro de mejoras conserva fundamentos y comprobaciones, el changelog la evolución de versiones y la memoria el estado operativo enlazado. Mantener coherencia sin duplicar estos registros ni modificar memorias de proyectos usuarios por adoptar cambios en el kit.

Cuando exista autorización de registro local, guardar bloques coherentes y comprobados en commits descriptivos, con documentos de continuidad alineados. Un commit no acredita aceptación ni publicación. Subir o integrar remotamente según alcance humano vigente, sin imponer una frecuencia universal.

## Control del mandato frente al material entregado

Inspeccionar los artefactos finales, inventario y fuentes esenciales antes de recomendar su uso. Contrastar el objetivo humano vigente con el alcance real, selecciones heredadas, exclusiones, actores/permisos y continuidad. Un informe de otro chat no sustituye esa revisión. Registrar cobertura y efecto de discrepancias; los conteos y huellas prueban sus controles, no adecuación global. Aplicar los casos de alcance del checklist de traspaso del módulo de migración sin presentarlos como ensayos observados.
