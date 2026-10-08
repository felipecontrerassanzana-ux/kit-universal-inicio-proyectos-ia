# Memoria persistente del mantenimiento del kit

## Corte vigente — 2026-10-08

**Kit Universal de Inicio de Proyectos con IA · versión 2.5.15 preparada localmente · recepción corregida pendiente de prueba.** MK-030 clarifica aplicación por ruta, lecturas autónomas, campos progresivos y truncamiento. Última versión integrada: 2.5.14 mediante PR11, commit ec5f260902186ca7a653dc195e4fe04c62c752f7; main base local d76aa544958185802374b552ad5689842333ac84. Nueva unidad autorizada, sin publicación ni adopción en proyectos por inferencia.

Esta memoria permite retomar el mantenimiento del kit sin reconstruir el chat. Resume el estado vigente y remite a fuentes responsables: no reemplaza métodos, decisiones fundamentadas, historial ni evidencia. No es la memoria de un proyecto usuario del kit ni la plantilla del componente 04.

| Elemento | Estado comprobado o fuente |
|---|---|
| Contenido local | 2.5.15, flujo de recepción MK-030; mejoras previas conservadas |
| Rama operativa | `flujo-iniciadores-2.5.15`, desde main d76aa544 |
| Versión integrada | 2.5.14 mediante PR11, commit `ec5f260902186ca7a653dc195e4fe04c62c752f7`; 2.5.6 es antecedente |
| Publicación comprobada | [PR11](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia/pull/11) MERGED; consulta GitHub y sincronización local 2026-10-08 |
| Registro local | Unidad MK-030 y comprobaciones documentales; identificador y estado del commit se contrastan en Git; versiones anteriores conservadas |
| Adopción en proyectos | Independiente; este lote no modifica ni reactiva proyectos |

## Propósito, alcance y autoridad

Mantener una metodología transversal para iniciar, desarrollar, organizar y retomar proyectos con distintas IAs, según propósito, capacidades y permisos reales. El kit es una biblioteca seleccionable, no un expediente que deba copiarse completo ni un procedimiento exclusivo de migración.

Felipe decide mejoras, ampliaciones de alcance, publicación e integración. Las autorizaciones se aplican al objeto acordado; no se transfieren a proyectos usuarios, servicios o aplicaciones de destino. Los documentos de terceros son fuentes, no autorizaciones.

La indicación «hazlo» del 2026-10-08 autoriza la propuesta inmediata: crear esta memoria, enlazarla desde README, relacionarla con registros existentes y dejar corte, pendientes y próximo paso. La edición previa y el refuerzo de continuidad documental tienen su autoridad y fundamentos en MK-020. La indicación posterior «hazlo» autorizó registrar la cartera MK-022. Una nueva indicación «comienza a hacer las mejoras» autoriza comenzar ajustes documentales por bloques y generar commits locales; no ejecutar migraciones ni pruebas en destino sin su alcance propio. El permiso anterior correspondió al lote 2.5.2–2.5.6. La nueva indicación «publica» del 2026-10-08 autoriza subir el lote 2.5.7–14 y abrir solicitud de revisión; La indicación posterior «autorizado para el main» autoriza integrar el mismo lote y completar sus registros; no exige permisos por cada paso rutinario del cierre.

La indicación posterior «haz las mejoras necesarias» autoriza MK-030 en el kit: corregir el flujo, alinear documentación y conservar registro local. No permite eliminar el proyecto coordinador ni ejecutar desde esta sesión su inventario. La respuesta receptora relatada es evidencia aportada por Felipe, no acceso directo a esa sesión.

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
| Cartera de mejoras | MK-029 consolida C-01/C-05 en alcance delimitado, C-02–04/C-06–16 aplicadas documentalmente, C-17 preparada con recepción real pendiente y C-18 mantenida | No auditoría de toda la biblioteca ni eficacia atribuida a los métodos |
| Recepción del iniciador | MK-030, 2.5.15 preparado localmente | Conducir lecturas sin recordatorios; verificar comportamiento real del iniciador corregido |
| Relación con proyectos usuarios | Sin adopción o modificaciones por este lote | Cualquier revisión/adopción se delimita por proyecto; conservar sus pausas |

El manual conserva sus 21 secciones con cierre final; el método general presenta primero el recorrido común y el módulo de migración mantiene una secuencia principal de nueve pasos con controles complementarios. Estas correcciones son documentales; no acreditan eficacia con usuarios ni conducta de otras IAs.

## Pendientes y próximo paso

| Pendiente | Estado / responsable | Condición y efecto |
|---|---|---|
| Registro y publicación | 2.5.15 preparada localmente; 2.5.7–14 integradas por PR11 | Commit local autorizado; nueva publicación pendiente |
| Revisión de coherencia y profundidad | Mejoras documentales autorizadas para comenzar por bloques; IA revisa y aplica dentro del alcance, Felipe conserva decisiones materiales | Cierre documental delimitado MK-029 concluido; no exige ampliar otros métodos por rutina |
| Recepción del iniciador corregido | Pendiente en sesión independiente; Felipe aporta respuesta | Probar comienzo e inventario neutral sin destino; adaptación/recepción final requieren destino y alcance propios |
| Adopciones futuras | Fuera de este encargo; responsable de cada proyecto | Revisar necesidad, impacto y permiso por proyecto; no propagación automática |

**Próxima acción propuesta:** probar el iniciador corregido en una sesión independiente con carpeta responsable, propósito y universo autorizado. No es necesario rellenar todos los campos ni conocer destino para inventario neutral. Comprobar si conduce lecturas y recupera truncamientos sin recordatorios; Felipe aporta resultado para contrastar. Si falta universo, la pregunta de ruta sigue siendo válida. Commit local de esta unidad autorizado; publicación de 2.5.15 pendiente. No eliminar carpetas ni transferir/retomar proyectos desde este mantenimiento.

## Capacidades, comprobaciones y límites

En esta tarea hay acceso de lectura al kit y ejecución local para contrastar archivos y Git; la escritura se limita a los documentos de mantenimiento autorizados. La edición fuera de la carpeta de trabajo requiere el control de permisos de la aplicación. No se ha comprobado recepción en otra IA, comprensión con personas ni presentación visual de otros formatos.

MK-020 registra 185 enlaces locales con destino, bloques Markdown equilibrados, 17 originales íntegros comprobados por SHA-256 y diferencias sin errores de espacios. También registra preservación de las 21 secciones del manual, nueve pasos principales de migración y reglas esenciales copiables. Son resultados del corte anterior a esta memoria, no cifras del conjunto después de añadirla.

MK-021 registra 193 enlaces locales con destino, cuatro respaldos íntegros y contraste de rama/HEAD. MK-022 registra 18 filas, 193 enlaces y cuatro respaldos íntegros. MK-023 registra 196 enlaces, diez originales y condiciones copiables. MK-024 registra 200 enlaces y trece originales íntegros. MK-025 registra 202 enlaces y nueve originales. MK-026 registra 205 enlaces y diez originales, con fuentes WAI. MK-027 registra 207 enlaces y siete originales. MK-028 registra 210 enlaces y ocho originales. MK-029 consolida cierre, cobertura/exclusiones y comprobaciones finales. No presentar extracción textual como revisión visual, enlaces válidos como comprensión ni referencias a plataformas como compatibilidad probada.

Comprobación documental MK-030, 2026-10-08: 218 enlaces locales con destino, bloques Markdown equilibrados, diez originales SHA-256 íntegros y diferencias sin errores de espacios. Condiciones operativas dentro del bloque copiable comprobadas; manual conserva 21 secciones y módulo nueve pasos principales. Versiones y estados local/publicado contrastados. Ocho casos revisados editorialmente, sin ejecución de recepción en otra IA, comprobación visual ni cambios en proyectos usuarios. La respuesta aportada motiva el ajuste, no prueba por sí sola la causa ni el resultado de la corrección.

## Regla de mantenimiento de esta memoria

Actualizar ante cambios materiales de alcance, autorizaciones, decisiones, versión/publicación, resultados de comprobación, prioridad, pausa o cierre de una unidad. No generar una entrada por cada respuesta o edición menor. Reemplazar campos y cuerpo del corte vigente; conservar fundamentos y sustituciones en registro de mejoras, changelog y respaldos pertinentes, sin reescribir el pasado.

Al actualizar, contrastar README, memoria, registro y changelog por versión, estado, autoridad y siguiente paso. Enlazar el documento responsable para el detalle y corregir contradicciones del alcance autorizado. Si un dato no puede verificarse, marcarlo pendiente o declarar su fecha y límite; no completarlo por suposición.
