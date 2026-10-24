<#
.SINOPSIS
  Paso 05. Comprueba que cada comando instalado lleva la marca del kit y su versión, y que las rutas que cita existen.

.NOTAS
  Lee los archivos instalados; no cambia nada. -Destino se usa solo en pruebas.
#>
[CmdletBinding()]
param(
    [string]$Aplicaciones = "",
    [string]$KitRaiz = "",
    [string]$Destino = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$lista = Separar-Lista $Aplicaciones
if ($lista.Count -eq 0) { Write-Host "OMITIDO: no hay ninguna aplicación marcada."; exit 0 }
if (-not (Probar-KitValido -Raiz $KitRaiz)) { Write-Host "ERROR: el kit no está completo en $KitRaiz."; exit 1 }

$marca = "<!-- kit-universal:adaptador-claude-code -->"
$versionKit = Obtener-VersionKit -Raiz $KitRaiz
$kitPosix = $KitRaiz.Replace("\", "/")
$comandosKit = @(Get-ChildItem -LiteralPath (Join-Path $KitRaiz "04_Recursos_Reutilizables\Adaptadores\Comandos_del_kit\skills") -Directory | ForEach-Object { $_.Name })
$fallos = 0

foreach ($aplicacion in $lista) {
    if ($aplicacion -notin @("claude-code", "codex", "opencode")) { Write-Host "ERROR: aplicación '$aplicacion' no reconocida."; $fallos++; continue }
    $carpeta = if ($Destino) { $Destino } else { Obtener-CarpetaComandos -Aplicacion $aplicacion }
    $problemas = @()
    foreach ($nombre in $comandosKit) {
        $archivo = Join-Path $carpeta "$nombre\SKILL.md"
        if (-not (Test-Path -LiteralPath $archivo -PathType Leaf)) { $problemas += "$nombre`: no está instalado"; continue }
        $texto = Get-Content -LiteralPath $archivo -Raw -Encoding UTF8
        if (-not $texto.Contains($marca)) { $problemas += "$nombre`: no lleva la marca del kit"; continue }
        $version = [regex]::Match($texto, "<!-- kit-universal:version ([^ >]+) -->")
        if (-not $version.Success) { $problemas += "$nombre`: no lleva versión escrita"; continue }
        if ($version.Groups[1].Value -ne $versionKit) { $problemas += "$nombre`: versión $($version.Groups[1].Value), el kit está en $versionKit"; continue }
        # Mismo número de versión no basta: si el kit se movió o se copió, el comando sigue apuntando a la otra carpeta.
        $raizEscrita = Leer-RaizDeComando -Texto $texto
        if ($raizEscrita -and (Normalizar-RutaKit $raizEscrita) -ne (Normalizar-RutaKit $KitRaiz)) { $problemas += "$nombre`: apunta a otra copia del kit ($raizEscrita); reinstale los comandos desde este kit"; continue }
        $rutasRotas = @([regex]::Matches($texto, '`([^`\r\n]+)`') | ForEach-Object { $_.Groups[1].Value } |
            Where-Object { $_.StartsWith($kitPosix) -and $_ -notmatch '[*<>{}]' } |
            Where-Object { -not (Test-Path -LiteralPath $_) } | Select-Object -Unique)
        if ($rutasRotas.Count -gt 0) { $problemas += "$nombre`: cita rutas que no existen: $($rutasRotas -join ', ')" }
    }
    if ($problemas.Count -eq 0) {
        Write-Host "OK     $aplicacion`: $($comandosKit.Count) comandos en versión $versionKit, con sus rutas en orden ($carpeta)"
    } else {
        $fallos++
        Write-Host "FALLO  $aplicacion ($carpeta)"
        $problemas | ForEach-Object { Write-Host "       $_" }
    }
}
if ($fallos -gt 0) { exit 1 }
exit 0
