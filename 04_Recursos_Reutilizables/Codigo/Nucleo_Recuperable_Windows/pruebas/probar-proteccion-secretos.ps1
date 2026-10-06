param(
    [string]$CarpetaLogs = ""
)

$ErrorActionPreference = "Stop"
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path (Split-Path $PSScriptRoot -Parent) "logs" }
$raizScripts = Split-Path $PSScriptRoot -Parent
. (Join-Path $raizScripts "modulos\proteccion-secretos.ps1")

New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
$resultados = [System.Collections.Generic.List[object]]::new()

function Probar-Caso {
    param([string]$Nombre, [scriptblock]$Prueba)
    try {
        $correcto = [bool](& $Prueba)
        $detalle = if ($correcto) { "Correcto" } else { "La condición devolvió falso" }
    } catch {
        $correcto = $false
        $detalle = $_.Exception.Message
    }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $correcto; detalle = $detalle })
}

$jwt = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJwcnVlYmEifQ.firmaSecreta123456789"
$tskey = "tskey-auth-pruebaSecreta123456789"
$gh = "github_pat_pruebaSecreta123456789"
$openai = "sk-pruebaSecreta123456789"

Probar-Caso "Bearer" { (Proteger-TextoSensible "Authorization: Bearer secreto-123") -eq "Authorization: Bearer [REDACTADO]" }
Probar-Caso "JWT o token Cloudflare" { (Proteger-TextoSensible "token=$jwt") -notmatch [regex]::Escape($jwt) }
Probar-Caso "Prefijos conocidos" {
    $salida = Proteger-TextoSensible "$tskey $gh $openai"
    $salida -notmatch "pruebaSecreta" -and ([regex]::Matches($salida, '\[REDACTADO\]').Count -eq 3)
}
Probar-Caso "Parámetros y campos" {
    $salida = Proteger-TextoSensible '--token abc123 password="clave123" https://local/?api_key=valor123'
    $salida -notmatch 'abc123|clave123|valor123' -and $salida -match '\[REDACTADO\]'
}
Probar-Caso "Objeto recursivo" {
    $objeto = Proteger-ObjetoSensible ([ordered]@{ token = "oculto"; anidado = @{ password = "clave"; cantidad = 4 }; activo = $true })
    $objeto.token -eq "[REDACTADO]" -and $objeto.anidado.password -eq "[REDACTADO]" -and $objeto.anidado.cantidad -eq 4 -and $objeto.activo
}
Probar-Caso "Texto legítimo" {
    (Proteger-TextoSensible "tokens de entrada: 1234; modelo qwen2.5-coder:7b") -eq "tokens de entrada: 1234; modelo qwen2.5-coder:7b"
}
Probar-Caso "Integración de límites persistentes" {
    $motor = Get-Content -LiteralPath (Join-Path $raizScripts "motor-instalacion.ps1") -Raw
    $estado = Get-Content -LiteralPath (Join-Path $raizScripts "modulos\estado-instalacion.ps1") -Raw
    $exportador = Get-Content -LiteralPath (Join-Path $raizScripts "exportar-diagnostico.ps1") -Raw
    $recuperacion = Get-Content -LiteralPath (Join-Path $raizScripts "modulos\recuperacion-interfaz.ps1") -Raw
    $motor -match 'Proteger-TextoSensible' -and $motor -match 'Proteger-ObjetoSensible' -and
        $estado -match 'Guardar-EstadoInstalacionAtomico' -and $estado -match 'estadoSeguro = if \(Get-Command Proteger-ObjetoSensible' -and
        $exportador -match 'Proteger-TextoSensible' -and $recuperacion -match 'mensajeSeguro'
}
Probar-Caso "Persistencia sin canario" {
    $canario = "tskey-auth-NUNCA_DEBE_QUEDAR_123456"
    $temporal = Join-Path ([System.IO.Path]::GetTempPath()) ("ia-local-secretos-{0}.log" -f [guid]::NewGuid().ToString("N"))
    try {
        Proteger-TextoSensible "salida externa: $canario" | Out-File -LiteralPath $temporal -Encoding utf8
        $contenido = Get-Content -LiteralPath $temporal -Raw
        $contenido -notmatch [regex]::Escape($canario) -and $contenido -match '\[REDACTADO\]'
    } finally { Remove-Item -LiteralPath $temporal -Force -ErrorAction SilentlyContinue }
}
Probar-Caso "Motor censura salida antes de eventos y log" {
    $carpetaTemporal = Join-Path ([System.IO.Path]::GetTempPath()) ("IALocalPlantillaTests\secretos-{0}" -f [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Path $carpetaTemporal -Force | Out-Null
    try {
        $canarioMotor = "tskey-auth-MOTOR_SECRETO_123456789"
        $scriptHijo = Join-Path $carpetaTemporal "hijo.ps1"
        $plan = Join-Path $carpetaTemporal "plan.json"
        $eventos = Join-Path $carpetaTemporal "eventos.jsonl"
        $logsMotor = Join-Path $carpetaTemporal "logs"
        'param([string]$Token); @("token recibido: $Token", "Authorization: Bearer $Token") | Write-Output' | Set-Content -LiteralPath $scriptHijo -Encoding UTF8
        ([PSCustomObject]@{ id = "T1"; nombre = "Canario"; script = $scriptHijo; parametros = @{ Token = $canarioMotor }; dependencias = @() } | ConvertTo-Json -Depth 6) | Set-Content -LiteralPath $plan -Encoding UTF8
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $raizScripts "motor-instalacion.ps1") -PlanJson $plan -RutaEventos $eventos -CarpetaLogs $logsMotor
        $codigoMotor = $LASTEXITCODE
        $persistido = (Get-Content -LiteralPath $eventos -Raw) + (Get-Content -LiteralPath (Get-ChildItem -LiteralPath $logsMotor -Filter "paso-T1-*.log" | Select-Object -First 1).FullName -Raw)
        $codigoMotor -eq 0 -and $persistido -notmatch [regex]::Escape($canarioMotor) -and $persistido -match '\[REDACTADO\]'
    } finally {
        if ($carpetaTemporal -like (Join-Path ([System.IO.Path]::GetTempPath()) "IALocalPlantillaTests\secretos-*")) {
            Remove-Item -LiteralPath $carpetaTemporal -Recurse -Force -ErrorAction SilentlyContinue
        }
    }
}

$marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
$rutaLog = Join-Path $CarpetaLogs "pruebas-proteccion-secretos-$marca.log"
$rutaJson = Join-Path $CarpetaLogs "pruebas-proteccion-secretos-$marca.json"
$correctas = @($resultados | Where-Object correcto).Count
$total = $resultados.Count
$resumen = [PSCustomObject]@{ fecha = (Get-Date).ToString("o"); total = $total; correctas = $correctas; fallidas = $total - $correctas; resultados = @($resultados) }
@("=== Protección de secretos ===", "Resultado: $correctas/$total") + @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle }) | Out-File -LiteralPath $rutaLog -Encoding utf8
$resumen | ConvertTo-Json -Depth 8 | Out-File -LiteralPath $rutaJson -Encoding utf8
Write-Host "Protección de secretos: $correctas/$total"
Write-Host "Log: $rutaLog"
Write-Host "JSON: $rutaJson"
if ($correctas -ne $total) { exit 1 }
