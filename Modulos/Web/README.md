# Módulo de sitios y portales web

## Activación

Seleccionar cuando el proyecto incluya estructura de un sitio, portal o navegación web. No usar por defecto en un expediente documental.

Orden según necesidad:
1. [Levantamiento público](LEVANTAMIENTO_PUBLICO.md): información existente o ausente.
2. [Arquitectura y navegación](ARQUITECTURA_Y_NAVEGACION.md): páginas, bloques, vistas, etiquetas y accesos.
3. [Prototipos HTML y validación](PROTOTIPOS_HTML_Y_VALIDACION.md): hipótesis navegable cuando esté autorizada.

Relacionar decisiones de agrupación, etiquetas y recorridos con necesidades/evidencia y comprobación pendiente en [arquitectura](ARQUITECTURA_Y_NAVEGACION.md). La [guía de validación](PROTOTIPOS_HTML_Y_VALIDACION.md) concreta tareas, estados de error y accesibilidad inicial; aplicarlos solo al resultado y nivel de prueba acordados, sin afirmar eficacia o conformidad por observar referentes.

Complementar con investigación, análisis de fuentes, diagramas y contenidos de los métodos transversales. Elegir plataforma y funcionalidades después de definir necesidades, operación y límites. Este módulo no establece CMS, hosting, colores, áreas ni servicios de una organización.

## Conducción entre unidades

Además de la [conducción común](../README.md#continuidad-entre-unidades-y-fases): Al entregar levantamiento, arquitectura o prototipo, explicar qué permite decidir y recomendar la siguiente unidad pertinente; no activar HTML, instalación o publicación sin alcance autorizado.

## Organización documental del módulo

Rutas candidatas, que se integran en el esquema único del proyecto según «[Organización al combinar módulos](../README.md#organización-al-combinar-módulos)»; no son una instrucción de creación.

```text
Documentos/
├── 00 Contexto/Fuentes/                 levantamiento y fuentes compartidas
├── 02 Diseño/Web/
│   ├── Contenidos/                     inventario y borradores por ubicación
│   └── Recursos/                       inventario de imágenes y derechos
├── 03 Arquitectura/Web/                 jerarquía, navegación y flujos
└── 07 Evidencias/Web/                   cobertura y pruebas de tareas
prototypes/web/                         HTML auxiliar y sus instrucciones
Entregables/                            briefs y propuestas aprobados
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Levantamiento público y cobertura | `Documentos/00 Contexto/Fuentes/` y análisis enlazado | Separar extracción de interpretación |
| Mapas y flujos | `Documentos/03 Arquitectura/Web/` | Identificadores coherentes con prototipo |
| Textos y recursos | `Documentos/02 Diseño/Web/` | Inventarios, borradores, créditos y derechos |
| HTML auxiliar | `prototypes/web/` | Solo cuando esté autorizado; incluir README de alcance |
| Pruebas y observaciones | `Documentos/07 Evidencias/Web/` | Separar controles estáticos, visuales y con usuarios |
| Briefs y propuesta aprobada | `Entregables/` | Identificar versión y objeto de aprobación |

No ubicar la maqueta auxiliar como producto de producción en `src/`. Si se autoriza desarrollo, definir `src/`, configuración y pruebas según la tecnología elegida. Los originales gráficos tienen ubicación única; los derivados usados por el prototipo deben indicar origen y versión.

## Alcance y aceptación adaptados

Además del [acuerdo de trabajo por módulo](../README.md#acuerdo-de-trabajo-por-módulo): Levantamiento, arquitectura, contenidos, prototipo y desarrollo son alcances distinguibles; seleccionar solo los necesarios. No activar diseño final, programación, formularios reales, servicios ni publicación por seleccionar este módulo.

## Correspondencia de maqueta y especificación

Una maqueta auxiliar puede cubrir solo parte de la especificación vigente. Declarar modelo y versión representados, pantallas/estados incluidos, exclusiones y cambios posteriores no incorporados. Actualizar su guía al cambiar ejemplos o navegación; identificar origen, condición referencial y derechos de recursos. No afirmar sincronización total por compartir un modelo de categorías.

Separar elaboración, verificación visual, prueba de navegación simulada, aceptación y funcionamiento del motor. Un estado de compra dibujado no acredita pago, inventario o política real. Aplicar el método de organización y continuidad para actualizar pendientes y límites, sin exigir otra maqueta ni un registro adicional.
