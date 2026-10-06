# Módulo de procesos y flujos

## Activación

Usar cuando se necesite comprender o formular tareas, responsables, decisiones, entradas, salidas y excepciones. Puede complementar proyectos documentales, sistemas o servicios.

## Secuencia específica

1. Definir inicio, fin, unidad de trabajo y responsable del proceso.
2. Separar proceso actual observado y proceso propuesto. Identificar declaraciones aún no contrastadas.
3. Levantar actores, acciones, entradas, salidas, condiciones, dependencias y excepciones.
4. Representar por niveles usando [diagramas y modelos](../../02_Metodos_Transversales/DIAGRAMAS_Y_MODELOS.md). Rotular condiciones y diferenciar decisiones humanas de reglas del sistema.
5. Recorrer casos normales, alternativos y de error con responsables. Buscar traspasos sin dueño, ciclos, decisiones ambiguas y salidas indefinidas.
6. Validar cambios y capacidades operativas antes de automatizar; un diagrama no implementa el proceso.

Usar la [ficha de mapas y flujos](../../04_Recursos_Reutilizables/Plantillas/04_MAPAS_FLUJOS_Y_MODELO.md). Mermaid es una opción, no una exigencia; incorporar alternativa textual. No adoptar una notación especializada sin cumplir sus convenciones.

## Organización documental del módulo

Antes de crear carpetas, aplicar la [estructura base e integración de módulos](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md). Este árbol muestra ubicaciones candidatas dentro de un único proyecto, no otro expediente completo. Reutilizar rutas existentes mediante un mapa de equivalencias; crear solo espacios que recibirán resultados del trabajo autorizado.

```text
docs/
├── 00-contexto/fuentes/                 observaciones y antecedentes autorizados
├── 01-requisitos/procesos/              alcance, actores y condiciones
├── 03-arquitectura/procesos/            mapas actuales y propuestos
├── 04-operacion/procesos/               procedimientos y excepciones
└── 07-evidencias/procesos/              recorridos y validaciones
deliverables/                           procedimientos o mapas aprobados
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Levantamiento y actores | Fuentes compartidas y `docs/01-requisitos/procesos/` | No guardar información sensible sin controles |
| Mapas actuales/propuestos | `docs/03-arquitectura/procesos/` | Distinguir observación de hipótesis |
| Procedimiento operativo | `docs/04-operacion/procesos/` | Crear cuando se formule uso y responsabilidades |
| Casos recorridos y validación | `docs/07-evidencias/procesos/` | Registrar entradas, excepciones y resultado |
| Mapas/procedimientos aprobados | `deliverables/` | Enlazar el registro de decisión común |

Un proceso descrito en un informe mantiene un modelo fuente único. Si se automatiza, el código y sus pruebas pertenecen a las ubicaciones técnicas del proyecto; no crear una segunda memoria ni tratar el mapa como implementación.

Fuentes, memoria, decisiones, preguntas, roadmap y evidencias compartidas tienen una ubicación vigente por materia. No crear registros de gobierno por cada módulo. Un trabajo pequeño puede usar secciones en archivos existentes, conservando separación de estados y trazabilidad.
