# Instalador del kit para Windows — detalle técnico

Para usarlo, la [guía del instalador](<Guía del instalador.md>). Este documento es para quien lo mantiene. Se construyó por etapas según el [diseño](../../../Mantenimiento/Borradores/BORRADOR_INSTALADOR_KIT.md) y se observó su uso en dos equipos; la revisión final de la etapa 6 conserva comprobaciones pendientes. Tiene la ventana y los pasos, que el motor del [núcleo recuperable](../Nucleo_Recuperable_Windows/README.md) ejecuta en un proceso aparte. Se abre con doble clic en `Instalador del kit.cmd`, en la raíz del kit. Cada paso se puede correr solo desde Windows PowerShell 5.1 o PowerShell 7. Lo abre la persona: el instalador está hecho para que una sesión de IA no lo ejecute, porque nada se instala sin la casilla de aceptación de la ventana.

La pestaña Guías reúne el manual, qué es el kit, los comandos, los niveles de modelo, la guía de Claude Code, los perfiles de aplicación, los cambios del kit y este README. Los muestra con formato, busca en todos a la vez (sin importar las tildes), sigue los enlaces entre ellos y abre el documento en VS Code.

Para abrir la ventana sin el lanzador, desde esta carpeta:

```
powershell.exe -NoProfile -ExecutionPolicy Bypass -STA -File instalador.ps1
```

El lanzador acepta `/verificar`: comprueba que todo está en su lugar y que la ventana carga, sin abrirla.

Al abrir revisa el equipo y detecta las aplicaciones; muestra qué se instalaría y no instala nada sin la casilla de aceptación. Planes, eventos, registros y resúmenes quedan en `%LOCALAPPDATA%\KitUniversal\`, fuera del kit.

La pestaña Guías ofrece niveles comunes, ahorro de contexto y documentación y modelos de Claude Code y Codex, además de las guías generales del kit.

## Contenido

| Carpeta | Qué tiene |
|---|---|
| `Guía del instalador.md` | La guía de uso, para quien abre el instalador |
| `instalador.ps1` | La ventana: diagnóstico al abrir, elección de aplicaciones y servicio, aceptación, progreso, consola, resumen, guías y mantenimiento |
| `interfaz/visor.ps1` | Dibuja con formato los documentos de la pestaña Guías: títulos, listas, citas, código, tablas y enlaces |
| `interfaz/ventana.xaml` | Diseño de la ventana, con tema oscuro |
| `modulos/plan.ps1` | Planes para el motor y la lógica de Inicio: la propuesta según lo que hay, lo que se hará con lo marcado, lo que impide instalar y los argumentos del motor |
| `modulos/eventos.ps1` | Lectura de los eventos del motor mientras escribe y resumen del estado de cada paso |
| `modulos/mantenimiento.ps1` | Comprobaciones y acciones de mantenimiento: Git del kit, identidad y `core.quotepath`, modelo predeterminado de Claude Code, comandos instalados, registro de lo instalado y llamada a `instalar.py` |
| `modulos/documentos.ps1` | Documentos de consulta: cuáles se ofrecen, su Markdown convertido en bloques, la búsqueda en todos, sin tildes, y a dónde lleva cada enlace |
| `modulos/aplicaciones.ps1` | Catálogo de las aplicaciones de IA y del editor, con el método de instalación que documenta cada fabricante, e instalación de las que lo tienen por winget |
| `modulos/comun.ps1` | Funciones compartidas: raíz y versión del kit, carpetas de comandos por aplicación, búsqueda de comandos, instalación con `winget` solo con confirmación |
| `modulos/deteccion.ps1` | Detección de Python y de las aplicaciones, solo de lectura. Nunca ejecuta los accesos de `WindowsApps` |
| `pasos/` | Un script por paso. Terminan con código 0 si el paso quedó hecho u omitido, y con 1 si falló |
| `pruebas/probar-pasos.ps1` | Prueba los pasos, los módulos común y de detección, y un plan dentro del motor del núcleo; no instala nada y escribe solo en una carpeta temporal |
| `pruebas/probar-seleccion.ps1` | Prueba la lógica de Inicio con equipos simulados, uno vacío entre ellos: propuesta, lo que se hará, bloqueos y plan; y el estado de los comandos de cada aplicación y el PATH de cada paso |
| `pruebas/probar-guias.ps1` | Prueba la conversión de Markdown con una muestra y con todos los `.md` del kit, el dibujo de cada guía, la búsqueda y los enlaces |
| `pruebas/probar-aplicaciones.ps1` | Prueba el catálogo, la instalación de aplicaciones sin instalar nada, los accesos en una carpeta temporal (incluido que el «Actualizar accesos.cmd» generado funcione) y los planes que los incluyen |
| `pruebas/probar-mover.ps1` | Prueba las acciones del plan y el paso 15 con árboles de carpetas temporales, un repositorio Git propio y un usuario falso: comprobar sin cambiar nada, carpetas en uso por un programa (se avisan y no impiden copiar, pero sí borrar el original), proyectos con cambios sin guardar, elegir qué se lleva (la lista con peso y Git, y copiar solo lo elegido, también por el motor), copiar y verificar dejando el original intacto y con su registro, borrar el original (se niega si cambió) y la mudanza completa con el motor real, con rutas con espacios |
| `pruebas/probar-mantenimiento.ps1` | Prueba el mantenimiento con repositorios Git y carpetas temporales, una configuración global de Git propia y una carpeta de datos propia: no toca nada del usuario |
| `pruebas/probar-ventana.ps1` | Carga la ventana, prueba el lanzador, planes, eventos y resumen, y ejecuta con el motor un diagnóstico y una instalación sin confirmación, con los comandos en una carpeta temporal |
| `PSScriptAnalyzerSettings.psd1` | Reglas excluidas a propósito, con su razón |

## Qué dejan los logs

Cada ejecución crea una carpeta en `%LOCALAPPDATA%\KitUniversal\ejecuciones\<fecha>-<tipo>\` con `plan.json`, `eventos.jsonl`, `resumen.txt` y `logs\paso-<id>-<hora>.log`. Los logs son la evidencia para evaluar el desempeño y entender un fallo:

- `eventos.jsonl`, una línea por evento. `motor_iniciado` trae el entorno (versión de PowerShell, Windows, usuario, si es administrador, cultura, página de códigos) y los pasos del plan; `paso_completado` y `paso_fallido` traen `duracionMs` y `lineas`; `motor_finalizado` trae la duración total. Las líneas que un paso escribió por el flujo de error llevan `flujo: error`.
- El log de cada paso empieza con la hora de inicio, el entorno, el script y los parámetros; cada línea lleva su hora (`[HH:mm:ss.fff]`) y las de error, `[error]`; termina con el código de salida, la hora de fin, la duración y cuántas líneas dijo. Se escribe línea a línea: si un paso se cuelga o el proceso muere, queda lo que alcanzó a decir.
- Cada paso deja además su propio contexto: Git, la versión y la identidad que ve el kit y cómo estaba `core.quotepath` antes y después; los comandos, el Python usado, cuántos había antes y después en cada carpeta y si dos aplicaciones comparten carpeta; `winget`, su salida completa.
- Se aplica la protección de secretos del motor antes de escribir.

## Pasos hechos

| Paso | Qué hace |
|---|---|
| `00-verificar-equipo` | Diagnostica Windows, kit, permiso de escritura, `winget`, Git, Python y navegador, sin cambiar nada |
| `01-git` | Instala Git con `winget` si falta, y solo con `-Confirmado` |
| `01b-servicio-remoto` | Instala GitHub CLI o GitLab CLI según `-Servicio` (`ninguno`, `github` o `gitlab`) |
| `01c-acceso-github` | Comprueba que la cuenta de la persona ve el repositorio del kit en GitHub y, si no, abre el inicio de sesión del Git Credential Manager (`-SinSesion` solo comprueba). Es un requisito: toda instalación que haga algo lo incluye y, si falla, queda incompleta; la ventana lo pide también cuando el acceso falta y es lo único pendiente |
| `01d-carpeta-proyectos` | Guarda la carpeta donde la persona tiene sus proyectos: la crea si no existe y deja su ruta en `~/.kit-universal/carpeta_proyectos.txt`, junto a `ruta.txt` (UTF-8 sin BOM, una línea). Los comandos la leen con `sesion.py carpeta`. Es un requisito de la ventana; solo con `-Confirmado`, y omitido si ya estaba guardada |
| `02-python` | Si no hay un Python 3.9 o posterior que responda, lo instala con el gestor oficial; después, si ese Python no importa los módulos que el kit necesita (PyMuPDF y Pillow, lista única en `Codigo/modulos_python.json`), los instala con `pip`. Solo con `-Confirmado` |
| `03-detectar-aplicaciones` | Detecta Claude Code, ChatGPT Codex y OpenCode y el estado de los comandos del kit en cada una; con `-RutaResultado` deja lo detectado en un JSON |
| `03b-instalar-aplicaciones` | Instala, solo con `-Confirmado`, las aplicaciones marcadas que falten y tengan un método oficial: Claude Code (`Anthropic.ClaudeCode`) ChatGPT para escritorio, con Codex (Microsoft Store, `9PLM9XGG6VKS`) y el editor VS Code (`Microsoft.VisualStudioCode`, instalador de usuario). OpenCode se instala a mano: el paso dice cómo |
| `04-instalar-comandos` | Llama a `instalar.py` por cada aplicación de `-Aplicaciones` |
| `05-verificacion-final` | Comprueba la marca, la versión, la copia del kit a la que apunta y las rutas de cada comando instalado |
| `06-accesos-escritorio` | Recrea en el escritorio la carpeta «Proyectos IA» con un acceso de VS Code por proyecto, con `accesos_directos.ps1`, y deja «Actualizar accesos.cmd» y «Horas por proyecto.cmd» si faltan; no pisa los que ya existen |
| `10-versiones` | Muestra la versión de cada comando instalado y si está al día, atrasado, sin versión, obsoleto o apunta a otra copia del kit |
| `11-retirar-obsoletos` | Retira los comandos con la marca del kit que el kit ya no tiene; no borra sin `-Confirmado` |
| `12-desinstalar-comandos` | Retira los comandos que instaló este kit; no borra sin `-Confirmado` y deja las skills ajenas |
| `13-actualizar-kit` | Muestra qué traería actualizar el kit y, con `-Confirmado`, lo actualiza hasta la última versión publicada, la etiqueta `vX.Y.Z` más nueva de la rama principal, con una fusión de avance rápido (sin etiquetas, con `git pull --ff-only` hasta la punta); el botón «Actualizar el kit» reinstala los comandos en el paso siguiente. Solo en la rama principal y sin cambios sin confirmar |
| `15-mover-carpeta` | La mudanza de una carpeta que agrupa proyectos (también revisa y repara las rutas de una mudanza ya hecha, con `-RevisarRegistro`): copia, verifica archivo por archivo (SHA-256), reescribe las rutas solo en la copia y deja el original intacto, llamando a `mover_carpeta.py` desde una copia en la carpeta temporal. Con `-Solo A|B` lleva solo esos elementos del primer nivel. Sin `-Aplicar` solo comprueba (qué está en uso, que es un aviso al copiar, y si hay espacio) y termina con `LISTO_PARA_MOVER: SI` o `NO` para la ventana; con `-Aplicar` copia y termina con `REGISTRO: <carpeta>`. Con `-BorrarOriginal <registro>` comprueba que el original no cambió desde la copia (`BORRADO_VERIFICADO: SI` o `NO`) y, con `-Aplicar`, lo borra |
| `14-exportar-diagnostico` | Reúne el estado del equipo y del kit en un archivo de texto, con los secretos ocultos y sin nombre ni correo |

Falta completar la revisión final (etapa 6), incluido observar el visor en la ventana; los usos reales anteriores no acreditan cada control pendiente. No se instalan desde aquí OpenCode ni PSScriptAnalyzer.

## Verificar

Desde `pruebas/`, con cada intérprete:

```
powershell.exe -NoProfile -ExecutionPolicy Bypass -File probar-pasos.ps1
pwsh -NoProfile -File probar-pasos.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File probar-ventana.ps1
pwsh -NoProfile -File probar-ventana.ps1
```

Las suites de mantenimiento, de la mudanza de carpetas, de aplicaciones, de guías y de la lógica de Inicio se corren igual, con `probar-mantenimiento.ps1`, `probar-mover.ps1`, `probar-aplicaciones.ps1`, `probar-guias.ps1` y `probar-seleccion.ps1`. Para un equipo realmente limpio, la guía explica cómo usar Windows Sandbox.

Las pruebas se seleccionan y ejecutan localmente con `Mantenimiento/Herramientas/alcance_del_flujo.py`, según el riesgo del cambio. Los cambios de comportamiento de PowerShell se comprueban en Windows PowerShell 5.1 y PowerShell 7. Un cambio de texto no obliga a convertir todas las guías: se prueba el visor cuando el formato o su comportamiento lo requieran. GitHub Actions permanece desactivado; subir e integrar archivos no ejecuta pruebas remotas.

El analizador estático, con la configuración de esta carpeta:

```
Invoke-ScriptAnalyzer -Path . -Recurse -Settings .\PSScriptAnalyzerSettings.psd1
```

Los scripts llevan BOM UTF-8; sin él, Windows PowerShell 5.1 lee mal las tildes.
