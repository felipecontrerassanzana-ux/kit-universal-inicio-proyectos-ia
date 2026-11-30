<#
.SINOPSIS
  Paso 13, mantenimiento. Muestra qué traería actualizar el kit y, con -Confirmado, lo actualiza hasta la última
  versión publicada (el plan de «Actualizar el kit» reinstala los comandos justo después). Una versión publicada es la etiqueta vX.Y.Z más nueva de la rama
  principal: el trabajo que está en la rama pero todavía sin etiqueta no se instala (DK-051). Sin etiquetas, que es lo que había antes de la primera, se
  actualiza hasta la punta de la rama. Solo actualiza si el kit es una copia con Git, en su rama principal, sin cambios sin confirmar y sin commits propios que
  el remoto no tenga; usa fusión de avance rápido, que no crea commits.

.NOTAS
  Consultar el remoto (git fetch) no cambia los archivos del kit. Sin -Confirmado, el paso solo muestra.
#>
[CmdletBinding()]
param([string]$KitRaiz = "", [switch]$Confirmado)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$estado = Obtener-EstadoGitKit -Raiz $KitRaiz -Buscar
if (-not $estado.disponible) { Write-Host "No se puede actualizar el kit: $($estado.motivo)."; exit 1 }
Write-Host "Kit en $KitRaiz, rama '$($estado.rama)'."
if (-not $estado.principal) { Write-Host "NO SE ACTUALIZA: el kit está en la rama '$($estado.rama)', no en la principal ('$($estado.nombrePrincipal)'). Cámbiela a mano si corresponde."; exit 1 }
if (-not $estado.limpio) { Write-Host "NO SE ACTUALIZA: el kit tiene $($estado.cambios) cambio(s) sin confirmar."; exit 1 }
if ($estado.acceso -ne "ok") {
    if ($estado.acceso -eq "sin-acceso") {
        Write-Host "NO SE ACTUALIZA: GitHub rechazó el acceso al repositorio. Revise «Conectar con GitHub» en Mantenimiento."
    } elseif ($estado.acceso -eq "sin-remoto") {
        Write-Host "NO SE ACTUALIZA: la copia del kit no tiene el remoto origin."
    } else {
        Write-Host "NO SE ACTUALIZA: no se pudo consultar GitHub ($($estado.detalleAcceso)). No se sabe si el kit está al día."
    }
    exit 1
}
if (-not $estado.remoto) { Write-Host "NO SE ACTUALIZA: la copia no tiene un remoto con la rama '$($estado.nombrePrincipal)'."; exit 1 }
if ($estado.adelante -gt 0) { Write-Host "NO SE ACTUALIZA: la copia tiene $($estado.adelante) commit(s) que el remoto no tiene."; exit 1 }
$destino = if ($estado.etiqueta) { $estado.etiqueta } else { "origin/$($estado.nombrePrincipal)" }
if ($estado.atras -eq 0) { Write-Host "El kit ya está al día$(if ($estado.etiqueta) { " con la última versión publicada ($($estado.etiqueta))" } else { ' con el remoto' })."; exit 0 }

$git = Buscar-Comando "git"
Write-Host "Hasta $(if ($estado.etiqueta) { "la versión publicada $($estado.etiqueta)" } else { 'la punta del remoto, que todavía no tiene versiones etiquetadas' }) hay $($estado.atras) commit(s) nuevos:"
Usar-StderrTolerante { & $git -C $KitRaiz log --oneline --max-count=20 "HEAD..$destino" 2>&1 | ForEach-Object { Write-Host ("  {0}" -f $_) } }
if (-not $Confirmado) { Write-Host "VISTA PREVIA: no se cambió nada. Pulse «Actualizar el kit» para traerlos."; exit 0 }

# Con etiqueta se fusiona hasta ella (el fetch ya trajo las referencias); sin etiquetas, como antes, se trae la rama.
if ($estado.etiqueta) { Usar-StderrTolerante { & $git -C $KitRaiz merge --ff-only --quiet $estado.etiqueta 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } } }
else { Usar-StderrTolerante { & $git -C $KitRaiz pull --ff-only --quiet origin $estado.nombrePrincipal 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } } }
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: la actualización terminó con código $LASTEXITCODE. Revise Git y el registro antes de reintentar."; exit 1 }
Write-Host "Correcto: el kit está en la versión $(Obtener-VersionKit -Raiz $KitRaiz). Los comandos se reinstalan en el paso siguiente."
exit 0
