<#
.SINOPSIS
  Ventana del instalador del kit. Diagnostica el equipo al abrir, muestra qué falta, y al aceptar
  ejecuta los pasos con el motor del núcleo recuperable en un proceso aparte, para no congelar la ventana.

.NOTAS
  -CarpetaDatos: dónde guardar planes, eventos, registros y resúmenes. Por omisión, %LOCALAPPDATA%\KitUniversal,
   fuera del kit, para que el kit no se llene de registros.
  -SoloCargar: carga la ventana y conecta sus eventos sin mostrarla; lo usan las pruebas.
  Nada se instala sin la casilla de aceptación: la confirmación la da la persona en la ventana,
  nunca un parámetro de este script.
#>
[CmdletBinding()]
param(
    [string]$CarpetaDatos = "",
    [switch]$SoloCargar
)
$ErrorActionPreference = "Stop"
$aqui = $PSScriptRoot
. (Join-Path $aqui "modulos\comun.ps1")
. (Join-Path $aqui "modulos\plan.ps1")
. (Join-Path $aqui "modulos\actualizacion.ps1")
. (Join-Path $aqui "modulos\eventos.ps1")
. (Join-Path $aqui "modulos\deteccion.ps1")
. (Join-Path $aqui "modulos\mantenimiento.ps1")
. (Join-Path $aqui "modulos\aplicaciones.ps1")
. (Join-Path $aqui "modulos\documentos.ps1")
$kit = Obtener-RaizKit
# La ventana tampoco debe mantener como directorio actual una carpeta que se moverá.
Set-Location -LiteralPath $kit
[Environment]::CurrentDirectory = $kit
$nucleo = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows"
. (Join-Path $nucleo "modulos\recuperacion-interfaz.ps1")
# El módulo del núcleo activa el modo estricto al cargarse; esta ventana no está escrita para él.
Set-StrictMode -Off

if ([Threading.Thread]::CurrentThread.GetApartmentState() -ne [Threading.ApartmentState]::STA) {
    Write-Host "ERROR: la ventana necesita PowerShell en modo STA. Ábrala con: powershell.exe -STA -File instalador.ps1"
    exit 1
}
if (-not $CarpetaDatos) { $CarpetaDatos = Join-Path $env:LOCALAPPDATA "KitUniversal" }
$carpetaLogs = Join-Path $CarpetaDatos "logs"
$powershell51 = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
# El motor lanza cada paso con powershell.exe por nombre: su carpeta tiene que estar en el PATH.
$carpeta51 = Split-Path -Parent $powershell51
if (@($env:Path -split ";") -notcontains $carpeta51) { $env:Path = "$carpeta51;$env:Path" }

Add-Type -AssemblyName PresentationFramework, PresentationCore, WindowsBase
. (Join-Path $aqui "interfaz\visor.ps1")
[xml]$xaml = Get-Content -LiteralPath (Join-Path $aqui "interfaz\ventana.xaml") -Raw -Encoding UTF8
$ventana = [Windows.Markup.XamlReader]::Load((New-Object System.Xml.XmlNodeReader $xaml))

$controlesEsperados = @(
    "Pestanas", "TabInicio", "TabProgreso", "TabConsola", "TabResumen", "TabGuias", "TabMantenimiento", "TextoEstado",
    "ChkClaude", "ChkCodex", "ChkOpencode", "CmbServicio", "TextoPendientes", "ChkAcepto",
    "BtnInstalar", "BtnDiagnosticar", "ListaPasos", "BtnDetener", "TextoConsola", "TextoResumen", "BtnGuardarResumen",
    "ListaGuias", "VisorGuia", "TextoGuiaActual", "BtnAbrirGuia", "TxtBuscarGuia", "BtnBuscarGuia", "TextoResultados", "ListaResultados", "TextoAcuerdos", "TextoAvisos", "TextoAvisoMant", "BtnVersiones", "BtnReinstalar", "BtnRetirar", "BtnDesinstalar",
    "BtnVerCambios", "BtnActualizarKit", "BtnConectarGithub", "BtnExportar", "BtnCarpetaKit", "BtnCarpetaComandos", "BtnCarpetaRegistros", "TextoRegistro", "TextoSalidaMant",
    "TabMover", "TxtMoverDesde", "BtnMoverDesde", "TxtMoverHasta", "BtnMoverHasta", "ChkMoverForzar", "BtnMoverListar", "LstMoverElementos", "BtnMoverComprobar", "BtnMoverAplicar", "BtnMoverBorrar", "BtnMoverRevisar", "BtnMoverReparar", "TextoUltimaMudanza", "TextoEstadoMover", "TextoSalidaMover",
    "ChkInstClaude", "ChkInstCodex", "ChkInstVscode", "TextoManual", "ChkAccesos", "TxtRaices", "TxtExcluir",
    "TextoAppClaude", "TextoAppCodex", "TextoAppOpencode", "TextoPython", "ChkPython", "TextoGit", "ChkGit", "ChkQuotepath", "TextoVscode", "TextoBloqueo",
    "PanelEquipo", "ExpAvisos", "EstadoClaude", "EstadoCodex", "EstadoOpencode", "ComandosEstadoClaude", "ComandosEstadoCodex", "ComandosEstadoOpencode",
    "FilaPython", "FilaGit", "FilaQuotepath", "ExpOpcional", "PanelAccesos",
    "FilaGithub", "TextoGithub", "TextoAyudaGithub", "FilaCarpeta", "TxtCarpetaProyectos", "BtnCarpetaProyectos"
)
$c = @{}
foreach ($nombre in $controlesEsperados) {
    $control = $ventana.FindName($nombre)
    if ($null -eq $control) { throw "Falta el control '$nombre' en interfaz\ventana.xaml" }
    $c[$nombre] = $control
}
# Se abre maximizada: ocupa el área útil de la pantalla, cualquiera sea su resolución.
$ventana.WindowState = [System.Windows.WindowState]::Maximized

$casillas = [ordered]@{ "claude-code" = $c.ChkClaude; "codex" = $c.ChkCodex; "opencode" = $c.ChkOpencode }
$textosApp = [ordered]@{ "claude-code" = $c.TextoAppClaude; "codex" = $c.TextoAppCodex; "opencode" = $c.TextoAppOpencode }
$estadosApp = [ordered]@{ "claude-code" = $c.EstadoClaude; "codex" = $c.EstadoCodex; "opencode" = $c.EstadoOpencode }
$comandosApp = [ordered]@{ "claude-code" = $c.ComandosEstadoClaude; "codex" = $c.ComandosEstadoCodex; "opencode" = $c.ComandosEstadoOpencode }
# Solo las que tienen un instalador documentado por su fabricante (aplicaciones.ps1).
$instalables = [ordered]@{ "claude-code" = $c.ChkInstClaude; "codex" = $c.ChkInstCodex }
# La carpeta de proyectos que se propone: la que ya quedó guardada en este equipo o, si no hay, Documentos\Proyectos IA.
$proyectosPorOmision = Join-Path ([Environment]::GetFolderPath("MyDocuments")) "Proyectos IA"
$textosEstado = @{ pendiente = "Pendiente"; en_curso = "En curso…"; correcto = "Hecho"; omitido = "Ya estaba (omitido)"; fallido = "Falló"; bloqueado = "No se ejecutó: depende de otro paso" }

$script:ejecucion = $null
$script:equipo = $null
$script:apps = $null
$script:pendientes = @()
$script:bloqueos = @()
# Las acciones de Mantenimiento sobre comandos van a las aplicaciones instaladas y a las que ya tienen comandos.
$script:appsMantenimiento = @()
# La última comprobación de la mudanza que salió bien: Mover solo se habilita mientras las carpetas y la casilla sigan siendo esas.
$script:moverComprobado = $null
# La última mudanza completa cuyo original sigue sin borrar (se descubre leyendo la carpeta de registros de las mudanzas).
$script:ultimaMudanza = $null
# El registro de la última mudanza que copió (completa o no, con el original borrado o no): es lo que se revisa y se repara (RK-112).
$script:mudanzaARevisar = $null
# Si la última revisión de rutas encontró restos: solo entonces se ofrece reparar.
$script:revisionConRestos = $false
$script:ultimoResumen = @()

$coloresInsignia = @{
    ok = @("#1F3A2B", "#7EE2A8"); falta = @("#3A2A1F", "#F0B37E"); aviso = @("#3A341F", "#E5C07B"); neutro = @("#2F3238", "#A9ADB4")
}

function Poner-Insignia {
    # Una etiqueta de estado con su color y, al pasar el mouse, el detalle.
    param([object]$Control, [string]$Texto, [string]$Tipo = "neutro", [string]$Ayuda = "")
    $par = $coloresInsignia[$Tipo]
    $Control.Text = $Texto
    $Control.Background = Obtener-Pincel $par[0]
    $Control.Foreground = Obtener-Pincel $par[1]
    $Control.ToolTip = $(if ($Ayuda) { $Ayuda } else { $null })
    $Control.Visibility = $(if ($Texto) { "Visible" } else { "Collapsed" })
}

function Agregar-Ficha {
    # Una ficha del equipo: lo esencial a la vista y el detalle al pasar el mouse.
    param([string]$Texto, [string]$Tipo = "ok", [string]$Ayuda = "")
    $marca = switch ($Tipo) { "ok" { "✓ " } "falta" { "✕ " } "aviso" { "! " } default { "" } }
    $ficha = New-Object System.Windows.Controls.TextBlock
    $ficha.Style = $ventana.FindResource("Insignia")
    $ficha.Margin = New-Object System.Windows.Thickness 0, 0, 6, 4
    Poner-Insignia -Control $ficha -Texto ($marca + $Texto) -Tipo $Tipo -Ayuda $Ayuda
    [void]$c.PanelEquipo.Children.Add($ficha)
}

function Escribir-Estado { param([string]$Texto) $c.TextoEstado.Text = $Texto }

function Agregar-Consola {
    param([string]$Linea)
    $c.TextoConsola.AppendText($Linea + "`r`n")
    $c.TextoConsola.ScrollToEnd()
}

function Probar-EnCurso { return ($null -ne $script:ejecucion -and -not $script:ejecucion.Terminada) }

function Buscar-UltimaMudanza {
    # La mudanza más reciente que terminó COMPLETA y cuyo original no se ha borrado; la deja en $script:ultimaMudanza.
    $script:ultimaMudanza = $null
    $script:mudanzaARevisar = $null
    $base = Join-Path $CarpetaDatos "mudanzas"
    if (Test-Path -LiteralPath $base -PathType Container) {
        foreach ($carpeta in @(Get-ChildItem -LiteralPath $base -Directory | Sort-Object Name -Descending)) {
            $archivo = Join-Path $carpeta.FullName "resultado.json"
            if (-not (Test-Path -LiteralPath $archivo -PathType Leaf)) { continue }
            try { $datos = Get-Content -LiteralPath $archivo -Raw -Encoding UTF8 | ConvertFrom-Json } catch { continue }
            if (-not $script:mudanzaARevisar -and $datos.modo -eq "copiar" -and ($datos.estado -eq "COMPLETA" -or $datos.estado -eq "INCOMPLETA")) {
                $script:mudanzaARevisar = [PSCustomObject]@{ Carpeta = $carpeta.FullName; Antes = [string]$datos.antes; Despues = [string]$datos.despues; Inicio = [string]$datos.inicio; Estado = [string]$datos.estado }
            }
            if ($datos.estado -eq "COMPLETA" -and $datos.modo -eq "copiar" -and -not $datos.original_borrado) {
                $script:ultimaMudanza = [PSCustomObject]@{ Carpeta = $carpeta.FullName; Antes = [string]$datos.antes; Despues = [string]$datos.despues; Inicio = [string]$datos.inicio }
                break
            }
        }
    }
    if ($script:ultimaMudanza) {
        $c.TextoUltimaMudanza.Text = ("Mudanza completa y verificada del {0}: el original sigue en {1}. Cuando lo haya evaluado, «Borrar el original» lo quita después de comprobar de nuevo que no cambió. Registro: {2}" -f $script:ultimaMudanza.Inicio.Replace("T", " "), $script:ultimaMudanza.Antes, $script:ultimaMudanza.Carpeta)
    } else {
        $c.TextoUltimaMudanza.Text = "No hay una mudanza completa con el original pendiente de borrar."
    }
}

function Obtener-SeleccionMover {
    # Qué se lleva: "*" si todo (la lista no se mostró o todo está marcado); si no, los nombres marcados separados por «|», o "" si no hay ninguno.
    if ($c.LstMoverElementos.Visibility -ne "Visible" -or $c.LstMoverElementos.Items.Count -eq 0) { return "*" }
    $marcados = @($c.LstMoverElementos.Items | Where-Object { $_.IsChecked -eq $true } | ForEach-Object { [string]$_.Tag })
    if ($marcados.Count -eq $c.LstMoverElementos.Items.Count) { return "*" }
    return ($marcados -join "|")
}

function Limpiar-ListaMover {
    $c.LstMoverElementos.Items.Clear()
    $c.LstMoverElementos.Visibility = "Collapsed"
}

function Llenar-ListaMover {
    param([object[]]$Elementos)
    $c.LstMoverElementos.Items.Clear()
    foreach ($e in $Elementos) {
        $peso = if ([double]$e.bytes -ge 1GB) { "{0:N2} GB" -f ([double]$e.bytes / 1GB) } elseif ([double]$e.bytes -ge 1MB) { "{0:N0} MB" -f ([double]$e.bytes / 1MB) } else { "{0:N0} KB" -f ([double]$e.bytes / 1KB) }
        $casilla = New-Object System.Windows.Controls.CheckBox
        $casilla.Content = ("{0}   ·   {1}   ·   {2}{3}" -f $e.nombre, $peso, $e.git, $(if ($e.choca) { "   ·   YA EXISTE en el destino: no se sobrescribe" } else { "" }))
        $casilla.Tag = [string]$e.nombre
        $casilla.IsChecked = $true
        $casilla.Foreground = Obtener-Pincel "#E6E6E6"
        $casilla.Add_Click({ Actualizar-Controles })
        [void]$c.LstMoverElementos.Items.Add($casilla)
    }
    $c.LstMoverElementos.Visibility = "Visible"
}

function Obtener-FirmaMudanza {
    return ("{0}|{1}|{2}|{3}" -f $c.TxtMoverDesde.Text.Trim(), $c.TxtMoverHasta.Text.Trim(), ($c.ChkMoverForzar.IsChecked -eq $true), (Obtener-SeleccionMover))
}

function Probar-MudanzaComprobada {
    return ($null -ne $script:moverComprobado) -and ($script:moverComprobado -eq (Obtener-FirmaMudanza))
}

function Actualizar-Controles {
    $enCurso = Probar-EnCurso
    $hayApps = $script:appsMantenimiento.Count -gt 0
    # Instalar exige algo que hacer, ningún bloqueo y la aceptación de la persona.
    $c.BtnInstalar.IsEnabled = (-not $enCurso) -and ($null -ne $script:equipo) -and ($script:bloqueos.Count -eq 0) -and ($script:pendientes.Count -gt 0) -and ($c.ChkAcepto.IsChecked -eq $true)
    $c.BtnDiagnosticar.IsEnabled = -not $enCurso
    $c.BtnDetener.IsEnabled = $enCurso -and ($script:ejecucion.Tipo -eq "instalacion") -and -not $script:ejecucion.DetencionPedida
    foreach ($boton in @($c.BtnVersiones, $c.BtnReinstalar, $c.BtnRetirar, $c.BtnDesinstalar)) { $boton.IsEnabled = (-not $enCurso) -and $hayApps }
    foreach ($boton in @($c.BtnVerCambios, $c.BtnActualizarKit, $c.BtnConectarGithub, $c.BtnExportar)) { $boton.IsEnabled = -not $enCurso }
    $hayCarpetas = ($c.TxtMoverDesde.Text.Trim().Length -gt 0) -and ($c.TxtMoverHasta.Text.Trim().Length -gt 0)
    $haySeleccion = (Obtener-SeleccionMover) -ne ""
    $c.BtnMoverListar.IsEnabled = (-not $enCurso) -and ($c.TxtMoverDesde.Text.Trim().Length -gt 0)
    $c.BtnMoverComprobar.IsEnabled = (-not $enCurso) -and $hayCarpetas -and $haySeleccion
    $c.BtnMoverAplicar.IsEnabled = (-not $enCurso) -and $hayCarpetas -and $haySeleccion -and (Probar-MudanzaComprobada)
    $c.BtnMoverBorrar.IsEnabled = (-not $enCurso) -and ($null -ne $script:ultimaMudanza)
    $c.BtnMoverRevisar.IsEnabled = (-not $enCurso) -and ($null -ne $script:mudanzaARevisar)
    $c.BtnMoverReparar.IsEnabled = (-not $enCurso) -and ($null -ne $script:mudanzaARevisar) -and $script:revisionConRestos
    foreach ($control in @($c.TxtMoverDesde, $c.TxtMoverHasta, $c.BtnMoverDesde, $c.BtnMoverHasta, $c.ChkMoverForzar, $c.LstMoverElementos)) { $control.IsEnabled = -not $enCurso }
    foreach ($casilla in $casillas.Values) { $casilla.IsEnabled = -not $enCurso }
    $c.CmbServicio.IsEnabled = -not $enCurso
    $c.ChkAcepto.IsEnabled = -not $enCurso
    foreach ($control in @($c.ChkInstClaude, $c.ChkInstCodex, $c.ChkInstVscode, $c.ChkAccesos, $c.TxtRaices, $c.TxtExcluir, $c.ChkPython, $c.ChkGit, $c.ChkQuotepath, $c.TxtCarpetaProyectos, $c.BtnCarpetaProyectos)) { $control.IsEnabled = -not $enCurso }
    if ($script:requiereReabrir) {
        $c.Pestanas.IsEnabled = $false
        foreach ($control in $c.Values) {
            if ($control -is [System.Windows.Controls.Button]) { $control.IsEnabled = $false }
        }
    }
}

function Obtener-Servicio {
    $elegido = $c.CmbServicio.SelectedItem
    if ($null -eq $elegido) { return "ninguno" }
    return [string]$elegido.Tag
}

function Obtener-PorInstalar {
    $ids = @(foreach ($id in $instalables.Keys) { if ($instalables[$id].IsChecked -eq $true -and $instalables[$id].Visibility -eq "Visible") { $id } })
    # El editor no tiene casilla de comandos: va aparte de las aplicaciones de IA.
    if ($c.ChkInstVscode.IsChecked -eq $true -and $c.ChkInstVscode.Visibility -eq "Visible") { $ids += "vscode" }
    return $ids
}

function Probar-Marcada {
    # Una casilla cuenta solo si se ve y está marcada: las ocultas son de algo que ya está en el equipo.
    param([object]$Casilla)
    return ($Casilla.Visibility -eq "Visible" -and $Casilla.IsChecked -eq $true)
}

function Obtener-RaicesAccesos {
    # Los accesos parten de la carpeta de proyectos y suman las otras carpetas que la persona indicó.
    $partes = @($c.TxtCarpetaProyectos.Text) + @($c.TxtRaices.Text -split ";")
    # Sin barra final: el motor pasa cada parámetro por línea de órdenes y una barra antes de la comilla de cierre la escaparía.
    $limpias = @($partes | ForEach-Object { Normalizar-CarpetaProyectos $_ } | Where-Object { $_ })
    $unicas = [System.Collections.Generic.List[string]]::new()
    foreach ($ruta in $limpias) { if (-not ($unicas | Where-Object { $_ -ieq $ruta })) { $unicas.Add($ruta) } }
    return ($unicas -join ";")
}

function Obtener-SeleccionVentana {
    $pedidos = $c.ChkAccesos.IsChecked -eq $true
    return (Nueva-Seleccion -InstalarGit (Probar-Marcada $c.ChkGit) -FijarQuotepath (Probar-Marcada $c.ChkQuotepath) -InstalarPython (Probar-Marcada $c.ChkPython) `
        -Servicio (Obtener-Servicio) -InstalarApps (Obtener-PorInstalar) -ComandosApps @(foreach ($id in $casillas.Keys) { if ($casillas[$id].IsChecked -eq $true) { $id } }) `
        -AccesosPedidos $pedidos -RaicesAccesos $(if ($pedidos) { Obtener-RaicesAccesos } else { "" }) -ExcluirAccesos $c.TxtExcluir.Text.Trim() -CarpetaProyectos (Normalizar-CarpetaProyectos $c.TxtCarpetaProyectos.Text))
}

function Actualizar-Pendientes {
    if ($null -eq $script:equipo) { $script:pendientes = @(); $script:bloqueos = @(); Actualizar-Controles; return }
    $seleccion = Obtener-SeleccionVentana
    $script:pendientes = @(Obtener-Pendientes -Equipo $script:equipo -Seleccion $seleccion -Apps $script:apps)
    $script:bloqueos = @(Obtener-Bloqueos -Equipo $script:equipo -Seleccion $seleccion -Apps $script:apps)
    $c.TextoBloqueo.Text = ($script:bloqueos | ForEach-Object { "• $_" }) -join "`r`n"
    if ($script:pendientes.Count -eq 0) {
        $c.TextoPendientes.Text = "Nada marcado: lo necesario ya está en el equipo."
        $c.ChkAcepto.Visibility = "Collapsed"
        $c.TextoAcuerdos.Visibility = "Collapsed"
    } else {
        $c.TextoPendientes.Text = ($script:pendientes | ForEach-Object { "- $_" }) -join "`r`n"
        $c.ChkAcepto.Visibility = "Visible"
        $c.TextoAcuerdos.Visibility = "Visible"
    }
    Actualizar-Controles
}

function Refrescar-Pasos {
    $filas = @(foreach ($paso in $script:ejecucion.Resumen.pasos.Values) {
        [PSCustomObject]@{ id = $paso.id; nombre = $paso.nombre; estadoTexto = $textosEstado[$paso.estado]; duracion = $paso.duracion }
    })
    $c.ListaPasos.ItemsSource = $filas
}

function Iniciar-Motor {
    param([string]$Tipo, [object[]]$Plan, [string]$Carpeta, [string]$RutaMotor = "")
    New-Item -ItemType Directory -Path $Carpeta -Force | Out-Null
    $rutaPlan = Join-Path $Carpeta "plan.json"
    $rutaEventos = Join-Path $Carpeta "eventos.jsonl"
    $rutaDetencion = Join-Path $Carpeta "detener.solicitud"
    Guardar-Plan -Plan $Plan -Ruta $rutaPlan
    if (-not $RutaMotor) { $RutaMotor = Join-Path $nucleo "motor-instalacion.ps1" }
    $argumentos = Obtener-ArgumentosMotor -Motor $RutaMotor -RutaPlan $rutaPlan -RutaEventos $rutaEventos -CarpetaLogs (Join-Path $Carpeta "logs") -RutaDetencion $rutaDetencion
    $proceso = Start-Process -FilePath $powershell51 -ArgumentList $argumentos -WindowStyle Hidden -WorkingDirectory $Carpeta -PassThru
    $script:ejecucion = @{
        Tipo = $Tipo; Proceso = $proceso; Carpeta = $Carpeta; RutaEventos = $rutaEventos; RutaDetencion = $rutaDetencion
        Posicion = 0L; Resumen = (Nuevo-Resumen -Plan $Plan); Terminada = $false; DetencionPedida = $false
    }
    if ($Tipo -eq "instalacion") { Refrescar-Pasos }
    Actualizar-Controles
    $temporizador.Start()
}

function Iniciar-Diagnostico {
    $carpeta = Join-Path $CarpetaDatos ("ejecuciones\{0}-diagnostico" -f (Get-Date -Format "yyyyMMdd-HHmmss"))
    $plan = Nuevo-PlanDiagnostico -CarpetaPasos (Join-Path $aqui "pasos") -CarpetaResultados (Join-Path $carpeta "resultados") -KitRaiz $kit
    $script:equipo = $null
    Escribir-Estado "Revisando el equipo…"
    $c.PanelEquipo.Children.Clear()
    Agregar-Ficha -Texto "Revisando…" -Tipo "neutro"
    Agregar-Consola "=== Diagnóstico del equipo ==="
    Iniciar-Motor -Tipo "diagnostico" -Plan $plan -Carpeta $carpeta
}

function Leer-Json {
    param([string]$Ruta)
    if (-not (Test-Path -LiteralPath $Ruta -PathType Leaf)) { return $null }
    try { return (Get-Content -LiteralPath $Ruta -Raw -Encoding UTF8 | ConvertFrom-Json) } catch { return $null }
}

function Mostrar-Diagnostico {
    $resultados = Join-Path $script:ejecucion.Carpeta "resultados"
    $equipo = Leer-Json (Join-Path $resultados "equipo.json")
    $apps = Leer-Json (Join-Path $resultados "aplicaciones.json")
    if ($null -eq $equipo) {
        $c.PanelEquipo.Children.Clear()
        Agregar-Ficha -Texto "No se pudo revisar el equipo" -Tipo "falta" -Ayuda "El detalle está en la pestaña Consola. Pulse «Volver a revisar» para intentarlo de nuevo."
        Escribir-Estado "El diagnóstico no terminó. Revise la consola y vuelva a intentarlo."
        Actualizar-Pendientes
        return
    }
    $c.PanelEquipo.Children.Clear()
    Agregar-Ficha -Texto "Windows" -Tipo "ok" -Ayuda "Windows $($equipo.windows)"
    if ($equipo.kit.valido) { Agregar-Ficha -Texto "Kit $($equipo.kit.version)" -Tipo "ok" -Ayuda "El kit está en $($equipo.kit.ruta)" }
    else { Agregar-Ficha -Texto "Kit incompleto" -Tipo "falta" -Ayuda "Faltan archivos del kit en $($equipo.kit.ruta). Copie de nuevo la carpeta completa." }
    if ($equipo.escritura) { Agregar-Ficha -Texto "Escritura" -Tipo "ok" -Ayuda "Puede escribir en su carpeta de usuario, donde quedan los registros del instalador." }
    else { Agregar-Ficha -Texto "Sin escritura" -Tipo "falta" -Ayuda "No se puede escribir en la carpeta de usuario: el instalador no puede guardar sus registros." }
    if ($equipo.winget) { Agregar-Ficha -Texto "winget" -Tipo "ok" -Ayuda "Instala programas por línea de órdenes. Está en $($equipo.winget)" }
    else { Agregar-Ficha -Texto "Sin winget" -Tipo "falta" -Ayuda "Sin winget no se pueden instalar Git, Python ni las aplicaciones desde aquí. Viene con «Instalador de aplicación», de Microsoft Store." }
    if ($equipo.navegador) { Agregar-Ficha -Texto $equipo.navegador -Tipo "ok" -Ayuda "Navegador para generar los informes en PDF." }
    else { Agregar-Ficha -Texto "Sin navegador" -Tipo "aviso" -Ayuda "Hace falta Edge o Chrome para generar los informes en PDF." }
    if ($equipo.gh) { Agregar-Ficha -Texto "GitHub CLI" -Tipo "ok" -Ayuda $equipo.gh }
    if ($equipo.glab) { Agregar-Ficha -Texto "GitLab CLI" -Tipo "ok" -Ayuda $equipo.glab }
    $script:equipo = $equipo

    # Requisitos: el acceso al repositorio del kit en GitHub y la carpeta de proyectos.
    $acceso = Obtener-AccesoGithubDe $equipo
    switch ($acceso) {
        "ok" { Poner-Insignia -Control $c.TextoGithub -Texto "Conectado" -Tipo "ok" -Ayuda "Esta cuenta ve el repositorio del kit en GitHub." }
        "falta" { Poner-Insignia -Control $c.TextoGithub -Texto "Falta acceso" -Tipo "falta" -Ayuda "GitHub no deja ver el repositorio del kit a esta cuenta. Instalar abre el inicio de sesión; si la cuenta aún no es colaboradora, acepta la invitación del responsable (llega por correo y en github.com/notifications)." }
        "sin-remoto" { Poner-Insignia -Control $c.TextoGithub -Texto "Sin repositorio" -Tipo "falta" -Ayuda "Esta copia del kit no tiene Git o su remoto, así que no podrá recibir actualizaciones. El kit se obtiene con git clone desde el repositorio privado." }
        default { Poner-Insignia -Control $c.TextoGithub -Texto "Sin comprobar" -Tipo "aviso" -Ayuda "No se pudo consultar GitHub (sin red o sin respuesta). Pulsa «Volver a revisar» cuando haya conexión." }
    }
    if (-not $c.TxtCarpetaProyectos.Text.Trim()) {
        $guardada = Obtener-CarpetaProyectosDe $equipo
        $c.TxtCarpetaProyectos.Text = if ($guardada -and $guardada.guardada) { [string]$guardada.guardada } else { $proyectosPorOmision }
    }

    $script:apps = $apps
    $propuesta = Nueva-Propuesta -Equipo $equipo -Apps $apps
    $script:appsMantenimiento = @()
    foreach ($id in $casillas.Keys) {
        $app = Obtener-AplicacionDe $apps $id
        $entrada = Obtener-EntradaCatalogo -Id $id
        $estadoComandos = if ($app -and $app.PSObject.Properties["comandos"]) { $app.comandos } else { $null }
        $instalada = [bool]($app -and $app.detectada)
        if ($instalada) { Poner-Insignia -Control $estadosApp[$id] -Texto "Instalada" -Tipo "ok" -Ayuda $app.evidencia }
        else { Poner-Insignia -Control $estadosApp[$id] -Texto "No instalada" -Tipo "neutro" -Ayuda $entrada.nota }
        if ($estadoComandos) {
            $etiqueta, $tipo = switch ($estadoComandos.estado) {
                "al día" { "Comandos al día", "ok" }
                "no instalados" { "Sin comandos", $(if ($instalada) { "falta" } else { "neutro" }) }
                "incompletos" { "Comandos incompletos", "aviso" }
                "atrasados" { "Comandos atrasados", "aviso" }
                "otra copia" { "Comandos de otra copia", "aviso" }
                default { $estadoComandos.estado, "neutro" }
            }
            Poner-Insignia -Control $comandosApp[$id] -Texto $etiqueta -Tipo $tipo -Ayuda "Comandos del kit: $($estadoComandos.detalle)."
        } else { Poner-Insignia -Control $comandosApp[$id] -Texto "" }
        $detalle = if ($instalada) { "Instalada: $($app.evidencia)." } else { "No está instalada." }
        $textosApp[$id].ToolTip = "$detalle`n`n$($entrada.nota)$(if ($estadoComandos) { "`n`nComandos del kit: $($estadoComandos.estado), $($estadoComandos.detalle)." })"
        $casillas[$id].IsChecked = ($propuesta.comandosApps -contains $id)
        if ($instalada -or ($estadoComandos -and $estadoComandos.estado -ne "no instalados")) { $script:appsMantenimiento += $id }
    }
    foreach ($id in $instalables.Keys) {
        $app = Obtener-AplicacionDe $apps $id
        $falta = $app -and -not $app.detectada
        $instalables[$id].Visibility = $(if ($falta) { "Visible" } else { "Collapsed" })
        $instalables[$id].IsChecked = $false
        $entrada = Obtener-EntradaCatalogo -Id $id
        $instalables[$id].ToolTip = "Con $(if ($entrada.fuente -eq 'msstore') { "Microsoft Store (producto $($entrada.winget))" } else { "winget (paquete $($entrada.winget))" }). $($entrada.nota)"
    }
    $opencode = Obtener-AplicacionDe $apps "opencode"
    $c.TextoManual.Visibility = $(if ($opencode -and -not $opencode.detectada) { "Visible" } else { "Collapsed" })
    $c.TextoManual.ToolTip = "Su fabricante no ofrece una instalación que el instalador pueda comprobar. $((Obtener-EntradaCatalogo -Id 'opencode').manual)`n`nDespués, pulse «Volver a revisar»."

    $modulosFaltan = @(Obtener-ModulosFaltantes $equipo)
    $faltaPyMuPDF = $modulosFaltan.Count -gt 0
    if ($equipo.python -and $faltaPyMuPDF) { Poner-Insignia -Control $c.TextoPython -Texto "Python $($equipo.python.version), sin $($modulosFaltan -join ', ')" -Tipo "falta" -Ayuda "$($equipo.python.ruta)`nEl kit necesita esos módulos de Python (informes en PDF y logo)." }
    elseif ($equipo.python) { Poner-Insignia -Control $c.TextoPython -Texto "Python $($equipo.python.version)" -Tipo "ok" -Ayuda $equipo.python.ruta }
    else { Poner-Insignia -Control $c.TextoPython -Texto "Falta" -Tipo "falta" }
    $c.ChkPython.Visibility = $(if ($equipo.python -and -not $faltaPyMuPDF) { "Collapsed" } else { "Visible" })
    $c.ChkPython.ToolTip = if ($equipo.python) { "Instala con pip los módulos de Python que el kit necesita y este Python no tiene." } elseif ($equipo.pymanager) { "Con el gestor oficial de Python, que ya está en el equipo; después, los módulos del kit con pip." } else { "Con el gestor oficial de Python (winget, paquete Python.PythonInstallManager); después, los módulos del kit con pip." }
    $c.ChkPython.IsChecked = $propuesta.instalarPython
    $configuracionGit = Obtener-ConfiguracionGitDe $equipo
    if ($equipo.git) { Poner-Insignia -Control $c.TextoGit -Texto "Instalado" -Tipo "ok" -Ayuda $equipo.git }
    else { Poner-Insignia -Control $c.TextoGit -Texto "Falta" -Tipo "falta" }
    $c.ChkGit.Visibility = $(if ($equipo.git) { "Collapsed" } else { "Visible" })
    $c.ChkGit.IsChecked = $propuesta.instalarGit
    $quotepathMal = (-not $equipo.git) -or ($configuracionGit -and $configuracionGit.quotepath -ne "false")
    $c.ChkQuotepath.Visibility = $(if ($quotepathMal) { "Visible" } else { "Collapsed" })
    $c.FilaQuotepath.Visibility = $c.ChkQuotepath.Visibility
    $c.ChkQuotepath.IsChecked = $propuesta.fijarQuotepath
    $vscode = if ($apps) { @($apps.informativas) | Where-Object { $_.id -eq "vscode" } | Select-Object -First 1 } else { $null }
    if ($vscode -and $vscode.detectada) { Poner-Insignia -Control $c.TextoVscode -Texto "Instalado" -Tipo "ok" -Ayuda $vscode.evidencia }
    else { Poner-Insignia -Control $c.TextoVscode -Texto "Falta" -Tipo "falta" -Ayuda "Los accesos abren cada proyecto en VS Code. $((Obtener-EntradaCatalogo -Id 'vscode').manual)" }
    $c.ChkInstVscode.Visibility = $(if ($vscode -and -not $vscode.detectada) { "Visible" } else { "Collapsed" })
    $c.ChkInstVscode.IsChecked = $false
    $c.ChkInstVscode.ToolTip = "Con winget (paquete $((Obtener-EntradaCatalogo -Id 'vscode').winget)), instalador de usuario: no pide administrador. $((Obtener-EntradaCatalogo -Id 'vscode').nota)"
    $avisos = @(Obtener-AvisosEquipo -AvisosKit @($equipo.kit.avisos) -ConfiguracionGit $equipo.configuracionGit -Modelo $equipo.modeloClaude)
    $c.TextoAvisos.Text = ($avisos | ForEach-Object { "• $_" }) -join "`r`n"
    $c.ExpAvisos.Header = "⚠  $($avisos.Count) aviso$(if ($avisos.Count -ne 1) { 's' }) sobre el equipo: pulse para verlos"
    $c.ExpAvisos.Foreground = Obtener-Pincel "#E5C07B"
    $c.ExpAvisos.Visibility = $(if ($avisos.Count -gt 0) { "Visible" } else { "Collapsed" })
    if ([int]$equipo.fallos -gt 0) { Escribir-Estado "Hay $($equipo.fallos) problema(s) que impiden instalar. El detalle está en la pestaña Consola." }
    else { Escribir-Estado "Equipo revisado. Revise lo marcado, acepte y pulse Instalar. Pase el mouse sobre ⓘ para ver para qué sirve cada cosa." }
    Actualizar-Pendientes
}

function Terminar-Ejecucion {
    $temporizador.Stop()
    $script:ejecucion.Terminada = $true
    $resumen = $script:ejecucion.Resumen
    if (-not $resumen.terminado) { $resumen.resultado = "interrumpido"; $resumen.mensajeFinal = "El motor terminó sin informar el final." }
    if ($script:ejecucion.Tipo -eq "diagnostico") {
        Mostrar-Diagnostico
    } elseif ($script:ejecucion.Tipo -like "mantenimiento-*") {
        Mostrar-Registro
        $c.TextoSalidaMant.AppendText("`r`n")
        Escribir-Estado "Mantenimiento terminado: $($resumen.resultado)."
    } elseif ($script:ejecucion.Tipo -like "mover-*") {
        Terminar-Mudanza -Resumen $resumen
    } else {
        Refrescar-Pasos
        $script:ultimoResumen = @(Formatear-Resumen $resumen)
        $c.TextoResumen.Text = $script:ultimoResumen -join "`r`n"
        try { $script:ultimoResumen | Set-Content -LiteralPath (Join-Path $script:ejecucion.Carpeta "resumen.txt") -Encoding UTF8 } catch { Agregar-Consola "AVISO: no se pudo guardar el resumen: $($_.Exception.Message)" }
        $c.BtnGuardarResumen.IsEnabled = $true
        $c.Pestanas.SelectedItem = $c.TabResumen
        Mostrar-Registro
        Escribir-Estado "Instalación terminada: $($resumen.resultado). Pulse «Volver a revisar» en Inicio para ver cómo quedó."
    }
    if ($script:ejecucion.ActualizandoKit -and (Probar-ReaperturaNecesaria -CarpetaInstalador $aqui)) {
        $script:requiereReabrir = $true
        $aviso = "La estructura del kit cambió. Cierre y vuelva a abrir Instalador del kit.cmd. Resultado del plan: $($resumen.resultado); revise los avisos pendientes."
        Agregar-Consola $aviso; $c.TextoSalidaMant.AppendText($aviso + "`r`n"); Escribir-Estado $aviso
    }
    Actualizar-Controles
}

function Procesar-Eventos {
    if (-not (Probar-EnCurso)) { return }
    $terminoProceso = $script:ejecucion.Proceso.HasExited
    $lectura = Leer-EventosNuevos -Ruta $script:ejecucion.RutaEventos -Posicion $script:ejecucion.Posicion
    $script:ejecucion.Posicion = $lectura.Posicion
    foreach ($evento in $lectura.Eventos) {
        Aplicar-Evento -Resumen $script:ejecucion.Resumen -Evento $evento
        switch ([string]$evento.tipo) {
            "salida" {
                Agregar-Consola ("[{0}] {1}" -f $evento.id, $evento.mensaje)
                if ($script:ejecucion.Tipo -like "mantenimiento-*") { $c.TextoSalidaMant.AppendText([string]$evento.mensaje + "`r`n"); $c.TextoSalidaMant.ScrollToEnd() }
                if ($script:ejecucion.Tipo -like "mover-*") {
                    $c.TextoSalidaMover.AppendText([string]$evento.mensaje + "`r`n"); $c.TextoSalidaMover.ScrollToEnd()
                    if ([string]$evento.mensaje -like "REVISION_DE_RUTAS: CON_RESTOS*") { $script:ejecucion.RevisionConRestos = $true }
                    if ([string]$evento.mensaje -like "REVISION_DE_RUTAS: SIN_RESTOS*") { $script:ejecucion.RevisionSinRestos = $true }
                    if ([string]$evento.mensaje -like "LISTO_PARA_MOVER: SI*") { $script:ejecucion.ListoParaMover = $true }
                    if ([string]$evento.mensaje -like "LISTO_PARA_MOVER: NO*") { $script:ejecucion.MotivoNoListo = ([string]$evento.mensaje).Substring("LISTO_PARA_MOVER: NO".Length).Trim().Trim("(", ")") }
                }
            }
            "paso_iniciado" {
                Agregar-Consola ("--- Paso {0}: {1}" -f $evento.id, $evento.mensaje)
                if ($script:ejecucion.Tipo -like "mantenimiento-*") { $c.TextoSalidaMant.AppendText("--- " + [string]$evento.mensaje + "`r`n") }
            }
            "paso_fallido" { Agregar-Consola ("!!! Paso {0}: {1}" -f $evento.id, $evento.mensaje) }
            "paso_bloqueado" { Agregar-Consola ("!!! Paso {0}: {1}" -f $evento.id, $evento.mensaje) }
            "motor_finalizado" { Agregar-Consola ("=== {0}" -f $evento.mensaje) }
        }
    }
    if ($script:ejecucion.Tipo -eq "instalacion" -and $lectura.Eventos.Count -gt 0) { Refrescar-Pasos }
    # Se termina cuando el motor informa su final o cuando su proceso ya salió y se leyó todo lo que escribió.
    if ($script:ejecucion.Resumen.terminado -or $terminoProceso) { Terminar-Ejecucion }
}

function Mostrar-Registro {
    $entradas = @(Leer-RegistroInstalacion $CarpetaDatos)
    if ($entradas.Count -eq 0) { $c.TextoRegistro.Text = "Todavía no se instaló nada con este instalador."; return }
    $c.TextoRegistro.Text = ($entradas | ForEach-Object { "{0}  {1}  (vía {2})" -f ([string]$_.fecha).Substring(0, 16).Replace("T", " "), $_.que, $_.via }) -join "`r`n"
}

function Iniciar-Mantenimiento {
    param([string]$Accion, [bool]$Confirmado = $false)
    $aplicaciones = @($script:appsMantenimiento)
    if ($script:requiereReabrir) { Escribir-Estado "Cierre y vuelva a abrir Instalador del kit.cmd."; return }
    $carpeta = Join-Path $CarpetaDatos ("ejecuciones\{0}-{1}-{2}" -f (Get-Date -Format "yyyyMMdd-HHmmss"), $Accion, [guid]::NewGuid().ToString("N"))
    $puente = ""; $rutaMotor = ""
    if ($Accion -eq "actualizar-kit" -and $Confirmado) {
        $estable = Preparar-EntornoActualizacion -Carpeta $carpeta -KitRaiz $kit -Nucleo $nucleo -CarpetaInstalador $aqui
        $puente = $estable.puente; $rutaMotor = $estable.motor
    }
    $plan = Nuevo-PlanMantenimiento -Accion $Accion -CarpetaPasos (Join-Path $aqui "pasos") -Aplicaciones $aplicaciones -Confirmado $Confirmado -KitRaiz $kit -CarpetaDatos $CarpetaDatos -ScriptPuente $puente
    $tipo = if ($Accion -in @("versiones", "ver-cambios", "conectar-github", "exportar-diagnostico")) { "mantenimiento-lectura" } else { "mantenimiento-escritura" }
    $c.TextoSalidaMant.Text = ""
    Agregar-Consola "=== Mantenimiento: $Accion ==="
    Escribir-Estado "Mantenimiento en curso: $Accion."
    Iniciar-Motor -Tipo $tipo -Plan $plan -Carpeta $carpeta -RutaMotor $rutaMotor
    $script:ejecucion.ActualizandoKit = ($Accion -eq "actualizar-kit" -and $Confirmado)
}

function Terminar-Mudanza {
    param([object]$Resumen)
    # El motor llama «completo» al plan que terminó sin fallos ni bloqueos.
    $correcta = ($Resumen.resultado -eq "completo")
    if ($script:ejecucion.Tipo -eq "mover-revisar" -or $script:ejecucion.Tipo -eq "mover-reparar") {
        $reparo = ($script:ejecucion.Tipo -eq "mover-reparar")
        $script:revisionConRestos = [bool]($correcta -and $script:ejecucion.RevisionConRestos)
        if (-not $correcta -or (-not $script:ejecucion.RevisionConRestos -and -not $script:ejecucion.RevisionSinRestos)) {
            $c.TextoEstadoMover.Text = "La revisión no pudo terminar; lea el resultado."
        } elseif ($script:ejecucion.RevisionConRestos) {
            $c.TextoEstadoMover.Text = if ($reparo) { "Quedan rutas sin resolver (por ejemplo, proyectos con cambios sin guardar que no se tocaron, o rutas que hay que corregir a mano). Lea el resultado." } else { "Quedan rutas apuntando a la carpeta antigua. «Reparar rutas…» reescribe lo que se puede, con respaldo; lo demás hay que corregirlo a mano (el resultado dice qué y dónde)." }
        } else {
            $c.TextoEstadoMover.Text = if ($reparo) { "Rutas reparadas: ya no queda nada apuntando a la carpeta antigua." } else { "La mudanza no dejó rutas apuntando a la carpeta antigua." }
        }
    } elseif ($script:ejecucion.Tipo -eq "mover-comprobar") {
        if ($correcta -and $script:ejecucion.ListoParaMover) {
            $script:moverComprobado = $script:ejecucion.FirmaMudanza
            $c.TextoEstadoMover.Text = "LISTA: la comprobación salió bien. Pulse «Copiar y verificar». Si el resultado avisa de carpetas en uso, se pueden copiar igual; solo habrá que cerrarlas para borrar el original después."
        } else {
            $script:moverComprobado = $null
            $motivo = if ($script:ejecucion.MotivoNoListo) { $script:ejecucion.MotivoNoListo } else { "la comprobación no pudo terminar; lea el resultado" }
            $c.TextoEstadoMover.Text = "NO LISTA: $motivo. «Copiar y verificar» sigue desactivado hasta que la comprobación salga bien."
        }
    } elseif ($script:ejecucion.Tipo -eq "mover-borrar") {
        $c.TextoEstadoMover.Text = if ($correcta) { "El original se borró después de comprobar que no había cambiado. Lo copiado quedó en la ubicación nueva." } else { "El original NO se borró (o no del todo). Lea el resultado: dice por qué. Nada de lo copiado se perdió." }
        Buscar-UltimaMudanza
    } else {
        $script:moverComprobado = $null
        $c.TextoEstadoMover.Text = if ($correcta) { "Mudanza completa y verificada: todo se copió y se comprobó archivo por archivo. El original sigue donde estaba; bórrelo con «Borrar el original» cuando lo haya evaluado. Si el kit estaba dentro de lo movido, cierre este instalador y ábralo desde la ubicación nueva." } else { "La mudanza NO terminó bien. Lea el resultado y el registro. Si dice INCOMPLETA, la copia está hecha y verificada, pero quedan referencias a la ruta antigua sin resolver (están en restos.json, en el registro): corríjalas y compruébelas con restos_de_ruta.py; hasta entonces «Borrar el original» sigue desactivado. En ningún caso se tocó el original." }
        Buscar-UltimaMudanza
    }
    if ($script:ejecucion.Tipo -eq "mover-revisar" -or $script:ejecucion.Tipo -eq "mover-reparar") {
        Escribir-Estado ("Revisión de las rutas de la mudanza: {0}." -f $Resumen.resultado)
    } elseif ($script:ejecucion.Tipo -eq "mover-comprobar") {
        # «completo» solo dice que la comprobación terminó sin errores, no que la mudanza esté lista.
        Escribir-Estado ("Comprobación terminada: {0}." -f $(if ($correcta -and $script:ejecucion.ListoParaMover) { "lista para copiar" } else { "NO está lista" }))
    } else {
        Escribir-Estado ("Mudanza de carpetas: {0}." -f $Resumen.resultado)
    }
}

function Iniciar-Mudanza {
    param([bool]$Aplicar)
    $seleccion = Obtener-SeleccionMover
    $solo = if ($seleccion -eq "*") { "" } else { $seleccion }
    $plan = Nuevo-PlanMantenimiento -Accion $(if ($Aplicar) { "mover-aplicar" } else { "mover-comprobar" }) -CarpetaPasos (Join-Path $aqui "pasos") -KitRaiz $kit -CarpetaDatos $CarpetaDatos -MoverDesde $c.TxtMoverDesde.Text.Trim() -MoverHasta $c.TxtMoverHasta.Text.Trim() -MoverSolo $solo -Forzar ($c.ChkMoverForzar.IsChecked -eq $true)
    $carpeta = Join-Path $CarpetaDatos ("ejecuciones\{0}-{1}" -f (Get-Date -Format "yyyyMMdd-HHmmss"), $(if ($Aplicar) { "mover" } else { "mover-comprobar" }))
    $firma = Obtener-FirmaMudanza
    $c.TextoSalidaMover.Text = ""
    $c.TextoEstadoMover.Text = $(if ($Aplicar) { "Moviendo… no cierre el instalador." } else { "Comprobando…" })
    Agregar-Consola ("=== Mudanza de carpetas ({0}) ===" -f $(if ($Aplicar) { "mover" } else { "comprobar" }))
    Escribir-Estado "Mudanza de carpetas en curso."
    Iniciar-Motor -Tipo $(if ($Aplicar) { "mover-aplicar" } else { "mover-comprobar" }) -Plan $plan -Carpeta $carpeta
    $script:ejecucion.FirmaMudanza = $firma
    $script:ejecucion.ListoParaMover = $false
    $script:ejecucion.MotivoNoListo = ""
}

function Iniciar-RevisionDeRutas {
    # Revisa (solo lectura) o repara (con respaldo) las rutas de la última mudanza que copió. La reparación usa la casilla «Acepto…»
    # para tocar también proyectos con cambios sin guardar, que tras una mudanza son los que ella misma reescribió.
    param([bool]$Reparar)
    $accion = if ($Reparar) { "mudanza-reparar" } else { "mudanza-revisar" }
    $plan = Nuevo-PlanMantenimiento -Accion $accion -CarpetaPasos (Join-Path $aqui "pasos") -KitRaiz $kit -CarpetaDatos $CarpetaDatos -MoverRegistro $script:mudanzaARevisar.Carpeta -Forzar ($c.ChkMoverForzar.IsChecked -eq $true)
    $carpeta = Join-Path $CarpetaDatos ("ejecuciones\{0}-{1}" -f (Get-Date -Format "yyyyMMdd-HHmmss"), $accion)
    $c.TextoSalidaMover.Text = ""
    $c.TextoEstadoMover.Text = $(if ($Reparar) { "Reparando las rutas…" } else { "Revisando las rutas de la última mudanza (puede tardar unos minutos)…" })
    Agregar-Consola ("=== Mudanza de carpetas ({0}) ===" -f $(if ($Reparar) { "reparar rutas" } else { "revisar rutas" }))
    Escribir-Estado "Revisión de las rutas de la mudanza en curso."
    $script:revisionConRestos = $false
    Iniciar-Motor -Tipo $(if ($Reparar) { "mover-reparar" } else { "mover-revisar" }) -Plan $plan -Carpeta $carpeta
    $script:ejecucion.RevisionConRestos = $false
    $script:ejecucion.RevisionSinRestos = $false
}

function Iniciar-BorradoOriginal {
    $plan = Nuevo-PlanMantenimiento -Accion "mover-borrar" -CarpetaPasos (Join-Path $aqui "pasos") -KitRaiz $kit -CarpetaDatos $CarpetaDatos -MoverRegistro $script:ultimaMudanza.Carpeta
    $carpeta = Join-Path $CarpetaDatos ("ejecuciones\{0}-mover-borrar" -f (Get-Date -Format "yyyyMMdd-HHmmss"))
    $c.TextoSalidaMover.Text = ""
    $c.TextoEstadoMover.Text = "Comprobando y borrando el original…"
    Agregar-Consola "=== Mudanza de carpetas (borrar el original) ==="
    Escribir-Estado "Borrando el original de la mudanza."
    Iniciar-Motor -Tipo "mover-borrar" -Plan $plan -Carpeta $carpeta
}

function Elegir-Carpeta {
    param([string]$Titulo, [string]$Actual)
    try {
        Add-Type -AssemblyName System.Windows.Forms
        $dialogo = New-Object System.Windows.Forms.FolderBrowserDialog
        $dialogo.Description = $Titulo
        if ($Actual -and (Test-Path -LiteralPath $Actual -PathType Container)) { $dialogo.SelectedPath = $Actual }
        if ($dialogo.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) { return $dialogo.SelectedPath }
    } catch { Escribir-Estado "No se pudo abrir el selector de carpetas: escriba la ruta a mano." }
    return $null
}

function Confirmar-Accion {
    param([string]$Texto)
    return ([Windows.MessageBox]::Show($ventana, $Texto, "Instalador del kit", [Windows.MessageBoxButton]::YesNo, [Windows.MessageBoxImage]::Question) -eq [Windows.MessageBoxResult]::Yes)
}

function Obtener-NombresMarcados {
    return (@($script:appsMantenimiento) -join ", ")
}

$temporizador = New-Object System.Windows.Threading.DispatcherTimer
$temporizador.Interval = [TimeSpan]::FromMilliseconds(300)
$temporizador.Add_Tick({ Procesar-Eventos })

$c.BtnInstalar.Add_Click({
    $seleccion = Obtener-SeleccionVentana
    $confirmado = ($script:pendientes.Count -gt 0) -and ($c.ChkAcepto.IsChecked -eq $true)
    $plan = Nuevo-PlanInstalacion -CarpetaPasos (Join-Path $aqui "pasos") -Aplicaciones $seleccion.comandosApps -Servicio $seleccion.servicio -Confirmado $confirmado -KitRaiz $kit -CarpetaDatos $CarpetaDatos `
        -InstalarAplicaciones $seleccion.instalarApps -RaicesAccesos $seleccion.raicesAccesos -ExcluirAccesos $seleccion.excluirAccesos `
        -InstalarGit $seleccion.instalarGit -FijarQuotepath $seleccion.fijarQuotepath -InstalarPython $seleccion.instalarPython `
        -CarpetaProyectos $seleccion.carpetaProyectos -ConectarGithub ((Obtener-AccesoGithubDe $script:equipo) -eq "falta")
    $carpeta = Join-Path $CarpetaDatos ("ejecuciones\{0}-instalacion" -f (Get-Date -Format "yyyyMMdd-HHmmss"))
    $c.BtnGuardarResumen.IsEnabled = $false
    $c.TextoResumen.Text = "La instalación está en curso."
    Agregar-Consola "=== Instalación ==="
    Escribir-Estado "Instalando. Puede seguir el avance en Progreso y el detalle en Consola."
    Iniciar-Motor -Tipo "instalacion" -Plan $plan -Carpeta $carpeta
    $c.Pestanas.SelectedItem = $c.TabProgreso
})
$c.BtnDiagnosticar.Add_Click({ Iniciar-Diagnostico })
$c.BtnVersiones.Add_Click({ Iniciar-Mantenimiento -Accion "versiones" })
$c.BtnReinstalar.Add_Click({ Iniciar-Mantenimiento -Accion "reinstalar" })
$c.BtnRetirar.Add_Click({
    if (Confirmar-Accion "Se retirarán de ($(Obtener-NombresMarcados)) los comandos del kit que el kit ya no tiene. No se toca nada que no lleve la marca del kit. ¿Continuar?") { Iniciar-Mantenimiento -Accion "retirar-obsoletos" -Confirmado $true }
})
$c.BtnDesinstalar.Add_Click({
    if (Confirmar-Accion "Se borrarán de ($(Obtener-NombresMarcados)) todos los comandos que instaló este kit. No se toca nada que no lleve la marca del kit. ¿Continuar?") { Iniciar-Mantenimiento -Accion "desinstalar" -Confirmado $true }
})
$c.BtnMoverDesde.Add_Click({ $r = Elegir-Carpeta "Carpeta cuyo contenido se mueve" $c.TxtMoverDesde.Text; if ($r) { $c.TxtMoverDesde.Text = $r } })
$c.BtnMoverHasta.Add_Click({ $r = Elegir-Carpeta "Carpeta de destino" $c.TxtMoverHasta.Text; if ($r) { $c.TxtMoverHasta.Text = $r } })
# Si cambian las carpetas, la lista de lo que se lleva ya no corresponde: se vuelve a pedir.
foreach ($campo in @($c.TxtMoverDesde, $c.TxtMoverHasta)) { $campo.Add_TextChanged({ Limpiar-ListaMover; Actualizar-Controles }) }
$c.BtnMoverListar.Add_Click({
    $python = Obtener-RutaPython
    if (-not $python) { $c.TextoEstadoMover.Text = "No hay un Python para leer la carpeta. Instálelo desde Inicio."; return }
    $c.TextoEstadoMover.Text = "Leyendo la carpeta…"
    $lectura = Obtener-ElementosDeMudanza -Python $python -KitRaiz $kit -Desde $c.TxtMoverDesde.Text.Trim() -Hasta $c.TxtMoverHasta.Text.Trim()
    if ($lectura.Codigo -ne 0) { Limpiar-ListaMover; $c.TextoEstadoMover.Text = "No se pudo leer la carpeta: $($lectura.Texto)"; Actualizar-Controles; return }
    Llenar-ListaMover -Elementos $lectura.Elementos
    $c.TextoEstadoMover.Text = "{0} elementos, todos marcados. Desmarque lo que NO quiera llevar (se queda donde está y sus referencias a lo que se va se corrigen) y pulse Comprobar." -f $lectura.Elementos.Count
    Actualizar-Controles
})
$c.ChkMoverForzar.Add_Click({ Actualizar-Controles })
$c.BtnMoverComprobar.Add_Click({ Iniciar-Mudanza -Aplicar $false })
$c.BtnMoverAplicar.Add_Click({
    if (-not (Probar-MudanzaComprobada)) { $c.TextoEstadoMover.Text = "Las carpetas cambiaron desde la comprobación: vuelva a pulsar Comprobar."; Actualizar-Controles; return }
    $queSeLleva = if ((Obtener-SeleccionMover) -eq "*") { "todo lo que hay" } else { "SOLO estos elementos (el resto se queda: " + ((Obtener-SeleccionMover) -replace "\|", ", ") + ")" }
    if (Confirmar-Accion ("Se copiará {2} en`r`n{0}`r`na`r`n{1}`r`nse comprobará la copia archivo por archivo y se reescribirán las rutas de las copias, el registro del kit, la memoria de Claude Code y los comandos instalados. El original no se toca.`r`n`r`n¿Continuar?" -f $c.TxtMoverDesde.Text.Trim(), $c.TxtMoverHasta.Text.Trim(), $queSeLleva)) { Iniciar-Mudanza -Aplicar $true }
})
$c.BtnMoverBorrar.Add_Click({
    if (-not $script:ultimaMudanza) { Buscar-UltimaMudanza; Actualizar-Controles; return }
    if (Confirmar-Accion ("Se va a BORRAR el original:`r`n{0}`r`n`r`nAntes se vuelve a comprobar que no cambió desde la copia y que todo está en`r`n{1}`r`ny, si algo no coincide, no se borra nada. Si coincide, el borrado es definitivo.`r`n`r`n¿Borrar el original?" -f $script:ultimaMudanza.Antes, $script:ultimaMudanza.Despues)) { Iniciar-BorradoOriginal }
})
$c.BtnMoverRevisar.Add_Click({
    if (-not $script:mudanzaARevisar) { Buscar-UltimaMudanza; Actualizar-Controles; return }
    Iniciar-RevisionDeRutas -Reparar $false
})
$c.BtnMoverReparar.Add_Click({
    if (-not $script:mudanzaARevisar -or -not $script:revisionConRestos) { Actualizar-Controles; return }
    $forzando = if ($c.ChkMoverForzar.IsChecked -eq $true) { "También se repararán los proyectos con cambios sin guardar en Git (la casilla «Acepto…» está marcada)." } else { "Los proyectos con cambios sin guardar en Git NO se tocan: tras una mudanza lo están los que ella reescribió; para repararlos, marque «Acepto mover aunque haya proyectos con cambios sin guardar»." }
    if (Confirmar-Accion ("Se reescribirán las rutas que todavía apuntan a`r`n{0}`r`nen los proyectos de`r`n{1}`r`nCada archivo cambiado se guarda antes en una carpeta de respaldo. {2}`r`n`r`n¿Reparar?" -f $script:mudanzaARevisar.Antes, $script:mudanzaARevisar.Despues, $forzando)) { Iniciar-RevisionDeRutas -Reparar $true }
})
$c.BtnVerCambios.Add_Click({ Iniciar-Mantenimiento -Accion "ver-cambios" })
$c.BtnActualizarKit.Add_Click({
    if (Confirmar-Accion "Se traerán al kit los cambios del remoto con git pull --ff-only y, si salió bien, se reinstalarán los comandos con la versión nueva. Solo se hace si el kit está en su rama principal y sin cambios sin confirmar. ¿Continuar?") { Iniciar-Mantenimiento -Accion "actualizar-kit" -Confirmado $true }
})
$c.BtnConectarGithub.Add_Click({ Iniciar-Mantenimiento -Accion "conectar-github" })
$c.BtnExportar.Add_Click({ Iniciar-Mantenimiento -Accion "exportar-diagnostico" })
$c.BtnCarpetaKit.Add_Click({ Start-Process -FilePath "explorer.exe" -ArgumentList ('"{0}"' -f $kit) })
$c.BtnCarpetaRegistros.Add_Click({
    New-Item -ItemType Directory -Path $CarpetaDatos -Force | Out-Null
    Start-Process -FilePath "explorer.exe" -ArgumentList ('"{0}"' -f $CarpetaDatos)
})
$c.BtnCarpetaComandos.Add_Click({
    $primera = @($script:appsMantenimiento | Select-Object -First 1)
    $carpeta = Obtener-CarpetaComandos -Aplicacion $(if ($primera.Count -gt 0) { [string]$primera[0] } else { "claude-code" })
    if (Test-Path -LiteralPath $carpeta -PathType Container) { Start-Process -FilePath "explorer.exe" -ArgumentList ('"{0}"' -f $carpeta) }
    else { Escribir-Estado "La carpeta de comandos todavía no existe: $carpeta" }
})
$c.BtnDetener.Add_Click({
    "detener" | Set-Content -LiteralPath $script:ejecucion.RutaDetencion -Encoding ASCII
    $script:ejecucion.DetencionPedida = $true
    Escribir-Estado "Se detendrá al terminar el paso en curso."
    Actualizar-Controles
})
$c.BtnGuardarResumen.Add_Click({
    $dialogo = New-Object Microsoft.Win32.SaveFileDialog
    $dialogo.FileName = "Resumen de la instalacion del kit.txt"
    $dialogo.Filter = "Texto (*.txt)|*.txt"
    if ($dialogo.ShowDialog($ventana) -eq $true) {
        $script:ultimoResumen | Set-Content -LiteralPath $dialogo.FileName -Encoding UTF8
        Escribir-Estado "Resumen guardado en $($dialogo.FileName)"
    }
})
foreach ($casilla in $casillas.Values) { $casilla.Add_Click({ Actualizar-Pendientes }) }
foreach ($casilla in @($c.ChkPython, $c.ChkGit, $c.ChkQuotepath)) { $casilla.Add_Click({ Actualizar-Pendientes }) }
$c.ChkInstVscode.Add_Click({ Actualizar-Pendientes })
$c.ChkAcepto.Add_Click({ Actualizar-Controles })
foreach ($id in $instalables.Keys) {
    # Instalar una aplicación implica usarla con el kit: se marca también su casilla de comandos.
    $instalables[$id].Tag = $id
    $instalables[$id].Add_Click({ param($emisorClic) if ($emisorClic.IsChecked -eq $true) { $casillas[[string]$emisorClic.Tag].IsChecked = $true }; Actualizar-Pendientes })
}
$c.ChkAccesos.Add_Click({
    $c.PanelAccesos.Visibility = $(if ($c.ChkAccesos.IsChecked -eq $true) { "Visible" } else { "Collapsed" })
    Actualizar-Pendientes
})
$c.TxtRaices.Add_TextChanged({ if ($c.ChkAccesos.IsChecked -eq $true) { Actualizar-Pendientes } })
$c.TxtCarpetaProyectos.Add_TextChanged({ Actualizar-Pendientes })
$c.BtnCarpetaProyectos.Add_Click({ $r = Elegir-Carpeta "Carpeta donde viven tus proyectos" $c.TxtCarpetaProyectos.Text; if ($r) { $c.TxtCarpetaProyectos.Text = $r } })
$c.TxtExcluir.Add_TextChanged({ if ($c.ChkAccesos.IsChecked -eq $true) { Actualizar-Pendientes } })
$c.CmbServicio.Add_SelectionChanged({ Actualizar-Pendientes })

# --- Guías: documentos de consulta, con formato, búsqueda y enlaces ---
$guias = @(Obtener-ListaGuias -KitRaiz $kit -CarpetaInstalador $aqui)
$c.ListaGuias.ItemsSource = $guias
$script:bloquesGuias = @{}
$script:guiaActual = $null
$script:resaltado = $null
$script:pendienteDeMostrar = $null
$editorGuias = Buscar-Editor
$c.BtnAbrirGuia.Content = if ($editorGuias) { "Abrir en VS Code" } else { "Abrir fuera de la ventana" }

function Obtener-BloquesGuia {
    param([string]$Ruta)
    if (-not $script:bloquesGuias.ContainsKey($Ruta)) { $script:bloquesGuias[$Ruta] = Convertir-MarkdownABloques (Get-Content -LiteralPath $Ruta -Raw -Encoding UTF8) }
    return $script:bloquesGuias[$Ruta]
}

function Llevar-ABloque {
    # Resalta un bloque y lo trae a la vista cuando el documento ya está dibujado.
    param([int]$Indice)
    if ($script:resaltado) { $script:resaltado.Background = $null; $script:resaltado = $null }
    if ($Indice -lt 0 -or -not $script:guiaActual -or -not $script:guiaActual.Mapa.ContainsKey($Indice)) { return }
    $elemento = $script:guiaActual.Mapa[$Indice]
    $elemento.Background = Obtener-Pincel $script:ColoresGuia.resaltado
    $script:resaltado = $elemento
    $script:pendienteDeMostrar = $elemento
    $null = $c.VisorGuia.Dispatcher.BeginInvoke([Action]{ if ($script:pendienteDeMostrar) { $script:pendienteDeMostrar.BringIntoView(); $script:pendienteDeMostrar = $null } }, [System.Windows.Threading.DispatcherPriority]::Loaded)
}

function Mostrar-Guia {
    param([string]$Ruta, [string]$Titulo = "", [int]$Indice = -1)
    if (-not $Titulo) { $Titulo = [IO.Path]::GetFileNameWithoutExtension($Ruta) }
    try {
        $resultado = Nuevo-DocumentoGuia -Bloques @(Obtener-BloquesGuia $Ruta)
    } catch {
        # Si el formato falla, se muestra el texto tal cual: la consulta no debe quedar en blanco.
        $documento = New-Object System.Windows.Documents.FlowDocument
        $documento.Blocks.Add((New-Object System.Windows.Documents.Paragraph ([System.Windows.Documents.Run]::new((Get-Content -LiteralPath $Ruta -Raw -Encoding UTF8)))))
        $resultado = [PSCustomObject]@{ Documento = $documento; Mapa = @{} }
        Escribir-Estado "No se pudo dar formato a $Titulo; se muestra como texto. $($_.Exception.Message)"
    }
    $c.VisorGuia.Document = $resultado.Documento
    $script:guiaActual = [PSCustomObject]@{ Ruta = $Ruta; Titulo = $Titulo; Mapa = $resultado.Mapa }
    $script:resaltado = $null
    $c.TextoGuiaActual.Text = $Titulo
    if ($Indice -ge 0) { Llevar-ABloque -Indice $Indice; return }
    # Sin un bloque pedido, se empieza desde arriba: el visor conserva la posición del documento anterior.
    $script:pendienteDeMostrar = $resultado.Documento.Blocks.FirstBlock
    $null = $c.VisorGuia.Dispatcher.BeginInvoke([Action]{ if ($script:pendienteDeMostrar) { $script:pendienteDeMostrar.BringIntoView(); $script:pendienteDeMostrar = $null } }, [System.Windows.Threading.DispatcherPriority]::Loaded)
}

function Abrir-EnlaceGuia {
    # Lo llama el visor al pulsar un enlace de una guía.
    param([string]$Destino)
    if (-not $script:guiaActual) { return }
    $enlace = Resolver-EnlaceGuia -Destino $Destino -DocumentoActual $script:guiaActual.Ruta
    switch ($enlace.tipo) {
        "web" { Start-Process -FilePath $enlace.ruta }
        "ancla" { Llevar-ABloque -Indice (Buscar-IndiceAncla -Bloques @(Obtener-BloquesGuia $enlace.ruta) -Ancla $enlace.ancla) }
        "documento" {
            $conocida = @($guias | Where-Object { $_.ruta -eq $enlace.ruta } | Select-Object -First 1)
            $titulo = if ($conocida.Count -gt 0) { $conocida[0].titulo } else { "" }
            Mostrar-Guia -Ruta $enlace.ruta -Titulo $titulo -Indice (Buscar-IndiceAncla -Bloques @(Obtener-BloquesGuia $enlace.ruta) -Ancla $enlace.ancla)
        }
        "archivo" { Start-Process -FilePath "explorer.exe" -ArgumentList ('/select,"{0}"' -f $enlace.ruta) }
        default { Escribir-Estado "El enlace apunta a algo que no existe: $Destino" }
    }
}

function Buscar-Guias {
    $termino = $c.TxtBuscarGuia.Text
    if (-not $termino -or $termino.Trim().Length -lt 2) { $c.TextoResultados.Text = "Escriba al menos dos letras."; $c.ListaResultados.ItemsSource = $null; return }
    $resultados = @(Buscar-EnGuias -Guias $guias -Termino $termino -Cache $script:bloquesGuias)
    $c.ListaResultados.ItemsSource = $resultados
    $c.TextoResultados.Text = if ($resultados.Count -eq 0) { "Sin resultados." } elseif ($resultados.Count -ge 200) { "Más de 200 resultados: se muestran los primeros." } else { "$($resultados.Count) resultado(s)." }
}

$c.ListaGuias.Add_SelectionChanged({
    $guia = $c.ListaGuias.SelectedItem
    if ($guia) { Mostrar-Guia -Ruta $guia.ruta -Titulo $guia.titulo }
})
$c.ListaResultados.Add_SelectionChanged({
    $resultado = $c.ListaResultados.SelectedItem
    if (-not $resultado) { return }
    if ($script:guiaActual -and $script:guiaActual.Ruta -eq $resultado.ruta) { Llevar-ABloque -Indice $resultado.indice }
    else { Mostrar-Guia -Ruta $resultado.ruta -Titulo $resultado.titulo -Indice $resultado.indice }
})
$c.BtnBuscarGuia.Add_Click({ Buscar-Guias })
$c.TxtBuscarGuia.Add_KeyDown({ if ($args[1].Key -eq [System.Windows.Input.Key]::Return) { Buscar-Guias } })
$c.BtnAbrirGuia.Add_Click({
    if (-not $script:guiaActual) { return }
    if ($editorGuias) { Start-Process -FilePath $editorGuias -ArgumentList ('"{0}"' -f $script:guiaActual.Ruta) }
    else { Start-Process -FilePath $script:guiaActual.Ruta }
})
if ($guias.Count -gt 0) { $c.ListaGuias.SelectedIndex = 0 }

# La barra de título la dibuja Windows y nace clara. Desde Windows 11 (22000) se le puede dar el color de la ventana; en otro sistema la llamada falla y se deja como está.
function Aplicar-BarraOscura {
    param([System.Windows.Window]$Ventana)
    try {
        if (-not ("KitBarraTitulo" -as [type])) {
            Add-Type -Namespace "" -Name KitBarraTitulo -MemberDefinition '[System.Runtime.InteropServices.DllImport("dwmapi.dll")] public static extern int DwmSetWindowAttribute(System.IntPtr hwnd, int atributo, ref int valor, int tamano);'
        }
        $hwnd = (New-Object System.Windows.Interop.WindowInteropHelper($Ventana)).Handle
        $oscuro = 1; $fondo = 0x221F1E; $texto = 0xE6E6E6
        [void][KitBarraTitulo]::DwmSetWindowAttribute($hwnd, 20, [ref]$oscuro, 4)
        [void][KitBarraTitulo]::DwmSetWindowAttribute($hwnd, 35, [ref]$fondo, 4)
        [void][KitBarraTitulo]::DwmSetWindowAttribute($hwnd, 36, [ref]$texto, 4)
    }
    catch { Write-Verbose "Barra de título sin cambiar: $($_.Exception.Message)" }
}
$ventana.Add_SourceInitialized({ Aplicar-BarraOscura -Ventana $ventana })
$ventana.Add_Loaded({ Mostrar-Registro; Buscar-UltimaMudanza; Iniciar-Diagnostico })
$ventana.Add_Closing({
    $evento = $args[1]
    # El diagnóstico y las consultas de mantenimiento solo leen: cerrar mientras corren no deja nada a medias.
    if (-not (Probar-EnCurso) -or $script:ejecucion.Tipo -in @("diagnostico", "mantenimiento-lectura")) { return }
    $politica = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso ($script:ejecucion.Tipo -eq "instalacion") -Procesos @([PSCustomObject]@{ Nombre = "motor"; Proceso = $script:ejecucion.Proceso })
    if (-not $politica.permitirCerrar) {
        $evento.Cancel = $true
        [Windows.MessageBox]::Show($ventana, $(if ($script:ejecucion.Tipo -eq "instalacion") { "Hay una instalación en curso. Pulse «Detener después del paso en curso» en Progreso y espere a que termine." } else { "Hay una acción de mantenimiento que cambia archivos. Espere a que termine." }), "Instalador del kit") | Out-Null
    }
})
$ventana.Dispatcher.Add_UnhandledException({
    $evento = $args[1]
    $evento.Handled = $true
    $instalando = (Probar-EnCurso) -and ($script:ejecucion.Tipo -eq "instalacion")
    $procesos = if (Probar-EnCurso) { @([PSCustomObject]@{ Nombre = "motor"; Proceso = $script:ejecucion.Proceso }) } else { @() }
    $politica = Obtener-PoliticaRecuperacionInterfaz -InstalacionEnCurso $instalando -Procesos $procesos
    try {
        $incidencia = Guardar-IncidenciaInterfaz -CarpetaLogs $carpetaLogs -Excepcion $evento.Exception -Politica $politica
        Escribir-Estado "$($politica.mensaje) Registro: $($incidencia.Log)"
    } catch { Escribir-Estado $politica.mensaje }
    if ($politica.puedeRestaurarControles) { Actualizar-Controles }
})

if ($SoloCargar) {
    Write-Host "Ventana cargada: $($c.Count) controles y $(@($guias).Count) guías."
    # La lista de lo que se lleva en la mudanza: todo marcado = "*"; desmarcar uno deja los nombres marcados; ninguno = ""; sin lista = "*".
    $elementosDePrueba = @(
        [PSCustomObject]@{ nombre = "Kit"; bytes = 2048; git = "al día"; choca = $false },
        [PSCustomObject]@{ nombre = "Proyecto A"; bytes = 5MB; git = "sin Git"; choca = $false },
        [PSCustomObject]@{ nombre = "Proyecto B"; bytes = 2GB; git = "cambios sin guardar"; choca = $true })
    $seleccionA = Obtener-SeleccionMover
    Llenar-ListaMover -Elementos $elementosDePrueba
    $seleccionB = Obtener-SeleccionMover
    $c.LstMoverElementos.Items[1].IsChecked = $false
    $seleccionC = Obtener-SeleccionMover
    foreach ($casilla in $c.LstMoverElementos.Items) { $casilla.IsChecked = $false }
    $seleccionD = Obtener-SeleccionMover
    $firmaD = Obtener-FirmaMudanza
    Limpiar-ListaMover
    $seleccionE = Obtener-SeleccionMover
    if (($seleccionA, $seleccionB, $seleccionC, $seleccionD, $seleccionE) -join "~" -eq "*~*~Kit|Proyecto B~~*" -and $firmaD.EndsWith("|")) { Write-Host "Selección de la mudanza: correcta." }
    else { Write-Host ("Selección de la mudanza: INCORRECTA ({0})." -f (($seleccionA, $seleccionB, $seleccionC, $seleccionD, $seleccionE) -join " ~ ")); exit 1 }
    $script:requiereReabrir = $true
    Actualizar-Controles
    if ($c.Pestanas.IsEnabled -or $c.BtnActualizarKit.IsEnabled -or $c.BtnReinstalar.IsEnabled) { throw "La ventana anterior no bloqueó las acciones tras cambiar de estructura." }
    Write-Host "Reapertura: acciones bloqueadas correctamente."
    exit 0
}
$null = $ventana.ShowDialog()
