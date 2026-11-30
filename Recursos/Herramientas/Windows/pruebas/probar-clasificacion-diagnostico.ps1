param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path (Split-Path $PSScriptRoot -Parent) "logs" }
$raizScripts = Split-Path $PSScriptRoot -Parent
. (Join-Path $raizScripts "modulos\clasificacion-diagnostico.ps1")
. (Join-Path $raizScripts "verificadores\_comun.ps1")
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
$resultados = [System.Collections.Generic.List[object]]::new()

function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { $ok = [bool](& $Prueba); $detalle = if ($ok) { "Correcto" } else { "La condición devolvió falso" } }
    catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}

$estados = @("correcto", "pendiente", "mal_configurado", "detenido", "desactualizado", "dañado", "bloqueado", "manual", "pospuesto", "fallido")
foreach ($estado in $estados) {
    Probar-Caso "Conserva estado $estado" {
        $entrada = Nuevo-ResultadoDiagnostico -Id "T" -Estado $estado -Codigo "CODIGO_T" -Motivo "detalle" -Accion "accion" -NivelAlcanzado "configuracion" -ReparableAutomaticamente $true -RequiereInteraccion ($estado -eq "manual")
        $salida = Normalizar-ResultadoDiagnostico -Resultado $entrada -Id "T"
        $salida.estado -eq $estado -and $salida.codigo -eq "CODIGO_T" -and $salida.nivelAlcanzado -eq "configuracion" -and $salida.reparableAutomaticamente
    }
}
Probar-Caso "Estado desconocido falla de forma segura" {
    $salida = Normalizar-ResultadoDiagnostico -Resultado ([PSCustomObject]@{ estado = "inventado" }) -Id "T"
    $salida.estado -eq "fallido" -and $salida.codigo -eq "VERIFICACION_ESTADO_INVALIDO"
}
Probar-Caso "Resultado nulo falla de forma segura" {
    $salida = Normalizar-ResultadoDiagnostico -Resultado $null -Id "T"
    $salida.estado -eq "fallido" -and $salida.codigo -eq "VERIFICACION_SIN_RESULTADO"
}
Probar-Caso "Mapa visual cubre categorías" {
    (Obtener-TipoVisualDiagnostico "mal_configurado") -eq "mal_configurado" -and
        (Obtener-TipoVisualDiagnostico "detenido") -eq "detenido" -and
        (Obtener-TipoVisualDiagnostico "manual") -eq "manual" -and
        (Obtener-TipoVisualDiagnostico "estado_invalido") -eq "reparar"
}
Probar-Caso "Exportador incluye clasificación y nivel" {
    $exportador = Get-Content -LiteralPath (Join-Path $raizScripts "exportar-diagnostico.ps1") -Raw
    $exportador -match 'nivelAlcanzado' -and $exportador -match 'requiereInteraccion' -and $exportador -match 'porEstado'
}
Probar-Caso "Ausencia total queda pendiente" {
    $r = Nuevo-ResultadoVerificacion -Id "T" -Modulo "Prueba" -Comprobaciones @(
        (Nueva-Comprobacion "Binario" "instalacion" $false "NO_DETECTADO" "ausente" "instalar")
    )
    $r.estado -eq "pendiente"
}
Probar-Caso "Instalación parcial queda dañada" {
    $r = Nuevo-ResultadoVerificacion -Id "T" -Modulo "Prueba" -Comprobaciones @(
        (Nueva-Comprobacion "Binario" "instalacion" $true "BINARIO" "presente" "ninguna"),
        (Nueva-Comprobacion "Archivo" "instalacion" $false "ARCHIVO_AUSENTE" "ausente" "reparar")
    )
    $r.estado -eq "dañado"
}
Probar-Caso "Configuración incorrecta conserva categoría" {
    $r = Nuevo-ResultadoVerificacion -Id "T" -Modulo "Prueba" -Comprobaciones @(
        (Nueva-Comprobacion "Binario" "instalacion" $true "BINARIO" "presente" "ninguna"),
        (Nueva-Comprobacion "Config" "configuracion" $false "CONFIG" "incorrecta" "configurar")
    )
    $r.estado -eq "mal_configurado" -and $r.nivelAlcanzado -eq "instalacion"
}
Probar-Caso "Servicio sin respuesta queda detenido" {
    $r = Nuevo-ResultadoVerificacion -Id "T" -Modulo "Prueba" -Comprobaciones @(
        (Nueva-Comprobacion "Binario" "instalacion" $true "BINARIO" "presente" "ninguna"),
        (Nueva-Comprobacion "Config" "configuracion" $true "CONFIG" "correcta" "ninguna"),
        (Nueva-Comprobacion "API" "funcionamiento" $false "API" "sin respuesta" "iniciar")
    )
    $r.estado -eq "detenido" -and $r.nivelAlcanzado -eq "configuracion"
}
Probar-Caso "Interacción humana queda manual" {
    $r = Nuevo-ResultadoVerificacion -Id "T" -Modulo "Prueba" -Comprobaciones @(
        (Nueva-Comprobacion -Nombre "Login" -Nivel "configuracion" -Correcto $false -Codigo "LOGIN" -Detalle "pendiente" -Accion "autenticar" -RequiereInteraccion $true)
    )
    $r.estado -eq "manual" -and $r.requiereInteraccion
}
Probar-Caso "Estado explícito prevalece" {
    $r = Nuevo-ResultadoVerificacion -Id "T" -Modulo "Prueba" -Comprobaciones @(
        (Nueva-Comprobacion -Nombre "Versión" -Nivel "instalacion" -Correcto $false -Codigo "VERSION" -Detalle "antigua" -Accion "actualizar" -EstadoFallo "desactualizado")
    )
    $r.estado -eq "desactualizado"
}

$marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
$rutaLog = Join-Path $CarpetaLogs "pruebas-clasificacion-diagnostico-$marca.log"
$rutaJson = Join-Path $CarpetaLogs "pruebas-clasificacion-diagnostico-$marca.json"
$correctas = @($resultados | Where-Object correcto).Count
$total = $resultados.Count
$informe = [PSCustomObject]@{ fecha = (Get-Date).ToString("o"); total = $total; correctas = $correctas; fallidas = $total - $correctas; resultados = @($resultados) }
@("=== Clasificación diagnóstica ===", "Resultado: $correctas/$total") + @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle }) | Out-File -LiteralPath $rutaLog -Encoding utf8
$informe | ConvertTo-Json -Depth 8 | Out-File -LiteralPath $rutaJson -Encoding utf8
Write-Host "Clasificación diagnóstica: $correctas/$total"
Write-Host "Log: $rutaLog"
Write-Host "JSON: $rutaJson"
if ($correctas -ne $total) { exit 1 }
