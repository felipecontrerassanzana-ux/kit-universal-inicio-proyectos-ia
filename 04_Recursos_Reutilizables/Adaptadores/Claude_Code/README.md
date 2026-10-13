# Adaptador para Claude Code

Recurso opcional. Reúne lo específico de Claude Code para trabajar con proyectos que siguen el kit: comandos para iniciar, adoptar, recibir, revisar, retomar, pausar y cerrar sesión, y un bloqueo técnico de escritura para proyectos pausados. Las reglas siguen estando en el núcleo; aquí no hay reglas nuevas.

Cada proyecto lleva, como respaldo, un `CLAUDE.md` de una línea que importa `AGENTS.md`; los comandos lo proponen. El mecanismo de carga de instrucciones y ese archivo están descritos en el [perfil P-02](../../../03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/BASE_CONOCIMIENTO_PLATAFORMAS.md).

## Comandos

| Comando | Cuándo usarlo | Qué hace |
|---|---|---|
| `/kit-iniciar [propósito]` | Carpeta de un proyecto nuevo | Aplica el iniciador 00: etapa 0 si falta propósito, diagnóstico sin escribir |
| `/kit-adoptar [contexto]` | Proyecto existente que no sigue el kit, o sigue una versión anterior | Propone qué crear o ajustar sin mover nada y conservando sus reglas propias; escribe solo tras aceptación |
| `/kit-recibir` | Proyecto que conducía otra aplicación | Inventario, lectura, informe de recepción y, tras aceptación, nota de sucesión. No adopta el kit |
| `/kit-revisar [foco]` | Después de recibir un proyecto y antes de trabajarlo; en uno pausado, al retomarlo | Lee completo lo vigente, por partes, y deja una revisión escrita en el proyecto: cobertura, mapa, diferencias, riesgos y preguntas. No corrige |
| `/kit-retomar [encargo]` | Inicio de una sesión en un proyecto ya recibido | Lee entrada y memoria, compara con los archivos, respeta la pausa e informa |
| `/kit-pausar [motivo]` | El responsable decide pausar | Acta de pausa, memoria al día y, si se acepta, bloqueo de escritura |
| `/kit-cierre` | Fin de una sesión con cambios | Actualiza la memoria persistente y propone o hace el commit |

Ninguno se activa solo: se ejecutan únicamente cuando el usuario los escribe. Cada uno ocupa pocas líneas y lee del kit solo el documento que necesita.

## Instalación

```text
python instalar.py
```

Copia los comandos a la carpeta personal de skills de Claude Code (`~/.claude/skills/`), de modo que estén disponibles en cualquier proyecto del equipo, y escribe en ellos la ubicación real del kit. Opciones: `--simular` muestra lo que haría sin escribir; `--desinstalar` los retira; `--destino` y `--kit` cambian las carpetas.

El instalador solo reemplaza o retira comandos que llevan la marca de este adaptador. Si ya existe una skill ajena con el mismo nombre, la deja intacta y lo informa. Si el kit se mueve a otra carpeta, hay que volver a ejecutarlo. Claude Code detecta los comandos nuevos sin reiniciar; si la carpeta de skills no existía al abrir la sesión, usar `/reload-skills`.

## Bloqueo de escritura durante una pausa

[pausa.settings.json](pausa.settings.json) contiene una regla que deniega a Claude Code editar o crear archivos en la carpeta del proyecto. Se copia como `.claude/settings.json` dentro del proyecto pausado; si ese archivo ya existe, se agrega la regla a su lista `deny`.

- Refuerza la pausa, no la reemplaza: el acta y la indicación humana siguen siendo el registro de la pausa.
- Se retira a mano, borrando la regla o el archivo. Claude Code no puede quitarla, porque la regla también cubre ese archivo. Retirarla es parte de la retoma.
- Cubre las herramientas de edición de Claude Code y las redirecciones de comandos que reconoce. No impide que un script escriba por su cuenta ni afecta a otras aplicaciones.
- Para una revisión excepcional autorizada durante la pausa, el responsable retira la regla, se hace el ajuste y se vuelve a colocar.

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

## Comprobado y no comprobado

Observado el 2026-10-12 con Claude Code 2.1.296 en Windows, en carpetas de prueba sintéticas y sesiones no interactivas:

- Un `AGENTS.md` sin ningún `CLAUDE.md` se cargó solo. En la primera sesión posterior a actualizar desde una versión antigua no se cargó; desde la segunda sí, como advierte la documentación.
- Un `CLAUDE.md` con la línea `@AGENTS.md` cargó las reglas.
- Con la regla de pausa, crear un archivo y editar otro fueron rechazados y los archivos no cambiaron; la lectura siguió funcionando.

En un proyecto real abierto con la extensión de VS Code 2.1.296, las reglas de `AGENTS.md` estaban cargadas, pero `/memory` no las listó. Para comprobar la carga, preguntar en una sesión nueva por el contenido de las reglas pidiendo que no se lea ningún archivo.

`accesos_directos.ps1`: analizador estático sin hallazgos y ejecución en Windows PowerShell 5.1 y PowerShell 7 sobre carpetas sintéticas, incluidos nombres con acentos, nombres repetidos, retiro de accesos obsoletos y conservación de accesos ajenos. La primera ejecución real mostró un fallo, ya corregido: con un destino escrito como `carpeta\.` los accesos se creaban y se retiraban en la misma pasada. No se probó abrir VS Code haciendo doble clic en un acceso.

Observado en sesiones interactivas sobre proyectos reales: `/kit-recibir`, `/kit-adoptar` y `/kit-retomar`. No observado: `/kit-iniciar`, `/kit-revisar`, `/kit-pausar` y `/kit-cierre`. El instalador tiene seis pruebas automáticas en `pruebas/`, incluida la comprobación de que todas las rutas escritas en los comandos existen.
