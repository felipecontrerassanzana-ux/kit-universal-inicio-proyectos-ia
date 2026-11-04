<#
.SINOPSIS
  Paso 15, mantenimiento. Mueve todo lo que hay dentro de una carpeta a otra y rehace lo que dependía de su ruta:
  las rutas escritas en los proyectos, el registro y la ruta del kit, la memoria de Claude Code y los comandos
  instalados. Sin -Aplicar solo comprueba y no mueve nada.

.DESCRIPCION
  Llama a mover_carpeta.py (Mover_proyecto) desde una copia en la carpeta temporal. Comprobar simula y mira qué
  carpetas están en uso; termina con una línea LISTO_PARA_MOVER: SI o NO que lee la ventana. Con -Aplicar vuelve a
  comprobar el uso antes de empezar y se niega si algo está en uso, para no dejar una mudanza a medias.

.NOTAS
  -Forzar acepta mover aunque haya proyectos con cambios sin guardar en Git. -Python indica un Python; sin él se busca uno.
#>
[CmdletBinding()]
param([string]$KitRaiz = "", [string]$Desde = "", [string]$Hasta = "", [switch]$Aplicar, [switch]$Forzar, [string]$Python = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

function Terminar-Paso {
    param([int]$Codigo, [string]$Motivo = "")
    if (-not $Aplicar) { Write-Host ("LISTO_PARA_MOVER: NO ({0})" -f $Motivo) }
    exit $Codigo
}

if (-not $Desde -or -not $Hasta) { Write-Host "ERROR: faltan las carpetas de origen y de destino."; Terminar-Paso 1 "faltan las carpetas" }
foreach ($ruta in @($Desde, $Hasta)) {
    if (-not [System.IO.Path]::IsPathRooted($ruta)) { Write-Host "ERROR: '$ruta' no es una ruta absoluta."; Terminar-Paso 1 "ruta no absoluta" }
}
if (-not (Test-Path -LiteralPath $Desde -PathType Container)) { Write-Host "ERROR: la carpeta de origen no existe: $Desde"; Terminar-Paso 1 "el origen no existe" }
if (-not (Probar-KitValido -Raiz $KitRaiz)) { Write-Host "ERROR: el kit no está completo en $KitRaiz."; Terminar-Paso 1 "kit incompleto" }
if (-not (Test-Path -LiteralPath (Join-Path $KitRaiz "$($script:CarpetaMoverKit)\mover_carpeta.py"))) { Write-Host "ERROR: este kit no trae mover_carpeta.py."; Terminar-Paso 1 "falta la herramienta" }
$Python = Obtener-RutaPython -Indicada $Python
if (-not $Python) { Write-Host "ERROR: no hay un Python 3.9 o posterior que responda. Instálelo con el paso 02."; Terminar-Paso 1 "falta Python" }

Write-Host ("{0}: de {1} a {2}." -f $(if ($Aplicar) { "Mudanza" } else { "Comprobación" }), $Desde, $Hasta)
$codigo = Ejecutar-MoverCarpeta -Python $Python -KitRaiz $KitRaiz -Desde $Desde -Hasta $Hasta -Aplicar ([bool]$Aplicar) -Forzar ([bool]$Forzar)
if ($codigo -ne 0) {
    Write-Host "La herramienta terminó con código $codigo."
    Terminar-Paso $codigo "la comprobación no pudo terminar"
}
if ($Aplicar) { Write-Host "Correcto: la mudanza terminó. Si el kit estaba dentro de lo movido, cierre este instalador y ábralo desde la ubicación nueva." }
exit 0
