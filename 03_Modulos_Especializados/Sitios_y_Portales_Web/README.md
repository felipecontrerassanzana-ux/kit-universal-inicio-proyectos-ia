# Módulo de sitios y portales web

## Activación

Seleccionar cuando el proyecto incluya estructura de un sitio, portal o navegación web. No usar por defecto en un expediente documental.

Orden según necesidad:
1. [Levantamiento público](LEVANTAMIENTO_PUBLICO.md): información existente o ausente.
2. [Arquitectura y navegación](ARQUITECTURA_Y_NAVEGACION.md): páginas, bloques, vistas, etiquetas y accesos.
3. [Prototipos HTML y validación](PROTOTIPOS_HTML_Y_VALIDACION.md): hipótesis navegable cuando esté autorizada.

Relacionar decisiones de agrupación, etiquetas y recorridos con necesidades/evidencia y comprobación pendiente en [arquitectura](ARQUITECTURA_Y_NAVEGACION.md). La [guía de validación](PROTOTIPOS_HTML_Y_VALIDACION.md) concreta tareas, estados de error y accesibilidad inicial; aplicarlos solo al resultado y nivel de prueba acordados, sin afirmar eficacia o conformidad por observar referentes.

Complementar con investigación, análisis de fuentes, diagramas y contenidos de los métodos transversales. Elegir plataforma y funcionalidades después de definir necesidades, operación y límites. Este módulo no establece CMS, hosting, colores, áreas ni servicios de una organización.

La continuidad de este módulo usa la MP única del proyecto según el [protocolo 04](../../01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md): establecerla en primera persistencia autorizada, actualizar cambios materiales y comprobar recorrido afectado antes de transitar. No generar otra MP ni declarar continuidad comprobada solo por producir entregables.

## Conducción entre unidades

Aplicar el [acuerdo común de continuidad](../README.md) en todas las transiciones pertinentes. Al entregar levantamiento, arquitectura o prototipo, explicar qué permite decidir y recomendar la siguiente unidad pertinente; no activar HTML, instalación o publicación sin alcance autorizado. Comunicar el siguiente paso en la entrega, no solo guardarlo en archivos; proceder dentro del permiso vigente o pedir la decisión mínima antes de lo dependiente. No imponer todas las fases ni nuevas aprobaciones por rutina.

## Organización documental del módulo

Aplicar primero el [recorrido común de organización](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos por naturaleza: funciones, ubicaciones/nombres, estados/transiciones, publicación y revisión de crecimiento. Las rutas siguientes son candidatas y se integran en el esquema único existente, no habilitan otro expediente ni publicación.

Antes de crear carpetas, aplicar la [estructura base e integración de módulos](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md). Este árbol muestra ubicaciones candidatas dentro de un único proyecto, no otro expediente completo. Reutilizar rutas existentes mediante un mapa de equivalencias; crear solo espacios que recibirán resultados del trabajo autorizado.

```text
Documentos/
├── 00_Contexto/Fuentes/                 levantamiento y fuentes compartidas
├── 02_Diseño/Web/
│   ├── Contenidos/                     inventario y borradores por ubicación
│   └── Recursos/                       inventario de imágenes y derechos
├── 03_Arquitectura/Web/                 jerarquía, navegación y flujos
└── 07_Evidencias/Web/                   cobertura y pruebas de tareas
prototypes/web/                         HTML auxiliar y sus instrucciones
Entregables/                            briefs y propuestas aprobados
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Levantamiento público y cobertura | `Documentos/00_Contexto/Fuentes/` y análisis enlazado | Separar extracción de interpretación |
| Mapas y flujos | `Documentos/03_Arquitectura/Web/` | Identificadores coherentes con prototipo |
| Textos y recursos | `Documentos/02_Diseño/Web/` | Inventarios, borradores, créditos y derechos |
| HTML auxiliar | `prototypes/web/` | Solo cuando esté autorizado; incluir README de alcance |
| Pruebas y observaciones | `Documentos/07_Evidencias/Web/` | Separar controles estáticos, visuales y con usuarios |
| Briefs y propuesta aprobada | `Entregables/` | Identificar versión y objeto de aprobación |

No ubicar la maqueta auxiliar como producto de producción en `src/`. Si se autoriza desarrollo, definir `src/`, configuración y pruebas según la tecnología elegida. Los originales gráficos tienen ubicación única; los derivados usados por el prototipo deben indicar origen y versión.

Fuentes, memoria, decisiones, preguntas, roadmap y evidencias compartidas tienen una ubicación vigente por materia. No crear registros de gobierno por cada módulo. Un trabajo pequeño puede usar secciones en archivos existentes, conservando separación de estados y trazabilidad.

## Alcance y aceptación adaptados

Aplicar el [acuerdo común de trabajo por módulo](../README.md). Levantamiento, arquitectura, contenidos, prototipo y desarrollo son alcances distinguibles; seleccionar solo los necesarios. No activar diseño final, programación, formularios reales, servicios ni publicación por seleccionar este módulo. Los árboles y tablas de resultados son orientativos: reutilizar ubicaciones y registros comunes, sin producir todo por defecto. Verificar el entregable acordado y declarar límites; si surge otra necesidad, revisar únicamente sus efectos dentro de la autorización vigente.

## Correspondencia de maqueta y especificación

Una maqueta auxiliar puede cubrir solo parte de la especificación vigente. Declarar modelo y versión representados, pantallas/estados incluidos, exclusiones y cambios posteriores no incorporados. Actualizar su guía al cambiar ejemplos o navegación; identificar origen, condición referencial y derechos de recursos. No afirmar sincronización total por compartir un modelo de categorías.

Separar elaboración, verificación visual, prueba de navegación simulada, aceptación y funcionamiento del motor. Un estado de compra dibujado no acredita pago, inventario o política real. Aplicar el método de organización y continuidad para actualizar pendientes y límites, sin exigir otra maqueta ni un registro adicional.
