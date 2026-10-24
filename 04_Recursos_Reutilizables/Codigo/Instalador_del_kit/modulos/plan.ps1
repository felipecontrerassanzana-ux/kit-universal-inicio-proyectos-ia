# Planes que la ventana entrega al motor del núcleo: el diagnóstico al abrir y la instalación.
# Cada paso lleva id, nombre, script, parámetros y dependencias, como espera motor-instalacion.ps1.
# Compatible con Windows PowerShell 5.1 y PowerShell 7.

function Nuevo-PasoPlan {
    # El motor pasa cada parámetro a powershell.exe por línea de órdenes, y Windows PowerShell 5.1
    # descarta los argumentos vacíos: un valor vacío dejaría el parámetro sin valor y el paso no
    # arrancaría. Por eso los vacíos y los falsos no se escriben.
    param(
        [Parameter(Mandatory = $true)][string]$Id,
        [Parameter(Mandatory = $true)][string]$Nombre,
        [Parameter(Mandatory = $true)][string]$Script,
        [hashtable]$Parametros = @{},
        [string[]]$Dependencias = @()
    )
    $limpios = [ordered]@{}
    foreach ($clave in $Parametros.Keys) {
        $valor = $Parametros[$clave]
        if ($null -eq $valor) { continue }
        if ($valor -is [bool]) { if ($valor) { $limpios[$clave] = $true }; continue }
        if ([string]::IsNullOrWhiteSpace([string]$valor)) { continue }
        $limpios[$clave] = [string]$valor
    }
    return [PSCustomObject]@{ id = $Id; nombre = $Nombre; script = $Script; parametros = [PSCustomObject]$limpios; dependencias = @($Dependencias) }
}

function Nuevo-PlanDiagnostico {
    param(
        [Parameter(Mandatory = $true)][string]$CarpetaPasos,
        [Parameter(Mandatory = $true)][string]$CarpetaResultados,
        [string]$KitRaiz = ""
    )
    return @(
        (Nuevo-PasoPlan -Id "00" -Nombre "Verificar el equipo" -Script (Join-Path $CarpetaPasos "00-verificar-equipo.ps1") -Parametros @{ KitRaiz = $KitRaiz; RutaResultado = (Join-Path $CarpetaResultados "equipo.json") }),
        (Nuevo-PasoPlan -Id "03" -Nombre "Detectar las aplicaciones" -Script (Join-Path $CarpetaPasos "03-detectar-aplicaciones.ps1") -Parametros @{ RutaResultado = (Join-Path $CarpetaResultados "aplicaciones.json") })
    )
}

function Nuevo-PlanInstalacion {
    <#
      -Confirmado es la casilla que la persona marca en la ventana después de ver qué se instalará.
      Sin ella, los pasos que instalan terminan con «falta confirmación» en vez de instalar.
      -Destino se usa solo en pruebas: lleva los comandos a una carpeta temporal.
    #>
    param(
        [Parameter(Mandatory = $true)][string]$CarpetaPasos,
        [string[]]$Aplicaciones = @(),
        [ValidateSet("ninguno", "github", "gitlab")][string]$Servicio = "ninguno",
        [bool]$Confirmado = $false,
        [string]$KitRaiz = "",
        [string]$Destino = ""
    )
    $lista = (@($Aplicaciones | Where-Object { $_ }) -join ",")
    $plan = @(
        (Nuevo-PasoPlan -Id "00" -Nombre "Verificar el equipo" -Script (Join-Path $CarpetaPasos "00-verificar-equipo.ps1") -Parametros @{ KitRaiz = $KitRaiz }),
        (Nuevo-PasoPlan -Id "01" -Nombre "Git" -Script (Join-Path $CarpetaPasos "01-git.ps1") -Parametros @{ Confirmado = $Confirmado } -Dependencias @("00")),
        (Nuevo-PasoPlan -Id "01b" -Nombre "Servicio remoto" -Script (Join-Path $CarpetaPasos "01b-servicio-remoto.ps1") -Parametros @{ Servicio = $Servicio; Confirmado = $Confirmado } -Dependencias @("00")),
        (Nuevo-PasoPlan -Id "02" -Nombre "Python" -Script (Join-Path $CarpetaPasos "02-python.ps1") -Parametros @{ Confirmado = $Confirmado } -Dependencias @("00"))
    )
    if ($lista) {
        $plan += Nuevo-PasoPlan -Id "04" -Nombre "Instalar los comandos" -Script (Join-Path $CarpetaPasos "04-instalar-comandos.ps1") -Parametros @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino } -Dependencias @("02")
        $plan += Nuevo-PasoPlan -Id "05" -Nombre "Verificación final" -Script (Join-Path $CarpetaPasos "05-verificacion-final.ps1") -Parametros @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino } -Dependencias @("04")
    }
    return $plan
}

function Obtener-Pendientes {
    # Lo que la instalación tendría que instalar, según el diagnóstico: es lo que la ventana muestra
    # antes de pedir la confirmación.
    param([Parameter(Mandatory = $true)][object]$Equipo, [string]$Servicio = "ninguno")
    $pendientes = @()
    if (-not $Equipo.git) { $pendientes += "Git, con winget (paquete Git.Git). Windows puede pedir permiso de administrador." }
    if (-not $Equipo.python) {
        if ($Equipo.pymanager) { $pendientes += "Python, con el gestor oficial ya instalado: pymanager install default." }
        else { $pendientes += "Python Install Manager, con winget (paquete Python.PythonInstallManager), y Python con él." }
    }
    if ($Servicio -eq "github" -and -not $Equipo.gh) { $pendientes += "GitHub CLI, con winget (paquete GitHub.cli)." }
    if ($Servicio -eq "gitlab" -and -not $Equipo.glab) { $pendientes += "GitLab CLI, con winget (paquete GLab.GLab)." }
    return $pendientes
}

function Obtener-ArgumentosMotor {
    # Línea de argumentos para lanzar el motor con Start-Process, que no pone comillas: la ruta del
    # kit y la de los datos suelen tener espacios.
    param(
        [Parameter(Mandatory = $true)][string]$Motor,
        [Parameter(Mandatory = $true)][string]$RutaPlan,
        [Parameter(Mandatory = $true)][string]$RutaEventos,
        [Parameter(Mandatory = $true)][string]$CarpetaLogs,
        [string]$RutaDetencion = ""
    )
    $partes = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ('"{0}"' -f $Motor),
        "-PlanJson", ('"{0}"' -f $RutaPlan), "-RutaEventos", ('"{0}"' -f $RutaEventos), "-CarpetaLogs", ('"{0}"' -f $CarpetaLogs))
    if ($RutaDetencion) { $partes += @("-RutaSolicitudDetencion", ('"{0}"' -f $RutaDetencion)) }
    return ($partes -join " ")
}

function Guardar-Plan {
    param([Parameter(Mandatory = $true)][object[]]$Plan, [Parameter(Mandatory = $true)][string]$Ruta)
    $carpeta = Split-Path -Parent $Ruta
    if ($carpeta -and -not (Test-Path -LiteralPath $carpeta)) { New-Item -ItemType Directory -Path $carpeta -Force | Out-Null }
    ConvertTo-Json -InputObject @($Plan) -Depth 6 | Set-Content -LiteralPath $Ruta -Encoding UTF8
}
