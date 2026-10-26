# Catálogo de las aplicaciones de IA y del editor, con el método de instalación que documenta cada fabricante,
# e instalación de las que lo tienen por winget. Se carga después de comun.ps1, deteccion.ps1 y mantenimiento.ps1.
# Compatible con Windows PowerShell 5.1 y PowerShell 7.

# Solo se instala con un identificador que el fabricante documenta (DK-026). Comprobado el 2026-10-24:
# - Claude Code: «winget install Anthropic.ClaudeCode», en https://code.claude.com/docs/en/setup.
# - ChatGPT para escritorio, que trae Codex: «winget install --id 9PLM9XGG6VKS -s msstore», en
#   https://learn.chatgpt.com/docs/windows/windows-app. En la tienda, buscar «Codex» por nombre da primero
#   una aplicación de un tercero: nunca se instala por nombre.
# - OpenCode documenta choco, scoop, npm, mise y el binario, no winget: se instala a mano.
# - VS Code: su página de instalación en Windows no menciona winget, pero la documentación de winget de Microsoft lo
#   instala con «winget install Microsoft.VisualStudioCode» (learn.microsoft.com/windows/package-manager/winget/install)
#   y el paquete del repositorio de winget instala el «User setup», que no pide administrador (observado con winget show).
function Obtener-CatalogoAplicaciones {
    return @(
        [PSCustomObject]@{
            id = "claude-code"; nombre = "Claude Code"; tipo = "aplicacion"
            winget = "Anthropic.ClaudeCode"; fuente = "winget"
            manual = "En PowerShell: irm https://claude.ai/install.ps1 | iex (se actualiza solo), o winget install Anthropic.ClaudeCode."
            documentacion = "https://code.claude.com/docs/en/setup"
            nota = "Necesita un plan Pro, Max, Team o Enterprise, o una cuenta de Console; la sesión se inicia al abrir claude. Instalado con winget no se actualiza solo: winget upgrade Anthropic.ClaudeCode."
        },
        [PSCustomObject]@{
            id = "codex"; nombre = "ChatGPT para escritorio, con Codex"; tipo = "aplicacion"
            winget = "9PLM9XGG6VKS"; fuente = "msstore"
            manual = "Desde Microsoft Store, la aplicación ChatGPT de OpenAI, o winget install --id 9PLM9XGG6VKS -s msstore."
            documentacion = "https://learn.chatgpt.com/docs/windows/windows-app"
            nota = "Se inicia sesión con la cuenta de ChatGPT, dentro de la aplicación."
        },
        [PSCustomObject]@{
            id = "opencode"; nombre = "OpenCode"; tipo = "aplicacion"
            winget = ""; fuente = ""
            manual = "La aplicación de escritorio (beta) desde https://opencode.ai/download, o en la terminal: choco install opencode, scoop install opencode, o npm install -g opencode-ai (necesita Node.js)."
            documentacion = "https://opencode.ai/docs/"
            nota = "Su documentación no ofrece winget, así que el instalador no lo instala. Necesita conectar un proveedor de modelos con /connect."
        },
        [PSCustomObject]@{
            id = "vscode"; nombre = "VS Code"; tipo = "editor"
            winget = "Microsoft.VisualStudioCode"; fuente = "winget"
            manual = "Descargue el instalador de usuario («User setup») desde https://code.visualstudio.com/download, o winget install Microsoft.VisualStudioCode; no pide administrador."
            documentacion = "https://code.visualstudio.com/docs/setup/windows"
            nota = "Lo usan los accesos de los proyectos en el escritorio. Instalado con winget no se actualiza solo: winget upgrade Microsoft.VisualStudioCode."
        }
    )
}

function Obtener-EntradaCatalogo {
    param([Parameter(Mandatory = $true)][string]$Id)
    return (Obtener-CatalogoAplicaciones | Where-Object { $_.id -eq $Id } | Select-Object -First 1)
}

function Probar-AplicacionPresente {
    # Lo que ve la detección del paso 03, para las aplicaciones y para el editor.
    param([Parameter(Mandatory = $true)][string]$Id)
    $deteccion = Detectar-Aplicaciones
    $entrada = @($deteccion.aplicaciones) + @($deteccion.informativas) | Where-Object { $_.id -eq $Id } | Select-Object -First 1
    return [bool]($entrada -and $entrada.detectada)
}

function Instalar-Aplicacion {
    <#
      Instala una aplicación o el editor del catálogo con winget, solo si falta y solo con -Confirmado. Comprueba después,
      con la misma detección del paso 03, que quedó instalada, y lo registra. Devuelve el código del paso.
    #>
    param(
        [Parameter(Mandatory = $true)][string]$Id,
        [switch]$Confirmado,
        [switch]$Simular,
        [string]$CarpetaDatos = ""
    )
    $entrada = Obtener-EntradaCatalogo -Id $Id
    if (-not $entrada) { Write-Host "ERROR: aplicación '$Id' no reconocida."; return 1 }
    if (Probar-AplicacionPresente -Id $Id) { Write-Host "OMITIDO: $($entrada.nombre) ya está instalada."; return 0 }
    if (-not $entrada.winget) {
        Write-Host "A MANO: $($entrada.nombre) no se instala desde aquí. $($entrada.manual) Más en $($entrada.documentacion)"
        return 1
    }
    $orden = "winget install -e --id $($entrada.winget)" + $(if ($entrada.fuente -eq "msstore") { " -s msstore" } else { "" })
    if ($Simular) { Write-Host "SIMULADO: instalaría $($entrada.nombre) con: $orden"; return 0 }
    if (-not $Confirmado) { Write-Host "FALTA CONFIRMACIÓN: $($entrada.nombre) no se instala sin que la persona lo acepte."; return 1 }
    if (-not (Buscar-Comando "winget")) { Write-Host "ERROR: falta winget, necesario para instalar $($entrada.nombre)."; return 1 }

    Write-Host "Instalando $($entrada.nombre) con: $orden"
    $argumentos = @("install", "-e", "--id", $entrada.winget, "--accept-package-agreements", "--accept-source-agreements")
    if ($entrada.fuente -eq "msstore") { $argumentos += @("-s", "msstore") }
    Usar-StderrTolerante { & winget @argumentos 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }
    $codigoWinget = $LASTEXITCODE
    Actualizar-RutaDeSesion
    if (-not (Probar-AplicacionPresente -Id $Id)) {
        Write-Host "ERROR: winget terminó con código $codigoWinget y $($entrada.nombre) no aparece instalada. Puede instalarla a mano: $($entrada.manual)"
        return 1
    }
    Write-Host "Correcto: $($entrada.nombre) instalada. $($entrada.nota)"
    try { Registrar-Instalacion -Que $entrada.nombre -Via $orden -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
    return 0
}
