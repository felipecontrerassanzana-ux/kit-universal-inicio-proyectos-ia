<#
.SINOPSIS
  Paso 01c. Comprueba que esta persona tiene acceso al repositorio del kit en GitHub y, si no, inicia la sesión.
  Es un requisito del kit: sin ese acceso no hay actualizaciones.

.NOTAS
  Usa el Git Credential Manager que trae Git para Windows: la primera vez abre el navegador para iniciar sesión,
  y el instalador no pide ni guarda credenciales. Solo lee (git ls-remote). Si GitHub responde que el repositorio
  no existe, lo habitual es que la cuenta todavía no sea colaboradora: hay que aceptar la invitación del responsable.
  -SinSesion no abre el navegador (sin interacción): solo comprueba.
#>
[CmdletBinding()]
param([string]$KitRaiz = "", [switch]$SinSesion)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }

$git = Buscar-Comando "git"
if (-not $git) { Write-Host "ERROR: Git no está instalado; instálelo antes (paso 01) para conectar con GitHub."; exit 1 }
if (-not (Test-Path -LiteralPath (Join-Path $KitRaiz ".git"))) {
    Write-Host "ERROR: esta copia del kit no tiene Git, así que no podrá recibir actualizaciones. El kit se obtiene con git clone desde el repositorio privado (requisito)."
    exit 1
}
$origen = Invocar-GitConTope -Git $git -Raiz $KitRaiz -Argumentos @("remote", "get-url", "origin") -Segundos 5
if ($origen.Codigo -ne 0) { Write-Host "ERROR: la copia del kit no tiene el remoto origin, así que no podrá recibir actualizaciones."; exit 1 }
Write-Host "Repositorio del kit: $($origen.Salida)"

$consulta = Invocar-GitConTope -Git $git -Raiz $KitRaiz -Argumentos @("ls-remote", "--exit-code", "origin", "HEAD") -Segundos 15
if ($consulta.Codigo -eq 0) { Write-Host "OK: hay acceso al repositorio del kit en GitHub."; exit 0 }
if ($SinSesion) {
    if ((Clasificar-AccesoGit -Texto $consulta.Error) -eq "sin-acceso") { Write-Host "ERROR: no hay acceso al repositorio del kit en GitHub."; exit 1 }
    Write-Host "AVISO: no se pudo consultar GitHub ($($consulta.Error)); no se sabe si hay acceso."; exit 1
}
Write-Host "Falta iniciar la sesión en GitHub. Se abre una ventana o el navegador para hacerlo (hasta 3 minutos)."
$sesion = Invocar-GitConTope -Git $git -Raiz $KitRaiz -Argumentos @("ls-remote", "--exit-code", "origin", "HEAD") -Segundos 180 -Interactivo
if ($sesion.Codigo -eq 0) { Write-Host "OK: sesión iniciada y acceso al repositorio del kit en GitHub."; exit 0 }
if ($sesion.TiempoAgotado) { Write-Host "ERROR: se agotó el tiempo sin iniciar la sesión. Vuelva a pulsar «Conectar con GitHub»."; exit 1 }
if ((Clasificar-AccesoGit -Texto $sesion.Error) -eq "sin-acceso") {
    Write-Host "ERROR: la cuenta no ve el repositorio del kit. Compruebe que inició sesión con la cuenta correcta y que aceptó la invitación como colaborador (llega por correo y en github.com/notifications); si no la tiene, pídasela al responsable."
} else {
    Write-Host "ERROR: no se pudo consultar GitHub: $($sesion.Error)"
}
exit 1
