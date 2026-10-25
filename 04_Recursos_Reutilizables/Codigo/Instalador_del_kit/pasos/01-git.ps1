<#
.SINOPSIS
  Paso 01. Instala Git con winget si falta. Nunca instala sin -Confirmado.
#>
[CmdletBinding()]
param([switch]$Confirmado, [switch]$Simular, [string]$CarpetaDatos = "", [string]$KitRaiz = "", [switch]$FijarQuotepath)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")

$codigo = Instalar-ConWinget -Nombre "Git" -IdPaquete "Git.Git" -Comando "git" -Confirmado:$Confirmado -Simular:$Simular -CarpetaDatos $CarpetaDatos
if ($codigo -ne 0 -or $Simular) { exit $codigo }

# Con Git en el equipo: sin identidad no hay commits, y los nombres con tildes salen escapados sin core.quotepath.
# La identidad es de la persona, y puede ser una por proyecto: aquí solo se avisa. core.quotepath sí se fija, con la confirmación.
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }
$configuracion = Obtener-ConfiguracionGit -Raiz $KitRaiz
if (-not $configuracion.nombre -or -not $configuracion.correo) {
    Write-Host "AVISO: Git no tiene identidad (user.name y user.email) ni global ni en el kit. Se fija con git config, global (--global) o por proyecto."
}
if ($configuracion.quotepath -eq "false") {
    Write-Host "OK: core.quotepath ya está en false."
} elseif ($Confirmado -and $FijarQuotepath) {
    & (Buscar-Comando "git") config --global core.quotepath false
    Write-Host "Correcto: core.quotepath quedó en false, para que los nombres con tildes se vean bien en Git."
} else {
    Write-Host "AVISO: core.quotepath no está en false; se fija marcándolo en la ventana y aceptando."
}
exit 0
