# Funciones compartidas por verificadores modulares. No cambia el sistema.

function Nuevo-ResultadoVerificacion {
    param(
        [string]$Id,
        [string]$Modulo,
        [object[]]$Comprobaciones,
        [string]$Log = ""
    )

    $fallos = @($Comprobaciones | Where-Object { -not $_.correcto })
    $correcto = $fallos.Count -eq 0
    $ordenNiveles = @("instalacion", "configuracion", "funcionamiento")
    $nivelAlcanzado = "ninguno"
    foreach ($nivel in $ordenNiveles) {
        $pruebasNivel = @($Comprobaciones | Where-Object nivel -eq $nivel)
        if ($pruebasNivel.Count -eq 0) { continue }
        if (@($pruebasNivel | Where-Object { -not $_.correcto }).Count -gt 0) { break }
        $nivelAlcanzado = $nivel
    }
    $primerFallo = $fallos | Select-Object -First 1
    $estadoFallo = "correcto"
    if (-not $correcto) {
        if ($primerFallo.estadoFallo) {
            $estadoFallo = [string]$primerFallo.estadoFallo
        } elseif ($primerFallo.requiereInteraccion) {
            $estadoFallo = "manual"
        } elseif ($primerFallo.nivel -eq "instalacion") {
            $pruebasInstalacion = @($Comprobaciones | Where-Object nivel -eq "instalacion")
            $estadoFallo = if (@($pruebasInstalacion | Where-Object correcto).Count -gt 0) { "dañado" } else { "pendiente" }
        } elseif ($primerFallo.nivel -eq "configuracion") {
            $estadoFallo = "mal_configurado"
        } else {
            $estadoFallo = "detenido"
        }
    }

    return [PSCustomObject]@{
        id                       = $Id
        modulo                   = $Modulo
        correcto                 = $correcto
        estado                   = $estadoFallo
        nivelAlcanzado           = $nivelAlcanzado
        codigo                   = if ($correcto) { "PASO_${Id}_OK" } else { [string]$primerFallo.codigo }
        motivo                   = if ($correcto) { "Todos los niveles aplicables son correctos" } else { [string]$primerFallo.detalle }
        accionRecomendada        = if ($correcto) { "Ninguna" } else { [string]$primerFallo.accion }
        reparableAutomaticamente = if ($correcto) { $false } else { [bool]$primerFallo.reparable }
        requiereInteraccion      = if ($correcto) { $false } else { [bool]$primerFallo.requiereInteraccion }
        evidencia                = @($Comprobaciones)
        log                      = $Log
        fecha                    = (Get-Date).ToString("o")
    }
}

function Nueva-Comprobacion {
    param(
        [string]$Nombre,
        [string]$Nivel,
        [bool]$Correcto,
        [string]$Codigo,
        [string]$Detalle,
        [string]$Accion,
        [bool]$Reparable = $true,
        [bool]$RequiereInteraccion = $false,
        [string]$EstadoFallo = ""
    )
    return [PSCustomObject]@{
        nombre = $Nombre
        nivel = $Nivel
        correcto = $Correcto
        codigo = $Codigo
        detalle = $Detalle
        accion = $Accion
        reparable = $Reparable
        requiereInteraccion = $RequiereInteraccion
        estadoFallo = $EstadoFallo
    }
}
