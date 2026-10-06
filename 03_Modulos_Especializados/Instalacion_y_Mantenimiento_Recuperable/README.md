# Instalación, configuración y mantenimiento recuperable de sistemas

## Activación y límites

Seleccionar cuando un proyecto deba montar, configurar, actualizar, reparar o retirar componentes, con scripts o procedimientos manuales. Puede combinarse con [procesos](../Procesos_y_Flujos/README.md) y [evaluación de soluciones](../Evaluacion_de_Productos_y_Soluciones/README.md).

Es una metodología seleccionable, no un instalador, una autorización operativa ni un método completo de desarrollo de software. No exige sistema operativo, proveedor, modelo, interfaz o herramienta particular. Adaptar los controles al riesgo; un procedimiento pequeño puede usar secciones en documentos existentes.

Los criterios proceden de aprendizajes de montaje y depuración; no implican que cualquier sistema que los adopte haya sido probado. Distinguir diseño, implementación, simulación y operación real. Cada proyecto mantiene sus pruebas pendientes y valida las recomendaciones en su propio entorno.

## 1. Inventario, requisitos y dependencias

Para profundizar hasta contratos, ejemplos comentados y pruebas, consultar [referencias técnicas y adaptación](REFERENCIAS_TECNICAS.md). El núcleo PowerShell y sus pruebas están incluidos en el kit, sin depender de otros proyectos.

Antes de intervenir, observar componentes, versiones, configuración, servicios, datos y recursos compartidos. Definir alcance autorizado, entorno objetivo, permisos mínimos, restricciones y criterio de aceptación. Contrastar requisitos y comportamiento de herramientas externas con sus fuentes oficiales vigentes.

Separar requisitos para abrir una herramienta de los necesarios para instalar sus componentes. Identificar dependencias y operaciones manuales; el fallo de una dependencia produce un bloqueo explicado, no múltiples errores independientes. Continuar ramas independientes solo si es seguro.

Usar la [ficha de configuración y operación](../../04_Recursos_Reutilizables/Plantillas/08_CONFIGURACION_Y_OPERACION.md). El inventario y el estado observado no autorizan cambios.

## 2. Detectar, instalar/configurar y verificar

Separar responsabilidades: la interfaz u orquestador coordina; cada operación modifica un componente delimitado; el verificador observa y entrega evidencia. Reutilizar la misma comprobación antes y después de instalar o reparar.

Detectar antes de modificar. Omitir partes sanas y procurar idempotencia: repetir no duplica recursos ni destruye configuraciones. No confundir presencia de un archivo, proceso o tarea con configuración correcta o funcionamiento.

Verificar niveles aplicables:

1. Presencia y versión.
2. Configuración frente a lo esperado.
3. Funcionamiento mediante una prueba mínima autorizada.
4. Evidencia fechada del resultado.

Registrar los niveles no aplicables con fundamento. Los instaladores externos y pasos manuales requieren orientación sobre valores esperados y una reverificación; abrir el asistente o confirmar un clic no demuestra éxito.

## 3. Diagnóstico, reparación y reanudación

Un resultado debe identificar componente, estado, nivel alcanzado, código estable, causa observada, evidencia, acción recomendada, necesidad de intervención y posibilidad de reparación automática. Evitar que la interfaz interprete texto libre para decidir acciones.

Estados útiles, adaptables al proyecto: ausente, incompleto, mal configurado, detenido, desactualizado, correcto, bloqueado, manual y no verificable. No etiquetar como correcto lo que no pudo comprobarse.

Las operaciones relevantes generan registros fechados: versión, entorno, inicio, término, resultado y ruta de evidencia. Explicar si la consola muestra salida del proceso, lectura del log o consultas a servicios; no inventar progreso. Sanear secretos antes de mostrar o persistir, sin prometer protección de canales externos no controlados.

Reparar por causa y con alcance acotado, vista previa cuando corresponda y verificación posterior. No reinstalar todo por defecto ni detener procesos ajenos solamente porque ocupen un puerto.

Si el avance debe sobrevivir un reinicio, guardar parámetros no secretos, resultados, último punto verificado y referencias a logs en estado persistente fuera de archivos efímeros. Definir ubicación y permisos según el entorno, escritura atómica y esquema versionado. Respaldar antes de migrar; conservar evidencia de corrupción; no sobrescribir esquemas futuros desconocidos.

El estado guardado ayuda a reanudar, pero no sustituye observar nuevamente los recursos. Un checkpoint solo incluye unidades verificadas y se revalida antes de omitirlas. Definir detención segura, fallos recuperables y cómo continuar sin repetir partes sanas. Separar operaciones de la interfaz para evitar bloquearla o interrumpir escrituras críticas.

## 4. Datos, propiedad y reversión

Registrar qué existía antes, qué se creó y qué se modificó. Distinguir recursos propios, compartidos y de procedencia desconocida. No atribuir propiedad por nombre o ruta; conservar lo desconocido y compartido salvo autorización específica.

Una reversión restaura recursos modificados desde evidencia anterior suficiente; no los elimina como sustituto. Si no puede demostrarse restauración exacta, declarar el límite y bloquear esa acción.

Para retiro o limpieza: inventario → vista previa → protección de datos → autorización exacta → acciones en orden inverso de dependencias → comprobación posterior → informe. Preferir mecanismos recuperables. No eliminar los logs dentro de la operación que documentan.

Antes de retirar datos, comprobar una exportación consistente y recuperable o registrar una renuncia explícita separada. Una copia existente no demuestra integridad, vigencia ni capacidad de restauración. Evitar copias mientras servicios escriben sin un mecanismo de consistencia apropiado. No guardar claves en fichas ordinarias.

Solo registrar retiro completo después de observar ausencia y residuos pertinentes. Volver a verificar al reanudar. Repetir una operación sobre recursos ya ausentes debe ser inocuo.

## 5. Pruebas, versiones y entrega

Utilizar [implementación y aceptación](../../04_Recursos_Reutilizables/Plantillas/10_IMPLEMENTACION_Y_ACEPTACION.md) y [continuidad y trazabilidad](../../02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md); no crear otro expediente.

Definir pruebas proporcionales: uso normal, configuración incorrecta, dependencia caída, interrupción, reapertura, estado corrupto, actualización y reversión cuando apliquen. Los ensayos de fallo usan datos y recursos controlados, sin intervenir producción por defecto. Verificar limpieza de recursos temporales.

Las regresiones aisladas pueden automatizarse con permisos mínimos y registros disponibles incluso si fallan. Probar en el intérprete y entorno de ejecución previstos; análisis estático o simulación no sustituyen funcionamiento real. Comprobar también que la simulación detecte errores de conexión entre componentes que pretende cubrir.

Mostrar versión y revisión ejecutadas; distinguir versión de la aplicación y esquema del estado. Registrar cambios entregables y compatibilidad, sin incrementar versión por cada edición menor ni declarar estable una entrega sin su criterio de cierre.

La entrega identifica componentes correctos, bloqueados, manuales y fallidos, pruebas realizadas, pendientes, riesgos, responsable y siguiente acción autorizada. Un informe exportable debe ser comprensible y excluir secretos.

## Cierre del módulo en un proyecto

El proyecto define escenarios y cantidad de ciclos pertinentes, no una cifra universal. Para afirmar recuperación operativa debe demostrar en el entorno objetivo que puede diagnosticar un fallo, preservar evidencia, corregirlo y retomar sin dañar recursos conservados. Para afirmar reversión, probar ausencia/restauración e integridad de lo protegido.

Si faltan pruebas reales, entregar como implementado o preparado con validación pendiente, no como estable. Convertir resultados posteriores en reglas preventivas solo con fundamento y autorización; no trasladar datos del caso a la biblioteca.

## Organización documental del módulo

Antes de crear carpetas, aplicar la [estructura base e integración de módulos](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md). Este árbol muestra ubicaciones candidatas dentro de un único proyecto, no otro expediente completo. Reutilizar rutas existentes mediante un mapa de equivalencias; crear solo espacios que recibirán resultados del trabajo autorizado.

```text
docs/
├── 01-requisitos/sistema/               alcance y requisitos operativos
├── 03-arquitectura/sistema/             contratos, dependencias y plan
├── 04-operacion/sistema/                instalación, diagnóstico y reversión
└── 07-evidencias/sistema/               resultados y evidencia seleccionada
scripts/                                operaciones y verificadores mantenibles
config/                                 configuración sin secretos
schemas/                                contratos y esquemas si se necesitan
tests/                                  pruebas automatizadas y datos sintéticos
data/state/                             estado durable y checkpoints
data/backups/                           respaldos controlados
logs/                                   registros operativos
temp/                                   temporales regenerables
deliverables/                           documentación/paquete aprobado
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Inventario, contratos y plan | `docs/01-requisitos/sistema/` y `docs/03-arquitectura/sistema/` | Separar observado y esperado |
| Operaciones y verificadores | `scripts/` o estructura técnica existente | Solo si implementación autorizada |
| Configuración y esquemas | `config/` y `schemas/` | Crear solo cuando existan; sin secretos |
| Pruebas y fixtures | `tests/` | Datos sintéticos; no guardar resultados como prueba fuente |
| Estado y checkpoints | `data/state/` o ruta operativa definida | Ubicación durable con permisos; nunca solo `temp/` |
| Logs y evidencia | `logs/` y `docs/07-evidencias/sistema/` | Enlazar o preservar la evidencia necesaria; sanear secretos |
| Respaldos y temporales | `data/backups/` y `temp/` | Distinguir retención y carácter regenerable |
| Entrega aprobada | `deliverables/` | Documentar versión, límites y operación |

Estas rutas describen el expediente y desarrollo; la instalación real puede requerir ubicaciones fuera del proyecto, que deben declararse y autorizarse por separado. No intervenir recursos existentes para ajustarlos al ejemplo. Si se adapta código del kit, conservar su versión, atribuciones y pruebas; no modificar la biblioteca maestra.

Fuentes, memoria, decisiones, preguntas, roadmap y evidencias compartidas tienen una ubicación vigente por materia. No crear registros de gobierno por cada módulo. Un trabajo pequeño puede usar secciones en archivos existentes, conservando separación de estados y trazabilidad.

## Alcance y aceptación adaptados

Aplicar el [acuerdo común de trabajo por módulo](../README.md). Consultar este método puede limitarse a diagnóstico o planificación. Instalaciones, reparación, retiro y ensayos requieren alcance operativo autorizado; las garantías de recuperación necesitan evidencia correspondiente. Los árboles y tablas de resultados son orientativos: reutilizar ubicaciones y registros comunes, sin producir todo por defecto. Verificar el entregable acordado y declarar límites; si surge otra necesidad, revisar únicamente sus efectos dentro de la autorización vigente.
