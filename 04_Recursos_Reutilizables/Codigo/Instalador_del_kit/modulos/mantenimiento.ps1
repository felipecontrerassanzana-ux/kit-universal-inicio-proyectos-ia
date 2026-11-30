# Comprobaciones y acciones de mantenimiento del kit: estado de Git, configuración de Git, modelo
# predeterminado de Claude Code, comandos instalados, registro de lo instalado y ejecución de instalar.py.
# Se carga con dot-sourcing, después de comun.ps1. Compatible con Windows PowerShell 5.1 y PowerShell 7.

$script:MarcaKit = "<!-- kit-universal:adaptador-claude-code -->"
$script:CarpetaComandosKit = "04_Recursos_Reutilizables\Adaptadores\Comandos_del_kit"
function Obtener-CarpetaComandosDeKit {
    param([string]$Raiz)
    $nueva = "Recursos\Adaptadores\Comandos"
    if (Test-Path -LiteralPath (Join-Path $Raiz "$nueva\instalar.py") -PathType Leaf) { return $nueva }
    return $script:CarpetaComandosKit
}

function Obtener-CarpetaDatos {
    param([string]$CarpetaDatos = "")
    if ($CarpetaDatos) { return $CarpetaDatos }
    return (Join-Path $env:LOCALAPPDATA "KitUniversal")
}

# --- Git del kit y configuración de Git ---

function Invocar-GitConTope {
    <#
      Ejecuta git con un tope de tiempo y sin que se quede esperando una contraseña: sin -Interactivo no deja que
      Git ni el Git Credential Manager pidan credenciales, y una consulta lenta se corta a los -Segundos. Con
      -Interactivo deja que el Git Credential Manager abra el navegador para iniciar sesión. Devuelve Codigo, Salida,
      Error y TiempoAgotado. Compatible con Windows PowerShell 5.1 (sin ArgumentList).
    #>
    param(
        [Parameter(Mandatory = $true)][string]$Git,
        [Parameter(Mandatory = $true)][string]$Raiz,
        [Parameter(Mandatory = $true)][string[]]$Argumentos,
        [int]$Segundos = 15,
        [switch]$Interactivo
    )
    $citar = { param([string]$t) if ($t -match '[\s"]') { '"' + ($t -replace '(\\*)"', '$1$1\"' -replace '(\\+)$', '$1$1') + '"' } else { $t } }
    $informacion = New-Object System.Diagnostics.ProcessStartInfo
    $informacion.FileName = $Git
    $informacion.Arguments = ((@("-C", $Raiz.TrimEnd("\", "/")) + @($Argumentos)) | ForEach-Object { & $citar $_ }) -join " "
    $informacion.UseShellExecute = $false
    $informacion.RedirectStandardOutput = $true
    $informacion.RedirectStandardError = $true
    $informacion.CreateNoWindow = $true
    if (-not $Interactivo) {
        $informacion.EnvironmentVariables["GIT_TERMINAL_PROMPT"] = "0"
        $informacion.EnvironmentVariables["GCM_INTERACTIVE"] = "never"
    }
    $informacion.EnvironmentVariables["LC_ALL"] = "C"
    $proceso = [System.Diagnostics.Process]::Start($informacion)
    $salida = $proceso.StandardOutput.ReadToEndAsync()
    $lecturaError = $proceso.StandardError.ReadToEndAsync()
    if (-not $proceso.WaitForExit($Segundos * 1000)) {
        try { $proceso.Kill() } catch { $null = $_ }
        return [PSCustomObject]@{ Codigo = -1; Salida = ""; Error = "tiempo agotado"; TiempoAgotado = $true }
    }
    $proceso.WaitForExit()
    return [PSCustomObject]@{ Codigo = $proceso.ExitCode; Salida = ([string]$salida.Result).Trim(); Error = ([string]$lecturaError.Result).Trim(); TiempoAgotado = $false }
}

function Clasificar-AccesoGit {
    # Qué dice un fallo de Git sobre el acceso al repositorio: «sin-acceso» si GitHub rechaza las credenciales o no
    # deja ver el repositorio (para un repositorio privado dice «not found»), «sin-red» en cualquier otro caso.
    param([string]$Texto)
    if ($Texto -match "(?i)authentication failed|could not read username|terminal prompts disabled|repository not found|returned error: 40[134]|permission denied|access denied|invalid credentials|not authorized") { return "sin-acceso" }
    return "sin-red"
}

function Obtener-EstadoGitKit {
    # Solo lee. Con -Buscar consulta el remoto (git fetch), que no toca los archivos del kit, sin pedir credenciales y con tope
    # de tiempo; el campo «acceso» queda en «ok», «sin-acceso» (GitHub no deja ver el repositorio), «sin-red», «sin-remoto» o vacío (no se consultó).
    param([Parameter(Mandatory = $true)][string]$Raiz, [switch]$Buscar)
    $estado = [ordered]@{ disponible = $false; motivo = ""; rama = ""; principal = $false; nombrePrincipal = "main"; limpio = $true; cambios = 0; remoto = $false; atras = 0; adelante = 0; acceso = ""; detalleAcceso = ""; etiqueta = "" }
    $git = Buscar-Comando "git"
    if (-not $git) { $estado.motivo = "Git no está instalado"; return [PSCustomObject]$estado }
    if (-not (Test-Path -LiteralPath (Join-Path $Raiz ".git"))) { $estado.motivo = "esta copia del kit no es un repositorio Git"; return [PSCustomObject]$estado }
    $rama = @(& $git -C $Raiz branch --show-current 2>&1)
    if ($LASTEXITCODE -ne 0) { $estado.motivo = "Git no pudo leer la copia del kit: $($rama -join ' ')"; return [PSCustomObject]$estado }
    $estado.disponible = $true
    # Con HEAD separado (una copia sacada por un commit o una etiqueta) Git no imprime rama: la lista queda vacía y
    # [string] de lo que devuelve Select-Object sobre ella es $null, no "" (falló así en el flujo de GitHub).
    $primera = $rama | Select-Object -First 1
    $estado.rama = if ($null -eq $primera) { "" } else { ([string]$primera).Trim() }
    $cambios = @(Usar-StderrTolerante { & $git -C $Raiz status --porcelain 2>$null })
    $estado.cambios = $cambios.Count
    $estado.limpio = ($cambios.Count -eq 0)
    $cabeza = @(Usar-StderrTolerante { & $git -C $Raiz symbolic-ref --short refs/remotes/origin/HEAD 2>$null })
    if ($LASTEXITCODE -eq 0 -and $cabeza.Count -gt 0) { $estado.nombrePrincipal = ([string]$cabeza[0]).Trim() -replace "^origin/", "" }
    $estado.principal = ($estado.rama -eq $estado.nombrePrincipal)
    if ($Buscar) {
        $origen = Invocar-GitConTope -Git $git -Raiz $Raiz -Argumentos @("remote", "get-url", "origin") -Segundos 5
        if ($origen.Codigo -ne 0) { $estado.acceso = "sin-remoto" }
        else {
            $consulta = Invocar-GitConTope -Git $git -Raiz $Raiz -Argumentos @("fetch", "--quiet", "--tags", "origin") -Segundos 15
            if ($consulta.Codigo -eq 0) { $estado.acceso = "ok" } else { $estado.acceso = Clasificar-AccesoGit -Texto $consulta.Error; $estado.detalleAcceso = $consulta.Error }
        }
    }
    Usar-StderrTolerante { & $git -C $Raiz rev-parse --verify --quiet "origin/$($estado.nombrePrincipal)" 2>$null | Out-Null }
    if ($LASTEXITCODE -eq 0) {
        $estado.remoto = $true
        if ($Buscar -and $estado.acceso -ne "ok") {
            $estado.atras = $null
            $estado.adelante = $null
            return [PSCustomObject]$estado
        }
        $cuenta = @(Usar-StderrTolerante { & $git -C $Raiz rev-list --left-right --count "HEAD...origin/$($estado.nombrePrincipal)" 2>$null })
        if ($LASTEXITCODE -eq 0 -and $cuenta.Count -gt 0) {
            $partes = ([string]$cuenta[0]) -split "\s+"
            $estado.adelante = [int]$partes[0]
            $estado.atras = [int]$partes[1]
        }
        # Un equipo recibe versiones publicadas (DK-051): «atras» se mide contra la última etiqueta vX.Y.Z de la rama principal y no
        # contra su punta, que puede traer trabajo entre dos publicaciones. Sin etiquetas (antes de la primera) se usa la punta.
        $etiquetas = @(Usar-StderrTolerante { & $git -C $Raiz tag --list "v[0-9]*" --merged "origin/$($estado.nombrePrincipal)" --sort=-v:refname 2>$null })
        if ($LASTEXITCODE -eq 0 -and $etiquetas.Count -gt 0 -and ([string]$etiquetas[0]).Trim()) {
            $estado.etiqueta = ([string]$etiquetas[0]).Trim()
            $cuentaEtiqueta = @(Usar-StderrTolerante { & $git -C $Raiz rev-list --count "HEAD..$($estado.etiqueta)" 2>$null })
            if ($LASTEXITCODE -eq 0 -and $cuentaEtiqueta.Count -gt 0) { $estado.atras = [int]$cuentaEtiqueta[0] }
        }
    }
    return [PSCustomObject]$estado
}

function Obtener-AvisosGitKit {
    param([Parameter(Mandatory = $true)][object]$Estado)
    $avisos = @()
    if (-not $Estado.disponible) { return $avisos }
    if (-not $Estado.principal -and -not $Estado.rama) { $avisos += "El kit no está en ninguna rama (HEAD separado: se sacó un commit o una etiqueta), no en la principal ('$($Estado.nombrePrincipal)'). Un proyecto que lo adopte o lo revise ve ese commit, no lo integrado." }
    elseif (-not $Estado.principal) { $avisos += "El kit está en la rama '$($Estado.rama)', no en la principal ('$($Estado.nombrePrincipal)'). Un proyecto que lo adopte o lo revise ve lo que esa rama tenga, no lo integrado." }
    if (-not $Estado.limpio) { $avisos += "El kit tiene $($Estado.cambios) cambio(s) sin confirmar." }
    if ($Estado.acceso -eq "sin-acceso") { $avisos += "Sin acceso al repositorio del kit en GitHub: esta copia no recibirá actualizaciones, y es un requisito del kit. Inicie sesión con «Conectar con GitHub» (en Mantenimiento, o al instalar) y pida al responsable la invitación como colaborador." }
    if ($Estado.acceso -eq "sin-red") { $avisos += "No se pudo consultar GitHub; no se sabe si el kit está al día. Vuelva a intentarlo cuando tenga acceso." }
    if ($Estado.principal -and $Estado.atras -gt 0) { $avisos += "La copia del kit va $($Estado.atras) commit(s) detrás de $(if ($Estado.etiqueta) { "la última versión publicada ($($Estado.etiqueta))" } else { 'el remoto' }): se actualiza desde Mantenimiento." }
    return $avisos
}

function Obtener-ConfiguracionGit {
    # Con -Raiz, la identidad (user.name y user.email) es la que Git ve dentro de esa carpeta: global o propia del
    # repositorio. Quien trabaja con una identidad distinta por proyecto no tiene una global y no por eso le falta.
    # Sin -Raiz, solo la global. core.quotepath se lee siempre de la global, que es la que el instalador fija.
    param([string]$Raiz = "")
    $git = Buscar-Comando "git"
    $configuracion = [ordered]@{ disponible = [bool]$git; nombre = $false; correo = $false; quotepath = "" }
    if (-not $git) { return [PSCustomObject]$configuracion }
    $lugar = if ($Raiz -and (Test-Path -LiteralPath (Join-Path $Raiz ".git"))) { @("-C", $Raiz, "config") } else { @("config", "--global") }
    $nombre = @(& $git @lugar --get user.name 2>$null)
    $correo = @(& $git @lugar --get user.email 2>$null)
    $quote = @(& $git config --global --get core.quotepath 2>$null)
    $configuracion.nombre = [bool]($nombre -and ([string]$nombre[0]).Trim())
    $configuracion.correo = [bool]($correo -and ([string]$correo[0]).Trim())
    if ($quote.Count -gt 0) { $configuracion.quotepath = ([string]$quote[0]).Trim() }
    return [PSCustomObject]$configuracion
}

function Obtener-ModeloPredeterminadoClaude {
    # Lo que fija el usuario en ~/.claude/settings.json (lo escribe «/model <nombre>») y, por encima de
    # eso, ANTHROPIC_MODEL. Los ajustes de proyecto y de la organización no se leen aquí.
    param([string]$RutaConfiguracion = "", [string]$VariableEntorno = $env:ANTHROPIC_MODEL)
    if (-not $RutaConfiguracion) { $RutaConfiguracion = Join-Path $env:USERPROFILE ".claude\settings.json" }
    $valor = ""
    $origen = ""
    if (Test-Path -LiteralPath $RutaConfiguracion -PathType Leaf) {
        try {
            $datos = Get-Content -LiteralPath $RutaConfiguracion -Raw -Encoding UTF8 | ConvertFrom-Json
            if ($datos.PSObject.Properties["model"] -and $datos.model) { $valor = [string]$datos.model; $origen = "settings.json" }
        } catch { $valor = "" }
    }
    if ($VariableEntorno) { $valor = $VariableEntorno; $origen = "ANTHROPIC_MODEL" }
    return [PSCustomObject]@{ valor = $valor; origen = $origen }
}

function Probar-ModeloMasCapaz {
    # El kit llama «más capaz» a Opus y a Fable; «best» es el alias de documentación para el mejor disponible.
    param([string]$Valor)
    return [bool]($Valor -match "(?i)opus|fable|^best")
}

function Obtener-AvisosEquipo {
    # Los avisos del diagnóstico, con el mismo texto en el paso 00 y en la ventana.
    param([string[]]$AvisosKit = @(), [object]$ConfiguracionGit = $null, [object]$Modelo = $null)
    $avisos = @($AvisosKit | Where-Object { $_ })
    if ($ConfiguracionGit -and $ConfiguracionGit.disponible) {
        if (-not $ConfiguracionGit.nombre -or -not $ConfiguracionGit.correo) { $avisos += "Git no tiene identidad (user.name y user.email) ni global ni en el kit: cada proyecto necesitará la suya antes del primer commit. Se fija con git config, global o por proyecto." }
        if ($ConfiguracionGit.quotepath -ne "false") { $avisos += "Git muestra los nombres con tildes y ñ como códigos, por ejemplo Gu\303\255a (core.quotepath no está en false). Se corrige con «Tildes en Git», en Inicio, al aceptar." }
    }
    if ($Modelo -and $Modelo.valor -and (Probar-ModeloMasCapaz $Modelo.valor)) {
        $avisos += "El modelo predeterminado de Claude Code es '$($Modelo.valor)' ($($Modelo.origen)): toda sesión nueva empieza con el más capaz. Para volver al intermedio: /model sonnet."
    }
    return $avisos
}

# --- Comandos instalados ---

function Normalizar-RutaKit {
    param([string]$Ruta)
    if (-not $Ruta) { return "" }
    return ($Ruta.Replace("\", "/").TrimEnd("/")).ToLowerInvariant()
}

function Leer-RaizDeComando {
    # La raíz del kit que quedó escrita en un comando instalado: aparece antes de MANUAL_USUARIO.md
    # o de MODELOS.md en la línea del nivel de modelo.
    param([string]$Texto)
    $encontrada = [regex]::Match($Texto, '`([^`\r\n]+?)/(?:MANUAL_USUARIO\.md|(?:Recursos|04_Recursos_Reutilizables)/Adaptadores/(?:(?:Claude|Claude_Code)/MODELOS|NIVELES_DE_MODELO)\.md)`')
    if ($encontrada.Success) { return $encontrada.Groups[1].Value }
    return ""
}

function Obtener-ComandosInstalados {
    <#
      Cada comando con la marca del kit en la carpeta de una aplicación: su versión, a qué copia del kit
      apunta y en qué estado está frente al kit actual.
    #>
    param(
        [Parameter(Mandatory = $true)][string]$Raiz,
        [Parameter(Mandatory = $true)][string]$Aplicacion,
        [string]$Destino = ""
    )
    $carpeta = if ($Destino) { $Destino } else { Obtener-CarpetaComandos -Aplicacion $Aplicacion }
    $versionKit = Obtener-VersionKit -Raiz $Raiz
    $propios = @(Get-ChildItem -LiteralPath (Join-Path $Raiz "$(Obtener-CarpetaComandosDeKit -Raiz $Raiz)\skills") -Directory -ErrorAction SilentlyContinue | ForEach-Object { $_.Name })
    $lista = @()
    if (-not (Test-Path -LiteralPath $carpeta -PathType Container)) { return $lista }
    foreach ($directorio in Get-ChildItem -LiteralPath $carpeta -Directory) {
        $archivo = Join-Path $directorio.FullName "SKILL.md"
        if (-not (Test-Path -LiteralPath $archivo -PathType Leaf)) { continue }
        $texto = Get-Content -LiteralPath $archivo -Raw -Encoding UTF8
        if (-not $texto.Contains($script:MarcaKit)) { continue }
        $version = [regex]::Match($texto, "<!-- kit-universal:version ([^ >]+) -->")
        $raizEscrita = Leer-RaizDeComando -Texto $texto
        $versionEscrita = if ($version.Success) { $version.Groups[1].Value } else { "" }
        $estado = "al día"
        if ($propios -notcontains $directorio.Name) { $estado = "obsoleto" }
        elseif (-not $versionEscrita) { $estado = "sin versión" }
        elseif ($versionEscrita -ne $versionKit) { $estado = "atrasado" }
        elseif ($raizEscrita -and (Normalizar-RutaKit $raizEscrita) -ne (Normalizar-RutaKit $Raiz)) { $estado = "otra copia" }
        $lista += [PSCustomObject]@{ nombre = $directorio.Name; version = $versionEscrita; raiz = $raizEscrita; estado = $estado; carpeta = $carpeta }
    }
    return $lista
}

function Resumir-EstadoComandos {
    <#
      El estado de los comandos del kit en una aplicación, en una palabra y una frase: «al día», «no instalados»,
      «incompletos», «atrasados» u «otra copia». Es lo que la ventana usa para proponer o no instalarlos.
    #>
    param([Parameter(Mandatory = $true)][string]$Raiz, [Parameter(Mandatory = $true)][string]$Aplicacion, [string]$Destino = "")
    $esperados = @(Get-ChildItem -LiteralPath (Join-Path $Raiz "$(Obtener-CarpetaComandosDeKit -Raiz $Raiz)\skills") -Directory -ErrorAction SilentlyContinue).Count
    $comandos = @(Obtener-ComandosInstalados -Raiz $Raiz -Aplicacion $Aplicacion -Destino $Destino)
    $vigentes = @($comandos | Where-Object { $_.estado -ne "obsoleto" })
    $versionKit = Obtener-VersionKit -Raiz $Raiz
    $otra = @($vigentes | Where-Object { $_.estado -eq "otra copia" })
    $viejos = @($vigentes | Where-Object { $_.estado -in @("atrasado", "sin versión") })
    if ($vigentes.Count -eq 0) { $estado = "no instalados"; $detalle = "faltan los $esperados" }
    elseif ($otra.Count -gt 0) { $estado = "otra copia"; $detalle = "$($otra.Count) apuntan a otra copia del kit ($($otra[0].raiz))" }
    elseif ($viejos.Count -gt 0) {
        $versiones = @($viejos | ForEach-Object { if ($_.version) { $_.version } else { "sin versión" } } | Select-Object -Unique) -join ", "
        $estado = "atrasados"; $detalle = "$($viejos.Count) en $versiones; el kit está en $versionKit"
    }
    elseif ($vigentes.Count -lt $esperados) { $estado = "incompletos"; $detalle = "faltan $($esperados - $vigentes.Count) de $esperados" }
    else { $estado = "al día"; $detalle = "los $esperados en la versión $versionKit" }
    $obsoletos = @($comandos | Where-Object { $_.estado -eq "obsoleto" }).Count
    if ($obsoletos -gt 0) { $detalle += "; además, $obsoletos obsoleto(s) para retirar" }
    return [PSCustomObject]@{ estado = $estado; detalle = $detalle; instalados = $vigentes.Count; esperados = $esperados }
}

# --- Registro de lo que instaló el instalador ---

function Obtener-RutaRegistro {
    param([string]$CarpetaDatos = "")
    return (Join-Path (Obtener-CarpetaDatos $CarpetaDatos) "instalado.json")
}

function Leer-RegistroInstalacion {
    param([string]$CarpetaDatos = "")
    $ruta = Obtener-RutaRegistro $CarpetaDatos
    if (-not (Test-Path -LiteralPath $ruta -PathType Leaf)) { return @() }
    # Windows PowerShell 5.1 entrega un arreglo JSON como un solo objeto: se enumera para aplanarlo, o al
    # volver a guardarlo quedaría envuelto en {value, Count} y se perderían entradas.
    try { return @(Get-Content -LiteralPath $ruta -Raw -Encoding UTF8 | ConvertFrom-Json | ForEach-Object { $_ }) } catch { return @() }
}

function Registrar-Instalacion {
    # Solo se llama cuando algo se instaló de verdad, nunca cuando ya estaba.
    param(
        [Parameter(Mandatory = $true)][string]$Que,
        [Parameter(Mandatory = $true)][string]$Via,
        [string]$Detalle = "",
        [string]$CarpetaDatos = ""
    )
    $ruta = Obtener-RutaRegistro $CarpetaDatos
    $carpeta = Split-Path -Parent $ruta
    if (-not (Test-Path -LiteralPath $carpeta)) { New-Item -ItemType Directory -Path $carpeta -Force | Out-Null }
    $entradas = @(Leer-RegistroInstalacion $CarpetaDatos)
    $entradas += [PSCustomObject]@{ fecha = (Get-Date).ToString("o"); que = $Que; via = $Via; detalle = $Detalle }
    $temporal = "$ruta.tmp-$PID"
    ConvertTo-Json -InputObject @($entradas) -Depth 4 | Set-Content -LiteralPath $temporal -Encoding UTF8
    Move-Item -LiteralPath $temporal -Destination $ruta -Force
}

# --- instalar.py ---

function Obtener-RutaPython {
    param([string]$Indicada = "")
    if ($Indicada) { return $Indicada }
    $encontrado = Buscar-Python
    if ($encontrado) { return $encontrado.Ruta }
    return $null
}

function Ejecutar-InstaladorComandos {
    # Llama a instalar.py sin duplicar su lógica; devuelve su código de salida y deja su texto en la salida del paso.
    param(
        [Parameter(Mandatory = $true)][string]$Python,
        [Parameter(Mandatory = $true)][string]$KitRaiz,
        [Parameter(Mandatory = $true)][string]$Aplicacion,
        [string[]]$Opciones = @(),
        [string]$Destino = ""
    )
    $instalador = Join-Path $KitRaiz "$(Obtener-CarpetaComandosDeKit -Raiz $KitRaiz)\instalar.py"
    $argumentos = @("-I", $instalador, "--aplicacion", $Aplicacion, "--kit", $KitRaiz) + @($Opciones)
    if ($Destino) { $argumentos += @("--destino", $Destino) }
    # instalar.py escribe en UTF-8; PowerShell 5.1 lee la salida con la página de códigos de la consola (850 en una consola nueva)
    # y las tildes salían como «├│». Se lee como UTF-8 y se restaura la codificación antes de escribir, para que el paso hable
    # como todos los demás y el motor lea lo mismo que se emitió.
    $codificacionAnterior = $null
    try { $codificacionAnterior = [Console]::OutputEncoding; [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { $codificacionAnterior = $null }
    $lineas = @()
    $interprete = $Python
    try {
        $lineas = @(Usar-StderrTolerante { & $interprete @argumentos 2>&1 | ForEach-Object { "{0}" -f $_ } })
        $codigo = $LASTEXITCODE
    } finally {
        if ($codificacionAnterior) { try { [Console]::OutputEncoding = $codificacionAnterior } catch { $null = $_ } }
    }
    # Se escribe con la codificación original: quien lee la salida del paso (el motor) espera esa, no UTF-8.
    foreach ($linea in $lineas) { Write-Host $linea }
    return $codigo
}

$script:CarpetaMoverKit = "04_Recursos_Reutilizables\Codigo\Mover_proyecto"

function Obtener-ElementosDeMudanza {
    # Lo que hay en el primer nivel de la carpeta de origen, con su peso y su estado de Git, para elegir qué se lleva. Solo lee. Lo hace la
    # misma herramienta de la mudanza (desde una copia en la carpeta temporal) y devuelve Codigo, Elementos y Texto (el error, si lo hubo).
    param(
        [Parameter(Mandatory = $true)][string]$Python,
        [Parameter(Mandatory = $true)][string]$KitRaiz,
        [Parameter(Mandatory = $true)][string]$Desde,
        [string]$Hasta = ""
    )
    $temporal = Join-Path ([System.IO.Path]::GetTempPath()) ("KitUniversal-mover-" + [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Path $temporal -Force | Out-Null
    Get-ChildItem -LiteralPath (Join-Path $KitRaiz $script:CarpetaMoverKit) -Filter "*.py" -File | Copy-Item -Destination $temporal
    $argumentos = @("-I", (Join-Path $temporal "mover_carpeta.py"), $Desde.TrimEnd("\", "/"))
    if ($Hasta) { $argumentos += $Hasta.TrimEnd("\", "/") }
    $argumentos += "--listar-json"
    $codificacionAnterior = $null
    try { $codificacionAnterior = [Console]::OutputEncoding; [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { $codificacionAnterior = $null }
    $lineas = @()
    $codigo = 1
    $interprete = $Python
    Push-Location -LiteralPath $temporal
    try {
        $lineas = @(Usar-StderrTolerante { & $interprete @argumentos 2>&1 | ForEach-Object { "{0}" -f $_ } })
        $codigo = $LASTEXITCODE
    } finally {
        Pop-Location
        if ($codificacionAnterior) { try { [Console]::OutputEncoding = $codificacionAnterior } catch { $null = $_ } }
        Remove-Item -LiteralPath $temporal -Recurse -Force -ErrorAction SilentlyContinue
    }
    $texto = ($lineas -join "`n")
    $elementos = @()
    if ($codigo -eq 0) {
        # Windows PowerShell 5.1 entrega un arreglo JSON como un solo objeto: se vuelve a enumerar.
        try { $analizado = $texto | ConvertFrom-Json; $elementos = @($analizado | ForEach-Object { $_ }) } catch { $codigo = 1; $texto = "No se pudo leer la lista: $($_.Exception.Message)" }
    }
    return [PSCustomObject]@{ Codigo = $codigo; Elementos = $elementos; Texto = $texto }
}

function Ejecutar-MoverCarpeta {
    # La mudanza copia y verifica (el original no se toca hasta que se pide borrarlo). Llama a mover_carpeta.py desde una copia en la carpeta temporal, para que ni la herramienta ni este proceso usen
    # archivos del árbol que se va a mover (el kit puede estar dentro de él). Sin -Aplicar solo comprueba: simula y mira
    # qué carpetas están en uso. Devuelve su código de salida y deja su texto en la salida del paso.
    param(
        [Parameter(Mandatory = $true)][string]$Python,
        [Parameter(Mandatory = $true)][string]$KitRaiz,
        [string]$Desde = "",
        [string]$Hasta = "",
        [bool]$Aplicar = $false,
        [bool]$Forzar = $false,
        [string]$Registro = "",
        [string]$BorrarOriginal = "",
        [string]$RevisarRegistro = "",
        [string[]]$Solo = @()
    )
    $herramienta = Join-Path $KitRaiz $script:CarpetaMoverKit
    $temporal = Join-Path ([System.IO.Path]::GetTempPath()) ("KitUniversal-mover-" + [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Path $temporal -Force | Out-Null
    Get-ChildItem -LiteralPath $herramienta -Filter "*.py" -File | Copy-Item -Destination $temporal
    # Una barra final dentro de unas comillas se leería como comilla escapada.
    $argumentos = @("-I", (Join-Path $temporal "mover_carpeta.py"))
    if ($RevisarRegistro) {
        # Revisar las rutas de una mudanza ya hecha: sin -Aplicar solo lee; con -Aplicar repara lo reescribible (con respaldo).
        $argumentos += @("--revisar-restos", $RevisarRegistro.TrimEnd("\", "/"))
        if ($Aplicar) { $argumentos += "--aplicar" }
        if ($Forzar) { $argumentos += "--forzar" }
    } elseif ($BorrarOriginal) {
        # Borrar el original de una mudanza completa: sin -Aplicar solo comprueba.
        $argumentos += @("--borrar-original", $BorrarOriginal.TrimEnd("\", "/"))
        if ($Aplicar) { $argumentos += "--aplicar" }
    } else {
        $argumentos += @($Desde.TrimEnd("\", "/"), $Hasta.TrimEnd("\", "/"))
        if ($Aplicar) { $argumentos += "--aplicar" } else { $argumentos += "--comprobar-uso" }
        if ($Forzar) { $argumentos += "--forzar" }
        if ($Registro) { $argumentos += @("--registro", $Registro.TrimEnd("\", "/")) }
        # Al final: --solo toma todos los nombres que siguen.
        if (@($Solo).Count -gt 0) { $argumentos += "--solo"; $argumentos += @($Solo) }
    }
    # Como con instalar.py: la herramienta escribe en UTF-8 y PowerShell 5.1 lee con la página de códigos de la consola.
    $codificacionAnterior = $null
    try { $codificacionAnterior = [Console]::OutputEncoding; [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { $codificacionAnterior = $null }
    $codigo = 1
    $interprete = $Python
    Push-Location -LiteralPath $temporal
    try {
        # Cada línea sale al instante y no al final, para que la ventana muestre en qué proyecto va la revisión de rutas. Se escribe con la
        # codificación original (como antes, quien lee el paso espera esa) y se vuelve a UTF-8 para leer la línea siguiente.
        Usar-StderrTolerante {
            & $interprete @argumentos 2>&1 | ForEach-Object {
                $texto = "{0}" -f $_
                if ($codificacionAnterior) { try { [Console]::OutputEncoding = $codificacionAnterior } catch { $null = $_ } }
                Write-Host $texto
                try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { $null = $_ }
            }
        }
        $codigo = $LASTEXITCODE
    } finally {
        Pop-Location
        if ($codificacionAnterior) { try { [Console]::OutputEncoding = $codificacionAnterior } catch { $null = $_ } }
        Remove-Item -LiteralPath $temporal -Recurse -Force -ErrorAction SilentlyContinue
    }
    return $codigo
}
