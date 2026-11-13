# Reglas para mantener este kit

Estas reglas son del mantenimiento de este repositorio. No son la plantilla de reglas para proyectos, que está en `01_Inicio_Universal/05_AGENTS_PLANTILLA.md`. Aquí se mantiene el kit; ningún proyecto usuario se trabaja desde esta carpeta.

Estado: EN_EJECUCION desde 2026-10-12 · decisión: DK-015, delegación del mantenimiento. La versión del kit está en `README.md`. Detalle en `Mantenimiento/MEMORIA_PERSISTENTE_KIT.md`.

## Inicio de cada sesión

- Leer el estado vigente de `Mantenimiento/MEMORIA_PERSISTENTE_KIT.md`: dice quién conduce, qué permisos hay y qué sigue.
- Leer `Mantenimiento/ROADMAP_KIT.md` y el resumen de `Mantenimiento/CASOS_DE_TRASPASO.md`.
- Para el porqué de una decisión o el detalle de un hallazgo, consultar `Mantenimiento/MEMORIA_HISTORIA_KIT.md` (un índice: se abre el tramo de `Mantenimiento/Historia_memoria/` que corresponde), `Mantenimiento/CONTINUIDAD_2026-10-13.md` y `Mantenimiento/REVISION_INTEGRAL_2026-10-13.md`; no hace falta leerlos en cada sesión.
- Comprobar Git antes de creer cualquier estado escrito: `git fetch`, `git status` y que la rama principal esté al día con el remoto.
- Lo que el equipo tiene para probar (WSL y sus distribuciones, Python, `gh`, PowerShell 7 y 5.1, ruff, PSScriptAnalyzer) lo dice el bloque «Entorno disponible» de `sesion.py retomar`, detectado por código al abrir. Se mira ahí antes de proponer «ver qué hay» o de dudar si hay una herramienta; no se escribe en la memoria, que se queda vieja (RK-159).
- El chat no es la fuente de contexto. Tras una compresión o una sesión nueva, releer estos archivos.
- Al terminar una tarea, cerrar con `/kit-cierre` y abrir la siguiente con `/clear` en la misma ventana o en una ventana nueva, equivalentes en consumo, y empezarla con `/kit-retomar`. La continuidad sale de los archivos, no de `/resume`. Una conversación larga recarga todo lo anterior en cada mensaje y gasta el límite de uso (`Adaptadores/AHORRO_DE_CONTEXTO.md`).

## Fuentes de verdad

- Estado del mantenimiento y conducción: `Mantenimiento/MEMORIA_PERSISTENTE_KIT.md`.
- Decisiones del responsable, incluida la delegación y lo que sigue reservado: `Mantenimiento/DECISIONES_KIT.md`.
- Mejoras pendientes: `Mantenimiento/ROADMAP_KIT.md`.
- Qué pasó en cada uso real: `Mantenimiento/CASOS_DE_TRASPASO.md`.
- Cómo se observan los comandos sin un proyecto real: `Mantenimiento/Banco_de_pruebas/README.md`. Lo que se observa se anota como caso.
- Con qué proyecto probar cada comando, según de qué trata y en qué estado está: `Mantenimiento/PROYECTOS_PARA_PRUEBAS.md`, un corte con fecha que se mide de nuevo antes de elegir.
- Mejoras aplicadas y su fundamento: `Mantenimiento/REGISTRO_MEJORAS_KIT.md`, un índice; el detalle de cada entrada está en `Mantenimiento/Registro_mejoras/` y se busca, no se lee entero.
- Evolución de versiones: `CHANGELOG.md`, según Keep a Changelog; lo anterior a la 2.6.0, en `Documentos/CHANGELOG_ANTERIOR.md`.
- Cómo se cambia el kit: `.github/CONTRIBUTING.md`.
- Investigación y diseño sin confirmar: `Mantenimiento/Borradores/`. Todo borrador vive ahí y abre con una cabecera: estado (abierto, aplicado o descartado), el RK o MK que lo origina y a dónde pasa lo confirmado. Un borrador aplicado o descartado no manda: se lee como historia. No se leen al retomar; se abren cuando el encargo toca su tema. Un borrador puede nombrar el proyecto donde se hizo la evaluación, pero no a personas ni a empresas ni dar datos que las identifiquen; un proyecto cuyo nombre lleva el de una empresa se cita con su nombre neutro, y la tabla «Nombres neutros para los borradores» de `Mantenimiento/PROYECTOS_PARA_PRUEBAS.md` dice a cuál corresponde y de qué trata (DK-054).
- Commits, ramas e integraciones: Git, no la documentación.

## Autoridad y permisos

- Las reglas de trabajo del bloque de reglas del componente 05 valen también en este mantenimiento; las de este archivo las complementan.
- La autoridad es el responsable humano. Lo delegado y lo reservado están en `Mantenimiento/DECISIONES_KIT.md`, DK-015, con conducción independiente de la aplicación desde DK-058; no se amplía por inferencia. Una decisión nueva se registra ahí, en el estado vigente de la memoria y en el documento que cambia.
- Una opinión o una pregunta se responde en el chat, sin crear ni modificar archivos.
- Desde este repositorio no se escribe en proyectos usuarios. Se pueden leer para contrastar lo que el responsable informa de ellos; cada proyecto se modifica en su propia sesión y con sus reglas. Excepción, DK-042, solo para este mantenimiento: una nota de hallazgos en la bandeja de aportes de un proyecto de Felipe, sin commit y sin tocar otro archivo. Excepción, DK-037: durante las mejoras del kit se pueden probar comandos y herramientas en copias completas de proyectos hechas en la carpeta temporal de la sesión, nunca en los originales; el resultado se anota como caso y las copias se borran.
- No reescribir el historial de Git ni los registros históricos. Una corrección se añade con su fecha. Corregir el destino de un enlace a un archivo que se movió no es reescribir el registro: se cambia solo el destino, sin tocar una palabra (RK-172).

## Cómo se cambia el kit

- Trabajar en una rama, abrir una solicitud de revisión e integrarla en la rama principal. Agrupar varias correcciones chicas en una sola, y subir a GitHub solo cuando sea estrictamente necesario (sección «Cuándo se sube a GitHub»).
- Aplicar la numeración de `.github/CONTRIBUTING.md`: cambios del núcleo según su alcance y un parche por tanda de instalador, comandos o herramientas que usan otros equipos (DK-051). Los registros y las correcciones editoriales por sí solos no cambian la versión.
- Publicar una versión al cerrar la unidad o la sesión, no por cada cambio: lo que se hace entre una publicación y la otra va en «Sin publicar» del CHANGELOG y sale junto. Antes de integrar un cambio al núcleo, revisar qué más debe moverse con él (plantillas, comandos, iniciador, manual, módulos, README) y qué brechas conexas se vieron, y proponerlas juntas y numeradas sin esperar a que el responsable las pida; dentro de DK-015 se aplican las que el roadmap, un caso o una decisión sostengan.
- La carpeta del kit es la que leen los demás proyectos al adoptar, retomar o actualizar: no se deja en una rama de trabajo al terminar una tarea ni al cerrar la sesión. Al acabar, se integra la rama (cuando Felipe lo autoriza) o se vuelve a `main`, y se dice en el informe en qué rama queda y por qué. Si la rama queda sin integrar a propósito, se avisa que los comandos de los otros proyectos se detendrán con `RAMA_DISTINTA`. Fallo observado: una adopción en otro proyecto se detuvo porque el kit se dejó en la rama de una mejora (RK-166).
- No escribir commits, números de solicitud de revisión ni estados de rama en la documentación vigente.
- No agregar una regla sin un fallo observado que la justifique. El núcleo y los recursos se mantienen neutrales: sin nombres ni datos de proyectos; lo particular va en `Mantenimiento/`.
- Lo que se extrae de otro proyecto para robustecer el kit no se fusiona tal cual: entra adaptado, neutral y con su procedencia registrada (qué se tomó, de dónde y quién es su autor). Una idea de otro proyecto se reimplementa en el kit; el código se trae solo si su autoría está verificada. Los casos de aprendizaje mejoran el kit y no se exponen en lo que se comparte (DK-030).
- El README es la presentación del kit en GitHub y debe leerse bien por sí solo: qué es, para quién es, cómo se empieza, qué incluye y qué falta probar. Al cerrar una unidad que cambie algo que ve una persona (versión, comandos, instalador, requisitos o módulos), revisar el README y ajustarlo en esa misma pasada.
- Raíz del kit, lo que una persona o una aplicación busca ahí: `README.md`, `MANUAL_USUARIO.md`, `Instalador del kit.cmd`, `LICENSE`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `00_INICIADOR_PARA_ORQUESTADOR.md` (lo nombran `/kit-iniciar` e `instalar.py`), `ruff.toml`, `.gitattributes` y `.gitignore`. Un archivo nuevo en la raíz va en una carpeta, salvo que cumpla ese criterio; entonces se agrega a esta lista. `comprobar_kit.py` da como problema un archivo de la raíz que no esté aquí (RK-151).
- Antes de escribir algo que dependa del comportamiento de una aplicación, consultar su documentación oficial vigente y, si se puede, observarlo en una prueba.
- Toda revisión o verificación que se pueda hacer se hace antes de informar; solo queda pendiente con una justificación válida, que se dice con su efecto (DK-038). Un «no verifiqué» sin razón es un fallo.
- Probar lo ejecutable antes de darlo por hecho: pruebas automáticas para Python; analizador estático y ejecución en Windows PowerShell 5.1 y PowerShell 7 para scripts de PowerShell. Antes de integrar, ejecutar `python -I Mantenimiento/Herramientas/comprobar_kit.py` (corre también ruff y PSScriptAnalyzer; si falta uno, lo dice y da cómo instalarlo) y las pruebas que protegen lo que cambió, con `python -I Mantenimiento/Herramientas/alcance_del_flujo.py todos --local --correr` (RK-144). Las pruebas se corren porque el cambio puede romper lo que protegen, no por rutina: esa orden elige por archivo lo que cambió desde la última corrida local en verde (por contenido; sin marca, desde la rama principal, y esa corrida deja la primera), dice contra qué base comparó, y corre todo solo si un archivo no es de ninguna herramienta o si Git no da la diferencia (RK-157). El flujo de GitHub y `.gitattributes` solo se prueban en una copia nueva del repositorio: en el equipo corren solo las pruebas que los leen y el resumen dice que lo demás queda para GitHub, donde hacen correr todo (RK-160). `--base` solo muestra una comparación y nunca deja la marca; `--local --base origin/main --explicar` muestra lo que correrá GitHub. GitHub lo ejecuta además, solo lo que corresponde a lo que cambió (Python en Linux; PowerShell en Windows, MK-231), en cada solicitud de revisión que no esté en borrador (DK-040, DK-053, MK-228), y no se integra con el flujo en rojo, salvo lo dicho en «Cuándo se sube a GitHub». Decir qué se observó y qué no.
- Después de cambiar un comando en `04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills/`, ejecutar `instalar.py` para actualizar la copia instalada.

## Cuándo se sube a GitHub

El flujo de GitHub gasta una cuota. El repositorio es privado y la cuenta es gratuita: 2.000 minutos de Actions al mes, y un minuto de Windows cuenta por dos. En noviembre de 2026 se agotó con unas 210 corridas, una por cada solicitud y cada push; GitHub bloqueó todas con «recent account payments have failed or your spending limit needs to be increased», que en una cuenta gratuita significa cuota agotada, no un pago (DK-056, MK-228). Por eso:

- Se trabaja, se prueba y se hace commit en la rama local. La puerta principal es el flujo local (`alcance_del_flujo.py todos --local --correr` y `comprobar_kit.py`); GitHub es una confirmación, no el lugar donde se prueba.
- Se abre una solicitud por tanda, cuando la unidad está terminada y el flujo local en verde; nunca una por cada cambio ni un push a una solicitud abierta salvo para corregir lo que el flujo halló. Una solicitud en borrador no corre el flujo; al marcarla lista corre una vez.
- Subir una rama sin solicitud no gasta cuota, pero tampoco se hace a cada rato: se sube al cerrar la sesión, como respaldo, y al abrir la solicitud. Esta regla prevalece sobre «subir después de cada commit» de las preferencias generales de Felipe, que no tienen en cuenta la cuota.
- Antes de abrir una solicitud, mirar lo que queda en GitHub (Settings, Billing and plans, Usage) si el mes ya va avanzado. Con la cuota agotada, el flujo falla a los 3 s y no prueba nada: se integra con el resultado local solo si Felipe lo indica expresamente y se dice así en la solicitud. La rama principal no tiene protección (el plan gratuito no la ofrece en repositorios privados): no es GitHub quien impide integrar, es esta regla.
- La etiqueta de una versión no corre el flujo (RK-156 F, MK-231): repetía lo ya probado en la solicitud que publica. Se pone solo al publicar, una vez por versión.

## Registro en la misma pasada

- Una unidad se registra con `python -I Mantenimiento/Herramientas/unidad.py registrar DATOS.json` (y una versión se publica con `publicar`): escribe todos los lugares con su formato y no deja nada a medias. `ids` dice los identificadores libres; `indices` reconcilia los índices.
- Cada resultado de un comando sobre un proyecto real se anota como caso cuando se conoce.
- Cada mejora propuesta y no aplicada se anota en el roadmap, con su evidencia.
- Una unidad sin cambio de versión se anota en «Sin publicar» del CHANGELOG, bajo su tipo, con una línea que enlaza su entrada del registro de mejoras, sin repetirla; al publicar una versión, esas líneas pasan a ella.
- Al cerrar una unidad, reemplazar el estado vigente de la memoria del kit, pasar lo fechado a su historia y, si cambió el estado, actualizar la línea de estado de este archivo. Cada cambio se registra donde corresponde a su tipo, según el componente 04. La versión se actualiza en `README.md` y en los documentos que `.github/CONTRIBUTING.md` manda conciliar.
