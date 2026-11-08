# Borrador: instalador y mantenimiento del kit para Windows

> **Estado: aplicado** · origen: RK-34 (DK-023 a DK-026) · lo confirmado pasó al instalador (MK-072 a MK-083) y a su README; la etapa 6, la prueba real, sigue en RK-34. Se lee como historia: el diseño vigente es el código y su README.

Diseño para revisar antes de construir. Lo pidió el responsable el 2026-10-20, al ver que el kit necesita Python y comandos distintos según la aplicación de IA, y que conviene una forma de mantenerlo en el equipo. Es una herramienta: no cambia la versión del kit. Forma parte de RK-32.

## 1. Qué resuelve

Hoy, poner el kit a funcionar en un equipo exige varios pasos a mano: comprobar Git y Python, instalarlos si faltan, saber qué aplicaciones de IA hay e instalar los comandos en cada una con `python instalar.py --aplicacion ...`. Además, hay que repetir la instalación cuando se mueve el kit, se agrega una aplicación o sale una versión nueva. El instalador reúne todo eso en una ventana, con una pestaña de mantenimiento.

Solo Windows. En otro sistema sigue sirviendo `python instalar.py`.

## 2. Qué se reutiliza

- **Del kit:** el [núcleo recuperable de Windows](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md). El motor de instalación ejecuta un plan de pasos fuera de la ventana, publica eventos y permite detenerse después del paso en curso. Los módulos llevan el estado, clasifican el diagnóstico, protegen los secretos y recuperan la interfaz. Se usan desde su carpeta, sin copiarlos, para no tocar sus huellas registradas.
- **Del proyecto ia-local-piloto del responsable,** solo como patrón, leído en solo lectura el 2026-10-20:
  - el lanzador `.bat` que comprueba requisitos antes de pedir permisos;
  - la ventana WPF con pestañas y tema oscuro;
  - el motor en un proceso aparte, para que la ventana no se congele;
  - la pestaña de guías, que muestra Markdown en modo lectura;
  - el diagnóstico exportable, en su versión completa;
  - el verificador de sintaxis con un hook de Git.

  Sus módulos actuales coinciden línea por línea con los del núcleo del kit, salvo el motor, que el kit adaptó, y el exportador de diagnóstico, que en el kit está recortado. Nada propio de ese proyecto pasa al contenido del kit, ni su nombre ni sus pasos.
- **Lo que no se toma:**
  - pedir administrador para todo;
  - guardar el estado en una carpeta del equipo;
  - un archivo único de dos mil líneas.

## 3. Dónde queda cada cosa

| Qué | Dónde |
|---|---|
| Lanzador, con doble clic | `Instalador del kit.cmd`, en la raíz del kit. Nombre natural, porque lo abre una persona |
| Orquestador y ventana | `04_Recursos_Reutilizables/Codigo/Instalador_del_kit/instalador.ps1` |
| Pasos | `.../Instalador_del_kit/pasos/`, uno por archivo |
| Módulos propios | `.../Instalador_del_kit/modulos/` |
| Pruebas | `.../Instalador_del_kit/pruebas/` |
| Comandos del kit, ahora comunes a las tres aplicaciones | Se mueven de `Adaptadores/Claude_Code/` a `Adaptadores/Comandos_del_kit/`: `skills/`, `instalar.py` y sus pruebas |
| Lo que sigue siendo solo de Claude Code | Queda en `Adaptadores/Claude_Code/`: `MODELOS.md`, `pausa.settings.json`, el cálculo de horas y los accesos directos |
| Estado y registros del instalador | `%LOCALAPPDATA%\KitUniversal\`, fuera del kit: el kit se lee desde los proyectos y no debe llenarse de registros |

Mover los comandos cambia rutas que citan los propios comandos, el manual, los README y los perfiles. Se hace en la misma tanda, con la comprobación de enlaces y la prueba del instalador que verifica que las rutas instaladas existen.

## 4. Arranque

1. `Instalador del kit.cmd` abre Windows PowerShell 5.1, que trae todo Windows, sin pedir administrador.
2. Una verificación previa comprueba que el kit está completo y que PowerShell puede cargar la ventana. Si algo falla, lo dice en la consola y se detiene.
3. Se abre la ventana, sin la consola de fondo.
4. Se pide administrador solo para el paso que lo necesite, con el aviso normal de Windows. Se asume que la cuenta del usuario puede obtenerlo, como ocurre en los equipos donde se usará.

## 5. Pasos

Cada paso tiene tres partes: diagnosticar, actuar y verificar. Si lo que hace ya está hecho, se marca como omitido y no se repite.

| Paso | Qué hace | Administrador |
|---|---|---|
| 00 Verificar el equipo | Versión de Windows, `winget`, Git, Python, Chrome o Edge, ruta del kit y permiso de escritura en la carpeta del usuario. Para Python no basta que exista el comando: se comprueba la versión que responde, porque Windows trae un acceso que solo abre la tienda | No |
| 01 Git | Si falta, lo instala con `winget install -e --id Git.Git`, previa confirmación. Siempre: los controles de versiones del kit dependen de él. Después instala el hook de Git en la copia del mantenimiento, si es esa | Sí, se pide al llegar al paso |
| 01b Servicio remoto | Pregunta si el usuario respalda sus proyectos en un servicio remoto: GitHub, GitLab o ninguno. Ofrece GitHub CLI (`gh`, `winget install -e --id GitHub.cli`) o GitLab CLI (`glab`, `winget install -e --id GLab.GLab`) según la respuesta. El inicio de sesión lo hace la persona en el navegador | Según el paquete |
| 02 Python | Si no hay un Python 3.9 o posterior que responda, lo instala con el gestor oficial, previa confirmación: `winget install -e --id Python.PythonInstallManager`, si falta el gestor, y `pymanager install default --yes`. Corregido el 2026-10-24 por DK-025; antes decía `Python.Python.3.13 --scope user`, el instalador tradicional, obsoleto desde 3.14. Los intérpretes se buscan en el registro (PEP 514), en el PATH y en `pymanager list`, y nunca se ejecutan los accesos de `WindowsApps`: con el gestor instalado y sin ningún Python, ejecutar uno instala Python automáticamente | No |
| 03 Detectar aplicaciones | Claude Code, por su comando `claude` o su ruta nativa `~/.local/bin/claude.exe`. ChatGPT Codex, por su paquete de la tienda `OpenAI.Codex` o por su CLI `codex`, que leen la misma carpeta de comandos. OpenCode, por su comando `opencode` o, desde el 2026-10-24 (MK-079), por la entrada de desinstalación de su aplicación de escritorio con el ejecutable presente, porque esa aplicación no deja el comando. ChatGPT y Claude de escritorio se informan aparte, porque no reciben comandos. Deja el resultado en un JSON para que la ventana lo muestre y se marque o desmarque a mano. Precisado el 2026-10-24: `OpenAI.ChatGPT-Desktop` y `OpenAI.Codex` son nombres de paquetes de la tienda, no identificadores de `winget`; en `winget`, `OpenAI.Codex` es el CLI | No |
| 04 Instalar los comandos | Llama a `instalar.py` con `--aplicacion` por cada aplicación marcada. No duplica su lógica | No |
| 05 Verificación final | Comprueba que cada comando instalado lleva la marca del kit y su versión, y que las rutas que cita existen | No |

Los pasos 01 y 02 nunca instalan sin confirmación. Antes de aceptar los términos de `winget` en nombre del usuario, la ventana los muestra y pide aceptarlos.

## 6. Pestañas

| Pestaña | Qué muestra |
|---|---|
| Inicio | Resumen del equipo, aplicaciones detectadas, qué falta y un botón para instalar. Desde el 2026-10-25 (MK-081), «Qué necesitas» en cuatro niveles con el porqué de cada uno, casillas por cosa, el estado de los comandos de cada aplicación y lo que impide instalar, con su razón |
| Progreso | Cada paso con su estado y el tiempo transcurrido |
| Consola | La salida de los pasos, con los secretos ocultos |
| Resumen | Qué se hizo, qué se omitió y qué quedó pendiente, con opción de guardarlo |
| Guías | El manual, las guías por aplicación y el README de los comandos, en modo lectura. Ampliada el 2026-10-24 a pedido del responsable: ocho documentos con formato, búsqueda en todos, enlaces entre ellos y botón para abrirlos en VS Code |
| Mantenimiento | Las acciones de la sección siguiente |

## 7. Mantenimiento

- **Ver versiones:** la del kit, que se lee del README, y la de los comandos instalados en cada aplicación. Para eso, `instalar.py` escribirá la versión del kit dentro de cada comando instalado.
- **Reinstalar los comandos,** por ejemplo después de mover el kit o al salir una versión nueva.
- **Retirar comandos obsoletos:** los que llevan la marca del kit pero ya no existen en él. Es RK-17; se agrega a `instalar.py` como opción, con sus pruebas.
- **Desinstalar los comandos** de una aplicación.
- **Actualizar el kit,** solo si es una copia con Git: muestra qué cambiaría, y solo si la copia está limpia y en la rama principal.
- **Exportar un diagnóstico** para pedir ayuda, con los secretos ocultos.
- **Abrir las carpetas:** la del kit, la de los comandos instalados y la de los registros.
- **Comprobaciones de la sección 14:** rama del kit, comandos que apuntan a otra copia, Git, modelo predeterminado y registro de lo instalado. Añadido el 2026-10-24 por DK-026.

## 8. Seguridad y límites

- No escribe en ningún proyecto. Solo en la carpeta del usuario, en las carpetas de comandos de cada aplicación y, con confirmación, mediante `winget`.
- No lee ni pide credenciales. Las cuentas de cada aplicación se configuran en ella.
- No configura permisos de las aplicaciones ni variables de entorno. Esas recomendaciones quedan en las guías.

## 9. Calidad

- **Verificador de sintaxis:** parser de PowerShell, BOM UTF-8 y PSScriptAnalyzer, en Windows PowerShell 5.1 y en PowerShell 7.
- **Hook de Git** que impide hacer commit de un `.ps1` con errores. Se instala en la copia local del mantenimiento, que tiene Git.
- **Prueba de la ventana:** cargar el XAML y la ventana, y comprobar que existen todos sus controles.
- **Plan completo en simulación** con el motor, sin instalar nada.
- **Pruebas de `instalar.py`:** la versión escrita en cada comando y el retiro de obsoletos.
- **Prueba real del responsable en su equipo,** porque una ventana no se verifica entera desde una sesión de IA.

## 10. Documentos que cambian

- **Manual, «Antes de empezar»:** en Windows, el instalador reemplaza los pasos 4 y la instalación de comandos; la forma a mano queda como alternativa.
- **README de los comandos y de Claude Code,** borrador de guías, perfiles de aplicación y README del kit: rutas nuevas y el instalador.
- **Registros:** registro de mejoras, changelog, roadmap, memoria e historia.

## 11. Construcción, por etapas

| Etapa | Nivel |
|---|---|
| 1. Mover los comandos a `Comandos_del_kit/`, escribir la versión en cada comando instalado y retirar obsoletos en `instalar.py`, con sus pruebas | Intermedio |
| 2. Los pasos 00 a 05, cada uno probado por separado | Intermedio, salvo la detección de aplicaciones y Python, en el más capaz |
| 3. Ventana, motor y pestañas | Más capaz |
| 4. Mantenimiento y diagnóstico, con las comprobaciones 2, 3, 5, 6 y 7 de la sección 14 | Intermedio |
| 4b. Aplicaciones de IA y accesos del escritorio, puntos 1 y 4 de la sección 14 | Más capaz |
| 5. Documentos y registros | Intermedio |
| 6. Revisión final y prueba real del responsable | Más capaz |

Estado al 2026-10-24: hechas la 1 (MK-072), la 2 (MK-073 y MK-074), la 3 (MK-075), la 4 y la 5 (MK-076) y la 4b (MK-077). Falta la 6.

## 12. Decisiones del responsable, 2026-10-20 (DK-023)

1. **Lanzador:** `Instalador del kit.cmd`.
2. **Git:** ~~se ofrece solo si el usuario tiene cuenta de GitHub~~. Corregido el mismo día en DK-024: Git siempre, porque es el control de versiones local y no necesita cuenta; la cuenta condiciona solo la herramienta del servicio remoto. Se asume cuenta de administrador en los equipos donde se usará.
3. **Tema oscuro.**
4. **Hook de Git:** siempre que haya Git, que con DK-024 es siempre. En la copia del mantenimiento se instala.

## 12b. Decisión del responsable, 2026-10-24 (DK-025)

Python se instala con el gestor oficial, Python Install Manager, y no con el instalador tradicional. Fuente: la [documentación de Python para Windows](https://docs.python.org/3/using/windows.html), consultada el 2026-10-24, que recomienda el gestor y declara el instalador tradicional obsoleto desde 3.14. Que `--yes` acepta las preguntas del gestor y que `install` no abre su asistente inicial se comprobó en su [código fuente](https://github.com/python/pymanager), el mismo día.

## 13. Otras herramientas, con su condición (DK-024)

| Herramienta | Para qué | Cuándo se ofrece |
|---|---|---|
| Git | Historial y respaldo de cada proyecto | Siempre |
| Python 3.9 o posterior | Comandos y herramientas del kit | Siempre, con el gestor oficial (DK-025) |
| GitHub CLI o GitLab CLI | Subir proyectos a un servicio remoto y revisar cambios | Según el servicio que use la persona. En `winget`: `GitHub.cli` y `GLab.GLab`, comprobados con `winget show` el 2026-10-20 |
| Node.js | Instalar OpenCode con `npm` | Solo si se elige OpenCode por npm. El 2026-10-24 se tachó por el paquete `SST.opencode` de `winget`, y se repuso el mismo día: OpenCode no documenta `winget`, así que ese paquete no cuenta como oficial. El instalador no instala OpenCode ni Node.js |
| PSScriptAnalyzer | Revisar scripts de PowerShell | En la copia del mantenimiento y en proyectos con scripts de PowerShell; en las dos versiones de PowerShell, que tienen carpetas de módulos distintas |
| VS Code | Editor donde corren las extensiones de Claude Code y Codex | Opcional |
| Edge | Generar PDF | Viene con Windows; solo se verifica |

No se agregan otras sin una necesidad observada en un proyecto.

## 14. Ampliación, 2026-10-24 (DK-026)

Lo propuso el responsable al ver que el instalador puede dejar el kit operativo en cualquier equipo, y se sumaron mejoras que salen de lo ya vivido.

| # | Qué | Dónde | Por qué |
|---|---|---|---|
| 1 | Una fila por aplicación con su estado, una casilla «usar con el kit» y, si no está, la opción de instalarla dentro de la misma aceptación | Inicio; paso nuevo 03b, entre la detección y los comandos | Propuesta del responsable |
| 2 | Aviso si el kit no está en la rama principal o tiene cambios sin confirmar | Paso 00 y mantenimiento | Una revisión en ia-local-piloto encontró el kit en una rama de trabajo |
| 3 | Comandos que apuntan a otra copia del kit: avisar y ofrecer reinstalarlos | Paso 05 y mantenimiento | Mover el kit o cambiar de equipo deja rutas viejas en los comandos |
| 4 | Recrear la carpeta `Proyectos IA` del escritorio con sus accesos, con `Adaptadores/Claude_Code/accesos_directos.ps1` | Paso nuevo, opcional | DK-002; en un equipo nuevo hoy se hace a mano |
| 5 | Git: comprobar `user.name` y `user.email` y poner `core.quotepath` en `false`, con aceptación | Paso 01 | Sin nombre ni correo no hay commit; DK-021 pide `core.quotepath` |
| 6 | Aviso si el modelo predeterminado de Claude Code quedó en el más capaz | Diagnóstico | Pasó el 2026-10-24 con `/model opus` |
| 7 | Registro de lo que instaló el instalador, para mostrarlo y desinstalar solo eso | `%LOCALAPPDATA%\KitUniversal\` y mantenimiento | El inventario seguro que necesitó ia-local-piloto para desinstalar |

Identificadores encontrados con `winget show` el 2026-10-24: `Anthropic.ClaudeCode`, `Anthropic.Claude`, `OpenAI.Codex` (Codex CLI) y `SST.opencode`. Corregido el mismo día, contra la documentación de cada fabricante: solo cuentan como oficiales `Anthropic.ClaudeCode`, que documenta Anthropic, y el producto `9PLM9XGG6VKS` de Microsoft Store, la aplicación ChatGPT para escritorio, que documenta OpenAI y que trae Codex. OpenCode documenta choco, scoop, npm, mise y el binario; VS Code, su instalador de usuario: los dos se instalan a mano, con lo que el instalador indica. La aplicación de escritorio de Codex y ChatGPT vienen de la tienda: al buscar «Codex» por nombre apareció primero una aplicación de un tercero, así que se instalan solo por un identificador de producto comprobado. Antes de construir la etapa 4b se revisa la documentación oficial de cada aplicación, que puede recomendar otro método que `winget`.

En el roadmap, sin construir: cambiar de aplicación desde el mantenimiento (RK-35), que espera la prueba en ChatGPT Codex y OpenCode (RK-32), y mover los proyectos a otro equipo (RK-36), con diseño propio.

## Observado en el equipo del responsable el 2026-10-20, en solo lectura

- Claude Code en `~/.local/bin/claude.exe`.
- ChatGPT y Codex como paquetes de la tienda.
- OpenCode no instalado, aunque existe su carpeta de configuración.
- Python 3.12 real, que también responde por el acceso de `WindowsApps`.
- Añadido el 2026-10-24: el gestor oficial de Python instalado (`PythonSoftwareFoundation.PythonManager`), cuyos alias son los `python.exe`, `py.exe` y `pymanager.exe` de `WindowsApps`; el lanzador tradicional `py.exe` en `AppData\Local\Programs\Python\Launcher`; en el registro, el 3.12 con su ejecutable y una entrada 3.13 sin ruta. Claude de escritorio y ChatGPT de escritorio, como paquetes de la tienda.
- Git en `Program Files`.
- `winget` disponible y PowerShell 7.6.
