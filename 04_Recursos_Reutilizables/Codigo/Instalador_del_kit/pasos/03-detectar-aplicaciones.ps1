<#
.SINOPSIS
  Paso 03. Detecta Claude Code, ChatGPT Codex y OpenCode, sin cambiar nada.

.NOTAS
  -RutaResultado: archivo JSON donde dejar lo detectado, para que la ventana lo muestre y la
  persona marque o desmarque a mano antes del paso 04. Termina con 0 aunque no detecte ninguna.
#>
[CmdletBinding()]
param([string]$RutaResultado = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")

$deteccion = Detectar-Aplicaciones
foreach ($aplicacion in $deteccion.aplicaciones) {
    if ($aplicacion.detectada) { Write-Host ("SÍ     {0}: {1}" -f $aplicacion.nombre, $aplicacion.evidencia) }
    elseif ($aplicacion.evidencia) { Write-Host ("NO     {0}: {1}" -f $aplicacion.nombre, $aplicacion.evidencia) }
    else { Write-Host ("NO     {0}" -f $aplicacion.nombre) }
}
foreach ($otra in $deteccion.informativas) {
    Write-Host ("INFO   {0}: {1}" -f $otra.nombre, $(if ($otra.detectada) { "instalado en $($otra.evidencia); lo usan los accesos de los proyectos" } else { "no instalado; hace falta para los accesos de los proyectos en el escritorio" }))
}
$detectadas = @($deteccion.aplicaciones | Where-Object { $_.detectada })
if ($detectadas.Count -eq 0) { Write-Host "AVISO: no se detectó ninguna aplicación. Se pueden marcar a mano." }

if ($RutaResultado) {
    $carpeta = Split-Path -Parent $RutaResultado
    if ($carpeta -and -not (Test-Path -LiteralPath $carpeta)) { New-Item -ItemType Directory -Path $carpeta -Force | Out-Null }
    $resultado = [ordered]@{ fecha = (Get-Date).ToString("o"); aplicaciones = @($deteccion.aplicaciones); informativas = @($deteccion.informativas) }
    $resultado | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $RutaResultado -Encoding UTF8
    Write-Host "Resultado en $RutaResultado"
}
exit 0
