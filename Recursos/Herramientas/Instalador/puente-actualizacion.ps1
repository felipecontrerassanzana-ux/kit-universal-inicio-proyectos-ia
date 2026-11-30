# Puente independiente copiado fuera del árbol antes de actualizar. PS 5.1 y 7.
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$KitRaiz,
    [Parameter(Mandatory = $true)][ValidateSet("13-actualizar-kit.ps1", "04-instalar-comandos.ps1", "05-verificacion-final.ps1")][string]$NombrePaso,
    [string]$Aplicaciones = "", [string]$Destino = "", [string]$CarpetaDatos = "",
    [switch]$Confirmado
)
$ErrorActionPreference = "Stop"
$candidatos = @("Recursos\Herramientas\Instalador\pasos", "04_Recursos_Reutilizables\Codigo\Instalador_del_kit\pasos")
$objetivo = $null
foreach ($carpeta in $candidatos) {
    $ruta = Join-Path $KitRaiz "$carpeta\$NombrePaso"
    if (Test-Path -LiteralPath $ruta -PathType Leaf) { $objetivo = $ruta; break }
}
if (-not $objetivo) { Write-Host "ACTUALIZACION INCOMPLETA: falta $NombrePaso. Cierre y vuelva a abrir Instalador del kit.cmd; revise el estado antes de reintentar."; exit 1 }
$parametros = @{ KitRaiz = $KitRaiz }
if ($NombrePaso -eq "13-actualizar-kit.ps1") {
    if ($Confirmado) { $parametros.Confirmado = $true }
} else {
    if ($Aplicaciones) { $parametros.Aplicaciones = $Aplicaciones }
    if ($Destino) { $parametros.Destino = $Destino }
    if ($NombrePaso -eq "04-instalar-comandos.ps1" -and $CarpetaDatos) { $parametros.CarpetaDatos = $CarpetaDatos }
}
# El proceso conserva su directorio externo estable incluso si el hijo cambia de ubicación.
& $objetivo @parametros
exit $LASTEXITCODE
