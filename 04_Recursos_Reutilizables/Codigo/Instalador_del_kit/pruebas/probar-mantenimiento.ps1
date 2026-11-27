<#
.SINOPSIS
  Pruebas del mantenimiento: estado de Git del kit, configuración de Git, modelo predeterminado de Claude Code,
  comandos instalados (versión, otra copia, obsoletos), registro de lo instalado y los pasos 10 a 14.
  Usa repositorios Git y carpetas temporales, una configuración global de Git propia (GIT_CONFIG_GLOBAL) y una
  carpeta de datos propia: no toca nada del usuario. Correr en Windows PowerShell 5.1 y en PowerShell 7.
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

$interprete = Join-Path $PSHOME $(if ($PSVersionTable.PSEdition -eq "Core") { "pwsh.exe" } else { "powershell.exe" })
$kit = Obtener-RaizKit
$git = Buscar-Comando "git"
$resultados = [System.Collections.Generic.List[object]]::new()
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitMantenimientoPruebas " + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal -Force | Out-Null
$datosPrueba = Join-Path $temporal "datos"
$sinCodificar = New-Object System.Text.UTF8Encoding($false)
# Git del usuario fuera de la prueba: lo que se lea o se escriba va a este archivo.
$configuracionGlobalOriginal = $env:GIT_CONFIG_GLOBAL
$env:GIT_CONFIG_GLOBAL = Join-Path $temporal "gitconfig-prueba"
Set-Content -LiteralPath $env:GIT_CONFIG_GLOBAL -Value "" -Encoding ASCII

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
function Ejecutar-Git {
    # Git escribe avisos informativos por stderr; en Windows PowerShell 5.1 con «Stop» se volverían errores.
    param([string]$Carpeta, [string[]]$Argumentos)
    $anterior = $ErrorActionPreference; $ErrorActionPreference = "Continue"
    try { $salida = & $git -C $Carpeta -c user.name=prueba -c user.email=prueba@example.com -c core.autocrlf=false @Argumentos 2>&1 } finally { $ErrorActionPreference = $anterior }
    if ($LASTEXITCODE -ne 0) { throw "git $($Argumentos -join ' ') falló: $($salida -join ' ')" }
    return $salida
}
function Ejecutar-GitSuelto {
    param([string[]]$Argumentos)
    $anterior = $ErrorActionPreference; $ErrorActionPreference = "Continue"
    try { & $git @Argumentos 2>&1 | Out-Null } finally { $ErrorActionPreference = $anterior }
    if ($LASTEXITCODE -ne 0) { throw "git $($Argumentos -join ' ') falló" }
}
function Nuevo-ParRepositorios {
    # Un remoto simulado, una copia de trabajo y otra copia que sirve para dejar commits nuevos en el remoto.
    param([string]$Nombre)
    $base = Join-Path $temporal $Nombre
    New-Item -ItemType Directory -Path $base -Force | Out-Null
    $remoto = Join-Path $base "remoto.git"
    Ejecutar-GitSuelto @("init", "--quiet", "--bare", "-b", "main", $remoto)
    $trabajo = Join-Path $base "trabajo"
    Ejecutar-GitSuelto @("clone", "--quiet", $remoto, $trabajo)
    Set-Content -LiteralPath (Join-Path $trabajo "README.md") -Value "kit de prueba" -Encoding ASCII
    Ejecutar-Git $trabajo @("checkout", "-q", "-B", "main") | Out-Null
    Ejecutar-Git $trabajo @("add", ".") | Out-Null
    Ejecutar-Git $trabajo @("commit", "-q", "-m", "inicio") | Out-Null
    Ejecutar-Git $trabajo @("push", "-q", "-u", "origin", "main") | Out-Null
    Ejecutar-GitSuelto @("-C", $remoto, "symbolic-ref", "HEAD", "refs/heads/main")
    Ejecutar-GitSuelto @("-C", $trabajo, "remote", "set-head", "origin", "main")
    return [PSCustomObject]@{ remoto = $remoto; trabajo = $trabajo; base = $base }
}
function Agregar-CommitEnRemoto {
    param([object]$Par, [string]$Archivo)
    $otro = Join-Path $Par.base ("otro-" + [guid]::NewGuid().ToString("N").Substring(0, 6))
    Ejecutar-GitSuelto @("clone", "--quiet", $Par.remoto, $otro)
    Set-Content -LiteralPath (Join-Path $otro $Archivo) -Value "nuevo" -Encoding ASCII
    Ejecutar-Git $otro @("add", ".") | Out-Null
    Ejecutar-Git $otro @("commit", "-q", "-m", "cambio $Archivo") | Out-Null
    Ejecutar-Git $otro @("push", "-q", "origin", "main") | Out-Null
}
function Instalar-ComandosDePrueba {
    param([string]$Destino)
    $r = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-Destino", $Destino, "-CarpetaDatos", $datosPrueba)
    Exigir ($r.codigo -eq 0) "No se pudieron instalar los comandos de prueba: $($r.texto)"
}
function Escribir-Archivo { param([string]$Ruta, [string]$Texto) [IO.File]::WriteAllText($Ruta, $Texto, $sinCodificar) }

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

    Probar-Caso "Git del kit: rama principal, rama de trabajo, cambios sin confirmar y atraso" {
        $par = Nuevo-ParRepositorios "estado"
        $estado = Obtener-EstadoGitKit -Raiz $par.trabajo
        Exigir ($estado.disponible -and $estado.principal -and $estado.limpio -and $estado.atras -eq 0 -and $estado.adelante -eq 0) "Una copia al día debía verse sana: $($estado | ConvertTo-Json -Compress)"
        Exigir (@(Obtener-AvisosGitKit -Estado $estado).Count -eq 0) "Una copia sana no debe dar avisos"

        Set-Content -LiteralPath (Join-Path $par.trabajo "suelto.txt") -Value "x" -Encoding ASCII
        $sucio = Obtener-EstadoGitKit -Raiz $par.trabajo
        Exigir (-not $sucio.limpio -and $sucio.cambios -eq 1) "No detectó el archivo sin confirmar"
        Exigir ((@(Obtener-AvisosGitKit -Estado $sucio) -join " ") -match "sin confirmar") "No avisó de los cambios sin confirmar"
        Remove-Item -LiteralPath (Join-Path $par.trabajo "suelto.txt")

        Agregar-CommitEnRemoto $par "remoto.txt"
        $atrasado = Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar
        Exigir ($atrasado.atras -eq 1 -and $atrasado.adelante -eq 0) "Debía ir 1 commit detrás: atrás $($atrasado.atras), adelante $($atrasado.adelante)"
        Exigir ((@(Obtener-AvisosGitKit -Estado $atrasado) -join " ") -match "detrás") "No avisó del atraso"

        Ejecutar-Git $par.trabajo @("checkout", "-q", "-b", "instalador-etapa-9") | Out-Null
        $rama = Obtener-EstadoGitKit -Raiz $par.trabajo
        Exigir (-not $rama.principal -and $rama.rama -eq "instalador-etapa-9") "No detectó la rama de trabajo"
        Exigir ((@(Obtener-AvisosGitKit -Estado $rama) -join " ") -match "instalador-etapa-9") "El aviso no nombra la rama"

        # HEAD separado, como lo deja actions/checkout en el flujo de GitHub: antes caía con «null-valued expression».
        Ejecutar-Git $par.trabajo @("checkout", "-q", "--detach") | Out-Null
        $separado = Obtener-EstadoGitKit -Raiz $par.trabajo
        Exigir ($separado.disponible -and $separado.rama -eq "" -and -not $separado.principal) "Con HEAD separado debía leerse sin rama: $($separado | ConvertTo-Json -Compress)"
        Exigir ((@(Obtener-AvisosGitKit -Estado $separado) -join " ") -match "HEAD separado") "El aviso debía decir que no hay rama"
    }

    Probar-Caso "Git del kit: sin repositorio y sin Git se explica" {
        $sinRepo = Obtener-EstadoGitKit -Raiz $temporal
        Exigir (-not $sinRepo.disponible -and $sinRepo.motivo -match "no es un repositorio") "Sin repositorio debía explicarlo: $($sinRepo.motivo)"
        Exigir (@(Obtener-AvisosGitKit -Estado $sinRepo).Count -eq 0) "Sin repositorio no hay avisos de rama"
    }

    Probar-Caso "Configuración de Git: lee la global de prueba y el paso 01 fija core.quotepath solo con confirmación" {
        $vacia = Obtener-ConfiguracionGit
        Exigir ($vacia.disponible -and -not $vacia.nombre -and -not $vacia.correo -and $vacia.quotepath -eq "") "Con una configuración vacía no debía haber nada definido"
        $sin = Ejecutar-Paso "01-git.ps1" @("-CarpetaDatos", $datosPrueba, "-KitRaiz", $temporal)
        Exigir ($sin.codigo -eq 0 -and $sin.texto -match "identidad" -and $sin.texto -match "core.quotepath") "Sin confirmar y sin identidad debía avisar de ambas cosas: $($sin.texto)"
        Exigir ((Get-Content -LiteralPath $env:GIT_CONFIG_GLOBAL -Raw) -notmatch "quotepath") "Sin confirmación no debía escribir la configuración"
        $soloConfirmado = Ejecutar-Paso "01-git.ps1" @("-Confirmado", "-CarpetaDatos", $datosPrueba, "-KitRaiz", $temporal)
        Exigir ($soloConfirmado.codigo -eq 0 -and (Obtener-ConfiguracionGit).quotepath -ne "false") "Sin -FijarQuotepath no debía tocar core.quotepath: $($soloConfirmado.texto)"
        $con = Ejecutar-Paso "01-git.ps1" @("-Confirmado", "-FijarQuotepath", "-CarpetaDatos", $datosPrueba, "-KitRaiz", $temporal)
        Exigir ($con.codigo -eq 0) "El paso 01 confirmado falló: $($con.texto)"
        Exigir ((Obtener-ConfiguracionGit).quotepath -eq "false") "No fijó core.quotepath en false"
        Exigir ((Get-Content -LiteralPath $env:GIT_CONFIG_GLOBAL -Raw) -notmatch "name") "No debe escribir el nombre ni el correo de la persona"
        $otraVez = Ejecutar-Paso "01-git.ps1" @("-Confirmado", "-FijarQuotepath", "-CarpetaDatos", $datosPrueba, "-KitRaiz", $temporal)
        Exigir ($otraVez.texto -match "ya está en false") "La segunda vez debía reconocer que ya estaba"
        Exigir ($con.texto -notmatch "OMITIDO" -and $con.texto -match "antes") "Si el paso cambió core.quotepath no debe contarse como omitido y debe decir cómo estaba antes: $($con.texto)"
        Exigir ($otraVez.texto -match "OMITIDO: no hubo nada que cambiar") "Sin cambios el paso sí debe quedar omitido: $($otraVez.texto)"
        Exigir (@(Leer-RegistroInstalacion $datosPrueba).Count -eq 0) "Con Git ya instalado no se instaló nada: el registro debe seguir vacío"
    }

    Probar-Caso "Identidad de Git: la que ve el kit, global o propia del repositorio, y sin ninguna se avisa" {
        $par = Nuevo-ParRepositorios "identidad"
        $sinNinguna = Obtener-ConfiguracionGit -Raiz $par.trabajo
        Exigir (-not $sinNinguna.nombre -and -not $sinNinguna.correo) "Sin identidad global ni local no debía haber nada definido"
        Exigir ((@(Obtener-AvisosEquipo -ConfiguracionGit $sinNinguna) -join " ") -match "identidad") "Sin identidad debía avisar"
        Ejecutar-GitSuelto @("-C", $par.trabajo, "config", "--local", "user.name", "Persona de Prueba")
        Ejecutar-GitSuelto @("-C", $par.trabajo, "config", "--local", "user.email", "persona@example.com")
        $local = Obtener-ConfiguracionGit -Raiz $par.trabajo
        Exigir ($local.nombre -and $local.correo) "Con identidad propia del repositorio debía darla por definida"
        Exigir ((@(Obtener-AvisosEquipo -ConfiguracionGit $local) -join " ") -notmatch "identidad") "Con identidad propia no debe avisar de identidad"
        $global = Obtener-ConfiguracionGit
        Exigir (-not $global.nombre -and -not $global.correo) "Sin -Raiz debe leer solo la global, que está vacía"
    }

    Probar-Caso "Modelo predeterminado de Claude Code: settings.json, variable de entorno y avisos" {
        $ajustes = Join-Path $temporal "settings.json"
        Escribir-Archivo $ajustes '{ "model": "opus" }'
        $m = Obtener-ModeloPredeterminadoClaude -RutaConfiguracion $ajustes -VariableEntorno ""
        Exigir ($m.valor -eq "opus" -and $m.origen -eq "settings.json") "No leyó el modelo del archivo"
        Exigir (Probar-ModeloMasCapaz $m.valor) "opus debía contar como el más capaz"
        foreach ($valor in @("opus[1m]", "fable", "claude-opus-5-5", "best")) { Exigir (Probar-ModeloMasCapaz $valor) "$valor debía contar como el más capaz" }
        foreach ($valor in @("sonnet", "haiku", "sonnet[1m]", "default")) { Exigir (-not (Probar-ModeloMasCapaz $valor)) "$valor no debía contar como el más capaz" }
        Exigir ((@(Obtener-AvisosEquipo -Modelo $m) -join " ") -match "/model sonnet") "El aviso no dice cómo volver al intermedio"
        Escribir-Archivo $ajustes '{ "model": "sonnet" }'
        Exigir (@(Obtener-AvisosEquipo -Modelo (Obtener-ModeloPredeterminadoClaude -RutaConfiguracion $ajustes -VariableEntorno "")).Count -eq 0) "Con sonnet no debe haber aviso"
        $conVariable = Obtener-ModeloPredeterminadoClaude -RutaConfiguracion $ajustes -VariableEntorno "opus"
        Exigir ($conVariable.valor -eq "opus" -and $conVariable.origen -eq "ANTHROPIC_MODEL") "La variable ANTHROPIC_MODEL debe prevalecer sobre el archivo"
        Escribir-Archivo $ajustes "esto no es json"
        Exigir ((Obtener-ModeloPredeterminadoClaude -RutaConfiguracion $ajustes -VariableEntorno "").valor -eq "") "Un archivo ilegible debe dar valor vacío, no un error"
        Exigir ((Obtener-ModeloPredeterminadoClaude -RutaConfiguracion (Join-Path $temporal "no-existe.json") -VariableEntorno "").valor -eq "") "Sin archivo debe dar valor vacío"
    }

    Probar-Caso "Registro de lo instalado: crea, acumula y lo que no se instaló no entra" {
        $datos = Join-Path $temporal "datos-registro"
        Exigir (@(Leer-RegistroInstalacion $datos).Count -eq 0) "Sin archivo el registro debe estar vacío"
        Registrar-Instalacion -Que "Cosa A" -Via "winget A.A" -Detalle "C:\a" -CarpetaDatos $datos
        Registrar-Instalacion -Que "Cosa B" -Via "pymanager" -CarpetaDatos $datos
        $lista = @(Leer-RegistroInstalacion $datos)
        Exigir ($lista.Count -eq 2 -and $lista[0].que -eq "Cosa A" -and $lista[1].via -eq "pymanager") "El registro no acumuló las dos entradas"
        $antes = @(Leer-RegistroInstalacion $datos).Count
        $null = @(Instalar-ConWinget -Nombre "Git" -IdPaquete "Git.Git" -Comando "git" -CarpetaDatos $datos 6>&1)
        $null = @(Instalar-ConWinget -Nombre "Falsa" -IdPaquete "Falsa.Falsa" -Comando "comando-que-no-existe-xyz" -Simular -CarpetaDatos $datos 6>&1)
        $null = @(Instalar-ConWinget -Nombre "Falsa" -IdPaquete "Falsa.Falsa" -Comando "comando-que-no-existe-xyz" -CarpetaDatos $datos 6>&1)
        Exigir (@(Leer-RegistroInstalacion $datos).Count -eq $antes) "Omitir, simular o no confirmar no deben registrar nada"
    }

    Probar-Caso "Comandos instalados: al día, atrasado, sin versión, otra copia y obsoleto" {
        $destino = Join-Path $temporal "comandos-estados"
        Instalar-ComandosDePrueba $destino
        $todos = @(Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino $destino)
        Exigir ($todos.Count -eq 11 -and @($todos | Where-Object { $_.estado -ne "al día" }).Count -eq 0) "Recién instalados, los once debían estar al día: $(($todos | ForEach-Object { $_.nombre + '=' + $_.estado }) -join ' ')"
        Exigir ((Normalizar-RutaKit $todos[0].raiz) -eq (Normalizar-RutaKit $kit)) "La raíz leída del comando no es la de este kit: $($todos[0].raiz)"

        $retomar = Join-Path $destino "kit-retomar\SKILL.md"
        $original = Get-Content -LiteralPath $retomar -Raw -Encoding UTF8
        Escribir-Archivo $retomar ($original -replace "kit-universal:version [^ >]+ -->", "kit-universal:version 0.0.1 -->")
        Exigir ((Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino $destino | Where-Object nombre -eq "kit-retomar").estado -eq "atrasado") "No detectó la versión atrasada"
        Escribir-Archivo $retomar ($original -replace "<!-- kit-universal:version [^ >]+ -->\r?\n", "")
        Exigir ((Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino $destino | Where-Object nombre -eq "kit-retomar").estado -eq "sin versión") "No detectó la falta de versión"
        $rutaKit = $kit.Replace("\", "/")
        Escribir-Archivo $retomar $original.Replace($rutaKit, "C:/Otro Equipo/KitUniversal")
        $otra = Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino $destino | Where-Object nombre -eq "kit-retomar"
        Exigir ($otra.estado -eq "otra copia" -and $otra.raiz -eq "C:/Otro Equipo/KitUniversal") "No detectó que apunta a otra copia: $($otra.estado) $($otra.raiz)"
        Escribir-Archivo $retomar $original.Replace($rutaKit, $rutaKit.ToUpperInvariant())
        Exigir ((Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino $destino | Where-Object nombre -eq "kit-retomar").estado -eq "al día") "Mayúsculas en la ruta no deben contar como otra copia"
        Escribir-Archivo $retomar $original

        New-Item -ItemType Directory -Path (Join-Path $destino "kit-ya-no-existe") -Force | Out-Null
        Escribir-Archivo (Join-Path $destino "kit-ya-no-existe\SKILL.md") ($script:MarcaKit + "`n<!-- kit-universal:version 3.3.2 -->`nviejo")
        New-Item -ItemType Directory -Path (Join-Path $destino "otra-skill-ajena") -Force | Out-Null
        Escribir-Archivo (Join-Path $destino "otra-skill-ajena\SKILL.md") "skill de otra persona, sin la marca"
        $conObsoleto = @(Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino $destino)
        Exigir (($conObsoleto | Where-Object nombre -eq "kit-ya-no-existe").estado -eq "obsoleto") "No detectó el comando obsoleto"
        Exigir (@($conObsoleto | Where-Object nombre -eq "otra-skill-ajena").Count -eq 0) "Una skill ajena, sin la marca, no debe aparecer"
        Exigir (@(Obtener-ComandosInstalados -Raiz $kit -Aplicacion "claude-code" -Destino (Join-Path $temporal "no-existe")).Count -eq 0) "Una carpeta inexistente debe dar lista vacía"
    }

    Probar-Caso "Paso 05: un comando que apunta a otra copia del kit no se da por bueno" {
        $destino = Join-Path $temporal "comandos-otra-copia"
        Instalar-ComandosDePrueba $destino
        Exigir ((Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)).codigo -eq 0) "Recién instalado debía aprobar"
        $archivo = Join-Path $destino "kit-cierre\SKILL.md"
        Escribir-Archivo $archivo ((Get-Content -LiteralPath $archivo -Raw -Encoding UTF8).Replace($kit.Replace("\", "/"), "C:/Otro Equipo/KitUniversal"))
        $r = Ejecutar-Paso "05-verificacion-final.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino)
        Exigir ($r.codigo -eq 1 -and $r.texto -match "otra copia del kit" -and $r.texto -match "kit-cierre") "Debía fallar nombrando kit-cierre y la otra copia: $($r.texto)"
    }

    Probar-Caso "Paso 04: registra lo que instaló, y la simulación no registra nada" {
        $datos = Join-Path $temporal "datos-04"
        $destino = Join-Path $temporal "comandos-registro"
        $simulado = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino, "-CarpetaDatos", $datos, "-Simular")
        Exigir ($simulado.codigo -eq 0 -and @(Leer-RegistroInstalacion $datos).Count -eq 0) "La simulación no debe registrar"
        $real = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino, "-CarpetaDatos", $datos)
        Exigir ($real.codigo -eq 0) "La instalación falló: $($real.texto)"
        $lista = @(Leer-RegistroInstalacion $datos)
        Exigir ($lista.Count -eq 1 -and $lista[0].que -match "claude-code" -and $lista[0].detalle -match [regex]::Escape((Obtener-VersionKit -Raiz $kit))) "No registró los comandos con su versión: $($lista | ConvertTo-Json -Compress)"
        Exigir ($real.texto -match "Aplicación: claude-code" -and $real.texto -notmatch "├|Ã") "Las tildes de la salida de instalar.py se leyeron mal: $($real.texto)"
        Exigir ($real.texto -match "Python: " -and $real.texto -match "antes: 0" -and $real.texto -match "después: 11") "El log debía decir el Python usado y cuántos comandos había antes y después: $($real.texto)"
    }

    Probar-Caso "Paso 04: avisa si se fuerza un destino común de pruebas" {
        $destino = Join-Path $temporal "comandos-compartidos"
        $r = Ejecutar-Paso "04-instalar-comandos.ps1" @("-Aplicaciones", "codex,opencode", "-Destino", $destino, "-CarpetaDatos", (Join-Path $temporal "datos-compartidos"))
        Exigir ($r.codigo -eq 0 -and $r.texto -match "AVISO: opencode comparte la carpeta con codex") "Debía avisar que la carpeta se comparte: $($r.texto)"
    }

    Probar-Caso "Paso 10: informa las versiones y falla si algo no está al día" {
        $destino = Join-Path $temporal "comandos-versiones"
        Instalar-ComandosDePrueba $destino
        $ok = Ejecutar-Paso "10-versiones.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino, "-CarpetaDatos", $datosPrueba)
        Exigir ($ok.codigo -eq 0 -and $ok.texto -match "kit-retomar" -and $ok.texto -match "al d") "Debía informar los once al día: $($ok.texto)"
        $archivo = Join-Path $destino "kit-informe\SKILL.md"
        Escribir-Archivo $archivo ((Get-Content -LiteralPath $archivo -Raw -Encoding UTF8) -replace "kit-universal:version [^ >]+ -->", "kit-universal:version 0.0.1 -->")
        $viejo = Ejecutar-Paso "10-versiones.ps1" @("-Aplicaciones", "claude-code", "-Destino", $destino, "-CarpetaDatos", $datosPrueba)
        Exigir ($viejo.codigo -eq 1 -and $viejo.texto -match "kit-informe" -and $viejo.texto -match "atrasado") "Debía fallar por kit-informe atrasado: $($viejo.texto)"
        Exigir ((Ejecutar-Paso "10-versiones.ps1").codigo -eq 0) "Sin aplicaciones debe omitir"
        Exigir ((Ejecutar-Paso "10-versiones.ps1" @("-Aplicaciones", "emacs")).codigo -eq 1) "Una aplicación desconocida debe fallar"
    }

    Probar-Caso "Pasos 11 y 12: no borran sin confirmación, simulan, y solo retiran lo del kit" {
        $destino = Join-Path $temporal "comandos-retiro"
        Instalar-ComandosDePrueba $destino
        New-Item -ItemType Directory -Path (Join-Path $destino "kit-ya-no-existe") -Force | Out-Null
        Escribir-Archivo (Join-Path $destino "kit-ya-no-existe\SKILL.md") ($script:MarcaKit + "`n<!-- kit-universal:version 3.3.2 -->`nviejo")
        New-Item -ItemType Directory -Path (Join-Path $destino "skill-ajena") -Force | Out-Null
        Escribir-Archivo (Join-Path $destino "skill-ajena\SKILL.md") "ajena, sin la marca"
        $args11 = @("-Aplicaciones", "claude-code", "-Destino", $destino)

        $sin = Ejecutar-Paso "11-retirar-obsoletos.ps1" $args11
        Exigir ($sin.codigo -eq 1 -and $sin.texto -match "CONFIRMACI" -and (Test-Path (Join-Path $destino "kit-ya-no-existe"))) "Sin confirmación no debía borrar: $($sin.texto)"
        $sim = Ejecutar-Paso "11-retirar-obsoletos.ps1" ($args11 + "-Simular")
        Exigir ($sim.codigo -eq 0 -and (Test-Path (Join-Path $destino "kit-ya-no-existe"))) "La simulación no debía borrar: $($sim.texto)"
        $con = Ejecutar-Paso "11-retirar-obsoletos.ps1" ($args11 + "-Confirmado")
        Exigir ($con.codigo -eq 0 -and -not (Test-Path (Join-Path $destino "kit-ya-no-existe"))) "Confirmado debía retirar el obsoleto: $($con.texto)"
        Exigir ((Test-Path (Join-Path $destino "kit-retomar\SKILL.md")) -and (Test-Path (Join-Path $destino "skill-ajena\SKILL.md"))) "Retirar obsoletos dejó de lado un comando vigente o ajeno"

        $sin12 = Ejecutar-Paso "12-desinstalar-comandos.ps1" $args11
        Exigir ($sin12.codigo -eq 1 -and $sin12.texto -match "CONFIRMACI" -and (Test-Path (Join-Path $destino "kit-retomar"))) "Desinstalar sin confirmación no debía borrar"
        Exigir ((Ejecutar-Paso "12-desinstalar-comandos.ps1" ($args11 + "-Simular")).codigo -eq 0 -and (Test-Path (Join-Path $destino "kit-retomar"))) "La simulación de desinstalar no debía borrar"
        $con12 = Ejecutar-Paso "12-desinstalar-comandos.ps1" ($args11 + "-Confirmado")
        Exigir ($con12.codigo -eq 0) "Desinstalar confirmado falló: $($con12.texto)"
        Exigir (-not (Test-Path (Join-Path $destino "kit-retomar")) -and -not (Test-Path (Join-Path $destino "kit-cierre"))) "Quedaron comandos del kit"
        Exigir (Test-Path (Join-Path $destino "skill-ajena\SKILL.md")) "Desinstalar borró una skill ajena"
    }

    Probar-Caso "Paso 13: vista previa, actualización y todas las razones para no actualizar" {
        $par = Nuevo-ParRepositorios "actualizar"
        $raiz = @("-KitRaiz", $par.trabajo)
        $alDia = Ejecutar-Paso "13-actualizar-kit.ps1" $raiz
        Exigir ($alDia.codigo -eq 0 -and $alDia.texto -match "al día") "Una copia al día debía decirlo: $($alDia.texto)"

        Agregar-CommitEnRemoto $par "uno.txt"
        $vista = Ejecutar-Paso "13-actualizar-kit.ps1" $raiz
        Exigir ($vista.codigo -eq 0 -and $vista.texto -match "VISTA PREVIA" -and $vista.texto -match "cambio uno.txt") "La vista previa debía listar el commit nuevo: $($vista.texto)"
        Exigir (-not (Test-Path (Join-Path $par.trabajo "uno.txt"))) "La vista previa no debe traer los archivos"

        Set-Content -LiteralPath (Join-Path $par.trabajo "suelto.txt") -Value "x" -Encoding ASCII
        $sucio = Ejecutar-Paso "13-actualizar-kit.ps1" ($raiz + "-Confirmado")
        Exigir ($sucio.codigo -eq 1 -and $sucio.texto -match "sin confirmar" -and -not (Test-Path (Join-Path $par.trabajo "uno.txt"))) "Con cambios sin confirmar no debía actualizar: $($sucio.texto)"
        Remove-Item -LiteralPath (Join-Path $par.trabajo "suelto.txt")

        Ejecutar-Git $par.trabajo @("checkout", "-q", "-b", "trabajo-propio") | Out-Null
        $otraRama = Ejecutar-Paso "13-actualizar-kit.ps1" ($raiz + "-Confirmado")
        Exigir ($otraRama.codigo -eq 1 -and $otraRama.texto -match "trabajo-propio" -and -not (Test-Path (Join-Path $par.trabajo "uno.txt"))) "En otra rama no debía actualizar: $($otraRama.texto)"
        Ejecutar-Git $par.trabajo @("checkout", "-q", "main") | Out-Null

        $actualiza = Ejecutar-Paso "13-actualizar-kit.ps1" ($raiz + "-Confirmado")
        Exigir ($actualiza.codigo -eq 0 -and (Test-Path (Join-Path $par.trabajo "uno.txt"))) "Debía traer el commit nuevo: $($actualiza.texto)"

        Set-Content -LiteralPath (Join-Path $par.trabajo "propio.txt") -Value "mio" -Encoding ASCII
        Ejecutar-Git $par.trabajo @("add", ".") | Out-Null
        Ejecutar-Git $par.trabajo @("commit", "-q", "-m", "propio") | Out-Null
        Agregar-CommitEnRemoto $par "dos.txt"
        $adelante = Ejecutar-Paso "13-actualizar-kit.ps1" ($raiz + "-Confirmado")
        Exigir ($adelante.codigo -eq 1 -and $adelante.texto -match "commit\(s\) que el remoto no tiene" -and -not (Test-Path (Join-Path $par.trabajo "dos.txt"))) "Con commits propios no debía actualizar: $($adelante.texto)"

        $sinRepo = Ejecutar-Paso "13-actualizar-kit.ps1" @("-KitRaiz", $temporal, "-Confirmado")
        Exigir ($sinRepo.codigo -eq 1 -and $sinRepo.texto -match "no es un repositorio") "Sin repositorio debía fallar explicándolo: $($sinRepo.texto)"
    }

    Probar-Caso "Paso 13 con etiquetas (DK-051): solo se instala hasta la última versión publicada, no hasta la punta de main" {
        function Agregar-CommitEnRemotoConEtiqueta {
            param([object]$Par, [string]$Archivo, [string]$Etiqueta)
            $otro = Join-Path $Par.base ("otro-" + [guid]::NewGuid().ToString("N").Substring(0, 6))
            Ejecutar-GitSuelto @("clone", "--quiet", $Par.remoto, $otro)
            Set-Content -LiteralPath (Join-Path $otro $Archivo) -Value "nuevo" -Encoding ASCII
            Ejecutar-Git $otro @("add", ".") | Out-Null
            Ejecutar-Git $otro @("commit", "-q", "-m", "cambio $Archivo") | Out-Null
            if ($Etiqueta) { Ejecutar-Git $otro @("tag", "-a", $Etiqueta, "-m", $Etiqueta) | Out-Null }
            Ejecutar-Git $otro @("push", "-q", "origin", "main") | Out-Null
            if ($Etiqueta) { Ejecutar-Git $otro @("push", "-q", "origin", $Etiqueta) | Out-Null }
        }
        $par = Nuevo-ParRepositorios "etiquetas"
        $raiz = @("-KitRaiz", $par.trabajo)
        # Una versión publicada (v1.0.0) y trabajo posterior en main sin publicar.
        Agregar-CommitEnRemotoConEtiqueta $par "publicada.txt" "v1.0.0"
        Agregar-CommitEnRemotoConEtiqueta $par "sin-publicar.txt" ""
        $estado = Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar
        Exigir ($estado.etiqueta -eq "v1.0.0" -and $estado.atras -eq 1) "Debía medir el atraso hasta v1.0.0 (1 commit) y no hasta la punta (2): etiqueta=$($estado.etiqueta) atras=$($estado.atras)"
        $vista = Ejecutar-Paso "13-actualizar-kit.ps1" $raiz
        Exigir ($vista.codigo -eq 0 -and $vista.texto -match "v1\.0\.0" -and $vista.texto -match "cambio publicada.txt" -and $vista.texto -notmatch "cambio sin-publicar.txt") "La vista previa debía listar solo lo publicado: $($vista.texto)"
        $actualiza = Ejecutar-Paso "13-actualizar-kit.ps1" ($raiz + "-Confirmado")
        Exigir ($actualiza.codigo -eq 0 -and (Test-Path (Join-Path $par.trabajo "publicada.txt")) -and -not (Test-Path (Join-Path $par.trabajo "sin-publicar.txt"))) "Debía traer lo publicado y dejar lo posterior: $($actualiza.texto)"
        $despues = Ejecutar-Paso "13-actualizar-kit.ps1" $raiz
        Exigir ($despues.codigo -eq 0 -and $despues.texto -match "al día" -and $despues.texto -match "v1\.0\.0") "Con la última versión publicada ya puesta debía decir que está al día: $($despues.texto)"
        # Una versión nueva con su etiqueta: ahora sí trae también lo que había quedado sin publicar, hasta ella.
        Agregar-CommitEnRemotoConEtiqueta $par "nueva.txt" "v1.0.1"
        $r2 = Ejecutar-Paso "13-actualizar-kit.ps1" ($raiz + "-Confirmado")
        Exigir ($r2.codigo -eq 0 -and (Test-Path (Join-Path $par.trabajo "nueva.txt")) -and (Test-Path (Join-Path $par.trabajo "sin-publicar.txt"))) "Debía llegar hasta v1.0.1: $($r2.texto)"
        # El orden de las etiquetas es por versión y no por texto: v1.0.10 es posterior a v1.0.9.
        Agregar-CommitEnRemotoConEtiqueta $par "nueve.txt" "v1.0.9"
        Agregar-CommitEnRemotoConEtiqueta $par "diez.txt" "v1.0.10"
        Exigir ((Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar).etiqueta -eq "v1.0.10") "La última etiqueta debía ser v1.0.10"
    }

    Probar-Caso "Paso 14: exporta el diagnóstico y oculta los secretos" {
        $datos = Join-Path $temporal "datos-diagnostico"
        Registrar-Instalacion -Que "Cosa con secreto" -Via "prueba" -Detalle "token=ghp_abcdefghijklmnop1234567890 y password=hunter2" -CarpetaDatos $datos
        $r = Ejecutar-Paso "14-exportar-diagnostico.ps1" @("-CarpetaDatos", $datos)
        Exigir ($r.codigo -eq 0 -and $r.texto -match "Diagn") "El export falló: $($r.texto)"
        $archivo = @(Get-ChildItem -LiteralPath (Join-Path $datos "diagnosticos") -Filter "diagnostico-*.txt")
        Exigir ($archivo.Count -eq 1) "Debía dejar un archivo de diagnóstico"
        $texto = Get-Content -LiteralPath $archivo[0].FullName -Raw -Encoding UTF8
        Exigir ($texto -notmatch "ghp_abcdefghijklmnop" -and $texto -notmatch "hunter2") "El diagnóstico dejó pasar un secreto"
        Exigir ($texto -match "REDACTADO") "No marcó lo que ocultó"
        Exigir ($texto -match "Kit: " -and $texto -match "Comandos instalados" -and $texto -match "Registro de lo que instal" -and $texto -match "Cosa con secreto") "Faltan secciones del diagnóstico"
        Exigir ($texto -notmatch "prueba@example.com") "No debe incluir correos"
    }

    Probar-Caso "Paso 00: deja en el JSON el estado de Git del kit, la configuración de Git y el modelo" {
        Set-Content -LiteralPath $env:GIT_CONFIG_GLOBAL -Value "" -Encoding ASCII
        $salida = Join-Path $temporal "equipo.json"
        $r = Ejecutar-Paso "00-verificar-equipo.ps1" @("-RutaResultado", $salida)
        Exigir ($r.codigo -eq 0) "El paso 00 falló: $($r.texto)"
        $json = Get-Content -LiteralPath $salida -Raw -Encoding UTF8 | ConvertFrom-Json
        Exigir ($null -ne $json.kit.git -and $null -ne $json.configuracionGit -and $json.PSObject.Properties["modeloClaude"]) "Faltan campos nuevos en equipo.json"
        Exigir ($r.texto -match "core.quotepath") "El paso 00 debía avisar de core.quotepath con la configuración de prueba"
        $avisos = @(Obtener-AvisosEquipo -AvisosKit @($json.kit.avisos) -ConfiguracionGit $json.configuracionGit -Modelo $json.modeloClaude)
        Exigir ($avisos.Count -ge 1) "La ventana debía poder armar los mismos avisos desde el JSON: $($avisos -join ' | ')"
    }

    Probar-Caso "Paso 01c y consulta a GitHub: acceso, sin remoto, sin Git, remoto inalcanzable y ruta con espacios" {
        $par = Nuevo-ParRepositorios "acceso github"
        $raiz = @("-KitRaiz", $par.trabajo, "-SinSesion")
        $ok = Ejecutar-Paso "01c-acceso-github.ps1" $raiz
        Exigir ($ok.codigo -eq 0 -and $ok.texto -match "OK: hay acceso") "Con remoto alcanzable debía dar OK: $($ok.texto)"
        $estado = Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar
        Exigir ($estado.acceso -eq "ok") "El estado debía decir acceso ok: $($estado.acceso)"
        Agregar-CommitEnRemoto $par "tres.txt"
        $atrasado = Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar
        Exigir ($atrasado.acceso -eq "ok" -and $atrasado.atras -eq 1) "La consulta debía contar el commit nuevo del remoto: atras=$($atrasado.atras)"
        Exigir (-not (Test-Path (Join-Path $par.trabajo "tres.txt"))) "Consultar no debe cambiar los archivos del kit"
        $sinConsulta = Obtener-EstadoGitKit -Raiz $par.trabajo
        Exigir ($sinConsulta.acceso -eq "") "Sin -Buscar no se consulta nada"
        Ejecutar-Git $par.trabajo @("remote", "set-url", "origin", (Join-Path $par.trabajo "..\no-existe.git")) | Out-Null
        $inalcanzable = Ejecutar-Paso "01c-acceso-github.ps1" $raiz
        Exigir ($inalcanzable.codigo -eq 1 -and $inalcanzable.texto -match "no se pudo consultar") "Un remoto inalcanzable debía fallar sin colgarse: $($inalcanzable.texto)"
        $sinRed = Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar
        Exigir ($sinRed.acceso -eq "sin-red" -and $null -eq $sinRed.atras) "Sin consulta no debe haber un atraso aparentemente vigente"
        $noActualiza = Ejecutar-Paso "13-actualizar-kit.ps1" @("-KitRaiz", $par.trabajo, "-Confirmado")
        Exigir ($noActualiza.codigo -eq 1 -and $noActualiza.texto -match "NO SE ACTUALIZA" -and $noActualiza.texto -notmatch "ya está al día") "Sin acceso al remoto no se puede declarar al día: $($noActualiza.texto)"
        Ejecutar-Git $par.trabajo @("remote", "remove", "origin") | Out-Null
        $sinRemoto = Ejecutar-Paso "01c-acceso-github.ps1" $raiz
        Exigir ($sinRemoto.codigo -eq 1 -and $sinRemoto.texto -match "no tiene el remoto") "Sin remoto debía decirlo: $($sinRemoto.texto)"
        Exigir ((Obtener-EstadoGitKit -Raiz $par.trabajo -Buscar).acceso -eq "sin-remoto") "Sin remoto debía clasificarse sin-remoto"
        $sinGit = Ejecutar-Paso "01c-acceso-github.ps1" @("-KitRaiz", $temporal, "-SinSesion")
        Exigir ($sinGit.codigo -eq 1 -and $sinGit.texto -match "no tiene Git") "Una copia sin Git debía explicar que no se actualiza: $($sinGit.texto)"
        Exigir ((Clasificar-AccesoGit -Texto "remote: Repository not found.") -eq "sin-acceso") "Repository not found es falta de acceso"
        Exigir ((Clasificar-AccesoGit -Texto "fatal: could not read Username for 'https://github.com': terminal prompts disabled") -eq "sin-acceso") "Pedir usuario es falta de acceso"
        Exigir ((Clasificar-AccesoGit -Texto "Could not resolve host: github.com") -eq "sin-red") "Un host sin resolver es falta de red"
        $avisos = @(Obtener-AvisosGitKit -Estado ([PSCustomObject]@{ disponible = $true; principal = $true; limpio = $true; atras = 0; cambios = 0; rama = "main"; nombrePrincipal = "main"; acceso = "sin-acceso" }))
        Exigir (($avisos -join " ") -match "Conectar con GitHub") "El aviso de falta de acceso debía indicar cómo conectar"
        $espera = Invocar-GitConTope -Git (Buscar-Comando "git") -Raiz $par.trabajo -Argumentos @("--version") -Segundos 10
        Exigir ($espera.Codigo -eq 0 -and $espera.Salida -match "git version") "Invocar-GitConTope no devolvió la salida: $($espera.Error)"
    }

    Probar-Caso "Paso 13: rechaza estados de acceso no comprobado antes de comparar o actualizar" {
        # Script real con su frontera de consulta simulada: no usa red ni credenciales del usuario.
        $copia = Join-Path $temporal "actualizador-acceso"
        New-Item -ItemType Directory -Path (Join-Path $copia "pasos") -Force | Out-Null
        New-Item -ItemType Directory -Path (Join-Path $copia "modulos") -Force | Out-Null
        $paso = Join-Path $copia "pasos\13-actualizar-kit.ps1"
        Copy-Item -LiteralPath (Join-Path $instalador "pasos\13-actualizar-kit.ps1") -Destination $paso
        Escribir-Archivo (Join-Path $copia "modulos\comun.ps1") "# Sin dependencias externas."
        Escribir-Archivo (Join-Path $copia "modulos\mantenimiento.ps1") @'
function Obtener-EstadoGitKit {
    param([string]$Raiz, [switch]$Buscar)
    [PSCustomObject]@{ disponible = $true; principal = $true; limpio = $true; remoto = $true;
        rama = "main"; nombrePrincipal = "main"; acceso = (Get-Content -LiteralPath (Join-Path $PSScriptRoot "acceso.txt"));
        detalleAcceso = "consulta fallida de prueba"; atras = 0; adelante = 0; etiqueta = "v1.0.0" }
}
'@
        foreach ($acceso in @("sin-acceso", "sin-red", "sin-remoto", "")) {
            Escribir-Archivo (Join-Path $copia "modulos\acceso.txt") $acceso
            $salida = & $interprete -NoProfile -ExecutionPolicy Bypass -File $paso -KitRaiz $copia -Confirmado 2>&1
            $codigo = $LASTEXITCODE
            $texto = @($salida) -join "`n"
            Exigir ($codigo -eq 1 -and $texto -match "NO SE ACTUALIZA" -and $texto -notmatch "ya está al día") "El acceso '$acceso' no debía permitir actualizar: $texto"
        }
    }

    Probar-Caso "Plan de mantenimiento: cada acción, y solo las que cambian archivos llevan confirmación" {
        $pasos = Join-Path $instalador "pasos"
        $p = { param($accion, $confirmado) @(Nuevo-PlanMantenimiento -Accion $accion -CarpetaPasos $pasos -Aplicaciones @("claude-code") -Confirmado $confirmado -KitRaiz $kit) }
        Exigir ((& $p "versiones" $true)[0].id -eq "10") "versiones va al paso 10"
        $reinstalar = & $p "reinstalar" $true
        Exigir ((($reinstalar | ForEach-Object { $_.id }) -join ",") -eq "04,05" -and ($reinstalar[1].dependencias -join ",") -eq "04") "reinstalar es 04 y después 05"
        foreach ($par in @(@("retirar-obsoletos", "11"), @("desinstalar", "12"))) {
            $con = (& $p $par[0] $true)[0]; $sin = (& $p $par[0] $false)[0]
            Exigir ($con.id -eq $par[1] -and $con.parametros.Confirmado -and $null -eq $sin.parametros.PSObject.Properties["Confirmado"]) "$($par[0]): la confirmación debe llegar solo cuando la dio la persona"
        }
        Exigir ($null -eq (& $p "ver-cambios" $true)[0].parametros.PSObject.Properties["Confirmado"]) "Ver los cambios nunca lleva confirmación"
        Exigir ((& $p "actualizar-kit" $true)[0].parametros.Confirmado) "Actualizar el kit confirmado debe llevar la confirmación"
        $actualizar = & $p "actualizar-kit" $true
        Exigir ((($actualizar | ForEach-Object { $_.id }) -join ",") -eq "13,04,05" -and ($actualizar[1].dependencias -join ",") -eq "13") "Actualizar el kit confirmado es 13, y después reinstalar los comandos (04 y 05)"
        Exigir (@(& $p "actualizar-kit" $false).Count -eq 1) "Sin confirmación no se reinstala nada"
        Exigir ((& $p "conectar-github" $false)[0].id -eq "01c") "conectar-github va al paso 01c"
        Exigir ((& $p "exportar-diagnostico" $false)[0].id -eq "14") "exportar va al paso 14"
        $fallo = $false; try { & $p "formatear-todo" $true | Out-Null } catch { $fallo = $true }
        Exigir $fallo "Una acción desconocida debía rechazarse"
    }
} finally {
    $env:GIT_CONFIG_GLOBAL = $configuracionGlobalOriginal
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Mantenimiento del instalador ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-mantenimiento-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Mantenimiento del instalador: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitMantenimientoPruebas ", [StringComparison]::OrdinalIgnoreCase)) {
        # Los objetos de Git son de solo lectura.
        Get-ChildItem -LiteralPath $temporal -Recurse -Force -File -ErrorAction SilentlyContinue | ForEach-Object { try { $_.Attributes = "Normal" } catch { $null = $_ } }
        Remove-Item -LiteralPath $temporal -Recurse -Force -ErrorAction SilentlyContinue
    }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
