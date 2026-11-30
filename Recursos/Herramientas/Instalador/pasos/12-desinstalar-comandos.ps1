<#
.SINOPSIS
  Paso 12, mantenimiento. Retira de cada aplicación marcada los comandos que instaló este kit, con
  instalar.py --desinstalar. No toca lo que no lleve la marca del kit. Borra archivos: sin -Confirmado
  ni -Simular no hace nada.
#>
[CmdletBinding()]
param(
    [string]$Aplicaciones = "",
    [string]$KitRaiz = "",
    [string]$Destino = "",
    [string]$Python = "",
    [switch]$Confirmado,
    [switch]$Simular
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$lista = Separar-Lista $Aplicaciones
if ($lista.Count -eq 0) { Write-Host "OMITIDO: no hay ninguna aplicación marcada."; exit 0 }
foreach ($aplicacion in $lista) {
    if ($aplicacion -notin @("claude-code", "codex", "opencode")) { Write-Host "ERROR: aplicación '$aplicacion' no reconocida."; exit 1 }
}
if (-not (Probar-KitValido -Raiz $KitRaiz)) { Write-Host "ERROR: el kit no está completo en $KitRaiz."; exit 1 }
if (-not $Confirmado -and -not $Simular) { Write-Host "FALTA CONFIRMACIÓN: desinstalar los comandos borra archivos y no se hace sin que la persona lo acepte."; exit 1 }
$Python = Obtener-RutaPython -Indicada $Python
if (-not $Python) { Write-Host "ERROR: no hay un Python 3.9 o posterior que responda. Instálelo con el paso 02."; exit 1 }

$fallos = 0
foreach ($aplicacion in $lista) {
    Write-Host "== $aplicacion =="
    $opciones = @("--desinstalar")
    if ($Simular) { $opciones += "--simular" }
    if ((Ejecutar-InstaladorComandos -Python $Python -KitRaiz $KitRaiz -Aplicacion $aplicacion -Opciones $opciones -Destino $Destino) -ne 0) { $fallos++ }
}
if ($fallos -gt 0) { exit 1 }
exit 0
