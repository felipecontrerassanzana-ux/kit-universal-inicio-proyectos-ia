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
        (Nuevo-PasoPlan -Id "03" -Nombre "Detectar las aplicaciones" -Script (Join-Path $CarpetaPasos "03-detectar-aplicaciones.ps1") -Parametros @{ RutaResultado = (Join-Path $CarpetaResultados "aplicaciones.json"); KitRaiz = $KitRaiz })
    )
}

function Nuevo-PlanInstalacion {
    <#
      Arma el plan con lo que la persona dejó marcado. -Confirmado es la casilla de aceptación: sin ella, los
      pasos que instalan terminan con «falta confirmación» en vez de instalar. Solo entran los pasos que hacen
      algo: Git y core.quotepath si se marcaron, el servicio remoto si se eligió uno, Python si se marcó, las
      aplicaciones, los comandos y los accesos, más el acceso a GitHub si hay algo que hacer. -Destino y -DestinoAccesos se usan solo en pruebas.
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
        [string]$DestinoAccesos = "",
        [bool]$InstalarGit = $false,
        [bool]$FijarQuotepath = $false,
        [bool]$InstalarPython = $false,
        [bool]$OmitirAccesoGithub = $false,
        [string]$CarpetaProyectos = "",
        [bool]$ConectarGithub = $false
    )
    $lista = (@($Aplicaciones | Where-Object { $_ }) -join ",")
    $porInstalar = (@($InstalarAplicaciones | Where-Object { $_ }) -join ",")
    $plan = @(Nuevo-PasoPlan -Id "00" -Nombre "Verificar el equipo" -Script (Join-Path $CarpetaPasos "00-verificar-equipo.ps1") -Parametros @{ KitRaiz = $KitRaiz })
    if ($CarpetaProyectos) {
        $plan += Nuevo-PasoPlan -Id "01d" -Nombre "Carpeta de proyectos" -Script (Join-Path $CarpetaPasos "01d-carpeta-proyectos.ps1") -Parametros @{ CarpetaProyectos = $CarpetaProyectos; Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")
    }
    if ($InstalarGit -or $FijarQuotepath) {
        $plan += Nuevo-PasoPlan -Id "01"-Nombre "Git" -Script (Join-Path $CarpetaPasos "01-git.ps1") -Parametros @{ Confirmado = $Confirmado; FijarQuotepath = $FijarQuotepath; KitRaiz = $KitRaiz; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")
    }
    if ($Servicio -ne "ninguno") {
        $plan += Nuevo-PasoPlan -Id "01b" -Nombre "Servicio remoto" -Script (Join-Path $CarpetaPasos "01b-servicio-remoto.ps1") -Parametros @{ Servicio = $Servicio; Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")
    }
    if ($InstalarPython) {
        $plan += Nuevo-PasoPlan -Id "02" -Nombre "Python" -Script (Join-Path $CarpetaPasos "02-python.ps1") -Parametros @{ Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")
    }
    if ($porInstalar) {
        $plan += Nuevo-PasoPlan -Id "03b" -Nombre "Instalar las aplicaciones" -Script (Join-Path $CarpetaPasos "03b-instalar-aplicaciones.ps1") -Parametros @{ Aplicaciones = $porInstalar; Confirmado = $Confirmado; CarpetaDatos = $CarpetaDatos } -Dependencias @("00")
    }
    if ($lista) {
        # Los comandos necesitan Python: si este plan lo instala, esperan a que termine bien.
        $antes = if ($InstalarPython) { @("02") } else { @("00") }
        $plan += Nuevo-PasoPlan -Id "04" -Nombre "Instalar los comandos" -Script (Join-Path $CarpetaPasos "04-instalar-comandos.ps1") -Parametros @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino; CarpetaDatos = $CarpetaDatos } -Dependencias $antes
        $plan += Nuevo-PasoPlan -Id "05" -Nombre "Verificación final" -Script (Join-Path $CarpetaPasos "05-verificacion-final.ps1") -Parametros @{ Aplicaciones = $lista; KitRaiz = $KitRaiz; Destino = $Destino } -Dependencias @("04")
    }
    if ($RaicesAccesos) {
        # Los accesos abren VS Code: si este plan lo instala, esperan a que termine bien.
        # Si este plan guarda la carpeta de proyectos, los accesos esperan a que termine bien.
        $antesAccesos = @(if (@($InstalarAplicaciones) -contains "vscode") { "03b" } else { "00" })
        if ($CarpetaProyectos) { $antesAccesos += "01d" }
        $plan += Nuevo-PasoPlan -Id "06" -Nombre "Accesos de los proyectos" -Script (Join-Path $CarpetaPasos "06-accesos-escritorio.ps1") -Parametros @{ Raices = $RaicesAccesos; Excluir = $ExcluirAccesos; Destino = $DestinoAccesos; KitRaiz = $KitRaiz; CarpetaDatos = $CarpetaDatos; Confirmado = $Confirmado } -Dependencias $antesAccesos
    }
    # El acceso al repositorio del kit en GitHub es un requisito del kit: sin él no hay actualizaciones. Entra en toda instalación que haga algo
    # y, si falla, el plan no queda completo. -ConectarGithub lo pide aunque no haya nada más que hacer: el acceso mismo es lo pendiente.
    # -OmitirAccesoGithub se usa solo en pruebas, para no depender de la red.
    if (($plan.Count -gt 1 -or $ConectarGithub) -and -not $OmitirAccesoGithub) {
        $despuesDeGit = if ($InstalarGit -or $FijarQuotepath) { @("01") } else { @("00") }
        $plan += Nuevo-PasoPlan -Id "01c" -Nombre "Acceso a GitHub (requisito)" -Script (Join-Path $CarpetaPasos "01c-acceso-github.ps1") -Parametros @{ KitRaiz = $KitRaiz } -Dependencias $despuesDeGit
    }
    return $plan
}

function Nuevos-ParametrosMover {
    # Los parámetros de una mudanza; la carpeta de registro, dentro de la de datos del instalador, solo si se conoce.
    param([hashtable]$Parametros, [string]$CarpetaDatos = "", [string]$Solo = "")
    if ($CarpetaDatos) { $Parametros["Registro"] = Join-Path $CarpetaDatos "mudanzas" }
    # Los nombres de lo que se lleva, separados por «|»; sin ellos se lleva todo lo que hay dentro. Un parámetro vacío no se pasa.
    if ($Solo) { $Parametros["Solo"] = $Solo }
    return $Parametros
}

function Nuevo-PlanMantenimiento {
    <#
      Un plan de mantenimiento es un plan como los demás: lo ejecuta el mismo motor. Las acciones que
      borran o cambian archivos (retirar, desinstalar, actualizar) solo llevan -Confirmado si la persona
      lo aceptó en la ventana. -Destino y -CarpetaDatos se usan en pruebas.
    #>
    param(
        [Parameter(Mandatory = $true)][ValidateSet("versiones", "reinstalar", "retirar-obsoletos", "desinstalar", "ver-cambios", "actualizar-kit", "conectar-github", "exportar-diagnostico", "mover-comprobar", "mover-aplicar", "mover-borrar", "mudanza-revisar", "mudanza-reparar")][string]$Accion,
        [Parameter(Mandatory = $true)][string]$CarpetaPasos,
        [string[]]$Aplicaciones = @(),
        [bool]$Confirmado = $false,
        [string]$KitRaiz = "",
        [string]$Destino = "",
        [string]$CarpetaDatos = "",
        [string]$ScriptPuente = "",
        [string]$MoverDesde = "",
        [string]$MoverHasta = "",
        [string]$MoverRegistro = "",
        [string]$MoverSolo = "",
        [bool]$Forzar = $false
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
        "actualizar-kit" {
            # Un solo botón: se trae el kit y, si salió bien, se reinstalan los comandos desde la versión nueva.
            $pasos = @(Nuevo-PasoPlan -Id "13" -Nombre "Actualizar el kit" -Script (Join-Path $CarpetaPasos "13-actualizar-kit.ps1") -Parametros @{ KitRaiz = $KitRaiz; Confirmado = $Confirmado })
            if ($Confirmado) {
                $pasos += Nuevo-PasoPlan -Id "04" -Nombre "Reinstalar los comandos" -Script (Join-Path $CarpetaPasos "04-instalar-comandos.ps1") -Parametros ($comunes + @{ CarpetaDatos = $CarpetaDatos }) -Dependencias @("13")
                $pasos += Nuevo-PasoPlan -Id "05" -Nombre "Verificación final" -Script (Join-Path $CarpetaPasos "05-verificacion-final.ps1") -Parametros $comunes -Dependencias @("04")
            }
            if ($ScriptPuente) {
                foreach ($paso in $pasos) {
                    $nombre = Split-Path -Leaf $paso.script
                    $paso.script = $ScriptPuente
                    $paso.parametros | Add-Member -NotePropertyName NombrePaso -NotePropertyValue $nombre
                }
            }
            return $pasos
        }
        "conectar-github" { return @(Nuevo-PasoPlan -Id "01c" -Nombre "Conectar con GitHub" -Script (Join-Path $CarpetaPasos "01c-acceso-github.ps1") -Parametros @{ KitRaiz = $KitRaiz }) }
        "mover-comprobar" { return @(Nuevo-PasoPlan -Id "15" -Nombre "Comprobar la mudanza de carpetas" -Script (Join-Path $CarpetaPasos "15-mover-carpeta.ps1") -Parametros (Nuevos-ParametrosMover @{ KitRaiz = $KitRaiz; Desde = $MoverDesde; Hasta = $MoverHasta; Forzar = $Forzar } $CarpetaDatos $MoverSolo)) }
        "mover-aplicar" { return @(Nuevo-PasoPlan -Id "15" -Nombre "Copiar, verificar y mover las carpetas" -Script (Join-Path $CarpetaPasos "15-mover-carpeta.ps1") -Parametros (Nuevos-ParametrosMover @{ KitRaiz = $KitRaiz; Desde = $MoverDesde; Hasta = $MoverHasta; Aplicar = $true; Forzar = $Forzar } $CarpetaDatos $MoverSolo)) }
        "mover-borrar" { return @(Nuevo-PasoPlan -Id "15" -Nombre "Borrar el original de la mudanza" -Script (Join-Path $CarpetaPasos "15-mover-carpeta.ps1") -Parametros @{ KitRaiz = $KitRaiz; BorrarOriginal = $MoverRegistro; Aplicar = $true }) }
        "mudanza-revisar" { return @(Nuevo-PasoPlan -Id "15" -Nombre "Revisar las rutas de la mudanza" -Script (Join-Path $CarpetaPasos "15-mover-carpeta.ps1") -Parametros @{ KitRaiz = $KitRaiz; RevisarRegistro = $MoverRegistro }) }
        "mudanza-reparar" { return @(Nuevo-PasoPlan -Id "15" -Nombre "Reparar las rutas de la mudanza" -Script (Join-Path $CarpetaPasos "15-mover-carpeta.ps1") -Parametros @{ KitRaiz = $KitRaiz; RevisarRegistro = $MoverRegistro; Aplicar = $true; Forzar = $Forzar }) }
        "exportar-diagnostico" { return @(Nuevo-PasoPlan -Id "14" -Nombre "Exportar el diagnóstico" -Script (Join-Path $CarpetaPasos "14-exportar-diagnostico.ps1") -Parametros @{ KitRaiz = $KitRaiz; CarpetaDatos = $CarpetaDatos }) }
    }
}

# --- Lo que la persona elige en Inicio ---
# Una selección dice qué quiere la persona; el equipo (equipo.json) y las aplicaciones (aplicaciones.json) dicen qué
# hay. De los tres salen la propuesta inicial, la lista de lo que se hará y lo que impide instalar.

function Nueva-Seleccion {
    param(
        [bool]$InstalarGit = $false, [bool]$FijarQuotepath = $false, [bool]$InstalarPython = $false,
        [string]$Servicio = "ninguno", [string[]]$InstalarApps = @(), [string[]]$ComandosApps = @(),
        [bool]$AccesosPedidos = $false, [string]$RaicesAccesos = "", [string]$ExcluirAccesos = "", [string]$CarpetaProyectos = ""
    )
    return [PSCustomObject]@{
        instalarGit = $InstalarGit; fijarQuotepath = $FijarQuotepath; instalarPython = $InstalarPython; servicio = $Servicio
        instalarApps = @($InstalarApps | Where-Object { $_ }); comandosApps = @($ComandosApps | Where-Object { $_ })
        accesosPedidos = $AccesosPedidos; raicesAccesos = $RaicesAccesos; excluirAccesos = $ExcluirAccesos; carpetaProyectos = $CarpetaProyectos
    }
}

function Obtener-ConfiguracionGitDe {
    param([object]$Equipo)
    if ($Equipo -and $Equipo.PSObject.Properties["configuracionGit"]) { return $Equipo.configuracionGit }
    return $null
}

function Obtener-AccesoGithubDe {
    <#
      Cómo está el acceso de esta cuenta al repositorio del kit, según lo que el diagnóstico (paso 00) comprobó:
      «ok», «falta» (GitHub no deja ver el repositorio: hay que iniciar sesión o aceptar la invitación), «sin-remoto»
      (la copia del kit no tiene Git o su remoto, y un inicio de sesión no lo arregla) o «sin-comprobar» (sin red, o el
      diagnóstico no lo informó). Solo «falta» cuenta como pendiente.
    #>
    param([object]$Equipo)
    if (-not $Equipo -or -not $Equipo.PSObject.Properties["kit"] -or -not $Equipo.kit -or -not $Equipo.kit.PSObject.Properties["git"] -or -not $Equipo.kit.git) { return "sin-comprobar" }
    $git = $Equipo.kit.git
    if (-not $git.disponible) { return "sin-remoto" }
    switch ([string]$git.acceso) {
        "ok" { return "ok" }
        "sin-acceso" { return "falta" }
        "sin-remoto" { return "sin-remoto" }
        default { return "sin-comprobar" }
    }
}

function Obtener-CarpetaProyectosDe {
    # Lo que el diagnóstico encontró de la carpeta de proyectos guardada; $null si no lo informó (un equipo.json anterior).
    param([object]$Equipo)
    if ($Equipo -and $Equipo.PSObject.Properties["carpetaProyectos"]) { return $Equipo.carpetaProyectos }
    return $null
}

function Normalizar-CarpetaProyectos {
    param([string]$Ruta)
    return (([string]$Ruta).Trim().Trim('"').TrimEnd('\', '/'))
}

function Probar-RutaCompleta {
    # Una ruta con unidad (C:\...) o de red (\\servidor\recurso); una relativa o sin unidad no sirve como carpeta de proyectos.
    param([string]$Ruta)
    return ($Ruta -match '^([A-Za-z]:[\\/]|\\\\[^\\]+\\[^\\]+)')
}

function Probar-ExisteRuta {
    # Test-Path que nunca lanza: una ruta de red inalcanzable es un «no» y no una excepción (en Windows PowerShell 5.1 con ErrorActionPreference en Stop lanzaría).
    param([string]$Ruta, [ValidateSet("Container", "Leaf")][string]$Tipo = "Container")
    try { return [bool](Test-Path -LiteralPath $Ruta -PathType $Tipo -ErrorAction Stop) } catch { return $false }
}

function Obtener-ModulosFaltantes {
    # Los módulos de Python del kit (Recursos/Herramientas/modulos_python.json) que el diagnóstico comprobó y no están. Un equipo.json anterior no trae el dato: nada falta.
    param([object]$Equipo)
    if ($Equipo -and $Equipo.python -and $Equipo.PSObject.Properties["modulosFaltantes"] -and $Equipo.modulosFaltantes) { return @($Equipo.modulosFaltantes) }
    return @()
}

function Obtener-AplicacionDe {
    param([object]$Apps, [string]$Id)
    if (-not $Apps) { return $null }
    # El editor viene aparte, en informativas.
    return (@($Apps.aplicaciones) + @($Apps.informativas) | Where-Object { $_.id -eq $Id } | Select-Object -First 1)
}

function Nueva-Propuesta {
    <#
      Lo que la ventana deja marcado al terminar el diagnóstico: lo que falta y conviene, nunca lo que ya está.
      Git (requisito del kit) y Python (necesario para los comandos) se proponen si faltan; core.quotepath, si Git está
      o va a estar y no lo tiene; los comandos, en cada aplicación instalada cuyos comandos no están al día. Las
      aplicaciones de IA no se proponen: cuál usar lo decide la persona.
    #>
    param([Parameter(Mandatory = $true)][object]$Equipo, [object]$Apps = $null)
    $configuracion = Obtener-ConfiguracionGitDe $Equipo
    $quotepathMal = (-not $Equipo.git) -or ($configuracion -and $configuracion.quotepath -ne "false")
    $comandos = @()
    if ($Apps) {
        foreach ($app in @($Apps.aplicaciones)) {
            if ($app.detectada -and $app.PSObject.Properties["comandos"] -and $app.comandos.estado -ne "al día") { $comandos += [string]$app.id }
        }
    }
    return (Nueva-Seleccion -InstalarGit (-not $Equipo.git) -FijarQuotepath $quotepathMal -InstalarPython ((-not $Equipo.python) -or (@(Obtener-ModulosFaltantes $Equipo).Count -gt 0)) -ComandosApps $comandos)
}

function Obtener-Pendientes {
    <#
      Lo que la instalación hará con lo marcado, en el orden en que pasará. Es la lista que la ventana muestra
      antes de pedir la aceptación. Lo que ya está no se cuenta, aunque esté marcado.
      Las aplicaciones se describen con el catálogo de aplicaciones.ps1, que debe estar cargado.
    #>
    param([Parameter(Mandatory = $true)][object]$Equipo, [Parameter(Mandatory = $true)][object]$Seleccion, [object]$Apps = $null)
    $pendientes = @()
    $configuracion = Obtener-ConfiguracionGitDe $Equipo
    if ((Obtener-AccesoGithubDe $Equipo) -eq "falta") {
        $pendientes += "Acceso a GitHub (requisito): se abre una ventana o el navegador para iniciar sesión y se comprueba que la cuenta ve el repositorio del kit. Sin ese acceso el kit no se actualiza."
    }
    $guardada = Obtener-CarpetaProyectosDe $Equipo
    $elegida = Normalizar-CarpetaProyectos $Seleccion.carpetaProyectos
    if ($guardada -and $elegida -and -not ($guardada.existe -and (Normalizar-CarpetaProyectos $guardada.guardada) -ieq $elegida)) {
        $pendientes += "Carpeta de proyectos: guardar $elegida como la carpeta donde viven tus proyectos$(if (-not (Probar-ExisteRuta $elegida "Container")) { ' (se crea, porque no existe)' }). Los comandos del kit la usan para proponer dónde crear un proyecto nuevo."
    }
    if ($Seleccion.instalarGit -and -not $Equipo.git) {
        $pendientes += "Git, con winget (paquete Git.Git)$(if ($Seleccion.fijarQuotepath) { ', con core.quotepath en false' }). Windows puede pedir permiso de administrador."
    } elseif ($Seleccion.fijarQuotepath -and $Equipo.git -and $configuracion -and $configuracion.quotepath -ne "false") {
        $pendientes += "Git: que muestre bien los nombres con tildes y ñ (ajuste core.quotepath, con git config --global). No cambia ningún archivo."
    }
    if ($Seleccion.servicio -eq "github" -and -not $Equipo.gh) { $pendientes += "GitHub CLI, con winget (paquete GitHub.cli)." }
    if ($Seleccion.servicio -eq "gitlab" -and -not $Equipo.glab) { $pendientes += "GitLab CLI, con winget (paquete GLab.GLab)." }
    if ($Seleccion.instalarPython -and -not $Equipo.python) {
        if ($Equipo.pymanager) { $pendientes += "Python, con el gestor oficial ya instalado: pymanager install default." }
        else { $pendientes += "Python Install Manager, con winget (paquete Python.PythonInstallManager), y Python con él." }
        $pendientes += "Los módulos de Python que el kit necesita (lista en Recursos/Herramientas/modulos_python.json: PyMuPDF para los informes en PDF y Pillow para las capturas de los informes), con pip en ese Python."
    } elseif ($Seleccion.instalarPython -and @(Obtener-ModulosFaltantes $Equipo).Count -gt 0) {
        $pendientes += "Los módulos de Python que el kit necesita y este Python no tiene ($((@(Obtener-ModulosFaltantes $Equipo)) -join ', ')), con pip: python -m pip install $((@(Obtener-ModulosFaltantes $Equipo)) -join ' ')."
    }
    foreach ($id in @($Seleccion.instalarApps)) {
        $app = Obtener-AplicacionDe $Apps $id
        if ($app -and $app.detectada) { continue }
        $entrada = Obtener-EntradaCatalogo -Id $id
        if ($entrada -and $entrada.winget) {
            $origen = if ($entrada.fuente -eq "msstore") { "de Microsoft Store con winget (producto $($entrada.winget))" } else { "con winget (paquete $($entrada.winget))" }
            $pendientes += "$($entrada.nombre), $origen. $($entrada.nota)"
        }
    }
    $comandos = @($Seleccion.comandosApps)
    foreach ($id in $comandos) {
        $app = Obtener-AplicacionDe $Apps $id
        $nombre = if ($app) { $app.nombre } else { $id }
        $estado = if ($app -and $app.PSObject.Properties["comandos"]) { $app.comandos } else { $null }
        $como = if (-not $estado) { "se instalan" }
            elseif ($estado.estado -eq "al día") { "se reinstalan; ya estaban al día" }
            elseif ($estado.estado -eq "no instalados") { "se instalan, $($estado.detalle)" }
            else { "se actualizan: $($estado.detalle)" }
        $pendientes += "Comandos del kit para ${nombre}: $como."
    }
    if ($Seleccion.raicesAccesos) { $pendientes += "Accesos de VS Code para cada proyecto de $(($Seleccion.raicesAccesos -split ';' | Where-Object { $_ }) -join ', '), en la carpeta «Proyectos IA» del escritorio, con «Actualizar accesos.cmd» y «Horas por proyecto.cmd» si faltan." }
    return $pendientes
}

function Obtener-Bloqueos {
    <#
      Lo que impide instalar, cada cosa con su razón. La ventana deja el botón inactivo mientras haya algo aquí
      y muestra estas frases. Git es requisito del kit: si falta y no está marcado, bloquea.
    #>
    param([Parameter(Mandatory = $true)][object]$Equipo, [Parameter(Mandatory = $true)][object]$Seleccion, [object]$Apps = $null)
    $bloqueos = @()
    if ([int]$Equipo.fallos -gt 0) { $bloqueos += "Hay $($Equipo.fallos) problema(s) en el equipo que impiden instalar; el detalle está en las etiquetas de Equipo y en la pestaña Consola." }
    if (-not $Equipo.git -and -not $Seleccion.instalarGit) { $bloqueos += "Git es requisito del kit y falta en este equipo: márcalo para instalarlo." }
    # El editor no cuenta como aplicación de IA.
    $conIA = @(@($Apps.aplicaciones) | Where-Object { $_.detectada }).Count -gt 0 -or @($Seleccion.instalarApps | Where-Object { $_ -ne "vscode" }).Count -gt 0
    if (-not $conIA) { $bloqueos += "Elige al menos una aplicación de IA: sin ella el kit no tiene con quién trabajar. OpenCode se instala a mano; después pulsa «Volver a revisar»." }
    if (@($Seleccion.comandosApps).Count -gt 0 -and -not $Equipo.python -and -not $Seleccion.instalarPython) { $bloqueos += "Los comandos del kit necesitan Python: marca Python o desmarca los comandos." }
    if ($Seleccion.accesosPedidos -and -not $Seleccion.raicesAccesos) { $bloqueos += "Indica la carpeta que contiene tus proyectos, para los accesos del escritorio." }
    # La carpeta de proyectos es obligatoria. Solo se exige si el diagnóstico informó de ella (un equipo.json anterior no la trae).
    if (Obtener-CarpetaProyectosDe $Equipo) {
        $elegida = Normalizar-CarpetaProyectos $Seleccion.carpetaProyectos
        if (-not $elegida) { $bloqueos += "Indica la carpeta de proyectos: es donde el kit y sus comandos esperan encontrar tus proyectos." }
        elseif (-not (Probar-RutaCompleta $elegida)) { $bloqueos += "La carpeta de proyectos debe ser una ruta completa, como C:\Users\tu-usuario\Documents\Proyectos IA." }
        elseif (Probar-ExisteRuta $elegida "Leaf") { $bloqueos += "La carpeta de proyectos indicada es un archivo, no una carpeta." }
    }
    if ($bloqueos.Count -eq 0 -and @(Obtener-Pendientes -Equipo $Equipo -Seleccion $Seleccion -Apps $Apps).Count -eq 0) { $bloqueos += "No hay nada que hacer con lo marcado." }
    return $bloqueos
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
