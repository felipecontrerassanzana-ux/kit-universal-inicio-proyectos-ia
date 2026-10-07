# Organización documental, contenidos y continuidad

## Dos estructuras diferentes

Esta guía vive en el kit con módulos y plantillas. La siguiente estructura es una referencia para el proyecto que la utilice. No debe coexistir como segundo expediente paralelo al esquema base del componente 03: elegir una adaptación única según fase y volumen.

```text
Proyecto/
├── INICIO_PROYECTO.md
├── AGENTS.md
├── README.md
├── ROADMAP.md
├── CHANGELOG.md
├── SECURITY.md                 si corresponde, o justificar ausencia
├── 00_Inicio_y_Reglas/
├── 01_Fuentes_Originales/
├── 02_Diagnostico_y_Analisis/
├── 03_Investigacion_y_Referentes/
├── 04_Definicion_y_Requisitos/
├── 05_Estructura_y_Modelos/
│   ├── Arquitectura/
│   ├── Diagramas/
│   └── Flujos/
├── 06_Contenidos_y_Recursos/
│   ├── Inventario/
│   ├── Textos/
│   ├── Imagenes/
│   └── Plantillas/
├── 07_Prototipos_y_Propuestas/
├── 08_Validaciones_y_Evidencias/
├── 09_Gobierno_y_Memoria/
│   ├── MEMORIA_PERSISTENTE.md
│   ├── DECISIONES.md
│   ├── PREGUNTAS_ABIERTAS.md
│   ├── CANDIDATOS.md
│   └── GUIA_LECTURA_Y_RELEVO.md
├── 10_Entregables_Aprobados/
└── 11_Historico/
```

Un proyecto pequeño puede combinar diagnóstico e investigación y usar secciones en vez de archivos. Uno técnico mantiene `src/`, `tests/`, configuración y datos separados según el componente 03. No crear carpetas vacías por completar el árbol ni reorganizar un proyecto existente sin revisar referencias y autorización.

## Propósito de cada espacio

Fuentes preserva originales; diagnóstico interpreta; investigación incorpora evidencia externa; definición reúne requisitos y límites; modelos expresa estructura; contenidos contiene borradores y recursos; prototipos prueba hipótesis; evidencia conserva verificaciones; gobierno mantiene continuidad; entregables reúne aprobaciones identificadas; histórico conserva cortes anteriores.

Un requisito propuesto no es aprobado por estar en la carpeta de requisitos. Un archivo no es vigente por su número. Cabeceras e índices deben indicar estado y versión.

## Inventario y plantillas de contenido

Relacionar ID, ubicación, audiencia/tarea, propósito, texto, recurso, fuente, responsable, estado, validación y derechos. Separar registro único de lugares donde se muestra. Una evidencia puede alimentar varios capítulos; una actividad puede verse en distintos mapas; una noticia puede mostrarse en varias secciones sin mantener copias independientes.

Cada ficha debe definir campos necesarios y opcionales. No imponer idénticos bloques a objetos que funcionan distinto. Los programas, servicios o modalidades pueden compartir anatomía sin tener iguales requisitos.

Recursos: registrar archivo original, uso previsto, titular/autorización, créditos, limitaciones, descripción alternativa candidata y revisión. No copiar imágenes de referentes para publicación propia. Mantener relaciones por inventario en vez de duplicar fotos en cada carpeta de destino.

Definir proceso editorial antes de funciones avanzadas: quién entrega, redacta, valida, publica, actualiza y retira. La publicación o conexión a redes sociales requiere alcance propio; una propuesta de feed no lo implementa.

## Memoria contundente y manejable

Conservar fundamentos y evolución sustantiva, con una entrada vigente clara y enlaces al historial completo. Evitar tanto reemplazar todo por un resumen como acumular aclaraciones sin actualizar prioridades.

Registrar decisiones sin reescribir el pasado: una decisión nueva sustituye o delimita otra con referencia. Preguntas, candidatos y temas emergentes tienen funciones distintas; pueden compartir archivo si se distinguen sus estados.

Revisar coherencia cuando cambie alcance, arquitectura, versión de prototipo o autorización: iniciador, README, índices, MP, roadmap, preguntas y evidencia. Un archivo actualizado no garantiza que sus puertas de entrada lo reflejen.

Durante pausa aplicar el componente 08. Registrar corte, límites y próximo paso no ejecutado. No afirmar una fase finalizada si incumple sus criterios; los pendientes transferibles deben tener destino y responsable.

## Control de cambios y aprendizaje

Cuando cambie un requisito, registrar fecha, fundamento y autorización disponible, requisito anterior y sustituto, y alcance exacto de la sustitución. Mantener el anterior como historial con referencia al vigente; una modificación parcial no anula condiciones que siguen aplicando.

Antes de cerrar el cambio, identificar sus efectos sobre configuraciones, fuentes, texto, diagramas, costos, pruebas, memoria e índices. Actualizar los elementos afectados y marcar lo que aún no se ha conciliado. Evitar una entrega que mezcle cantidades nuevas con gráficos o totales anteriores.

En proyectos pequeños, añadir al registro existente una fila por cambio:

| Cambio / fecha | Qué sustituye y qué conserva | Fundamento / autorización | Elementos afectados | Actualización y comprobación pendiente | Estado |
|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Convertir correcciones recurrentes en aprendizaje verificable: problema observado → causa → regla preventiva → comprobación que lo detecta. Registrar el resultado de aplicar la regla antes de afirmar que evita el problema. Mantener aprendizajes específicos en el proyecto; incorporar al kit solo criterios generalizables, autorizados y sin nombres, cifras, archivos, capturas ni datos del caso. No convertir una preferencia particular en requisito universal.

## Checkpoints, trazabilidad y nivel de evidencia

Dentro de la autorización de escritura, no esperar al cierre para persistir una aprobación, alternativa descartada con fundamento, causa raíz, contradicción, cambio de alcance o unidad verificable terminada. Antes de cambiar de tema o comenzar una intervención extensa, dejar objetivo, autorización, criterio de aceptación y próximo paso en los registros existentes. Después de cada hito comprobar que otra persona pueda continuar sin el chat.

Si se recibe contexto resumido, releer el contrato, corte vigente, decisiones e historial relevante completo; contrastar los artefactos y cambios pendientes. No reconstruir aprobaciones desde el resumen ni tratar una propuesta como trabajo autorizado. Si falta una decisión material, aclarar su autoridad antes de implementar.

En proyectos técnicos, extender el registro existente con el vínculo requisito o decisión → especificación → código/configuración y versión → prueba → evidencia y pendiente. No exigir un archivo nuevo por cada eslabón ni duplicar el expediente. Una modificación puede exigir revalidar evidencia anterior.

Cada resultado debe identificar fecha, entorno, versión, procedimiento, resultado observado y limitaciones. Distinguir evidencia **documental**, **estática**, **simulada**, **real** y **revalidación** de una comprobación anterior. Revalidación describe el propósito; indicar también cómo se comprobó. Una prueba real en un entorno no acredita otro equipo; una simulación no acredita servicios, datos ni rendimiento reales.

## Corte de entrega vigente

Identificar en el índice principal una única versión vigente por entregable y relacionar informe, planilla, diagramas y anexos compatibles. Los archivos pueden tener versiones distintas si se explica esa relación. Una versión más alta no vuelve vigente a un archivo por sí sola.

Registrar ubicación, estado, fechas de datos y de revisión, verificaciones realizadas y pendientes con su efecto. Retirar versiones sustituidas del recorrido principal conservándolas como historial. Si hay un alias de entrega, comprobar que corresponde al archivo final y que sus enlaces funcionan; no mantener dos copias editables como fuentes independientes.

## Cambio de método o módulo

Aplicar el [acuerdo de trabajo por módulo](../../03_Modulos_Especializados/README.md). Registrar motivo, alcance conservado y afectado, resultados reutilizables, evidencia vigente o invalidada y siguiente paso. Actualizar únicamente referencias y artefactos afectados; no reiniciar el expediente ni sustituir decisiones por la nueva preferencia metodológica. En conversación o solo lectura, presentar hallazgos en pantalla y no persistirlos autónomamente.


## Comprobación práctica del corte vigente

Ante cambios materiales, contrastar en conjunto entrada, índice, memoria, roadmap, preguntas, entregables y evidencia: estado, versión, autoridad, prioridad y próximo paso deben ser compatibles. Registrar discrepancias y su corrección en el gobierno existente. Una cabecera histórica que diga vigente debe quedar inequívocamente situada en su corte anterior.

Preparar progresivamente la entrega acordada enlazando resultados, fundamentos, diagramas y anexos desde sus fuentes únicas. Antes de entregarla, identificar versiones compatibles, objeto de aceptación, exclusiones y pendientes con destino/responsable. Un manifiesto organiza una entrega; no la aprueba ni exige copiar sus fuentes.

## Temas emergentes y recursos de operación

Cuando surjan asuntos que todavía no sean decisiones, usar candidatos o una sección del registro existente: identificador, origen, problema, relevancia, tratamiento, estado y vínculos. Distinguir identificado, en análisis, propuesto, diferido, descartado e incorporado. Incorporado no significa aprobado; registrar autoridad y alcance de la aceptación por separado.

Si un resultado acordado necesita operación repetible, proponer una guía y plantilla proporcional: campos, formatos, ejemplos sintéticos, errores frecuentes, validación, recuperación y límites. Distinguir plantilla vacía, demostración y archivo real autorizado. Una plantilla revisada no acredita importación o funcionamiento en el sistema destino. No activar manuales por seleccionar un módulo.
