# Instalador del kit para Windows — en construcción

Herramienta en construcción, por etapas, según el [diseño](../../../Mantenimiento/BORRADOR_INSTALADOR_KIT.md). Tiene la ventana y los pasos, que el motor del [núcleo recuperable](../Nucleo_Recuperable_Windows/README.md) ejecuta en un proceso aparte. Todavía no tiene el lanzador de doble clic ni las acciones de mantenimiento. Cada paso se puede correr solo desde Windows PowerShell 5.1 o PowerShell 7.

Para abrir la ventana, desde esta carpeta:

```
powershell.exe -NoProfile -ExecutionPolicy Bypass -File instalador.ps1
```

Al abrir revisa el equipo y detecta las aplicaciones; muestra qué se instalaría y no instala nada sin la casilla de aceptación. Planes, eventos, registros y resúmenes quedan en `%LOCALAPPDATA%\KitUniversal\`, fuera del kit.

## Contenido

| Carpeta | Qué tiene |
|---|---|
| `instalador.ps1` | La ventana: diagnóstico al abrir, elección de aplicaciones y servicio, aceptación, progreso, consola, resumen y guías |
| `interfaz/ventana.xaml` | Diseño de la ventana, con tema oscuro |
| `modulos/plan.ps1` | Planes de diagnóstico y de instalación para el motor, lo que falta instalar y los argumentos del motor |
| `modulos/eventos.ps1` | Lectura de los eventos del motor mientras escribe y resumen del estado de cada paso |
| `modulos/comun.ps1` | Funciones compartidas: raíz y versión del kit, carpetas de comandos por aplicación, búsqueda de comandos, instalación con `winget` solo con confirmación |
| `modulos/deteccion.ps1` | Detección de Python y de las aplicaciones, solo de lectura. Nunca ejecuta los accesos de `WindowsApps` |
| `pasos/` | Un script por paso. Terminan con código 0 si el paso quedó hecho u omitido, y con 1 si falló |
| `pruebas/probar-pasos.ps1` | Prueba los pasos, los módulos común y de detección, y un plan dentro del motor del núcleo; no instala nada y escribe solo en una carpeta temporal |
| `pruebas/probar-ventana.ps1` | Carga la ventana, prueba planes, eventos y resumen, y ejecuta con el motor un diagnóstico y una instalación sin confirmación, con los comandos en una carpeta temporal |
| `PSScriptAnalyzerSettings.psd1` | Reglas excluidas a propósito, con su razón |

## Pasos hechos

| Paso | Qué hace |
|---|---|
| `00-verificar-equipo` | Diagnostica Windows, kit, permiso de escritura, `winget`, Git, Python y navegador, sin cambiar nada |
| `01-git` | Instala Git con `winget` si falta, y solo con `-Confirmado` |
| `01b-servicio-remoto` | Instala GitHub CLI o GitLab CLI según `-Servicio` (`ninguno`, `github` o `gitlab`) |
| `02-python` | Si no hay un Python 3.9 o posterior que responda, lo instala con el gestor oficial, solo con `-Confirmado` |
| `03-detectar-aplicaciones` | Detecta Claude Code, ChatGPT Codex y OpenCode; con `-RutaResultado` deja lo detectado en un JSON |
| `04-instalar-comandos` | Llama a `instalar.py` por cada aplicación de `-Aplicaciones` |
| `05-verificacion-final` | Comprueba la marca, la versión y las rutas de cada comando instalado |

Faltan el lanzador, el mantenimiento y los documentos.

## Verificar

Desde `pruebas/`, con cada intérprete:

```
powershell.exe -NoProfile -ExecutionPolicy Bypass -File probar-pasos.ps1
pwsh -NoProfile -File probar-pasos.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File probar-ventana.ps1
pwsh -NoProfile -File probar-ventana.ps1
```

El analizador estático, con la configuración de esta carpeta:

```
Invoke-ScriptAnalyzer -Path . -Recurse -Settings .\PSScriptAnalyzerSettings.psd1
```

Los scripts llevan BOM UTF-8; sin él, Windows PowerShell 5.1 lee mal las tildes.
