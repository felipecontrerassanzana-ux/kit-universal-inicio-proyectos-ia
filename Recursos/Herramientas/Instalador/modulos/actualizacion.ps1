# Preparación externa para procesos que deben sobrevivir a un cambio de estructura.
function Preparar-EntornoActualizacion {
    param([string]$Carpeta, [string]$KitRaiz, [string]$Nucleo, [string]$CarpetaInstalador)
    $destino = [IO.Path]::GetFullPath($Carpeta).TrimEnd('\')
    $raiz = [IO.Path]::GetFullPath($KitRaiz).TrimEnd('\')
    if ($destino -eq $raiz -or $destino.StartsWith($raiz + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw "La ejecución de actualización debe guardarse fuera del kit. Cambie CarpetaDatos."
    }
    if (Test-Path -LiteralPath $destino) { throw "La carpeta de ejecución ya existe; no se reutiliza un puente anterior." }
    New-Item -ItemType Directory -Path $destino -Force | Out-Null
    $motor = Join-Path $destino "motor"
    # Incluye los auxiliares del registrador y protección cargados durante los pasos.
    Copy-Item -LiteralPath $Nucleo -Destination $motor -Recurse
    $puente = Join-Path $destino "puente-actualizacion.ps1"
    Copy-Item -LiteralPath (Join-Path $CarpetaInstalador "puente-actualizacion.ps1") -Destination $puente
    return [PSCustomObject]@{ puente = $puente; motor = (Join-Path $motor "motor-instalacion.ps1") }
}
function Probar-ReaperturaNecesaria {
    param([string]$CarpetaInstalador)
    return -not (Test-Path -LiteralPath (Join-Path $CarpetaInstalador "modulos\plan.ps1") -PathType Leaf)
}
