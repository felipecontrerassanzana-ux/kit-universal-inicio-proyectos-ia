<#
.SINOPSIS
  Paso 03. Detecta Claude Code, ChatGPT Codex y OpenCode, sin cambiar nada.

.NOTAS
  -RutaResultado: archivo JSON donde dejar lo detectado, para que la ventana lo muestre y la
  persona marque o desmarque a mano antes del paso 04. Termina con 0 aunque no detecte ninguna.
#>
[CmdletBinding()]
param([string]$RutaResultado = "", [string]$KitRaiz = "", [string]$DestinoComandos = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$deteccion = Detectar-Aplicaciones
# El estado de sus comandos: así la ventana propone instalarlos solo donde faltan o están atrasados.
# -DestinoComandos se usa en pruebas: una carpeta temporal en vez de la de cada aplicación.
foreach ($aplicacion in $deteccion.aplicaciones) {
    $comandos = Resumir-EstadoComandos -Raiz $KitRaiz -Aplicacion $aplicacion.id -Destino $DestinoComandos
    $aplicacion | Add-Member -NotePropertyName comandos -NotePropertyValue $comandos -Force
}
foreach ($aplicacion in $deteccion.aplicaciones) {
    if ($aplicacion.detectada) { Write-Host ("SÍ     {0}: {1}" -f $aplicacion.nombre, $aplicacion.evidencia) }
    elseif ($aplicacion.evidencia) { Write-Host ("NO     {0}: {1}" -f $aplicacion.nombre, $aplicacion.evidencia) }
    else { Write-Host ("NO     {0}" -f $aplicacion.nombre) }
    Write-Host ("       comandos del kit: {0}, {1}" -f $aplicacion.comandos.estado, $aplicacion.comandos.detalle)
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
    $resultado | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $RutaResultado -Encoding UTF8
    Write-Host "Resultado en $RutaResultado"
}
exit 0
