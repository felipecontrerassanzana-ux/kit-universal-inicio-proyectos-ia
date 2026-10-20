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

## Compatibilidad y cambios del entorno

Fijar referencia del entorno para el alcance necesario: componente/versión, intérprete o modalidad, configuración pertinente, contratos/esquemas, dependencias y permisos efectivos. Separar entorno previsto y observado con fecha/evidencia; no guardar secretos ni inventariar recursos ajenos. Una versión admitida en documentación no acredita integración comprobada en ese equipo.

Al reanudar o cambiar un componente, comparar con esa referencia y registrar efecto sobre la comprobación previa:

| Cambio pertinente | Pregunta de impacto | Tratamiento de evidencia |
|---|---|---|
| Versión, esquema o contrato | ¿Conserva entradas, salidas y comportamiento requeridos? | Revisar compatibilidad y repetir controles afectados; no aceptar esquema futuro por inferencia |
| Configuración, ruta o dependencia | ¿El resultado anterior representa el recurso actual? | Reobservar lo necesario; delimitar evidencia aún válida y pruebas dependientes pendientes |
| Permiso, cuenta o modalidad | ¿La acción sigue habilitada y accesible? | Contrastar autorización y acceso efectivo, sin restaurar permisos ni conectar servicios automáticamente |
| Solo texto/documentación | ¿Cambió criterio o efecto operativo, o solo explicación? | Mantener pruebas no afectadas con fundamento; no repetir ensayo por edición menor |
| Diferencia desconocida | ¿Puede identificarse el entorno/corte suficiente? | Limitar conclusión dependiente y proponer comprobación útil; no declarar correcto lo no verificable |

Reutilizar inventario, configuración y evidencia del proyecto, sin matriz obligatoria nueva. Revalidar solo lo que cambio, vigencia o riesgo justifique; un resultado histórico auténtico puede no cubrir el estado actual. No invalidar toda evidencia por defecto ni actualizar huellas para ocultar diferencias. Si la compatibilidad no está resuelta, mantener esa acción pendiente y continuar únicamente unidades independientes autorizadas.

Ejemplo sintético: cambia el intérprete, pero el procedimiento anterior se probó en otro. La presencia de ambos no demuestra equivalencia; identificar contrato y prueba mínima pertinente, con permiso propio antes de ejecutarla. Actualizar la guía por sí solo no acredita esa prueba.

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

Estado técnico y checkpoints no sustituyen la MP documental, decisiones ni permisos humanos; enlazar ambos desde fuentes responsables. El estado guardado ayuda a reanudar, pero no sustituye observar nuevamente los recursos. Un checkpoint solo incluye unidades verificadas y se revalida antes de omitirlas. Definir detención segura, fallos recuperables y cómo continuar sin repetir partes sanas. Separar operaciones de la interfaz para evitar bloquearla o interrumpir escrituras críticas.

## 4. Datos, propiedad y reversión

Registrar qué existía antes, qué se creó y qué se modificó. Distinguir recursos propios, compartidos y de procedencia desconocida. No atribuir propiedad por nombre o ruta; conservar lo desconocido y compartido salvo autorización específica.

Una reversión restaura recursos modificados desde evidencia anterior suficiente; no los elimina como sustituto. Si no puede demostrarse restauración exacta, declarar el límite y bloquear esa acción.

Para retiro o limpieza: inventario → vista previa → protección de datos → autorización exacta → acciones en orden inverso de dependencias → comprobación posterior → informe. Preferir mecanismos recuperables. No eliminar los logs dentro de la operación que documentan.

**La vista previa de un borrado lista todo lo que el borrado arrastra, no solo lo que se quiere quitar.** Borrar una cuenta, un usuario, una carpeta o un registro puede llevarse todo lo que depende de él. En un gestor de contenidos como WordPress, borrar un usuario con su contenido borra sus entradas, sus páginas y sus medios, y entre ellas puede estar la portada del sitio. Antes de recomendar un borrado, ver esa lista por tipo de contenido y presentarla al responsable; si no se pudo ver, recomendar reasignar el contenido o desactivar la cuenta en vez de borrarla. Esta regla viene de un caso real en el que un borrado así se llevó la portada.

Antes de retirar datos, comprobar una exportación consistente y recuperable o registrar una renuncia explícita separada. Una copia existente no demuestra integridad, vigencia ni capacidad de restauración. Evitar copias mientras servicios escriben sin un mecanismo de consistencia apropiado. No guardar claves en fichas ordinarias.

Solo registrar retiro completo después de observar ausencia y residuos pertinentes. Volver a verificar al reanudar. Repetir una operación sobre recursos ya ausentes debe ser inocuo.

## Credenciales y controles en una intervención real

Para todo proyecto que interviene sistemas reales, como un servidor, un sitio publicado o una base de datos en uso:

- **Credenciales en un archivo local fuera de Git**, por ejemplo uno excluido en `.gitignore`, que la IA lee cuando las necesita. Nunca pegadas en el chat, que queda registrado. No abrir claves privadas: se usan sin leer su contenido.
- **Al cerrar la intervención,** borrar las cuentas temporales creadas para ella y vaciar el archivo de credenciales.
- **Preservar la evidencia antes de borrar:** una copia fechada, fuera del sistema, de lo que se va a eliminar.
- **Una autorización del responsable no equivale al modo de permisos de la herramienta.** Puede seguir pidiendo aprobación o bloqueando acciones sobre sistemas externos. Preverlo al planificar; el adaptador de cada aplicación dice cómo.

Viene de un solo caso real, el mismo de la versión 3.1.0; el mantenimiento del kit no lo reprodujo.

## Secuencias seguras

En una intervención el orden de los pasos decide si se puede volver atrás. Estas secuencias vienen de un caso real en que hacerlas al revés dejó un respaldo que no restauraba y un sitio caído; el mantenimiento del kit no las reprodujo.

- **Cambiar claves primero y respaldar después.** Un respaldo tomado antes de cambiar la clave de la base de datos guarda la configuración con la clave vieja: al restaurarlo, el sistema no puede conectarse. Si hace falta un respaldo previo como red de seguridad, tomar otro después del cambio y verificar que restaura.
- **Comprobar la compatibilidad antes de actualizar.** Antes de actualizar un complemento, un tema o una dependencia, mirar qué versión del intérprete exige, por ejemplo de PHP, y compararla con la del servidor. Una actualización que exige una versión más nueva puede botar el sistema completo. Tener a mano la versión anterior para volver.
- **Un cambio por vez, y comprobar después de cada uno.** Si algo falla, se sabe qué lo causó y qué revertir.
- **Respaldo restaurable antes de cualquier cambio destructivo.** Tener el archivo de respaldo no basta: comprobar que contiene lo necesario y que se puede restaurar.

Para un sistema comprometido, el recorrido completo está en el [anexo de respuesta a incidentes](ANEXO_RESPUESTA_A_INCIDENTES.md).

## 5. Pruebas, versiones y entrega

Utilizar [implementación y aceptación](../../04_Recursos_Reutilizables/Plantillas/10_IMPLEMENTACION_Y_ACEPTACION.md) y [continuidad y trazabilidad](../../02_Metodos_Transversales/Organizacion_y_Trazabilidad/ORGANIZACION_CONTENIDOS_Y_CONTINUIDAD.md); no crear otro expediente.

Definir pruebas proporcionales: uso normal, configuración incorrecta, dependencia caída, interrupción, reapertura, estado corrupto, actualización y reversión cuando apliquen. Los ensayos de fallo usan datos y recursos controlados, sin intervenir producción por defecto. Verificar limpieza de recursos temporales.

Las regresiones aisladas pueden automatizarse con permisos mínimos y registros disponibles incluso si fallan. Probar en el intérprete y entorno de ejecución previstos; análisis estático o simulación no sustituyen funcionamiento real. Comprobar también que la simulación detecte errores de conexión entre componentes que pretende cubrir.

Mostrar versión y revisión ejecutadas; distinguir versión de la aplicación y esquema del estado. Registrar cambios entregables y compatibilidad, sin incrementar versión por cada edición menor ni declarar estable una entrega sin su criterio de cierre.

La entrega identifica componentes correctos, bloqueados, manuales y fallidos, pruebas realizadas, pendientes, riesgos, responsable y siguiente acción autorizada. Un informe exportable debe ser comprensible y excluir secretos.

## Preparar y documentar recuperación o reversión

Antes de un ensayo acordado, definir fallo/cambio a cubrir, entorno y recursos delimitados, estado anterior recuperable, datos a proteger, criterio observable y detención segura. Identificar dependencias, herramientas de restauración, evidencia necesaria y responsable de intervención; comprobar acceso a recursos sin escribir secretos en el expediente. Si el procedimiento depende de una copia, registrar su corte y condiciones de consistencia: tener archivos o hashes no demuestra restauración utilizable.

Durante un ensayo autorizado, conservar secuencia: estado anterior → fallo/cambio observado → diagnóstico → acción aplicada → comprobación posterior. Registrar comportamiento real, no el esperado como resultado. Si falla o se interrumpe, mantener evidencia, recursos protegidos y próximo paso; no limpiar lo que permite diagnosticar ni reiniciar todas las unidades sanas.

| Afirmación de entrega | Evidencia proporcional | Límite que debe conservarse |
|---|---|---|
| Recuperación preparada | Procedimiento, recursos, criterios y pendientes identificados | No se ha demostrado ejecución |
| Comportamiento simulado | Escenario/fixture y salida de simulación identificados | No prueba servicios, datos ni condiciones reales |
| Recuperación comprobada en entorno delimitado | Fallo observado, corrección y retorno al criterio con protección de recursos contrastada | Solo el escenario, versión y entorno cubiertos |
| Reversión comprobada | Cambio identificado y estado anterior restaurado/ausencia de lo creado verificados según criterio | No sustituir restauración por borrado ni generalizar a otros recursos |

No afirmar restauración exacta, ausencia de pérdida, tiempo de recuperación o estabilidad sin evidencia pertinente. Acordar límites y pendientes antes de aceptar; si faltan recursos o autorización para probar, entregar preparación con validación pendiente. No exigir un ensayo de fallo cuando el encargo es solo documental.

Ejemplo sintético: un respaldo pasa comprobación de integridad, pero no se intentó recuperar el contenido. Registrar integridad comprobada y restauración pendiente; no declarar «recuperación exitosa». Una simulación de interrupción que conserva un punto de avance no acredita durabilidad ante un fallo físico.

## Cierre del módulo en un proyecto

El proyecto define escenarios y cantidad de ciclos pertinentes, no una cifra universal. Para afirmar recuperación operativa debe demostrar en el entorno objetivo que puede diagnosticar un fallo, preservar evidencia, corregirlo y retomar sin dañar recursos conservados. Para afirmar reversión, probar ausencia/restauración e integridad de lo protegido.

Si faltan pruebas reales, entregar como implementado o preparado con validación pendiente, no como estable. Convertir resultados posteriores en reglas preventivas solo con fundamento y autorización; no trasladar datos del caso a la biblioteca.

La continuidad de este módulo usa la MP única del proyecto según el [protocolo 04](../../01_Inicio_Universal/04_MEMORIA_PERSISTENTE_PLANTILLA.md): establecerla en primera persistencia autorizada, actualizar cambios materiales y comprobar recorrido afectado antes de transitar. No generar otra MP ni declarar continuidad comprobada solo por producir entregables.

## Conducción entre unidades

Aplicar el [acuerdo común de continuidad](../README.md) en todas las transiciones pertinentes. Entre diagnóstico, plan, intervención y comprobación, informar hito/condición y continuar solo operaciones autorizadas; fallos, checkpoints y recuperación conservan sus permisos y criterios, sin declarar operación probada por diseño. Comunicar el siguiente paso en la entrega, no solo guardarlo en archivos; proceder dentro del permiso vigente o pedir la decisión mínima antes de lo dependiente. No imponer todas las fases ni nuevas aprobaciones por rutina.

## Organización documental del módulo

Aplicar primero el [recorrido común de organización](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md) y sus ejemplos por naturaleza: funciones, ubicaciones/nombres, estados/transiciones, publicación y revisión de crecimiento. Las rutas siguientes son candidatas y se integran en el esquema único existente, no habilitan otro expediente ni publicación.

Antes de crear carpetas, aplicar la [estructura base e integración de módulos](../../01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md). Este árbol muestra ubicaciones candidatas dentro de un único proyecto, no otro expediente completo. Reutilizar rutas existentes mediante un mapa de equivalencias; crear solo espacios que recibirán resultados del trabajo autorizado.

```text
Documentos/
├── 01 Requisitos/Sistema/               alcance y requisitos operativos
├── 03 Arquitectura/Sistema/             contratos, dependencias y plan
├── 04 Operacion/Sistema/                instalación, diagnóstico y reversión
└── 07 Evidencias/Sistema/               resultados y evidencia seleccionada
scripts/                                operaciones y verificadores mantenibles
config/                                 configuración sin secretos
schemas/                                contratos y esquemas si se necesitan
tests/                                  pruebas automatizadas y datos sintéticos
data/state/                             estado durable y checkpoints
data/backups/                           respaldos controlados
logs/                                   registros operativos
temp/                                   temporales regenerables
Entregables/                            documentación/paquete aprobado
```

| Resultado | Ubicación candidata | Cuándo crear / control |
|---|---|---|
| Inventario, contratos y plan | `Documentos/01 Requisitos/Sistema/` y `Documentos/03 Arquitectura/Sistema/` | Separar observado y esperado |
| Operaciones y verificadores | `scripts/` o estructura técnica existente | Solo si implementación autorizada |
| Configuración y esquemas | `config/` y `schemas/` | Crear solo cuando existan; sin secretos |
| Pruebas y fixtures | `tests/` | Datos sintéticos; no guardar resultados como prueba fuente |
| Estado y checkpoints | `data/state/` o ruta operativa definida | Ubicación durable con permisos; nunca solo `temp/` |
| Logs y evidencia | `logs/` y `Documentos/07 Evidencias/Sistema/` | Enlazar o preservar la evidencia necesaria; sanear secretos |
| Respaldos y temporales | `data/backups/` y `temp/` | Distinguir retención y carácter regenerable |
| Entrega aprobada | `Entregables/` | Documentar versión, límites y operación |

Estas rutas describen el expediente y desarrollo; la instalación real puede requerir ubicaciones fuera del proyecto, que deben declararse y autorizarse por separado. No intervenir recursos existentes para ajustarlos al ejemplo. Si se adapta código del kit, conservar su versión, atribuciones y pruebas; no modificar la biblioteca maestra.

Fuentes, memoria, decisiones, preguntas, roadmap y evidencias compartidas tienen una ubicación vigente por materia. No crear registros de gobierno por cada módulo. Un trabajo pequeño puede usar secciones en archivos existentes, conservando separación de estados y trazabilidad.

## Alcance y aceptación adaptados

Aplicar el [acuerdo común de trabajo por módulo](../README.md). Consultar este método puede limitarse a diagnóstico o planificación. Instalaciones, reparación, retiro y ensayos requieren alcance operativo autorizado; las garantías de recuperación necesitan evidencia correspondiente. Los árboles y tablas de resultados son orientativos: reutilizar ubicaciones y registros comunes, sin producir todo por defecto. Verificar el entregable acordado y declarar límites; si surge otra necesidad, revisar únicamente sus efectos dentro de la autorización vigente.
