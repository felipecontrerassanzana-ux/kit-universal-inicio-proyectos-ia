<#
.SINOPSIS
  Paso 02. Si no hay un Python 3.9 o posterior que responda, lo instala con el gestor oficial de
  Python (Python Install Manager), que recomienda python.org. Después, si ese Python no importa
  PyMuPDF (requisito del kit, DK-057: lo usan los informes en PDF), lo instala con pip. Nunca instala
  sin -Confirmado.

.NOTAS
  Primero instala el gestor con winget, si falta, y después el Python predeterminado con
  «pymanager install default --yes». --yes acepta las preguntas del gestor, que en este paso
  no tienen consola donde responderse. Ninguno de los dos pide administrador.
  PyMuPDF se instala con «python -m pip install pymupdf» en el Python que el kit usa (el más reciente
  que cumple la versión mínima); no pide administrador.
  -PythonMinimo y -Modulo existen para las pruebas: con una versión inalcanzable se recorre la rama de
  instalación de Python, y con un módulo que no existe, la de PyMuPDF, sin instalar nada.
#>
[CmdletBinding()]
param(
    [switch]$Confirmado,
    [switch]$Simular,
    [string]$PythonMinimo = "3.9",
    [string]$Modulo = "pymupdf",
    [string]$CarpetaDatos = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
$minima = [version]$PythonMinimo

function Instalar-Modulo {
    # PyMuPDF en el Python dado. Devuelve el código de salida del paso.
    param([Parameter(Mandatory = $true)][object]$Python)
    if (Probar-ModuloPython -Ruta $Python.Ruta -Modulo $Modulo) { Write-Host "OMITIDO: $Modulo ya se importa con el Python $($Python.Version)."; return 0 }
    Write-Host "El Python $($Python.Version) no importa $Modulo (PyMuPDF, requisito del kit: lo usan los informes en PDF)."
    if ($Simular) { Write-Host "SIMULADO: instalaría $Modulo con: $($Python.Ruta) -m pip install $Modulo"; return 0 }
    if (-not $Confirmado) { Write-Host "FALTA CONFIRMACIÓN: $Modulo no se instala sin que la persona lo acepte."; return 1 }
    Write-Host "Instalando $Modulo con pip. Puede tardar un minuto."
    Usar-StderrTolerante { & $Python.Ruta -m pip install $Modulo 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }
    $codigoPip = $LASTEXITCODE
    if (-not (Probar-ModuloPython -Ruta $Python.Ruta -Modulo $Modulo)) {
        Write-Host "ERROR: pip terminó con código $codigoPip y el Python sigue sin importar $Modulo."
        return 1
    }
    Write-Host "Correcto: $Modulo se importa con el Python $($Python.Version)."
    try { Registrar-Instalacion -Que $Modulo -Via "pip install" -Detalle $Python.Ruta -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
    return 0
}

$python = Buscar-Python -Minima $minima
if ($python) {
    Write-Host "OMITIDO: Python $($python.Version) ya responde en $($python.Ruta)."
    exit (Instalar-Modulo $python)
}

Write-Host "No hay un Python $minima o posterior que responda."
$gestor = Buscar-Comando "pymanager"
if ($Simular) {
    if (-not $gestor) { Write-Host "SIMULADO: instalaría el gestor con: winget install -e --id Python.PythonInstallManager" }
    Write-Host "SIMULADO: instalaría Python con: pymanager install default --yes"
    Write-Host "SIMULADO: después, $Modulo con: python -m pip install $Modulo"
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
exit (Instalar-Modulo $python)
