<#
.SINOPSIS
  Paso 02. Si no hay un Python 3.9 o posterior que responda, lo instala con el gestor oficial de
  Python (Python Install Manager), que recomienda python.org. Después, si ese Python no importa
  alguno de los módulos que el kit necesita (PyMuPDF y Pillow, en Recursos/Herramientas/modulos_python.json), los
  instala con pip. Nunca instala sin -Confirmado.

.NOTAS
  Primero instala el gestor con winget, si falta, y después el Python predeterminado con
  «pymanager install default --yes». --yes acepta las preguntas del gestor, que en este paso
  no tienen consola donde responderse. Ninguno de los dos pide administrador.
  Los módulos se instalan con «python -m pip install paquete...» en el Python que el kit usa (el más
  reciente que cumple la versión mínima); tampoco piden administrador.
  La lista de módulos es una sola para todo el kit: Recursos/Herramientas/modulos_python.json.
  -PythonMinimo y -Modulo existen para las pruebas: con una versión inalcanzable se recorre la rama de
  instalación de Python, y -Modulo reemplaza la lista por un solo módulo (uno que no existe recorre la
  rama de los módulos sin instalar nada).
#>
[CmdletBinding()]
param(
    [switch]$Confirmado,
    [switch]$Simular,
    [string]$PythonMinimo = "3.9",
    [string]$Modulo = "",
    [string]$KitRaiz = "",
    [string]$CarpetaDatos = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
$minima = [version]$PythonMinimo
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }
$requeridos = if ($Modulo) { @([PSCustomObject]@{ modulo = $Modulo; paquete = $Modulo }) } else { @(Obtener-ModulosPython -KitRaiz $KitRaiz) }

function Instalar-Modulos {
    # Los módulos del kit que el Python dado no importa. Devuelve el código de salida del paso.
    param([Parameter(Mandatory = $true)][object]$Python)
    $faltan = @($requeridos | Where-Object { -not (Probar-ModuloPython -Ruta $Python.Ruta -Modulo $_.modulo) })
    if ($faltan.Count -eq 0) { Write-Host "OMITIDO: $((@($requeridos | ForEach-Object { $_.paquete })) -join ', ') ya se importan con el Python $($Python.Version)."; return 0 }
    $paquetes = @($faltan | ForEach-Object { $_.paquete })
    Write-Host "El Python $($Python.Version) no importa $($paquetes -join ', '), módulos que el kit necesita (PyMuPDF para los informes en PDF, Pillow para las capturas de los informes)."
    if ($Simular) { Write-Host "SIMULADO: instalaría $($paquetes -join ', ') con: $($Python.Ruta) -m pip install $($paquetes -join ' ')"; return 0 }
    if (-not $Confirmado) { Write-Host "FALTA CONFIRMACIÓN: $($paquetes -join ', ') no se instalan sin que la persona lo acepte."; return 1 }
    Write-Host "Instalando $($paquetes -join ', ') con pip. Puede tardar un minuto."
    Usar-StderrTolerante { & $Python.Ruta -m pip install @paquetes 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }
    $codigoPip = $LASTEXITCODE
    $siguenFaltando = @($faltan | Where-Object { -not (Probar-ModuloPython -Ruta $Python.Ruta -Modulo $_.modulo) })
    if ($siguenFaltando.Count -gt 0) {
        Write-Host "ERROR: pip terminó con código $codigoPip y el Python sigue sin importar $((@($siguenFaltando | ForEach-Object { $_.paquete })) -join ', ')."
        return 1
    }
    Write-Host "Correcto: $($paquetes -join ', ') se importan con el Python $($Python.Version)."
    foreach ($paquete in $paquetes) {
        try { Registrar-Instalacion -Que $paquete -Via "pip install" -Detalle $Python.Ruta -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
    }
    return 0
}

$python = Buscar-Python -Minima $minima
if ($python) {
    Write-Host "OMITIDO: Python $($python.Version) ya responde en $($python.Ruta)."
    exit (Instalar-Modulos $python)
}

Write-Host "No hay un Python $minima o posterior que responda."
$gestor = Buscar-Comando "pymanager"
if ($Simular) {
    if (-not $gestor) { Write-Host "SIMULADO: instalaría el gestor con: winget install -e --id Python.PythonInstallManager" }
    Write-Host "SIMULADO: instalaría Python con: pymanager install default --yes"
    Write-Host "SIMULADO: después, los módulos del kit ($((@($requeridos | ForEach-Object { $_.paquete })) -join ', ')) con: python -m pip install $((@($requeridos | ForEach-Object { $_.paquete })) -join ' ')"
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
exit (Instalar-Modulos $python)
