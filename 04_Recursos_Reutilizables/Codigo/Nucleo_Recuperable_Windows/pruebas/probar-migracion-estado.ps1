param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path (Split-Path $PSScriptRoot -Parent) "logs" }
$raizScripts = Split-Path $PSScriptRoot -Parent
. (Join-Path $raizScripts "modulos\proteccion-secretos.ps1")
. (Join-Path $raizScripts "modulos\estado-instalacion.ps1")
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
$resultados = [System.Collections.Generic.List[object]]::new()
$raizPruebas = Join-Path ([System.IO.Path]::GetTempPath()) "IALocalPlantillaTests"
$carpeta = Join-Path $raizPruebas ("migracion-{0}" -f [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $carpeta -Force | Out-Null

function Nuevo-EstadoPrueba {
    [PSCustomObject]@{ versionEsquema = 3; versionInstalador = "prueba"; revisionCodigo = "prueba"; estadoGeneral = "sin_iniciar"; inicio = $null; ultimaActualizacion = (Get-Date).ToString("o"); ultimoPasoCompletado = $null; pasoFallido = $null; parametros = [PSCustomObject]@{ letraNVMe = "C"; carpetaBackup = ""; instalarDocker = $false; prepararRed = $false; configurarBackup = $true; instalarComfyUI = $true; instalarMonitor = $true }; pasos = [PSCustomObject]@{} }
}
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { $ok = [bool](& $Prueba); $detalle = if ($ok) { "Correcto" } else { "La condición devolvió falso" } }
    catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}
function Guardar-Ficticio([string]$Nombre, [object]$Valor) {
    $ruta = Join-Path $carpeta $Nombre
    $Valor | ConvertTo-Json -Depth 10 | Out-File -LiteralPath $ruta -Encoding utf8
    return $ruta
}
function Obtener-HashFicticio([string]$Ruta) {
    $flujo = [IO.File]::OpenRead($Ruta)
    try {
        $sha = [Security.Cryptography.SHA256]::Create()
        try { return ([BitConverter]::ToString($sha.ComputeHash($flujo))).Replace("-", "") }
        finally { $sha.Dispose() }
    } finally { $flujo.Dispose() }
}

Probar-Caso "Archivo ausente crea estado en memoria" {
    $ruta = Join-Path $carpeta "ausente.json"
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $r.Accion -eq "creado" -and $r.Estado.versionEsquema -eq 3 -and -not (Test-Path -LiteralPath $ruta)
}
Probar-Caso "Esquema 2 conserva avance y crea respaldo" {
    $ruta = Guardar-Ficticio "esquema2.json" ([PSCustomObject]@{ versionEsquema = 2; estadoGeneral = "interrumpido"; ultimoPasoCompletado = "06"; pasoFallido = "07"; parametros = [PSCustomObject]@{ letraNVMe = "D"; carpetaBackup = "X:\Respaldo" }; pasos = [PSCustomObject]@{ "06" = [PSCustomObject]@{ estado = "correcto"; motivo = "Qdrant sano"; codigo = "QDRANT_OK"; log = "qdrant.log" } } })
    $original = Get-Content -LiteralPath $ruta -Raw
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $persistido = Get-Content -LiteralPath $ruta -Raw | ConvertFrom-Json
    $r.Accion -eq "migrado" -and (Test-Path -LiteralPath $r.Respaldo) -and (Get-Content -LiteralPath $r.Respaldo -Raw) -eq $original -and $persistido.versionEsquema -eq 3 -and $persistido.ultimoPasoCompletado -eq "06" -and $persistido.parametros.letraNVMe -eq "D" -and $persistido.pasos."06".codigo -eq "QDRANT_OK" -and $persistido.pasos."06".nivelAlcanzado -eq "ninguno"
}
Probar-Caso "Estado incompleto recibe valores predeterminados" {
    $ruta = Guardar-Ficticio "incompleto.json" ([PSCustomObject]@{ versionEsquema = 1; pasos = [PSCustomObject]@{} })
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $r.Estado.parametros.letraNVMe -eq "C" -and $r.Estado.parametros.configurarBackup -eq $true -and $null -ne $r.Estado.pasos
}
Probar-Caso "Alias histórico se normaliza" {
    $ruta = Guardar-Ficticio "alias.json" ([PSCustomObject]@{ versionEsquema = 2; parametros = [PSCustomObject]@{}; pasos = [PSCustomObject]@{ "01" = [PSCustomObject]@{ estado = "ok" } } })
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $r.Estado.pasos."01".estado -eq "correcto" -and $r.Estado.pasos."01".codigo -eq "PASO_01_OK"
}
Probar-Caso "JSON corrupto se archiva y recupera" {
    $ruta = Join-Path $carpeta "corrupto.json"
    "{ esto no es json" | Out-File -LiteralPath $ruta -Encoding utf8
    $original = Get-Content -LiteralPath $ruta -Raw
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $nuevo = Get-Content -LiteralPath $ruta -Raw | ConvertFrom-Json
    $r.Accion -eq "recuperado_corrupto" -and (Get-Content -LiteralPath $r.Respaldo -Raw) -eq $original -and $nuevo.versionEsquema -eq 3
}
Probar-Caso "Esquema futuro permanece intacto" {
    $ruta = Guardar-Ficticio "futuro.json" ([PSCustomObject]@{ versionEsquema = 99; marcador = "NO_MODIFICAR" })
    $antes = Obtener-HashFicticio -Ruta $ruta
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $despues = Obtener-HashFicticio -Ruta $ruta
    $r.Accion -eq "incompatible" -and $null -eq $r.Estado -and $antes -eq $despues
}
Probar-Caso "Escritura atómica reemplaza JSON válido" {
    $ruta = Guardar-Ficticio "atomico.json" (Nuevo-EstadoPrueba)
    $estado = Nuevo-EstadoPrueba; $estado.estadoGeneral = "diagnosticado"
    Guardar-EstadoInstalacionAtomico -Estado $estado -Ruta $ruta
    $leido = Get-Content -LiteralPath $ruta -Raw | ConvertFrom-Json
    $leido.estadoGeneral -eq "diagnosticado" -and @(Get-ChildItem -LiteralPath $carpeta -Filter "atomico.json.tmp-*").Count -eq 0 -and @(Get-ChildItem -LiteralPath $carpeta -Filter "atomico.json.swap-*").Count -eq 0
}
Probar-Caso "Estado vigente completo no genera respaldo" {
    $ruta = Guardar-Ficticio "vigente.json" (Nuevo-EstadoPrueba)
    $r = Cargar-EstadoInstalacionRecuperable -Ruta $ruta -CrearEstadoNuevo { Nuevo-EstadoPrueba } -VersionInstalador "beta" -RevisionCodigo "abc"
    $r.Accion -eq "cargado" -and [string]::IsNullOrWhiteSpace([string]$r.Respaldo)
}

$marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
$rutaLog = Join-Path $CarpetaLogs "pruebas-migracion-estado-$marca.log"
$rutaJson = Join-Path $CarpetaLogs "pruebas-migracion-estado-$marca.json"
$correctas = @($resultados | Where-Object correcto).Count
$total = $resultados.Count
$informe = [PSCustomObject]@{ fecha = (Get-Date).ToString("o"); total = $total; correctas = $correctas; fallidas = $total - $correctas; resultados = @($resultados) }
@("=== Migración recuperable de estado ===", "Resultado: $correctas/$total") + @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle }) | Out-File -LiteralPath $rutaLog -Encoding utf8
$informe | ConvertTo-Json -Depth 8 | Out-File -LiteralPath $rutaJson -Encoding utf8
Write-Host "Migración de estado: $correctas/$total"
Write-Host "Log: $rutaLog"
Write-Host "JSON: $rutaJson"
$raizResuelta = [IO.Path]::GetFullPath($raizPruebas).TrimEnd('\') + '\'
$carpetaResuelta = [IO.Path]::GetFullPath($carpeta)
if ($carpetaResuelta.StartsWith($raizResuelta, [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $carpetaResuelta -Recurse -Force }
if ($correctas -ne $total) { exit 1 }
