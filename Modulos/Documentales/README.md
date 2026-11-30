# Módulo de proyectos documentales

## Activación

Usar cuando el resultado principal sea un expediente, informe, procedimiento, investigación documentada o conjunto de contenidos. Puede ser una propuesta comercial, un diagnóstico de gestión, una auditoría operativa o una política interna. No presupone interfaz ni desarrollo web.

## Secuencia específica

1. Definir destinatario, propósito del documento, decisiones que habilita y criterios de aceptación.
2. Inventariar fuentes y vacíos con [análisis documental](../../02_Metodos_Transversales/Analisis_de_Fuentes/ANALISIS_DOCUMENTAL_Y_CONTRASTE.md).
3. Formular índice argumental y mapa de evidencias aplicando [narrativa y continuidad de lectura](../../02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md): cada afirmación relevante debe tener sustento o estado pendiente.
4. Separar extracción, análisis, recomendaciones y decisiones; no llamar aprobado a un borrador.
5. Preparar capítulos/fichas según destinatario; revisar consistencia de conceptos, referencias, tablas y versiones.
6. Aplicar [lectura y validación de informes](LECTURA_Y_VALIDACION_DE_INFORMES.md). Validar contenido con responsables; revisar presentación según el formato entregado. Leer texto no acredita revisión visual de un PDF o DOCX.
7. Registrar entrega, aprobación concreta, pendientes y continuidad.

Usar [organización y contenidos](../../02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md). Para diagramar procesos dentro de un documento, seleccionar también el módulo de procesos. Para evaluaciones de productos y presupuestos combinar, si corresponde, con [productos y soluciones](../Evaluacion_de_Productos_y_Soluciones/README.md). No activar HTML salvo que una propuesta interactiva tenga una función explícita.

## Conducción entre unidades

Además de la [conducción común](../README.md#continuidad-entre-unidades-y-fases): Al entregar un índice, borrador o informe, recomendar la siguiente revisión o entrega pertinente y conducir su condición de avance; no llamar aprobado al documento ni exigir otra fase si el encargo terminó.

## Organización documental del módulo

Rutas candidatas, que se integran en el esquema único del proyecto según «[Organización al combinar módulos](../README.md#organización-al-combinar-módulos)»; no son una instrucción de creación.

```text
Documentos/
├── 00 Contexto/Fuentes/                 originales e inventario compartidos
├── 02 Diseño/Documentos/                índice, borradores y capítulos
└── 07 Evidencias/Documental/            revisiones de contenido y presentación
temp/renders/                           vistas temporales regenerables
Entregables/                            documentos aprobados e índice de entrega
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Índice argumental y borradores | `Documentos/02 Diseño/Documentos/` | Crear cuando se redacte; separar estados en cabecera |
| Fuentes, citas y anexos de soporte | Ubicación compartida de fuentes y referencias desde el borrador | Preservar original y evitar copias por capítulo |
| Revisiones editorial/visual | `Documentos/07 Evidencias/Documental/` | Registrar método, fecha, versión y límites |
| Renders de trabajo | `temp/renders/` | Solo al generar vistas; no confundir con evidencia a conservar |
| Entregables aprobados | `Entregables/` | Solo con estado de aprobación identificado |

Si el informe contiene evaluación, flujos o arquitectura web, enlazar sus registros del módulo correspondiente; no reproducirlos como fuentes independientes. Conservar como evidencia las capturas necesarias antes de limpiar renders temporales.

## Alcance y aceptación adaptados

Además del [acuerdo de trabajo por módulo](../README.md#acuerdo-de-trabajo-por-módulo): No activar automáticamente investigación externa, diagramas, prototipos ni exportación a todos los formatos. Acordar el documento, cobertura y validaciones pertinentes.
