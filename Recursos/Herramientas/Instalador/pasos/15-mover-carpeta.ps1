<#
.SINOPSIS
  Paso 15, mantenimiento. Mueve todo lo que hay dentro de una carpeta a otra COPIANDO y verificando, y rehace lo que dependía
  de su ruta: las rutas escritas en los proyectos, el registro y la ruta del kit, la memoria de Claude Code y los comandos
  instalados. Sin -Aplicar solo comprueba y no copia nada. Con -BorrarOriginal borra el original de una mudanza ya completa.

.DESCRIPCION
  Llama a mover_carpeta.py (Mover_proyecto) desde una copia en la carpeta temporal.
  Comprobar: simula, mira qué carpetas están en uso y si hay espacio; termina con LISTO_PARA_MOVER: SI o NO que lee la ventana.
  Aplicar: copia cada elemento, comprueba que la copia es idéntica archivo por archivo (SHA-256), reescribe las rutas solo en
  la copia y vuelve a verificar; el original no se toca. Todo queda en una carpeta de registro por mudanza (-Registro) y la
  última línea dice REGISTRO: <carpeta>.
  -BorrarOriginal <carpeta del registro de la mudanza>: sin -Aplicar solo comprueba que el original no cambió desde la copia y que
  todo está en la nueva ubicación (BORRADO_VERIFICADO: SI o NO); con -Aplicar lo borra.

.NOTAS
  -Forzar acepta mudar aunque haya proyectos con cambios sin guardar en Git. -Python indica un Python; sin él se busca uno.
  -RevisarRegistro <carpeta del registro de una mudanza ya hecha>: revisa si quedó algo apuntando a la ruta antigua (termina con
  REVISION_DE_RUTAS: SIN_RESTOS o CON_RESTOS); con -Aplicar repara lo reescribible, con respaldo, y con -Forzar también en proyectos
  con cambios sin guardar en Git (tras una mudanza lo están los que ella reescribió).
  -Solo lleva solo los elementos nombrados (separados por «|») del primer nivel de Desde; los demás se quedan donde están.
#>
[CmdletBinding()]
param([string]$KitRaiz = "", [string]$Desde = "", [string]$Hasta = "", [switch]$Aplicar, [switch]$Forzar, [string]$Registro = "", [string]$BorrarOriginal = "", [string]$RevisarRegistro = "", [string]$Python = "", [string]$Solo = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

function Terminar-Paso {
    param([int]$Codigo, [string]$Motivo = "")
    if ($RevisarRegistro) { Write-Host ("REVISION_DE_RUTAS: NO ({0})" -f $Motivo) }
    elseif ($BorrarOriginal) { if (-not $Aplicar) { Write-Host ("BORRADO_VERIFICADO: NO ({0})" -f $Motivo) } }
    elseif (-not $Aplicar) { Write-Host ("LISTO_PARA_MOVER: NO ({0})" -f $Motivo) }
    exit $Codigo
}

if ($RevisarRegistro) {
    if (-not (Test-Path -LiteralPath (Join-Path $RevisarRegistro "resultado.json") -PathType Leaf)) {
        Write-Host "ERROR: '$RevisarRegistro' no es el registro de una mudanza (falta resultado.json)."; Terminar-Paso 1 "no es un registro de mudanza"
    }
} elseif (-not $BorrarOriginal) {
    if (-not $Desde -or -not $Hasta) { Write-Host "ERROR: faltan las carpetas de origen y de destino."; Terminar-Paso 1 "faltan las carpetas" }
    foreach ($ruta in @($Desde, $Hasta)) {
        if (-not [System.IO.Path]::IsPathRooted($ruta)) { Write-Host "ERROR: '$ruta' no es una ruta absoluta."; Terminar-Paso 1 "ruta no absoluta" }
    }
    if (-not (Test-Path -LiteralPath $Desde -PathType Container)) { Write-Host "ERROR: la carpeta de origen no existe: $Desde"; Terminar-Paso 1 "el origen no existe" }
} elseif (-not (Test-Path -LiteralPath (Join-Path $BorrarOriginal "resultado.json") -PathType Leaf)) {
    Write-Host "ERROR: '$BorrarOriginal' no es el registro de una mudanza (falta resultado.json)."; Terminar-Paso 1 "no es un registro de mudanza"
}
if (-not (Probar-KitValido -Raiz $KitRaiz)) { Write-Host "ERROR: el kit no está completo en $KitRaiz."; Terminar-Paso 1 "kit incompleto" }
if (-not (Test-Path -LiteralPath (Join-Path $KitRaiz "$($script:CarpetaMoverKit)\mover_carpeta.py"))) { Write-Host "ERROR: este kit no trae mover_carpeta.py."; Terminar-Paso 1 "falta la herramienta" }
$Python = Obtener-RutaPython -Indicada $Python
if (-not $Python) { Write-Host "ERROR: no hay un Python 3.9 o posterior que responda. Instálelo con el paso 02."; Terminar-Paso 1 "falta Python" }

if ($RevisarRegistro) { Write-Host ("{0} de la mudanza registrada en {1}." -f $(if ($Aplicar) { "Reparación de las rutas" } else { "Revisión de las rutas" }), $RevisarRegistro); Write-Host "Recorre todos los archivos de los proyectos: con una carpeta grande tarda unos dos minutos y el resultado aparece de una vez al terminar. Espere." }
elseif ($BorrarOriginal) { Write-Host ("{0} del original de la mudanza registrada en {1}." -f $(if ($Aplicar) { "Borrado" } else { "Comprobación previa al borrado" }), $BorrarOriginal) }
else { Write-Host ("{0}: de {1} a {2}{3}." -f $(if ($Aplicar) { "Mudanza" } else { "Comprobación" }), $Desde, $Hasta, $(if ($Solo) { ", solo: " + ($Solo -replace "\|", ", ") } else { "" })) }
$elegidos = @($Solo -split "\|" | Where-Object { $_ })
$codigo = Ejecutar-MoverCarpeta -Python $Python -KitRaiz $KitRaiz -Desde $Desde -Hasta $Hasta -Aplicar ([bool]$Aplicar) -Forzar ([bool]$Forzar) -Registro $Registro -BorrarOriginal $BorrarOriginal -RevisarRegistro $RevisarRegistro -Solo $elegidos
if ($codigo -ne 0) {
    Write-Host "La herramienta terminó con código $codigo."
    Terminar-Paso $codigo "la herramienta no pudo terminar"
}
if ($Aplicar -and -not $BorrarOriginal -and -not $RevisarRegistro) { Write-Host "Correcto: la mudanza terminó y quedó verificada. El original sigue donde estaba: bórrelo con «Borrar el original» cuando lo haya evaluado. Si el kit estaba dentro de lo movido, cierre este instalador y ábralo desde la ubicación nueva." }
exit 0
