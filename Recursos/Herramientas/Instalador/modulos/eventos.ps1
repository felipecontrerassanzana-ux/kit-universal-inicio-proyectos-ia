# Lectura de los eventos JSONL que publica el motor del núcleo y resumen del estado de cada paso.
# Sin ventana, para poder probarlo. Compatible con Windows PowerShell 5.1 y PowerShell 7.

function Leer-EventosNuevos {
    <#
      Lee lo que el motor agregó desde -Posicion. El motor sigue escribiendo mientras tanto: se abre
      el archivo compartido y se deja sin leer una última línea que todavía no termina.
      Devuelve los eventos y la posición desde donde seguir la próxima vez.
    #>
    param([Parameter(Mandatory = $true)][string]$Ruta, [long]$Posicion = 0)
    $eventos = @()
    if (-not (Test-Path -LiteralPath $Ruta -PathType Leaf)) { return [PSCustomObject]@{ Eventos = $eventos; Posicion = $Posicion } }
    $flujo = [IO.File]::Open($Ruta, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite -bor [IO.FileShare]::Delete)
    try {
        if ($flujo.Length -le $Posicion) { return [PSCustomObject]@{ Eventos = $eventos; Posicion = $Posicion } }
        [void]$flujo.Seek($Posicion, [IO.SeekOrigin]::Begin)
        $bytes = New-Object byte[] ($flujo.Length - $Posicion)
        $leidos = 0
        while ($leidos -lt $bytes.Length) {
            $n = $flujo.Read($bytes, $leidos, $bytes.Length - $leidos)
            if ($n -le 0) { break }
            $leidos += $n
        }
    } finally { $flujo.Dispose() }
    $ultimoSalto = [Array]::LastIndexOf($bytes, [byte]10, $leidos - 1)
    if ($ultimoSalto -lt 0) { return [PSCustomObject]@{ Eventos = $eventos; Posicion = $Posicion } }
    $texto = [Text.Encoding]::UTF8.GetString($bytes, 0, $ultimoSalto + 1)
    foreach ($linea in $texto -split "`r?`n") {
        $limpia = $linea.Trim([char]0xFEFF, " ", "`t")
        if (-not $limpia) { continue }
        try { $eventos += ($limpia | ConvertFrom-Json) } catch { continue }
    }
    return [PSCustomObject]@{ Eventos = $eventos; Posicion = $Posicion + $ultimoSalto + 1 }
}

function Nuevo-Resumen {
    # Estado de cada paso del plan, en su orden, antes de que el motor publique nada.
    param([object[]]$Plan = @())
    $pasos = [ordered]@{}
    foreach ($paso in @($Plan)) {
        $pasos[[string]$paso.id] = [PSCustomObject]@{ id = [string]$paso.id; nombre = [string]$paso.nombre; estado = "pendiente"; inicio = $null; fin = $null; duracion = ""; mensaje = ""; omitido = $false }
    }
    return [PSCustomObject]@{ pasos = $pasos; resultado = "en_curso"; mensajeFinal = ""; terminado = $false }
}

function Formatear-Duracion {
    param([TimeSpan]$Tiempo)
    if ($Tiempo.TotalMinutes -ge 1) { return "{0} min {1} s" -f [int][Math]::Floor($Tiempo.TotalMinutes), $Tiempo.Seconds }
    return "{0:0.0} s" -f $Tiempo.TotalSeconds
}

function Aplicar-Evento {
    # Aplica un evento al resumen. Un paso que terminó bien pero dijo «OMITIDO» cuenta como omitido:
    # el motor no distingue entre hacer algo y comprobar que ya estaba hecho.
    param([Parameter(Mandatory = $true)][object]$Resumen, [Parameter(Mandatory = $true)][object]$Evento)
    $id = [string]$Evento.id
    $paso = $null
    if ($id) {
        if (-not $Resumen.pasos.Contains($id)) {
            $Resumen.pasos[$id] = [PSCustomObject]@{ id = $id; nombre = $id; estado = "pendiente"; inicio = $null; fin = $null; duracion = ""; mensaje = ""; omitido = $false }
        }
        $paso = $Resumen.pasos[$id]
    }
    $fecha = $null
    try { $fecha = [DateTimeOffset]::Parse([string]$Evento.fecha) } catch { $fecha = $null }
    switch ([string]$Evento.tipo) {
        "paso_iniciado" { $paso.estado = "en_curso"; $paso.inicio = $fecha; if ($Evento.mensaje) { $paso.nombre = [string]$Evento.mensaje } }
        "salida" { if ($paso -and ([string]$Evento.mensaje).TrimStart().StartsWith("OMITIDO")) { $paso.omitido = $true } }
        "paso_completado" { $paso.estado = $(if ($paso.omitido) { "omitido" } else { "correcto" }); $paso.fin = $fecha }
        "paso_fallido" { $paso.estado = "fallido"; $paso.fin = $fecha; $paso.mensaje = [string]$Evento.mensaje }
        "paso_bloqueado" { $paso.estado = "bloqueado"; $paso.mensaje = [string]$Evento.mensaje }
        "motor_finalizado" {
            $Resumen.terminado = $true
            $Resumen.mensajeFinal = [string]$Evento.mensaje
            $Resumen.resultado = if ($Evento.datos -and $Evento.datos.resultado) { [string]$Evento.datos.resultado } else { "desconocido" }
        }
    }
    if ($paso -and $paso.inicio -and $paso.fin) { $paso.duracion = Formatear-Duracion ($paso.fin - $paso.inicio) }
}

function Contar-Estados {
    param([Parameter(Mandatory = $true)][object]$Resumen)
    $cuenta = [ordered]@{ correcto = 0; omitido = 0; fallido = 0; bloqueado = 0; pendiente = 0; en_curso = 0 }
    foreach ($paso in $Resumen.pasos.Values) { $cuenta[$paso.estado]++ }
    return $cuenta
}

function Formatear-Resumen {
    # Texto del resumen, para la pestaña y para guardarlo.
    param([Parameter(Mandatory = $true)][object]$Resumen)
    $nombres = @{ correcto = "hecho"; omitido = "ya estaba, omitido"; fallido = "falló"; bloqueado = "no se ejecutó: depende de un paso que falló"; pendiente = "no se ejecutó"; en_curso = "interrumpido" }
    $lineas = @("Resultado: $($Resumen.resultado). $($Resumen.mensajeFinal)", "")
    foreach ($paso in $Resumen.pasos.Values) {
        $linea = "{0,-4} {1,-26} {2}" -f $paso.id, $paso.nombre, $nombres[$paso.estado]
        if ($paso.duracion) { $linea += " ($($paso.duracion))" }
        if ($paso.mensaje -and $paso.estado -in @("fallido", "bloqueado")) { $linea += ". $($paso.mensaje)" }
        $lineas += $linea
    }
    $cuenta = Contar-Estados $Resumen
    $lineas += ""
    $lineas += "Hechos: $($cuenta.correcto). Omitidos: $($cuenta.omitido). Fallidos: $($cuenta.fallido). Sin ejecutar: $($cuenta.bloqueado + $cuenta.pendiente + $cuenta.en_curso)."
    return $lineas
}
