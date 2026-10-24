<#
.SINOPSIS
  Pruebas de los pasos 00, 01, 01b, 04 y 05 y del módulo común. No instala nada con winget y
  escribe los comandos solo en una carpeta temporal. Correr en Windows PowerShell 5.1 y en PowerShell 7:
  los pasos se lanzan con el mismo intérprete que corre la prueba.
#>
[CmdletBinding()]
param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
$instalador = Split-Path -Parent $PSScriptRoot
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path $instalador "logs" }
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
. (Join-Path $instalador "modulos\comun.ps1")

$interprete = Join-Path $PSHOME $(if ($PSVersionTable.PSEdition -eq "Core") { "pwsh.exe" } else { "powershell.exe" })
$kit = Obtener-RaizKit
$resultados = [System.Collections.Generic.List[object]]::new()
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitInstaladorPruebas-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal -Force | Out-Null

function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { & $Prueba; $ok = $true; $detalle = "Correcto" } catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}
function Ejecutar-Paso {
    param([string]$Archivo, [string[]]$Argumentos = @())
    $salida = & $interprete -NoProfile -ExecutionPolicy Bypass -File (Join-Path $instalador "pasos\$Archivo") @Argumentos 2>&1
    return [PSCustomObject]@{ codigo = $LASTEXITCODE; texto = (@($salida) -join "`n") }
}

try {
    Probar-Caso "Todos los scripts del instalador tienen BOM y sintaxis válida" {
        foreach ($archivo in Get-ChildItem -LiteralPath $instalador -Filter "*.ps1" -File -Recurse | Where-Object { $_.FullName -notmatch "\\logs\\" }) {
            $errores = $null; $tokens = $null
            $null = [System.Management.Automation.Language.Parser]::ParseFile($archivo.FullName, [ref]$tokens, [ref]$errores)
            Exigir (@($errores).Count -eq 0) "Error de sintaxis en $($archivo.Name): $($errores[0].Message)"
            $bytes = [IO.File]::ReadAllBytes($archivo.FullName)
            Exigir ($bytes.Length -ge 3 -and $bytes[0] -eq 239 -and $bytes[1] -eq 187 -and $bytes[2] -eq 191) "$($archivo.Name) no lleva BOM UTF-8"
        }
    }

    Probar-Caso "Módulo: raíz y versión del kit" {
        Exigir (Probar-KitValido -Raiz $kit) "La raíz calculada no es un kit válido: $kit"
        Exigir ((Obtener-VersionKit -Raiz $kit) -match "^\d+\.\d+\.\d+$") "No se leyó la versión del README"
        Exigir ((Obtener-VersionKit -Raiz $temporal) -eq "desconocida") "Una carpeta sin README debe dar versión desconocida"
        Exigir (-not (Probar-KitValido -Raiz $temporal)) "Una carpeta vacía no es un kit"
    }

    Probar-Caso "Módulo: carpetas de comandos y lista de aplicaciones" {
        Exigir ((Obtener-CarpetaComandos -Aplicacion "claude-code") -like "*\.claude\skills") "Ruta de Claude Code incorrecta"
        Exigir ((Obtener-CarpetaComandos -Aplicacion "codex") -eq (Obtener-CarpetaComandos -Aplicacion "opencode")) "Codex y OpenCode comparten carpeta"
        Exigir ((Separar-Lista "claude-code, codex;opencode").Count -eq 3) "La lista no se separó en tres"
        Exigir ((Separar-Lista "").Count -eq 0) "Una lista vacía debe dar cero elementos"
    }

    Probar-Caso "Módulo: Buscar-Comando distingue lo que existe" {
        Exigir ($null -ne (Buscar-Comando "git")) "No encontró git"
        Exigir ($null -eq (Buscar-Comando "comando-que-no-existe-xyz")) "Inventó un comando inexistente"
    }

    Probar-Caso "Módulo: Buscar-Python devuelve un intérprete que responde" {
        $python = Buscar-Python
        Exigir ($null -ne $python) "No encontró Python 3.9 o posterior"
        Exigir ((& $python --version) -match "^Python 3\.(\d+)" -and [int]$Matches[1] -ge 9) "El Python devuelto no responde como 3.9 o posterior"
    }

    Probar-Caso "Instalar-ConWinget: omite, simula y nunca instala sin confirmación" {
        $codigo = @(Instalar-ConWinget -Nombre "Git" -IdPaquete "Git.Git" -Comando "git" 6>&1)
        Exigir ($codigo[-1] -eq 0) "Con la herramienta presente debe omitir con código 0"
        $codigo = @(Instalar-ConWinget -Nombre "Falsa" -IdPaquete "Falsa.Falsa" -Comando "comando-que-no-existe-xyz" -Simular 6>&1)
        Exigir ($codigo[-1] -eq 0) "En simulación debe terminar con código 0"
        Exigir (($codigo | Out-String) -match "SIMULADO") "No dijo qué haría"
        $codigo = @(Instalar-ConWinget -Nombre "Falsa" -IdPaquete "Falsa.Falsa" -Comando "comando-que-no-existe-xyz" 6>&1)
        Exigir ($codigo[-1] -eq 1) "Sin confirmación debe fallar con código 1"
        Exigir (($codigo | Out-String) -match "CONFIRMACI") "No pidió confirmación"
    }

    Probar-Caso "Paso 00: el equipo de la prueba pasa; un kit roto falla" {
        $bueno = Ejecutar-Paso "00-verificar-equipo.ps1"
        Exigir ($bueno.codigo -eq 0) "El paso 00 falló en un equipo sano: $($bueno.texto)"
        $malo = Ejecutar-Paso "00-verificar-equipo.ps1" @("-KitRaiz", $temporal)
        Exigir ($malo.codigo -eq 1) "El paso 00 debió fallar con un kit vacío"
    }

    Probar-Caso "Paso 01: con Git presente se omite y no instala" {
        $r = Ejecutar-Paso "01-git.ps1"
        Exigir ($r.codigo -eq 0 -and $r.texto -match "OMITIDO") "Debía omitir: $($r.texto)"
    }

    Probar-Caso "Paso 01b: ninguno omite, servicio desconocido falla, github se simula" {
        Exigir ((Ejecutar-Paso "01b-servicio-remoto.ps1").codigo -eq 0) "El valor por omisión (ninguno) debe omitir"
        Exigir ((Ejecutar-Paso "01b-servicio-remoto.ps1" @("-Servicio", "bitbucket")).codigo -eq 1) "Un servicio desconocido debe fallar"
        $github = Ejecutar-Paso "01b-servicio-remoto.ps1" @("-Servicio", "github", "-Simular")
        Exigir ($github.codigo -eq 0 -and $github.texto -match "auth login") "GitHub en simulación debe terminar bien y explicar el inicio de sesión: $($github.texto)"
        $gitlab = Ejecutar-Paso "01b-servicio-remoto.ps1" @("-Servicio", "gitlab", "-Simular")
        Exigir ($gitlab.codigo -eq 0) "GitLab en simulación debe terminar bien"
    }

    $destino = Join-Path $temporal "comandos"
    Probar-Caso "Paso 04: simula sin escribir, instala en carpeta temporal y rechaza lo inválido" {
        Exigir ((Ejecutar-Paso "04-instalar-comandos.ps1").codigo -eq 0) "Sin aplicaciones debe omitir"
        Exigir ((Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "emacs")).codigo -eq 1) "Una aplicación desconocida debe fallar"
        $simulado = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino, "-Simular")
        Exigir ($simulado.codigo -eq 0 -and -not (Test-Path -LiteralPath $destino)) "La simulación escribió o falló: $($simulado.texto)"
        $real = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)
        Exigir ($real.codigo -eq 0) "La instalación falló: $($real.texto)"
        Exigir (@(Get-ChildItem -LiteralPath $destino -Directory).Count -ge 9) "No instaló los nueve comandos"
        Exigir ((Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-KitRaiz", $temporal)).codigo -eq 1) "Un kit vacío debe fallar"
    }

    Probar-Caso "Paso 05: acepta lo instalado y detecta cada tipo de daño" {
        $ok = Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)
        Exigir ($ok.codigo -eq 0) "Debía aprobar lo recién instalado: $($ok.texto)"

        $archivo = Join-Path $destino "kit-retomar\SKILL.md"
        $original = Get-Content -LiteralPath $archivo -Raw -Encoding UTF8
        $sinCodificar = New-Object System.Text.UTF8Encoding($false)
        try {
            [IO.File]::WriteAllText($archivo, ($original -replace "kit-universal:version [^ >]+ -->", "kit-universal:version 0.0.1 -->"), $sinCodificar)
            Exigir ((Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)).codigo -eq 1) "No detectó una versión atrasada"

            [IO.File]::WriteAllText($archivo, ($original -replace "<!-- kit-universal:version [^ >]+ -->\r?\n", ""), $sinCodificar)
            Exigir ((Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)).codigo -eq 1) "No detectó la falta de versión escrita"

            $rutaKit = $kit.Replace("\", "/")
            [IO.File]::WriteAllText($archivo, ($original + "`n`n" + '`' + $rutaKit + "/archivo-que-no-existe.md" + '`' + "`n"), $sinCodificar)
            $rota = Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)
            Exigir ($rota.codigo -eq 1 -and $rota.texto -match "archivo-que-no-existe") "No detectó una ruta citada que no existe: $($rota.texto)"

            [IO.File]::WriteAllText($archivo, "sin marca", $sinCodificar)
            Exigir ((Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)).codigo -eq 1) "No detectó un comando sin la marca del kit"
        } finally { [IO.File]::WriteAllText($archivo, $original, $sinCodificar) }

        Remove-Item -LiteralPath (Join-Path $destino "kit-cierre") -Recurse -Force
        $falta = Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)
        Exigir ($falta.codigo -eq 1 -and $falta.texto -match "kit-cierre") "No detectó un comando que falta: $($falta.texto)"
    }

    Probar-Caso "Los pasos corren dentro del motor del núcleo, con su contrato de eventos" {
        $nucleo = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows"
        $plan = Join-Path $temporal "plan.json"
        $eventos = Join-Path $temporal "eventos.jsonl"
        # El motor llama a powershell.exe por nombre: se asegura que su carpeta esté en el PATH de la prueba.
        $env:Path = (Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0") + ";" + $env:Path
        $pasoGit = Join-Path $instalador "pasos\01-git.ps1"
        $pasoRemoto = Join-Path $instalador "pasos\01b-servicio-remoto.ps1"
        ConvertTo-Json -InputObject @(
            @{ id = "01"; nombre = "Git"; script = $pasoGit; parametros = @{}; dependencias = @() },
            @{ id = "01b"; nombre = "Servicio remoto"; script = $pasoRemoto; parametros = @{ Servicio = "bitbucket" }; dependencias = @("01") },
            @{ id = "99"; nombre = "Dependiente"; script = $pasoGit; parametros = @{}; dependencias = @("01b") }
        ) -Depth 6 | Set-Content -LiteralPath $plan -Encoding UTF8
        & (Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe") -NoProfile -ExecutionPolicy Bypass -File (Join-Path $nucleo "motor-instalacion.ps1") -PlanJson $plan -RutaEventos $eventos -CarpetaLogs (Join-Path $temporal "logs-motor") 2>&1 | Out-Null
        Exigir ($LASTEXITCODE -eq 1) "El plan con un fallo debía terminar parcial (código 1), terminó $LASTEXITCODE"
        $lista = @(Get-Content -LiteralPath $eventos | ForEach-Object { $_ | ConvertFrom-Json })
        Exigir (@($lista | Where-Object { $_.tipo -eq "paso_completado" -and $_.id -eq "01" }).Count -eq 1) "El paso 01 no quedó completado"
        Exigir (@($lista | Where-Object { $_.tipo -eq "paso_fallido" -and $_.id -eq "01b" }).Count -eq 1) "El paso 01b no quedó fallido"
        Exigir (@($lista | Where-Object { $_.tipo -eq "paso_bloqueado" -and $_.id -eq "99" }).Count -eq 1) "El dependiente no quedó bloqueado"
    }
} finally {
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Pasos del instalador ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-pasos-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Pasos del instalador: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitInstaladorPruebas-", [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $temporal -Recurse -Force }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
