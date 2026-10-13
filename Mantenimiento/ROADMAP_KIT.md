# Roadmap del kit

Mejoras propuestas y todavía no aplicadas, con la evidencia que las sostiene. Lo ya hecho está en el [CHANGELOG](../CHANGELOG.md) y en el [registro de mejoras](REGISTRO_MEJORAS_KIT.md); los casos citados, en [casos reales](CASOS_DE_TRASPASO.md). El estado operativo del mantenimiento sigue en la [memoria del kit](MEMORIA_PERSISTENTE_KIT.md).

Una mejora entra aquí cuando se propone y sale cuando se aplica o se descarta, con una línea que diga cuál de las dos. Las que cambian reglas del núcleo se agrupan en una sola versión; las de comandos y herramientas no cambian la versión.

## Criterio de prioridad

- **Alta:** un caso real mostró el problema más de una vez, o hay riesgo de que una sesión actúe mal.
- **Media:** un caso real lo mostró una vez, o reduce un costo conocido.
- **Baja:** viene de una revisión documental, sin caso real que lo confirme.

## Antes de todo lo demás

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-14 | Que el mantenedor lea el kit completo, con `/kit-revisar` sobre el propio repositorio, y revise este roadmap con esa lectura | El diagnóstico y los cambios de 2.5.26 y 2.5.27 se hicieron habiendo leído alrededor de un tercio del contenido; detalle en el [documento de continuidad](CONTINUIDAD_2026-10-13.md) | Alta | Primera tarea de la próxima sesión |

## Estructura del núcleo

Las propuestas de esta sección tocan archivos que el mantenedor aún no leyó completos; son hipótesis hasta cerrar RK-14.

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-01 | Que el proyecto registre su estado y la versión del kit en un solo lugar, y que ese lugar sea el archivo que se carga en cada sesión. Los demás documentos lo enlazan | C-03 y C-04: doce o trece documentos editados por cada cambio de estado o de versión. C-05: la pausa no estaba en los archivos de entrada | Alta | Propuesta |
| RK-02 | Que adoptar una versión no agregue una sección al `AGENTS.md` del proyecto. Las reglas vigentes se mantienen en un solo bloque que se actualiza | C-03: `AGENTS.md` de 16 KB con una sección por adopción, cargado en cada sesión | Alta | Propuesta |
| RK-03 | Separar del núcleo el contenido que trata de traspasos, para que un proyecto que no migra no tenga que leerlo ni adoptarlo | C-03: casi todo lo agregado entre 2.5.20 y 2.5.27 no aplicaba al proyecto | Media | Propuesta |
| RK-04 | Recortar el módulo de migración: una ruta operativa corta y un anexo de referencia | C-01, C-02 y C-05: recepción correcta con un comando breve. El módulo pesa 69 KB y su iniciador pide leerlo íntegro | Media | Propuesta; esperar un caso con copia entre carpetas |
| RK-05 | Una sola fuente para las reglas repetidas en el iniciador, el prompt de inicio, la plantilla de reglas y el protocolo de reanudación | Revisión documental previa; la plantilla breve es un derivado, no la deduplicación | Baja | Propuesta |
| RK-06 | Separar en el CHANGELOG los cambios de método del registro operativo antiguo | Revisión documental previa. Tratado en parte: los registros de mantenimiento ya están aparte y no se copian identificadores nuevos | Baja | Parcial |

## Comandos y herramientas

| ID | Mejora | Evidencia | Prioridad | Estado |
|---|---|---|---|---|
| RK-07 | Observar en uso real los comandos que aún no se han probado: `/kit-iniciar`, `/kit-revisar`, `/kit-pausar` y la bitácora de `/kit-cierre` | Ninguno se ha ejecutado sobre un proyecto | Alta | Pendiente de casos |
| RK-08 | Explicar en el manual de usuario que una decisión debe escribirla el responsable: el texto pegado solo no se toma como decisión | C-02, C-03 y C-05: cuatro idas y vueltas por esa causa | Media | Propuesta |
| RK-09 | Guardar periódicamente el detalle de horas por proyecto, porque la aplicación puede depurar sus registros | Sin caso todavía; riesgo conocido | Baja | Propuesta |
| RK-10 | Estimar la duración de un proyecto o etapa a partir de la historia de horas | Pedido del responsable. Hoy hay dos días de datos | Baja | Esperar historia suficiente |

## Pruebas que faltan

| ID | Prueba | Por qué importa | Estado |
|---|---|---|---|
| RK-11 | Recibir un proyecto con metodología propia extensa y trabajo activo | Los tres recibidos están detenidos o recién retomados | Siguiente caso propuesto: PhoenixMultiAgentMethodology |
| RK-12 | Traspaso con copia entre carpetas o hacia una aplicación sin acceso al disco | Es el caso para el que existe el módulo de migración, y nunca se ejecutó | Sin fecha |
| RK-13 | Bloqueo técnico de pausa en un proyecto real | Solo se observó en una carpeta de prueba | Sin fecha |

## Pendientes de la revisión documental de la versión 2.5.24

Se conservan como propuestas de prioridad baja hasta que un caso real los confirme: carpeta vacía sin referencia en los métodos transversales, perfiles de aplicación sin fecha de revalidación, criterios mínimos de recepción no obligatorios y ubicaciones usadas que no figuran en el árbol de referencia.

## Reglas de trabajo del mantenimiento

- Agrupar los cambios: varias correcciones chicas van en una sola solicitud de revisión.
- Subir la versión solo cuando cambia una regla del núcleo.
- Integrar en la rama principal antes de adoptar en un proyecto.
- No agregar una regla sin un fallo observado que la justifique.
