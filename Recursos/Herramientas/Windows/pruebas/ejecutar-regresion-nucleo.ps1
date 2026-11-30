[CmdletBinding()]
param([string]$CarpetaLogs = "")

$ErrorActionPreference = "Stop"
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path (Split-Path $PSScriptRoot -Parent) "logs" }
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
$suites = @(
    @{ nombre="Clasificación diagnóstica"; archivo="probar-clasificacion-diagnostico.ps1"; parametro="CarpetaLogs" },
    @{ nombre="Migración de estado"; archivo="probar-migracion-estado.ps1"; parametro="CarpetaLogs" },
    @{ nombre="Protección de secretos"; archivo="probar-proteccion-secretos.ps1"; parametro="CarpetaLogs" },
    @{ nombre="Recuperación de interfaz"; archivo="probar-recuperacion-interfaz.ps1"; parametro="CarpetaSalida" },
    @{ nombre="Flujo integral simulado"; archivo="probar-flujo-integral-simulado.ps1"; parametro="CarpetaLogs" }
)
$resultados=[System.Collections.Generic.List[object]]::new()
foreach($suite in $suites){
    $ruta=Join-Path $PSScriptRoot $suite.archivo
    $argumentos=@("-NoProfile","-ExecutionPolicy","Bypass","-File",$ruta)
    if($suite.parametro){$argumentos+=('-'+$suite.parametro);$argumentos+=$CarpetaLogs}
    $preferenciaAnterior=$ErrorActionPreference
    $ErrorActionPreference="Continue"
    $salida=@(& powershell.exe @argumentos 2>&1);$codigo=$LASTEXITCODE
    $ErrorActionPreference=$preferenciaAnterior
    $estado=if($codigo -eq 0){'correcto'}else{'fallido'}
    $resultados.Add([pscustomobject]@{nombre=$suite.nombre;archivo=$suite.archivo;codigo=$codigo;estado=$estado;salida=@($salida|ForEach-Object{[string]$_})})
    Write-Host "[$estado] $($suite.nombre)"
}
$marca=Get-Date -Format 'yyyyMMdd-HHmmss-fff';$json=Join-Path $CarpetaLogs "regresion-nucleo-$marca.json";$log=Join-Path $CarpetaLogs "regresion-nucleo-$marca.log"
$fallidas=@($resultados|Where-Object { $_.codigo -ne 0 }).Count
$informe=[pscustomobject]@{fecha=(Get-Date).ToString('o');total=$resultados.Count;correctas=$resultados.Count-$fallidas;fallidas=$fallidas;resultados=@($resultados);log=$log}
$informe|ConvertTo-Json -Depth 8|Set-Content -LiteralPath $json -Encoding UTF8
@("Regresión del núcleo reutilizable","Resultado: $($informe.correctas)/$($informe.total)")+@($resultados|ForEach-Object{"$($_.estado): $($_.nombre)"})|Set-Content -LiteralPath $log -Encoding UTF8
if($fallidas){exit 1}
