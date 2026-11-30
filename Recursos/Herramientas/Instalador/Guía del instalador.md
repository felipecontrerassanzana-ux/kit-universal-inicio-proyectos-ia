# Guía del instalador

Para quien abre el instalador por primera vez, o vuelve a él después. Funciona en Windows 10 y 11. En otro sistema, se instalan con `python instalar.py`, como explica la [guía de los comandos](<../../Adaptadores/Comandos_del_kit/README.md>).

## Para qué sirve

Deja el equipo listo para trabajar con el kit. Revisa qué hay, instala lo que falte, siempre preguntando antes, y pone los comandos del kit (`/kit-iniciar`, `/kit-retomar` y los demás) en las aplicaciones de IA que uses. Después sirve para mantenerlo: ver qué versión hay, reinstalar si moviste el kit y actualizarlo.

Lo abres tú, con doble clic en `Instalador del kit.cmd`, que está en la carpeta del kit. Una sesión de IA no debe ejecutarlo: por eso nada se instala sin una casilla que solo tú marcas. No requiere permisos de administrador. Si un programa que instala sí los pide, Windows te los solicita en ese momento.

## La primera vez en un equipo

1. Abre `Instalador del kit.cmd`. Si algo falta o falla, lo dice en una consola negra antes de abrir el instalador. La ventana se abre a un tamaño acorde a tu pantalla.
2. Espera unos segundos mientras revisa el equipo. Arriba, en «Equipo», aparecen etiquetas: verdes si algo está bien, naranjas si falta. Pasa el mouse sobre una para ver el detalle. Si hay avisos, aparece una línea amarilla con su número; púlsala para verlos.
3. Revisa las filas. Cada una es una aplicación o una herramienta, con su estado y sus casillas. Viene marcado lo que falta y conviene, y lo que ya está no se vuelve a instalar. El ⓘ de la derecha explica para qué sirve cada cosa al pasar el mouse.

   | Fila | Por qué |
   |---|---|
   | Acceso a GitHub, requisito | El kit se obtiene de un repositorio privado y se actualiza desde ahí: sin una cuenta con acceso no hay actualizaciones. Dice «Conectado» o «Falta acceso»; si falta, cuenta como algo por hacer y Instalar abre el inicio de sesión (si la cuenta aún no es colaboradora, hay que aceptar la invitación del responsable) |
   | Carpeta de proyectos, requisito | La carpeta donde viven tus proyectos, una subcarpeta por proyecto. Se propone Documentos\Proyectos IA, o la que ya quedó guardada; con «Examinar…» eliges otra. Se crea si no existe y se guarda en tu carpeta personal (`.kit-universal\carpeta_proyectos.txt`). `/kit-iniciar` propone crear cada proyecto nuevo dentro de ella y los accesos del escritorio parten de ella. Sin una carpeta de proyectos, el instalador no deja continuar |
   | Aplicación de IA, elige al menos una | Es con quien trabajas cada proyecto. Cada fila dice si está instalada y en qué estado están sus comandos: al día, sin comandos, atrasados o de otra copia del kit. «Comandos» los pone en esa aplicación |
   | Python | Necesario para los comandos del kit, que se instalan con él; también lo usan sus herramientas. Sin Python el kit funciona con pedidos en tus palabras, pero sin comandos. La misma casilla instala con `pip` los módulos de Python que el kit necesita y no vienen con Python (PyMuPDF para revisar los PDF y Pillow para preparar sus capturas); si Python ya está y solo faltan esos módulos, la casilla sigue visible para eso |
   | Git | Requisito del kit: lleva el historial de cada proyecto, de modo que cada trabajo terminado y cada cierre quedan como una versión y se puede volver atrás, sin cuenta ni internet. Si falta y no lo marcas, el instalador no deja continuar |
   | Tildes en Git | Que Git muestre bien los nombres con tildes y ñ. Aparece solo si hace falta |
   | Opcional, desplegable | Solo dos cosas: la herramienta de GitHub o GitLab, si respaldas ahí tus propios proyectos (el acceso al repositorio del kit va aparte, en los requisitos), y los accesos de tus proyectos en el escritorio, que parten de la carpeta de proyectos y suman las otras carpetas que indiques |

   La aplicación de IA no viene elegida: la eliges tú. Si falta una que el instalador sabe instalar (Claude Code o ChatGPT con Codex), su fila ofrece «Instalar». OpenCode se instala a mano: pasa el mouse sobre «Se instala a mano» para ver cómo. VS Code, que usan los accesos de los proyectos, tiene su fila en «Herramientas» y dice «Instalado» o «Falta»; si falta, ofrece «Instalar»; usa el instalador de usuario y no pide administrador.
4. Mira la barra de abajo, que siempre está a la vista. «Qué se hará» es la lista exacta de lo que pasará con lo marcado. Si algo impide instalar, aparece debajo en amarillo con su razón; por ejemplo, que falta elegir una aplicación de IA, o que marcaste comandos sin Python.
5. Marca «Acepto lo que se hará». Sin esa casilla, el botón Instalar no se activa.
6. Pulsa Instalar y sigue el avance en Progreso. Al terminar se abre Resumen, que cuenta qué se hizo y qué ya estaba. Puedes guardarlo.
7. Falta tu parte: iniciar sesión en cada aplicación, dentro de ella, y en el servicio remoto si lo elegiste. El instalador no pide ni guarda cuentas ni claves.
8. Pulsa «Volver a revisar» para ver cómo quedó.

## Las pestañas

| Pestaña | Para qué |
|---|---|
| Inicio | Revisar el equipo, elegir qué instalar y aceptar |
| Progreso | Ver cada paso con su estado y su tiempo, y detener la instalación después del paso en curso |
| Consola | Leer el detalle de lo que hizo cada paso; sirve cuando algo falla |
| Resumen | Ver qué quedó hecho, qué se omitió por estar ya hecho y qué falló, y guardarlo |
| Guías | Consultar los documentos del kit con formato, buscar en todos y abrirlos en VS Code |
| Mantenimiento | Cuidar lo instalado; se explica abajo |
| Mover carpeta | Llevar todo lo que hay dentro de una carpeta a otra copiando y verificando, con las rutas de los proyectos al día y el original intacto; se explica abajo |

## Qué pide tu confirmación

| Acción | Cómo se confirma |
|---|---|
| Todo lo de «Qué se hará» en Inicio | La casilla de aceptación |
| Retirar comandos obsoletos | Una pregunta antes de empezar |
| Desinstalar los comandos | Una pregunta antes de empezar |
| Actualizar el kit | Una pregunta antes de empezar; trae el kit hasta la última versión publicada (no hasta el trabajo que aún no sale en una versión) y reinstala los comandos |
| Conectar con GitHub | Abre el inicio de sesión si hace falta; no pide ni guarda tu contraseña |

Revisar el equipo, ver versiones, ver los cambios del kit, exportar el diagnóstico y abrir carpetas no cambian nada y no preguntan. Reinstalar tampoco pregunta, porque solo reemplaza lo del kit por la versión vigente.

## Qué significan los avisos

| Aviso | Qué hacer |
|---|---|
| «El kit está en la rama…, no en la principal» | El kit tiene trabajo sin integrar. Un proyecto que lo adopte o lo revise leería eso y no lo vigente. Vuelve el kit a su rama principal antes de usarlo en un proyecto |
| «El kit tiene… cambios sin confirmar» | Hay archivos del kit modificados. Si no sabes por qué, no lo uses en un proyecto hasta aclararlo |
| «La copia del kit va… detrás del remoto» | Hay una versión más nueva. En Mantenimiento: Actualizar el kit (también reinstala los comandos) |
| «Sin acceso al repositorio del kit en GitHub» | Tu cuenta no ve el repositorio privado, y sin eso no hay actualizaciones (es un requisito del kit). Pulsa Conectar con GitHub, inicia sesión con la cuenta que invitó el responsable y acepta la invitación como colaborador (llega por correo) |
| «Git no tiene identidad» | Sin nombre y correo no se pueden hacer commits. Fíjalos con `git config`, para todos tus proyectos o para uno solo |
| «Git muestra los nombres con tildes y ñ como códigos» | Sin el ajuste `core.quotepath`, Git escribe `Gu\303\255a` en vez de `Guía`, y la IA puede no reconocer el archivo. Sirve si usas Git y tus nombres llevan tildes o ñ; si no, no cambia nada. No toca archivos. Viene marcado en «Tildes en Git»; para deshacerlo: `git config --global --unset core.quotepath` |
| «El modelo predeterminado de Claude Code es… opus» | Toda sesión nueva empieza con el modelo más capaz, también para tareas simples, y gasta más. Se cambia dentro de Claude Code, con `/model sonnet` |

## Cuando algo cambia

- **Moviste el kit a otra carpeta.** Los comandos guardan la ruta del kit, y los proyectos la leen de `.kit-universal/ruta.txt`, en tu carpeta personal. Abre el instalador desde la nueva ubicación y, en Mantenimiento, pulsa Reinstalar los comandos: actualiza las dos cosas. Ver versiones te muestra «otra copia» si alguno quedó apuntando a la carpeta anterior.
- **Salió una versión nueva del kit.** El instalador lo avisa al abrirse, y `/kit-retomar` también. En Mantenimiento, Actualizar el kit trae los cambios y reinstala los comandos. Solo funciona si el kit se copió con Git y tu cuenta de GitHub tiene acceso al repositorio.
- **Cambias de equipo.** Copia o clona el kit, ábrelo desde ahí y haz la primera vez otra vez. Tus proyectos no se mueven solos: eso está propuesto, pero todavía no existe.
- **Quieres quitar los comandos.** Mantenimiento, Desinstalar los comandos. Solo retira los que instaló este kit y deja intactos los de otras personas.
- **Algo falló y quieres pedir ayuda.** Abre Consola para ver qué pasó y usa Exportar diagnóstico. El archivo queda en la carpeta de registros, con las claves ocultas y sin tu nombre ni tu correo. Léelo antes de compartirlo.

Preparación sin publicar: si una actualización futura cambia las carpetas internas del kit, el instalador puede pedir que cierres la ventana y vuelvas a abrir `Instalador del kit.cmd`. No sigas usando la ventana anterior. Al reinstalar sobre esa estructura, se reparan solo referencias existentes de esta copia en ganchos y archivos de ayuda, con respaldo en `~/.kit-universal/respaldos-estructura/`. No activa ganchos ni modifica proyectos. Si hay un JSON dañado, un destino ausente o un cambio concurrente, conserva lo que no puede reparar y lo informa como pendiente. Las copias que salten desde una versión sin puente, incluida 3.27.2, pueden necesitar reabrir y volver a pulsar «Reinstalar los comandos»; antes hay que revisar el resultado de la actualización.

En Mantenimiento, lo que toca comandos se aplica a las aplicaciones instaladas y a las que ya los tienen.

## Mover una carpeta con los proyectos

Sirve para subir, bajar o renombrar la carpeta que contiene tus proyectos, por ejemplo de `Documentos\Proyectos IA\ChatGPT` a `Documentos\Proyectos IA`. La hace el instalador, que es código y no una conversación con una IA. **Copia, comprueba y deja el original intacto**: borrarlo es un paso aparte, que tú decides cuando hayas evaluado el resultado.

1. En **Mover carpeta**, escribe o elige con Examinar la carpeta **Desde** (la que tiene los proyectos dentro) y la carpeta **Hasta** (a donde van). Se lleva todo lo que hay dentro de la primera, sin juzgar qué sirve: lo que haya que borrar o ignorar se decide después. Si no quieres llevar todo, pulsa **Elegir qué se lleva…**: aparece la lista de lo que hay dentro, con su peso y su estado de Git, todo marcado. Desmarca lo que se queda donde está; sus referencias a lo que se va se corrigen, y las que apuntan a lo que se queda no cambian. Si cambias una carpeta, la lista se vuelve a pedir, y cada cambio de lo marcado exige volver a pulsar Comprobar.
2. Pulsa **Comprobar**. No copia nada. Te dice qué se copiaría y cuánto pesa, si hay espacio en el disco, qué rutas escritas en los proyectos se reescribirían, qué proyectos tienen cambios sin guardar en Git y **qué carpetas están en uso**.
3. Debajo de los botones, la ventana dice **LISTA** o **NO LISTA** y, si no lo está, por qué. Si dice que hay carpetas en uso, es un aviso y **no impide copiar**: copiar no toca el original, y si un archivo cambiara mientras se copia, la verificación lo detecta y quita la copia. Conviene cerrar las ventanas de VS Code y de Claude Code que las usen para que nada cambie, y sí o sí antes de **Borrar el original…**: Windows no deja borrar una carpeta en uso, y esa orden se niega, sin borrar nada, mientras alguna lo esté. La carpeta **Desde** misma no se comprueba: el propio instalador, VS Code o una sesión de Claude pueden tenerla como carpeta de trabajo sin que eso importe.
4. Si hay proyectos con cambios sin guardar, lo mejor es guardarlos antes con un commit. Si decides seguir igual, marca la casilla de aceptación: se copian tal cual están.
5. **Copiar y verificar** se habilita solo cuando la comprobación salió bien con esas mismas carpetas, y pide confirmar. Entonces:
   - copia cada carpeta y archivo;
   - comprueba que la copia es **idéntica al original, archivo por archivo**, con el tamaño, la fecha, los atributos y el SHA-256 del contenido de cada uno; una sola diferencia detiene todo, quita la copia y deja el original como estaba;
   - reescribe las rutas absolutas **solo en la copia**, y vuelve a comprobar que lo único distinto sea lo reescrito, con el contenido exacto esperado;
   - hace un **barrido final** de todo lo que aún apunta a la ruta antigua, también en los archivos que Git ignora: rutas absolutas y enlaces relativos que la mudanza rompe, como el de un proyecto que enlaza a otro. Lo que se puede arreglar con certeza ya se arregló; lo que no, queda en `restos.json` del registro. Si queda algo que bloquea, la mudanza termina **INCOMPLETA** (la copia está hecha y verificada, pero «Borrar el original» sigue desactivado hasta que lo resuelvas);
   - recién entonces deja al día el registro de ubicaciones y la ruta del kit de `.kit-universal`, copia el historial y la memoria de Claude Code (que se guardan por ruta) y reinstala los comandos.
6. Todo queda en una carpeta de **registro** de esa mudanza, en `%LOCALAPPDATA%\KitUniversal\mudanzas\`: el informe con la hora de cada paso, la lista de cada archivo con su SHA-256, cada archivo reescrito y el resultado. Sirve para evaluar la mudanza después.
7. Evalúa la copia: abre los proyectos en su ubicación nueva y comprueba que todo está. El original sigue donde estaba. Cuando estés conforme, pulsa **Borrar el original…**: antes vuelve a comprobar que el original no cambió desde la copia y que todo está en la ubicación nueva; si algo no coincide, no borra nada, y si coincide, el borrado es definitivo.

Si después de una mudanza te enteras de que algún archivo sigue apuntando a la carpeta antigua, pulsa **Revisar rutas de la última mudanza**: es solo lectura, recorre los proyectos de la carpeta nueva y dice qué archivos y qué líneas apuntan todavía a la ruta antigua (también sirve con una mudanza que quedó incompleta). Si hay restos que se pueden arreglar, **Reparar rutas…** los reescribe con un respaldo de cada archivo; los proyectos con cambios sin guardar en Git no se tocan, y como tras una mudanza lo están los que ella reescribió, para repararlos marca antes la casilla «Acepto mover aunque haya proyectos con cambios sin guardar». Lo que no se puede reescribir (un documento comprimido, por ejemplo) el resultado lo lista para corregirlo a mano.

Si el kit estaba dentro de lo que se copió, cierra el instalador y ábrelo desde la nueva ubicación. Los historiales de Claude Code de la ubicación antigua se dejan: puedes borrarlos tú cuando quieras.

Lo que esta pestaña no copia ni compara: los permisos de acceso, los flujos de datos alternativos, la fecha de creación y los propietarios. Lo que reescribe además, con respaldo en el registro: la ruta del kit de `~/.claude/CLAUDE.md` y las claves de proyecto de `~/.claude.json` (permisos de confianza por carpeta); si Claude Code cambia ese último archivo mientras tanto, no lo escribe y te avisa. Lo que no toca y te avisa si hace falta: los accesos directos del escritorio, que se regeneran con «Actualizar accesos.cmd» (las rutas escritas en ese archivo y en «Horas por proyecto.cmd» sí las reescribe la mudanza, con respaldo de cada original en el registro y quitando de «Actualizar accesos.cmd» las carpetas repetidas y la exclusión de la carpeta que ya no existe); y las ventanas recientes de VS Code, que se vuelven a abrir.

## Qué no hace

- No toca tus proyectos.
- No configura cuentas, claves ni los permisos de cada aplicación.
- No instala OpenCode. Dice cómo, porque su fabricante no ofrece una instalación que el instalador pueda comprobar.
- No desinstala Git, Python ni las herramientas del servicio remoto. En Mantenimiento, «Instalado por este instalador» muestra qué puso, para que sepas qué retirar a mano.
- No mueve proyectos a otro equipo.

## Probarlo en un equipo limpio

Para verlo en un equipo sin nada, sin tocar el tuyo, sirve Windows Sandbox. Es un sistema limpio y desechable que corre en una ventana y se borra entero al cerrarla. Viene con Windows 10 y 11 en las ediciones Pro, Enterprise y Education, no en Home.

1. En el buscador de Windows, abre «Activar o desactivar las características de Windows», marca **Windows Sandbox**, acepta y reinicia si lo pide. Necesita la virtualización activada en el equipo.
2. Abre Windows Sandbox desde el menú Inicio.
3. Copia la carpeta del kit dentro de su ventana y abre `Instalador del kit.cmd` desde ahí.

Según Microsoft, desde Windows 11 24H2 el Sandbox no trae las aplicaciones de la tienda, así que probablemente tampoco traiga `winget`. Si dice que falta, la prueba sirve igual. Muestra un equipo donde primero hay que conseguir `winget`, que viene con «Instalador de aplicación» de Microsoft Store, o poner Git y Python a mano.

## Dónde deja sus archivos

En `%LOCALAPPDATA%\KitUniversal\`, fuera del kit. Ahí quedan el registro de cada ejecución, la lista de lo instalado y los diagnósticos. Para llegar: Mantenimiento, Abrir la carpeta de registros.
