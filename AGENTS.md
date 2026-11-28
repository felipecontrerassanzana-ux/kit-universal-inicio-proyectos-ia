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
- Al terminar una tarea, cerrar con `kit-cierre` y abrir una conversación nueva según el cliente; empezar con `kit-retomar`. La sintaxis de cada aplicación está en `04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md`. La continuidad sale de los archivos, no de reabrir el chat anterior; ver `04_Recursos_Reutilizables/Adaptadores/AHORRO_DE_CONTEXTO.md`.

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
- La autoridad es el responsable humano. Lo delegado y lo reservado están en `Mantenimiento/DECISIONES_KIT.md`, DK-015; no se amplía por inferencia. Una decisión nueva se registra ahí, en el estado vigente de la memoria y en el documento que cambia.
- Una opinión o una pregunta se responde en el chat, sin crear ni modificar archivos.
- Desde este repositorio no se escribe en proyectos usuarios. Se pueden leer para contrastar lo que el responsable informa de ellos; cada proyecto se modifica en su propia sesión y con sus reglas. Excepción, DK-042, solo para este mantenimiento: una nota de hallazgos en la bandeja de aportes de un proyecto de Felipe, sin commit y sin tocar otro archivo. Excepción, DK-037: durante las mejoras del kit se pueden probar comandos y herramientas en copias completas de proyectos hechas en la carpeta temporal de la sesión, nunca en los originales; el resultado se anota como caso y las copias se borran.
- No reescribir el historial de Git ni los registros históricos. Una corrección se añade con su fecha. Corregir el destino de un enlace a un archivo que se movió no es reescribir el registro: se cambia solo el destino, sin tocar una palabra (RK-172).

## Cómo se cambia el kit

- Trabajar en una rama, abrir una solicitud de revisión e integrarla en la rama principal. Agrupar varias correcciones chicas en una sola, y subir a GitHub solo cuando sea estrictamente necesario (sección «Cuándo se sube a GitHub»).
- Clasificar la tanda por su efecto según la tabla de `.github/CONTRIBUTING.md`: cambiar una obligación del núcleo es MENOR; los cambios de instalador, comandos y herramientas que reciben otros equipos son PARCHE (DK-051). Una tanda mixta toma el nivel más alto. Acumular en «Sin publicar» sin cambiar números hasta publicar; preparar una versión no autoriza publicarla ni etiquetarla (DK-071).
- Publicar una versión al cerrar la unidad o la sesión, no por cada cambio: lo que se hace entre una publicación y la otra va en «Sin publicar» del CHANGELOG y sale junto. Antes de integrar un cambio al núcleo, revisar qué más debe moverse con él (plantillas, comandos, iniciador, manual, módulos, README) y qué brechas conexas se vieron, y proponerlas juntas y numeradas sin esperar a que el responsable las pida; dentro de DK-015 se aplican las que el roadmap, un caso o una decisión sostengan.
- La carpeta del kit es la que leen los demás proyectos al adoptar, retomar o actualizar: no se deja en una rama de trabajo al terminar una tarea ni al cerrar la sesión. Al acabar, se integra la rama (cuando Felipe lo autoriza) o se vuelve a `main`, y se dice en el informe en qué rama queda y por qué. Si la rama queda sin integrar a propósito, se avisa que los comandos de los otros proyectos se detendrán con `RAMA_DISTINTA`. Fallo observado: una adopción en otro proyecto se detuvo porque el kit se dejó en la rama de una mejora (RK-166).
- No escribir commits, números de solicitud de revisión ni estados de rama en la documentación vigente.
- No agregar una regla sin un fallo observado que la justifique. El núcleo y los recursos se mantienen neutrales: sin nombres ni datos de proyectos; lo particular va en `Mantenimiento/`.
- Lo que se extrae de otro proyecto para robustecer el kit no se fusiona tal cual: entra adaptado, neutral y con su procedencia registrada (qué se tomó, de dónde y quién es su autor). Una idea de otro proyecto se reimplementa en el kit; el código se trae solo si su autoría está verificada. Los casos de aprendizaje mejoran el kit y no se exponen en lo que se comparte (DK-030).
- El README es la presentación del kit en GitHub y debe leerse bien por sí solo: qué es, para quién es, cómo se empieza, qué incluye y qué falta probar. Al cerrar una unidad que cambie algo que ve una persona (versión, comandos, instalador, requisitos o módulos), revisar el README y ajustarlo en esa misma pasada.
- Raíz del kit, lo que una persona o una aplicación busca ahí: `README.md`, `MANUAL_USUARIO.md`, `Instalador del kit.cmd`, `LICENSE`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `00_INICIADOR_PARA_ORQUESTADOR.md` (lo nombran `/kit-iniciar` e `instalar.py`), `ruff.toml`, `.gitattributes` y `.gitignore`. Un archivo nuevo en la raíz va en una carpeta, salvo que cumpla ese criterio; entonces se agrega a esta lista. `comprobar_kit.py` da como problema un archivo de la raíz que no esté aquí (RK-151).
- Antes de escribir algo que dependa del comportamiento de una aplicación, consultar su documentación oficial vigente y, si se puede, observarlo en una prueba.
- Toda revisión o verificación que se pueda hacer se hace antes de informar; solo queda pendiente con una justificación válida, que se dice con su efecto (DK-038). Un «no verifiqué» sin razón es un fallo.
- Antes de verificar, razonar qué cambió, qué fallo podría causar, qué comprobación lo detecta y qué evidencia previa sigue válida (DK-067/070). Comunicar ese alcance antes de ejecutar. Si no hay riesgo ejecutable, no correr suites de código; comprobar solo contenido, enlaces o formato afectados. Revisar primero `python -I Mantenimiento/Herramientas/alcance_del_flujo.py todos --local --explicar`: su selección es conservadora, no una orden. Precisar Python con `--prueba ruta/test_archivo.py::Clase.metodo` (repetible) y ejecutar con `--correr --motivo "riesgo y cobertura"`; también se puede elegir archivo o clase. No repetir pruebas ya válidas dentro de una suite mayor. Una selección parcial no deja marca verde global. Antes de integrar, comprobar el contenido afectado con `comprobar_kit.py`; su análisis global se justifica por riesgo de código/configuración, y `--sin-analisis` basta para registros sin ese efecto. Código Python: pruebas que cubran el comportamiento cambiado; PowerShell: análisis y ejecución pertinentes en 5.1 y 7 si cambia su comportamiento. Una suite completa solo se corre si dependencias transversales, incertidumbre o criterios de aceptación concretos la requieren, con motivo previo; publicar, entregar o modificar la configuración de pruebas no basta por sí solo. Si la base o el mapa amplían el alcance, revisar antes de ejecutar. `.gitattributes` requiere copia nueva local; el flujo remoto permanece desactivado. Decir qué se observó y qué no.
- Después de cambiar un comando en `04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/skills/`, ejecutar `instalar.py` para actualizar la copia instalada.

## Cuándo se sube a GitHub

Las pruebas y el análisis se ejecutan en el equipo, no en servidores de GitHub (DK-069, 2026-11-14). El flujo «Comprobar el kit» está desactivado y no tiene disparadores automáticos. Reactivarlo o ejecutarlo remotamente requiere una nueva autorización expresa de Felipe. La cuota agotada no impide subir archivos ni integrar cambios.

- Trabajar en la rama local y validar proporcionalmente antes de integrar según DK-067/070: razonar primero, ejecutar solo las comprobaciones necesarias y reutilizar evidencia válida. El selector ayuda a elegir; no obliga a correr suites enteras.
- Subir los cambios y respaldar ramas al terminar una tanda o sesión; abrir una solicitud por tanda terminada y validada localmente. No confundir subir archivos con ejecutar pruebas remotas ni dejar de respaldar por la cuota de Actions.
- Integrar con la evidencia local y los permisos vigentes, sin exigir un resultado de GitHub Actions ni una autorización excepcional por ausencia de CI remoto. La publicación y las acciones reservadas conservan sus permisos propios.
- No lanzar ni reintentar pruebas en GitHub, tampoco por calendario, cambio de mes, solicitud lista o etiqueta. Publicar una etiqueta no ejecuta pruebas remotas.

## Registro en la misma pasada

- Una unidad se registra con `python -I Mantenimiento/Herramientas/unidad.py registrar DATOS.json` (y una versión se publica con `publicar`): escribe todos los lugares con su formato y no deja nada a medias. `ids` dice los identificadores libres; `indices` reconcilia los índices.
- Cada resultado de un comando sobre un proyecto real se anota como caso cuando se conoce.
- Cada mejora propuesta y no aplicada se anota en el roadmap, con su evidencia.
- Una unidad sin cambio de versión se anota en «Sin publicar» del CHANGELOG, bajo su tipo, con una línea que enlaza su entrada del registro de mejoras, sin repetirla; al publicar una versión, esas líneas pasan a ella.
- Al cerrar una unidad, reemplazar el estado vigente de la memoria del kit, pasar lo fechado a su historia y, si cambió el estado, actualizar la línea de estado de este archivo. Cada cambio se registra donde corresponde a su tipo, según el componente 04. La versión se actualiza en `README.md` y en los documentos que `.github/CONTRIBUTING.md` manda conciliar.
