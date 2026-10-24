<#
.SINOPSIS
  Paso 10, mantenimiento. Muestra la versión del kit y, por aplicación, la versión de cada comando instalado,
  a qué copia del kit apunta y si está al día, atrasado, sin versión, obsoleto o apuntando a otra copia.
  Solo lee. Termina con 1 si algún comando necesita reinstalarse o retirarse.
#>
[CmdletBinding()]
param([string]$Aplicaciones = "", [string]$KitRaiz = "", [string]$Destino = "", [string]$CarpetaDatos = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }
if (-not (Probar-KitValido -Raiz $KitRaiz)) { Write-Host "ERROR: el kit no está completo en $KitRaiz."; exit 1 }

$versionKit = Obtener-VersionKit -Raiz $KitRaiz
Write-Host "Kit: versión $versionKit en $KitRaiz"
$lista = Separar-Lista $Aplicaciones
if ($lista.Count -eq 0) { Write-Host "OMITIDO: no hay ninguna aplicación marcada."; exit 0 }

$pendientes = 0
foreach ($aplicacion in $lista) {
    if ($aplicacion -notin @("claude-code", "codex", "opencode")) { Write-Host "ERROR: aplicación '$aplicacion' no reconocida."; exit 1 }
    $comandos = @(Obtener-ComandosInstalados -Raiz $KitRaiz -Aplicacion $aplicacion -Destino $Destino)
    Write-Host "== $aplicacion =="
    if ($comandos.Count -eq 0) { Write-Host "Sin comandos del kit instalados."; continue }
    foreach ($comando in $comandos) {
        $version = if ($comando.version) { $comando.version } else { "sin versión" }
        $linea = "{0,-16} {1,-12} {2}" -f $comando.nombre, $version, $comando.estado
        if ($comando.estado -eq "otra copia") { $linea += " ($($comando.raiz))" }
        Write-Host $linea
        if ($comando.estado -ne "al día") { $pendientes++ }
    }
}
$registro = @(Leer-RegistroInstalacion $CarpetaDatos)
Write-Host ""
Write-Host "Instalado por este instalador: $($registro.Count) entrada(s) en el registro."
if ($pendientes -gt 0) { Write-Host "$pendientes comando(s) fuera de lo vigente: reinstale los comandos, o retire los obsoletos."; exit 1 }
Write-Host "Todos los comandos están al día."
exit 0
