# Detección de Python y de las aplicaciones de IA. Se carga con dot-sourcing, después de comun.ps1.
# Solo lee: no instala, no cambia la configuración y nunca ejecuta los accesos de WindowsApps.
# Compatible con Windows PowerShell 5.1 y PowerShell 7.

# Los python.exe, python3.exe y py.exe de WindowsApps son accesos, no intérpretes: el de la
# tienda solo la abre, y el del gestor de Python instala uno solo si no hay ninguno. Por eso no
# se ejecutan: los intérpretes reales se buscan en el registro (PEP 514), en el PATH y en la
# lista del gestor, y cada uno se ejecuta por su ruta para leer su versión.
$script:CarpetaAccesos = "\Microsoft\WindowsApps\"
$script:RaicesPep514 = @("HKCU:\Software\Python", "HKLM:\Software\Python", "HKLM:\Software\WOW6432Node\Python")

function Probar-EsAcceso {
    param([string]$Ruta)
    return $Ruta -and $Ruta.IndexOf($script:CarpetaAccesos, [StringComparison]::OrdinalIgnoreCase) -ge 0
}

function Leer-ListaPymanager {
    # Extrae los ejecutables de la salida de «pymanager list --format=json». El gestor puede
    # escribir avisos antes del JSON, como el de su propia actualización: se lee solo la línea JSON.
    param([string[]]$Lineas)
    $rutas = @()
    foreach ($linea in @($Lineas)) {
        $texto = [string]$linea
        if (-not $texto.TrimStart().StartsWith("{")) { continue }
        try { $datos = $texto | ConvertFrom-Json } catch { continue }
        foreach ($version in @($datos.versions)) { if ($version.executable) { $rutas += [string]$version.executable } }
    }
    return $rutas
}

function Obtener-CandidatosPython {
    param(
        [string[]]$RaicesRegistro = $script:RaicesPep514,
        [switch]$SinRuta,
        [switch]$SinPymanager
    )
    $candidatos = [System.Collections.Generic.List[string]]::new()
    foreach ($raiz in $RaicesRegistro) {
        if (-not (Test-Path -LiteralPath $raiz)) { continue }
        foreach ($empresa in Get-ChildItem -LiteralPath $raiz -ErrorAction SilentlyContinue) {
            foreach ($etiqueta in Get-ChildItem -LiteralPath $empresa.PSPath -ErrorAction SilentlyContinue) {
                $clave = Join-Path $etiqueta.PSPath "InstallPath"
                if (-not (Test-Path -LiteralPath $clave)) { continue }
                $valores = Get-ItemProperty -LiteralPath $clave -ErrorAction SilentlyContinue
                if ($valores.ExecutablePath) { $candidatos.Add([string]$valores.ExecutablePath) }
                elseif ($valores."(default)") { $candidatos.Add((Join-Path ([string]$valores."(default)") "python.exe")) }
            }
        }
    }
    if (-not $SinRuta) {
        foreach ($nombre in @("python", "python3")) {
            foreach ($comando in @(Get-Command -Name $nombre -All -CommandType Application -ErrorAction SilentlyContinue)) {
                if (-not (Probar-EsAcceso $comando.Source)) { $candidatos.Add($comando.Source) }
            }
        }
    }
    if (-not $SinPymanager) {
        $pymanager = Buscar-Comando "pymanager"
        if ($pymanager) {
            # «list» no instala nada según la documentación del gestor; la variable lo asegura
            # también si en otra versión cambiara.
            $anterior = $env:PYTHON_MANAGER_AUTOMATIC_INSTALL
            $env:PYTHON_MANAGER_AUTOMATIC_INSTALL = "false"
            try { $salida = @(& $pymanager list --format=json 2>$null) } catch { $salida = @() } finally { $env:PYTHON_MANAGER_AUTOMATIC_INSTALL = $anterior }
            foreach ($ruta in Leer-ListaPymanager $salida) { $candidatos.Add($ruta) }
        }
    }
    return @($candidatos | Where-Object { $_ } | Select-Object -Unique)
}

function Probar-Python {
    # Devuelve ruta y versión si el intérprete existe, no es un acceso de WindowsApps y responde.
    param([string]$Ruta)
    if (-not $Ruta -or (Probar-EsAcceso $Ruta) -or -not (Test-Path -LiteralPath $Ruta -PathType Leaf)) { return $null }
    try {
        $salida = @(& $Ruta -I -c "import sys; print('%d.%d.%d' % sys.version_info[:3]); print(sys.executable)" 2>$null)
    } catch { return $null }
    if ($LASTEXITCODE -ne 0 -or $salida.Count -lt 2) { return $null }
    $version = $null
    if (-not [version]::TryParse(([string]$salida[0]).Trim(), [ref]$version)) { return $null }
    $ejecutable = ([string]$salida[1]).Trim()
    if (-not $ejecutable) { $ejecutable = $Ruta }
    return [PSCustomObject]@{ Ruta = $ejecutable; Version = $version }
}

function Buscar-Python {
    # El intérprete más reciente que cumple la versión mínima, o $null.
    param(
        [version]$Minima = "3.9",
        [string[]]$RaicesRegistro = $script:RaicesPep514,
        [switch]$SinRuta,
        [switch]$SinPymanager
    )
    $validos = @(foreach ($candidato in Obtener-CandidatosPython -RaicesRegistro $RaicesRegistro -SinRuta:$SinRuta -SinPymanager:$SinPymanager) {
        $python = Probar-Python $candidato
        if ($python -and $python.Version -ge $Minima) { $python }
    })
    if ($validos.Count -eq 0) { return $null }
    return ($validos | Sort-Object -Property Version -Descending | Select-Object -First 1)
}

function Buscar-PaqueteAppx {
    # Ubicación de un paquete de la tienda instalado para el usuario, o $null.
    param([Parameter(Mandatory = $true)][string]$Nombre)
    try {
        $paquete = Get-AppxPackage -Name $Nombre -ErrorAction Stop | Select-Object -First 1
        if ($paquete) { return [string]$paquete.InstallLocation }
    } catch { return $null }
    return $null
}

function Buscar-Editor {
    # Code.exe de VS Code, como lo busca accesos_directos.ps1: por el comando code y por sus dos ubicaciones de instalación.
    $candidatos = @()
    $comando = Buscar-Comando "code"
    if ($comando) { $candidatos += Join-Path (Split-Path (Split-Path $comando)) "Code.exe" }
    if ($env:LOCALAPPDATA) { $candidatos += Join-Path $env:LOCALAPPDATA "Programs\Microsoft VS Code\Code.exe" }
    if ($env:ProgramFiles) { $candidatos += Join-Path $env:ProgramFiles "Microsoft VS Code\Code.exe" }
    foreach ($ruta in $candidatos) { if (Test-Path -LiteralPath $ruta -PathType Leaf) { return $ruta } }
    return $null
}

function Detectar-Aplicaciones {
    <#
      Las tres aplicaciones donde instalar.py pone los comandos, cada una con lo que la delató, y aparte el editor.
      Según la documentación oficial consultada el 2026-10-24:
      - La aplicación de escritorio de Claude permite usar Claude Code y escribe en ~/.claude/: cuenta como Claude Code.
      - La aplicación ChatGPT para escritorio usa el agente Codex de Windows: cuenta como Codex, igual que la
        aplicación Codex de la tienda y el CLI codex, que leen la misma carpeta de comandos.
      VS Code no recibe comandos, pero lo usan los accesos de los proyectos en el escritorio.
    #>
    $claudeNativo = Join-Path $env:USERPROFILE ".local\bin\claude.exe"
    $claude = Buscar-Comando "claude"
    if (-not $claude -and (Test-Path -LiteralPath $claudeNativo -PathType Leaf)) { $claude = $claudeNativo }
    $claudeEscritorio = Buscar-PaqueteAppx "Claude"
    $codexApp = Buscar-PaqueteAppx "OpenAI.Codex"
    $chatgpt = Buscar-PaqueteAppx "OpenAI.ChatGPT-Desktop"
    $codexCli = Buscar-Comando "codex"
    $opencode = Buscar-Comando "opencode"
    $configOpencode = Join-Path $env:USERPROFILE ".config\opencode"
    $editor = Buscar-Editor

    $evidenciaClaude = @()
    if ($claude) { $evidenciaClaude += "comando en $claude" }
    if ($claudeEscritorio) { $evidenciaClaude += "aplicación de escritorio de Claude" }
    $evidenciaCodex = @()
    if ($chatgpt) { $evidenciaCodex += "ChatGPT para escritorio" }
    if ($codexApp) { $evidenciaCodex += "aplicación de la tienda" }
    if ($codexCli) { $evidenciaCodex += "CLI en $codexCli" }
    $evidenciaOpencode = if ($opencode) { "comando en $opencode" } elseif (Test-Path -LiteralPath $configOpencode) { "solo su carpeta de configuración, sin el comando" } else { "" }

    $aplicaciones = @(
        [PSCustomObject]@{ id = "claude-code"; nombre = "Claude Code"; detectada = ($evidenciaClaude.Count -gt 0); evidencia = ($evidenciaClaude -join "; ") },
        [PSCustomObject]@{ id = "codex"; nombre = "ChatGPT Codex"; detectada = ($evidenciaCodex.Count -gt 0); evidencia = ($evidenciaCodex -join "; ") },
        [PSCustomObject]@{ id = "opencode"; nombre = "OpenCode"; detectada = [bool]$opencode; evidencia = $evidenciaOpencode }
    )
    $informativas = @(
        [PSCustomObject]@{ id = "vscode"; nombre = "VS Code"; detectada = [bool]$editor; evidencia = $(if ($editor) { $editor } else { "" }) }
    )
    return [PSCustomObject]@{ aplicaciones = $aplicaciones; informativas = $informativas }
}
