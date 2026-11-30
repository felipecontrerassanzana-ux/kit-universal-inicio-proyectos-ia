<#
.SINOPSIS
  Paso 01d. Guarda la carpeta donde la persona tiene sus proyectos: la crea si no existe y deja su ruta en
  ~/.kit-universal/carpeta_proyectos.txt, junto a ruta.txt. Los comandos del kit la leen (kit-iniciar propone
  los proyectos nuevos dentro de ella) y los accesos del escritorio parten de ella.

.NOTAS
  Es un requisito del instalador: no instala sin una carpeta de proyectos. Crear una carpeta y escribir ese
  archivo no se hace sin -Confirmado. -Archivo se usa solo en pruebas. El archivo va en UTF-8 sin BOM, una sola
  línea, con la ruta en el formato de Windows; Python lo lee con strip().
#>
[CmdletBinding()]
param(
    [string]$CarpetaProyectos = "",
    [string]$Archivo = "",
    [string]$CarpetaDatos = "",
    [switch]$Confirmado
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $Archivo) { $Archivo = Join-Path $env:USERPROFILE ".kit-universal\carpeta_proyectos.txt" }

$carpeta = $CarpetaProyectos.Trim().Trim('"')
if (-not $carpeta) { Write-Host "ERROR: no se indicó la carpeta de proyectos."; exit 1 }
if ($carpeta -notmatch '^([A-Za-z]:[\\/]|\\\\[^\\]+\\[^\\]+)') {
    Write-Host "ERROR: la carpeta de proyectos debe ser una ruta completa, como C:\Users\tu-usuario\Documents\Proyectos IA: '$carpeta'."
    exit 1
}
try { $carpeta = [IO.Path]::GetFullPath($carpeta).TrimEnd('\') } catch { Write-Host "ERROR: la ruta '$carpeta' no es válida: $($_.Exception.Message)"; exit 1 }
$esArchivo = try { [bool](Test-Path -LiteralPath $carpeta -PathType Leaf -ErrorAction Stop) } catch { $false }
if ($esArchivo) { Write-Host "ERROR: '$carpeta' es un archivo, no una carpeta."; exit 1 }

$existe = try { [bool](Test-Path -LiteralPath $carpeta -PathType Container -ErrorAction Stop) } catch { $false }
$guardada = ""
if (Test-Path -LiteralPath $Archivo -PathType Leaf) {
    try { $guardada = ([IO.File]::ReadAllText($Archivo, (New-Object System.Text.UTF8Encoding($false))).Trim()).TrimEnd('\') } catch { $guardada = "" }
}
if ($existe -and $guardada -ieq $carpeta) { Write-Host "OMITIDO: la carpeta de proyectos ya estaba guardada: $carpeta"; exit 0 }
if (-not $Confirmado) { Write-Host "FALTA CONFIRMACIÓN: crear la carpeta y guardarla no se hace sin que la persona lo acepte."; exit 1 }

$creada = $false
if (-not $existe) {
    try { New-Item -ItemType Directory -Path $carpeta -Force | Out-Null; $creada = $true } catch { Write-Host "ERROR: no se pudo crear '$carpeta': $($_.Exception.Message)"; exit 1 }
    Write-Host "Creada: $carpeta"
}
try {
    $destino = Split-Path -Parent $Archivo
    if (-not (Test-Path -LiteralPath $destino)) { New-Item -ItemType Directory -Path $destino -Force | Out-Null }
    [IO.File]::WriteAllText($Archivo, $carpeta + "`n", (New-Object System.Text.UTF8Encoding($false)))
} catch { Write-Host "ERROR: no se pudo guardar la carpeta en ${Archivo}: $($_.Exception.Message)"; exit 1 }
Write-Host "Guardada como carpeta de proyectos: $carpeta (en $Archivo)"
try { Registrar-Instalacion -Que $(if ($creada) { "Carpeta de proyectos (creada)" } else { "Carpeta de proyectos" }) -Via "01d-carpeta-proyectos.ps1" -Detalle $carpeta -CarpetaDatos $CarpetaDatos } catch { Write-Host "AVISO: no se pudo registrar la instalación: $($_.Exception.Message)" }
exit 0
