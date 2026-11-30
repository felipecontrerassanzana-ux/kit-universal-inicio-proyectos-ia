# Pruebas sintéticas del salto entre estructuras, sin configuración personal. PS 5.1/7.
[CmdletBinding()]
param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
$instalador = Split-Path -Parent $PSScriptRoot
foreach ($modulo in @("plan", "actualizacion", "comun", "mantenimiento")) { . (Join-Path $instalador "modulos\$modulo.ps1") }
$interprete = Join-Path $PSHOME $(if ($PSVersionTable.PSEdition -eq "Core") { "pwsh.exe" } else { "powershell.exe" })
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitPuente-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal | Out-Null
$utf8 = New-Object System.Text.UTF8Encoding($true)
function Escribir([string]$Ruta, [string]$Texto) { New-Item -ItemType Directory -Path (Split-Path -Parent $Ruta) -Force | Out-Null; [IO.File]::WriteAllText($Ruta, $Texto, $utf8) }
function Exigir([bool]$Si, [string]$Mensaje) { if (-not $Si) { throw $Mensaje } }
try {
    $kit = Join-Path $temporal "kit con espacios"
    $viejo = Join-Path $kit "04_Recursos_Reutilizables\Codigo\Instalador_del_kit"
    Escribir (Join-Path $viejo "modulos\plan.ps1") "# marcador"
    Escribir (Join-Path $viejo "pasos\13-actualizar-kit.ps1") @'
param([string]$KitRaiz, [switch]$Confirmado)
if (-not $Confirmado) { exit 9 }
$a = Join-Path $KitRaiz "04_Recursos_Reutilizables\Codigo\Instalador_del_kit"
$b = Join-Path $KitRaiz "Recursos\Herramientas\Instalador"
$raiz = [IO.Path]::GetFullPath($KitRaiz).TrimEnd('\') + '\'
foreach ($p in @($a,$b)) { if (-not ([IO.Path]::GetFullPath($p).StartsWith($raiz, [StringComparison]::OrdinalIgnoreCase))) { throw "Fuera del kit sintetico" } }
New-Item -ItemType Directory -Path (Split-Path -Parent $b) -Force | Out-Null
Move-Item -LiteralPath $a -Destination $b
New-Item -ItemType Directory -Path (Join-Path $a "__pycache__") -Force | Out-Null
exit 0
'@
    foreach ($nombre in @("04-instalar-comandos.ps1", "05-verificacion-final.ps1")) {
        $parametros = if ($nombre.StartsWith("04")) { ',[string]$CarpetaDatos=""' } else { '' }
        Escribir (Join-Path $viejo "pasos\$nombre") ('param([string]$KitRaiz,[string]$Aplicaciones,[string]$Destino' + $parametros + ")`r`n" + '@{ apps=$Aplicaciones; destino=$Destino; cwd=(Get-Location).Path } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $KitRaiz "' + $nombre + '.json") -Encoding UTF8' + "`r`nexit 0")
    }
    $nucleo = Join-Path (Obtener-RaizKit) "04_Recursos_Reutilizables\Codigo\Nucleo_Recuperable_Windows"
    $ejecucion = Join-Path $temporal "ejecucion"
    $estable = Preparar-EntornoActualizacion -Carpeta $ejecucion -KitRaiz $kit -Nucleo $nucleo -CarpetaInstalador $instalador
    Exigir (Test-Path -LiteralPath $estable.motor -PathType Leaf) "Falta motor externo"
    Exigir (Test-Path -LiteralPath (Join-Path $ejecucion "motor\modulos\proteccion-secretos.ps1")) "Falta auxiliar externo"
    $plan = @(Nuevo-PlanMantenimiento -Accion actualizar-kit -CarpetaPasos (Join-Path $viejo pasos) -KitRaiz $kit -Confirmado $true -Aplicaciones @("codex") -Destino (Join-Path $temporal skills) -CarpetaDatos $ejecucion -ScriptPuente $estable.puente)
    Exigir ($plan.Count -eq 3) "Plan incompleto"
    Exigir (@($plan | Where-Object { $_.script -ne $estable.puente }).Count -eq 0) "Paso atado al arbol viejo"
    Push-Location $ejecucion
    try {
        $planJson = Join-Path $ejecucion "plan.json"
        Guardar-Plan -Plan $plan -Ruta $planJson
        $eventos = Join-Path $ejecucion "eventos.jsonl"
        & $interprete -NoProfile -ExecutionPolicy Bypass -File $estable.motor -PlanJson $planJson -RutaEventos $eventos -CarpetaLogs (Join-Path $ejecucion "logs") | Out-Null
        Exigir ($LASTEXITCODE -eq 0) "El motor externo real no completo el salto"
        $final = @(Get-Content -LiteralPath $eventos | ForEach-Object { $_ | ConvertFrom-Json } | Where-Object tipo -eq motor_finalizado)[-1]
        Exigir ($final.datos.resultado -eq "completo") "El motor externo no informo resultado completo"
    } finally { Pop-Location }
    Exigir (Probar-ReaperturaNecesaria -CarpetaInstalador $viejo) "Los restos ocultaron la reapertura"
    foreach ($nombre in @("04-instalar-comandos.ps1", "05-verificacion-final.ps1")) {
        $r = Get-Content -LiteralPath (Join-Path $kit "$nombre.json") -Raw | ConvertFrom-Json
        Exigir ($r.apps -eq "codex") "Se perdio Aplicaciones"
        Exigir ($r.destino -eq (Join-Path $temporal skills)) "Se perdio Destino"
        Exigir ($r.cwd -eq $ejecucion) "Directorio de trabajo no estable"
    }
    # Copia sin puente: la ruta fija del plan anterior falta; reabrir es obligatorio.
    Exigir (-not (Test-Path -LiteralPath (Join-Path $viejo "pasos\04-instalar-comandos.ps1"))) "Contingencia mal representada"
    Escribir (Join-Path $kit "README.md") "kit"
    Escribir (Join-Path $kit "Recursos\Adaptadores\Comandos\instalar.py") "# marcador"
    Exigir (Probar-KitValido -Raiz $kit) "No detecta raiz nueva"
    Exigir ((Obtener-CarpetaComandosDeKit -Raiz $kit) -eq "Recursos\Adaptadores\Comandos") "No detecta instalador nuevo"
    Exigir ((Leer-RaizDeComando -Texto '`C:/Kit/Recursos/Adaptadores/Claude/MODELOS.md`') -eq "C:/Kit") "No reconoce skills nuevos"
    $bloqueado = $false
    try { Preparar-EntornoActualizacion -Carpeta (Join-Path $kit datos) -KitRaiz $kit -Nucleo $nucleo -CarpetaInstalador $instalador | Out-Null } catch { $bloqueado = $true }
    Exigir $bloqueado "Permitio puente dentro del kit"
    $resultado = "OK: puente 13/04/05, parametros, motor y auxiliares externos, cwd, restos, contingencia y deteccion."
    if ($CarpetaLogs) {
        New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
        [IO.File]::WriteAllText((Join-Path $CarpetaLogs ("puente-" + $PSVersionTable.PSVersion.Major + ".txt")), $resultado, $utf8)
    }
    Write-Output $resultado
} finally {
    $resuelta = [IO.Path]::GetFullPath($temporal)
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if (-not $resuelta.StartsWith($base, [StringComparison]::OrdinalIgnoreCase) -or -not ((Split-Path -Leaf $resuelta).StartsWith("KitPuente-"))) { throw "Temporal inesperado; no se borra" }
    if (Test-Path -LiteralPath $resuelta) { Remove-Item -LiteralPath $resuelta -Recurse -Force }
}
