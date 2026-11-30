[CmdletBinding()]
param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path $PSScriptRoot "logs" }
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
$resultados = @(foreach ($archivo in Get-ChildItem -LiteralPath $PSScriptRoot -Filter "*.ps1" -File -Recurse) {
    $tokens = $null; $errores = $null
    $null = [System.Management.Automation.Language.Parser]::ParseFile($archivo.FullName, [ref]$tokens, [ref]$errores)
    $bytes = [IO.File]::ReadAllBytes($archivo.FullName)
    $bom = $bytes.Length -ge 3 -and $bytes[0] -eq 239 -and $bytes[1] -eq 187 -and $bytes[2] -eq 191
    [pscustomobject]@{ archivo = $archivo.FullName; bom = $bom; errores = @($errores | ForEach-Object { $_.Message }) }
})
$fallos = @($resultados | Where-Object { -not $_.bom -or $_.errores.Count -gt 0 }).Count
$informe = [pscustomobject]@{ fecha = (Get-Date).ToString("o"); nivel = "estatico"; total = $resultados.Count; fallos = $fallos; resultados = $resultados }
$ruta = Join-Path $CarpetaLogs ("sintaxis-" + (Get-Date -Format "yyyyMMdd-HHmmss-fff"))
$informe | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath ($ruta + ".json") -Encoding UTF8
@("Sintaxis y BOM: $($resultados.Count) scripts; $fallos fallos", "Sin instalacion de paquetes ni linter; nivel estatico") | Set-Content -LiteralPath ($ruta + ".log") -Encoding UTF8
Write-Output "Sintaxis/BOM: $($resultados.Count) scripts; $fallos fallos"
if ($fallos) { exit 1 }
