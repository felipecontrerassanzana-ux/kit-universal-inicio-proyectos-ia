<#
.SINOPSIS
  Pruebas de la etapa 4b: catálogo de aplicaciones con su método oficial, instalación de aplicaciones (sin
  instalar nada: con la detección simulada o con aplicaciones ya presentes), accesos de los proyectos en una
  carpeta temporal, y planes y pendientes que los incluyen. Correr en Windows PowerShell 5.1 y en PowerShell 7.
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
$resultados = [System.Collections.Generic.List[object]]::new()
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitAplicacionesPruebas " + [guid]::NewGuid().ToString("N"))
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
function Llamar-Instalar {
    # Instalar-Aplicacion escribe con Write-Host; se junta el texto con el código que devuelve.
    param([string]$Id, [switch]$Confirmado, [switch]$Simular, [string]$CarpetaDatos = "")
    $todo = @(Instalar-Aplicacion -Id $Id -Confirmado:$Confirmado -Simular:$Simular -CarpetaDatos $CarpetaDatos 6>&1)
    return [PSCustomObject]@{ codigo = $todo[-1]; texto = (($todo | Select-Object -SkipLast 1) -join "`n") }
}

try {
    Probar-Caso "Catálogo: Claude Code, ChatGPT con Codex y VS Code tienen instalación automática, con su identificador documentado" {
        $catalogo = @(Obtener-CatalogoAplicaciones)
        Exigir ((($catalogo | ForEach-Object { $_.id }) -join ",") -eq "claude-code,codex,opencode,vscode") "El catálogo no tiene las cuatro entradas esperadas"
        $claude = Obtener-EntradaCatalogo -Id "claude-code"; $codex = Obtener-EntradaCatalogo -Id "codex"
        Exigir ($claude.winget -eq "Anthropic.ClaudeCode" -and $claude.fuente -eq "winget") "Claude Code debe ir por winget con Anthropic.ClaudeCode"
        Exigir ($codex.winget -eq "9PLM9XGG6VKS" -and $codex.fuente -eq "msstore") "ChatGPT con Codex debe ir por la tienda con 9PLM9XGG6VKS"
        $vscode = Obtener-EntradaCatalogo -Id "vscode"
        Exigir ($vscode.winget -eq "Microsoft.VisualStudioCode" -and $vscode.fuente -eq "winget" -and $vscode.tipo -eq "editor") "VS Code debe ir por winget con Microsoft.VisualStudioCode"
        $opencode = Obtener-EntradaCatalogo -Id "opencode"
        Exigir (-not $opencode.winget -and $opencode.manual -and $opencode.documentacion -match "^https://") "opencode no debe instalarse solo y debe decir cómo hacerlo a mano"
        Exigir ($null -eq (Obtener-EntradaCatalogo -Id "inventada")) "Un id desconocido no debe estar en el catálogo"
    }

    Probar-Caso "Instalar-Aplicacion: omite lo presente, manda a mano lo que no tiene método, simula y nunca instala sin confirmación" {
        $original = ${function:Probar-AplicacionPresente}
        $datos = Join-Path $temporal "datos-instalar"
        try {
            ${function:script:Probar-AplicacionPresente} = { param($Id) $Id -eq "claude-code" }
            $presente = Llamar-Instalar -Id "claude-code"
            Exigir ($presente.codigo -eq 0 -and $presente.texto -match "OMITIDO") "Con la aplicación presente debía omitir"
            $mano = Llamar-Instalar -Id "opencode" -Confirmado
            Exigir ($mano.codigo -eq 1 -and $mano.texto -match "A MANO" -and $mano.texto -match "opencode-ai") "OpenCode debía ir a mano con su método oficial: $($mano.texto)"
            $simCodex = Llamar-Instalar -Id "codex" -Simular
            Exigir ($simCodex.codigo -eq 0 -and $simCodex.texto -match "9PLM9XGG6VKS -s msstore") "La simulación de Codex debía mostrar la tienda: $($simCodex.texto)"
            ${function:script:Probar-AplicacionPresente} = { param($Id) [void]$Id; $false }
            $simVscode = Llamar-Instalar -Id "vscode" -Simular
            Exigir ($simVscode.codigo -eq 0 -and $simVscode.texto -match "winget install -e --id Microsoft.VisualStudioCode" -and $simVscode.texto -notmatch "msstore") "La simulación de VS Code debía mostrar winget: $($simVscode.texto)"
            $simClaude = Llamar-Instalar -Id "claude-code" -Simular
            Exigir ($simClaude.codigo -eq 0 -and $simClaude.texto -match "Anthropic.ClaudeCode" -and $simClaude.texto -notmatch "msstore") "La simulación de Claude Code debía mostrar winget sin la tienda"
            $sin = Llamar-Instalar -Id "codex" -CarpetaDatos $datos
            Exigir ($sin.codigo -eq 1 -and $sin.texto -match "CONFIRMACI") "Sin confirmación debía fallar sin instalar"
            Exigir (@(Leer-RegistroInstalacion $datos).Count -eq 0) "Nada instalado: el registro debe seguir vacío"
            Exigir ((Llamar-Instalar -Id "inventada").codigo -eq 1) "Un id desconocido debe fallar"
        } finally { ${function:script:Probar-AplicacionPresente} = $original }
    }

    Probar-Caso "Detección: Claude Code y Codex por todas sus vías, y VS Code como editor" {
        $comando = ${function:Buscar-Comando}; $paquete = ${function:Buscar-PaqueteAppx}; $editor = ${function:Buscar-Editor}
        $nativo = Test-Path -LiteralPath (Join-Path $env:USERPROFILE ".local\bin\claude.exe")
        try {
            ${function:script:Buscar-Comando} = { param($Nombre) [void]$Nombre; $null }
            ${function:script:Buscar-Editor} = { $null }
            ${function:script:Buscar-PaqueteAppx} = { param($Nombre) if ($Nombre -in @("Claude", "OpenAI.ChatGPT-Desktop")) { "C:\Program Files\WindowsApps\$Nombre" } else { $null } }
            $d = Detectar-Aplicaciones
            $porId = @{}; foreach ($a in @($d.aplicaciones) + @($d.informativas)) { $porId[$a.id] = $a }
            Exigir ($porId["claude-code"].detectada -and $porId["claude-code"].evidencia -match "escritorio de Claude") "La aplicación de escritorio de Claude debía contar como Claude Code"
            Exigir ($porId["codex"].detectada -and $porId["codex"].evidencia -match "ChatGPT para escritorio") "ChatGPT para escritorio debía contar como Codex"
            Exigir (-not $porId["vscode"].detectada) "Sin Code.exe, VS Code no debía detectarse"
            ${function:script:Buscar-PaqueteAppx} = { param($Nombre) [void]$Nombre; $null }
            $d2 = Detectar-Aplicaciones
            $codex2 = $d2.aplicaciones | Where-Object id -eq "codex"
            $claude2 = $d2.aplicaciones | Where-Object id -eq "claude-code"
            Exigir (-not $codex2.detectada) "Sin ninguna vía, Codex no debía detectarse"
            Exigir ($claude2.detectada -eq $nativo) "Sin aplicación de escritorio, Claude Code depende solo de su ruta nativa"
        } finally {
            ${function:script:Buscar-Comando} = $comando; ${function:script:Buscar-PaqueteAppx} = $paquete; ${function:script:Buscar-Editor} = $editor
        }
    }

    Probar-Caso "OpenCode de escritorio: por su entrada de desinstalación de Windows, solo si el ejecutable existe" {
        $raiz = "HKCU:\Software\KitUniversalPruebas-" + [guid]::NewGuid().ToString("N")
        $carpeta = Join-Path $temporal "OpenCode Escritorio"
        New-Item -ItemType Directory -Path $carpeta -Force | Out-Null
        Set-Content -LiteralPath (Join-Path $carpeta "OpenCode.exe") -Value "falso" -Encoding ASCII
        try {
            New-Item -Path "$raiz\Otra" -Force | Out-Null
            New-ItemProperty -Path "$raiz\Otra" -Name "DisplayName" -Value "Opencoder Pro" -Force | Out-Null
            New-ItemProperty -Path "$raiz\Otra" -Name "DisplayIcon" -Value ((Join-Path $carpeta "OpenCode.exe") + ",0") -Force | Out-Null
            Exigir ($null -eq (Buscar-ProgramaInstalado -Nombre "OpenCode" -Ejecutable "OpenCode.exe" -RaicesRegistro @($raiz))) "Un programa de nombre parecido no debe contar"
            New-Item -Path "$raiz\Buena" -Force | Out-Null
            New-ItemProperty -Path "$raiz\Buena" -Name "DisplayName" -Value "OpenCode 2.1.3" -Force | Out-Null
            New-ItemProperty -Path "$raiz\Buena" -Name "DisplayVersion" -Value "2.1.3" -Force | Out-Null
            New-ItemProperty -Path "$raiz\Buena" -Name "DisplayIcon" -Value ('"' + (Join-Path $carpeta "OpenCode.exe") + '",0') -Force | Out-Null
            $hallado = Buscar-ProgramaInstalado -Nombre "OpenCode" -Ejecutable "OpenCode.exe" -RaicesRegistro @($raiz)
            Exigir ($null -ne $hallado -and $hallado.version -eq "2.1.3" -and $hallado.ruta -eq (Join-Path $carpeta "OpenCode.exe")) "Debía hallarlo por el ícono de su entrada"
            Remove-ItemProperty -Path "$raiz\Buena" -Name "DisplayIcon"
            New-ItemProperty -Path "$raiz\Buena" -Name "InstallLocation" -Value $carpeta -Force | Out-Null
            Exigir ($null -ne (Buscar-ProgramaInstalado -Nombre "OpenCode" -Ejecutable "OpenCode.exe" -RaicesRegistro @($raiz))) "Debía hallarlo por su carpeta de instalación"
            Remove-Item -LiteralPath (Join-Path $carpeta "OpenCode.exe")
            Exigir ($null -eq (Buscar-ProgramaInstalado -Nombre "OpenCode" -Ejecutable "OpenCode.exe" -RaicesRegistro @($raiz))) "Una entrada cuyo ejecutable ya no existe no debe contar"
        } finally { if (Test-Path -LiteralPath $raiz) { Remove-Item -LiteralPath $raiz -Recurse -Force } }

        $comando = ${function:Buscar-Comando}; $programa = ${function:Buscar-ProgramaInstalado}
        try {
            ${function:script:Buscar-Comando} = { param($Nombre) [void]$Nombre; $null }
            ${function:script:Buscar-ProgramaInstalado} = { param($Nombre, $Ejecutable) [void]$Ejecutable; if ($Nombre -eq "OpenCode") { [PSCustomObject]@{ ruta = "C:\falso\OpenCode.exe"; version = "2.1.3" } } }
            $o = (Detectar-Aplicaciones).aplicaciones | Where-Object id -eq "opencode"
            Exigir ($o.detectada -and $o.evidencia -match "aplicación de escritorio 2.1.3") "Sin el comando, la aplicación de escritorio debía bastar: $($o.evidencia)"
        } finally { ${function:script:Buscar-Comando} = $comando; ${function:script:Buscar-ProgramaInstalado} = $programa }
    }

    Probar-Caso "Paso 03b: con las aplicaciones de este equipo omite, OpenCode va a mano y sin lista no hace nada" {
        $vacio = Ejecutar-Paso "03b-instalar-aplicaciones.ps1"
        Exigir ($vacio.codigo -eq 0 -and $vacio.texto -match "OMITIDO") "Sin aplicaciones debía omitir"
        $presentes = @()
        $d = Detectar-Aplicaciones
        foreach ($id in @("claude-code", "codex")) { if (($d.aplicaciones | Where-Object id -eq $id).detectada) { $presentes += $id } }
        if ($presentes.Count -gt 0) {
            $r = Ejecutar-Paso "03b-instalar-aplicaciones.ps1" @("-Aplicaciones", ($presentes -join ","), "-CarpetaDatos", (Join-Path $temporal "datos-03b"))
            Exigir ($r.codigo -eq 0 -and $r.texto -match "OMITIDO") "Las aplicaciones presentes debían omitirse: $($r.texto)"
        }
        if (-not ($d.aplicaciones | Where-Object id -eq "opencode").detectada) {
            $o = Ejecutar-Paso "03b-instalar-aplicaciones.ps1" @("-Aplicaciones", "opencode", "-Confirmado")
            Exigir ($o.codigo -eq 1 -and $o.texto -match "A MANO") "OpenCode debía ir a mano: $($o.texto)"
        }
    }

    Probar-Caso "Paso 06: accesos en carpeta temporal, archivos de ayuda que funcionan y que no se pisan" {
        # Los accesos solo guardan la ruta de Code.exe. En un equipo sin VS Code (el flujo de GitHub) se finge uno en una
        # carpeta temporal, por donde lo buscan Buscar-Editor y accesos_directos.ps1, y LOCALAPPDATA se restaura al final.
        $localOriginal = $env:LOCALAPPDATA
        if (-not (Buscar-Editor)) {
            $env:LOCALAPPDATA = Join-Path $temporal "local-sin-vscode"
            $codeFalso = Join-Path $env:LOCALAPPDATA "Programs\Microsoft VS Code\Code.exe"
            New-Item -ItemType Directory -Path (Split-Path $codeFalso) -Force | Out-Null
            Set-Content -LiteralPath $codeFalso -Value "falso" -Encoding ASCII
            Exigir ((Buscar-Editor) -eq $codeFalso) "El Code.exe fingido debía encontrarse"
        }
        try {
        $raiz = Join-Path $temporal "proyectos de prueba"
        foreach ($p in @("Proyecto Uno", "Proyecto Dos", "Archivados")) { New-Item -ItemType Directory -Path (Join-Path $raiz $p) -Force | Out-Null }
        $destino = Join-Path $temporal "escritorio\Proyectos IA"
        $datos = Join-Path $temporal "datos-06"
        $base = @("-Raices", $raiz, "-Excluir", "Archivados", "-Destino", $destino, "-CarpetaDatos", $datos)
        Exigir ((Ejecutar-Paso "06-accesos-escritorio.ps1").codigo -eq 0) "Sin carpetas de proyectos debía omitir"
        $sin = Ejecutar-Paso "06-accesos-escritorio.ps1" $base
        Exigir ($sin.codigo -eq 1 -and $sin.texto -match "CONFIRMACI" -and -not (Test-Path -LiteralPath $destino)) "Sin confirmación no debía escribir: $($sin.texto)"
        $sim = Ejecutar-Paso "06-accesos-escritorio.ps1" ($base + "-Simular")
        Exigir ($sim.codigo -eq 0 -and -not (Test-Path -LiteralPath $destino)) "La simulación no debía escribir: $($sim.texto)"
        $con = Ejecutar-Paso "06-accesos-escritorio.ps1" ($base + "-Confirmado")
        Exigir ($con.codigo -eq 0) "El paso 06 falló: $($con.texto)"
        $accesos = @(Get-ChildItem -LiteralPath $destino -Filter "*.lnk" | ForEach-Object { $_.BaseName } | Sort-Object)
        Exigir (($accesos -join ",") -eq "Proyecto Dos,Proyecto Uno") "Debían quedar dos accesos, sin el excluido: $($accesos -join ',')"
        $actualizar = Join-Path $destino "Actualizar accesos.cmd"
        Exigir ((Test-Path -LiteralPath $actualizar) -and (Test-Path -LiteralPath (Join-Path $destino "Horas por proyecto.cmd"))) "Faltan los archivos de ayuda"
        Exigir ((Get-Content -LiteralPath $actualizar -Raw) -match [regex]::Escape($raiz) -and (Get-Content -LiteralPath $actualizar -Raw) -match "Archivados") "Actualizar accesos.cmd no lleva las carpetas elegidas"
        Exigir (@(Leer-RegistroInstalacion $datos).Count -eq 1) "Debía registrar los accesos"

        # El archivo de ayuda generado debe funcionar solo: con un proyecto nuevo, aparece su acceso.
        New-Item -ItemType Directory -Path (Join-Path $raiz "Proyecto Tres") -Force | Out-Null
        $entradaVacia = Join-Path $temporal "entrada-vacia.txt"
        Set-Content -LiteralPath $entradaVacia -Value "" -Encoding ASCII
        $proceso = Start-Process -FilePath "cmd.exe" -ArgumentList @("/c", ('"{0}"' -f $actualizar)) -RedirectStandardInput $entradaVacia -RedirectStandardOutput (Join-Path $temporal "salida-cmd.txt") -Wait -PassThru -WindowStyle Hidden
        $despues = @(Get-ChildItem -LiteralPath $destino -Filter "*.lnk").Count
        Exigir ($despues -eq 3) "Actualizar accesos.cmd no agregó el proyecto nuevo (accesos: $despues; código $($proceso.ExitCode)): $(Get-Content -LiteralPath (Join-Path $temporal 'salida-cmd.txt') -Raw)"

        Set-Content -LiteralPath $actualizar -Value "@echo off`r`nrem versión propia de la persona" -Encoding ASCII
        $otra = Ejecutar-Paso "06-accesos-escritorio.ps1" ($base + "-Confirmado")
        Exigir ($otra.codigo -eq 0 -and $otra.texto -match "Se conserva" -and (Get-Content -LiteralPath $actualizar -Raw) -match "propia") "Un archivo de ayuda existente no debe pisarse"
        } finally { $env:LOCALAPPDATA = $localOriginal }
    }

    Probar-Caso "Plan y pendientes: aplicaciones por instalar y accesos, con la confirmación solo si se dio" {
        $pasos = Join-Path $instalador "pasos"
        $sin = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Aplicaciones @("claude-code"))
        Exigir (@($sin | Where-Object { $_.id -in @("03b", "06") }).Count -eq 0) "Sin pedirlos, no deben ir los pasos 03b ni 06"
        $con = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Aplicaciones @("codex") -Confirmado $true -InstalarAplicaciones @("codex") -RaicesAccesos "C:\Proyectos" -ExcluirAccesos "Archivados")
        $porId = @{}; foreach ($p in $con) { $porId[$p.id] = $p }
        Exigir ($porId["03b"].parametros.Aplicaciones -eq "codex" -and $porId["03b"].parametros.Confirmado -and ($porId["03b"].dependencias -join ",") -eq "00") "El paso 03b no quedó bien armado"
        Exigir ($porId["06"].parametros.Raices -eq "C:\Proyectos" -and $porId["06"].parametros.Excluir -eq "Archivados" -and $porId["06"].parametros.Confirmado) "El paso 06 no quedó bien armado"
        $conEditor = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -InstalarAplicaciones @("vscode") -Confirmado $true -RaicesAccesos "C:\Proyectos")
        $editorPorId = @{}; foreach ($p in $conEditor) { $editorPorId[$p.id] = $p }
        Exigir ($editorPorId["03b"].parametros.Aplicaciones -eq "vscode" -and ($editorPorId["06"].dependencias -join ",") -eq "03b") "Con VS Code por instalar, los accesos deben esperar al paso 03b"
        Exigir (($porId["06"].dependencias -join ",") -eq "00") "Sin instalar VS Code, los accesos solo dependen del paso 00"
        $sinConfirmar = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -InstalarAplicaciones @("codex") -RaicesAccesos "C:\Proyectos")
        Exigir (@($sinConfirmar | Where-Object { $_.parametros.PSObject.Properties["Confirmado"] }).Count -eq 0) "Sin aceptación ningún paso lleva -Confirmado"

        $equipo = [PSCustomObject]@{ git = "C:\git.exe"; python = [PSCustomObject]@{ ruta = "C:\p.exe"; version = "3.12.1" }; pymanager = ""; gh = ""; glab = ""; fallos = 0 }
        $seleccion = Nueva-Seleccion -InstalarApps @("claude-code", "codex", "opencode") -AccesosPedidos $true -RaicesAccesos "C:\Proyectos"
        $texto = (@(Obtener-Pendientes -Equipo $equipo -Seleccion $seleccion) -join " | ")
        Exigir ($texto -match "Anthropic.ClaudeCode" -and $texto -match "Microsoft Store" -and $texto -match "9PLM9XGG6VKS") "Las aplicaciones por instalar no se describen con su origen: $texto"
        Exigir ($texto -notmatch "OpenCode") "OpenCode no se instala desde aquí: no debe aparecer en lo que se hará"
        Exigir ($texto -match "Accesos de VS Code") "Faltan los accesos en lo que se hará"
        $soloEditor = Nueva-Seleccion -InstalarApps @("vscode")
        $apps = [PSCustomObject]@{ aplicaciones = @([PSCustomObject]@{ id = "claude-code"; nombre = "Claude Code"; detectada = $false }); informativas = @([PSCustomObject]@{ id = "vscode"; nombre = "VS Code"; detectada = $false }) }
        Exigir ((@(Obtener-Pendientes -Equipo $equipo -Seleccion $soloEditor -Apps $apps) -join " | ") -match "Microsoft.VisualStudioCode") "VS Code por instalar debe aparecer en lo que se hará"
        Exigir ((@(Obtener-Bloqueos -Equipo $equipo -Seleccion $soloEditor -Apps $apps) -join " | ") -match "al menos una aplicación de IA") "Instalar solo el editor no debe contar como una aplicación de IA"
        $editorPresente = [PSCustomObject]@{ aplicaciones = $apps.aplicaciones; informativas = @([PSCustomObject]@{ id = "vscode"; nombre = "VS Code"; detectada = $true }) }
        Exigir ((@(Obtener-Pendientes -Equipo $equipo -Seleccion $soloEditor -Apps $editorPresente) -join " | ") -notmatch "Microsoft.VisualStudioCode") "Con VS Code ya instalado no debe aparecer por instalar"
    }
} finally {
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Aplicaciones y accesos ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-aplicaciones-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Aplicaciones y accesos: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitAplicacionesPruebas ", [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $temporal -Recurse -Force }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
