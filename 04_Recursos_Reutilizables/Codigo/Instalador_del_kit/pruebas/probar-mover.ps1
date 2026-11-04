<#
.SINOPSIS
  Pruebas de la mudanza de carpetas del instalador: las acciones del plan y el paso 15, que llama a
  mover_carpeta.py desde una copia temporal. Usa árboles de carpetas temporales, un repositorio Git propio y una
  carpeta de usuario falsa (USERPROFILE y HOME): no toca nada del usuario ni mueve nada de verdad.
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
. (Join-Path $instalador "modulos\plan.ps1")
. (Join-Path $instalador "modulos\eventos.ps1")

$interprete = Join-Path $PSHOME $(if ($PSVersionTable.PSEdition -eq "Core") { "pwsh.exe" } else { "powershell.exe" })
$kit = Obtener-RaizKit
$git = Buscar-Comando "git"
$powershell51 = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
$motor = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows\motor-instalacion.ps1"
$resultados = [System.Collections.Generic.List[object]]::new()
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitMoverPruebas " + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal -Force | Out-Null
$perfilOriginal = $env:USERPROFILE
$casaOriginal = $env:HOME
$tempOriginal = $env:TEMP
$tmpOriginal = $env:TMP
$script:temporalPrivado = ""
$sinCodificar = New-Object System.Text.UTF8Encoding($false)
$procesos = [System.Collections.Generic.List[object]]::new()

# Los textos que se comparan no llevan tildes: el paso cambia un momento la codificación de la consola (como instalar.py) y dos
# corridas a la vez en una misma consola se la pisan. En el instalador el motor corre en su propia ventana oculta.
function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { & $Prueba; $ok = $true; $detalle = "Correcto" } catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}
function Ejecutar-Paso {
    param([string[]]$Argumentos = @())
    $salida = & $interprete -NoProfile -ExecutionPolicy Bypass -File (Join-Path $instalador "pasos\15-mover-carpeta.ps1") @Argumentos 2>&1
    return [PSCustomObject]@{ codigo = $LASTEXITCODE; texto = (@($salida) -join "`n") }
}
function Ejecutar-Git {
    param([string]$Carpeta, [string[]]$Argumentos)
    $anterior = $ErrorActionPreference; $ErrorActionPreference = "Continue"
    try { $salida = & $git -C $Carpeta -c user.name=prueba -c user.email=prueba@example.com @Argumentos 2>&1 } finally { $ErrorActionPreference = $anterior }
    if ($LASTEXITCODE -ne 0) { throw "git $($Argumentos -join ' ') falló: $($salida -join ' ')" }
}
function Escribir-Archivo([string]$Ruta, [string]$Texto) {
    New-Item -ItemType Directory -Path (Split-Path -Parent $Ruta) -Force | Out-Null
    [IO.File]::WriteAllText($Ruta, $Texto, $sinCodificar)
}
function Nuevo-Escenario {
    # Proyectos IA\ChatGPT\{Kit, Proyecto A (Git), Proyecto B} y un vecino, con rutas absolutas escritas, y un usuario falso.
    param([string]$Nombre)
    $base = Join-Path $temporal $Nombre
    $raiz = Join-Path $base "Proyectos IA"
    $contenedora = Join-Path $raiz "ChatGPT"
    $a = Join-Path $contenedora "Proyecto A"
    $b = Join-Path $contenedora "Proyecto B"
    $vecino = Join-Path $raiz "Vecino"
    Escribir-Archivo (Join-Path $a "AGENTS.md") ("Ruta: {0}`nKit: {1}`n" -f $a, (Join-Path $contenedora "Kit"))
    Escribir-Archivo (Join-Path $b "notas.md") ("Kit: {0}`n" -f (Join-Path $contenedora "Kit"))
    Escribir-Archivo (Join-Path $vecino "AGENTS.md") ("Usa el kit en {0}`n" -f (Join-Path $contenedora "Kit"))
    New-Item -ItemType Directory -Path (Join-Path $contenedora "Kit") -Force | Out-Null
    Escribir-Archivo (Join-Path $contenedora "Kit\README.md") "kit de prueba`n"
    Ejecutar-Git $a @("init", "--quiet")
    Ejecutar-Git $a @("add", "-A")
    Ejecutar-Git $a @("commit", "-q", "-m", "inicio")
    $casa = Join-Path $base "usuario"
    Escribir-Archivo (Join-Path $casa ".kit-universal\proyectos.json") "{`"version`": 1, `"proyectos`": {}}"
    return [PSCustomObject]@{ base = $base; raiz = $raiz; contenedora = $contenedora; a = $a; b = $b; vecino = $vecino; casa = $casa }
}
function Ejecutar-PlanComoLaVentana {
    # Mismo camino que la ventana: plan guardado, argumentos con comillas y Start-Process con el motor del núcleo.
    param([object[]]$Plan, [string]$Carpeta)
    New-Item -ItemType Directory -Path $Carpeta -Force | Out-Null
    $rutaPlan = Join-Path $Carpeta "plan.json"
    $rutaEventos = Join-Path $Carpeta "eventos.jsonl"
    Guardar-Plan -Plan $Plan -Ruta $rutaPlan
    $argumentos = Obtener-ArgumentosMotor -Motor $motor -RutaPlan $rutaPlan -RutaEventos $rutaEventos -CarpetaLogs (Join-Path $Carpeta "logs") -RutaDetencion (Join-Path $Carpeta "detener.solicitud")
    $proceso = Start-Process -FilePath $powershell51 -ArgumentList $argumentos -WindowStyle Hidden -PassThru -Wait
    $resumen = Nuevo-Resumen -Plan $Plan
    $lectura = Leer-EventosNuevos -Ruta $rutaEventos
    foreach ($evento in $lectura.Eventos) { Aplicar-Evento -Resumen $resumen -Evento $evento }
    $salida = @($lectura.Eventos | Where-Object { [string]$_.tipo -eq "salida" } | ForEach-Object { [string]$_.mensaje })
    return [PSCustomObject]@{ codigo = $proceso.ExitCode; resumen = $resumen; salida = $salida }
}
function Usar-UsuarioFalso([string]$Casa) {
    # También una carpeta temporal propia: así lo que el paso deje en ella es solo de esta prueba, aunque haya otra corrida a la vez.
    $script:temporalPrivado = Join-Path $Casa "Temp"
    New-Item -ItemType Directory -Path $script:temporalPrivado -Force | Out-Null
    $env:USERPROFILE = $Casa; $env:HOME = $Casa; $env:TEMP = $script:temporalPrivado; $env:TMP = $script:temporalPrivado
}
function Restaurar-Usuario { $env:USERPROFILE = $perfilOriginal; $env:HOME = $casaOriginal; $env:TEMP = $tempOriginal; $env:TMP = $tmpOriginal }
function Contar-CopiasTemporales { return @(Get-ChildItem -LiteralPath $script:temporalPrivado -Directory -Filter "KitUniversal-mover-*" -ErrorAction SilentlyContinue).Count }
# Sin .git (Git refresca su índice) ni AppData (PowerShell crea esa carpeta al ver un perfil de usuario distinto).
function Listar-Arbol([string]$Raiz) { return (Get-ChildItem -LiteralPath $Raiz -Recurse -Force | Where-Object { $_.FullName -notmatch "\\(\.git|AppData)(\\|$)" } | ForEach-Object { $_.FullName.Substring($Raiz.Length) }) -join "|" }

try {
    Probar-Caso "El plan de comprobar y el de mover llevan las carpetas y solo mover lleva -Aplicar" {
        $p = { param($accion, $forzar) @(Nuevo-PlanMantenimiento -Accion $accion -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde "C:\origen" -MoverHasta "C:\destino" -Forzar $forzar) }
        $comprobar = (& $p "mover-comprobar" $false)[0]
        $mover = (& $p "mover-aplicar" $true)[0]
        Exigir ($comprobar.id -eq "15" -and $mover.id -eq "15") "ambos van al paso 15"
        Exigir ($comprobar.parametros.Desde -eq "C:\origen" -and $comprobar.parametros.Hasta -eq "C:\destino") "comprobar debe llevar desde y hasta"
        Exigir ($null -eq $comprobar.parametros.PSObject.Properties["Aplicar"]) "comprobar nunca debe llevar -Aplicar"
        Exigir ($mover.parametros.Aplicar -eq $true -and $mover.parametros.Forzar -eq $true) "mover lleva -Aplicar y la aceptación de los cambios sin guardar"
        Exigir ($comprobar.parametros.Forzar -ne $true) "sin aceptación no llega -Forzar"
        Exigir (Test-Path -LiteralPath $comprobar.script) "el script del paso debe existir"
    }

    Probar-Caso "Sin carpetas, con una ruta relativa o con un origen que no existe, el paso se niega y no dice que esté listo" {
        $sin = Ejecutar-Paso @("-KitRaiz", $kit)
        Exigir ($sin.codigo -eq 1 -and $sin.texto -match "LISTO_PARA_MOVER: NO") "sin carpetas debía salir con 1 y decir NO: $($sin.texto)"
        $relativa = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", "relativa", "-Hasta", "C:\destino")
        Exigir ($relativa.codigo -eq 1 -and $relativa.texto -match "no es una ruta absoluta") "una ruta relativa se rechaza: $($relativa.texto)"
        $inexistente = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", (Join-Path $temporal "no existe"), "-Hasta", (Join-Path $temporal "destino"))
        Exigir ($inexistente.codigo -eq 1 -and $inexistente.texto -match "no existe") "un origen inexistente se rechaza: $($inexistente.texto)"
    }

    Probar-Caso "Comprobar una mudanza real simulada dice que está listo, no cambia nada y no deja copias temporales" {
        $e = Nuevo-Escenario "comprobar"
        Usar-UsuarioFalso $e.casa
        $antes = Listar-Arbol $e.base
        try {
            $r = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz)
            $copiasDespues = Contar-CopiasTemporales
        } finally { Restaurar-Usuario }
        Exigir ($r.codigo -eq 0) "comprobar debía terminar con 0: $($r.texto)"
        Exigir ($r.texto -match "LISTO_PARA_MOVER: SI") "debía decir que está listo: $($r.texto)"
        Exigir ($r.texto -match "Proyecto A: 2 apariciones" -and $r.texto -match "Vecino \(vecino\): 1 apariciones") "debía contar las rutas por reescribir: $($r.texto)"
        Exigir ((Listar-Arbol $e.base) -eq $antes) "comprobar no debía cambiar nada"
        Exigir ($copiasDespues -eq 0) "la copia temporal de la herramienta debía borrarse y quedaron $copiasDespues"
        Exigir ((Get-Content -LiteralPath (Join-Path $e.a "AGENTS.md") -Raw) -match [regex]::Escape($e.contenedora)) "los archivos debían seguir con la ruta antigua"
    }

    Probar-Caso "Una carpeta en uso por un programa se detecta y la comprobación dice que no está lista" {
        $e = Nuevo-Escenario "enuso"
        Usar-UsuarioFalso $e.casa
        # Un programa con la carpeta como carpeta de trabajo, como una ventana de VS Code o una sesión de Claude Code.
        $programa = Start-Process -FilePath $interprete -ArgumentList @("-NoProfile", "-Command", "Start-Sleep -Seconds 120") -WorkingDirectory $e.b -WindowStyle Hidden -PassThru
        $procesos.Add($programa)
        try {
            Start-Sleep -Milliseconds 800
            $r = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz)
            Exigir ($r.texto -match "En uso \(Windows no las deja mover\): .*Proyecto B") "debía nombrar la carpeta en uso: $($r.texto)"
            Exigir ($r.texto -match "LISTO_PARA_MOVER: NO \(hay carpetas en uso\)") "debía decir que no está lista: $($r.texto)"
            $aplicar = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Aplicar")
            Exigir ($aplicar.codigo -ne 0 -and $aplicar.texto -match "no se movi.{1,3} nada") "mover con algo en uso debía negarse: $($aplicar.texto)"
            Exigir ((Test-Path -LiteralPath $e.a) -and (Test-Path -LiteralPath $e.b)) "no debía haberse movido nada"
        } finally {
            Restaurar-Usuario
            try { $programa.Kill() } catch { $null = $_ }
            $programa.WaitForExit(5000) | Out-Null
        }
        # Cerrado el programa, la misma comprobación pasa.
        Usar-UsuarioFalso $e.casa
        try { $de_nuevo = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz) } finally { Restaurar-Usuario }
        Exigir ($de_nuevo.texto -match "LISTO_PARA_MOVER: SI") "con el programa cerrado debía estar listo: $($de_nuevo.texto)"
    }

    Probar-Caso "Un proyecto con cambios sin guardar exige -Forzar para estar listo" {
        $e = Nuevo-Escenario "sucio"
        Escribir-Archivo (Join-Path $e.a "pendiente.md") "sin guardar`n"
        Usar-UsuarioFalso $e.casa
        try {
            $sin = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz)
            $con = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Forzar")
        } finally { Restaurar-Usuario }
        Exigir ($sin.texto -match "LISTO_PARA_MOVER: NO \(hay proyectos con cambios sin guardar") "sin -Forzar debía decir NO: $($sin.texto)"
        Exigir ($sin.texto -match "Con cambios sin guardar en Git \(1\): Proyecto A") "debía nombrar el proyecto: $($sin.texto)"
        Exigir ($con.texto -match "LISTO_PARA_MOVER: SI") "con -Forzar debía estar listo: $($con.texto)"
    }

    Probar-Caso "Mover de verdad sube los proyectos, reescribe las rutas y deja el usuario falso al día" {
        $e = Nuevo-Escenario "mover"
        Usar-UsuarioFalso $e.casa
        try { $r = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Aplicar") } finally { Restaurar-Usuario }
        Exigir ($r.codigo -eq 0) "mover debía terminar con 0: $($r.texto)"
        Exigir ($r.texto -match "Correcto: la mudanza termin") "debía informar el final: $($r.texto)"
        foreach ($nombre in @("Kit", "Proyecto A", "Proyecto B")) { Exigir (Test-Path -LiteralPath (Join-Path $e.raiz $nombre) -PathType Container) "$nombre debía quedar en la carpeta de destino" }
        Exigir (-not (Test-Path -LiteralPath $e.contenedora)) "la carpeta de origen debía quedar vacía y quitada"
        $texto = [IO.File]::ReadAllText((Join-Path $e.raiz "Proyecto A\AGENTS.md"))
        Exigir ($texto -eq ("Ruta: {0}`nKit: {1}`n" -f (Join-Path $e.raiz "Proyecto A"), (Join-Path $e.raiz "Kit"))) "las rutas del proyecto movido debían reescribirse: $texto"
        Exigir (([IO.File]::ReadAllText((Join-Path $e.vecino "AGENTS.md"))) -eq ("Usa el kit en {0}`n" -f (Join-Path $e.raiz "Kit"))) "las rutas del vecino debían reescribirse"
        Exigir (-not (Get-ChildItem -LiteralPath $e.raiz -Recurse -Force -Filter "*.kit-sonda" -ErrorAction SilentlyContinue)) "no debía quedar ninguna carpeta de sonda"
    }
    Probar-Caso "El motor real comprueba y mueve con carpetas con espacios, como lo hace la ventana" {
        $e = Nuevo-Escenario "motor"
        $nuevoPlan = { param($accion, $forzar) @(Nuevo-PlanMantenimiento -Accion $accion -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde $e.contenedora -MoverHasta $e.raiz -Forzar $forzar) }
        Usar-UsuarioFalso $e.casa
        try {
            $comprobacion = Ejecutar-PlanComoLaVentana -Plan (& $nuevoPlan "mover-comprobar" $false) -Carpeta (Join-Path $e.base "ejecucion-1")
            Exigir ($comprobacion.codigo -eq 0 -and $comprobacion.resumen.resultado -eq "completo") "la comprobación por el motor debía salir bien: $($comprobacion.resumen.resultado) / $($comprobacion.salida -join ' | ')"
            Exigir (@($comprobacion.salida | Where-Object { $_ -like "LISTO_PARA_MOVER: SI*" }).Count -eq 1) "la ventana debía ver LISTO_PARA_MOVER: SI en los eventos: $($comprobacion.salida -join ' | ')"
            Exigir (Test-Path -LiteralPath $e.contenedora) "comprobar no debía mover nada"
            $mudanza = Ejecutar-PlanComoLaVentana -Plan (& $nuevoPlan "mover-aplicar" $false) -Carpeta (Join-Path $e.base "ejecucion-2")
        } finally { Restaurar-Usuario }
        Exigir ($mudanza.codigo -eq 0 -and $mudanza.resumen.resultado -eq "completo") "la mudanza por el motor debía salir bien: $($mudanza.resumen.resultado) / $($mudanza.salida -join ' | ')"
        Exigir ((Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto A")) -and -not (Test-Path -LiteralPath $e.contenedora)) "los proyectos debían quedar en el destino"
    }
} finally {
    Restaurar-Usuario
    foreach ($p in $procesos) { try { if (-not $p.HasExited) { $p.Kill() } } catch { $null = $_ } }
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Mudanza de carpetas del instalador ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-mover-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Mudanza de carpetas: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitMoverPruebas ", [StringComparison]::OrdinalIgnoreCase)) {
        # Los objetos de Git son de solo lectura.
        Get-ChildItem -LiteralPath $temporal -Recurse -Force -File -ErrorAction SilentlyContinue | ForEach-Object { try { $_.Attributes = "Normal" } catch { $null = $_ } }
        Remove-Item -LiteralPath $temporal -Recurse -Force -ErrorAction SilentlyContinue
    }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
