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
        ((Test-Path -LiteralPath (Join-Path $Raiz "Recursos\Adaptadores\Comandos\instalar.py") -PathType Leaf) -or
         (Test-Path -LiteralPath (Join-Path $Raiz "04_Recursos_Reutilizables\Adaptadores\Comandos_del_kit\instalar.py") -PathType Leaf))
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
    # Misma tabla que APLICACIONES en instalar.py: cada aplicación tiene su destino.
    param([Parameter(Mandatory = $true)][ValidateSet("claude-code", "codex", "opencode")][string]$Aplicacion)
    if ($Aplicacion -eq "claude-code") { return (Join-Path $env:USERPROFILE ".claude\skills") }
    if ($Aplicacion -eq "opencode") { return (Join-Path $env:USERPROFILE ".config\opencode\skills") }
    return (Join-Path $env:USERPROFILE ".agents\skills")
}

function Separar-Lista {
    # Los parametros llegan al paso como una sola cadena: "a,b,c".
    param([string]$Texto)
    return @($Texto -split "[,;]" | ForEach-Object { $_.Trim() } | Where-Object { $_ })
}

function Actualizar-RutaDeSesion {
    # Un proceso no ve el PATH que cambia un instalador después de que arrancó: se vuelve a leer del registro.
    # Se suma a lo que el proceso ya tenía, sin quitarle nada, para no perder rutas que agregó quien lo lanzó.
    $maquina = [Environment]::GetEnvironmentVariable("Path", "Machine")
    $usuario = [Environment]::GetEnvironmentVariable("Path", "User")
    $todas = [System.Collections.Generic.List[string]]::new()
    foreach ($parte in (@($env:Path, $maquina, $usuario) -join ";") -split ";") {
        $limpia = $parte.Trim()
        if ($limpia -and -not ($todas | Where-Object { $_ -ieq $limpia })) { $todas.Add($limpia) }
    }
    $env:Path = $todas -join ";"
}

# Cada paso corre en un proceso nuevo, pero hereda el PATH del motor, que arrancó antes de instalar Git o Python.
# Leerlo de nuevo al cargar este módulo deja visible lo que instaló un paso anterior de la misma ejecución.
Actualizar-RutaDeSesion

function Buscar-Comando {
    param([Parameter(Mandatory = $true)][string]$Nombre)
    $comando = Get-Command -Name $Nombre -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($comando) { return $comando.Source }
    return $null
}

function Usar-StderrTolerante {
    <#
      Ejecuta un bloque que llama a un programa externo con 2>&1. Con ErrorActionPreference en Stop, Windows PowerShell 5.1
      convierte en excepción la primera línea que el programa escribe por stderr (avisos de winget, pip, git...) aunque termine
      bien. Dentro del bloque los errores no son terminantes; el resultado del programa es su código de salida ($LASTEXITCODE).
    #>
    param([Parameter(Mandatory = $true)][scriptblock]$Bloque)
    $preferenciaAnterior = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try { & $Bloque } finally { $ErrorActionPreference = $preferenciaAnterior }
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
        [switch]$Simular,
        [string]$CarpetaDatos = "",
        [switch]$SinMarcaOmitido
    )
    $ruta = Buscar-Comando $Comando
    if ($ruta) {
        # Con -SinMarcaOmitido el paso decide al final si hizo algo más; sin él, que ya esté instalado basta para omitirlo.
        $marca = if ($SinMarcaOmitido) { "YA ESTABA" } else { "OMITIDO" }
        Write-Host "${marca}: $Nombre ya está instalado ($ruta)."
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
    Usar-StderrTolerante { & winget install -e --id $IdPaquete --accept-package-agreements --accept-source-agreements 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }
    $codigoWinget = $LASTEXITCODE
    Actualizar-RutaDeSesion
    $ruta = Buscar-Comando $Comando
    if (-not $ruta) {
        Write-Host "ERROR: winget terminó con código $codigoWinget y el comando '$Comando' sigue sin responder. Cierre y abra la ventana, o instale $Nombre a mano."
        return 1
    }
    Write-Host "Correcto: $Nombre instalado ($ruta)."
    # Lo que se instaló de verdad queda registrado, para mostrarlo y saber qué retirar.
    if (Get-Command Registrar-Instalacion -ErrorAction SilentlyContinue) {
        try { Registrar-Instalacion -Que $Nombre -Via "winget $IdPaquete" -Detalle $ruta -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
    }
    return 0
}
