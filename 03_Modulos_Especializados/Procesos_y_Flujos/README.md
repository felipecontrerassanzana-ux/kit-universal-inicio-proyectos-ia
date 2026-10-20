# Módulo de procesos y flujos

## Activación

Usar cuando se necesite comprender o formular tareas, responsables, decisiones, entradas, salidas y excepciones. Puede complementar proyectos documentales, sistemas o servicios.

## Secuencia específica

1. Definir inicio, fin, unidad de trabajo y responsable del proceso.
2. Separar proceso actual observado y proceso propuesto. Identificar declaraciones aún no contrastadas.
3. Levantar actores, acciones, entradas, salidas, condiciones, dependencias y excepciones.
4. Evaluar y proponer la representación pertinente; dentro del alcance acordado, representar por niveles usando [diagramas y modelos](../../02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md). Rotular condiciones y diferenciar decisiones humanas de reglas del sistema.
5. Recorrer casos normales, alternativos y de error con responsables. Buscar traspasos sin dueño, ciclos, decisiones ambiguas y salidas indefinidas.
6. Validar cambios y capacidades operativas antes de automatizar; un diagrama no implementa el proceso.

Usar la [ficha de mapas y flujos](../../04_Recursos_Reutilizables/Plantillas/04_MAPAS_FLUJOS_Y_MODELO.md). Mermaid es una opción, no una exigencia; una alternativa textual puede servir para revisión provisional. Si sustituye una entrega visual acordada, declarar el límite y acordar su aceptación. No adoptar una notación especializada sin cumplir sus convenciones.

## Recorrer escenarios y traspasos de responsabilidad

Seleccionar escenarios según propósito, dependencias y riesgo, sin exigir una cantidad universal. Para cada recorrido acordado registrar condición inicial, entradas disponibles, acciones y decisiones, responsable de cada paso, salida observable y evidencia del recorrido. Indicar si se recorrió sobre el modelo, mediante declaración de un responsable o en operación real; no confundirlos.

En cada entrega entre actores o sistemas, identificar emisor/receptor, información mínima, condición para aceptar, confirmación o evidencia de recepción y qué ocurre si se rechaza o no puede continuar. No asignar un responsable por nombre de carpeta, herramienta o puesto supuesto; dejarlo pendiente y señalar la tarea afectada. Si se usan roles, acordar su significado sin exigir una matriz de responsabilidades específica.

| Caso pertinente | Pregunta para recorrer | Vacío que debe quedar visible |
|---|---|---|
| Habitual | ¿Cada paso tiene entrada, responsable y salida suficientes? | Acción sin dueño, condición desconocida o cierre no observable |
| Entrada incompleta o inválida | ¿Quién detecta, informa y solicita corrección? | Devolución sin destinatario o información necesaria indefinida |
| Decisión alternativa | ¿La condición selecciona una rama y todas tienen salida? | Regla ambigua, decisión humana disfrazada de automatismo o camino sin fin |
| Dependencia no disponible o espera | ¿Quién conoce el impedimento y cuál es la condición de avance? | Espera indefinida, recurso supuesto o escalamiento no acordado |
| Reintento o reanudación | ¿Qué trabajo sigue válido y qué evita repetir acciones con efecto? | Duplicación, pérdida de evidencia o reinicio sin punto conocido |

Reutilizar la ficha o registro del proceso: caso → pasos/condiciones → esperado/observado → fuente/evidencia → hallazgo/efecto → ajuste y comprobación pendiente. Si se acordó un mapa visual, recorrer también correspondencia de ramas y leyenda; texto sin renderizar no acredita su presentación. Consultar cambios materiales de operación y conservar modelo anterior; el recorrido documental no autoriza experimentar con recursos reales.

Ejemplo sintético: una revisión devuelve una solicitud incompleta. «Devolver» no basta: identificar quién recibe, qué dato falta y cómo reingresa. Si no está definido, el mapa puede estar elaborado, pero el criterio de ese recorrido queda pendiente. Si se propone un aviso automático, sigue siendo una propuesta hasta comprobar capacidad y autorización.

## Evidencia de descripción, aprobación y uso

Registrar por versión y parte del proceso; pueden coexistir distintos niveles de evidencia, sin un estado global que oculte excepciones:

| Afirmación | Evidencia necesaria para sostenerla | Límite |
|---|---|---|
| Proceso descrito | Documento/modelo localizado con fuentes, alcance y fecha | No acredita aprobación ni práctica real |
| Cambio propuesto | Diferencias y motivo respecto del proceso de referencia | No sustituye operación ni decisión vigente |
| Proceso o fragmento aprobado | Indicación de responsable competente, fecha, objeto y versión/condiciones aceptadas | No demuestra implementación o uso efectivo |
| Uso declarado | Fuente identificada que informa la práctica, contexto y período | Es declaración hasta contrastarla; no etiquetar observado |
| Uso observado | Evidencia autorizada del recorrido real, contexto/período y cobertura | No generalizar a todos los casos ni tomarlo como aprobación normativa |

Un procedimiento aprobado puede no estar utilizado; uno utilizado puede diferir del aprobado. Ante discrepancia, localizar ambos, identificar efecto y proponer resolución al responsable; no corregir la operación por inferencia ni ocultar la diferencia en el mapa. Preservar fuentes y evitar datos personales innecesarios. Recoger evidencia, entrevistar o contactar personas requiere alcance propio.

Ejemplo sintético: la guía aprobada incluye revisión previa, pero una fuente declara que a veces se omite. Registrar práctica declarada y pregunta de contraste; no eliminar la revisión aprobada ni afirmar observación real sin evidencia. El cierre documental se evalúa por el [resultado acordado](../README.md), no por completar todas las formas de evidencia.

La continuidad de este módulo usa la MP única del proyecto según el [protocolo 04](../../01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md): establecerla en primera persistencia autorizada, actualizar cambios materiales y comprobar recorrido afectado antes de transitar. No generar otra MP ni declarar continuidad comprobada solo por producir entregables.

## Conducción entre unidades

Aplicar el [acuerdo común de continuidad](../README.md) en todas las transiciones pertinentes. Al entregar levantamiento, modelo o recorrido, recomendar resolver los vacíos o validar el resultado según el encargo; no activar entrevistas, cambios de operación o automatización por cerrar documentación. Comunicar el siguiente paso en la entrega, no solo guardarlo en archivos; proceder dentro del permiso vigente o pedir la decisión mínima antes de lo dependiente. No imponer todas las fases ni nuevas aprobaciones por rutina.

## Organización documental del módulo

Aplicar primero el [recorrido común de organización](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos por naturaleza: funciones, ubicaciones/nombres, estados/transiciones, publicación y revisión de crecimiento. Las rutas siguientes son candidatas y se integran en el esquema único existente, no habilitan otro expediente ni publicación.

Antes de crear carpetas, aplicar la [estructura base e integración de módulos](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md). Este árbol muestra ubicaciones candidatas dentro de un único proyecto, no otro expediente completo. Reutilizar rutas existentes mediante un mapa de equivalencias; crear solo espacios que recibirán resultados del trabajo autorizado.

```text
Documentos/
├── 00 Contexto/Fuentes/                 observaciones y antecedentes autorizados
├── 01 Requisitos/Procesos/              alcance, actores y condiciones
├── 03 Arquitectura/Procesos/            mapas actuales y propuestos
├── 04 Operación/Procesos/               procedimientos y excepciones
└── 07 Evidencias/Procesos/              recorridos y validaciones
Entregables/                            procedimientos o mapas aprobados
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Levantamiento y actores | Fuentes compartidas y `Documentos/01 Requisitos/Procesos/` | No guardar información sensible sin controles |
| Mapas actuales/propuestos | `Documentos/03 Arquitectura/Procesos/` | Distinguir observación de hipótesis |
| Procedimiento operativo | `Documentos/04 Operación/Procesos/` | Crear cuando se formule uso y responsabilidades |
| Casos recorridos y validación | `Documentos/07 Evidencias/Procesos/` | Registrar entradas, excepciones y resultado |
| Mapas/procedimientos aprobados | `Entregables/` | Enlazar el registro de decisión común |

Un proceso descrito en un informe mantiene un modelo fuente único. Si se automatiza, el código y sus pruebas pertenecen a las ubicaciones técnicas del proyecto; no crear una segunda memoria ni tratar el mapa como implementación.

Fuentes, memoria, decisiones, preguntas, roadmap y evidencias compartidas tienen una ubicación vigente por materia. No crear registros de gobierno por cada módulo. Un trabajo pequeño puede usar secciones en archivos existentes, conservando separación de estados y trazabilidad.

## Cuándo proponer diagramas

Recomendarlos cuando sea necesario comprender etapas, responsables, decisiones, derivaciones o excepciones; una lista o tabla puede bastar para un procedimiento simple. Explicar propósito y factibilidad al definir el entregable o al aumentar la complejidad. Consultar ampliaciones de alcance y verificar los diagramas solo cuando estén acordados, sin tratar el módulo como permiso automático para producirlos.

## Alcance y aceptación adaptados

Aplicar el [acuerdo común de trabajo por módulo](../README.md). Comprender o documentar un proceso no autoriza modificar su operación, entrevistar personas, contactar terceros ni automatizarlo. Acordar cobertura y recorridos necesarios. Los árboles y tablas de resultados son orientativos: reutilizar ubicaciones y registros comunes, sin producir todo por defecto. Verificar el entregable acordado y declarar límites; si surge otra necesidad, revisar únicamente sus efectos dentro de la autorización vigente.
