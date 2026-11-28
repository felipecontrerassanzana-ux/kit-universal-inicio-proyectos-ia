<#
.SINOPSIS
  Pruebas de los pasos 00 a 05 y de los módulos común y de detección. No instala nada con winget
  ni con el gestor de Python, escribe los comandos solo en una carpeta temporal y crea en el
  registro una clave de prueba propia, que borra al terminar. Correr en Windows PowerShell 5.1 y
  en PowerShell 7: los pasos se lanzan con el mismo intérprete que corre la prueba.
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
        Exigir ((Obtener-CarpetaComandos -Aplicacion "codex") -like "*\.agents\skills") "Ruta de Codex incorrecta"
        Exigir ((Obtener-CarpetaComandos -Aplicacion "opencode") -like "*\.config\opencode\skills") "Ruta de OpenCode incorrecta"
        Exigir ((Obtener-CarpetaComandos -Aplicacion "codex") -ne (Obtener-CarpetaComandos -Aplicacion "opencode")) "Los perfiles no deben sobrescribirse"
        Exigir ((Separar-Lista "claude-code, codex;opencode").Count -eq 3) "La lista no se separó en tres"
        Exigir ((Separar-Lista "").Count -eq 0) "Una lista vacía debe dar cero elementos"
    }

    Probar-Caso "Módulo: Buscar-Comando distingue lo que existe" {
        Exigir ($null -ne (Buscar-Comando "git")) "No encontró git"
        Exigir ($null -eq (Buscar-Comando "comando-que-no-existe-xyz")) "Inventó un comando inexistente"
    }

    Probar-Caso "Detección: Buscar-Python devuelve un intérprete real que responde" {
        $python = Buscar-Python
        Exigir ($null -ne $python) "No encontró Python 3.9 o posterior"
        Exigir (-not (Probar-EsAcceso $python.Ruta)) "Devolvió un acceso de WindowsApps: $($python.Ruta)"
        Exigir ((& $python.Ruta --version) -match "^Python 3\.(\d+)" -and [int]$Matches[1] -ge 9) "El Python devuelto no responde como 3.9 o posterior"
        Exigir ($null -eq (Buscar-Python -Minima "99.0")) "Con una versión mínima inalcanzable no debe devolver nada"
    }

    Probar-Caso "Detección: nunca ejecuta un acceso de WindowsApps" {
        $acceso = Join-Path $env:LOCALAPPDATA "Microsoft\WindowsApps\python.exe"
        Exigir (Probar-EsAcceso $acceso) "No reconoció la carpeta de accesos"
        Exigir ($null -eq (Probar-Python $acceso)) "Probar-Python no debe ejecutar un acceso de WindowsApps"
        Exigir (-not (Probar-EsAcceso "C:\Python312\python.exe")) "Tomó por acceso una ruta normal"
    }

    # Intérpretes simulados: un .cmd que responde como lo haría Python a la consulta de versión.
    $falsos = Join-Path $temporal "pythons"
    New-Item -ItemType Directory -Path $falsos -Force | Out-Null
    foreach ($version in @("3.8.1", "3.11.4")) {
        Set-Content -LiteralPath (Join-Path $falsos "python-$version.cmd") -Value @("@echo off", "echo $version", "echo %~f0") -Encoding ASCII
    }
    $raizPrueba = "HKCU:\Software\KitUniversalPruebas-" + [guid]::NewGuid().ToString("N")
    Probar-Caso "Detección: lee PEP 514 del registro y descarta lo roto, lo viejo y lo que no existe" {
        try {
            foreach ($entrada in @(
                    @{ Etiqueta = "3.8"; Ruta = (Join-Path $falsos "python-3.8.1.cmd") },
                    @{ Etiqueta = "3.11"; Ruta = (Join-Path $falsos "python-3.11.4.cmd") },
                    @{ Etiqueta = "3.13"; Ruta = (Join-Path $falsos "no-existe.exe") })) {
                $clave = "$raizPrueba\PythonCore\$($entrada.Etiqueta)\InstallPath"
                New-Item -Path $clave -Force | Out-Null
                New-ItemProperty -Path $clave -Name "ExecutablePath" -Value $entrada.Ruta -Force | Out-Null
            }
            New-Item -Path "$raizPrueba\PythonCore\3.14" -Force | Out-Null
            $candidatos = @(Obtener-CandidatosPython -RaicesRegistro @($raizPrueba) -SinRuta -SinPymanager)
            Exigir ($candidatos.Count -eq 3) "Debía leer tres rutas del registro y leyó $($candidatos.Count)"
            $elegido = Buscar-Python -RaicesRegistro @($raizPrueba) -SinRuta -SinPymanager
            Exigir ($null -ne $elegido -and $elegido.Version -eq [version]"3.11.4") "Debía elegir el 3.11.4"
            Exigir ($null -eq (Buscar-Python -Minima "3.12" -RaicesRegistro @($raizPrueba) -SinRuta -SinPymanager)) "Ninguno cumple 3.12 y devolvió uno"
        } finally { if (Test-Path -LiteralPath $raizPrueba) { Remove-Item -LiteralPath $raizPrueba -Recurse -Force } }
    }

    Probar-Caso "Detección: lee la lista del gestor aunque traiga avisos antes del JSON" {
        $lineas = @(
            "Python install manager was successfully updated to 26.4.",
            "",
            '{"versions": [{"id": "a", "executable": "C:\\P\\python.exe"}, {"id": "b", "executable": "C:\\Q\\python.exe"}, {"id": "c"}]}'
        )
        $rutas = @(Leer-ListaPymanager $lineas)
        Exigir ($rutas.Count -eq 2 -and $rutas[0] -eq "C:\P\python.exe") "No extrajo los dos ejecutables: $($rutas -join ', ')"
        Exigir (@(Leer-ListaPymanager @("texto sin json", "{roto")).Count -eq 0) "Con salida inválida debe dar cero rutas"
    }

    Probar-Caso "Detección: aplicaciones por comando, por la tienda y lo informativo aparte" {
        $comandoOriginal = ${function:Buscar-Comando}
        $paqueteOriginal = ${function:Buscar-PaqueteAppx}
        try {
            ${function:script:Buscar-Comando} = { param($Nombre) if ($Nombre -eq "opencode") { "C:\falso\opencode.exe" } else { $null } }
            ${function:script:Buscar-PaqueteAppx} = { param($Nombre) if ($Nombre -eq "OpenAI.Codex") { "C:\Program Files\WindowsApps\OpenAI.Codex_x" } else { $null } }
            $deteccion = Detectar-Aplicaciones
            $porId = @{}; foreach ($a in $deteccion.aplicaciones) { $porId[$a.id] = $a }
            Exigir ($porId.Count -eq 3) "Debían ser tres aplicaciones destino"
            Exigir ($porId["codex"].detectada -and $porId["codex"].evidencia -match "tienda") "Codex debía detectarse por la tienda"
            Exigir ($porId["opencode"].detectada) "OpenCode debía detectarse por su comando"
            $claudeNativo = Test-Path -LiteralPath (Join-Path $env:USERPROFILE ".local\bin\claude.exe")
            Exigir ($porId["claude-code"].detectada -eq $claudeNativo) "Claude Code debía seguir a su ruta nativa cuando el comando no responde"
            Exigir (@($deteccion.informativas | Where-Object { $_.id -eq "vscode" }).Count -eq 1) "VS Code debe aparecer aparte, como editor"
        } finally {
            ${function:script:Buscar-Comando} = $comandoOriginal
            ${function:script:Buscar-PaqueteAppx} = $paqueteOriginal
        }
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

    Probar-Caso "Paso 02: con Python presente se omite; si falta, simula y nunca instala sin confirmación" {
        # -Modulo sys: un módulo que todo Python importa, para no depender de que este equipo tenga PyMuPDF.
        $presente = Ejecutar-Paso "02-python.ps1" @("-Modulo", "sys")
        Exigir ($presente.codigo -eq 0 -and $presente.texto -match "OMITIDO: Python" -and $presente.texto -match "OMITIDO: sys ya se importa") "Debía omitir Python y el módulo: $($presente.texto)"
        $simulado = Ejecutar-Paso "02-python.ps1" @("-PythonMinimo", "99.0", "-Simular")
        Exigir ($simulado.codigo -eq 0 -and $simulado.texto -match "pymanager install default --yes") "La simulación no mostró la instalación con el gestor: $($simulado.texto)"
        $sinConfirmar = Ejecutar-Paso "02-python.ps1" @("-PythonMinimo", "99.0")
        Exigir ($sinConfirmar.codigo -eq 1 -and $sinConfirmar.texto -match "CONFIRMACI") "Sin confirmación debía fallar sin instalar: $($sinConfirmar.texto)"
        Exigir ($sinConfirmar.texto -notmatch "Instalando") "Sin confirmación empezó a instalar"
    }

    Probar-Caso "Paso 02: con Python pero sin los módulos del kit, simula, exige confirmación y nunca instala sin ella" {
        # Un módulo que no existe recorre la rama de PyMuPDF sin instalar nada: pip no se llega a invocar.
        $falso = "modulo_que_no_existe_kit_universal"
        $simulado = Ejecutar-Paso "02-python.ps1" @("-Modulo", $falso, "-Simular")
        Exigir ($simulado.codigo -eq 0 -and $simulado.texto -match "SIMULADO: instalaría $falso con: .* -m pip install $falso") "La simulación no mostró pip: $($simulado.texto)"
        Exigir ($simulado.texto -notmatch "Instalando") "La simulación empezó a instalar"
        $sinConfirmar = Ejecutar-Paso "02-python.ps1" @("-Modulo", $falso)
        Exigir ($sinConfirmar.codigo -eq 1 -and $sinConfirmar.texto -match "CONFIRMACI") "Sin confirmación debía fallar: $($sinConfirmar.texto)"
        Exigir ($sinConfirmar.texto -notmatch "Instalando") "Sin confirmación empezó a instalar"
        $sinPython = Ejecutar-Paso "02-python.ps1" @("-PythonMinimo", "99.0", "-Simular")
        Exigir ($sinPython.texto -match "después, los módulos del kit \(pymupdf, pillow\) con: python -m pip install pymupdf pillow") "Sin Python, la simulación debía anunciar también los módulos: $($sinPython.texto)"
    }

    Probar-Caso "Paso 03: detecta sin cambiar nada y deja el resultado en JSON" {
        $rutaResultado = Join-Path $temporal "deteccion\aplicaciones.json"
        $r = Ejecutar-Paso "03-detectar-aplicaciones.ps1" @("-RutaResultado", $rutaResultado)
        Exigir ($r.codigo -eq 0) "El paso 03 falló: $($r.texto)"
        $json = Get-Content -LiteralPath $rutaResultado -Raw -Encoding UTF8 | ConvertFrom-Json
        $ids = @($json.aplicaciones | ForEach-Object { $_.id })
        Exigir (($ids -join ",") -eq "claude-code,codex,opencode") "Las aplicaciones del JSON no son las tres esperadas: $($ids -join ',')"
        Exigir (@($json.aplicaciones | Where-Object { $_.detectada -isnot [bool] }).Count -eq 0) "«detectada» debe ser verdadero o falso"
        Exigir ((Ejecutar-Paso "03-detectar-aplicaciones.ps1").codigo -eq 0) "Sin archivo de resultado también debe terminar bien"
    }

    $destino = Join-Path $temporal "comandos"
    Probar-Caso "Paso 04: simula sin escribir, instala en carpeta temporal y rechaza lo inválido" {
        Exigir ((Ejecutar-Paso "04-instalar-comandos.ps1").codigo -eq 0) "Sin aplicaciones debe omitir"
        Exigir ((Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "emacs")).codigo -eq 1) "Una aplicación desconocida debe fallar"
        $simulado = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-CarpetaDatos", (Join-Path $temporal "datos"), "-Destino", $destino, "-Simular")
        Exigir ($simulado.codigo -eq 0 -and -not (Test-Path -LiteralPath $destino)) "La simulación escribió o falló: $($simulado.texto)"
        $real = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-CarpetaDatos", (Join-Path $temporal "datos"), "-Destino", $destino)
        Exigir ($real.codigo -eq 0) "La instalación falló: $($real.texto)"
        Exigir (@(Get-ChildItem -LiteralPath $destino -Directory).Count -ge 12) "No instaló los doce comandos"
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
        # Los logs deben bastar para evaluar una ejecución: entorno, parámetros, hora de cada línea, duración y código.
        $inicio = $lista | Where-Object { $_.tipo -eq "motor_iniciado" }
        Exigir ($inicio.datos.entorno.powershell -and $null -ne $inicio.datos.entorno.elevado -and $inicio.datos.entorno.usuario) "motor_iniciado debía traer el entorno"
        Exigir (@($inicio.datos.plan).Count -eq 3) "motor_iniciado debía listar los pasos del plan"
        $fin = $lista | Where-Object { $_.tipo -eq "paso_completado" -and $_.id -eq "01" }
        Exigir ($null -ne $fin.datos.duracionMs -and $null -ne $fin.datos.lineas) "paso_completado debía traer duración y número de líneas"
        Exigir ($null -ne ($lista | Where-Object { $_.tipo -eq "motor_finalizado" }).datos.duracionMs) "motor_finalizado debía traer la duración total"
        $logFallido = Get-Content -LiteralPath (($lista | Where-Object { $_.tipo -eq "paso_fallido" -and $_.id -eq "01b" }).datos.log) -Raw -Encoding UTF8
        Exigir ($logFallido -match "(?m)^Inicio: " -and $logFallido -match "(?m)^Parámetros: .*-Servicio bitbucket" -and $logFallido -match "(?m)^Ejecución: .*PowerShell" -and $logFallido -match "(?m)^Script: ") "La cabecera del log estaba incompleta: $logFallido"
        Exigir ($logFallido -match "(?m)^\[\d\d:\d\d:\d\d\.\d{3}\] " -and $logFallido -match "<<< Código de salida: 1" -and $logFallido -match "(?m)^Duración: .* s \| líneas de salida: \d+") "Faltaban la hora de cada línea, el código o la duración: $logFallido"
    }

    Probar-Caso "El log del paso 04, leído por el motor, conserva las tildes de instalar.py" {
        $nucleo = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows"
        $plan = Join-Path $temporal "plan-tildes.json"
        $eventos = Join-Path $temporal "eventos-tildes.jsonl"
        $env:Path = (Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0") + ";" + $env:Path
        ConvertTo-Json -InputObject @(
            @{ id = "04"; nombre = "Instalar los comandos"; script = (Join-Path $instalador "pasos\04-instalar-comandos.ps1"); parametros = @{ Aplicaciones = "codex"; Destino = (Join-Path $temporal "comandos-tildes"); CarpetaDatos = (Join-Path $temporal "datos-tildes") }; dependencias = @() }
        ) -Depth 6 | Set-Content -LiteralPath $plan -Encoding UTF8
        # Igual que el instalador: motor en una consola nueva y oculta, con la página de códigos del sistema y no la de quien corre la prueba.
        $argumentosMotor = '-NoProfile -ExecutionPolicy Bypass -File "{0}" -PlanJson "{1}" -RutaEventos "{2}" -CarpetaLogs "{3}"' -f (Join-Path $nucleo "motor-instalacion.ps1"), $plan, $eventos, (Join-Path $temporal "logs-tildes")
        $motor = Start-Process -FilePath (Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe") -ArgumentList $argumentosMotor -WindowStyle Hidden -Wait -PassThru
        Exigir ($motor.ExitCode -eq 0) "El plan debía completarse, terminó $($motor.ExitCode)"
        $log = Get-Content -LiteralPath (Get-ChildItem -LiteralPath (Join-Path $temporal "logs-tildes") -Filter "paso-04-*.log" | Select-Object -First 1).FullName -Raw -Encoding UTF8
        Exigir ($log -match "Aplicación: codex" -and $log -match "versión") "El log perdió las tildes de instalar.py"
        Exigir ($log -notmatch [char]0xFFFD -and $log -notmatch "├") "El log trae caracteres rotos"
        Exigir ((Get-Content -LiteralPath $eventos -Raw -Encoding UTF8) -match "Aplicación: codex") "Los eventos perdieron las tildes de instalar.py"
    }

    Probar-Caso "El motor no pasa parámetros con valor vacío y lo deja en el log" {
        $nucleo = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows"
        $pasoVacios = Join-Path $temporal "paso-vacios.ps1"
        'param([string]$A = "", [string]$B = "")' + "`r`n" + 'Write-Host "A=[$A] B=[$B]"' | Set-Content -LiteralPath $pasoVacios -Encoding UTF8
        $plan = Join-Path $temporal "plan-vacios.json"
        $eventos = Join-Path $temporal "eventos-vacios.jsonl"
        ConvertTo-Json -InputObject @(
            @{ id = "V"; nombre = "Con parametro vacio"; script = $pasoVacios; parametros = @{ A = ""; B = "valor" }; dependencias = @() }
        ) -Depth 6 | Set-Content -LiteralPath $plan -Encoding UTF8
        $argumentosMotor = '-NoProfile -ExecutionPolicy Bypass -File "{0}" -PlanJson "{1}" -RutaEventos "{2}" -CarpetaLogs "{3}"' -f (Join-Path $nucleo "motor-instalacion.ps1"), $plan, $eventos, (Join-Path $temporal "logs-vacios")
        $motor = Start-Process -FilePath (Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe") -ArgumentList $argumentosMotor -WindowStyle Hidden -Wait -PassThru
        $log = Get-Content -LiteralPath (Get-ChildItem -LiteralPath (Join-Path $temporal "logs-vacios") -Filter "paso-V-*.log" | Select-Object -First 1).FullName -Raw -Encoding UTF8
        Exigir ($motor.ExitCode -eq 0) "El paso con un parámetro vacío debía completarse, el plan terminó $($motor.ExitCode): $log"
        Exigir ($log -match "A=\[\] B=\[valor\]") "El valor de B se perdió o se corrió: $log"
        Exigir ($log -match "parámetros con valor vacío que no se pasaron al paso: A") "El log debía avisar que A no se pasó: $log"
    }

    Probar-Caso "El motor no pierde la salida de un paso que escribe por stderr y termina bien" {
        $nucleo = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows"
        $pasoErr = Join-Path $temporal "paso-stderr.ps1"
        @('Write-Host "antes del aviso"', 'Write-Error "aviso por stderr"', 'cmd /c "echo linea nativa por stderr 1>&2"', 'Write-Host "despues del aviso"', 'exit 0') | Set-Content -LiteralPath $pasoErr -Encoding UTF8
        $plan = Join-Path $temporal "plan-stderr.json"
        $eventos = Join-Path $temporal "eventos-stderr.jsonl"
        ConvertTo-Json -InputObject @(@{ id = "E"; nombre = "Paso con stderr"; script = $pasoErr; parametros = @{}; dependencias = @() }) -Depth 6 | Set-Content -LiteralPath $plan -Encoding UTF8
        $argumentosMotor = '-NoProfile -ExecutionPolicy Bypass -File "{0}" -PlanJson "{1}" -RutaEventos "{2}" -CarpetaLogs "{3}"' -f (Join-Path $nucleo "motor-instalacion.ps1"), $plan, $eventos, (Join-Path $temporal "logs-stderr")
        $motor = Start-Process -FilePath (Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe") -ArgumentList $argumentosMotor -WindowStyle Hidden -Wait -PassThru
        $log = Get-Content -LiteralPath (Get-ChildItem -LiteralPath (Join-Path $temporal "logs-stderr") -Filter "paso-E-*.log" | Select-Object -First 1).FullName -Raw -Encoding UTF8
        Exigir ($motor.ExitCode -eq 0) "Un paso que termina con código 0 debía quedar correcto aunque escriba por stderr; el plan terminó $($motor.ExitCode): $log"
        Exigir ($log -match "despues del aviso") "Se perdió la salida posterior al primer aviso por stderr: $log"
        Exigir ($log -match "\[error\] .*aviso por" -and $log -match "\[error\] linea nativa por stderr") "Las líneas de stderr debían quedar anotadas con [error]: $log"
        Exigir ($log -match "<<< Código de salida: 0") "El log debía cerrar con código 0: $log"
    }

    Probar-Caso "Usar-StderrTolerante deja pasar stderr con ErrorActionPreference en Stop y conserva el código de salida" {
        $anterior = $ErrorActionPreference
        $ErrorActionPreference = "Stop"
        try {
            if ($PSVersionTable.PSEdition -ne "Core") {
                $lanzo = $false
                try { & cmd /c "echo x 1>&2" 2>&1 | ForEach-Object { "{0}" -f $_ } | Out-Null } catch { $lanzo = $true }
                Exigir $lanzo "La prueba no es válida: en Windows PowerShell 5.1 el stderr sin la función debía lanzar una excepción"
            }
            $lineas = @(Usar-StderrTolerante { & cmd /c "echo antes& echo aviso 1>&2& echo despues& exit 3" 2>&1 | ForEach-Object { "{0}" -f $_ } })
            $codigo = $LASTEXITCODE
        } finally { $ErrorActionPreference = $anterior }
        Exigir ($codigo -eq 3) "El código de salida del programa debía conservarse (3), fue $codigo"
        Exigir (($lineas -join "|") -match "antes" -and ($lineas -join "|") -match "aviso" -and ($lineas -join "|") -match "despues") "Faltaron líneas de la salida: $($lineas -join '|')"
    }

    Probar-Caso "Paso 01d: guarda la carpeta de proyectos (la crea si falta, con tildes y espacios), no repite y se niega sin confirmación o con rutas malas" {
        $archivo = Join-Path $temporal "personal\carpeta_proyectos.txt"
        $datos = Join-Path $temporal "datos-01d"
        $carpeta = Join-Path $temporal "Proyectos con tildes ñ"
        $comunes = @("-Archivo", $archivo, "-CarpetaDatos", $datos)
        $sinConfirmar = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-CarpetaProyectos", $carpeta) + $comunes)
        Exigir ($sinConfirmar.codigo -eq 1 -and $sinConfirmar.texto -match "FALTA CONFIRMACI" -and -not (Test-Path -LiteralPath $carpeta) -and -not (Test-Path -LiteralPath $archivo)) "Sin confirmación no debía crear ni guardar nada: $($sinConfirmar.texto)"
        $crea = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-CarpetaProyectos", $carpeta, "-Confirmado") + $comunes)
        Exigir ($crea.codigo -eq 0 -and (Test-Path -LiteralPath $carpeta -PathType Container)) "No creó la carpeta: $($crea.texto)"
        $bytes = [IO.File]::ReadAllBytes($archivo)
        Exigir (-not ($bytes.Length -ge 3 -and $bytes[0] -eq 239 -and $bytes[1] -eq 187)) "El archivo no debe llevar BOM"
        $texto = [IO.File]::ReadAllText($archivo, (New-Object System.Text.UTF8Encoding($false)))
        Exigir ($texto -ceq ($carpeta + "`n")) "El archivo debía traer la ruta en una línea: '$texto'"
        $registro = @(Leer-RegistroInstalacion $datos)
        Exigir ($registro.Count -eq 1 -and $registro[0].que -match "creada") "Debía registrar la carpeta creada"
        $otra = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-CarpetaProyectos", $carpeta.ToUpper(), "-Confirmado") + $comunes)
        Exigir ($otra.codigo -eq 0 -and $otra.texto -match "OMITIDO") "La misma carpeta ya guardada debía omitirse: $($otra.texto)"
        Exigir (@(Leer-RegistroInstalacion $datos).Count -eq 1) "Lo omitido no debe registrarse"
        $relativa = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-CarpetaProyectos", "proyectos", "-Confirmado") + $comunes)
        Exigir ($relativa.codigo -eq 1 -and $relativa.texto -match "ruta completa") "Una ruta relativa debía fallar: $($relativa.texto)"
        $vacia = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-Confirmado") + $comunes)
        Exigir ($vacia.codigo -eq 1) "Sin carpeta debía fallar"
        $enArchivo = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-CarpetaProyectos", $archivo, "-Confirmado") + $comunes)
        Exigir ($enArchivo.codigo -eq 1 -and $enArchivo.texto -match "es un archivo") "Un archivo debía fallar: $($enArchivo.texto)"
        # Cambiar de carpeta reemplaza lo guardado.
        $cambio = Join-Path $temporal "Otros Proyectos"
        $c2 = Ejecutar-Paso "01d-carpeta-proyectos.ps1" (@("-CarpetaProyectos", $cambio, "-Confirmado") + $comunes)
        Exigir ($c2.codigo -eq 0 -and ([IO.File]::ReadAllText($archivo, (New-Object System.Text.UTF8Encoding($false))).Trim() -eq $cambio)) "Debía reemplazar la carpeta guardada: $($c2.texto)"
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
