# Roadmap del kit

Mejoras propuestas y todavía no aplicadas, con la evidencia que las sostiene. Lo ya hecho está en el [CHANGELOG](../CHANGELOG.md) y en el [registro de mejoras](REGISTRO_MEJORAS_KIT.md); los casos citados, en [casos reales](CASOS_DE_TRASPASO.md). El estado operativo del mantenimiento sigue en la [memoria del kit](MEMORIA_PERSISTENTE_KIT.md).

Una mejora entra aquí cuando se propone y sale cuando se aplica o se descarta, con una línea que diga cuál de las dos. Las que cambian reglas del núcleo se agrupan en una sola versión; las de comandos y herramientas no cambian la versión.

Las propuestas de estructura se apoyan en la [revisión integral del 2026-10-13](REVISION_INTEGRAL_2026-10-13.md), que leyó completo lo vigente, y en las decisiones que el responsable tomó ese día sobre sus siete preguntas.

## Criterio de prioridad

- **Alta:** un caso real mostró el problema más de una vez, o hay riesgo de que una sesión actúe mal.
- **Media:** un caso real lo mostró una vez, o reduce un costo conocido.
- **Baja:** viene de una revisión documental, sin caso real que lo confirme.

## Versión en preparación

El responsable autorizó prepararla y pidió verla antes de integrarla. Reúne los cambios que tocan reglas del núcleo.

| ID | Mejora | Evidencia y decisión | Prioridad | Estado |
|---|---|---|---|---|
| RK-05 | Un solo bloque completo de reglas para copiar, en lugar de seis copias. Los demás iniciadores remiten a él | Revisión, parte 2: un bloque de catorce reglas copiado seis veces, unos 28 KB sobrantes en el núcleo. Decisión: el kit sigue sirviendo para pegar en un chat sin archivos, pero con un solo bloque | Alta | En preparación |
| RK-01 | Una línea de estado en el archivo de reglas que se carga en cada sesión, con el estado y la versión del kit, que remite a la memoria. Los demás documentos enlazan y no repiten | C-03 y C-04: doce o trece documentos por cada cambio. C-05: la pausa no estaba en los archivos de entrada. Revisión, parte 2: el núcleo decía dos cosas opuestas. Decisión: aceptada como regla | Alta | En preparación |
| RK-02 | Que adoptar una versión reemplace el bloque de reglas del proyecto en vez de sumarle una sección | C-03: `AGENTS.md` de 16 KB. La regla ya existe en el método de organización; falta en `/kit-adoptar` | Alta | En preparación |
| RK-03 | Sacar del núcleo el contenido de traspasos y llevarlo al módulo de migración | C-03. Revisión: cinco párrafos del prompt de reanudación, 27 casillas del checklist, el 29 % del manual | Media | En preparación |
| RK-04 | Módulo de migración con una ruta operativa corta y un anexo de referencia, sin borrar nada | C-01, C-02 y C-05. Revisión, parte 4: corte por secciones. Decisión: no se prevé un traspaso con copia; pasa a anexo | Media | En preparación |
| RK-15 | Sacar los perfiles de aplicación del módulo de migración: el núcleo y el adaptador dependen de ellos | Revisión, parte 4 | Media | En preparación, junto con RK-04 |

## Comandos y herramientas

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-07 | Observar en uso real `/kit-iniciar`, `/kit-pausar` y la bitácora de `/kit-cierre`. `/kit-iniciar` es el más pesado y el de todo proyecto nuevo | Ninguno se ha ejecutado sobre un proyecto | Alta | Pendiente de casos |
| RK-16 | Que `/kit-revisar` diga qué hacer con Git, cómo tratar una carpeta local fuera de Git y que pida anotar riesgos y preguntas en cada parte | C-07 | Baja | Propuesta |
| RK-17 | Que `instalar.py` retire los comandos instalados que ya no existen en el kit | Revisión, parte 5 | Baja | Propuesta |
| RK-09 | Guardar periódicamente el detalle de horas por proyecto, porque la aplicación puede depurar sus registros | Sin caso todavía; riesgo conocido | Baja | Propuesta |
| RK-10 | Estimar la duración de un proyecto o etapa a partir de la historia de horas | Pedido del responsable. Hoy hay dos días de datos | Baja | Esperar historia suficiente |

## Registros del mantenimiento

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-06 | Separar en el CHANGELOG los cambios de método del registro operativo. Su orden es mixto y las unidades sin cambio de versión siguen entrando en él | Revisión, registros históricos | Baja | Parcial |

## Pruebas que faltan

| ID | Prueba | Por qué importa | Estado |
|---|---|---|---|
| RK-11 | Recibir un proyecto con metodología propia extensa y trabajo activo | Los tres recibidos están detenidos o recién retomados | Siguiente caso propuesto: PhoenixMultiAgentMethodology |
| RK-12 | Traspaso con copia entre carpetas o hacia una aplicación sin acceso al disco | Es el caso del anexo de migración, y nunca se ejecutó | Sin fecha; el responsable no lo prevé |
| RK-13 | Bloqueo técnico de pausa en un proyecto real | Solo se observó en una carpeta de prueba | Sin fecha |

## Pendientes condicionados

- Datos del proyecto de origen en el código del núcleo de Windows y nombres en sus metadatos de procedencia. Decisión del responsable: se dejan hasta que haya una distribución.
- De la revisión documental de la versión 2.5.24 quedan, con prioridad baja: perfiles de aplicación sin fecha de revalidación y criterios mínimos de recepción no obligatorios. Las ubicaciones `docs/07-evidencias/` y `prototypes/`, que los módulos usan y el árbol de referencia no trae, se corrigen en la versión en preparación.

## Cerradas

| ID | Qué pasó |
|---|---|
| RK-14 | Aplicada: revisión integral del 2026-10-13 |
| RK-08 | Aplicada en el lote MK-054: el manual explica que una decisión la escribe el responsable |
| Inventario sin exclusiones | Aplicada en el lote MK-054: `/kit-recibir` y `/kit-revisar` excluyen entornos, dependencias y perfiles |
| Carpeta vacía en los métodos | Resuelta: era local y se borró |

## Reglas de trabajo del mantenimiento

- Agrupar los cambios: varias correcciones chicas van en una sola solicitud de revisión.
- Subir la versión solo cuando cambia una regla del núcleo.
- Integrar en la rama principal antes de adoptar en un proyecto.
- No agregar una regla sin un fallo observado que la justifique.
