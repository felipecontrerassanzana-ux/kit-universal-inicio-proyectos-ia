# Adaptador para Claude Code

Recurso opcional. Reúne lo específico de Claude Code para trabajar con proyectos que siguen el kit: los niveles de modelo, un bloqueo técnico de escritura para proyectos pausados, accesos directos por proyecto y el cálculo de horas y de tokens consumidos. Los comandos y su instalador, comunes a las tres aplicaciones, están en [Comandos del kit](../Comandos_del_kit/README.md). Las reglas siguen estando en el núcleo; aquí no hay reglas nuevas.

Cada proyecto lleva, como respaldo, un `CLAUDE.md` de una línea que importa `AGENTS.md`; los comandos lo proponen. El mecanismo de carga de instrucciones y ese archivo están descritos en el [perfil P-02](../PERFILES_DE_APLICACION.md).

## Comandos

Los comandos `/kit-…` y su instalador son comunes a las tres aplicaciones y viven en [Comandos del kit](../Comandos_del_kit/README.md): iniciar, adoptar, recibir, revisar, retomar, pausar, reactivar, redactar documentos para personas, preparar informes, reorganizar documentación, transcribir audio y cerrar sesión. Cada uno dice al empezar qué nivel de modelo le conviene, solo si el de la sesión es de otro nivel. Los niveles, los modelos que les corresponden y cómo cambiar de uno a otro están en [MODELOS.md](MODELOS.md), que con el [de Codex](../Codex/MODELOS.md) son los únicos archivos del kit con nombres de modelos.

Para instalarlos, en Windows: `Instalador del kit.cmd`, en la carpeta del kit. En cualquier sistema: `python ../Comandos_del_kit/instalar.py`.

## Bloqueo de escritura durante una pausa

[pausa.settings.json](pausa.settings.json) contiene una regla que deniega a Claude Code editar o crear archivos en la carpeta del proyecto. Se copia como `.claude/settings.json` dentro del proyecto pausado; si ese archivo ya existe, se agrega la regla a su lista `deny`.

- Refuerza la pausa, no la reemplaza: el acta y la indicación humana siguen siendo el registro de la pausa.
- Se retira a mano, borrando la regla o el archivo. Claude Code no puede quitarla, porque la regla también cubre ese archivo. Retirarla es parte de la reactivación: `/kit-reactivar` pide hacerlo antes de escribir.
- Cubre las herramientas de edición de Claude Code y las redirecciones de comandos que reconoce. No impide que un script escriba por su cuenta ni afecta a otras aplicaciones.
- Para una revisión excepcional autorizada durante la pausa, el responsable retira la regla, se hace el ajuste y se vuelve a colocar.

## Identidad explícita de la sesión

[aviso_sesion.py](aviso_sesion.py) recibe `transcript_path` del gancho `SessionStart` y lo entrega como contexto para pasar la ruta exacta a las herramientas del kit. El bloque de [aviso.settings.json](aviso.settings.json) se suma, con consentimiento, a los ganchos existentes de `~/.claude/settings.json`; instalar comandos no lo activa. Sin ruta válida termina en silencio y la cobertura se declara manualmente. No busca registros por fecha. Contrato de entrada y salida contrastado con la [documentación oficial](https://code.claude.com/docs/en/hooks) el 2026-11-27; pendiente observación en una sesión nueva de Claude.

## Aviso de conversación larga

[aviso_conversacion.py](aviso_conversacion.py) es un gancho `UserPromptSubmit`: Claude Code lo ejecuta cada vez que envías un mensaje. Mide el contexto de la última respuesta en el registro de la sesión y, desde 150k tokens, agrega una línea que dice que conviene `/kit-cierre` y después `/clear`. Bajo el umbral no escribe nada, así que no suma ni un token. Solo avisa: cerrar y limpiar lo haces tú. Una conversación larga gasta el límite de uso porque cada mensaje vuelve a leer todo lo anterior ([AHORRO_DE_CONTEXTO.md](../AHORRO_DE_CONTEXTO.md)).

- Se activa copiando el bloque de [aviso.settings.json](aviso.settings.json) a `~/.claude/settings.json` (a la lista `UserPromptSubmit` de `hooks`, si ya hay una) y cambiando `RUTA_DEL_KIT` por la carpeta del kit. Claude Code recarga el archivo solo; si no, se reinicia la sesión. Se desactiva quitando el bloque.
- El umbral se cambia con la variable de entorno `KIT_AVISO_CONTEXTO_MIL` (en miles de tokens).
- Solo lee el final del registro; no escribe nada. Si algo falla (registro ausente o ilegible), termina en silencio.
- Mide el contexto de la respuesta anterior, no el del mensaje que acabas de enviar. Según la documentación de los ganchos, el registro se escribe de forma asíncrona y puede ir un poco atrasado.
- Documentación consultada el 2026-11-04: [ganchos](https://code.claude.com/docs/en/hooks). No está confirmado que el gancho se dispare con comandos de barra como `/clear`.

## Delegaciones y modos de permisos

Una delegación registrada en el proyecto, aunque sea amplia, es una decisión del responsable; no cambia el modo de permisos de Claude Code. Son dos cosas distintas y hay que atender las dos.

En el modo automático, un segundo modelo revisa cada acción antes de ejecutarla. Según la [documentación oficial](https://code.claude.com/docs/en/permission-modes), consultada el 2026-10-18, confía en la carpeta de trabajo y en sus remotos de Git configurados, y trata todo lo demás como externo. Bloquea, entre otras cosas, las acciones destructivas sobre sistemas que no reconoce. Una aprobación dada en la conversación cubre una sola acción, y tiene que nombrar la acción y lo que la hace peligrosa; algunos bloqueos no se levantan sin salir del modo automático.

Por eso, para intervenir un sistema remoto, como un servidor, un panel de control o un sitio por FTP, conviene trabajar en modo Manual, donde cada acción se aprueba al ejecutarla. Se cambia con `Shift+Tab` en la terminal o con el indicador de modo en la extensión de VS Code. Avisarlo al planificar la intervención, no al chocar con el bloqueo: en un caso real, la delegación del proyecto estaba registrada y el modo automático bloqueó igual la escritura en el servidor.

## Un acceso directo por proyecto

Claude Code carga las reglas, el historial de charlas y su memoria automática según la carpeta abierta. Por eso cada proyecto se trabaja en su propia ventana de VS Code, abierta sobre su carpeta, y no desde la carpeta que los contiene.

Regla de uso con este adaptador: todo proyecto, nuevo o antiguo, tiene un acceso directo con su nombre que abre VS Code directamente en su carpeta. Al crear, renombrar o quitar un proyecto, se regeneran los accesos.

[accesos_directos.ps1](accesos_directos.ps1) los crea en Windows:

```text
.\accesos_directos.ps1 -Raices 'RUTA_CONTENEDORA_1','RUTA_CONTENEDORA_2' -Excluir 'NOMBRE_A_OMITIR'
```

- Toma cada subcarpeta de las rutas contenedoras como un proyecto. Omite las que empiezan con punto o guion bajo y las que coincidan con `-Excluir`, que admite comodines.
- Por defecto escribe en la carpeta `Proyectos IA` del escritorio; `-Destino` la cambia y `-Simular` muestra el resultado sin escribir.
- Se puede ejecutar cuantas veces haga falta: agrega los proyectos nuevos y retira los accesos que él mismo creó y cuya carpeta ya no existe. No toca accesos ajenos ni los proyectos.
- Si dos contenedoras tienen una carpeta con el mismo nombre, distingue los accesos añadiendo el nombre de la contenedora.

Las rutas contenedoras y las exclusiones son datos de cada equipo: se guardan fuera del kit, por ejemplo en un archivo `.cmd` dentro de la misma carpeta de accesos que invoque este script.

## Horas por proyecto

Claude Code guarda cada conversación en la carpeta del usuario, separada por carpeta de proyecto, y cada evento lleva su hora. [tiempo_por_proyecto.py](tiempo_por_proyecto.py) suma con eso el tiempo de trabajo por proyecto, sin que haya que anotar nada:

```text
python tiempo_por_proyecto.py
python tiempo_por_proyecto.py --dias 7 --por semana
python tiempo_por_proyecto.py --raiz RUTA_CONTENEDORA --csv horas.csv
```

- Cuenta solo los tramos con actividad: un silencio de más de 15 minutos no suma. `--umbral` cambia ese límite.
- Agrupa por la carpeta en que se abrió cada conversación, así que depende de trabajar cada proyecto en su propia ventana.
- Si se movió la carpeta de los proyectos con la mudanza del kit, cuenta una sola vez las sesiones que la mudanza copió a la carpeta de historial nueva (queda la copia más grande) y suma bajo la carpeta nueva las sesiones anteriores, según el registro de mudanzas del equipo (`--mudanzas CARPETA` indica otro). Sin ese registro, las sesiones anteriores a una mudanza quedan en una fila aparte. `consumo_por_proyecto.py` hace lo mismo.
- `--desde`, `--hasta` y `--dias` acotan el período; `--por` desglosa por día, semana o mes; `--raiz` y `--excluir` filtran carpetas; `--csv` guarda el detalle por día.
- Solo lee las horas y la carpeta de cada evento. No lee ni muestra el contenido de las conversaciones.

Límites: mide el tiempo dentro de Claude Code en este equipo, no lo pensado o hecho fuera ni lo trabajado con otras aplicaciones. Los registros viven en el perfil del usuario y la aplicación puede depurarlos con el tiempo; para conservar la historia, guardar el CSV periódicamente. El script dice cuánto; `/kit-cierre` anota en la bitácora del proyecto qué se hizo en cada sesión, y ambas cosas se cruzan por fecha.

## Tokens por proyecto, sesión y comando

Cada respuesta del modelo queda en esos mismos registros con su consumo. [consumo_por_proyecto.py](consumo_por_proyecto.py) lo suma por proyecto, por sesión y por comando del kit, y es el instrumento para medir un comando antes y después de cambiarlo (regla 7 de [AHORRO_DE_CONTEXTO.md](../AHORRO_DE_CONTEXTO.md)):

```text
python consumo_por_proyecto.py
python consumo_por_proyecto.py --dias 7 --sesiones
python consumo_por_proyecto.py --raiz RUTA_DEL_PROYECTO --csv consumo.csv
```

- **Contexto** es lo que el modelo leyó en una respuesta: la entrada más la caché. Crece con la conversación, porque cada respuesta relee todo lo anterior. **Entrada procesada** es la suma del contexto de todas las respuestas: lo que una conversación larga multiplica.
- **Por comando**: cada invocación de un `/kit-…`, hasta el comando siguiente o `/clear`. «Lo que sumó hasta su primera respuesta» es cuánto creció el contexto hasta lo que el comando entregó antes del siguiente mensaje de la persona: lo que leyó para cumplirlo. El resto del tramo es el trabajo que siguió en la misma conversación.
- **La sesión en curso** (`--actual`, desde la carpeta del proyecto): en pocas líneas, `CONSUMO: EN_RANGO` o `CONSUMO: LARGA`, el contexto actual, el máximo y la entrada procesada de la sesión más reciente de ese proyecto y, en una línea, el total del proyecto entero (sesiones, entrada procesada y salida). `/kit-cierre` lo usa para decir con el dato cuánto pesa ya la conversación.
- **Por sesión** (`--sesiones`): comandos usados, modelo, contexto inicial y máximo, y los subagentes aparte. Marca como larga la que llega a 150 mil tokens de contexto; `--larga` cambia el umbral.
- Una misma respuesta aparece en varias líneas del registro, una por bloque; se cuenta una vez. Un nombre de comando dentro de la salida de una herramienta no cuenta como invocación.
- Del contenido toma solo el nombre de los comandos invocados. No muestra nada más de las conversaciones.

Límites: no es lo que descuenta el plan. La caché leída cuesta menos que la entrada nueva, y la proporción depende del modelo y del plan; `/usage`, dentro de la aplicación, da el uso de la cuenta, pero suma todas las sesiones de la máquina. Si la aplicación compactó la conversación a mitad de un comando, lo que sumó ese comando sale bajo. Mide Claude Code; OpenCode y Codex guardan otros registros.

## Comprobado y no comprobado

Observado el 2026-10-12 con Claude Code 2.1.296 en Windows, en carpetas de prueba sintéticas y sesiones no interactivas:

- Un `AGENTS.md` sin ningún `CLAUDE.md` se cargó solo. En la primera sesión posterior a actualizar desde una versión antigua no se cargó; desde la segunda sí, como advierte la documentación.
- Un `CLAUDE.md` con la línea `@AGENTS.md` cargó las reglas.
- Con la regla de pausa, crear un archivo y editar otro fueron rechazados y los archivos no cambiaron; la lectura siguió funcionando.

En un proyecto real abierto con la extensión de VS Code 2.1.296, las reglas de `AGENTS.md` estaban cargadas, pero `/memory` no las listó. Para comprobar la carga, preguntar en una sesión nueva por el contenido de las reglas pidiendo que no se lea ningún archivo.

`accesos_directos.ps1`: analizador estático sin hallazgos y ejecución en Windows PowerShell 5.1 y PowerShell 7 sobre carpetas sintéticas, incluidos nombres con acentos, nombres repetidos, retiro de accesos obsoletos y conservación de accesos ajenos. La primera ejecución real mostró un fallo, ya corregido: con un destino escrito como `carpeta\.` los accesos se creaban y se retiraban en la misma pasada. No se probó abrir VS Code haciendo doble clic en un acceso.

`tiempo_por_proyecto.py`: once pruebas automáticas (cuatro de ellas, de la mudanza de carpetas) con registros sintéticos y una ejecución sobre los registros reales del equipo, cuyo resultado coincidió con las horas de inicio y fin conocidas de las conversaciones.

`consumo_por_proyecto.py`: catorce pruebas automáticas (tres de ellas, de la mudanza de carpetas) con registros sintéticos (respuestas repetidas, comandos frente a salidas de herramientas, `/model` y `/clear`, primera respuesta, subagentes, líneas dañadas, filtros, informe, CSV, la sesión en curso y las sesiones copiadas por una mudanza) y una ejecución el 2026-11-03 sobre los 55 registros reales del equipo (Claude Code de la extensión de VS Code). Los campos de consumo se comprobaron en ese registro; no se comprobó si versiones anteriores de la aplicación los guardaban igual.

Qué comandos se observaron y cuáles no, y las pruebas del instalador, están en [Comandos del kit](../Comandos_del_kit/README.md#comprobado-y-no-comprobado).
