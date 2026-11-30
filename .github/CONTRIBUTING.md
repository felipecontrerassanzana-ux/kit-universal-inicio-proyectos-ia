# Colaboración en el kit

## Alcance

Mejorar métodos y recursos neutrales. No incorporar nombres, información, decisiones o permisos de proyectos particulares en las instrucciones generales. Lo que se extrae de otro proyecto entra adaptado, neutral y con su procedencia registrada; el código ajeno se trae solo con autoría verificada. Conservar atribuciones del código en sus metadatos cuando corresponda.

## Flujo de cambios

1. Explicar necesidad, alcance y archivos afectados antes de una ampliación.
2. Elegir ubicación por función: núcleo, método, módulo o recurso. Reutilizar registros en vez de duplicar plantillas.
3. Trabajar en una rama de cambio; preservar el núcleo común y la selección opcional de módulos.
4. Revisar instrucciones copiables, coherencia de permisos, tratamiento de datos, rutas y efecto sobre otros documentos.
5. Actualizar CHANGELOG y versión cuando corresponda. No alterar el historial como si decisiones anteriores no hubieran existido.
6. Presentar cambios y comprobaciones locales en una solicitud de revisión antes de integrar. Una por tanda, no una por cambio. Subir archivos, respaldar ramas e integrar sigue autorizado; las pruebas se ejecutan en el equipo, sin GitHub Actions (DK-069; `AGENTS.md`, «Cuándo se sube a GitHub»).

## Verificaciones

Comprobar enlaces relativos, bloques Markdown, separación de estados y ausencia de dependencias de otros proyectos. Los enlaces y anclas, la versión del README contra el CHANGELOG, los marcadores de ruta en las plantillas, los índices de registros divididos y que el README y el manual nombren los comandos que existen, y todos, los comprueba `python -I Mantenimiento/Herramientas/comprobar_kit.py` desde la raíz; el resto se revisa a mano. Para scripts, conservar requisitos de plataforma, hacer análisis estático y ejecutar pruebas proporcionales en entorno controlado y autorizado. Documentar resultados y límites; no presentar simulación como operación real. Para cambios del flujo común comprobar bloques copiables, primera persistencia, transiciones y recuperación, incluidos documentos no editados que reproduzcan datos cambiados. Usar casos pertinentes del checklist 07, separando resultados esperados de conducta realmente observada.

Si cambia un comando en `Recursos/Adaptadores/Comandos/skills/`, ejecutar `instalar.py` para actualizar la copia instalada, y sus pruebas. Si cambia el código Windows, actualizar huellas tras probar la versión nueva; no modificar hashes solo para ocultar discrepancias. Las reglas de bytes/BOM deben conservarse. No subir logs, temporales ni secretos.

La imagen `Recursos/Imagenes/instalador_inicio.png` se conserva como captura anterior; la portada no la muestra. Si se incorpora una captura al README o a la guía, obtenerla de la interfaz vigente, sin nombre de usuario, rutas personales ni proyectos reales a la vista, recortada a la ventana y a unos 1200 px de ancho. Al cambiar una pantalla, actualizar sus capturas publicadas o sustituirlas por una explicación textual vigente.

Antes de cerrar una modificación, aplicar el control nuclear 04: contrastar requisitos afectados con artefactos finales y evidencia localizada en el registro existente. Incluir documentos no editados que reproduzcan datos cambiados, organización declarada frente a real y bloques entregables frente a controles reservados. No declarar coherencia global a partir de enlaces, huellas o revisión de una parte; corregir y revalidar o delimitar pendientes.

La edición de organización se comprueba con casos de proyecto mínimo, existente, mixto y publicable: función/ruta/estado y transiciones, fuentes/MP únicas, permisos y exclusiones. Conservar ejemplos como candidatos y no exigir árboles completos. Git es requisito del kit (DK-031 y DK-032); un caso mínimo puede tenerlo pendiente solo si su responsable lo posterga, anotado en su memoria.

Antes de cerrar una actualización del kit, buscar con `git grep` el número de la versión anterior en todo lo vigente, fuera de `Mantenimiento/` y del CHANGELOG, y corregir cada cabecera que la cite como referencia aunque su archivo no haya cambiado; las menciones históricas se conservan. Buscar también las referencias vigentes a su versión y a las versiones de módulos en toda la documentación registrada, incluidos iniciadores no editados. Contrastar cabecera, cuerpo, bloques copiables e índice; distinguir historia de referencia activa y corregir lo afectado. La tabla de módulos no acredita por sí sola esa conciliación. En documentos generados, comprobar el formato final y preservar los bytes de originales; no afirmar validación en otra IA desde revisión editorial.

Para cambios de continuidad entre espacios, contrastar recepción documental, copia por receptor/coordinación/persona, acceso compartido, destino existente, exclusión esencial, sucesión/coexistencia, pausa y recuperación sin chat. Revisar reglas sobre snapshots frente a fuentes responsables y bloques copiables; no normalizar toda migración como copia ni cerrar flujo completo con evidencia parcial. Casos editoriales son distintos de ensayos observados en destino.

## Derechos

El kit tiene licencia de uso no comercial (`LICENSE`, DK-030). No declarar permisos sobre contribuciones ajenas sin confirmar autoridad. Antes de una redistribución abierta o comercial, resolver los permisos del código y la documentación y revisar que lo que se publique no lleve nombres de proyectos reales.

## Usar o distribuir una copia

Hay tres formas. Como referencia local, el kit queda separado y en solo lectura, y el proyecto anota la versión y los módulos que usa. Como biblioteca completa, se conserva el árbol de componentes con sus rutas relativas. Como paquete seleccionado, se incluyen el núcleo, los módulos elegidos y sus dependencias; se adapta el índice para no apuntar a partes ausentes y después se comprueban los enlaces. Lo que se comparte no lleva `Mantenimiento/` (DK-030).

## Registros del mantenimiento

Son de quienes mantienen el kit y se leen desde `AGENTS.md`; un proyecto que usa el kit no los necesita. El repositorio es privado, usa la rama `main` y trae plantillas de incidencias y solicitudes de revisión. Las comprobaciones se hacen en local con `python -I Mantenimiento/Herramientas/comprobar_kit.py` y `python -I Mantenimiento/Herramientas/alcance_del_flujo.py todos --local --explicar`, que propone pruebas según los cambios. Antes de correr, justificar riesgo y cobertura; precisar con `--prueba ruta/test_archivo.py::Clase.metodo` y ejecutar con `--correr --motivo "riesgo y cobertura"`. Reutilizar evidencia válida y no repetirla dentro de suites mayores. Publicar o entregar no obliga por sí solo a correr todo (DK-067/070). GitHub se usa para subir archivos, respaldar ramas, revisar e integrar; la cuota de Actions no impide esas operaciones. El flujo remoto de pruebas está desactivado y sin disparadores automáticos; reactivarlo o ejecutarlo requiere una nueva autorización expresa (DK-069). No se exige CI remoto para integrar lo comprobado localmente.

- [Memoria persistente](../Mantenimiento/MEMORIA_PERSISTENTE_KIT.md), con su [historia](../Mantenimiento/MEMORIA_HISTORIA_KIT.md), un índice cuyo detalle está en sus tramos, en `Mantenimiento/Historia_memoria/`: estado vigente, alcance autorizado y pendientes.
- [Decisiones](../Mantenimiento/DECISIONES_KIT.md) del responsable, con la delegación del mantenimiento y lo reservado.
- [Roadmap](../Mantenimiento/ROADMAP_KIT.md): mejoras propuestas, con su evidencia y prioridad; las aplicadas o descartadas, en [mejoras cerradas](../Mantenimiento/ROADMAP_CERRADAS.md).
- [Casos reales](../Mantenimiento/CASOS_DE_TRASPASO.md): qué funcionó y qué falló en cada uso; registro interno, no distribuible.
- [Registro de mejoras](../Mantenimiento/REGISTRO_MEJORAS_KIT.md): criterios generalizables y comprobaciones. Es un índice de una línea por entrada; el detalle está en sus tramos, en `Mantenimiento/Registro_mejoras/`, y se lee buscando la entrada.
- [Herramientas](../Mantenimiento/Herramientas/comprobar_kit.py): el comprobador de coherencia del kit (enlaces, versión, marcadores, índices, comandos y que cada comando cumpla la especificación Agent Skills) y, con las versiones que fija el flujo de GitHub, ruff sobre los `.py` y PSScriptAnalyzer sobre los `.ps1` (si falta uno de los dos, lo dice como problema y da cómo instalarlo; `--sin-analisis` los omite), con sus pruebas; solo lee. Y `unidad.py`, que registra una unidad de trabajo en todos los lugares que le tocan (registro de mejoras y su índice, CHANGELOG, memoria, bitácora, historia y su índice, roadmap) y publica una versión, desde un JSON, comprobando el resultado con el comprobador y restaurando todo si algo queda mal.
- [Banco de pruebas](../Mantenimiento/Banco_de_pruebas/README.md): un proyecto ficticio y un guion para observar los comandos sin usar un proyecto real.
- [Borradores](../Mantenimiento/Borradores/): investigación y diseño sin confirmar, todos en esa carpeta. Cada uno abre con su estado (abierto, aplicado o descartado), el RK o MK que lo origina y a dónde pasa lo confirmado; uno aplicado o descartado es historia, no regla. Un borrador puede nombrar el proyecto donde se hizo la evaluación, pero no a personas ni a empresas ni datos que las identifiquen; un proyecto cuyo nombre lleva el de una empresa se cita con su nombre neutro de la tabla «Nombres neutros para los borradores» de [PROYECTOS_PARA_PRUEBAS.md](../Mantenimiento/PROYECTOS_PARA_PRUEBAS.md), que dice de qué trata (DK-054).
- [Continuidad](../Mantenimiento/CONTINUIDAD_2026-10-13.md), [revisión integral](../Mantenimiento/REVISION_INTEGRAL_2026-10-13.md) y [relevo MK-042](../Mantenimiento/RELEVO_MANTENIMIENTO_KIT.md): antecedentes.

## Numeración de versiones

La versión del kit tiene tres números, `MAYOR.MENOR.PARCHE`. Cuál sube depende de qué le cambia a un proyecto que ya sigue el kit, no del tamaño del cambio:

| Sube | Cuándo | Qué hace un proyecto para adoptarla |
|---|---|---|
| MAYOR | Cambia la estructura del kit de modo que un proyecto ya organizado tiene que reorganizarse: componentes que desaparecen o cambian de función, una forma distinta de llevar estado o memoria | Una adopción con trabajo propio, decidida por el responsable humano |
| MENOR | Se agrega, se quita o se cambia una regla del núcleo, o cambia lo que un proyecto debe tener, como una línea de estado o un archivo de entrada | `/kit-adoptar`, que suma o ajusta lo nuevo sin reorganizar |
| PARCHE | Se corrige una regla del núcleo que estaba mal escrita, era ambigua o contradecía a otra, sin agregar obligaciones; o cambian el instalador, los comandos o las herramientas que ya usan otros equipos (DK-051) | Ninguna acción obligatoria; se toma en la siguiente adopción, y los comandos y el instalador con «Actualizar el kit», que reinstala los comandos |

No cambian la versión del kit por sí solos: las correcciones editoriales, las plantillas opcionales, los registros de mantenimiento ni el orden del repositorio. Se anotan en la sección «Sin publicar» del CHANGELOG, bajo su tipo, en una línea que enlaza su entrada del registro de mejoras sin repetirla; al publicar una versión pasan a ella. El detalle vive en el registro.

- Una versión no se publica por cada cambio: se acumulan en «Sin publicar» del CHANGELOG los cambios de una misma unidad o sesión, y salen juntos en una sola versión, la que corresponda al más alto. Una tanda de trabajo, un solo parche (DK-051): aunque haya varias unidades de instalador, comandos o herramientas, salen en una sola versión al cerrar la tanda; entre dos publicaciones el kit no tiene número nuevo, así que el número sube por tanda y no por cambio. La referencia de un equipo es la última versión publicada; que el instalador y `/kit-retomar` comparen contra su etiqueta y no contra la punta de `main` está en RK-133.
- Cada versión publicada lleva su etiqueta `vX.Y.Z` en Git (DK-051, RK-133). Después de integrar la solicitud de revisión que la publica, con `main` limpio y al día con el remoto, `python -I Mantenimiento/Herramientas/unidad.py etiquetar --empujar` pone la etiqueta en la punta de `main` y la sube. Los equipos que actualizan el kit (el paso «Actualizar el kit» del instalador y el aviso de `/kit-retomar`) reciben hasta la última etiqueta y no hasta la punta de `main`: lo que está integrado y todavía sin versión publicada no les llega. Sin etiquetas, que es lo que había antes de la primera, se compara con la punta de `main`.
- Al subir MAYOR o MENOR, los números de la derecha vuelven a cero: de 2.7.3 se pasa a 2.8.0 o a 3.0.0.
- Un cambio que mezcla niveles sube por el más alto. Varias reglas nuevas en una misma tanda son una sola versión MENOR.
- Quien mantiene el kit propone el número en la solicitud de revisión, con el motivo según esta tabla. Una versión MAYOR requiere la aprobación del responsable humano antes de integrarse.
- Cada versión tiene su entrada en el CHANGELOG con el formato de [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/): encabezado `## [X.Y.Z] - AAAA-MM-DD`, por qué sube ese número, los cambios agrupados por tipo (Agregado, Cambiado, Obsoleto, Eliminado, Corregido, Seguridad; se omiten los vacíos), «Para adoptarla», con lo que tiene que hacer un proyecto, y «Comprobación». Lo que se conserva se dice en «Para adoptarla» cuando no es obvio.
- Los módulos y recursos con versión propia, como el módulo de migración o los perfiles de aplicación, siguen la misma tabla aplicada a su propio contenido. Su cabecera indica además la versión del kit de referencia, que se concilia al subir la del kit.

Esta regla rige desde la versión 2.6.0. Hasta la 2.5.27 cada cambio de regla subía solo el tercer número; esas versiones no se renumeran.

## Referencias de versiones en el README

Cuando cambie un módulo, contrastar su versión declarada y su ruta con su entrada en arquitectura y en el catálogo de módulos. Los módulos sin numeración propia figuran como «Del kit» y no se tocan al subir la versión del kit; en cambio, la versión y la fecha de la cabecera y el pie del README, y las cabeceras de las guías, sí se actualizan. El README es para quien evalúa o empieza a usar el kit: lo que sirve a quien lo mantiene o lo redistribuye va en este archivo. Mantener el README como fotografía vigente, CHANGELOG como evolución e historial Git como revisiones exactas; no propagar adopciones a proyectos usuarios. Cambios meramente editoriales del índice no incrementan por sí solos la versión metodológica.

`Documentos/ARQUITECTURA_DEL_KIT.md` describe el diseño del kit para quien lo evalúa o lo extiende. Su cabecera lleva «Versión del kit X», que el comprobador de coherencia cruza con el CHANGELOG y que `unidad.py publicar` actualiza sola; esa actualización es mecánica, así que al publicar una versión que cambia una regla del núcleo hay que releerlo y decidir si el diseño cambió. Solo se edita su contenido cuando cambia el diseño (una capa, una garantía, un límite); concentra el inventario técnico y los límites por cliente, mientras el CHANGELOG conserva las cifras y los cambios de cada entrega. No incorpora casos con nombre de proyecto (DK-030).

## Preparar una migración interna

`Mantenimiento/Herramientas/migrar_estructura.py` es una herramienta del mantenimiento, sin dependencias externas. No se instala en proyectos usuarios. `mapa_v4.json` conserva el mapa de transición ensayado; una aplicación o repetición exige un plan nuevo y autorización sobre el árbol concreto. Antes de aplicar, clasificar históricos y cortes congelados, revisar el reporte completo y resolver restos ignorados o rutas dinámicas; el plan se niega a aplicarlos mientras queden pendientes. Los mapas de compatibilidad conservan las rutas antiguas como datos, sin reescribirlas durante la migración.

Desde una copia autorizada, con rutas de salida fuera de esa copia:

```text
python -I Mantenimiento/Herramientas/migrar_estructura.py planificar Mantenimiento/Herramientas/mapa_v4.json --raiz RUTA_COPIA --salida RUTA_EXTERNA/plan.json
python -I Mantenimiento/Herramientas/migrar_estructura.py aplicar RUTA_EXTERNA/plan.json --transaccion RUTA_EXTERNA/transaccion-nueva
python -I Mantenimiento/Herramientas/migrar_estructura.py recuperar RUTA_EXTERNA/transaccion-nueva
```

Planificar lee el inventario Git y guarda contenido propuesto, huellas y avisos; no modifica la copia. Aplicar verifica que el inventario siga coincidiendo, consume ese plan y deja los renombres en el índice y el contenido actualizado sin agregar, para confirmarlos por separado. Guarda originales e índice en la transacción externa antes de cambiar nada. Ante una excepción intenta recuperarlos; tras una interrupción de proceso se usa `recuperar`. Un archivo cambiado por otro proceso o un HEAD distinto detienen la recuperación para no perder trabajo. Una transacción ya completa no revierte modificaciones posteriores por rutina. No usar `reset --hard` ni borrar restos para lograr que pase.

La herramienta conserva bytes/BOM y saltos, verifica sintaxis Python y detecta segmentos de rutas pendientes. Estas comprobaciones no prueban el funcionamiento del kit migrado: requiere ensayo completo sobre copia y validación proporcional de importaciones, PowerShell, instalador, diagramas y adopción. Aplicar una migración requiere su autorización; integrar la MAYOR, publicar y etiquetar conservan los permisos propios de cada acción.

## Datos que viven en Git, no en la prosa

No escribir en la documentación vigente identificadores de commit, números de solicitud de revisión, fechas de integración ni afirmaciones sobre el estado de una rama. Esos datos cambian con cada integración, obligan a un commit adicional para conciliarlos y, cuando quedan atrasados, afirman algo falso; se consultan con Git. La documentación dice qué versión es y qué contiene. La memoria de mantenimiento dice qué se hizo, qué se comprobó y qué falta, y puede nombrar la rama en la que se trabaja mientras no esté integrada. Las entradas históricas del CHANGELOG, del registro y de la memoria conservan los identificadores que ya tienen.

Integrar una versión en la rama principal antes de adoptarla en un proyecto usuario o de afirmar que está publicada.

## Seguimiento de mejoras

Usar el [registro de mejoras](../Mantenimiento/REGISTRO_MEJORAS_KIT.md), que dice en qué tramo va una entrada nueva, para relacionar problema, regla existente, brecha, propuesta, archivos y comprobación. Conservar estados y fundamentos. Separar preparación local, integración y publicación; la adopción en cada proyecto requiere su propio alcance y autorización.

## Efecto y autorización de cada acción

Antes de actuar, identificar el efecto solicitado y el permiso vigente para él. Un resultado no autoriza automáticamente el siguiente; tampoco se vuelve a pedir permiso para un paso que ya está autorizado. La delegación del mantenimiento conserva sus reservados y los controles de aprobación de la aplicación.

| Acción | Resultado y límite |
|---|---|
| Consultar o diagnosticar | Leer y responder; no crea cambios por una pregunta de opinión. |
| Registrar o implementar | Escribir en los archivos y rutas autorizados; no acredita pruebas ni aceptación. |
| Verificar | Comprobar el riesgo concreto del cambio con alcance razonado; conservar resultados y límites. |
| Guardar | Crear un commit local; no lo respalda en el remoto. |
| Subir | Enviar archivos o ramas al remoto; no integra, no publica una versión ni ejecuta pruebas de Actions desactivadas. |
| Integrar | Incorporar lo revisado a la rama principal dentro del permiso vigente; no publica una versión ni acredita aceptación pendiente. |
| Preparar una versión | Clasificar MAYOR/MENOR/PARCHE y proponer alcance, adopción y comprobaciones; mantener «Sin publicar» y la última versión publicada. |
| Publicar y etiquetar | Publicar formaliza la versión y concilia sus referencias; etiquetar fija el punto de distribución tras integrar. Son acciones distintas, con la autorización requerida para cada una. |
| Reinstalar o adoptar | Reinstalar actualiza las copias personales de comandos; adoptar cambia un proyecto en su propia sesión y con sus permisos. Una cosa no demuestra la otra. |
| Cerrar, borrar o revertir | Cerrar requiere una orden de cierre y conciliar continuidad; borrar o revertir exige comprobar objeto, preservación y permiso. No se deducen de terminar una implementación. |

Si un alcance inicialmente mecánico termina cambiando una obligación del núcleo, volver a clasificar antes de integrar o proponer publicación. Por ejemplo: sustituir «correr todo al entregar» por una decisión según riesgo es MENOR; mejorar solo el selector es PARCHE. La tanda conjunta toma MENOR. Los errores de clasificación se corrigen con una anotación fechada, preservando el registro anterior.

## Casos y roadmap

Cada uso de un comando sobre un proyecto real se anota en [casos reales](../Mantenimiento/CASOS_DE_TRASPASO.md) cuando ocurre: contexto, qué funcionó, qué falló y qué cambió en el kit. Una mejora propuesta y no aplicada se anota en el [roadmap](../Mantenimiento/ROADMAP_KIT.md) con el caso que la sostiene, y sale de ahí, a las [mejoras cerradas](../Mantenimiento/ROADMAP_CERRADAS.md), cuando se aplica o se descarta. No dejar una mejora propuesta solo en una conversación.

## Memoria de mantenimiento

Consultar [MEMORIA_PERSISTENTE_KIT.md](../Mantenimiento/MEMORIA_PERSISTENTE_KIT.md) al retomar mantenimiento y contrastar su corte con los archivos y Git reales. Actualizarla ante cambios materiales, autorizaciones, publicación, pausa o cierre de unidad; no por cada edición menor. El registro de mejoras conserva fundamentos y comprobaciones, el changelog la evolución de versiones y la memoria el estado operativo enlazado. Mantener coherencia sin duplicar estos registros ni modificar memorias de proyectos usuarios por adoptar cambios en el kit.

Cuando exista autorización de registro local, guardar bloques coherentes y comprobados en commits descriptivos, con documentos de continuidad alineados. Un commit no acredita aceptación ni publicación. Subir o integrar remotamente según alcance humano vigente, sin imponer una frecuencia universal.

## Control del mandato frente al material entregado

Inspeccionar los artefactos finales, inventario y fuentes esenciales antes de recomendar su uso. Contrastar el objetivo humano vigente con el alcance real, selecciones heredadas, exclusiones, actores/permisos y continuidad. Un informe de otro chat no sustituye esa revisión. Registrar cobertura y efecto de discrepancias; los conteos y huellas prueban sus controles, no adecuación global. Aplicar los casos de alcance del checklist de traspaso del módulo de migración sin presentarlos como ensayos observados.
