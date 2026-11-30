<#
.SINOPSIS
  Paso 04. Instala los comandos del kit en cada aplicación marcada llamando a instalar.py, sin duplicar su lógica.
  Sirve también para reinstalarlos: volver a instalar actualiza versión y ruta del kit.

.NOTAS
  -Aplicaciones: lista separada por comas de claude-code, codex y opencode.
  -Destino: carpeta de comandos alternativa, solo para pruebas; sin ella se usa la de cada aplicación.
  -Python: ruta de un Python 3.9 o posterior; sin ella se busca uno.
  -CarpetaDatos: dónde dejar el registro de lo instalado; sin ella, %LOCALAPPDATA%\KitUniversal.
#>
[CmdletBinding()]
param(
    [string]$Aplicaciones = "",
    [string]$KitRaiz = "",
    [string]$Destino = "",
    [string]$Python = "",
    [string]$CarpetaDatos = "",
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
$Python = Obtener-RutaPython -Indicada $Python
if (-not $Python) { Write-Host "ERROR: no hay un Python 3.9 o posterior que responda. Instálelo con el paso 02."; exit 1 }

$versionPython = (& $Python --version 2>&1 | Select-Object -First 1)
Write-Host ("Python: {0} ({1}). Kit: {2} (versión {3}). Aplicaciones: {4}." -f $versionPython, $Python, $KitRaiz, (Obtener-VersionKit -Raiz $KitRaiz), ($lista -join ", "))
$carpetasUsadas = @{}
$fallos = 0
foreach ($aplicacion in $lista) {
    Write-Host "== $aplicacion =="
    $carpetaPrevista = if ($Destino) { $Destino } else { Obtener-CarpetaComandos -Aplicacion $aplicacion }
    $antes = if (Test-Path -LiteralPath $carpetaPrevista) { @(Get-ChildItem -LiteralPath $carpetaPrevista -Directory -Filter "kit-*" -ErrorAction SilentlyContinue).Count } else { 0 }
    Write-Host "Carpeta de comandos: $carpetaPrevista (comandos del kit antes: $antes)."
    if ($carpetasUsadas.ContainsKey($carpetaPrevista)) {
        Write-Host "AVISO: $aplicacion comparte la carpeta con $($carpetasUsadas[$carpetaPrevista]). Se vuelve a escribir con los metadatos propios de $aplicacion; el resultado final es el de la última aplicación de la lista."
    }
    $carpetasUsadas[$carpetaPrevista] = $aplicacion
    $opciones = if ($Simular) { @("--simular") } elseif (-not $Destino) { @("--migrar-entorno") } else { @() }
    $codigo = Ejecutar-InstaladorComandos -Python $Python -KitRaiz $KitRaiz -Aplicacion $aplicacion -Opciones $opciones -Destino $Destino
    if ($codigo -ne 0) { Write-Host "ERROR: instalar.py terminó con código $codigo para $aplicacion."; $fallos++; continue }
    if (-not $Simular) {
        $despues = if (Test-Path -LiteralPath $carpetaPrevista) { @(Get-ChildItem -LiteralPath $carpetaPrevista -Directory -Filter "kit-*" -ErrorAction SilentlyContinue).Count } else { 0 }
        Write-Host "Comandos del kit en la carpeta después: $despues."
        $version = Obtener-VersionKit -Raiz $KitRaiz
        $carpeta = if ($Destino) { $Destino } else { Obtener-CarpetaComandos -Aplicacion $aplicacion }
        try { Registrar-Instalacion -Que "Comandos del kit para $aplicacion" -Via "instalar.py" -Detalle "versión $version en $carpeta" -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
    }
}
if ($fallos -gt 0) { exit 1 }
exit 0
