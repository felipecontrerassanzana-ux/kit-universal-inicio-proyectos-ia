Set-StrictMode -Version 2.0

function Proteger-TextoSensible {
    param([AllowNull()][object]$Texto)
    if ($null -eq $Texto) { return "" }
    $seguro = [string]$Texto
    $opciones = [System.Text.RegularExpressions.RegexOptions]::IgnoreCase
    $seguro = [regex]::Replace($seguro, '(Authorization\s*[:=]\s*Bearer\s+)[^\s"'';,]+', '${1}[REDACTADO]', $opciones)
    $seguro = [regex]::Replace($seguro, '(--(?:token|password|secret|api[-_]?key)\s+)[^\s"'']+', '${1}[REDACTADO]', $opciones)
    $seguro = [regex]::Replace($seguro, '("?(?:token|password|contrase(?:ña|na)|secret|api[-_]?key|access[-_]?token|refresh[-_]?token)"?\s*[:=]\s*"?)[^"\s,;&]+', '${1}[REDACTADO]', $opciones)
    $seguro = [regex]::Replace($seguro, '([?&](?:token|access_token|key|api_key)=)[^&#\s]+', '${1}[REDACTADO]', $opciones)
    $seguro = [regex]::Replace($seguro, '\b(?:eyJ[A-Za-z0-9._-]{20,}|tskey-[A-Za-z0-9_-]{12,}|github_pat_[A-Za-z0-9_]{12,}|gh[pousr]_[A-Za-z0-9]{12,}|sk-[A-Za-z0-9_-]{16,})\b', '[REDACTADO]', $opciones)
    return $seguro
}

function Proteger-ObjetoSensible {
    param([AllowNull()][object]$Valor, [string]$NombrePropiedad = "")
    if ($null -eq $Valor) { return $null }
    if ($NombrePropiedad -match '(?i)^(token|password|contrase(?:ña|na)|secret|api[-_]?key|authorization|access[-_]?token|refresh[-_]?token)$') { return "[REDACTADO]" }
    if ($Valor -is [string]) { return Proteger-TextoSensible $Valor }
    if ($Valor -is [bool] -or $Valor -is [ValueType]) { return $Valor }
    if ($Valor -is [System.Collections.IDictionary]) {
        $tabla = [ordered]@{}
        foreach ($clave in $Valor.Keys) { $tabla[[string]$clave] = Proteger-ObjetoSensible -Valor $Valor[$clave] -NombrePropiedad ([string]$clave) }
        return $tabla
    }
    if ($Valor -is [System.Collections.IEnumerable]) {
        return @($Valor | ForEach-Object { Proteger-ObjetoSensible -Valor $_ })
    }
    $objeto = [ordered]@{}
    foreach ($propiedad in $Valor.PSObject.Properties) {
        $objeto[$propiedad.Name] = Proteger-ObjetoSensible -Valor $propiedad.Value -NombrePropiedad $propiedad.Name
    }
    return [PSCustomObject]$objeto
}
