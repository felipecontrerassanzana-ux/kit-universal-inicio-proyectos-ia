<#
.SINOPSIS
  Paso 00. Diagnostica el equipo sin cambiar nada: Windows, kit, permiso de escritura, winget, Git, Python,
  herramientas del servicio remoto y navegador.

.NOTAS
  Falla solo si lo que falta impide seguir: Windows anterior a 10, kit incompleto, sin permiso de
  escritura en la carpeta del usuario, o falta Git o Python y no hay cómo instalarlos.
  -RutaResultado: archivo JSON donde dejar lo encontrado, para que la ventana sepa qué falta.
#>
[CmdletBinding()]
param([string]$KitRaiz = "", [string]$RutaResultado = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$fallos = 0
function Informar { param([string]$Estado, [string]$Texto) Write-Host ("{0,-6} {1}" -f $Estado, $Texto) }

$windows = [Environment]::OSVersion.Version
if ($windows.Major -ge 10) { Informar "OK" "Windows $windows" } else { Informar "FALLO" "Windows ${windows}: se necesita Windows 10 o posterior."; $fallos++ }

$kitValido = Probar-KitValido -Raiz $KitRaiz
$versionKit = if ($kitValido) { Obtener-VersionKit -Raiz $KitRaiz } else { "" }
if ($kitValido) {
    Informar "OK" "Kit completo en $KitRaiz (versión $versionKit)"
} else {
    Informar "FALLO" "El kit no está completo en ${KitRaiz}: faltan README.md o el instalador de comandos."
    $fallos++
}

$carpetaEstado = Join-Path $env:LOCALAPPDATA "KitUniversal"
$escritura = $false
try {
    New-Item -ItemType Directory -Path $carpetaEstado -Force | Out-Null
    $prueba = Join-Path $carpetaEstado ("escritura-" + [guid]::NewGuid().ToString("N") + ".tmp")
    Set-Content -LiteralPath $prueba -Value "prueba" -Encoding ASCII
    Remove-Item -LiteralPath $prueba -Force
    $escritura = $true
    Informar "OK" "Permiso de escritura en $carpetaEstado"
} catch {
    Informar "FALLO" "No se puede escribir en $carpetaEstado`: $($_.Exception.Message)"
    $fallos++
}

$winget = Buscar-Comando "winget"
$git = Buscar-Comando "git"
if ($winget) { Informar "OK" "winget en $winget" } else { Informar "AVISO" "winget no responde: sin él no se pueden instalar Git ni Python desde el instalador." }
if ($git) {
    $versionGit = (& $git --version 2>$null) -join " "
    Informar "OK" "Git: $versionGit"
} elseif ($winget) {
    Informar "AVISO" "Git no está instalado; el paso 01 lo instala con su confirmación."
} else {
    Informar "FALLO" "Falta Git y no hay winget para instalarlo. Instale Git a mano desde git-scm.com."
    $fallos++
}

$gitKit = Obtener-EstadoGitKit -Raiz $KitRaiz -Buscar
$avisosKit = @(if ($gitKit.disponible) { Obtener-AvisosGitKit -Estado $gitKit })
if ($gitKit.disponible -and $avisosKit.Count -eq 0) { Informar "OK" "Kit en la rama principal ('$($gitKit.rama)'), sin cambios sin confirmar" }
if ($gitKit.acceso -eq "ok") { Informar "OK" "Acceso al repositorio del kit en GitHub" }
if ($gitKit.acceso -eq "sin-red") { Informar "INFO" "No se pudo consultar GitHub (sin red o sin respuesta): no se sabe si el kit está al día." }
if (-not $gitKit.disponible) { Informar "INFO" "Kit sin comprobación de Git: $($gitKit.motivo)." }
$configuracionGit = Obtener-ConfiguracionGit -Raiz $KitRaiz
$modeloClaude = Obtener-ModeloPredeterminadoClaude
$avisosEquipo = @(Obtener-AvisosEquipo -AvisosKit $avisosKit -ConfiguracionGit $configuracionGit -Modelo $modeloClaude)
foreach ($aviso in $avisosEquipo) { Informar "AVISO" $aviso }

$pymanager = Buscar-Comando "pymanager"
$python = Buscar-Python
$modulosFaltantes = $null
if ($python) {
    Informar "OK" "Python $($python.Version) en $($python.Ruta)"
    $requeridos = @(Obtener-ModulosPython -KitRaiz $KitRaiz)
    $modulosFaltantes = @($requeridos | Where-Object { -not (Probar-ModuloPython -Ruta $python.Ruta -Modulo $_.modulo) } | ForEach-Object { [string]$_.paquete })
    if ($modulosFaltantes.Count -eq 0) { Informar "OK" "Módulos de Python del kit: $((@($requeridos | ForEach-Object { $_.paquete })) -join ', ')" }
    else { Informar "AVISO" "Ese Python no tiene $($modulosFaltantes -join ', '), módulos que el kit necesita; el paso 02 los instala con su confirmación." }
} elseif ($winget -or $pymanager) {
    Informar "AVISO" "No hay un Python 3.9 o posterior que responda; el paso 02 lo instala con su confirmación."
} else {
    Informar "FALLO" "Falta Python y no hay winget ni el gestor de Python para instalarlo. Instale el Python Install Manager desde python.org."
    $fallos++
}

# La carpeta de proyectos que el instalador dejó guardada (paso 01d) y si sigue existiendo.
$archivoCarpeta = Join-Path $env:USERPROFILE ".kit-universal\carpeta_proyectos.txt"
$carpetaGuardada = ""
if (Test-Path -LiteralPath $archivoCarpeta -PathType Leaf) {
    try { $carpetaGuardada = ([IO.File]::ReadAllText($archivoCarpeta, (New-Object System.Text.UTF8Encoding($false))).Trim()).TrimEnd('\', '/') ; if ($carpetaGuardada -match '^[A-Za-z]:$') { $carpetaGuardada += "\" } } catch { $carpetaGuardada = "" }
}
$carpetaExiste = $false
if ($carpetaGuardada) { try { $carpetaExiste = [bool](Test-Path -LiteralPath $carpetaGuardada -PathType Container -ErrorAction Stop) } catch { $carpetaExiste = $false } }
if ($carpetaGuardada) { Informar $(if ($carpetaExiste) { "OK" } else { "AVISO" }) "Carpeta de proyectos guardada: $carpetaGuardada$(if (-not $carpetaExiste) { ' (ya no existe)' })" }
else { Informar "INFO" "Todavía no hay una carpeta de proyectos guardada; el instalador la pide." }

$gh = Buscar-Comando "gh"
$glab = Buscar-Comando "glab"
if ($gh) { Informar "OK" "GitHub CLI en $gh" }
if ($glab) { Informar "OK" "GitLab CLI en $glab" }

$navegadores = @(
    @{ Nombre = "Edge"; Ruta = (Join-Path ${env:ProgramFiles(x86)} "Microsoft\Edge\Application\msedge.exe") },
    @{ Nombre = "Chrome"; Ruta = (Join-Path $env:ProgramFiles "Google\Chrome\Application\chrome.exe") },
    @{ Nombre = "Chrome"; Ruta = (Join-Path ${env:ProgramFiles(x86)} "Google\Chrome\Application\chrome.exe") }
)
$encontrado = @($navegadores | Where-Object { Test-Path -LiteralPath $_.Ruta })
$navegador = if ($encontrado.Count -gt 0) { $encontrado[0].Nombre } else { "" }
if ($navegador) { Informar "OK" "Navegador: $navegador" } else { Informar "AVISO" "No se encontró Edge ni Chrome; se necesita uno para generar PDF." }

if ($RutaResultado) {
    $carpeta = Split-Path -Parent $RutaResultado
    if ($carpeta -and -not (Test-Path -LiteralPath $carpeta)) { New-Item -ItemType Directory -Path $carpeta -Force | Out-Null }
    [ordered]@{
        fecha = (Get-Date).ToString("o"); fallos = $fallos; windows = [string]$windows
        kit = [ordered]@{ ruta = $KitRaiz; valido = $kitValido; version = $versionKit; git = $gitKit; avisos = @($avisosKit) }
        configuracionGit = $configuracionGit; modeloClaude = $modeloClaude
        escritura = $escritura; winget = [string]$winget; git = [string]$git; pymanager = [string]$pymanager
        python = $(if ($python) { [ordered]@{ ruta = $python.Ruta; version = [string]$python.Version } } else { $null })
        modulosFaltantes = $modulosFaltantes
        gh = [string]$gh; glab = [string]$glab; navegador = $navegador
        carpetaProyectos = [ordered]@{ guardada = $carpetaGuardada; existe = $carpetaExiste }
    } | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $RutaResultado -Encoding UTF8
}

if ($fallos -gt 0) { Write-Host "Resultado: $fallos problema(s) que impiden seguir."; exit 1 }
Write-Host "Resultado: el equipo puede seguir con la instalación."
exit 0
