<#
.SINOPSIS
  Pruebas de «Qué necesitas»: qué propone la ventana según lo que hay, qué se hará con lo marcado, qué impide
  instalar y qué plan sale. Simula equipos con datos inventados, incluido uno vacío, sin instalar nada; y prueba el
  estado de los comandos de cada aplicación en una carpeta temporal y el PATH al día en cada paso.
  Correr en Windows PowerShell 5.1 y en PowerShell 7.
#>
[CmdletBinding()]
param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
$instalador = Split-Path -Parent $PSScriptRoot
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path $instalador "logs" }
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
. (Join-Path $instalador "modulos\comun.ps1")
. (Join-Path $instalador "modulos\deteccion.ps1")
. (Join-Path $instalador "modulos\mantenimiento.ps1")
. (Join-Path $instalador "modulos\aplicaciones.ps1")
. (Join-Path $instalador "modulos\plan.ps1")

$interprete = Join-Path $PSHOME $(if ($PSVersionTable.PSEdition -eq "Core") { "pwsh.exe" } else { "powershell.exe" })
$kit = Obtener-RaizKit
$pasos = Join-Path $instalador "pasos"
$resultados = [System.Collections.Generic.List[object]]::new()
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitSeleccionPruebas " + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal -Force | Out-Null
$sinCodificar = New-Object System.Text.UTF8Encoding($false)

function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { & $Prueba; $ok = $true; $detalle = "Correcto" } catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}
function Ejecutar-Paso {
    param([string]$Archivo, [string[]]$Argumentos = @())
    $salida = & $interprete -NoProfile -ExecutionPolicy Bypass -File (Join-Path $pasos $Archivo) @Argumentos 2>&1
    return [PSCustomObject]@{ codigo = $LASTEXITCODE; texto = (@($salida) -join "`n") }
}
function Nuevo-Equipo {
    param([bool]$Git = $true, [bool]$Python = $true, [string]$Quotepath = "false", [int]$Fallos = 0, [bool]$Gestor = $false, [string[]]$Faltan = $null)
    $equipo = [PSCustomObject]@{
        fallos = $Fallos; git = $(if ($Git) { "C:\git.exe" } else { "" }); pymanager = $(if ($Gestor) { "C:\pymanager.exe" } else { "" }); gh = ""; glab = ""
        python = $(if ($Python) { [PSCustomObject]@{ ruta = "C:\python.exe"; version = "3.12.10" } } else { $null })
        configuracionGit = [PSCustomObject]@{ disponible = $Git; nombre = $Git; correo = $Git; quotepath = $(if ($Git) { $Quotepath } else { "" }) }
    }
    # Un equipo.json anterior no trae el dato; solo se agrega si la prueba lo pide.
    if ($null -ne $Faltan) { $equipo | Add-Member -NotePropertyName modulosFaltantes -NotePropertyValue @($Faltan) }
    return $equipo
}
function Nueva-App {
    param([string]$Id, [string]$Nombre, [bool]$Detectada, [string]$EstadoComandos = "no instalados", [string]$Detalle = "faltan los 9")
    return [PSCustomObject]@{ id = $Id; nombre = $Nombre; detectada = $Detectada; evidencia = ""; comandos = [PSCustomObject]@{ estado = $EstadoComandos; detalle = $Detalle } }
}
function Nuevas-Apps {
    param([object[]]$Lista)
    return [PSCustomObject]@{ aplicaciones = @($Lista); informativas = @() }
}
$appsVacias = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $false), (Nueva-App "codex" "ChatGPT Codex" $false), (Nueva-App "opencode" "OpenCode" $false))

try {
    Probar-Caso "Equipo vacío: propone Git, core.quotepath y Python; no elige la aplicación; sin una no deja instalar" {
        $equipo = Nuevo-Equipo -Git $false -Python $false
        $p = Nueva-Propuesta -Equipo $equipo -Apps $appsVacias
        Exigir ($p.instalarGit -and $p.fijarQuotepath -and $p.instalarPython) "Debía proponer Git, core.quotepath y Python"
        Exigir (@($p.instalarApps).Count -eq 0 -and @($p.comandosApps).Count -eq 0) "La aplicación de IA la elige la persona: no se propone"
        $pendientes = (@(Obtener-Pendientes -Equipo $equipo -Seleccion $p -Apps $appsVacias) -join " | ")
        Exigir ($pendientes -match "Git\.Git\), con core\.quotepath" -and $pendientes -match "PythonInstallManager") "Lo que se hará no nombra Git con core.quotepath y Python: $pendientes"
        $bloqueos = (@(Obtener-Bloqueos -Equipo $equipo -Seleccion $p -Apps $appsVacias) -join " | ")
        Exigir ($bloqueos -match "al menos una aplicación de IA") "Sin aplicación de IA debía bloquear y decir por qué: $bloqueos"
    }

    Probar-Caso "Equipo vacío con Claude Code elegido: sin bloqueos y plan completo en orden" {
        $equipo = Nuevo-Equipo -Git $false -Python $false
        $s = Nueva-Seleccion -InstalarGit $true -FijarQuotepath $true -InstalarPython $true -InstalarApps @("claude-code") -ComandosApps @("claude-code")
        Exigir (@(Obtener-Bloqueos -Equipo $equipo -Seleccion $s -Apps $appsVacias).Count -eq 0) "Con una aplicación elegida no debía haber bloqueos"
        $texto = (@(Obtener-Pendientes -Equipo $equipo -Seleccion $s -Apps $appsVacias) -join " | ")
        Exigir ($texto -match "Anthropic.ClaudeCode" -and $texto -match "Comandos del kit para Claude Code: se instalan, faltan los 9") "Lo que se hará no nombra la aplicación y sus comandos: $texto"
        $plan = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Confirmado $true -Aplicaciones $s.comandosApps -InstalarAplicaciones $s.instalarApps -InstalarGit $s.instalarGit -FijarQuotepath $s.fijarQuotepath -InstalarPython $s.instalarPython)
        Exigir ((($plan | ForEach-Object { $_.id }) -join ",") -eq "00,01,02,03b,04,05,01c") "El plan no tiene los pasos esperados: $(($plan | ForEach-Object { $_.id }) -join ',')"
        Exigir (((@($plan | Where-Object id -eq "04"))[0].dependencias -join ",") -eq "02") "Los comandos deben esperar a Python"
    }

    Probar-Caso "Comandos sin Python: bloquea hasta marcar Python o desmarcar los comandos" {
        $equipo = Nuevo-Equipo -Python $false
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true))
        $sin = Nueva-Seleccion -ComandosApps @("claude-code")
        Exigir ((@(Obtener-Bloqueos -Equipo $equipo -Seleccion $sin -Apps $apps) -join " ") -match "necesitan Python") "Debía bloquear por falta de Python"
        $con = Nueva-Seleccion -ComandosApps @("claude-code") -InstalarPython $true
        Exigir (@(Obtener-Bloqueos -Equipo $equipo -Seleccion $con -Apps $apps).Count -eq 0) "Con Python marcado no debía bloquear"
        $conGestor = Nuevo-Equipo -Python $false -Gestor $true
        Exigir ((@(Obtener-Pendientes -Equipo $conGestor -Seleccion $con -Apps $apps) -join " ") -match "gestor oficial ya instalado") "Con el gestor presente debía usarlo"
    }

    Probar-Caso "Python sin módulos del kit: se propone instalarlos, se dice qué se hará y no se propone si ya están o si el dato no vino" {
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "al día" "los 9 en la versión 3.3.2"))
        $sin = Nuevo-Equipo -Faltan @("pymupdf", "pillow")
        $p = Nueva-Propuesta -Equipo $sin -Apps $apps
        Exigir ($p.instalarPython) "Con Python pero sin los módulos debía proponer el paso de Python"
        Exigir ((@(Obtener-Pendientes -Equipo $sin -Seleccion $p -Apps $apps) -join " ") -match "pymupdf, pillow.*python -m pip install pymupdf pillow") "Lo que se hará no nombra PyMuPDF"
        Exigir (-not (Nueva-Propuesta -Equipo (Nuevo-Equipo -Faltan @()) -Apps $apps).instalarPython) "Con los módulos no debía proponer nada"
        Exigir (-not (Nueva-Propuesta -Equipo (Nuevo-Equipo) -Apps $apps).instalarPython) "Un equipo.json sin el dato no debe proponer los módulos"
        $plan = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Confirmado $true -InstalarPython $true -OmitirAccesoGithub $true)
        Exigir ((($plan | ForEach-Object { $_.id }) -join ",") -eq "00,02") "El plan con solo Python debía ser 00,02: $(($plan | ForEach-Object { $_.id }) -join ',')"
    }

    Probar-Caso "Este tipo de equipo: Claude al día no se propone, Codex sin comandos sí, y Codex con OpenCode van juntos" {
        $equipo = Nuevo-Equipo
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "al día" "los 9 en la versión 3.3.2"), (Nueva-App "codex" "ChatGPT Codex" $true), (Nueva-App "opencode" "OpenCode" $true))
        $p = Nueva-Propuesta -Equipo $equipo -Apps $apps
        Exigir ((($p.comandosApps) -join ",") -eq "codex,opencode") "Debía proponer los comandos solo donde faltan: $($p.comandosApps -join ',')"
        Exigir (-not $p.instalarGit -and -not $p.instalarPython -and -not $p.fijarQuotepath) "No debía proponer lo que ya está"
        $texto = @(Obtener-Pendientes -Equipo $equipo -Seleccion $p -Apps $apps)
        Exigir ($texto.Count -eq 1 -and $texto[0] -match "ChatGPT Codex y OpenCode, que comparten carpeta") "Codex y OpenCode deben ir en una sola línea: $($texto -join ' | ')"
        $reinstalar = Nueva-Seleccion -ComandosApps @("claude-code")
        Exigir ((@(Obtener-Pendientes -Equipo $equipo -Seleccion $reinstalar -Apps $apps) -join " ") -match "se reinstalan; ya estaban al día") "Marcar una aplicación al día debe decir que se reinstala"
        $atrasada = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "atrasados" "9 en 3.3.1; el kit está en 3.3.2"))
        Exigir ((@(Obtener-Pendientes -Equipo $equipo -Seleccion $reinstalar -Apps $atrasada) -join " ") -match "se actualizan: 9 en 3.3.1") "Comandos atrasados deben decir que se actualizan"
    }

    Probar-Caso "Nada que hacer, accesos sin carpeta y equipo con problemas: cada uno con su razón" {
        $equipo = Nuevo-Equipo
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "al día" "los 9"))
        Exigir ((@(Obtener-Bloqueos -Equipo $equipo -Seleccion (Nueva-Seleccion) -Apps $apps) -join " ") -match "No hay nada que hacer") "Sin nada marcado debía decirlo"
        Exigir ((@(Obtener-Bloqueos -Equipo $equipo -Seleccion (Nueva-Seleccion -AccesosPedidos $true) -Apps $apps) -join " ") -match "carpeta que contiene tus proyectos") "Accesos sin carpeta debía bloquear"
        $roto = Nuevo-Equipo -Fallos 2
        Exigir ((@(Obtener-Bloqueos -Equipo $roto -Seleccion (Nueva-Seleccion -ComandosApps @("claude-code")) -Apps $apps) -join " ") -match "2 problema") "Un equipo con problemas debía bloquear"
        Exigir ((@(Obtener-Bloqueos -Equipo $equipo -Seleccion (Nueva-Seleccion -ComandosApps @("claude-code")) -Apps $apps)).Count -eq 0) "Sin Git ni otra cosa marcada, reinstalar comandos no debe bloquear"
    }

    Probar-Caso "Git es obligatorio: sin Git y sin marcarlo bloquea; marcado o ya instalado, no" {
        $sinGit = Nuevo-Equipo -Git $false
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "al día" "los 9"))
        $sin = Nueva-Seleccion -ComandosApps @("claude-code")
        Exigir ((@(Obtener-Bloqueos -Equipo $sinGit -Seleccion $sin -Apps $apps) -join " ") -match "Git es requisito del kit") "Sin Git y sin marcarlo debía bloquear"
        $con = Nueva-Seleccion -ComandosApps @("claude-code") -InstalarGit $true
        Exigir (@(Obtener-Bloqueos -Equipo $sinGit -Seleccion $con -Apps $apps).Count -eq 0) "Con Git marcado no debía bloquear"
    }

    Probar-Caso "core.quotepath: se propone si Git lo tiene mal y no si está bien" {
        $mal = Nuevo-Equipo -Quotepath ""
        $p = Nueva-Propuesta -Equipo $mal -Apps $appsVacias
        Exigir ($p.fijarQuotepath -and -not $p.instalarGit) "Con Git y core.quotepath sin fijar debía proponerlo"
        Exigir ((@(Obtener-Pendientes -Equipo $mal -Seleccion $p -Apps $appsVacias) -join " ") -match "ajuste core.quotepath") "Lo que se hará debía nombrarlo"
        Exigir (-not (Nueva-Propuesta -Equipo (Nuevo-Equipo) -Apps $appsVacias).fijarQuotepath) "Con core.quotepath en false no debía proponerlo"
    }

    Probar-Caso "Estado de los comandos: no instalados, al día, incompletos, atrasados y otra copia" {
        $destino = Join-Path $temporal "comandos"
        Exigir ((Resumir-EstadoComandos -Raiz $kit -Aplicacion "claude-code" -Destino $destino).estado -eq "no instalados") "Sin carpeta debían figurar no instalados"
        $r = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino, "-CarpetaDatos", (Join-Path $temporal "datos"))
        Exigir ($r.codigo -eq 0) "No se pudieron instalar los comandos de prueba: $($r.texto)"
        $alDia = Resumir-EstadoComandos -Raiz $kit -Aplicacion "claude-code" -Destino $destino
        Exigir ($alDia.estado -eq "al día" -and $alDia.instalados -eq $alDia.esperados) "Recién instalados debían estar al día: $($alDia.estado)"
        Remove-Item -LiteralPath (Join-Path $destino "kit-cierre") -Recurse -Force
        Exigir ((Resumir-EstadoComandos -Raiz $kit -Aplicacion "claude-code" -Destino $destino).detalle -match "faltan 1 de") "Debía detectar el que falta"
        $archivo = Join-Path $destino "kit-retomar\SKILL.md"
        $texto = Get-Content -LiteralPath $archivo -Raw -Encoding UTF8
        [IO.File]::WriteAllText($archivo, ($texto -replace "kit-universal:version [^ >]+ -->", "kit-universal:version 0.0.1 -->"), $sinCodificar)
        $viejo = Resumir-EstadoComandos -Raiz $kit -Aplicacion "claude-code" -Destino $destino
        Exigir ($viejo.estado -eq "atrasados" -and $viejo.detalle -match "0.0.1") "Debía detectar el atrasado: $($viejo.estado) $($viejo.detalle)"
        [IO.File]::WriteAllText($archivo, $texto.Replace($kit.Replace("\", "/"), "C:/Otra Copia/Kit"), $sinCodificar)
        Exigir ((Resumir-EstadoComandos -Raiz $kit -Aplicacion "claude-code" -Destino $destino).estado -eq "otra copia") "Debía detectar la otra copia"
    }

    Probar-Caso "Paso 03: cada aplicación trae el estado de sus comandos en el JSON" {
        $destino = Join-Path $temporal "comandos-03"
        $salida = Join-Path $temporal "aplicaciones.json"
        $r = Ejecutar-Paso "03-detectar-aplicaciones.ps1" @("-RutaResultado", $salida, "-DestinoComandos", $destino)
        Exigir ($r.codigo -eq 0 -and $r.texto -match "comandos del kit: no instalados") "El paso 03 debía informar los comandos: $($r.texto)"
        $json = Get-Content -LiteralPath $salida -Raw -Encoding UTF8 | ConvertFrom-Json
        Exigir (@($json.aplicaciones | Where-Object { $_.comandos.estado -eq "no instalados" }).Count -eq 3) "Las tres aplicaciones debían figurar sin comandos en la carpeta vacía"
    }

    Probar-Caso "PATH: cada paso lee el del registro sin perder lo que ya tenía" {
        $anterior = $env:Path
        try {
            $env:Path = "C:\Ruta Propia De La Prueba"
            Actualizar-RutaDeSesion
            $partes = @($env:Path -split ";")
            Exigir ($partes[0] -eq "C:\Ruta Propia De La Prueba") "Debía conservar lo que ya tenía, primero"
            $maquina = @([Environment]::GetEnvironmentVariable("Path", "Machine") -split ";" | Where-Object { $_ })
            Exigir ($maquina.Count -eq 0 -or $partes -contains $maquina[0].Trim()) "Debía sumar el PATH del equipo"
            Actualizar-RutaDeSesion
            Exigir (@($env:Path -split ";").Count -eq $partes.Count) "Leerlo dos veces no debe duplicar nada"
        } finally { $env:Path = $anterior }
    }

    Probar-Caso "Requisitos: el acceso a GitHub que falta es pendiente y activa instalar; sin comprobar o sin remoto no" {
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "al día" "los 9"))
        function Nuevo-EquipoConAcceso([string]$Acceso, [bool]$Disponible = $true) {
            $e = Nuevo-Equipo
            $e | Add-Member -NotePropertyName kit -NotePropertyValue ([PSCustomObject]@{ git = [PSCustomObject]@{ disponible = $Disponible; acceso = $Acceso } })
            return $e
        }
        Exigir ((Obtener-AccesoGithubDe (Nuevo-Equipo)) -eq "sin-comprobar") "Un equipo.json sin el dato debe quedar sin comprobar"
        Exigir ((Obtener-AccesoGithubDe (Nuevo-EquipoConAcceso "ok")) -eq "ok") "ok"
        Exigir ((Obtener-AccesoGithubDe (Nuevo-EquipoConAcceso "sin-acceso")) -eq "falta") "sin-acceso es falta"
        Exigir ((Obtener-AccesoGithubDe (Nuevo-EquipoConAcceso "sin-red")) -eq "sin-comprobar") "sin-red es sin comprobar"
        Exigir ((Obtener-AccesoGithubDe (Nuevo-EquipoConAcceso "" $false)) -eq "sin-remoto") "Un kit sin Git no tiene remoto"
        $nada = Nueva-Seleccion
        $falta = Nuevo-EquipoConAcceso "sin-acceso"
        Exigir ((@(Obtener-Pendientes -Equipo $falta -Seleccion $nada -Apps $apps) -join " ") -match "Acceso a GitHub \(requisito\)") "Falta acceso debía ser un pendiente"
        Exigir (@(Obtener-Bloqueos -Equipo $falta -Seleccion $nada -Apps $apps).Count -eq 0) "Con el acceso como único pendiente no debe haber bloqueos"
        Exigir ((@(Obtener-Pendientes -Equipo (Nuevo-EquipoConAcceso "ok") -Seleccion $nada -Apps $apps)).Count -eq 0) "Con acceso no hay pendiente"
        Exigir ((@(Obtener-Pendientes -Equipo (Nuevo-EquipoConAcceso "sin-red") -Seleccion $nada -Apps $apps)).Count -eq 0) "Sin comprobar no es pendiente"
        $solo = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Confirmado $true -ConectarGithub $true)
        Exigir ((($solo | ForEach-Object { $_.id }) -join ",") -eq "00,01c") "Solo el acceso: el plan debía ser 00,01c, fue $(($solo | ForEach-Object { $_.id }) -join ',')"
        $sinPedido = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Confirmado $true)
        Exigir ((($sinPedido | ForEach-Object { $_.id }) -join ",") -eq "00") "Sin nada que hacer ni acceso pendiente el plan no debía traer 01c"
    }

    Probar-Caso "Requisitos: la carpeta de proyectos es obligatoria, ruta completa, se crea si falta y es pendiente solo si cambia" {
        $apps = Nuevas-Apps @((Nueva-App "claude-code" "Claude Code" $true "al día" "los 9"))
        $existente = Join-Path $temporal "Mis Proyectos"
        New-Item -ItemType Directory -Path $existente -Force | Out-Null
        $nueva = Join-Path $temporal "Proyectos Nuevos"
        function Nuevo-EquipoConCarpeta([string]$Guardada, [bool]$Existe) {
            $e = Nuevo-Equipo
            $e | Add-Member -NotePropertyName carpetaProyectos -NotePropertyValue ([PSCustomObject]@{ guardada = $Guardada; existe = $Existe })
            return $e
        }
        $vacio = Nuevo-EquipoConCarpeta "" $false
        Exigir ((@(Obtener-Bloqueos -Equipo $vacio -Seleccion (Nueva-Seleccion) -Apps $apps) -join " ") -match "Indica la carpeta de proyectos") "Sin carpeta debía bloquear"
        Exigir ((@(Obtener-Bloqueos -Equipo $vacio -Seleccion (Nueva-Seleccion -CarpetaProyectos "Proyectos\relativa") -Apps $apps) -join " ") -match "ruta completa") "Una ruta relativa debía bloquear"
        Exigir ((@(Obtener-Bloqueos -Equipo $vacio -Seleccion (Nueva-Seleccion -CarpetaProyectos "\\solo") -Apps $apps) -join " ") -match "ruta completa") "Una ruta de red sin recurso debía bloquear"
        Exigir (@(Obtener-Bloqueos -Equipo $vacio -Seleccion (Nueva-Seleccion -CarpetaProyectos "\\servidor-que-no-existe\recurso") -Apps $apps).Count -eq 0) "Una ruta de red completa no debe lanzar ni bloquear, aunque no responda"
        $archivo = Join-Path $temporal "no-es-carpeta.txt"
        Set-Content -LiteralPath $archivo -Value "x"
        Exigir ((@(Obtener-Bloqueos -Equipo $vacio -Seleccion (Nueva-Seleccion -CarpetaProyectos $archivo) -Apps $apps) -join " ") -match "es un archivo") "Un archivo debía bloquear"
        # Primera vez: nada guardado, la carpeta existe -> pendiente de guardarla, sin bloqueos.
        $s = Nueva-Seleccion -CarpetaProyectos $existente
        $pendientes = (@(Obtener-Pendientes -Equipo $vacio -Seleccion $s -Apps $apps) -join " ")
        Exigir ($pendientes -match "Carpeta de proyectos: guardar" -and $pendientes -notmatch "se crea") "Debía guardar la carpeta existente: $pendientes"
        Exigir (@(Obtener-Bloqueos -Equipo $vacio -Seleccion $s -Apps $apps).Count -eq 0) "Con la carpeta indicada no debía bloquear"
        # Carpeta que no existe -> el pendiente dice que se crea.
        Exigir ((@(Obtener-Pendientes -Equipo $vacio -Seleccion (Nueva-Seleccion -CarpetaProyectos $nueva) -Apps $apps) -join " ") -match "se crea, porque no existe") "Debía decir que la crea"
        # Ya guardada y existente (aunque con barra final y otra capitalización) -> sin pendiente.
        $guardada = Nuevo-EquipoConCarpeta $existente.ToUpper() $true
        Exigir (@(Obtener-Pendientes -Equipo $guardada -Seleccion (Nueva-Seleccion -CarpetaProyectos ($existente + "\")) -Apps $apps).Count -eq 0) "Misma carpeta ya guardada no es pendiente"
        # Guardada pero borrada del disco -> pendiente otra vez.
        $borrada = Nuevo-EquipoConCarpeta $existente $false
        Exigir (@(Obtener-Pendientes -Equipo $borrada -Seleccion $s -Apps $apps).Count -eq 1) "Una carpeta guardada que ya no existe debía volver a ser pendiente"
        # Otra carpeta distinta de la guardada -> pendiente.
        Exigir (@(Obtener-Pendientes -Equipo $guardada -Seleccion (Nueva-Seleccion -CarpetaProyectos $nueva) -Apps $apps).Count -eq 1) "Cambiar la carpeta guardada debía ser pendiente"
        # El plan: el paso 01d entra después de 00, y los accesos esperan a que termine.
        $plan = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Confirmado $true -CarpetaProyectos $nueva -RaicesAccesos $nueva -OmitirAccesoGithub $true)
        Exigir ((($plan | ForEach-Object { $_.id }) -join ",") -eq "00,01d,06") "El plan debía ser 00,01d,06: $(($plan | ForEach-Object { $_.id }) -join ',')"
        Exigir (((@($plan | Where-Object id -eq "06"))[0].dependencias -join ",") -eq "00,01d") "Los accesos deben esperar a la carpeta de proyectos"
        Exigir (((@($plan | Where-Object id -eq "01d"))[0].parametros.CarpetaProyectos) -eq $nueva) "El paso no recibió la carpeta"
        # Una selección sin carpeta (equipo sin el dato) no se bloquea ni pide nada: compatibilidad con un equipo.json anterior.
        Exigir (@(Obtener-Bloqueos -Equipo (Nuevo-Equipo) -Seleccion (Nueva-Seleccion -ComandosApps @("claude-code")) -Apps $apps).Count -eq 0) "Sin el dato del diagnóstico no se exige la carpeta"
    }
} finally {
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Qué necesitas ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-seleccion-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Qué necesitas: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitSeleccionPruebas ", [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $temporal -Recurse -Force }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
