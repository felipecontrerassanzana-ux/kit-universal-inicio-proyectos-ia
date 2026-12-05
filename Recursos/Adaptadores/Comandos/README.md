# Comandos del kit

Recurso opcional, común a Claude Code, ChatGPT Codex y OpenCode. Reúne los comandos que llevan el método a la práctica y el instalador que los pone en cada aplicación. Las reglas siguen estando en el núcleo; aquí no hay reglas nuevas.

Lo que solo vale para Claude Code, como el bloqueo de escritura para proyectos pausados, los accesos directos y el cálculo de horas, está en el [adaptador de Claude Code](../Claude/README.md).

## Comandos

Los skills declaran el contexto de ejecución y remiten a la acción de conversación nueva del cliente actual. Sus recomendaciones usan la sintaxis del agente que ejecuta: `/kit-retomar` en Claude Code, `$kit-retomar` o `/skills` en Codex CLI/VS Code y `@kit-retomar` en OpenCode. La lectura y el consumo solo se acreditan con un registro identificado de la sesión y compatible con su aplicación. La cobertura Codex incorporada en 3.27.2 admite las [lecturas verificables](../Codex/README.md#cobertura-de-lecturas); SIN_REGISTRO exige declaración manual y una lectura parcial exige completar los rangos. Las capacidades y límites están en los [perfiles](../PERFILES_DE_APLICACION.md#contexto-efectivo-de-ejecución).

| Comando | Cuándo usarlo | Qué hace |
|---|---|---|
| `/kit-iniciar [propósito]` | Carpeta de un proyecto nuevo | Aplica el iniciador 00: etapa 0 si falta propósito, diagnóstico sin escribir |
| `/kit-adoptar [contexto]` | Proyecto existente que no sigue el kit, o sigue una versión anterior | Contrasta criterios anteriores con el kit vigente y propone adecuaciones y particularidades justificadas, sin mover nada; escribe solo tras aceptación |
| `/kit-recibir` | Proyecto que conducía otra aplicación | Inventario, lectura, informe de recepción y, tras aceptación, nota de sucesión. No adopta el kit |
| `/kit-revisar [foco]` | Después de recibir un proyecto y antes de trabajarlo; en uno pausado, al retomarlo | Lee completo lo vigente, por partes, y deja una revisión escrita en el proyecto: cobertura, mapa, diferencias, riesgos y preguntas. Contrasta fecha y autoridad de las fuentes; no confunde historia con estado actual. No corrige ni ejecuta verificadores sin autorización |
| `/kit-retomar [encargo]` | Inicio de una sesión en un proyecto ya recibido | Lee enteros la línea de estado, la entrada, el estado vigente de la memoria y lo que el orden de arranque del proyecto manda leer, y comprueba con `sesion.py cobertura` que no le faltó nada. Después compara con los archivos e informa las lecturas incompletas y las diferencias que requieren acción; si la cobertura es completa, no la anuncia. Propone cómo seguir: el encargo de hoy o la primera acción registrada, con el nivel de modelo si cambia. No levanta pausas: si encuentra una, sugiere `/kit-reactivar` |
| `/kit-pausar [motivo]` | El responsable decide pausar | Pausa registrada como decisión, memoria y línea de estado al día y, si se acepta, bloqueo de escritura |
| `/kit-reactivar [alcance]` | El responsable decide levantar una pausa | Registra la decisión y su alcance, concilia la memoria completa y los registros de transición exigidos por el proyecto, y pide retirar a mano el bloqueo de escritura si lo hay. Conserva el acta histórica y los permisos de cada rol. Una reactivación parcial deja EN_EJECUCION con lo demás suspendido |
| `/kit-redactar [documento, lector y propósito]` | Hay que escribir o revisar un documento que lee una persona: un README, un manual, una guía, una propuesta | Acuerda lector y propósito, muestra el esquema antes de redactar si el documento es nuevo, contrasta con las fuentes, aplica la revisión editorial del método de narrativa y muestra cada versión antes de integrarla |
| `/kit-informe [destinatario y propósito]` | Hay que entregar un informe a alguien de fuera del trabajo: gerencia, dueño, cliente | El mismo proceso que `/kit-redactar`, más lo propio del informe: acuerda quién firma y qué decisión busca; escribe con la variante de cierre, avance o propuesta; pasa el control de redacción en cada versión, genera y revisa el PDF, y registra las exclusiones como decisiones |
| `/kit-reorganizar [carpeta o tema]` | La documentación de un proyecto creció y hay que reordenarla | Mira la forma de las carpetas con `indices.py mapa`, propone por tema la tabla de movimientos y espera la aprobación; simula y aplica con `mover_archivos.py`, que corrige los enlaces también en los registros históricos y se niega si dejaría uno roto; dos commits y los índices de carpeta al día |
| `/kit-transcribir [archivos o carpeta]` | Hay audios o videos, como notas de voz, que pasar a texto | Comprueba el motor de [transcripción](<../../Herramientas/Transcripcion/README.md>) y, si falta, pide autorización para instalarlo en su entorno propio, fuera del proyecto; acuerda la carpeta de salida, el idioma y el modelo; transcribe en el equipo, sin enviar el audio a ningún servicio y sin tocar los originales; y deja dicho que una transcripción automática no es una fuente hasta que una persona la contraste con el audio |
| `/kit-cierre` | Fin de una sesión de trabajo | Actualiza la memoria persistente, anota la sesión en la bitácora, propone o hace el commit y verifica que todo quedó guardado. Repetirlo no duplica nada; si una sesión se corta a medias o el cierre queda con pendientes, la próxima retoma lo avisa |

Cada comando dice al empezar qué nivel de modelo le conviene, solo si el de la sesión es de otro nivel, y pregunta si se cambia; al terminar sugiere el del paso siguiente. Los niveles, los modelos que les corresponden y cómo cambiar de uno a otro están en [MODELOS.md de Claude Code](../Claude/MODELOS.md) y en [MODELOS.md de Codex](../Codex/MODELOS.md), los únicos archivos del kit con nombres de modelos.

En Codex, si falta el aviso del gancho, la identificación se intenta automáticamente con `sesion.py modelo --aplicacion codex`, desde el turno abierto del hilo y proyecto validados. Con datos compatibles no se pide declarar el modelo. Esto no cambia su selección ni aprueba el gancho; una incompatibilidad conserva la consulta humana como alternativa.

Ninguno se activa solo: se ejecutan únicamente cuando el usuario los escribe. Cada uno ocupa pocas líneas y lee del kit solo el documento que necesita, salvo `/kit-iniciar`, que aplica el iniciador 00 y con él la lectura del núcleo completo.

Todos los comandos instalados incluyen el recordatorio de pruebas exclusivamente locales del componente 05, para las tres aplicaciones. Al adoptar se contrastan las instrucciones antiguas de CI y se propone desactivar los flujos de pruebas; escribir la regla o reinstalar comandos no desactiva por sí solo GitHub Actions. Cada proyecto concilia sus flujos en su propia sesión.

## Instalación

En Windows, lo más corto es abrir `Instalador del kit.cmd`, en la carpeta del kit. Revisa el equipo, instala Git y Python si faltan y tú lo aceptas, detecta Claude Code, ChatGPT Codex y OpenCode, instala Claude Code o ChatGPT con Codex si faltan, y deja estos comandos en las que elijas. Su pestaña de Mantenimiento ve las versiones, reinstala, retira los obsoletos y desinstala. Lo abre la persona; una sesión de IA no debe ejecutarlo. Cómo se usa, en la [guía del instalador](<../../Herramientas/Instalador/Guía del instalador.md>).

Lo que sigue es lo que el instalador hace por debajo, y sirve en cualquier sistema:

```text
python instalar.py
```

Copia los comandos a la carpeta personal de skills de Claude Code (`~/.claude/skills/`), de modo que estén disponibles en cualquier proyecto del equipo, y escribe en ellos la ubicación real del kit y la versión del kit de la que vienen. Opciones: `--simular` muestra lo que haría sin escribir; `--desinstalar` los retira; `--destino` y `--kit` cambian las carpetas; `--instalar-modulos` instala con pip, sin preguntar, los módulos de Python que el kit necesita (PyMuPDF y Pillow; lista única en [`modulos_python.json`](<../../Herramientas/modulos_python.json>)) si este Python no los tiene. Al terminar, si faltan, pregunta cuando hay una persona delante y, si no, avisa con la orden exacta: son requisitos del kit, porque `/kit-informe` los necesita para comprobar y mirar los PDF.

Deja además la ubicación del kit en `~/.kit-universal/ruta.txt`. Junto a ella, el instalador del kit guarda `carpeta_proyectos.txt`, la carpeta donde la persona tiene sus proyectos (paso `01d`), que `sesion.py carpeta` lee y de la que `/kit-iniciar` parte para proponer dónde crear un proyecto; este script no la toca. Los archivos de reglas de los proyectos no llevan esa ruta, porque es de cada equipo y los proyectos viajan por GitHub o AnyDesk: remiten a ese archivo. Con `--destino` no se escribe, salvo que se indique `--archivo-ruta`; `--desinstalar` lo deja. `--versiones` avisa si falta o apunta a otra copia del kit.

Los mismos comandos pueden instalarse para ChatGPT Codex y OpenCode con `python instalar.py --aplicacion codex` o `--aplicacion opencode`. Cada opción instala su propio perfil: Codex en `~/.agents/skills/` y OpenCode en `~/.config/opencode/skills/`. Si usas las dos aplicaciones, instala cada perfil para que sus instrucciones no se sobrescriban. En esos destinos se instala una versión sin `$ARGUMENTS` ni instrucciones exclusivas de Claude Code. El nivel de modelo remite a la guía común y la invocación queda a cargo de la persona.

En OpenCode 2 se usan escribiendo `@` y el nombre, por ejemplo `@kit-adoptar`: no aparecen en la lista que se abre con `/`, y su documentación no describe un metadato que los ofrezca como comandos con barra. OpenCode 2 también descubre las carpetas compatibles de Claude Code y Codex, pero su carpeta global propia tiene precedencia sobre ellas.

Al actualizar desde la carpeta compartida anterior, reinstala Codex y OpenCode. Esto restaura cada perfil en su destino propio; conserva `.agents/skills`, que Codex sigue usando. Por probar: si el texto que se escribe junto a la mención le llega como encargo.

En ChatGPT Codex, según su documentación, se escriben con `$` y el nombre (`$kit-retomar`) o se eligen con `/skills`, y el archivo `agents/openai.yaml` que el instalador deja con cada comando apaga su invocación por iniciativa de la IA sin impedir la explícita; el 2026-11-06 se probó en un equipo limpio con la aplicación de ChatGPT (C-46): el instalador y los comandos de entrada y cierre funcionaron, y en esa versión la conversación nueva se abre con `/new`. Falta probarla con una recepción o una adopción y en OpenCode; la guía de ambas está en preparación.

Para mantenerlos:

- `python instalar.py --versiones` lista la versión de cada comando instalado frente a la del kit, y avisa de los que quedaron atrás.
- `python instalar.py --retirar-obsoletos` retira los comandos instalados con la marca del kit cuyo nombre ya no está en él. Con `--simular` solo los muestra.

Desde 4.0.0, `--migrar-entorno` pide reparar referencias antiguas de esta copia en los ganchos y los dos archivos de ayuda del escritorio. Solo actúa cuando detecta el iniciador de la estructura nueva, comprueba cada archivo destino y respalda los originales antes de escribir. No activa ganchos; los conflictos quedan visibles y devuelven código 1 aunque los comandos se hayan instalado. Con `--destino` no consulta el entorno personal. El paso 04 del instalador usa esta opción al reinstalar en el equipo real. Si las referencias ya coinciden con la estructura vigente, no propone cambios; al cambiar una definición de gancho puede hacer falta revisarla y aprobarla de nuevo en el cliente.

El instalador solo reemplaza o retira comandos que llevan la marca de este adaptador. Si ya existe una skill ajena con el mismo nombre, la deja intacta y lo informa. Si el kit se mueve a otra carpeta, hay que volver a ejecutarlo. Claude Code detecta los comandos nuevos sin reiniciar; si la carpeta de skills no existía al abrir la sesión, usar `/reload-skills`.

## Comprobado y no comprobado

El instalador tiene pruebas automáticas en `pruebas/`, incluida la comprobación de que todas las rutas escritas en los comandos existen, la de que cada comando instalado lleva la versión del kit y la del retiro de obsoletos.

Con Claude Code, once de los doce comandos se observaron al menos una vez; `/kit-transcribir`, no. `/kit-recibir`, `/kit-adoptar`, `/kit-retomar`, `/kit-revisar`, `/kit-cierre`, `/kit-redactar`, `/kit-informe`, `/kit-reorganizar` e `/kit-iniciar` se vieron sobre proyectos reales; `/kit-cierre` cierra cada sesión del mantenimiento del kit antes de retomar la siguiente. `/kit-pausar` y `/kit-reactivar` se vieron solo sobre copias, y falta un uso real de los dos.

En ChatGPT Codex se observaron el instalador, los comandos de entrada y de cierre en un proyecto nuevo, `/kit-iniciar`; se observó una adopción real en VS Code con contraste incompleto de un criterio heredado. El comando se reforzó después y Felipe confirmó que el contraste corregido se hace bien; una recepción completa conserva su observación pendiente. Los ensayos de continuidad en terminal no acreditan por sí solos otros clientes. En OpenCode 2.1.3 se observó `@kit-adoptar` en dos proyectos, con los fallos que recogen los casos C-17 y C-18 del mantenimiento. Posteriormente se contrastaron fragmentos de apertura y cierre en OpenCode 2.4.3 y se corrigió la pausa entre pasos del modo reducido; falta observar el flujo continuo con esa corrección. En OpenCode 2.4.4 se observaron recepción, adopción, reactivación y revisión sobre un proyecto real: hubo conciliación incompleta de la reactivación, fallos de permisos y clasificación del modelo, con correcciones posteriores en el propio uso. El kit refuerza esas instrucciones; su conducta corregida conserva observación pendiente. Esto no acredita todos los comandos ni un uso real de pausa en ese cliente.
