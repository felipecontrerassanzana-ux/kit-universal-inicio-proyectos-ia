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
        [string]$Destino = "",
        [string]$CarpetaDatos = "",
        [string[]]$InstalarAplicaciones = @(),
        [string]$RaicesAccesos = "",
        [string]$ExcluirAccesos = "",
        [string]$DestinoAccesos = ""
    )
    $lista = (@($Aplicaciones | Where-Object { $_ }) -join ",")
    $porInstalar = (@($InstalarAplicaciones | Where-Object { $_ }) -join ",")
    $plan = @(
        (Nuevo-PasoPlan -Id "00" -Nombre "Verificar el equipo" -Script (Join-Path $CarpetaPasos "00-verificar-equipo.ps1") -Parametros @{ KitRaiz = $KitRaiz }),
        (Nuevo-PasoPlan -Id "01" -Nombre "Git" -Script (Join-Path $CarpetaPasos "01-git.ps1") -Parametros @{ Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")),
        (Nuevo-PasoPlan -Id "01b" -Nombre "Servicio remoto" -Script (Join-Path $CarpetaPasos "01b-servicio-remoto.ps1") -Parametros @{ Servicio = $Servicio; Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")),
        (Nuevo-PasoPlan -Id "02" -Nombre "Python" -Script (Join-Path $CarpetaPasos "02-python.ps1") -Parametros @{ Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00"))
    )
    if ($porInstalar) {
        $plan += Nuevo-PasoPlan -Id "03b" -Nombre "Instalar las aplicaciones" -Script (Join-Path $CarpetaPasos "03b-instalar-aplicaciones.ps1") -Parametros @{ Aplicaciones = $porInstalar; Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")
    }
    if ($lista) {
        $plan += Nuevo-PasoPlan -Id "04" -Nombre "Instalar los comandos" -Script (Join-Path $CarpetaPasos "04-instalar-comandos.ps1") -Parametros @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino; CarpetaDatos = $CarpetaDatos } -Dependencias @("02")
        $plan += Nuevo-PasoPlan -Id "05" -Nombre "Verificación final" -Script (Join-Path $CarpetaPasos "05-verificacion-final.ps1") -Parametros @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino } -Dependencias @("04")
    }
    if ($RaicesAccesos) {
        $plan += Nuevo-PasoPlan -Id "06" -Nombre "Accesos de los proyectos" -Script (Join-Path $CarpetaPasos "06-accesos-escritorio.ps1") -Parametros @{ Raices = $RaicesAccesos; Excluir = $ExcluirAccesos; Destino = $DestinoAccesos; KitRaiz = $KitRaiz; CarpetaDatos = $CarpetaDatos; Confirmado = $Confirmado } -Dependencias @("00")
    }
    return $plan
}

function Nuevo-PlanMantenimiento {
    <#
      Un plan de mantenimiento es un plan como los demás: lo ejecuta el mismo motor. Las acciones que
      borran o cambian archivos (retirar, desinstalar, actualizar) solo llevan -Confirmado si la persona
      lo aceptó en la ventana. -Destino y -CarpetaDatos se usan en pruebas.
    #>
    param(
        [Parameter(Mandatory = $true)][ValidateSet("versiones", "reinstalar", "retirar-obsoletos", "desinstalar", "ver-cambios", "actualizar-kit", "exportar-diagnostico")][string]$Accion,
        [Parameter(Mandatory = $true)][string]$CarpetaPasos,
        [string[]]$Aplicaciones = @(),
        [bool]$Confirmado = $false,
        [string]$KitRaiz = "",
        [string]$Destino = "",
        [string]$CarpetaDatos = ""
    )
    $lista = (@($Aplicaciones | Where-Object { $_ }) -join ",")
    $comunes = @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino }
    switch ($Accion) {
        "versiones" { return @(Nuevo-PasoPlan -Id "10" -Nombre "Ver las versiones instaladas" -Script (Join-Path $CarpetaPasos "10-versiones.ps1") -Parametros ($comunes + @{ CarpetaDatos = $CarpetaDatos })) }
        "reinstalar" {
            return @(
                (Nuevo-PasoPlan -Id "04" -Nombre "Reinstalar los comandos" -Script (Join-Path $CarpetaPasos "04-instalar-comandos.ps1") -Parametros ($comunes + @{ CarpetaDatos = $CarpetaDatos })),
                (Nuevo-PasoPlan -Id "05" -Nombre "Verificación final" -Script (Join-Path $CarpetaPasos "05-verificacion-final.ps1") -Parametros $comunes -Dependencias @("04")))
        }
        "retirar-obsoletos" { return @(Nuevo-PasoPlan -Id "11" -Nombre "Retirar los comandos obsoletos" -Script (Join-Path $CarpetaPasos "11-retirar-obsoletos.ps1") -Parametros ($comunes + @{ Confirmado = $Confirmado })) }
        "desinstalar" { return @(Nuevo-PasoPlan -Id "12" -Nombre "Desinstalar los comandos" -Script (Join-Path $CarpetaPasos "12-desinstalar-comandos.ps1") -Parametros ($comunes + @{ Confirmado = $Confirmado })) }
        "ver-cambios" { return @(Nuevo-PasoPlan -Id "13" -Nombre "Ver qué cambiaría el kit" -Script (Join-Path $CarpetaPasos "13-actualizar-kit.ps1") -Parametros @{ KitRaiz = $KitRaiz }) }
        "actualizar-kit" { return @(Nuevo-PasoPlan -Id "13" -Nombre "Actualizar el kit" -Script (Join-Path $CarpetaPasos "13-actualizar-kit.ps1") -Parametros @{ KitRaiz = $KitRaiz; Confirmado = $Confirmado }) }
        "exportar-diagnostico" { return @(Nuevo-PasoPlan -Id "14" -Nombre "Exportar el diagnóstico" -Script (Join-Path $CarpetaPasos "14-exportar-diagnostico.ps1") -Parametros @{ KitRaiz = $KitRaiz; CarpetaDatos = $CarpetaDatos }) }
    }
}

function Obtener-Pendientes {
    # Lo que la instalación tendría que instalar, según el diagnóstico: es lo que la ventana muestra
    # antes de pedir la confirmación.
    # Las aplicaciones por instalar se describen con el catálogo de aplicaciones.ps1, que debe estar cargado.
    param([Parameter(Mandatory = $true)][object]$Equipo, [string]$Servicio = "ninguno", [string[]]$InstalarAplicaciones = @(), [string]$RaicesAccesos = "")
    $pendientes = @()
    if (-not $Equipo.git) { $pendientes += "Git, con winget (paquete Git.Git). Windows puede pedir permiso de administrador." }
    if (-not $Equipo.python) {
        if ($Equipo.pymanager) { $pendientes += "Python, con el gestor oficial ya instalado: pymanager install default." }
        else { $pendientes += "Python Install Manager, con winget (paquete Python.PythonInstallManager), y Python con él." }
    }
    if ($Servicio -eq "github" -and -not $Equipo.gh) { $pendientes += "GitHub CLI, con winget (paquete GitHub.cli)." }
    if ($Servicio -eq "gitlab" -and -not $Equipo.glab) { $pendientes += "GitLab CLI, con winget (paquete GLab.GLab)." }
    foreach ($id in @($InstalarAplicaciones | Where-Object { $_ })) {
        $entrada = Obtener-EntradaCatalogo -Id $id
        if ($entrada -and $entrada.winget) {
            $origen = if ($entrada.fuente -eq "msstore") { "de Microsoft Store con winget (producto $($entrada.winget))" } else { "con winget (paquete $($entrada.winget))" }
            $pendientes += "$($entrada.nombre), $origen. $($entrada.nota)"
        }
    }
    # core.quotepath se fija en el paso 01, pero solo con la aceptación de la ventana, que aparece cuando hay algo pendiente:
    # por eso se cuenta aquí. Sin esto, con todo instalado nunca habría una casilla que lo permita.
    $configuracionGit = if ($Equipo.PSObject.Properties["configuracionGit"]) { $Equipo.configuracionGit } else { $null }
    if ($configuracionGit -and $configuracionGit.disponible -and $configuracionGit.quotepath -ne "false") {
        $pendientes += "Git: fijar core.quotepath en false (git config --global), para que los nombres con tildes se vean bien en Git."
    }
    if ($RaicesAccesos) { $pendientes += "Accesos de VS Code para cada proyecto de $RaicesAccesos, en la carpeta «Proyectos IA» del escritorio, con «Actualizar accesos.cmd» y «Horas por proyecto.cmd» si faltan." }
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
