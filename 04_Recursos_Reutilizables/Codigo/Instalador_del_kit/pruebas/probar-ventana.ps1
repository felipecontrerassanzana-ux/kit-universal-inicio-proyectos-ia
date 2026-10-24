<#
.SINOPSIS
  Pruebas de la ventana y de su lógica: carga de la ventana, planes, lectura de eventos, resumen,
  y dos planes reales ejecutados por el motor del núcleo con los argumentos que usa la ventana.
  No instala nada: la instalación corre sin confirmación y con los comandos en una carpeta temporal.
  Correr en Windows PowerShell 5.1 y en PowerShell 7. No prueba los clics: eso queda para la prueba real.
#>
[CmdletBinding()]
param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
$instalador = Split-Path -Parent $PSScriptRoot
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path $instalador "logs" }
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
. (Join-Path $instalador "modulos\comun.ps1")
. (Join-Path $instalador "modulos\plan.ps1")
. (Join-Path $instalador "modulos\eventos.ps1")

$interprete = Join-Path $PSHOME $(if ($PSVersionTable.PSEdition -eq "Core") { "pwsh.exe" } else { "powershell.exe" })
$powershell51 = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
$env:Path = (Split-Path -Parent $powershell51) + ";" + $env:Path
$kit = Obtener-RaizKit
$pasos = Join-Path $instalador "pasos"
$motor = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows\motor-instalacion.ps1"
$resultados = [System.Collections.Generic.List[object]]::new()
# Con un espacio en el nombre, como la carpeta del kit: así se prueba que los argumentos llevan comillas.
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitVentanaPruebas " + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal -Force | Out-Null

function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { & $Prueba; $ok = $true; $detalle = "Correcto" } catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}
function Ejecutar-PlanComoLaVentana {
    # Mismo camino que la ventana: plan guardado, argumentos con comillas y Start-Process.
    param([object[]]$Plan, [string]$Carpeta)
    $rutaPlan = Join-Path $Carpeta "plan.json"
    $rutaEventos = Join-Path $Carpeta "eventos.jsonl"
    Guardar-Plan -Plan $Plan -Ruta $rutaPlan
    $argumentos = Obtener-ArgumentosMotor -Motor $motor -RutaPlan $rutaPlan -RutaEventos $rutaEventos -CarpetaLogs (Join-Path $Carpeta "logs") -RutaDetencion (Join-Path $Carpeta "detener.solicitud")
    $proceso = Start-Process -FilePath $powershell51 -ArgumentList $argumentos -WindowStyle Hidden -PassThru -Wait
    $resumen = Nuevo-Resumen -Plan $Plan
    $lectura = Leer-EventosNuevos -Ruta $rutaEventos
    foreach ($evento in $lectura.Eventos) { Aplicar-Evento -Resumen $resumen -Evento $evento }
    return [PSCustomObject]@{ codigo = $proceso.ExitCode; resumen = $resumen }
}

try {
    Probar-Caso "La ventana carga y tiene todos sus controles" {
        $salida = & $interprete -NoProfile -ExecutionPolicy Bypass -File (Join-Path $instalador "instalador.ps1") -SoloCargar -CarpetaDatos (Join-Path $temporal "datos") 2>&1
        Exigir ($LASTEXITCODE -eq 0) "instalador.ps1 -SoloCargar falló: $($salida -join ' ')"
        Exigir (($salida -join " ") -match "Ventana cargada: 53 controles y 9 gu") "No informó los 53 controles y las nueve guías: $($salida -join ' ')"
    }

    Probar-Caso "Lanzador: formato, verificación con el kit completo y mensaje claro con el kit incompleto" {
        $lanzador = Join-Path $kit "Instalador del kit.cmd"
        Exigir (Test-Path -LiteralPath $lanzador -PathType Leaf) "Falta Instalador del kit.cmd en la raíz del kit"
        $bytes = [IO.File]::ReadAllBytes($lanzador)
        Exigir (@($bytes | Where-Object { $_ -gt 127 }).Count -eq 0) "El lanzador debe ser ASCII: cmd lee las tildes según la página de códigos"
        $texto = [Text.Encoding]::ASCII.GetString($bytes)
        Exigir (($texto -replace "`r`n", "") -notmatch "`n") "El lanzador debe terminar sus líneas en CRLF"
        $ok = @(& $lanzador /verificar 2>&1)
        Exigir ($LASTEXITCODE -eq 0 -and ($ok -join " ") -match "Todo en su lugar") "Con el kit completo debía verificar bien: $($ok -join ' ')"
        $copia = Join-Path $temporal "lanzador solo"
        New-Item -ItemType Directory -Path $copia -Force | Out-Null
        Copy-Item -LiteralPath $lanzador -Destination $copia
        $roto = @(& (Join-Path $copia "Instalador del kit.cmd") /verificar 2>&1)
        Exigir ($LASTEXITCODE -eq 1 -and ($roto -join " ") -match "no esta completo") "Con el kit incompleto debía fallar y decirlo: $($roto -join ' ')"
    }

    Probar-Caso "Plan: no escribe parámetros vacíos ni falsos" {
        $paso = Nuevo-PasoPlan -Id "x" -Nombre "X" -Script "x.ps1" -Parametros @{ Vacio = ""; Nulo = $null; Falso = $false; Cierto = $true; Texto = "a b" }
        $nombres = @($paso.parametros.PSObject.Properties | ForEach-Object { $_.Name } | Sort-Object)
        Exigir (($nombres -join ",") -eq "Cierto,Texto") "Quedaron estos parámetros: $($nombres -join ',')"
    }

    Probar-Caso "Plan: dependencias, confirmación y aplicaciones" {
        $sinApps = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos)
        Exigir ((($sinApps | ForEach-Object { $_.id }) -join ",") -eq "00,01,01b,02") "Sin aplicaciones no deben ir los pasos 04 y 05"
        Exigir (@($sinApps | Where-Object { $_.parametros.PSObject.Properties["Confirmado"] }).Count -eq 0) "Sin confirmación ningún paso debe llevar -Confirmado"
        $con = @(Nuevo-PlanInstalacion -CarpetaPasos $pasos -Aplicaciones @("claude-code", "codex") -Servicio "github" -Confirmado $true)
        $porId = @{}; foreach ($p in $con) { $porId[$p.id] = $p }
        Exigir ($porId["04"].parametros.Aplicaciones -eq "claude-code,codex") "Las aplicaciones no llegaron al paso 04"
        Exigir (($porId["04"].dependencias -join ",") -eq "02" -and ($porId["05"].dependencias -join ",") -eq "04") "Dependencias de 04 y 05 incorrectas"
        Exigir ($porId["01"].parametros.Confirmado -and $porId["01b"].parametros.Confirmado -and $porId["02"].parametros.Confirmado) "La confirmación no llegó a los pasos que instalan"
        Exigir ($porId["01b"].parametros.Servicio -eq "github") "El servicio no llegó al paso 01b"
        Exigir ($null -eq $porId["00"].parametros.PSObject.Properties["Confirmado"]) "El diagnóstico no debe recibir confirmación"
        $fallo = $false; try { Nuevo-PlanInstalacion -CarpetaPasos $pasos -Servicio "bitbucket" | Out-Null } catch { $fallo = $true }
        Exigir $fallo "Un servicio desconocido debía rechazarse"
    }

    Probar-Caso "Pendientes: lo que falta según el diagnóstico y el servicio" {
        $completo = [PSCustomObject]@{ git = "C:\git.exe"; python = [PSCustomObject]@{ ruta = "C:\p.exe"; version = "3.12.1" }; pymanager = ""; gh = ""; glab = "" }
        Exigir (@(Obtener-Pendientes -Equipo $completo).Count -eq 0) "Con todo instalado no debe haber pendientes"
        Exigir (@(Obtener-Pendientes -Equipo $completo -Servicio "github").Count -eq 1) "Falta GitHub CLI"
        $vacio = [PSCustomObject]@{ git = ""; python = $null; pymanager = ""; gh = ""; glab = "" }
        $texto = @(Obtener-Pendientes -Equipo $vacio -Servicio "gitlab") -join " "
        Exigir ($texto -match "Git.Git" -and $texto -match "PythonInstallManager" -and $texto -match "GLab.GLab") "No listó Git, el gestor y GitLab CLI: $texto"
        $sinQuote = [PSCustomObject]@{ git = "C:\git.exe"; python = [PSCustomObject]@{ ruta = "C:\p.exe"; version = "3.12.1" }; pymanager = ""; gh = ""; glab = ""; configuracionGit = [PSCustomObject]@{ disponible = $true; nombre = $true; correo = $true; quotepath = "" } }
        $conQuote = [PSCustomObject]@{ git = "C:\git.exe"; python = [PSCustomObject]@{ ruta = "C:\p.exe"; version = "3.12.1" }; pymanager = ""; gh = ""; glab = ""; configuracionGit = [PSCustomObject]@{ disponible = $true; nombre = $true; correo = $true; quotepath = "false" } }
        Exigir ((@(Obtener-Pendientes -Equipo $sinQuote) -join " ") -match "core.quotepath") "Sin core.quotepath en false debe haber algo pendiente, para que aparezca la casilla de aceptación"
        Exigir (@(Obtener-Pendientes -Equipo $conQuote).Count -eq 0) "Con core.quotepath en false no debe haber nada pendiente"
        $conGestor = [PSCustomObject]@{ git = "C:\git.exe"; python = $null; pymanager = "C:\pymanager.exe"; gh = ""; glab = "" }
        Exigir ((@(Obtener-Pendientes -Equipo $conGestor) -join " ") -notmatch "winget") "Con el gestor presente, Python no necesita winget"
    }

    Probar-Caso "Eventos: lectura por partes, con BOM y línea sin terminar" {
        $ruta = Join-Path $temporal "eventos-parciales.jsonl"
        $utf8 = New-Object System.Text.UTF8Encoding($true)
        [IO.File]::WriteAllText($ruta, '{"tipo":"a","id":"1"}' + "`n" + '{"tipo":"b","id":"2"}' + "`n" + '{"tipo":"c","id', $utf8)
        $primera = Leer-EventosNuevos -Ruta $ruta
        Exigir ($primera.Eventos.Count -eq 2 -and $primera.Eventos[0].tipo -eq "a") "Debía leer dos eventos completos, a pesar del BOM"
        [IO.File]::AppendAllText($ruta, '":"3"}' + "`n", (New-Object System.Text.UTF8Encoding($false)))
        $segunda = Leer-EventosNuevos -Ruta $ruta -Posicion $primera.Posicion
        Exigir ($segunda.Eventos.Count -eq 1 -and $segunda.Eventos[0].id -eq "3") "La línea completada después no se leyó bien"
        $tercera = Leer-EventosNuevos -Ruta $ruta -Posicion $segunda.Posicion
        Exigir ($tercera.Eventos.Count -eq 0) "Sin datos nuevos no debe haber eventos"
        Exigir ((Leer-EventosNuevos -Ruta (Join-Path $temporal "no-existe.jsonl")).Eventos.Count -eq 0) "Un archivo inexistente debe dar cero eventos"
    }

    Probar-Caso "Resumen: omitido, fallido, bloqueado, duración y resultado" {
        $plan = @(
            [PSCustomObject]@{ id = "01"; nombre = "Git" }, [PSCustomObject]@{ id = "02"; nombre = "Python" },
            [PSCustomObject]@{ id = "04"; nombre = "Comandos" }, [PSCustomObject]@{ id = "05"; nombre = "Verificación" })
        $resumen = Nuevo-Resumen -Plan $plan
        $base = [DateTimeOffset]::Now
        $eventos = @(
            @{ tipo = "paso_iniciado"; id = "01"; mensaje = "Git"; fecha = $base.ToString("o") },
            @{ tipo = "salida"; id = "01"; mensaje = "OMITIDO: Git ya está instalado"; fecha = $base.ToString("o") },
            @{ tipo = "paso_completado"; id = "01"; mensaje = ""; fecha = $base.AddSeconds(2).ToString("o") },
            @{ tipo = "paso_iniciado"; id = "02"; mensaje = "Python"; fecha = $base.ToString("o") },
            @{ tipo = "paso_fallido"; id = "02"; mensaje = "El paso terminó con código 1"; fecha = $base.AddSeconds(90).ToString("o") },
            @{ tipo = "paso_bloqueado"; id = "04"; mensaje = "Bloqueado por pasos no correctos: 02"; fecha = $base.ToString("o") },
            @{ tipo = "motor_finalizado"; id = ""; mensaje = "Plan terminado con 1 fallo(s)"; fecha = $base.ToString("o"); datos = @{ resultado = "parcial" } }
        ) | ForEach-Object { [PSCustomObject]$_ }
        foreach ($evento in $eventos) { Aplicar-Evento -Resumen $resumen -Evento $evento }
        # El separador decimal depende de la configuración regional del equipo.
        Exigir ($resumen.pasos["01"].estado -eq "omitido" -and $resumen.pasos["01"].duracion -match "^2[.,]0 s$") "El paso 01 debía quedar omitido en 2 s: $($resumen.pasos['01'].estado) $($resumen.pasos['01'].duracion)"
        Exigir ($resumen.pasos["02"].estado -eq "fallido" -and $resumen.pasos["02"].duracion -eq "1 min 30 s") "El paso 02 debía quedar fallido en 1 min 30 s"
        Exigir ($resumen.pasos["04"].estado -eq "bloqueado" -and $resumen.pasos["05"].estado -eq "pendiente") "04 bloqueado y 05 pendiente"
        Exigir ($resumen.terminado -and $resumen.resultado -eq "parcial") "El resultado final no se registró"
        $texto = (Formatear-Resumen $resumen) -join "`n"
        Exigir ($texto -match "Hechos: 0\. Omitidos: 1\. Fallidos: 1\. Sin ejecutar: 2\.") "El conteo del resumen no cuadra: $texto"
    }

    Probar-Caso "Diagnóstico real con el motor: deja equipo.json y aplicaciones.json" {
        $carpeta = Join-Path $temporal "diagnostico"
        $plan = Nuevo-PlanDiagnostico -CarpetaPasos $pasos -CarpetaResultados (Join-Path $carpeta "resultados") -KitRaiz $kit
        $r = Ejecutar-PlanComoLaVentana -Plan $plan -Carpeta $carpeta
        Exigir ($r.codigo -eq 0 -and $r.resumen.resultado -eq "completo") "El diagnóstico no terminó completo: código $($r.codigo), $($r.resumen.resultado)"
        $equipo = Get-Content -LiteralPath (Join-Path $carpeta "resultados\equipo.json") -Raw -Encoding UTF8 | ConvertFrom-Json
        $apps = Get-Content -LiteralPath (Join-Path $carpeta "resultados\aplicaciones.json") -Raw -Encoding UTF8 | ConvertFrom-Json
        Exigir ($equipo.fallos -eq 0 -and $equipo.kit.valido -and $equipo.git -and $equipo.python.version) "equipo.json no describe un equipo sano"
        Exigir (@($apps.aplicaciones).Count -eq 3) "aplicaciones.json no trae las tres aplicaciones"
        Exigir (@(Obtener-Pendientes -Equipo $equipo | Where-Object { $_ -notmatch "core.quotepath" }).Count -eq 0) "En este equipo no debía faltar nada, salvo fijar core.quotepath en Git"
    }

    Probar-Caso "Instalación real con el motor, sin confirmación y en carpeta temporal" {
        $carpeta = Join-Path $temporal "instalacion"
        $destino = Join-Path $temporal "comandos instalados"
        $plan = Nuevo-PlanInstalacion -CarpetaPasos $pasos -Aplicaciones @("claude-code") -KitRaiz $kit -Destino $destino -CarpetaDatos (Join-Path $temporal "datos")
        $r = Ejecutar-PlanComoLaVentana -Plan $plan -Carpeta $carpeta
        $estados = ($r.resumen.pasos.Values | ForEach-Object { "$($_.id)=$($_.estado)" }) -join " "
        Exigir ($r.codigo -eq 0 -and $r.resumen.resultado -eq "completo") "La instalación no terminó completa: $estados"
        Exigir ($estados -eq "00=correcto 01=omitido 01b=omitido 02=omitido 04=correcto 05=correcto") "Estados inesperados: $estados"
        Exigir (@(Get-ChildItem -LiteralPath $destino -Directory).Count -ge 9) "Los comandos no quedaron en la carpeta temporal"
    }
} finally {
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Ventana del instalador ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-ventana-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Ventana del instalador: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitVentanaPruebas ", [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $temporal -Recurse -Force }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
