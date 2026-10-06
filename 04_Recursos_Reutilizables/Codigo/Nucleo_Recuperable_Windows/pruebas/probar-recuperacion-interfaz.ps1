<# Prueba autocontenida de la política y evidencia de recuperación WPF. #>
param([string]$CarpetaSalida = "")

$ErrorActionPreference = "Stop"
$scripts = Split-Path $PSScriptRoot -Parent
$raiz = $scripts
if ([string]::IsNullOrWhiteSpace($CarpetaSalida)) { $CarpetaSalida = Join-Path $raiz "logs" }
New-Item -ItemType Directory -Path $CarpetaSalida -Force | Out-Null
$marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
$log = Join-Path $CarpetaSalida "pruebas-recuperacion-interfaz-$marca.log"
$json = Join-Path $CarpetaSalida "pruebas-recuperacion-interfaz-$marca.json"
$temporal = Join-Path ([System.IO.Path]::GetTempPath()) ("IALocalPlantillaInterfaz-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal | Out-Null
$resultados = [System.Collections.Generic.List[object]]::new()
. (Join-Path $scripts "modulos\recuperacion-interfaz.ps1")
Start-Transcript -LiteralPath $log -Force | Out-Null

function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Registrar-Prueba([string]$Nombre, [scriptblock]$Bloque) {
    try { & $Bloque; $script:resultados.Add([PSCustomObject]@{ nombre=$Nombre; estado="correcto"; detalle="" }); Write-Host "[OK] $Nombre" -ForegroundColor Green }
    catch { $script:resultados.Add([PSCustomObject]@{ nombre=$Nombre; estado="fallido"; detalle=$_.Exception.Message }); Write-Host "[FALLO] $Nombre`: $($_.Exception.Message)" -ForegroundColor Red }
}

try {
    Registrar-Prueba "Sin operación permite restaurar" {
        $p = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso $false
        Exigir ($p.puedeRestaurarControles -and $p.permitirCerrar -and -not $p.hayOperacionCritica) "La política mantuvo bloqueos sin actividad"
    }
    Registrar-Prueba "Instalación declarada conserva bloqueos" {
        $p = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso $true
        Exigir ($p.hayOperacionCritica -and -not $p.puedeRestaurarControles -and -not $p.permitirCerrar) "La instalación activa no quedó protegida"
    }
    Registrar-Prueba "Proceso activo conserva bloqueos" {
        $p = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso $false -Procesos @([PSCustomObject]@{ Nombre="reparación"; Proceso=[PSCustomObject]@{ HasExited=$false } })
        Exigir ($p.hayOperacionCritica -and $p.operaciones -contains "reparación") "El proceso activo no fue reconocido"
    }
    Registrar-Prueba "Proceso finalizado permite recuperar" {
        $p = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso $false -Procesos @([PSCustomObject]@{ Nombre="mantenimiento"; Proceso=[PSCustomObject]@{ HasExited=$true } })
        Exigir ($p.puedeRestaurarControles -and -not $p.hayOperacionCritica) "Un proceso terminado mantuvo la interfaz bloqueada"
    }
    Registrar-Prueba "Incidencia genera log y JSON" {
        $p = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso $false
        $e = Guardar-IncidenciaInterfaz -CarpetaLogs $temporal -Excepcion ([InvalidOperationException]::new("fallo simulado")) -Politica $p -Origen "Prueba"
        Exigir ((Test-Path $e.Log) -and (Test-Path $e.Json)) "Falta evidencia"
        $datos = Get-Content $e.Json -Raw | ConvertFrom-Json
        Exigir ($datos.mensaje -eq "fallo simulado" -and $datos.controlesRestaurados) "La evidencia no describe la recuperación"
    }
} finally {
    $fallidas = @($resultados | Where-Object estado -eq "fallido").Count
    $salida = [PSCustomObject]@{ esquema=1; fecha=(Get-Date).ToString("o"); total=$resultados.Count; correctas=@($resultados|Where-Object estado -eq "correcto").Count; fallidas=$fallidas; resultados=@($resultados); log=$log }
    $salida | ConvertTo-Json -Depth 5 | Out-File $json -Encoding utf8
    Write-Host "Resultado: $($salida.correctas)/$($salida.total) correctas"
    Write-Host "Log: $log"
    Write-Host "JSON: $json"
    Stop-Transcript | Out-Null
    $base = [System.IO.Path]::GetTempPath().TrimEnd('\') + '\'
    $resuelta = [System.IO.Path]::GetFullPath($temporal)
    if ($resuelta.StartsWith($base, [StringComparison]::OrdinalIgnoreCase) -and (Split-Path $resuelta -Leaf).StartsWith("IALocalPlantillaInterfaz-")) { Remove-Item -LiteralPath $resuelta -Recurse -Force }
}
if ($fallidas -gt 0) { exit 1 }
exit 0
