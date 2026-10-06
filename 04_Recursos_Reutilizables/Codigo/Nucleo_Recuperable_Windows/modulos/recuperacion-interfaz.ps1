Set-StrictMode -Version 2.0

. "$PSScriptRoot\proteccion-secretos.ps1"

function Probar-ProcesoInterfazActivo {
    param([AllowNull()][object]$Proceso)
    if ($null -eq $Proceso) { return $false }
    try { return -not [bool]$Proceso.HasExited } catch { return $true }
}

function Obtener-PoliticaRecuperacionInterfaz {
    param([bool]$InstalacionEnCurso, [AllowEmptyCollection()][object[]]$Procesos = @())

    $activos = [System.Collections.Generic.List[string]]::new()
    if ($InstalacionEnCurso) { $activos.Add("instalación") }
    foreach ($entrada in @($Procesos)) {
        if ($null -eq $entrada) { continue }
        if (Probar-ProcesoInterfazActivo -Proceso $entrada.Proceso) { $activos.Add([string]$entrada.Nombre) }
    }
    $hayActividad = $activos.Count -gt 0
    return [PSCustomObject]@{
        hayOperacionCritica = $hayActividad
        operaciones = @($activos)
        puedeRestaurarControles = -not $hayActividad
        permitirCerrar = -not $hayActividad
        mensaje = if ($hayActividad) {
            "La interfaz registró un error, pero continúa una operación crítica: $($activos -join ', '). Se mantienen los bloqueos de seguridad."
        } else {
            "La interfaz registró un error y volvió a un estado seguro. Podés diagnosticar o reintentar la acción."
        }
    }
}

function Guardar-IncidenciaInterfaz {
    param(
        [Parameter(Mandatory = $true)][string]$CarpetaLogs,
        [Parameter(Mandatory = $true)][System.Exception]$Excepcion,
        [Parameter(Mandatory = $true)][object]$Politica,
        [string]$Origen = "Dispatcher"
    )

    New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $rutaLog = Join-Path $CarpetaLogs "error-interfaz-$marca.log"
    $rutaJson = Join-Path $CarpetaLogs "error-interfaz-$marca.json"
    $mensajeSeguro = Proteger-TextoSensible $Excepcion.Message
    $datos = [PSCustomObject]@{
        esquema = 1; fecha = (Get-Date).ToString("o"); origen = $Origen
        tipo = $Excepcion.GetType().FullName; mensaje = $mensajeSeguro
        operacionCriticaActiva = [bool]$Politica.hayOperacionCritica
        operaciones = @($Politica.operaciones)
        controlesRestaurados = [bool]$Politica.puedeRestaurarControles
        accion = [string]$Politica.mensaje; log = $rutaLog
    }
    @(
        "=== Incidencia de interfaz ==="; "Fecha: $($datos.fecha)"; "Origen: $Origen"
        "Tipo: $($datos.tipo)"; "Mensaje: $($datos.mensaje)"
        "Operación crítica activa: $($datos.operacionCriticaActiva)"
        "Operaciones: $($datos.operaciones -join ', ')"
        "Controles restaurados: $($datos.controlesRestaurados)"; "Acción: $($datos.accion)"
    ) | Out-File -LiteralPath $rutaLog -Encoding utf8
    $temporal = "$rutaJson.tmp"
    $datos | ConvertTo-Json -Depth 5 | Out-File -LiteralPath $temporal -Encoding utf8
    Move-Item -LiteralPath $temporal -Destination $rutaJson -Force
    return [PSCustomObject]@{ Log = $rutaLog; Json = $rutaJson; Datos = $datos }
}
