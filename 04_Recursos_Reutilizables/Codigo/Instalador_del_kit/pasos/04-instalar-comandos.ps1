<#
.SINOPSIS
  Paso 04. Instala los comandos del kit en cada aplicación marcada llamando a instalar.py, sin duplicar su lógica.

.NOTAS
  -Aplicaciones: lista separada por comas de claude-code, codex y opencode.
  -Destino: carpeta de comandos alternativa, solo para pruebas; sin ella se usa la de cada aplicación.
  -Python: ruta de un Python 3.9 o posterior; sin ella se busca uno.
#>
[CmdletBinding()]
param(
    [string]$Aplicaciones = "",
    [string]$KitRaiz = "",
    [string]$Destino = "",
    [string]$Python = "",
    [switch]$Simular
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$lista = Separar-Lista $Aplicaciones
if ($lista.Count -eq 0) { Write-Host "OMITIDO: no hay ninguna aplicación marcada."; exit 0 }
foreach ($aplicacion in $lista) {
    if ($aplicacion -notin @("claude-code", "codex", "opencode")) { Write-Host "ERROR: aplicación '$aplicacion' no reconocida."; exit 1 }
}
if (-not (Probar-KitValido -Raiz $KitRaiz)) { Write-Host "ERROR: el kit no está completo en $KitRaiz."; exit 1 }
if (-not $Python) { $encontrado = Buscar-Python; if ($encontrado) { $Python = $encontrado.Ruta } }
if (-not $Python) { Write-Host "ERROR: no hay un Python 3.9 o posterior que responda. Instálelo con el paso 02."; exit 1 }

$instalador = Join-Path $KitRaiz "04_Recursos_Reutilizables\Adaptadores\Comandos_del_kit\instalar.py"
$env:PYTHONUTF8 = "1"
$fallos = 0
foreach ($aplicacion in $lista) {
    Write-Host "== $aplicacion =="
    $argumentos = @("-I", $instalador, "--aplicacion", $aplicacion, "--kit", $KitRaiz)
    if ($Destino) { $argumentos += @("--destino", $Destino) }
    if ($Simular) { $argumentos += "--simular" }
    & $Python @argumentos 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) }
    if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: instalar.py terminó con código $LASTEXITCODE para $aplicacion."; $fallos++ }
}
if ($fallos -gt 0) { exit 1 }
exit 0
