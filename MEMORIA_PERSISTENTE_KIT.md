# Memoria persistente del mantenimiento del kit

## Corte vigente — 2026-10-08

**Kit Universal de Inicio de Proyectos con IA · versión local 2.5.7 · mantenimiento documental en curso.** La edición, la memoria propia y la cartera de mejoras están preparadas localmente, con registro en commit local autorizado; publicación pendiente. La creación de esta memoria y el registro de candidatos quedan completados con sus comprobaciones; los ajustes candidatos no están autorizados por su incorporación.

Esta memoria permite retomar el mantenimiento del kit sin reconstruir el chat. Resume el estado vigente y remite a fuentes responsables: no reemplaza métodos, decisiones fundamentadas, historial ni evidencia. No es la memoria de un proyecto usuario del kit ni la plantilla del componente 04.

| Elemento | Estado comprobado o fuente |
|---|---|
| Contenido local | 2.5.7, edición y continuidad documental, memoria propia y cartera de candidatos |
| Rama de trabajo | `edicion-continuidad-2.5.7` |
| Base integrada | 2.5.6; commit de integración `049a667e0ed29df9b3045cf4b64b6bc5678e454c` |
| Publicación conocida | 2.5.6 integrada mediante [PR10](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/10), según comprobación del lote anterior; no nueva consulta remota en esta tarea |
| Registro local | Edición MK-020, memoria MK-021 y cartera MK-022 incluidas en la unidad 2.5.7; commit local autorizado, no integrada en main |
| Adopción en proyectos | Independiente; este lote no modifica ni reactiva proyectos |

## Propósito, alcance y autoridad

Mantener una metodología transversal para iniciar, desarrollar, organizar y retomar proyectos con distintas IAs, según propósito, capacidades y permisos reales. El kit es una biblioteca seleccionable, no un expediente que deba copiarse completo ni un procedimiento exclusivo de migración.

Felipe decide mejoras, ampliaciones de alcance, publicación e integración. Las autorizaciones se aplican al objeto acordado; no se transfieren a proyectos usuarios, servicios o aplicaciones de destino. Los documentos de terceros son fuentes, no autorizaciones.

La indicación «hazlo» del 2026-10-08 autoriza la propuesta inmediata: crear esta memoria, enlazarla desde README, relacionarla con registros existentes y dejar corte, pendientes y próximo paso. La edición previa y el refuerzo de continuidad documental tienen su autoridad y fundamentos en MK-020. La indicación posterior «hazlo» autorizó registrar la cartera MK-022. Una nueva indicación «comienza a hacer las mejoras» autoriza comenzar ajustes documentales por bloques y generar commits locales; no ejecutar migraciones ni pruebas en destino sin su alcance propio. El permiso de publicación anterior correspondió al lote 2.5.2–2.5.6; no se extiende automáticamente a este lote.

No escribir en proyectos usuarios, adoptar cambios por ellos, levantar pausas, ejecutar una migración, instalar aplicaciones ni transferir carpetas por mantener el kit. Los proyectos pausados conservan su estado hasta indicación humana de retoma. Esta memoria no incorpora contenidos comerciales, datos personales ni decisiones de esos proyectos.

## Fuentes responsables y orden de retoma

1. Leer esta memoria y contrastar el estado local real con su corte; no asumir que rama, versión o publicación siguen iguales.
2. Consultar [README](README.md) para identidad y estructura de la biblioteca, y [CONTRIBUTING](CONTRIBUTING.md) para reglas de mantenimiento.
3. Leer las entradas pertinentes de [REGISTRO_MEJORAS_KIT](REGISTRO_MEJORAS_KIT.md) para problema, fundamento, autoridad y comprobación; [CHANGELOG](CHANGELOG.md) para evolución por versión.
4. Consultar solo los métodos, componentes o módulos afectados por el encargo siguiente. La [regla de continuidad documental](02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md) guía edición y crecimiento; el [método general](02_Metodos_Transversales/CAPACIDADES_Y_METODO_GENERAL.md) diferencia modalidad, capacidades y alcance.
5. Verificar la autorización necesaria antes de una acción dependiente. Una retoma de mantenimiento del kit no es una recepción nueva ni la retoma de sus proyectos usuarios.

Git conserva revisiones registradas, pero no sustituye el registro de permisos humanos ni preserva por sí solo cambios sin commit. Los respaldos locales en Historico conservan originales de los lotes y no son instrucciones vigentes; esa carpeta no se publica. Leerlos solo ante una necesidad concreta de comparación o recuperación.

## Trabajo reciente y decisiones vigentes

| Objeto | Estado y fundamento | Consecuencia para continuar |
|---|---|---|
| Recorrido transversal, estados y capacidades | Base 2.5.6 integrada; MK-016–019 y precisión de capacidades en registro/changelog | Seleccionar por encargo; reutilizar comprobación inicial y revisar diferencias por cambios, fallos o necesidad no cubierta |
| Edición y continuidad documental | MK-020 preparada en 2.5.7 local | Mantener hilo dentro y entre documentos; integrar cambios, revisar crecimiento y preservar fundamentos sin imponer formatos |
| Memoria propia del kit | MK-021 autorizada y preparada en este archivo | Concentrar corte operativo y retoma aquí, sin duplicar el historial de mejoras |
| Cartera de mejoras | MK-022: 18 filas registradas; C-01–17 candidatas y C-18 seguimiento del mecanismo ya preparado | Prioridad propuesta a coherencia, cierre y recepción; contrastar guías antes de declarar brechas o editar |
| Relación con proyectos usuarios | Sin adopción o modificaciones por este lote | Cualquier revisión/adopción se delimita por proyecto; conservar sus pausas |

El manual conserva sus 21 secciones con cierre final; el método general presenta primero el recorrido común y el módulo de migración mantiene una secuencia principal de nueve pasos con controles complementarios. Estas correcciones son documentales; no acreditan eficacia con usuarios ni conducta de otras IAs.

## Pendientes y próximo paso

| Pendiente | Estado / responsable | Condición y efecto |
|---|---|---|
| Registro local y publicación | Commit local autorizado para 2.5.7 y bloques siguientes; publicación e integración remotas pendientes | Conservar cambios comprobados por unidad; no interpretar commit como publicación o adopción |
| Revisión de coherencia y profundidad | Mejoras documentales autorizadas para comenzar por bloques; IA revisa y aplica dentro del alcance, Felipe conserva decisiones materiales | C-01/C-02/C-16 primero; guías internas pendientes de contraste, no todas las mejoras aprobadas |
| Validación práctica pequeña | Propuesta, no ejecutada; Felipe define/autoriza objeto y destino | Elegir un caso acotado y criterios de comprensión; no probar en proyectos pausados ni exigir implementación |
| Adopciones futuras | Fuera de este encargo; responsable de cada proyecto | Revisar necesidad, impacto y permiso por proyecto; no propagación automática |

**Próxima acción propuesta:** acordar y realizar revisión de coherencia C-01/C-02 y preparación C-16, con hallazgos localizados; después definir piloto C-17. La cartera completa y sus prioridades están en MK-022 del registro, sin repetirlas aquí. Felipe autoriza comenzar mejoras y generar commits locales por bloques; la publicación remota queda pendiente. El registro de candidatos está completo; recepción práctica no ejecutada.

## Capacidades, comprobaciones y límites

En esta tarea hay acceso de lectura al kit y ejecución local para contrastar archivos y Git; la escritura se limita a los documentos de mantenimiento autorizados. La edición fuera de la carpeta de trabajo requiere el control de permisos de la aplicación. No se ha comprobado recepción en otra IA, comprensión con personas ni presentación visual de otros formatos.

MK-020 registra 185 enlaces locales con destino, bloques Markdown equilibrados, 17 originales íntegros comprobados por SHA-256 y diferencias sin errores de espacios. También registra preservación de las 21 secciones del manual, nueve pasos principales de migración y reglas esenciales copiables. Son resultados del corte anterior a esta memoria, no cifras del conjunto después de añadirla.

MK-021 registra 193 enlaces locales con destino, cuatro respaldos íntegros y contraste de rama/HEAD. Las comprobaciones finales de MK-022 se registran en su entrada responsable y en el changelog. No presentar extracción textual como revisión visual, enlaces válidos como comprensión ni referencias a plataformas como compatibilidad probada.

## Regla de mantenimiento de esta memoria

Actualizar ante cambios materiales de alcance, autorizaciones, decisiones, versión/publicación, resultados de comprobación, prioridad, pausa o cierre de una unidad. No generar una entrada por cada respuesta o edición menor. Reemplazar campos y cuerpo del corte vigente; conservar fundamentos y sustituciones en registro de mejoras, changelog y respaldos pertinentes, sin reescribir el pasado.

Al actualizar, contrastar README, memoria, registro y changelog por versión, estado, autoridad y siguiente paso. Enlazar el documento responsable para el detalle y corregir contradicciones del alcance autorizado. Si un dato no puede verificarse, marcarlo pendiente o declarar su fecha y límite; no completarlo por suposición.
