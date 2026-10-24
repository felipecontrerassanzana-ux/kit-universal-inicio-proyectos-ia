<#
.SINOPSIS
  Paso 00. Diagnostica el equipo sin cambiar nada: Windows, winget, Git, navegador, kit y permiso de escritura.

.NOTAS
  Falla solo si lo que falta impide seguir: Windows anterior a 10, kit incompleto, sin permiso de
  escritura en la carpeta del usuario, o falta Git o Python y no hay cómo instalarlos.
#>
[CmdletBinding()]
param([string]$KitRaiz = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$fallos = 0
function Informar { param([string]$Estado, [string]$Texto) Write-Host ("{0,-6} {1}" -f $Estado, $Texto) }

$windows = [Environment]::OSVersion.Version
if ($windows.Major -ge 10) { Informar "OK" "Windows $windows" } else { Informar "FALLO" "Windows ${windows}: se necesita Windows 10 o posterior."; $fallos++ }

if (Probar-KitValido -Raiz $KitRaiz) {
    Informar "OK" "Kit completo en $KitRaiz (versión $(Obtener-VersionKit -Raiz $KitRaiz))"
} else {
    Informar "FALLO" "El kit no está completo en ${KitRaiz}: faltan README.md o el instalador de comandos."
    $fallos++
}

$carpetaEstado = Join-Path $env:LOCALAPPDATA "KitUniversal"
try {
    New-Item -ItemType Directory -Path $carpetaEstado -Force | Out-Null
    $prueba = Join-Path $carpetaEstado ("escritura-" + [guid]::NewGuid().ToString("N") + ".tmp")
    Set-Content -LiteralPath $prueba -Value "prueba" -Encoding ASCII
    Remove-Item -LiteralPath $prueba -Force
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

$python = Buscar-Python
if ($python) {
    Informar "OK" "Python $($python.Version) en $($python.Ruta)"
} elseif ($winget -or (Buscar-Comando "pymanager")) {
    Informar "AVISO" "No hay un Python 3.9 o posterior que responda; el paso 02 lo instala con su confirmación."
} else {
    Informar "FALLO" "Falta Python y no hay winget ni el gestor de Python para instalarlo. Instale el Python Install Manager desde python.org."
    $fallos++
}

$navegadores = @(
    @{ Nombre = "Edge"; Ruta = (Join-Path ${env:ProgramFiles(x86)} "Microsoft\Edge\Application\msedge.exe") },
    @{ Nombre = "Chrome"; Ruta = (Join-Path $env:ProgramFiles "Google\Chrome\Application\chrome.exe") },
    @{ Nombre = "Chrome"; Ruta = (Join-Path ${env:ProgramFiles(x86)} "Google\Chrome\Application\chrome.exe") }
)
$encontrado = @($navegadores | Where-Object { Test-Path -LiteralPath $_.Ruta })
if ($encontrado.Count -gt 0) { Informar "OK" "Navegador: $($encontrado[0].Nombre)" } else { Informar "AVISO" "No se encontró Edge ni Chrome; se necesita uno para generar PDF." }

if ($fallos -gt 0) { Write-Host "Resultado: $fallos problema(s) que impiden seguir."; exit 1 }
Write-Host "Resultado: el equipo puede seguir con la instalación."
exit 0
