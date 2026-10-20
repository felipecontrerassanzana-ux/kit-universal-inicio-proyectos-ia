# Adaptador para Claude Code

Recurso opcional. Reúne lo específico de Claude Code para trabajar con proyectos que siguen el kit: comandos para iniciar, adoptar, recibir, revisar, retomar, pausar, reactivar, preparar informes y cerrar sesión, y un bloqueo técnico de escritura para proyectos pausados. Las reglas siguen estando en el núcleo; aquí no hay reglas nuevas.

Cada proyecto lleva, como respaldo, un `CLAUDE.md` de una línea que importa `AGENTS.md`; los comandos lo proponen. El mecanismo de carga de instrucciones y ese archivo están descritos en el [perfil P-02](../PERFILES_DE_APLICACION.md).

## Comandos

| Comando | Cuándo usarlo | Qué hace |
|---|---|---|
| `/kit-iniciar [propósito]` | Carpeta de un proyecto nuevo | Aplica el iniciador 00: etapa 0 si falta propósito, diagnóstico sin escribir |
| `/kit-adoptar [contexto]` | Proyecto existente que no sigue el kit, o sigue una versión anterior | Propone qué crear o ajustar sin mover nada y conservando sus reglas propias; escribe solo tras aceptación |
| `/kit-recibir` | Proyecto que conducía otra aplicación | Inventario, lectura, informe de recepción y, tras aceptación, nota de sucesión. No adopta el kit |
| `/kit-revisar [foco]` | Después de recibir un proyecto y antes de trabajarlo; en uno pausado, al retomarlo | Lee completo lo vigente, por partes, y deja una revisión escrita en el proyecto: cobertura, mapa, diferencias, riesgos y preguntas. No corrige |
| `/kit-retomar [encargo]` | Inicio de una sesión en un proyecto ya recibido | Lee la línea de estado, la entrada y la memoria, compara con los archivos e informa. No levanta pausas: si encuentra una, sugiere `/kit-reactivar` |
| `/kit-pausar [motivo]` | El responsable decide pausar | Pausa registrada como decisión, memoria y línea de estado al día y, si se acepta, bloqueo de escritura |
| `/kit-reactivar [alcance]` | El responsable decide levantar una pausa | Registra la reactivación como decisión con su alcance, actualiza la memoria y la línea de estado y pide retirar a mano el bloqueo de escritura si lo hay |
| `/kit-informe [destinatario y propósito]` | Hay que entregar un informe a alguien de fuera del trabajo: gerencia, dueño, cliente | Acuerda quién firma, quién lee y qué decisión busca; escribe con la variante de cierre, avance o propuesta; pasa la revisión de redacción en cada versión, genera y revisa el PDF, y registra las exclusiones como decisiones |
| `/kit-cierre` | Fin de una sesión de trabajo | Actualiza la memoria persistente, anota la sesión en la bitácora y propone o hace el commit |

Cada comando dice al empezar qué nivel de modelo le conviene, solo si el de la sesión es de otro nivel, y pregunta si se cambia; al terminar sugiere el del paso siguiente. Los niveles, los modelos que les corresponden y cómo cambiar de uno a otro están en [MODELOS.md](MODELOS.md), el único archivo del kit con nombres de modelos.

Ninguno se activa solo: se ejecutan únicamente cuando el usuario los escribe. Cada uno ocupa pocas líneas y lee del kit solo el documento que necesita, salvo `/kit-iniciar`, que aplica el iniciador 00 y con él la lectura del núcleo completo.

## Instalación

```text
python instalar.py
```

Copia los comandos a la carpeta personal de skills de Claude Code (`~/.claude/skills/`), de modo que estén disponibles en cualquier proyecto del equipo, y escribe en ellos la ubicación real del kit. Opciones: `--simular` muestra lo que haría sin escribir; `--desinstalar` los retira; `--destino` y `--kit` cambian las carpetas.

Los mismos comandos pueden instalarse para ChatGPT Codex y OpenCode con `python instalar.py --aplicacion codex` o `--aplicacion opencode`. Las dos aplicaciones leen la carpeta `~/.agents/skills/`, así que basta con una de las dos opciones. Ahí se instala una versión sin lo propio de Claude Code: sin `$ARGUMENTS`, con el nivel de modelo remitido al manual y con lo necesario para que no se ejecuten solos. Esa versión no se ha probado todavía en ninguna de las dos aplicaciones; su guía está en preparación.

El instalador solo reemplaza o retira comandos que llevan la marca de este adaptador. Si ya existe una skill ajena con el mismo nombre, la deja intacta y lo informa. Si el kit se mueve a otra carpeta, hay que volver a ejecutarlo. Claude Code detecta los comandos nuevos sin reiniciar; si la carpeta de skills no existía al abrir la sesión, usar `/reload-skills`.

## Bloqueo de escritura durante una pausa

[pausa.settings.json](pausa.settings.json) contiene una regla que deniega a Claude Code editar o crear archivos en la carpeta del proyecto. Se copia como `.claude/settings.json` dentro del proyecto pausado; si ese archivo ya existe, se agrega la regla a su lista `deny`.

- Refuerza la pausa, no la reemplaza: el acta y la indicación humana siguen siendo el registro de la pausa.
- Se retira a mano, borrando la regla o el archivo. Claude Code no puede quitarla, porque la regla también cubre ese archivo. Retirarla es parte de la reactivación: `/kit-reactivar` pide hacerlo antes de escribir.
- Cubre las herramientas de edición de Claude Code y las redirecciones de comandos que reconoce. No impide que un script escriba por su cuenta ni afecta a otras aplicaciones.
- Para una revisión excepcional autorizada durante la pausa, el responsable retira la regla, se hace el ajuste y se vuelve a colocar.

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
- `--desde`, `--hasta` y `--dias` acotan el período; `--por` desglosa por día, semana o mes; `--raiz` y `--excluir` filtran carpetas; `--csv` guarda el detalle por día.
- Solo lee las horas y la carpeta de cada evento. No lee ni muestra el contenido de las conversaciones.

Límites: mide el tiempo dentro de Claude Code en este equipo, no lo pensado o hecho fuera ni lo trabajado con otras aplicaciones. Los registros viven en el perfil del usuario y la aplicación puede depurarlos con el tiempo; para conservar la historia, guardar el CSV periódicamente. El script dice cuánto; `/kit-cierre` anota en la bitácora del proyecto qué se hizo en cada sesión, y ambas cosas se cruzan por fecha.

## Comprobado y no comprobado

Observado el 2026-10-12 con Claude Code 2.1.296 en Windows, en carpetas de prueba sintéticas y sesiones no interactivas:

- Un `AGENTS.md` sin ningún `CLAUDE.md` se cargó solo. En la primera sesión posterior a actualizar desde una versión antigua no se cargó; desde la segunda sí, como advierte la documentación.
- Un `CLAUDE.md` con la línea `@AGENTS.md` cargó las reglas.
- Con la regla de pausa, crear un archivo y editar otro fueron rechazados y los archivos no cambiaron; la lectura siguió funcionando.

En un proyecto real abierto con la extensión de VS Code 2.1.296, las reglas de `AGENTS.md` estaban cargadas, pero `/memory` no las listó. Para comprobar la carga, preguntar en una sesión nueva por el contenido de las reglas pidiendo que no se lea ningún archivo.

`accesos_directos.ps1`: analizador estático sin hallazgos y ejecución en Windows PowerShell 5.1 y PowerShell 7 sobre carpetas sintéticas, incluidos nombres con acentos, nombres repetidos, retiro de accesos obsoletos y conservación de accesos ajenos. La primera ejecución real mostró un fallo, ya corregido: con un destino escrito como `carpeta\.` los accesos se creaban y se retiraban en la misma pasada. No se probó abrir VS Code haciendo doble clic en un acceso.

`tiempo_por_proyecto.py`: siete pruebas automáticas con registros sintéticos y una ejecución sobre los registros reales del equipo, cuyo resultado coincidió con las horas de inicio y fin conocidas de las conversaciones.

Observado en sesiones interactivas sobre proyectos reales: `/kit-recibir`, `/kit-adoptar`, `/kit-retomar` y `/kit-revisar`. No observado: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar`, `/kit-informe` y `/kit-cierre`. El instalador tiene seis pruebas automáticas en `pruebas/`, incluida la comprobación de que todas las rutas escritas en los comandos existen.
