# Instalador del kit para Windows — en construcción

Herramienta en construcción, por etapas, según el [diseño](../../../Mantenimiento/BORRADOR_INSTALADOR_KIT.md). Todavía no tiene ventana ni lanzador: lo que hay son los pasos, que el motor del [núcleo recuperable](../Nucleo_Recuperable_Windows/README.md) ejecutará en orden. Cada paso se puede correr solo desde Windows PowerShell 5.1 o PowerShell 7.

## Contenido

| Carpeta | Qué tiene |
|---|---|
| `modulos/comun.ps1` | Funciones compartidas: raíz y versión del kit, carpetas de comandos por aplicación, búsqueda de comandos, instalación con `winget` solo con confirmación |
| `modulos/deteccion.ps1` | Detección de Python y de las aplicaciones, solo de lectura. Nunca ejecuta los accesos de `WindowsApps` |
| `pasos/` | Un script por paso. Terminan con código 0 si el paso quedó hecho u omitido, y con 1 si falló |
| `pruebas/probar-pasos.ps1` | Prueba los pasos, el módulo y el paso dentro del motor del núcleo; no instala nada con `winget` y escribe solo en una carpeta temporal |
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

Faltan la ventana, el mantenimiento y los documentos.

## Verificar

Desde `pruebas/`, con cada intérprete:

```
powershell.exe -NoProfile -ExecutionPolicy Bypass -File probar-pasos.ps1
pwsh -NoProfile -File probar-pasos.ps1
```

El analizador estático, con la configuración de esta carpeta:

```
Invoke-ScriptAnalyzer -Path . -Recurse -Settings .\PSScriptAnalyzerSettings.psd1
```

Los scripts llevan BOM UTF-8; sin él, Windows PowerShell 5.1 lee mal las tildes.
