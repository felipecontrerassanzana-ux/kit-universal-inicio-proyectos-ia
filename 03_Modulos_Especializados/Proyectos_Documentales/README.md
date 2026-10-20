# Módulo de proyectos documentales

## Activación

Usar cuando el resultado principal sea un expediente, informe, procedimiento, investigación documentada o conjunto de contenidos. No presupone interfaz ni desarrollo web.

## Secuencia específica

1. Definir destinatario, propósito del documento, decisiones que habilita y criterios de aceptación.
2. Inventariar fuentes y vacíos con [análisis documental](../../02_Metodos_Transversales/Analisis_de_Fuentes/ANALISIS_DOCUMENTAL_Y_CONTRASTE.md).
3. Formular índice argumental y mapa de evidencias aplicando [narrativa y continuidad de lectura](../../02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md): cada afirmación relevante debe tener sustento o estado pendiente.
4. Separar extracción, análisis, recomendaciones y decisiones; no llamar aprobado a un borrador.
5. Preparar capítulos/fichas según destinatario; revisar consistencia de conceptos, referencias, tablas y versiones.
6. Aplicar [lectura y validación de informes](LECTURA_Y_VALIDACION_DE_INFORMES.md). Validar contenido con responsables; revisar presentación según el formato entregado. Leer texto no acredita revisión visual de un PDF o DOCX.
7. Registrar entrega, aprobación concreta, pendientes y continuidad.

Usar [organización y contenidos](../../02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md). Para diagramar procesos dentro de un documento, seleccionar también el módulo de procesos. Para evaluaciones de productos y presupuestos combinar, si corresponde, con [productos y soluciones](../Evaluacion_de_Productos_y_Soluciones/README.md). No activar HTML salvo que una propuesta interactiva tenga una función explícita.

La continuidad de este módulo usa la MP única del proyecto según el [protocolo 04](../../01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md): establecerla en primera persistencia autorizada, actualizar cambios materiales y comprobar recorrido afectado antes de transitar. No generar otra MP ni declarar continuidad comprobada solo por producir entregables.

## Conducción entre unidades

Aplicar el [acuerdo común de continuidad](../README.md) en todas las transiciones pertinentes. Al entregar un índice, borrador o informe, recomendar la siguiente revisión o entrega pertinente y conducir su condición de avance; no llamar aprobado al documento ni exigir otra fase si el encargo terminó. Comunicar el siguiente paso en la entrega, no solo guardarlo en archivos; proceder dentro del permiso vigente o pedir la decisión mínima antes de lo dependiente. No imponer todas las fases ni nuevas aprobaciones por rutina.

## Organización documental del módulo

Aplicar primero el [recorrido común de organización](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos por naturaleza: funciones, ubicaciones/nombres, estados/transiciones, publicación y revisión de crecimiento. Las rutas siguientes son candidatas y se integran en el esquema único existente, no habilitan otro expediente ni publicación.

Antes de crear carpetas, aplicar la [estructura base e integración de módulos](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md). Este árbol muestra ubicaciones candidatas dentro de un único proyecto, no otro expediente completo. Reutilizar rutas existentes mediante un mapa de equivalencias; crear solo espacios que recibirán resultados del trabajo autorizado.

```text
Documentos/
├── 00_Contexto/Fuentes/                 originales e inventario compartidos
├── 02_Diseño/Documentos/                índice, borradores y capítulos
└── 07_Evidencias/Documental/            revisiones de contenido y presentación
temp/renders/                           vistas temporales regenerables
Entregables/                            documentos aprobados e índice de entrega
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Índice argumental y borradores | `Documentos/02_Diseño/Documentos/` | Crear cuando se redacte; separar estados en cabecera |
| Fuentes, citas y anexos de soporte | Ubicación compartida de fuentes y referencias desde el borrador | Preservar original y evitar copias por capítulo |
| Revisiones editorial/visual | `Documentos/07_Evidencias/Documental/` | Registrar método, fecha, versión y límites |
| Renders de trabajo | `temp/renders/` | Solo al generar vistas; no confundir con evidencia a conservar |
| Entregables aprobados | `Entregables/` | Solo con estado de aprobación identificado |

Si el informe contiene evaluación, flujos o arquitectura web, enlazar sus registros del módulo correspondiente; no reproducirlos como fuentes independientes. Conservar como evidencia las capturas necesarias antes de limpiar renders temporales.

Fuentes, memoria, decisiones, preguntas, roadmap y evidencias compartidas tienen una ubicación vigente por materia. No crear registros de gobierno por cada módulo. Un trabajo pequeño puede usar secciones en archivos existentes, conservando separación de estados y trazabilidad.

## Alcance y aceptación adaptados

Aplicar el [acuerdo común de trabajo por módulo](../README.md). No activar automáticamente investigación externa, diagramas, prototipos ni exportación a todos los formatos. Acordar el documento, cobertura y validaciones pertinentes. Los árboles y tablas de resultados son orientativos: reutilizar ubicaciones y registros comunes, sin producir todo por defecto. Verificar el entregable acordado y declarar límites; si surge otra necesidad, revisar únicamente sus efectos dentro de la autorización vigente.
