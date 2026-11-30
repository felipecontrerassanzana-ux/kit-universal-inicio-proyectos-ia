Set-StrictMode -Version 2.0

$script:EstadosDiagnosticoCanonicos = @(
    "correcto", "pendiente", "mal_configurado", "detenido", "desactualizado",
    "dañado", "bloqueado", "manual", "pospuesto", "fallido"
)

function Nuevo-ResultadoDiagnostico {
    param(
        [string]$Id,
        [string]$Estado,
        [string]$Codigo,
        [string]$Motivo,
        [string]$Accion = "Revisar el log y volver a diagnosticar",
        [string]$NivelAlcanzado = "ninguno",
        [bool]$ReparableAutomaticamente = $false,
        [bool]$RequiereInteraccion = $false
    )
    return [PSCustomObject]@{
        id = $Id; correcto = $Estado -eq "correcto"; estado = $Estado
        nivelAlcanzado = $NivelAlcanzado; codigo = $Codigo; motivo = $Motivo
        accionRecomendada = $Accion; reparableAutomaticamente = $ReparableAutomaticamente
        requiereInteraccion = $RequiereInteraccion; evidencia = @(); fecha = (Get-Date).ToString("o")
    }
}

function Normalizar-ResultadoDiagnostico {
    param([AllowNull()][object]$Resultado, [string]$Id)
    if ($null -eq $Resultado) {
        return Nuevo-ResultadoDiagnostico -Id $Id -Estado "fallido" -Codigo "VERIFICACION_SIN_RESULTADO" -Motivo "El verificador no devolvió un resultado estructurado"
    }
    $estado = [string]$Resultado.estado
    if ($estado -notin $script:EstadosDiagnosticoCanonicos) {
        return Nuevo-ResultadoDiagnostico -Id $Id -Estado "fallido" -Codigo "VERIFICACION_ESTADO_INVALIDO" -Motivo "El verificador devolvió un estado no admitido: '$estado'"
    }
    return [PSCustomObject]@{
        id = if ($Resultado.id) { [string]$Resultado.id } else { $Id }
        correcto = $estado -eq "correcto"
        estado = $estado
        nivelAlcanzado = if ($Resultado.nivelAlcanzado) { [string]$Resultado.nivelAlcanzado } else { "ninguno" }
        codigo = if ($Resultado.codigo) { [string]$Resultado.codigo } else { "PASO_${Id}_SIN_CODIGO" }
        motivo = if ($Resultado.motivo) { [string]$Resultado.motivo } else { "Sin detalle del verificador" }
        accionRecomendada = if ($Resultado.accionRecomendada) { [string]$Resultado.accionRecomendada } else { "Revisar el log y volver a diagnosticar" }
        reparableAutomaticamente = [bool]$Resultado.reparableAutomaticamente
        requiereInteraccion = [bool]$Resultado.requiereInteraccion
        evidencia = @($Resultado.evidencia)
        fecha = if ($Resultado.fecha) { [string]$Resultado.fecha } else { (Get-Date).ToString("o") }
    }
}

function Obtener-TipoVisualDiagnostico {
    param([string]$Estado)
    switch ($Estado) {
        "correcto" { return "ok" }
        "bloqueado" { return "bloqueado" }
        "pospuesto" { return "pospuesto" }
        "manual" { return "manual" }
        "fallido" { return "fallo" }
        "detenido" { return "detenido" }
        "mal_configurado" { return "mal_configurado" }
        "desactualizado" { return "desactualizado" }
        "dañado" { return "dañado" }
        default { return "reparar" }
    }
}
