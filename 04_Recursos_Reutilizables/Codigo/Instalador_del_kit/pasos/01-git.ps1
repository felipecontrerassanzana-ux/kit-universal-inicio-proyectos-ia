<#
.SINOPSIS
  Paso 01. Instala Git con winget si falta. Nunca instala sin -Confirmado.
#>
[CmdletBinding()]
param([switch]$Confirmado, [switch]$Simular)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
exit (Instalar-ConWinget -Nombre "Git" -IdPaquete "Git.Git" -Comando "git" -Confirmado:$Confirmado -Simular:$Simular)
