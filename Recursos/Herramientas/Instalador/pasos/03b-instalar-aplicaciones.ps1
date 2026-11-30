<#
.SINOPSIS
  Paso 03b. Instala las aplicaciones de IA marcadas que falten, con el identificador que documenta su
  fabricante: Claude Code, ChatGPT para escritorio, con Codex, y el editor VS Code. Nunca instala sin -Confirmado.

.NOTAS
  -Aplicaciones: lista separada por comas de claude-code, codex y vscode. OpenCode no tiene un método por winget
  documentado por su fabricante: si se pide, el paso dice cómo instalarlo a mano y termina con 1.
  La cuenta de cada aplicación la pone la persona, dentro de la aplicación.
#>
[CmdletBinding()]
param(
    [string]$Aplicaciones = "",
    [switch]$Confirmado,
    [switch]$Simular,
    [string]$CarpetaDatos = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
. (Join-Path $PSScriptRoot "..\modulos\aplicaciones.ps1")

$lista = Separar-Lista $Aplicaciones
if ($lista.Count -eq 0) { Write-Host "OMITIDO: no hay ninguna aplicación por instalar."; exit 0 }
$fallos = 0
foreach ($id in $lista) {
    Write-Host "== $id =="
    if ((Instalar-Aplicacion -Id $id -Confirmado:$Confirmado -Simular:$Simular -CarpetaDatos $CarpetaDatos) -ne 0) { $fallos++ }
}
if ($fallos -gt 0) { exit 1 }
exit 0
