param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path (Split-Path $PSScriptRoot -Parent) "logs" }
$scripts = Split-Path $PSScriptRoot -Parent
. (Join-Path $scripts "modulos\proteccion-secretos.ps1")
. (Join-Path $scripts "modulos\estado-instalacion.ps1")
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
$resultados = [System.Collections.Generic.List[object]]::new()
$baseTemporal = Join-Path ([IO.Path]::GetTempPath()) "IALocalPlantillaTests"
$carpeta = Join-Path $baseTemporal ("flujo-integral-{0}" -f [guid]::NewGuid().ToString("N"))
$logsMotor = Join-Path $carpeta "logs-motor"
New-Item -ItemType Directory -Path $logsMotor -Force | Out-Null
# El motor simulado no ejecuta el script del paso, pero exige que exista.
$scriptSimulado = Join-Path $carpeta "paso-simulado.ps1"
"# Los planes simulados apuntan aquí; el motor no lo ejecuta." | Out-File -LiteralPath $scriptSimulado -Encoding utf8
$rutaEstado = Join-Path $carpeta "install-state.json"

function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { & $Prueba; $ok = $true; $detalle = "Correcto" } catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}
function Nuevo-EstadoBase {
    [PSCustomObject]@{ versionEsquema = 3; versionInstalador = "simulada"; revisionCodigo = "simulada"; estadoGeneral = "sin_iniciar"; inicio = $null; ultimaActualizacion = (Get-Date).ToString("o"); ultimoPasoCompletado = $null; pasoFallido = $null; parametros = [PSCustomObject]@{ letraNVMe = "C"; carpetaBackup = ""; instalarDocker = $false; prepararRed = $false; configurarBackup = $true; instalarComfyUI = $true; instalarMonitor = $true }; pasos = [PSCustomObject]@{} }
}
function Ejecutar-PlanSimulado([string]$Nombre, [object[]]$Plan, [string]$RutaDetencion = "") {
    $rutaPlan = Join-Path $carpeta "$Nombre-plan.json"
    $rutaEventos = Join-Path $carpeta "$Nombre-eventos.jsonl"
    ConvertTo-Json -InputObject @($Plan) -Depth 8 | Out-File -LiteralPath $rutaPlan -Encoding utf8
    $argumentos = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", (Join-Path $scripts "motor-instalacion.ps1"), "-PlanJson", $rutaPlan, "-RutaEventos", $rutaEventos, "-CarpetaLogs", $logsMotor, "-Simular")
    if ($RutaDetencion) { $argumentos += @("-RutaSolicitudDetencion", $RutaDetencion) }
    & powershell.exe @argumentos
    $codigo = $LASTEXITCODE
    $eventos = @()
    if (Test-Path -LiteralPath $rutaEventos) { $eventos = @(Get-Content -LiteralPath $rutaEventos | ForEach-Object { $_ | ConvertFrom-Json }) }
    return [PSCustomObject]@{ codigo = $codigo; eventos = $eventos; rutaEventos = $rutaEventos }
}
function Aplicar-EventosEstado([object]$Estado, [object[]]$Eventos) {
    foreach ($evento in $Eventos) {
        $id = [string]$evento.id
        if ([string]::IsNullOrWhiteSpace($id)) { continue }
        $dato = $null
        switch ([string]$evento.tipo) {
            "paso_completado" { $dato = [PSCustomObject]@{ estado = "correcto"; fecha = $evento.fecha; codigo = "PASO_${id}_OK"; motivo = $evento.mensaje; accionRecomendada = "Ninguna"; reparableAutomaticamente = $false; nivelAlcanzado = "funcionamiento"; requiereInteraccion = $false; log = [string]$evento.datos.log }; $Estado.ultimoPasoCompletado = $id }
            "paso_fallido" { $dato = [PSCustomObject]@{ estado = "fallido"; fecha = $evento.fecha; codigo = "PASO_${id}_FALLO"; motivo = $evento.mensaje; accionRecomendada = "Reintentar después de revisar la evidencia"; reparableAutomaticamente = $true; nivelAlcanzado = "ninguno"; requiereInteraccion = $false; log = [string]$evento.datos.log }; $Estado.pasoFallido = $id }
            "paso_bloqueado" { $dato = [PSCustomObject]@{ estado = "bloqueado"; fecha = $evento.fecha; codigo = "PASO_${id}_BLOQUEADO"; motivo = $evento.mensaje; accionRecomendada = "Resolver la dependencia"; reparableAutomaticamente = $false; nivelAlcanzado = "ninguno"; requiereInteraccion = $false; log = "" } }
        }
        if ($null -ne $dato) { $Estado.pasos | Add-Member -NotePropertyName $id -NotePropertyValue $dato -Force }
    }
    $Estado.ultimaActualizacion = (Get-Date).ToString("o")
    Guardar-EstadoInstalacionAtomico -Estado $Estado -Ruta $rutaEstado
}

try {
    $estadoAntiguo = [PSCustomObject]@{ versionEsquema = 2; estadoGeneral = "interrumpido"; parametros = [PSCustomObject]@{ letraNVMe = "C" }; pasos = [PSCustomObject]@{ "00" = [PSCustomObject]@{ estado = "ok"; motivo = "Base ya comprobada" } } }
    $estadoAntiguo | ConvertTo-Json -Depth 8 | Out-File -LiteralPath $rutaEstado -Encoding utf8
    $cargaInicial = Cargar-EstadoInstalacionRecuperable -Ruta $rutaEstado -CrearEstadoNuevo { Nuevo-EstadoBase } -VersionInstalador "simulada" -RevisionCodigo "simulada"
    $estado = $cargaInicial.Estado

    Probar-Caso "Migra estado antiguo antes de iniciar" {
        Exigir ($cargaInicial.Accion -eq "migrado") "No se registró la migración inicial"
        Exigir (Test-Path -LiteralPath $cargaInicial.Respaldo) "No se conservó el respaldo del esquema 2"
        Exigir ($estado.versionEsquema -eq 3 -and $estado.pasos."00".estado -eq "correcto") "No se conservó el paso histórico"
    }

    $pasosIniciales = @(
        [PSCustomObject]@{ id = "A"; nombre = "Base"; script = $scriptSimulado; parametros = @{}; dependencias = @(); codigoSalidaSimulado = 0 },
        [PSCustomObject]@{ id = "B"; nombre = "Servicio"; script = $scriptSimulado; parametros = @{}; dependencias = @("A"); codigoSalidaSimulado = 0 },
        [PSCustomObject]@{ id = "D"; nombre = "Rama independiente"; script = $scriptSimulado; parametros = @{}; dependencias = @(); codigoSalidaSimulado = 0 }
    )
    $detencion = Join-Path $carpeta "detener.solicitud"
    "detener" | Out-File -LiteralPath $detencion -Encoding utf8
    $fase1 = Ejecutar-PlanSimulado "fase1" $pasosIniciales $detencion
    Aplicar-EventosEstado $estado $fase1.eventos

    Probar-Caso "La simulación rechaza un script que no existe, como la ejecución real" {
        $malEscrito = @([PSCustomObject]@{ id = "X"; nombre = "Script mal escrito"; script = (Join-Path $carpeta "no-existe.ps1"); parametros = @{}; dependencias = @(); codigoSalidaSimulado = 0 })
        $resultado = Ejecutar-PlanSimulado "script-ausente" $malEscrito
        Exigir ($resultado.codigo -eq 1) "Un plan simulado con un script inexistente debía terminar parcial (código 1), terminó $($resultado.codigo)"
        $fallo = @($resultado.eventos | Where-Object { $_.tipo -eq "paso_fallido" -and $_.id -eq "X" })
        Exigir ($fallo.Count -eq 1) "El paso con el script inexistente debía quedar fallido"
        $textos = @($resultado.eventos | Where-Object { $_.tipo -eq "salida" } | ForEach-Object { [string]$_.mensaje }) -join " "
        Exigir ($textos -match "No existe el script del paso") "El motivo del fallo debía nombrar el script inexistente: $textos"
    }

    Probar-Caso "Detención segura ocurre después del primer paso" {
        Exigir ($fase1.codigo -eq 2) "El motor no devolvió el código 2 de detención"
        Exigir (@($fase1.eventos | Where-Object tipo -eq "paso_completado").Count -eq 1) "La detención no respetó exactamente un paso completado"
        Exigir (-not @($fase1.eventos | Where-Object id -eq "B")) "Se inició B después de solicitar detención"
    }

    $reapertura1 = Cargar-EstadoInstalacionRecuperable -Ruta $rutaEstado -CrearEstadoNuevo { Nuevo-EstadoBase } -VersionInstalador "simulada" -RevisionCodigo "simulada"
    $estado = $reapertura1.Estado
    Probar-Caso "Primera reapertura conserva avance" {
        Exigir ($reapertura1.Accion -eq "cargado") "El estado vigente no se cargó directamente"
        Exigir ($estado.pasos.A.estado -eq "correcto") "El paso A no sobrevivió la reapertura"
    }

    $fase2 = Ejecutar-PlanSimulado "fase2" @(
        [PSCustomObject]@{ id = "B"; nombre = "Servicio"; script = $scriptSimulado; parametros = @{}; dependencias = @(); codigoSalidaSimulado = 7 },
        [PSCustomObject]@{ id = "C"; nombre = "Dependiente"; script = $scriptSimulado; parametros = @{}; dependencias = @("B"); codigoSalidaSimulado = 0 },
        [PSCustomObject]@{ id = "D"; nombre = "Rama independiente"; script = $scriptSimulado; parametros = @{}; dependencias = @(); codigoSalidaSimulado = 0 }
    )
    Aplicar-EventosEstado $estado $fase2.eventos
    Probar-Caso "Fallo bloquea dependiente y deja avanzar rama independiente" {
        Exigir ($fase2.codigo -eq 1) "El plan parcial no terminó con código 1"
        Exigir (@($fase2.eventos | Where-Object { $_.tipo -eq "paso_fallido" -and $_.id -eq "B" }).Count -eq 1) "B no quedó fallido"
        Exigir (@($fase2.eventos | Where-Object { $_.tipo -eq "paso_bloqueado" -and $_.id -eq "C" }).Count -eq 1) "C no quedó bloqueado"
        Exigir (@($fase2.eventos | Where-Object { $_.tipo -eq "paso_completado" -and $_.id -eq "D" }).Count -eq 1) "D no continuó de forma independiente"
    }

    $estado = (Cargar-EstadoInstalacionRecuperable -Ruta $rutaEstado -CrearEstadoNuevo { Nuevo-EstadoBase } -VersionInstalador "simulada" -RevisionCodigo "simulada").Estado
    Probar-Caso "Segunda reapertura distingue fallo, bloqueo y correctos" {
        Exigir ($estado.pasos.A.estado -eq "correcto" -and $estado.pasos.B.estado -eq "fallido" -and $estado.pasos.C.estado -eq "bloqueado" -and $estado.pasos.D.estado -eq "correcto") "La clasificación persistida no coincide con los eventos"
    }

    $fechaA = $estado.pasos.A.fecha; $fechaD = $estado.pasos.D.fecha
    $fase3 = Ejecutar-PlanSimulado "fase3" @(
        [PSCustomObject]@{ id = "B"; nombre = "Servicio"; script = $scriptSimulado; parametros = @{}; dependencias = @(); codigoSalidaSimulado = 0 },
        [PSCustomObject]@{ id = "C"; nombre = "Dependiente"; script = $scriptSimulado; parametros = @{}; dependencias = @("B"); codigoSalidaSimulado = 0 }
    )
    Aplicar-EventosEstado $estado $fase3.eventos
    Probar-Caso "Reanudación ejecuta solo los pasos pendientes" {
        Exigir ($fase3.codigo -eq 0) "La reanudación no terminó completa"
        Exigir (@($fase3.eventos | Where-Object { $_.id -in @("A", "D") }).Count -eq 0) "La reanudación repitió un paso sano"
        Exigir ($estado.pasos.A.fecha -eq $fechaA -and $estado.pasos.D.fecha -eq $fechaD) "Cambió evidencia de pasos omitidos"
        Exigir ($estado.pasos.B.estado -eq "correcto" -and $estado.pasos.C.estado -eq "correcto") "Los pendientes no quedaron correctos"
    }

    $estadoFinal = (Cargar-EstadoInstalacionRecuperable -Ruta $rutaEstado -CrearEstadoNuevo { Nuevo-EstadoBase } -VersionInstalador "simulada" -RevisionCodigo "simulada").Estado
    $carpetaInforme = Join-Path $carpeta "informe"
    $salidaInforme = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $scripts "exportar-diagnostico.ps1") -RutaEstado $rutaEstado -CarpetaSalida $carpetaInforme
    Probar-Caso "Cierre final conserva historia y exporta informe" {
        $jsonInforme = Get-Content -LiteralPath (Get-ChildItem -LiteralPath $carpetaInforme -Filter "*.json" | Select-Object -First 1).FullName -Raw | ConvertFrom-Json
        Exigir ($LASTEXITCODE -eq 0) "El exportador terminó con error"
        Exigir ($estadoFinal.pasos.A.estado -eq "correcto" -and $estadoFinal.pasos.B.estado -eq "correcto" -and $estadoFinal.pasos.C.estado -eq "correcto" -and $estadoFinal.pasos.D.estado -eq "correcto") "El cierre no quedó consistente"
        Exigir ($jsonInforme.resumen.porEstado.correcto -ge 5) "El informe no contó todos los estados correctos"
        Exigir (@(Get-ChildItem -LiteralPath $carpetaInforme -Filter "*.html").Count -eq 1) "No se generó el HTML final"
    }
} finally {
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $rutaLog = Join-Path $CarpetaLogs "pruebas-flujo-integral-$marca.log"
    $rutaJson = Join-Path $CarpetaLogs "pruebas-flujo-integral-$marca.json"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $informeFinal = [PSCustomObject]@{ fecha = (Get-Date).ToString("o"); total = $total; correctas = $correctas; fallidas = $total - $correctas; resultados = @($resultados) }
    @("=== Flujo integral simulado ===", "Resultado: $correctas/$total") + @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle }) | Out-File -LiteralPath $rutaLog -Encoding utf8
    $informeFinal | ConvertTo-Json -Depth 8 | Out-File -LiteralPath $rutaJson -Encoding utf8
    Write-Host "Flujo integral simulado: $correctas/$total"
    Write-Host "Log: $rutaLog"
    Write-Host "JSON: $rutaJson"
    $baseResuelta = [IO.Path]::GetFullPath($baseTemporal).TrimEnd('\') + '\'
    $carpetaResuelta = [IO.Path]::GetFullPath($carpeta)
    if ($carpetaResuelta.StartsWith($baseResuelta, [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $carpetaResuelta -Recurse -Force }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
