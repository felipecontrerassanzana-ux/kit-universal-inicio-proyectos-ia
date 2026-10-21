# Funciones compartidas por los pasos del instalador. Se cargan con dot-sourcing.
# Compatible con Windows PowerShell 5.1 y PowerShell 7.

function Obtener-RaizKit {
    # Este archivo vive en <kit>/04_Recursos_Reutilizables/Codigo/Instalador_del_kit/modulos/
    $carpeta = $PSScriptRoot
    foreach ($nivel in 1..4) { $carpeta = Split-Path -Parent $carpeta }
    return $carpeta
}

function Probar-KitValido {
    param([Parameter(Mandatory = $true)][string]$Raiz)
    return (Test-Path -LiteralPath (Join-Path $Raiz "README.md") -PathType Leaf) -and
        (Test-Path -LiteralPath (Join-Path $Raiz "04_Recursos_Reutilizables\Adaptadores\Comandos_del_kit\instalar.py") -PathType Leaf)
}

function Obtener-VersionKit {
    param([Parameter(Mandatory = $true)][string]$Raiz)
    $readme = Join-Path $Raiz "README.md"
    if (-not (Test-Path -LiteralPath $readme -PathType Leaf)) { return "desconocida" }
    $texto = Get-Content -LiteralPath $readme -Raw -Encoding UTF8
    $encontrada = [regex]::Match($texto, "Versión metodológica: (\d+\.\d+\.\d+)")
    if ($encontrada.Success) { return $encontrada.Groups[1].Value }
    return "desconocida"
}

function Obtener-CarpetaComandos {
    # Misma tabla que APLICACIONES en instalar.py: Codex y OpenCode comparten carpeta.
    param([Parameter(Mandatory = $true)][ValidateSet("claude-code", "codex", "opencode")][string]$Aplicacion)
    if ($Aplicacion -eq "claude-code") { return (Join-Path $env:USERPROFILE ".claude\skills") }
    return (Join-Path $env:USERPROFILE ".agents\skills")
}

function Separar-Lista {
    # Los parametros llegan al paso como una sola cadena: "a,b,c".
    param([string]$Texto)
    return @($Texto -split "[,;]" | ForEach-Object { $_.Trim() } | Where-Object { $_ })
}

function Actualizar-RutaDeSesion {
    # Una sesion abierta no ve el PATH que cambia un instalador: se vuelve a leer del registro.
    $maquina = [Environment]::GetEnvironmentVariable("Path", "Machine")
    $usuario = [Environment]::GetEnvironmentVariable("Path", "User")
    $env:Path = (@($maquina, $usuario) | Where-Object { $_ }) -join ";"
}

function Buscar-Comando {
    param([Parameter(Mandatory = $true)][string]$Nombre)
    $comando = Get-Command -Name $Nombre -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($comando) { return $comando.Source }
    return $null
}

function Buscar-Python {
    # Provisional: el paso 02 lo reemplaza con la deteccion completa. Aqui basta con el
    # minimo que necesita el paso 04. Que exista el comando no prueba nada: el acceso de
    # WindowsApps existe sin Python y solo abre la tienda, asi que se ejecuta y se lee la version.
    $candidatos = @(
        @{ Exe = "py"; Args = @("-3") },
        @{ Exe = "python"; Args = @() },
        @{ Exe = "python3"; Args = @() }
    )
    foreach ($candidato in $candidatos) {
        $ruta = Buscar-Comando $candidato.Exe
        if (-not $ruta) { continue }
        try {
            $salida = & $ruta @($candidato.Args) "-c" "import sys; print('%d.%d' % sys.version_info[:2]); print(sys.executable)" 2>$null
        } catch { continue }
        if ($LASTEXITCODE -ne 0 -or @($salida).Count -lt 2) { continue }
        $version = [version]([string]@($salida)[0])
        if ($version -ge [version]"3.9") { return [string]@($salida)[1] }
    }
    return $null
}

function Instalar-ConWinget {
    <#
      Instala un paquete con winget solo si falta. Nunca instala sin -Confirmado: la ventana
      muestra antes los terminos de winget y pide aceptarlos. Devuelve el codigo de salida del paso.
    #>
    param(
        [Parameter(Mandatory = $true)][string]$Nombre,
        [Parameter(Mandatory = $true)][string]$IdPaquete,
        [Parameter(Mandatory = $true)][string]$Comando,
        [switch]$Confirmado,
        [switch]$Simular
    )
    $ruta = Buscar-Comando $Comando
    if ($ruta) {
        Write-Host "OMITIDO: $Nombre ya está instalado ($ruta)."
        return 0
    }
    if ($Simular) {
        Write-Host "SIMULADO: instalaría $Nombre con: winget install -e --id $IdPaquete"
        return 0
    }
    if (-not $Confirmado) {
        Write-Host "FALTA CONFIRMACIÓN: $Nombre no está instalado y no se instala sin que la persona lo acepte."
        return 1
    }
    if (-not (Buscar-Comando "winget")) {
        Write-Host "ERROR: falta winget, necesario para instalar $Nombre. Se instala con la tienda de Windows (Instalador de aplicación)."
        return 1
    }
    Write-Host "Instalando $Nombre con winget ($IdPaquete). Windows puede pedir permiso de administrador."
    & winget install -e --id $IdPaquete --accept-package-agreements --accept-source-agreements 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) }
    $codigoWinget = $LASTEXITCODE
    Actualizar-RutaDeSesion
    $ruta = Buscar-Comando $Comando
    if (-not $ruta) {
        Write-Host "ERROR: winget terminó con código $codigoWinget y el comando '$Comando' sigue sin responder. Cierre y abra la ventana, o instale $Nombre a mano."
        return 1
    }
    Write-Host "Correcto: $Nombre instalado ($ruta)."
    return 0
}
