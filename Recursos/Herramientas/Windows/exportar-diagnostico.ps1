<# Exporta un estado de instalación a JSON y HTML, con saneamiento de información sensible. #>
param(
    [Parameter(Mandatory)][string]$RutaEstado,
    [string]$CarpetaSalida = ""
)

$ErrorActionPreference = "Stop"
if (-not $CarpetaSalida) { $CarpetaSalida = Join-Path $PSScriptRoot "logs" }
. "$PSScriptRoot\modulos\proteccion-secretos.ps1"
if (-not (Test-Path -LiteralPath $RutaEstado -PathType Leaf)) { throw "No existe el estado: $RutaEstado" }
New-Item -ItemType Directory -Path $CarpetaSalida -Force | Out-Null
$estado = Get-Content -LiteralPath $RutaEstado -Raw | ConvertFrom-Json

function Sanear-Texto([object]$Valor) {
    $texto = Proteger-TextoSensible $Valor
    if ($env:USERPROFILE) { $texto = $texto.Replace($env:USERPROFILE, "%USERPROFILE%") }
    if ($env:COMPUTERNAME) { $texto = $texto.Replace($env:COMPUTERNAME, "%EQUIPO%") }
    return $texto
}

$componentes = foreach ($propiedad in $estado.pasos.PSObject.Properties) {
    $paso = $propiedad.Value
    [PSCustomObject]@{
        id=$propiedad.Name; estado=$paso.estado; fecha=$paso.fecha; codigo=$paso.codigo
        motivo=Sanear-Texto $paso.motivo; accionRecomendada=Sanear-Texto $paso.accionRecomendada
        reparableAutomaticamente=[bool]$paso.reparableAutomaticamente
        nivelAlcanzado=if($paso.nivelAlcanzado){[string]$paso.nivelAlcanzado}else{"ninguno"}
        requiereInteraccion=[bool]$paso.requiereInteraccion
        log=if($paso.log){Split-Path -Leaf $paso.log}else{""}
    }
}
$porEstado=[PSCustomObject]@{}
foreach($grupo in @($componentes|Group-Object estado)){$porEstado|Add-Member -NotePropertyName ([string]$grupo.Name) -NotePropertyValue ([int]$grupo.Count) -Force}
$informe=[PSCustomObject]@{
    tipo="diagnostico-instalacion";versionInforme=1;versionEsquemaEstado=$estado.versionEsquema
    generado=(Get-Date).ToString("o");entorno="Windows";estadoGeneral=$estado.estadoGeneral
    ultimaActualizacion=$estado.ultimaActualizacion;ultimoPasoCompletado=$estado.ultimoPasoCompletado;pasoFallido=$estado.pasoFallido
    resumen=[PSCustomObject]@{total=@($componentes).Count;correctos=@($componentes|Where-Object estado -eq "correcto").Count;pendientes=@($componentes|Where-Object estado -eq "pendiente").Count;bloqueados=@($componentes|Where-Object estado -eq "bloqueado").Count;fallidos=@($componentes|Where-Object estado -eq "fallido").Count;porEstado=$porEstado}
    componentes=@($componentes)
}
$marca=Get-Date -Format "yyyyMMdd-HHmmss-fff"
$rutaJson=Join-Path $CarpetaSalida "informe-diagnostico-$marca.json"
$rutaHtml=Join-Path $CarpetaSalida "informe-diagnostico-$marca.html"
$informe|ConvertTo-Json -Depth 10|Set-Content -LiteralPath $rutaJson -Encoding UTF8
function Html([object]$Valor){[System.Net.WebUtility]::HtmlEncode([string]$Valor)}
$filas=@($componentes|ForEach-Object{"<tr><td>$(Html $_.id)</td><td>$(Html $_.estado)</td><td>$(Html $_.nivelAlcanzado)</td><td>$(Html $_.codigo)</td><td>$(Html $_.motivo)</td><td>$(Html $_.accionRecomendada)</td></tr>"}) -join "`r`n"
$documento="<!doctype html><html lang='es'><head><meta charset='utf-8'><title>Diagnóstico IA local</title><style>body{font-family:Segoe UI,Arial;margin:2rem;background:#111827;color:#e5e7eb}table{width:100%;border-collapse:collapse}th,td{padding:.6rem;border-bottom:1px solid #374151;text-align:left}</style></head><body><h1>Diagnóstico IA local</h1><p>Generado: $(Html $informe.generado)</p><table><thead><tr><th>ID</th><th>Estado</th><th>Nivel</th><th>Código</th><th>Causa</th><th>Acción</th></tr></thead><tbody>$filas</tbody></table></body></html>"
$documento|Set-Content -LiteralPath $rutaHtml -Encoding UTF8
[PSCustomObject]@{Json=$rutaJson;Html=$rutaHtml;Total=$informe.resumen.total}
