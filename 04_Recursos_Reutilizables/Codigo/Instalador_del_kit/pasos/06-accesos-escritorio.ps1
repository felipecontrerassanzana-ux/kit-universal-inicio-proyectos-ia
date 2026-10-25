<#
.SINOPSIS
  Paso 06. Recrea la carpeta de accesos de los proyectos en el escritorio: un acceso de VS Code por proyecto,
  con Adaptadores/Claude_Code/accesos_directos.ps1, y los dos archivos de ayuda, «Actualizar accesos.cmd» y
  «Horas por proyecto.cmd», si todavía no están. Escribe en el escritorio: no lo hace sin -Confirmado ni -Simular.

.NOTAS
  -Raices: carpetas que contienen los proyectos, separadas por «;». -Excluir: nombres de carpeta a omitir,
  separados por «,», con comodines. -Destino: la carpeta de accesos; por omisión, «Proyectos IA» en el escritorio.
  Si los archivos de ayuda ya existen, no se tocan: pueden tener las carpetas propias de la persona.
#>
[CmdletBinding()]
param(
    [string]$Raices = "",
    [string]$Excluir = "",
    [string]$Destino = "",
    [string]$KitRaiz = "",
    [string]$CarpetaDatos = "",
    [switch]$Confirmado,
    [switch]$Simular
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
. (Join-Path $PSScriptRoot "..\modulos\aplicaciones.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }
if (-not $Destino) { $Destino = Join-Path ([Environment]::GetFolderPath("Desktop")) "Proyectos IA" }

$listaRaices = @($Raices -split ";" | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$listaExcluir = @($Excluir -split "," | ForEach-Object { $_.Trim() } | Where-Object { $_ })
if ($listaRaices.Count -eq 0) { Write-Host "OMITIDO: no se indicó ninguna carpeta de proyectos."; exit 0 }
$editor = Buscar-Editor
if (-not $editor) {
    $vscode = Obtener-EntradaCatalogo -Id "vscode"
    Write-Host "ERROR: los accesos abren los proyectos en VS Code, y no está instalado. $($vscode.manual)"
    exit 1
}
if (-not $Confirmado -and -not $Simular) { Write-Host "FALTA CONFIRMACIÓN: los accesos se escriben en el escritorio y no se crean sin que la persona lo acepte."; exit 1 }

$script = Join-Path $KitRaiz "04_Recursos_Reutilizables\Adaptadores\Claude_Code\accesos_directos.ps1"
if (-not (Test-Path -LiteralPath $script -PathType Leaf)) { Write-Host "ERROR: falta $script."; exit 1 }
$parametros = @{ Raices = $listaRaices; Destino = $Destino; Editor = $editor }
if ($listaExcluir.Count -gt 0) { $parametros.Excluir = $listaExcluir }
if ($Simular) { $parametros.Simular = $true }
Usar-StderrTolerante { & $script @parametros *>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }

# Archivos de ayuda: los mismos comandos con las carpetas elegidas, para volver a usarlos sin el instalador.
# chcp 65001 permite rutas con tildes; el archivo va en UTF-8 sin BOM, que cmd lee bien con esa página.
$comillas = { param($texto) "'" + $texto.Replace("'", "''") + "'" }
$argRaices = ($listaRaices | ForEach-Object { & $comillas $_ }) -join ","
$argExcluir = if ($listaExcluir.Count -gt 0) { " -Excluir " + (($listaExcluir | ForEach-Object { & $comillas $_ }) -join ",") } else { "" }
$ayudas = [ordered]@{
    "Actualizar accesos.cmd" = @(
        "@echo off",
        "chcp 65001 >nul",
        "rem Regenera los accesos directos de proyectos. Ejecutar despues de crear, renombrar o quitar la carpeta de un proyecto.",
        "rem Creado por el instalador del kit.",
        "`"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`" -NoProfile -ExecutionPolicy Bypass -Command `"& $(& $comillas $script) -Raices $argRaices -Destino '%~dp0.'$argExcluir`"",
        "pause")
    "Horas por proyecto.cmd" = @(
        "@echo off",
        "chcp 65001 >nul",
        "rem Horas de trabajo con Claude Code por proyecto, ultimos 30 dias. Otras opciones: --dias, --desde, --hasta, --por semana.",
        "rem Creado por el instalador del kit.",
        "python `"$(Join-Path $KitRaiz '04_Recursos_Reutilizables\Adaptadores\Claude_Code\tiempo_por_proyecto.py')`" --excluir scratchpad --dias 30 %*",
        "pause")
}
foreach ($nombre in $ayudas.Keys) {
    $ruta = Join-Path $Destino $nombre
    if (Test-Path -LiteralPath $ruta) { Write-Host "Se conserva: $nombre ya existe."; continue }
    if ($Simular) { Write-Host "SIMULADO: crearía $ruta"; continue }
    [IO.File]::WriteAllText($ruta, (($ayudas[$nombre] -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
    Write-Host "Creado: $ruta"
}
if (-not $Simular) {
    try { Registrar-Instalacion -Que "Accesos de los proyectos" -Via "accesos_directos.ps1" -Detalle $Destino -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
}
exit 0
