<#
.SINOPSIS
  Paso 13, mantenimiento. Muestra qué traería actualizar el kit y, con -Confirmado, lo actualiza con
  git pull --ff-only (el plan de «Actualizar el kit» reinstala los comandos justo después). Solo actualiza si el kit es una copia con Git, en su rama principal, sin cambios sin
  confirmar y sin commits propios que el remoto no tenga.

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
if (-not $estado.remoto) { Write-Host "NO SE ACTUALIZA: la copia no tiene un remoto con la rama '$($estado.nombrePrincipal)'."; exit 1 }
if ($estado.adelante -gt 0) { Write-Host "NO SE ACTUALIZA: la copia tiene $($estado.adelante) commit(s) que el remoto no tiene."; exit 1 }
if ($estado.atras -eq 0) { Write-Host "El kit ya está al día con el remoto."; exit 0 }

$git = Buscar-Comando "git"
Write-Host "El remoto tiene $($estado.atras) commit(s) nuevos:"
Usar-StderrTolerante { & $git -C $KitRaiz log --oneline --max-count=20 "HEAD..origin/$($estado.nombrePrincipal)" 2>&1 | ForEach-Object { Write-Host ("  {0}" -f $_) } }
if (-not $Confirmado) { Write-Host "VISTA PREVIA: no se cambió nada. Pulse «Actualizar el kit» para traerlos."; exit 0 }

Usar-StderrTolerante { & $git -C $KitRaiz pull --ff-only --quiet origin $estado.nombrePrincipal 2>&1 | ForEach-Object { Write-Host ("{0}" -f $_) } }
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: git pull terminó con código $LASTEXITCODE. El kit no cambió."; exit 1 }
Write-Host "Correcto: el kit está en la versión $(Obtener-VersionKit -Raiz $KitRaiz). Los comandos se reinstalan en el paso siguiente."
exit 0
