# Pausa y revisión de continuidad

Plantilla universal — revisión 2026-10-08. Instanciar el acta en la ubicación de gobierno del proyecto, no modificar esta plantilla para registrar casos particulares.

## Reglas

Pausar solo por indicación humana explícita. Preservar decisiones y antecedentes; no declarar cerrado ni bloquear por el solo hecho de pausar. Preparar la continuidad dentro del alcance autorizado y detener el trabajo del proyecto al registrar la pausa. No avanzar la próxima acción propuesta.

La pausa de un proyecto no autoriza escribir en otro. La revisión de continuidad solicitada durante una pausa se limita a ese objeto; no es una retoma de desarrollo.

Si la aplicación en uso permite denegar técnicamente la escritura en la carpeta, puede proponerse como refuerzo de la pausa. No sustituye el acta ni la indicación humana; declarar qué cubre y qué no, y registrar que su retiro forma parte de la retoma. Los [perfiles por aplicación](../Recursos/Adaptadores/PERFILES_DE_APLICACION.md) indican el mecanismo cuando está definido.

## Revisión previa

1. Leer iniciador, reglas, memoria, decisiones, roadmap, preguntas y documentos activos. Comprobar ubicación y mínimo del protocolo 04; si falta, registrar límite y establecer/recuperar corte solo dentro del permiso. Un acta aislada no demuestra continuidad preparada.
2. Comparar versiones, estados y referencias con el inventario real. Distinguir verificación de archivos, funcional y visual.
3. Corregir desfases documentales dentro del alcance autorizado; registrar los que no pueden resolverse.
4. Conservar el historial completo. El commit del corte en Git es el respaldo. Si el proyecto todavía no tiene Git, respaldar solo antes de una reorganización o sustitución amplia, o en un hito o entrega; no por cada cambio ni con manifiestos de huellas salvo que el riesgo lo justifique.
5. Registrar la pausa como decisión, con su acta, y actualizar el estado vigente de la memoria y la línea de estado del archivo de reglas. No reescribir decisiones anteriores. No recorrer los demás documentos: el README, el índice y el roadmap enlazan la memoria. Si el proyecto todavía repite el estado en otros documentos, proponer una vez sustituirlo por un enlace.
6. Informar estado PAUSADO, evidencia comprobada, limitaciones, ubicación de retoma y primera acción propuesta suspendida. No avanzar ni pedir retoma por rutina: esperar indicación humana. La continuidad queda preparada, no activada.

## Acta de pausa

| Campo | Valor |
|---|---|
| Proyecto / ruta exclusiva | [ ] |
| Responsable / indicación humana de pausa | [fecha y referencia sin datos sensibles] |
| Estado y decisión | PAUSADO / [ID] |
| Fase / versión / fecha de corte | [ ] |
| Trabajo concluido y evidencia | [ ] |
| Trabajo parcial y ubicación exacta | [ ] |
| Autorizaciones y límites conservados | [ ] |
| Pendientes / contradicciones / responsables | [ ] |
| Fuentes y documentos vigentes | [ ] |
| Historial / respaldo si corresponde | [ ] |
| Validaciones efectuadas y no efectuadas | [ ] |
| Riesgos de desactualización durante pausa | [ ] |
| Primera acción propuesta para retoma | [no ejecutada] |
| Condición para retomar | Indicación humana explícita y revisión de vigencia |

## Orden de retoma

1. Leer [iniciador] y sus reglas, [acta], [corte vigente MP], [decisiones], [roadmap], [preguntas], [evidencias y documentos de la tarea]. Leer el protocolo 06 y contrastar el encargo humano vigente con selecciones o planes anteriores antes de reutilizarlos. Completar rutas reales; no dejar referencias ambiguas.
2. Verificar cambios desde el corte y explicar discrepancias. Repetir controles por cambios, vigencia o riesgo; no por rutina.
3. Comprobar la indicación de retoma y el alcance de la tarea. Una autorización de documentación no habilita publicación o producción.
4. Registrar la retoma como decisión, con su alcance, y EN_EJECUCION (o ACTIVO con correspondencia) en la memoria y en la línea de estado del archivo de reglas, conservando el acta de pausa. Releer las secciones y tablas que la memoria aún presenta como actuales y pasar a historia lo sustituido. Conciliar los registros operativos exigidos por las reglas del proyecto para esta transición, dentro del rol autorizado, sin avanzar cursores ajenos. Esto no exige propagar el estado por todos los documentos ni actualizar copias históricas. Contrastar las fuentes vigentes aunque un validador dé un resultado correcto; ejecutar un verificador no autoriza modificarlo ni refrescar un manifiesto.
5. Continuar la acción autorizada y actualizar la continuidad después del cambio material. Al concluir la unidad, comunicar resultado, límites y siguiente paso compatible; proceder si está habilitado o pedir la decisión mínima si falta, según el [recorrido común](../Metodos/CAPACIDADES_Y_METODO_GENERAL.md).

## Checklist de salida

- [ ] Historial íntegro preservado y corte vigente identificable.
- [ ] Documentos de entrada coinciden con artefactos y decisiones.
- [ ] Pendientes tienen ubicación y responsable por confirmar o asignado.
- [ ] Próximo paso distingue propuesta de autorización.
- [ ] No se declara funcionamiento, aprobación o cierre sin evidencia.
- [ ] Estado PAUSADO visible en la línea de estado del archivo de reglas y en la memoria, y ruta de retoma completa.

## Claridad del corte al pausar

Actualizar la línea de estado y reemplazar el estado vigente de la memoria, no solo añadir un aviso de pausa sobre prioridades activas. Mantener próximas acciones como propuestas suspendidas y pasar lo anterior a la historia de la memoria. Si se estudian mejoras metodológicas mientras un proyecto está pausado, conservar esa conversación fuera de sus resultados de negocio; no equivale a retoma ni autorización de escritura en otra carpeta. Referencias y representaciones mantienen su cobertura, no se vuelven comprobadas por registrar el acta.

## Estado comprobado y acciones independientes

Antes de pausar, comprobar estado, alcance y fundamento desde instrucciones, memoria, decisiones y evidencia. No inferir pausa por inactividad ni terminación por falta de pendientes registrados. Un cierre de fase no cierra todo el proyecto; terminación requiere criterios satisfechos y aceptación cuando corresponda, con pendientes explícitamente resueltos, excluidos o transferidos. Ante insuficiencia o contradicción, informar estado por confirmar y consultar únicamente lo que bloquee.

Adopción del kit, revisión de continuidad, recepción de traspaso y cambio de estado son acciones independientes. Una pausa o retoma exige indicación humana explícita; adopción o recepción no la sustituyen. Revisión o ajuste documental excepcional durante pausa se limita al objeto autorizado. No pausar todas las carpetas ni retomar proyectos por inventario o actualización metodológica.

Registrar estado, alcance/fase, fecha, indicación humana y fundamento localizado en documentos responsables existentes. Con permiso, registrar el cambio donde corresponde a su tipo según el componente 04; conservar historial y corte recuperable. Índices transversales remiten a esta evidencia sin duplicarla. Separar estado del proyecto, avance del traspaso y vigencia del paquete según el [módulo opcional](../Modulos/Migracion/README.md).

Aplicar los [criterios comunes de estado](04_MEMORIA_PERSISTENTE_PLANTILLA.md) sin exigir módulo de migración. Su selección solo añade avance del traspaso y vigencia del paquete cuando ese sea el objeto.
