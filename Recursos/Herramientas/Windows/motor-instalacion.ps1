<#
.SINOPSIS
  Ejecuta un plan de instalación fuera del proceso WPF y publica eventos JSONL. Permite
  solicitar una detención segura, que se aplica únicamente después de terminar el paso actual.

.NOTAS
  -PlanJson contiene una lista de pasos con id, nombre, script y parametros.
  -Simular no ejecuta scripts ni cambia el sistema; se usa para probar el protocolo del motor. Exige que el script de cada paso exista.
  Un parámetro con valor vacío no se pasa al paso.
#>

param(
    [Parameter(Mandatory = $true)][string]$PlanJson,
    [Parameter(Mandatory = $true)][string]$RutaEventos,
    [Parameter(Mandatory = $true)][string]$CarpetaLogs,
    [string]$RutaSolicitudDetencion = "",
    [string]$PrefijoConfirmacion = "",
    [int]$EsperaConfirmacionSegundos = 180,
    [string]$RutaRegistradorPropiedad = "",
    [switch]$Simular
)

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\modulos\proteccion-secretos.ps1"

function Emitir-Evento {
    param(
        [string]$Tipo,
        [string]$Id = "",
        [string]$Mensaje = "",
        [hashtable]$Datos = @{}
    )
    $Mensaje = Proteger-TextoSensible $Mensaje
    $Datos = Proteger-ObjetoSensible $Datos
    $evento = [ordered]@{
        fecha   = (Get-Date).ToString("o")
        tipo    = $Tipo
        id      = $Id
        mensaje = $Mensaje
        datos   = $Datos
    }
    ($evento | ConvertTo-Json -Compress -Depth 8) | Out-File -LiteralPath $RutaEventos -Encoding utf8 -Append
}

function Obtener-EntornoMotor {
    # Datos del equipo y del proceso que explican un fallo ajeno al paso: versión de PowerShell, usuario, permisos, cultura.
    $elevado = $false
    try { $elevado = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator) } catch { $elevado = $false }
    $sistema = ""
    try { $sistema = [string][System.Environment]::OSVersion.VersionString } catch { $sistema = "" }
    return [ordered]@{
        powershell = [string]$PSVersionTable.PSVersion
        sistema    = $sistema
        arquitectura = [string]$env:PROCESSOR_ARCHITECTURE
        usuario    = [string]$env:USERNAME
        equipo     = [string]$env:COMPUTERNAME
        elevado    = $elevado
        cultura    = [string](Get-Culture).Name
        pagina     = [string][Console]::OutputEncoding.CodePage
        directorio = [string](Get-Location).Path
    }
}

function Convertir-Hashtable {
    param([object]$Objeto)
    $tabla = @{}
    if ($null -eq $Objeto) { return $tabla }
    foreach ($propiedad in $Objeto.PSObject.Properties) { $tabla[$propiedad.Name] = $propiedad.Value }
    return $tabla
}

if (-not (Test-Path -LiteralPath $CarpetaLogs)) {
    New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
}
$carpetaEventos = Split-Path -Parent $RutaEventos
if ($carpetaEventos -and -not (Test-Path -LiteralPath $carpetaEventos)) {
    New-Item -ItemType Directory -Path $carpetaEventos -Force | Out-Null
}

$planConvertido = Get-Content -LiteralPath $PlanJson -Raw | ConvertFrom-Json
$plan = @()
foreach ($elementoPlan in $planConvertido) { $plan += $elementoPlan }
$idEjecucion = "instalacion-$(Get-Date -Format 'yyyyMMdd-HHmmss')-$PID"
$registradorPropiedad = if ($RutaRegistradorPropiedad) { $RutaRegistradorPropiedad } else { Join-Path $PSScriptRoot "registrar-propiedad.ps1" }
$registradorPropiedadDisponible = Test-Path -LiteralPath $registradorPropiedad -PathType Leaf
$entornoMotor = Obtener-EntornoMotor
$cronometroMotor = [System.Diagnostics.Stopwatch]::StartNew()
Emitir-Evento -Tipo "motor_iniciado" -Mensaje "Motor iniciado" -Datos @{ total = $plan.Count; simulado = [bool]$Simular; ejecucion = $idEjecucion; entorno = $entornoMotor; plan = @($plan | ForEach-Object { [string]$_.id }) }

$completados = 0
$procesados = 0
$fallos = 0
$bloqueados = 0
$estadosPasos = @{}
foreach ($paso in $plan) {
    $id = [string]$paso.id
    $nombre = [string]$paso.nombre
    $dependencias = @($paso.dependencias | Where-Object { -not [string]::IsNullOrWhiteSpace([string]$_) })
    $dependenciasBloqueantes = @($dependencias | Where-Object { $estadosPasos[[string]$_] -ne "correcto" })
    if ($dependenciasBloqueantes.Count -gt 0) {
        $procesados++
        $bloqueados++
        $estadosPasos[$id] = "bloqueado"
        $motivoBloqueo = "Bloqueado por pasos no correctos: $($dependenciasBloqueantes -join ', ')"
        Emitir-Evento -Tipo "paso_bloqueado" -Id $id -Mensaje $motivoBloqueo -Datos @{ dependencias = $dependenciasBloqueantes; procesados = $procesados; completados = $completados; total = $plan.Count }
        continue
    }
    $rutaLog = Join-Path $CarpetaLogs ("paso-{0}-{1}.log" -f $id, (Get-Date -Format "yyyyMMdd-HHmmss"))
    Emitir-Evento -Tipo "paso_iniciado" -Id $id -Mensaje $nombre -Datos @{ log = $rutaLog }

    # El log se escribe línea a línea: si el paso se cuelga o el proceso muere, queda lo que alcanzó a decir.
    $cronometroPaso = [System.Diagnostics.Stopwatch]::StartNew()
    $inicioPaso = Get-Date
    $parametrosTexto = ""
    if (-not $Simular -and $paso.parametros) {
        $parametrosTexto = (($paso.parametros.PSObject.Properties | ForEach-Object { "-{0} {1}" -f $_.Name, $_.Value }) -join " ")
    }
    $cabeceraLog = @(
        ">>> Paso ${id}: $nombre",
        "Inicio: $($inicioPaso.ToString('o'))",
        "Ejecución: $idEjecucion | PowerShell $($entornoMotor.powershell) | $($entornoMotor.sistema) | usuario $($entornoMotor.usuario) | administrador: $(if ($entornoMotor.elevado) { 'sí' } else { 'no' }) | cultura $($entornoMotor.cultura)",
        "Script: $([string]$paso.script)",
        "Parámetros: $parametrosTexto",
        ""
    ) | ForEach-Object { Proteger-TextoSensible ([string]$_) }
    $cabeceraLog | Out-File -LiteralPath $rutaLog -Encoding utf8

    $salida = [System.Collections.Generic.List[string]]::new()
    $codigoSalida = 0
    try {
        if ($Simular) {
            # La simulación no ejecuta el script, pero sí exige que exista: un plan con el nombre mal escrito no debe pasar como correcto.
            $rutaScriptSimulado = [string]$paso.script
            if (-not (Test-Path -LiteralPath $rutaScriptSimulado -PathType Leaf)) { throw "No existe el script del paso: $rutaScriptSimulado" }
            foreach ($indice in 1..3) {
                $linea = "Simulación $id — avance $indice/3"
                $salida.Add($linea)
                Emitir-Evento -Tipo "salida" -Id $id -Mensaje $linea
                ("[{0}] {1}" -f (Get-Date).ToString("HH:mm:ss.fff"), $linea) | Out-File -LiteralPath $rutaLog -Encoding utf8 -Append
                Start-Sleep -Milliseconds 150
            }
            $propiedadCodigoSimulado = $paso.PSObject.Properties["codigoSalidaSimulado"]
            if ($null -ne $propiedadCodigoSimulado) {
                $codigoSalida = [int]$propiedadCodigoSimulado.Value
                Emitir-Evento -Tipo "salida" -Id $id -Mensaje "Resultado simulado configurado: código $codigoSalida"
            }
        } else {
            $rutaScript = [string]$paso.script
            if (-not (Test-Path -LiteralPath $rutaScript -PathType Leaf)) { throw "No existe el script del paso: $rutaScript" }
            $parametros = Convertir-Hashtable $paso.parametros
            try {
                $letraPropiedad = if ($parametros.ContainsKey("LetraNVMe")) { [string]$parametros.LetraNVMe } else { "C" }
                if ($registradorPropiedadDisponible) {
                    & $registradorPropiedad -Momento Antes -Id $id -Ejecucion $idEjecucion -LetraNVMe $letraPropiedad
                    Emitir-Evento -Tipo "propiedad_capturada" -Id $id -Mensaje "Estado anterior de recursos registrado"
                }
            } catch { Emitir-Evento -Tipo "salida" -Id $id -Mensaje "AVISO: no se pudo capturar propiedad antes del paso: $($_.Exception.Message)" }
            # Cada paso corre en su propio powershell.exe: un `exit` dentro del paso no puede
            # cerrar el motor y el código de salida pertenece realmente a ese paso.
            $argumentosProceso = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $rutaScript)
            $parametrosVacios = @()
            foreach ($nombreParametro in $parametros.Keys) {
                $valorParametro = $parametros[$nombreParametro]
                if ($valorParametro -is [bool]) {
                    if ($valorParametro) { $argumentosProceso += "-$nombreParametro" }
                } elseif ([string]::IsNullOrEmpty([string]$valorParametro)) {
                    # Un valor vacío no se pasa: en Windows PowerShell 5.1 el argumento vacío desaparece y el parámetro siguiente se corre.
                    $parametrosVacios += $nombreParametro
                } else {
                    $argumentosProceso += "-$nombreParametro"
                    $argumentosProceso += [string]$valorParametro
                }
            }
            if ($parametrosVacios.Count -gt 0) {
                $avisoVacios = "AVISO: parámetros con valor vacío que no se pasaron al paso: $($parametrosVacios -join ', ')"
                $salida.Add($avisoVacios)
                Emitir-Evento -Tipo "salida" -Id $id -Mensaje $avisoVacios
                ("[{0}] {1}" -f (Get-Date).ToString("HH:mm:ss.fff"), $avisoVacios) | Out-File -LiteralPath $rutaLog -Encoding utf8 -Append
            }
            # Con ErrorActionPreference en Stop, Windows PowerShell 5.1 convierte la primera línea que el paso escribe por stderr
            # en una excepción: se perdía el resto de la salida y un paso que terminaba bien quedaba fallido. El resultado del paso
            # es su código de salida; stderr es solo texto, que se anota con la marca [error].
            $preferenciaErrores = $ErrorActionPreference
            $ErrorActionPreference = "Continue"
            try {
                & powershell.exe @argumentosProceso *>&1 | ForEach-Object {
                    $linea = Proteger-TextoSensible ("{0}" -f $_)
                    $esError = $_ -is [System.Management.Automation.ErrorRecord]
                    $salida.Add($linea)
                    Emitir-Evento -Tipo "salida" -Id $id -Mensaje $linea -Datos $(if ($esError) { @{ flujo = "error" } } else { @{} })
                    ("[{0}] {1}{2}" -f (Get-Date).ToString("HH:mm:ss.fff"), $(if ($esError) { "[error] " } else { "" }), $linea) | Out-File -LiteralPath $rutaLog -Encoding utf8 -Append
                }
                $codigoSalida = $LASTEXITCODE
            } finally {
                $ErrorActionPreference = $preferenciaErrores
            }
            if ($null -eq $codigoSalida) { $codigoSalida = 0 }
            try {
                if ($registradorPropiedadDisponible) {
                    & $registradorPropiedad -Momento Despues -Id $id -Ejecucion $idEjecucion -LetraNVMe $letraPropiedad
                    Emitir-Evento -Tipo "propiedad_capturada" -Id $id -Mensaje "Comparación de propiedad registrada"
                }
            } catch { Emitir-Evento -Tipo "salida" -Id $id -Mensaje "AVISO: no se pudo cerrar el registro de propiedad: $($_.Exception.Message)" }
        }
    } catch {
        $codigoSalida = 1
        $linea = Proteger-TextoSensible "EXCEPCIÓN: $($_.Exception.Message)"
        $salida.Add($linea)
        Emitir-Evento -Tipo "salida" -Id $id -Mensaje $linea
        ("[{0}] [error] {1}" -f (Get-Date).ToString("HH:mm:ss.fff"), $linea) | Out-File -LiteralPath $rutaLog -Encoding utf8 -Append
    }

    $cronometroPaso.Stop()
    $duracionPaso = [int]$cronometroPaso.ElapsedMilliseconds
    @("", "<<< Código de salida: $codigoSalida", "Fin: $((Get-Date).ToString('o'))", "Duración: $([math]::Round($duracionPaso / 1000, 2).ToString([System.Globalization.CultureInfo]::InvariantCulture)) s | líneas de salida: $($salida.Count)") | Out-File -LiteralPath $rutaLog -Encoding utf8 -Append

    if ($codigoSalida -ne 0) {
        $procesados++
        $fallos++
        $estadosPasos[$id] = "fallido"
        Emitir-Evento -Tipo "paso_fallido" -Id $id -Mensaje "El paso terminó con código $codigoSalida" -Datos @{ log = $rutaLog; codigoSalida = $codigoSalida; duracionMs = $duracionPaso; lineas = $salida.Count; procesados = $procesados; completados = $completados; total = $plan.Count }
        if ($RutaSolicitudDetencion -and (Test-Path -LiteralPath $RutaSolicitudDetencion -PathType Leaf)) {
            Emitir-Evento -Tipo "motor_finalizado" -Mensaje "Detención segura solicitada después del paso $id" -Datos @{ resultado = "detenido"; procesados = $procesados; completados = $completados; fallos = $fallos; bloqueados = $bloqueados; total = $plan.Count }
            exit 2
        }
        continue
    }

    if ($PrefijoConfirmacion) {
        $rutaConfirmacion = "$PrefijoConfirmacion-$id.json"
        Emitir-Evento -Tipo "paso_esperando_verificacion" -Id $id -Mensaje "Esperando verificación funcional" -Datos @{ log = $rutaLog; confirmacion = $rutaConfirmacion }
        $limite = (Get-Date).AddSeconds($EsperaConfirmacionSegundos)
        while (-not (Test-Path -LiteralPath $rutaConfirmacion -PathType Leaf)) {
            if ((Get-Date) -ge $limite) {
                Emitir-Evento -Tipo "paso_fallido" -Id $id -Mensaje "La verificación funcional no respondió dentro del plazo" -Datos @{ log = $rutaLog; codigoSalida = 124 }
                Emitir-Evento -Tipo "motor_finalizado" -Mensaje "Motor detenido por timeout de verificación" -Datos @{ resultado = "fallido"; completados = $completados; total = $plan.Count }
                exit 124
            }
            Start-Sleep -Milliseconds 200
        }
        try {
            $confirmacion = Get-Content -LiteralPath $rutaConfirmacion -Raw | ConvertFrom-Json
            Remove-Item -LiteralPath $rutaConfirmacion -Force
        } catch {
            Emitir-Evento -Tipo "paso_fallido" -Id $id -Mensaje "Confirmación de verificación inválida: $($_.Exception.Message)" -Datos @{ log = $rutaLog; codigoSalida = 125 }
            Emitir-Evento -Tipo "motor_finalizado" -Mensaje "Motor detenido por confirmación inválida" -Datos @{ resultado = "fallido"; completados = $completados; total = $plan.Count }
            exit 125
        }
        if (-not [bool]$confirmacion.correcto) {
            $motivoVerificacion = if ($confirmacion.motivo) { [string]$confirmacion.motivo } else { "El paso no superó la verificación funcional" }
            $procesados++
            $fallos++
            $estadosPasos[$id] = "fallido"
            Emitir-Evento -Tipo "paso_fallido" -Id $id -Mensaje $motivoVerificacion -Datos @{ log = $rutaLog; codigoSalida = 1; procesados = $procesados; completados = $completados; total = $plan.Count }
            if ($RutaSolicitudDetencion -and (Test-Path -LiteralPath $RutaSolicitudDetencion -PathType Leaf)) {
                Emitir-Evento -Tipo "motor_finalizado" -Mensaje "Detención segura solicitada después del paso $id" -Datos @{ resultado = "detenido"; procesados = $procesados; completados = $completados; fallos = $fallos; bloqueados = $bloqueados; total = $plan.Count }
                exit 2
            }
            continue
        }
        Emitir-Evento -Tipo "paso_verificado" -Id $id -Mensaje "Verificación funcional correcta" -Datos @{ log = $rutaLog }
    }

    $completados++
    $procesados++
    $estadosPasos[$id] = "correcto"
    Emitir-Evento -Tipo "paso_completado" -Id $id -Mensaje "$nombre completado" -Datos @{ log = $rutaLog; duracionMs = $duracionPaso; lineas = $salida.Count; procesados = $procesados; completados = $completados; total = $plan.Count }

    if ($RutaSolicitudDetencion -and (Test-Path -LiteralPath $RutaSolicitudDetencion -PathType Leaf)) {
        Emitir-Evento -Tipo "motor_finalizado" -Mensaje "Detención segura solicitada después del paso $id" -Datos @{ resultado = "detenido"; procesados = $procesados; completados = $completados; fallos = $fallos; bloqueados = $bloqueados; total = $plan.Count }
        exit 2
    }
}

$resultadoFinal = if ($fallos -gt 0 -or $bloqueados -gt 0) { "parcial" } else { "completo" }
$mensajeFinal = if ($resultadoFinal -eq "completo") { "Plan completado" } else { "Plan terminado con $fallos fallo(s) y $bloqueados bloqueo(s)" }
Emitir-Evento -Tipo "motor_finalizado" -Mensaje $mensajeFinal -Datos @{ duracionMs = [int]$cronometroMotor.ElapsedMilliseconds; resultado = $resultadoFinal; procesados = $procesados; completados = $completados; fallos = $fallos; bloqueados = $bloqueados; total = $plan.Count }
if ($resultadoFinal -eq "completo") { exit 0 }
exit 1
