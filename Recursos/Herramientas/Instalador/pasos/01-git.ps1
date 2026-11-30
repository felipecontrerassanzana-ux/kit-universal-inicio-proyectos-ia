<#
.SINOPSIS
  Paso 01. Instala Git con winget si falta. Nunca instala sin -Confirmado.
#>
[CmdletBinding()]
param([switch]$Confirmado, [switch]$Simular, [string]$CarpetaDatos = "", [string]$KitRaiz = "", [switch]$FijarQuotepath)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")

Write-Host "Pasos de este bloque: instalar Git si falta (winget Git.Git), comprobar la identidad y fijar core.quotepath si se pidió. Confirmado: $([bool]$Confirmado). Fijar quotepath: $([bool]$FijarQuotepath)."
$rutaAntes = Buscar-Comando "git"
$codigo = Instalar-ConWinget -Nombre "Git" -IdPaquete "Git.Git" -Comando "git" -Confirmado:$Confirmado -Simular:$Simular -CarpetaDatos $CarpetaDatos -SinMarcaOmitido
if ($codigo -ne 0 -or $Simular) { exit $codigo }
$hizoAlgo = -not $rutaAntes

# Con Git en el equipo: sin identidad no hay commits, y los nombres con tildes salen escapados sin core.quotepath.
# La identidad es de la persona, y puede ser una por proyecto: aquí solo se avisa. core.quotepath sí se fija, con la confirmación.
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }
$configuracion = Obtener-ConfiguracionGit -Raiz $KitRaiz
$versionGit = (& (Buscar-Comando "git") --version 2>&1 | Select-Object -First 1)
Write-Host ("Git: {0}. Identidad vista desde el kit: nombre «{1}», correo «{2}». core.quotepath antes: «{3}»." -f $versionGit, $configuracion.nombre, $configuracion.correo, $configuracion.quotepath)
if (-not $configuracion.nombre -or -not $configuracion.correo) {
    Write-Host "AVISO: Git no tiene identidad (user.name y user.email) ni global ni en el kit. Se fija con git config, global (--global) o por proyecto."
}
if ($configuracion.quotepath -eq "false") {
    Write-Host "OK: core.quotepath ya está en false."
} elseif ($Confirmado -and $FijarQuotepath) {
    & (Buscar-Comando "git") config --global core.quotepath false
    $despues = (& (Buscar-Comando "git") config --global --get core.quotepath 2>&1 | Select-Object -First 1)
    Write-Host "Correcto: core.quotepath quedó en «$despues» (git config --global), para que los nombres con tildes se vean bien en Git. Para deshacerlo: git config --global --unset core.quotepath"
    $hizoAlgo = $true
} else {
    Write-Host "AVISO: core.quotepath no está en false; se fija marcándolo en la ventana y aceptando."
}
if (-not $hizoAlgo) { Write-Host "OMITIDO: no hubo nada que cambiar en Git." }
exit 0
