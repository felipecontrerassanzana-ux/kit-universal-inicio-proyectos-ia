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

    Probar-Caso "El plan de borrar el original lleva el registro y -Aplicar, y los de mudanza llevan la carpeta de registros si se conoce" {
        $borrar = (Nuevo-PlanMantenimiento -Accion "mover-borrar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverRegistro "C:\datos\mudanzas\20261104-120000")[0]
        Exigir ($borrar.id -eq "15" -and $borrar.parametros.BorrarOriginal -eq "C:\datos\mudanzas\20261104-120000" -and $borrar.parametros.Aplicar -eq $true) "borrar debía llevar el registro y -Aplicar"
        $conDatos = (Nuevo-PlanMantenimiento -Accion "mover-aplicar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde "C:\origen" -MoverHasta "C:\destino" -CarpetaDatos "C:\datos")[0]
        Exigir ($conDatos.parametros.Registro -eq "C:\datos\mudanzas") "la mudanza debía llevar la carpeta de registros dentro de los datos del instalador"
        $sinDatos = (Nuevo-PlanMantenimiento -Accion "mover-comprobar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde "C:\origen" -MoverHasta "C:\destino")[0]
        Exigir ($null -eq $sinDatos.parametros.PSObject.Properties["Registro"]) "sin carpeta de datos no debía llevar Registro"
    }

    Probar-Caso "Los planes de revisar y reparar las rutas de una mudanza llevan el registro, y solo reparar lleva -Aplicar y -Forzar" {
        $revisar = (Nuevo-PlanMantenimiento -Accion "mudanza-revisar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverRegistro "C:\datos\mudanzas\20261104-120000" -Forzar $true)[0]
        $reparar = (Nuevo-PlanMantenimiento -Accion "mudanza-reparar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverRegistro "C:\datos\mudanzas\20261104-120000" -Forzar $true)[0]
        Exigir ($revisar.id -eq "15" -and $reparar.id -eq "15") "ambos van al paso 15"
        Exigir ($revisar.parametros.RevisarRegistro -eq "C:\datos\mudanzas\20261104-120000" -and $reparar.parametros.RevisarRegistro -eq "C:\datos\mudanzas\20261104-120000") "ambos llevan el registro"
        Exigir ($null -eq $revisar.parametros.PSObject.Properties["Aplicar"] -and $null -eq $revisar.parametros.PSObject.Properties["Forzar"]) "revisar es de solo lectura: ni -Aplicar ni -Forzar"
        Exigir ($reparar.parametros.Aplicar -eq $true -and $reparar.parametros.Forzar -eq $true) "reparar lleva -Aplicar y la aceptacion de los cambios sin guardar"
        Exigir (Test-Path -LiteralPath $revisar.script) "el script del paso debe existir"
    }

    Probar-Caso "Revisar las rutas con algo que no es el registro de una mudanza se niega y dice REVISION_DE_RUTAS: NO" {
        $r = Ejecutar-Paso @("-KitRaiz", $kit, "-RevisarRegistro", $temporal)
        Exigir ($r.codigo -eq 1 -and $r.texto -match "REVISION_DE_RUTAS: NO") "debia negarse y decir NO: $($r.texto)"
    }

    Probar-Caso "Sin carpetas, con una ruta relativa o con un origen que no existe, el paso se niega y no dice que esté listo" {
        $sin = Ejecutar-Paso @("-KitRaiz", $kit)
        Exigir ($sin.codigo -eq 1 -and $sin.texto -match "LISTO_PARA_MOVER: NO") "sin carpetas debía salir con 1 y decir NO: $($sin.texto)"
        $relativa = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", "relativa", "-Hasta", "C:\destino")
        Exigir ($relativa.codigo -eq 1 -and $relativa.texto -match "no es una ruta absoluta") "una ruta relativa se rechaza: $($relativa.texto)"
        $inexistente = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", (Join-Path $temporal "no existe"), "-Hasta", (Join-Path $temporal "destino"))
        Exigir ($inexistente.codigo -eq 1 -and $inexistente.texto -match "no existe") "un origen inexistente se rechaza: $($inexistente.texto)"
        $noEsRegistro = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $temporal)
        Exigir ($noEsRegistro.codigo -eq 1 -and $noEsRegistro.texto -match "BORRADO_VERIFICADO: NO") "borrar con una carpeta que no es un registro se rechaza: $($noEsRegistro.texto)"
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

    Probar-Caso "Con carpetas en uso se puede comprobar y copiar, pero no borrar el original" {
        $e = Nuevo-Escenario "enuso"
        Usar-UsuarioFalso $e.casa
        # Programas con una carpeta como carpeta de trabajo, como una ventana de VS Code, una sesión de Claude Code o el propio
        # instalador: uno en un proyecto y otro en la carpeta de origen misma (lo observado el 2026-11-04).
        $enProyecto = Start-Process -FilePath $interprete -ArgumentList @("-NoProfile", "-Command", "Start-Sleep -Seconds 120") -WorkingDirectory $e.b -WindowStyle Hidden -PassThru
        $procesos.Add($enProyecto)
        $enOrigen = Start-Process -FilePath $interprete -ArgumentList @("-NoProfile", "-Command", "Start-Sleep -Seconds 120") -WorkingDirectory $e.contenedora -WindowStyle Hidden -PassThru
        $procesos.Add($enOrigen)
        try {
            Start-Sleep -Milliseconds 800
            $r = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz)
            Exigir ($r.texto -match "En uso \(se puede copiar igual.*\): .*Proyecto B") "debía nombrar el proyecto en uso: $($r.texto)"
            Exigir ($r.texto -match "LISTO_PARA_MOVER: SI") "copiar no depende de lo que esté en uso: $($r.texto)"
            $copiar = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Aplicar")
            Exigir ($copiar.codigo -eq 0 -and $copiar.texto -match "MUDANZA COMPLETA Y VERIFICADA") "copiar con algo en uso debía salir bien: $($copiar.texto)"
            $registro = (Get-ChildItem -LiteralPath (Join-Path $e.casa ".kit-universal\mudanzas") -Directory | Sort-Object Name -Descending | Select-Object -First 1).FullName
            $comprobar = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $registro)
            Exigir ($comprobar.codigo -ne 0 -and $comprobar.texto -match "BORRADO_VERIFICADO: NO" -and $comprobar.texto -match "est.{1,3}n en uso") "con algo en uso no debía dar el borrado por verificado: $($comprobar.texto)"
            $negado = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $registro, "-Aplicar")
            Exigir ($negado.codigo -ne 0 -and (Test-Path -LiteralPath $e.a) -and (Test-Path -LiteralPath $e.b)) "borrar con algo en uso debía negarse sin borrar nada: $($negado.texto)"
        } finally {
            Restaurar-Usuario
            foreach ($programa in @($enProyecto, $enOrigen)) { try { $programa.Kill() } catch { $null = $_ } }
            foreach ($programa in @($enProyecto, $enOrigen)) { $programa.WaitForExit(5000) | Out-Null }
        }
        # Cerrados los programas, el mismo borrado pasa.
        Usar-UsuarioFalso $e.casa
        try { $borrado = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $registro, "-Aplicar") } finally { Restaurar-Usuario }
        Exigir ($borrado.codigo -eq 0 -and $borrado.texto -match "ORIGINAL BORRADO") "con los programas cerrados el borrado debía salir bien: $($borrado.texto)"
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

    Probar-Caso "Copiar y verificar deja el original intacto, reescribe solo las copias y registra todo" {
        $e = Nuevo-Escenario "copiar"
        Usar-UsuarioFalso $e.casa
        try { $r = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Aplicar") } finally { Restaurar-Usuario }
        Exigir ($r.codigo -eq 0) "copiar debía terminar con 0: $($r.texto)"
        Exigir ($r.texto -match "MUDANZA COMPLETA Y VERIFICADA") "debía decir que quedó verificada: $($r.texto)"
        Exigir ($r.texto -match "Correcto: la mudanza termin") "debía informar el final: $($r.texto)"
        Exigir ($r.texto -match "REGISTRO: ") "debía decir dónde queda el registro: $($r.texto)"
        foreach ($nombre in @("Kit", "Proyecto A", "Proyecto B")) {
            Exigir (Test-Path -LiteralPath (Join-Path $e.raiz $nombre) -PathType Container) "$nombre debía existir en el destino"
            Exigir (Test-Path -LiteralPath (Join-Path $e.contenedora $nombre) -PathType Container) "$nombre debía seguir en el origen: el original no se toca"
        }
        $copia = [IO.File]::ReadAllText((Join-Path $e.raiz "Proyecto A\AGENTS.md"))
        Exigir ($copia -eq ("Ruta: {0}`nKit: {1}`n" -f (Join-Path $e.raiz "Proyecto A"), (Join-Path $e.raiz "Kit"))) "las rutas de la copia debían reescribirse: $copia"
        $original = [IO.File]::ReadAllText((Join-Path $e.a "AGENTS.md"))
        Exigir ($original -match [regex]::Escape($e.contenedora)) "el original debía conservar la ruta antigua: $original"
        Exigir (([IO.File]::ReadAllText((Join-Path $e.vecino "AGENTS.md"))) -eq ("Usa el kit en {0}`n" -f (Join-Path $e.raiz "Kit"))) "las rutas del vecino debían reescribirse"
        $registro = Get-ChildItem -LiteralPath (Join-Path $e.casa ".kit-universal\mudanzas") -Directory | Sort-Object Name -Descending | Select-Object -First 1
        Exigir ($null -ne $registro) "debía quedar una carpeta de registro de la mudanza"
        foreach ($archivo in @("informe.txt", "resultado.json", "verificacion.json", "verificacion-final.json", "reescrituras.jsonl", "reescrituras-vecinos.jsonl")) {
            Exigir (Test-Path -LiteralPath (Join-Path $registro.FullName $archivo) -PathType Leaf) "el registro debía tener $archivo"
        }
        $datos = Get-Content -LiteralPath (Join-Path $registro.FullName "resultado.json") -Raw -Encoding UTF8 | ConvertFrom-Json
        Exigir ($datos.estado -eq "COMPLETA" -and -not $datos.original_borrado) "el resultado debía ser COMPLETA con el original sin borrar"
        Exigir (@(Get-ChildItem -LiteralPath (Join-Path $registro.FullName "manifiestos") -Filter "origen-*.jsonl").Count -eq 3) "debía haber un manifiesto del origen por elemento"
        Exigir (-not (Get-ChildItem -LiteralPath $e.raiz -Recurse -Force -Filter "*.kit-sonda" -ErrorAction SilentlyContinue)) "no debía quedar ninguna carpeta de sonda"
    }

    Probar-Caso "Borrar el original: comprueba sin borrar, borra solo después de verificar y se niega si el original cambió" {
        $e = Nuevo-Escenario "borrar"
        Usar-UsuarioFalso $e.casa
        try {
            $copiar = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Aplicar")
            Exigir ($copiar.codigo -eq 0) "la copia previa debía salir bien: $($copiar.texto)"
            $registro = (Get-ChildItem -LiteralPath (Join-Path $e.casa ".kit-universal\mudanzas") -Directory | Sort-Object Name -Descending | Select-Object -First 1).FullName
            $comprobar = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $registro)
            Exigir ($comprobar.codigo -eq 0 -and $comprobar.texto -match "BORRADO_VERIFICADO: SI") "la comprobación previa debía decir SI: $($comprobar.texto)"
            Exigir (Test-Path -LiteralPath $e.contenedora) "comprobar no debía borrar nada"
            # El original cambia después de copiar: borrarlo perdería ese cambio.
            $fechaDelOriginal = (Get-Item -LiteralPath (Join-Path $e.b "notas.md")).LastWriteTimeUtc
            Escribir-Archivo (Join-Path $e.b "notas.md") "cambio en el original después de copiar`n"
            $negado = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $registro, "-Aplicar")
            Exigir ($negado.codigo -ne 0 -and $negado.texto -match "NO SE BORRA") "con el original cambiado debía negarse: $($negado.texto)"
            Exigir (Test-Path -LiteralPath (Join-Path $e.b "notas.md")) "no debía haberse borrado nada"
            # Se deshace el cambio y ahora sí.
            Escribir-Archivo (Join-Path $e.b "notas.md") ("Kit: {0}`n" -f (Join-Path $e.contenedora "Kit"))
            # También la fecha: la verificación compara tamaño, fecha, atributos y contenido.
            (Get-Item -LiteralPath (Join-Path $e.b "notas.md")).LastWriteTimeUtc = $fechaDelOriginal
            $borrado = Ejecutar-Paso @("-KitRaiz", $kit, "-BorrarOriginal", $registro, "-Aplicar")
        } finally { Restaurar-Usuario }
        Exigir ($borrado.codigo -eq 0 -and $borrado.texto -match "ORIGINAL BORRADO") "el borrado verificado debía terminar bien: $($borrado.texto)"
        Exigir (-not (Test-Path -LiteralPath $e.contenedora)) "el original debía haberse borrado"
        foreach ($nombre in @("Kit", "Proyecto A", "Proyecto B")) { Exigir (Test-Path -LiteralPath (Join-Path $e.raiz $nombre) -PathType Container) "$nombre debía quedar en el destino" }
    }

    Probar-Caso "El motor real copia, verifica y borra el original con carpetas con espacios, como lo hace la ventana" {
        $e = Nuevo-Escenario "motor"
        $nuevoPlan = { param($accion, $registro) @(Nuevo-PlanMantenimiento -Accion $accion -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde $e.contenedora -MoverHasta $e.raiz -MoverRegistro $registro -CarpetaDatos (Join-Path $e.base "datos")) }
        Usar-UsuarioFalso $e.casa
        try {
            $comprobacion = Ejecutar-PlanComoLaVentana -Plan (& $nuevoPlan "mover-comprobar" "") -Carpeta (Join-Path $e.base "ejecucion-1")
            Exigir ($comprobacion.codigo -eq 0 -and $comprobacion.resumen.resultado -eq "completo") "la comprobación por el motor debía salir bien: $($comprobacion.resumen.resultado) / $($comprobacion.salida -join ' | ')"
            Exigir (@($comprobacion.salida | Where-Object { $_ -like "LISTO_PARA_MOVER: SI*" }).Count -eq 1) "la ventana debía ver LISTO_PARA_MOVER: SI en los eventos: $($comprobacion.salida -join ' | ')"
            Exigir (@($comprobacion.salida | Where-Object { $_ -like "Modo copiar:*" }).Count -eq 1) "debía decir que copia: $($comprobacion.salida -join ' | ')"
            $mudanza = Ejecutar-PlanComoLaVentana -Plan (& $nuevoPlan "mover-aplicar" "") -Carpeta (Join-Path $e.base "ejecucion-2")
            Exigir ($mudanza.codigo -eq 0 -and $mudanza.resumen.resultado -eq "completo") "la mudanza por el motor debía salir bien: $($mudanza.resumen.resultado) / $($mudanza.salida -join ' | ')"
            Exigir (@($mudanza.salida | Where-Object { $_ -like "REGISTRO: *" }).Count -eq 1) "la ventana debía ver dónde queda el registro: $($mudanza.salida -join ' | ')"
            # La ventana descubre la mudanza leyendo su carpeta de registros: con -CarpetaDatos van en datos\mudanzas.
            $registro = (Get-ChildItem -LiteralPath (Join-Path $e.base "datos\mudanzas") -Directory | Sort-Object Name -Descending | Select-Object -First 1).FullName
            Exigir ((Test-Path -LiteralPath $e.contenedora) -and (Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto A"))) "tras copiar debían existir el original y la copia"
            # La ventana revisa las rutas de la mudanza que acaba de hacer: sin restos, y sin tratar el original como un proyecto más.
            $revision = Ejecutar-PlanComoLaVentana -Plan (& $nuevoPlan "mudanza-revisar" $registro) -Carpeta (Join-Path $e.base "ejecucion-revision")
            Exigir ($revision.codigo -eq 0 -and $revision.resumen.resultado -eq "completo") "la revision por el motor debia salir bien: $($revision.resumen.resultado) / $($revision.salida -join ' | ')"
            Exigir (@($revision.salida | Where-Object { $_ -like "REVISION_DE_RUTAS: SIN_RESTOS*" }).Count -eq 1) "la ventana debia ver REVISION_DE_RUTAS: SIN_RESTOS: $($revision.salida -join ' | ')"
            $borrado = Ejecutar-PlanComoLaVentana -Plan (& $nuevoPlan "mover-borrar" $registro) -Carpeta (Join-Path $e.base "ejecucion-3")
        } finally { Restaurar-Usuario }
        Exigir ($borrado.codigo -eq 0 -and $borrado.resumen.resultado -eq "completo") "el borrado por el motor debía salir bien: $($borrado.resumen.resultado) / $($borrado.salida -join ' | ')"
        Exigir (-not (Test-Path -LiteralPath $e.contenedora) -and (Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto A"))) "el original debía borrarse y la copia quedar"
    }

    Probar-Caso "Elegir qué se lleva: el plan lleva los nombres, la lista dice peso y estado de Git, y solo se copia lo elegido" {
        $e = Nuevo-Escenario "solo"
        $plan = { param($solo) (Nuevo-PlanMantenimiento -Accion "mover-aplicar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde "C:\origen" -MoverHasta "C:\destino" -MoverSolo $solo)[0] }
        Exigir ((& $plan "Kit|Proyecto A").parametros.Solo -eq "Kit|Proyecto A") "el plan debía llevar los nombres elegidos"
        Exigir ($null -eq (& $plan "").parametros.PSObject.Properties["Solo"]) "sin elección no debía llevar -Solo (un parámetro vacío no se pasa)"
        Usar-UsuarioFalso $e.casa
        try {
            $lista = Obtener-ElementosDeMudanza -Python (Obtener-RutaPython) -KitRaiz $kit -Desde $e.contenedora -Hasta $e.raiz
            Exigir ($lista.Codigo -eq 0) "listar debía salir bien: $($lista.Texto)"
            $porNombre = @{}; foreach ($el in $lista.Elementos) { $porNombre[[string]$el.nombre] = $el }
            Exigir (($porNombre.Keys | Sort-Object) -join "," -eq "Kit,Proyecto A,Proyecto B") "debía listar los tres elementos: $($lista.Texto)"
            Exigir ($porNombre["Proyecto A"].git -eq "al dia" -or $porNombre["Proyecto A"].git -like "al d*a") "Proyecto A tiene Git y nada sin guardar: $($porNombre['Proyecto A'].git)"
            Exigir ($porNombre["Proyecto B"].git -eq "sin Git") "Proyecto B no tiene Git: $($porNombre['Proyecto B'].git)"
            Exigir ([double]$porNombre["Proyecto A"].bytes -gt 0) "debía decir cuánto pesa"
            $r = Ejecutar-Paso @("-KitRaiz", $kit, "-Desde", $e.contenedora, "-Hasta", $e.raiz, "-Solo", "Kit|Proyecto A", "-Aplicar")
        } finally { Restaurar-Usuario }
        Exigir ($r.codigo -eq 0 -and $r.texto -match "MUDANZA COMPLETA Y VERIFICADA") "copiar solo lo elegido debía salir bien: $($r.texto)"
        Exigir ((Test-Path -LiteralPath (Join-Path $e.raiz "Kit")) -and (Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto A"))) "lo elegido debía estar en el destino"
        Exigir (-not (Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto B"))) "lo que no se eligió no debía copiarse"
        Exigir (Test-Path -LiteralPath (Join-Path $e.contenedora "Proyecto B")) "lo que no se eligió debía seguir donde estaba"
        $notasDeB = [IO.File]::ReadAllText((Join-Path $e.b "notas.md"))
        Exigir ($notasDeB -eq ("Kit: {0}`n" -f (Join-Path $e.raiz "Kit"))) "lo que se queda debía apuntar al Kit en su lugar nuevo: $notasDeB"
    }

    Probar-Caso "El motor real copia solo lo elegido, con nombres con espacios" {
        $e = Nuevo-Escenario "motorsolo"
        $plan = @(Nuevo-PlanMantenimiento -Accion "mover-aplicar" -CarpetaPasos (Join-Path $instalador "pasos") -KitRaiz $kit -MoverDesde $e.contenedora -MoverHasta $e.raiz -MoverSolo "Proyecto A|Kit" -CarpetaDatos (Join-Path $e.base "datos"))
        Usar-UsuarioFalso $e.casa
        try { $mudanza = Ejecutar-PlanComoLaVentana -Plan $plan -Carpeta (Join-Path $e.base "ejecucion-solo") } finally { Restaurar-Usuario }
        Exigir ($mudanza.codigo -eq 0 -and $mudanza.resumen.resultado -eq "completo") "la mudanza por el motor debía salir bien: $($mudanza.resumen.resultado) / $($mudanza.salida -join ' | ')"
        Exigir ((Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto A")) -and -not (Test-Path -LiteralPath (Join-Path $e.raiz "Proyecto B"))) "debía copiar Proyecto A y no Proyecto B"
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
