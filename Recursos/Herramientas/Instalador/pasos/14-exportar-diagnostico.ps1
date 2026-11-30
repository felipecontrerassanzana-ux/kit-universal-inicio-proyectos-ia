<#
.SINOPSIS
  Paso 14, mantenimiento. Reúne el estado del equipo y del kit en un archivo de texto para pedir ayuda,
  con los secretos ocultos con la protección del núcleo recuperable.

.NOTAS
  No incluye el nombre ni el correo de Git: solo si están definidos. Deja el archivo en la carpeta de datos
  (diagnosticos\) o en -CarpetaSalida, y escribe su ruta.
#>
[CmdletBinding()]
param([string]$KitRaiz = "", [string]$CarpetaSalida = "", [string]$CarpetaDatos = "")
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "..\modulos\comun.ps1")
. (Join-Path $PSScriptRoot "..\modulos\deteccion.ps1")
. (Join-Path $PSScriptRoot "..\modulos\mantenimiento.ps1")
if (-not $KitRaiz) { $KitRaiz = Obtener-RaizKit }
$datos = Obtener-CarpetaDatos $CarpetaDatos
if (-not $CarpetaSalida) { $CarpetaSalida = Join-Path $datos "diagnosticos" }

$lineas = [System.Collections.Generic.List[string]]::new()
function Agregar { param([string]$Texto = "") $lineas.Add($Texto) }

Agregar "Diagnóstico del instalador del kit"
Agregar "Fecha: $((Get-Date).ToString('o'))"
Agregar "Windows: $([Environment]::OSVersion.Version)  PowerShell: $($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)"
Agregar ""
$kitValido = Probar-KitValido -Raiz $KitRaiz
Agregar "Kit: $KitRaiz (versión $(if ($kitValido) { Obtener-VersionKit -Raiz $KitRaiz } else { 'kit incompleto' }))"
$gitKit = Obtener-EstadoGitKit -Raiz $KitRaiz
if ($gitKit.disponible) {
    Agregar "Git del kit: rama '$($gitKit.rama)', principal: $($gitKit.principal), cambios sin confirmar: $($gitKit.cambios), adelante: $($gitKit.adelante), atrás: $($gitKit.atras)"
    foreach ($aviso in @(Obtener-AvisosGitKit -Estado $gitKit)) { Agregar "  AVISO: $aviso" }
} else { Agregar "Git del kit: $($gitKit.motivo)" }
Agregar ""
$git = Buscar-Comando "git"
Agregar "Git: $(if ($git) { ((& $git --version) -join ' ') } else { 'no instalado' })"
$configuracion = Obtener-ConfiguracionGit -Raiz $KitRaiz
Agregar "Configuración de Git: identidad definida (global o en el kit): nombre $($configuracion.nombre), correo $($configuracion.correo); core.quotepath: $(if ($configuracion.quotepath) { $configuracion.quotepath } else { 'sin definir' })"
$python = Buscar-Python
Agregar "Python: $(if ($python) { "$($python.Version) en $($python.Ruta)" } else { 'no hay uno 3.9 o posterior que responda' })"
foreach ($comando in @("winget", "pymanager", "gh", "glab", "claude", "codex", "opencode")) {
    $ruta = Buscar-Comando $comando
    Agregar ("{0,-10} {1}" -f $comando, $(if ($ruta) { $ruta } else { "no encontrado" }))
}
$modelo = Obtener-ModeloPredeterminadoClaude
Agregar "Modelo predeterminado de Claude Code: $(if ($modelo.valor) { "$($modelo.valor) ($($modelo.origen))" } else { 'sin fijar' })"
Agregar ""
Agregar "Comandos instalados:"
foreach ($aplicacion in @("claude-code", "codex", "opencode")) {
    $comandos = @(Obtener-ComandosInstalados -Raiz $KitRaiz -Aplicacion $aplicacion)
    $resumen = ($comandos | Group-Object estado | ForEach-Object { "$($_.Count) $($_.Name)" }) -join ", "
    Agregar "  ${aplicacion}: $(if ($comandos.Count -gt 0) { $resumen } else { 'ninguno' })"
}
Agregar ""
Agregar "Registro de lo que instaló el instalador:"
$registro = @(Leer-RegistroInstalacion $CarpetaDatos)
if ($registro.Count -eq 0) { Agregar "  (vacío)" }
foreach ($entrada in $registro) { Agregar "  $($entrada.fecha)  $($entrada.que)  vía $($entrada.via)  $($entrada.detalle)" }
Agregar ""
Agregar "Últimas ejecuciones:"
$ejecuciones = Join-Path $datos "ejecuciones"
$recientes = @()
if (Test-Path -LiteralPath $ejecuciones) { $recientes = @(Get-ChildItem -LiteralPath $ejecuciones -Directory | Sort-Object Name -Descending | Select-Object -First 5) }
if ($recientes.Count -eq 0) { Agregar "  (ninguna)" }
foreach ($carpeta in $recientes) {
    $eventos = Join-Path $carpeta.FullName "eventos.jsonl"
    $final = ""
    if (Test-Path -LiteralPath $eventos) {
        $ultima = Get-Content -LiteralPath $eventos -Encoding UTF8 | Where-Object { $_ -match "motor_finalizado" } | Select-Object -Last 1
        if ($ultima) { try { $final = ($ultima.TrimStart([char]0xFEFF) | ConvertFrom-Json).mensaje } catch { $final = "" } }
    }
    Agregar "  $($carpeta.Name): $(if ($final) { $final } else { 'sin final registrado' })"
}

# La protección del núcleo activa el modo estricto al cargarse: se usa en un ámbito aparte.
$modulo = Join-Path $KitRaiz "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows\modulos\proteccion-secretos.ps1"
$texto = $lineas -join "`r`n"
if (Test-Path -LiteralPath $modulo -PathType Leaf) { $texto = & { . $modulo; Proteger-TextoSensible $texto } }
else { Write-Host "AVISO: no se encontró la protección de secretos del núcleo; se revisa el diagnóstico antes de compartirlo." }

New-Item -ItemType Directory -Path $CarpetaSalida -Force | Out-Null
$archivo = Join-Path $CarpetaSalida ("diagnostico-{0}.txt" -f (Get-Date -Format "yyyyMMdd-HHmmss-fff"))
Set-Content -LiteralPath $archivo -Value $texto -Encoding UTF8
Write-Host "Diagnóstico exportado: $archivo"
exit 0
