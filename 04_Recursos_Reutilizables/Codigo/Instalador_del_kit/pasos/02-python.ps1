<#
.SINOPSIS
  Paso 02. Si no hay un Python 3.9 o posterior que responda, lo instala con el gestor oficial de
  Python (Python Install Manager), que recomienda python.org. Nunca instala sin -Confirmado.

.NOTAS
  Primero instala el gestor con winget, si falta, y después el Python predeterminado con
  «pymanager install default --yes». --yes acepta las preguntas del gestor, que en este paso
  no tienen consola donde responderse. Ninguno de los dos pide administrador.
  -PythonMinimo existe para las pruebas: con una versión inalcanzable se recorre la rama de instalación.
#>
[CmdletBinding()]
param(
    [switch]$Confirmado,
    [switch]$Simular,
    [string]$PythonMinimo = "3.9",
    [string]$CarpetaDatos = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
$minima = [version]$PythonMinimo

$python = Buscar-Python -Minima $minima
if ($python) { Write-Host "OMITIDO: Python $($python.Version) ya responde en $($python.Ruta)."; exit 0 }

Write-Host "No hay un Python $minima o posterior que responda."
$gestor = Buscar-Comando "pymanager"
if ($Simular) {
    if (-not $gestor) { Write-Host "SIMULADO: instalaría el gestor con: winget install -e --id Python.PythonInstallManager" }
    Write-Host "SIMULADO: instalaría Python con: pymanager install default --yes"
    exit 0
}
if (-not $Confirmado) {
    Write-Host "FALTA CONFIRMACIÓN: Python no se instala sin que la persona lo acepte."
    exit 1
}

if (-not $gestor) {
    $codigo = Instalar-ConWinget -Nombre "Python Install Manager" -IdPaquete "Python.PythonInstallManager" -Comando "pymanager" -Confirmado -CarpetaDatos $CarpetaDatos
    if ($codigo -ne 0) { exit $codigo }
    $gestor = Buscar-Comando "pymanager"
}

Write-Host "Instalando el Python predeterminado con el gestor. Puede tardar unos minutos."
Usar-StderrTolerante { & $gestor install default --yes 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }
$codigoGestor = $LASTEXITCODE

$python = Buscar-Python -Minima $minima
if (-not $python) {
    Write-Host "ERROR: el gestor terminó con código $codigoGestor y sigue sin haber un Python $minima o posterior que responda."
    exit 1
}
Write-Host "Correcto: Python $($python.Version) en $($python.Ruta)."
try { Registrar-Instalacion -Que "Python $($python.Version)" -Via "pymanager install default" -Detalle $python.Ruta -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
exit 0
