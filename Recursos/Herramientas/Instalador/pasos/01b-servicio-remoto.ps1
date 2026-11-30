<#
.SINOPSIS
  Paso 01b. Instala GitHub CLI o GitLab CLI según el servicio donde la persona respalda sus proyectos.

.NOTAS
  -Servicio: ninguno, github o gitlab. El inicio de sesión lo hace la persona en el navegador.
#>
[CmdletBinding()]
param(
    [string]$Servicio = "ninguno",
    [switch]$Confirmado,
    [switch]$Simular,
    [string]$CarpetaDatos = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")

switch ($Servicio.ToLowerInvariant()) {
    "ninguno" { Write-Host "OMITIDO: sin servicio remoto no hace falta ninguna herramienta."; exit 0 }
    "github" { $paquete = @{ Nombre = "GitHub CLI"; Id = "GitHub.cli"; Comando = "gh"; Sesion = "gh auth login" } }
    "gitlab" { $paquete = @{ Nombre = "GitLab CLI"; Id = "GLab.GLab"; Comando = "glab"; Sesion = "glab auth login" } }
    default { Write-Host "ERROR: servicio '$Servicio' no reconocido. Use ninguno, github o gitlab."; exit 1 }
}

$codigo = Instalar-ConWinget -Nombre $paquete.Nombre -IdPaquete $paquete.Id -Comando $paquete.Comando -Confirmado:$Confirmado -Simular:$Simular -CarpetaDatos $CarpetaDatos
if ($codigo -eq 0) { Write-Host "Para iniciar sesión, ejecute en una terminal: $($paquete.Sesion). Se hace en el navegador; el instalador no pide ni guarda credenciales." }
exit $codigo
