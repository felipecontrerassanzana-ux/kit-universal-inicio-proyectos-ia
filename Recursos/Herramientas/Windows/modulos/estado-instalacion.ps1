Set-StrictMode -Version 2.0

function Obtener-PropiedadEstado {
    param([AllowNull()][object]$Objeto, [string]$Nombre, [AllowNull()][object]$Predeterminado = $null)
    if ($null -eq $Objeto) { return $Predeterminado }
    $propiedad = $Objeto.PSObject.Properties[$Nombre]
    if ($null -eq $propiedad) { return $Predeterminado }
    return $propiedad.Value
}

function Agregar-PropiedadEstadoSiFalta {
    param([object]$Objeto, [string]$Nombre, [AllowNull()][object]$Valor)
    if ($null -eq $Objeto.PSObject.Properties[$Nombre]) {
        $Objeto | Add-Member -NotePropertyName $Nombre -NotePropertyValue $Valor
        return $true
    }
    return $false
}

function Convertir-EstadoInstalacion {
    param(
        [Parameter(Mandatory = $true)][object]$Estado,
        [string]$VersionInstalador,
        [string]$RevisionCodigo,
        [int]$EsquemaObjetivo = 3
    )
    $esquemaOrigen = [int](Obtener-PropiedadEstado $Estado "versionEsquema" 1)
    if ($esquemaOrigen -gt $EsquemaObjetivo) {
        throw "ESTADO_ESQUEMA_FUTURO: el archivo usa esquema $esquemaOrigen y esta aplicación comprende hasta $EsquemaObjetivo"
    }
    $modificado = $false
    $aliasEstados = @{ ok = "correcto"; reparar = "pendiente"; fallo = "fallido"; interrumpido = "fallido" }
    $camposRaiz = [ordered]@{
        estadoGeneral = "sin_iniciar"; inicio = $null; ultimaActualizacion = (Get-Date).ToString("o")
        ultimoPasoCompletado = $null; pasoFallido = $null
    }
    foreach ($nombre in $camposRaiz.Keys) { if (Agregar-PropiedadEstadoSiFalta $Estado $nombre $camposRaiz[$nombre]) { $modificado = $true } }
    if (Agregar-PropiedadEstadoSiFalta $Estado "parametros" ([PSCustomObject]@{})) { $modificado = $true }
    if (Agregar-PropiedadEstadoSiFalta $Estado "pasos" ([PSCustomObject]@{})) { $modificado = $true }
    $parametrosBase = [ordered]@{ letraNVMe = "C"; carpetaBackup = ""; instalarDocker = $false; prepararRed = $false; configurarBackup = $true; instalarComfyUI = $true; instalarMonitor = $true }
    foreach ($nombre in $parametrosBase.Keys) { if (Agregar-PropiedadEstadoSiFalta $Estado.parametros $nombre $parametrosBase[$nombre]) { $modificado = $true } }

    foreach ($propiedadPaso in @($Estado.pasos.PSObject.Properties)) {
        $id = [string]$propiedadPaso.Name
        $paso = $propiedadPaso.Value
        if ($null -eq $paso) {
            $paso = [PSCustomObject]@{}
            $Estado.pasos | Add-Member -NotePropertyName $id -NotePropertyValue $paso -Force
            $modificado = $true
        }
        $estadoPaso = [string](Obtener-PropiedadEstado $paso "estado" "pendiente")
        if ($aliasEstados.ContainsKey($estadoPaso)) { $estadoPaso = $aliasEstados[$estadoPaso]; $modificado = $true }
        if (Agregar-PropiedadEstadoSiFalta $paso "estado" $estadoPaso) { $modificado = $true } else { $paso.estado = $estadoPaso }
        $camposPaso = [ordered]@{
            fecha = (Get-Date).ToString("o")
            codigo = if ($estadoPaso -eq "correcto") { "PASO_${id}_OK" } else { "PASO_${id}_FALLO" }
            motivo = "Migrado desde un estado anterior; volver a diagnosticar"
            accionRecomendada = if ($estadoPaso -eq "correcto") { "Volver a verificar" } else { "Diagnosticar antes de instalar o reparar" }
            reparableAutomaticamente = $false
            nivelAlcanzado = "ninguno"
            requiereInteraccion = $estadoPaso -eq "manual"
            log = ""
        }
        foreach ($nombre in $camposPaso.Keys) { if (Agregar-PropiedadEstadoSiFalta $paso $nombre $camposPaso[$nombre]) { $modificado = $true } }
    }
    $Estado | Add-Member -NotePropertyName versionEsquema -NotePropertyValue $EsquemaObjetivo -Force
    $Estado | Add-Member -NotePropertyName versionInstalador -NotePropertyValue $VersionInstalador -Force
    $Estado | Add-Member -NotePropertyName revisionCodigo -NotePropertyValue $RevisionCodigo -Force
    return [PSCustomObject]@{ Estado = $Estado; EsquemaOrigen = $esquemaOrigen; Modificado = ($modificado -or $esquemaOrigen -lt $EsquemaObjetivo) }
}

function Guardar-EstadoInstalacionAtomico {
    param([Parameter(Mandatory = $true)][object]$Estado, [Parameter(Mandatory = $true)][string]$Ruta)
    $carpeta = Split-Path -Parent $Ruta
    if (-not (Test-Path -LiteralPath $carpeta)) { New-Item -ItemType Directory -Path $carpeta -Force | Out-Null }
    $temporal = "$Ruta.tmp-$PID-$([guid]::NewGuid().ToString('N'))"
    $respaldoIntercambio = "$Ruta.swap-$PID.bak"
    try {
        $estadoSeguro = if (Get-Command Proteger-ObjetoSensible -ErrorAction SilentlyContinue) { Proteger-ObjetoSensible $Estado } else { $Estado }
        $estadoSeguro | ConvertTo-Json -Depth 12 | Out-File -LiteralPath $temporal -Encoding utf8
        $null = Get-Content -LiteralPath $temporal -Raw | ConvertFrom-Json
        if (Test-Path -LiteralPath $Ruta -PathType Leaf) {
            [System.IO.File]::Replace($temporal, $Ruta, $respaldoIntercambio, $true)
            Remove-Item -LiteralPath $respaldoIntercambio -Force -ErrorAction SilentlyContinue
        } else {
            Move-Item -LiteralPath $temporal -Destination $Ruta
        }
    } finally {
        Remove-Item -LiteralPath $temporal -Force -ErrorAction SilentlyContinue
        Remove-Item -LiteralPath $respaldoIntercambio -Force -ErrorAction SilentlyContinue
    }
}

function Cargar-EstadoInstalacionRecuperable {
    param(
        [Parameter(Mandatory = $true)][string]$Ruta,
        [Parameter(Mandatory = $true)][scriptblock]$CrearEstadoNuevo,
        [string]$VersionInstalador,
        [string]$RevisionCodigo,
        [int]$EsquemaObjetivo = 3
    )
    if (-not (Test-Path -LiteralPath $Ruta -PathType Leaf)) {
        return [PSCustomObject]@{ Estado = (& $CrearEstadoNuevo); Accion = "creado"; Respaldo = ""; EsquemaOrigen = 0 }
    }
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    try {
        $estadoLeido = Get-Content -LiteralPath $Ruta -Raw | ConvertFrom-Json
        $esquemaOrigen = [int](Obtener-PropiedadEstado $estadoLeido "versionEsquema" 1)
        if ($esquemaOrigen -gt $EsquemaObjetivo) {
            return [PSCustomObject]@{ Estado = $null; Accion = "incompatible"; Respaldo = ""; EsquemaOrigen = $esquemaOrigen }
        }
        $conversion = Convertir-EstadoInstalacion -Estado $estadoLeido -VersionInstalador $VersionInstalador -RevisionCodigo $RevisionCodigo -EsquemaObjetivo $EsquemaObjetivo
        if ($conversion.Modificado) {
            $respaldo = "$Ruta.esquema-$esquemaOrigen-$marca.bak"
            Copy-Item -LiteralPath $Ruta -Destination $respaldo -Force
            Guardar-EstadoInstalacionAtomico -Estado $conversion.Estado -Ruta $Ruta
            return [PSCustomObject]@{ Estado = $conversion.Estado; Accion = "migrado"; Respaldo = $respaldo; EsquemaOrigen = $esquemaOrigen }
        }
        return [PSCustomObject]@{ Estado = $conversion.Estado; Accion = "cargado"; Respaldo = ""; EsquemaOrigen = $esquemaOrigen }
    } catch {
        if ($_.Exception.Message -like "ESTADO_ESQUEMA_FUTURO:*") { throw }
        $respaldo = "$Ruta.invalido-$marca.bak"
        Copy-Item -LiteralPath $Ruta -Destination $respaldo -Force
        $nuevo = & $CrearEstadoNuevo
        Guardar-EstadoInstalacionAtomico -Estado $nuevo -Ruta $Ruta
        return [PSCustomObject]@{ Estado = $nuevo; Accion = "recuperado_corrupto"; Respaldo = $respaldo; EsquemaOrigen = -1; Error = $_.Exception.Message }
    }
}
