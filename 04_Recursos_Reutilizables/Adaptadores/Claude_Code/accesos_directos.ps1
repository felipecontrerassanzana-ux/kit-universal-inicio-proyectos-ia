<#
.SYNOPSIS
Crea un acceso directo de VS Code por cada proyecto, en una carpeta del escritorio.

.DESCRIPTION
Recorre las carpetas contenedoras indicadas y, por cada subcarpeta, crea un
acceso directo que abre VS Code sobre ella. Se puede ejecutar las veces que
haga falta: agrega los proyectos nuevos y retira los accesos, creados por este
mismo script, cuya carpeta ya no existe o quedo excluida.

Solo escribe en la carpeta de destino. No modifica los proyectos.
Funciona en Windows PowerShell 5.1 y en PowerShell 7. Este archivo usa solo
caracteres ASCII para que ambos lo lean igual.

.EXAMPLE
.\accesos_directos.ps1 -Raices 'C:\Proyectos' -Excluir 'Archivados','Pruebas'
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string[]]$Raices,

    [string]$Destino = (Join-Path ([Environment]::GetFolderPath('Desktop')) 'Proyectos IA'),

    # Nombres de carpeta a omitir; admite comodines.
    [string[]]$Excluir = @(),

    # Ruta de Code.exe. Si se omite, se busca la instalacion de VS Code.
    [string]$Editor,

    [switch]$Simular
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
$Marca = 'kit-acceso-proyecto'

function Find-Editor {
    $candidatos = @()
    $comando = Get-Command -Name 'code' -ErrorAction SilentlyContinue
    if ($comando) {
        $candidatos += Join-Path (Split-Path (Split-Path $comando.Source)) 'Code.exe'
    }
    if ($env:LOCALAPPDATA) {
        $candidatos += Join-Path $env:LOCALAPPDATA 'Programs\Microsoft VS Code\Code.exe'
    }
    if ($env:ProgramFiles) {
        $candidatos += Join-Path $env:ProgramFiles 'Microsoft VS Code\Code.exe'
    }
    foreach ($ruta in $candidatos) {
        if (Test-Path -LiteralPath $ruta -PathType Leaf) { return $ruta }
    }
    throw 'No se encontro Code.exe. Indique su ruta con -Editor.'
}

function Test-Excluido {
    param([string]$Nombre, [string[]]$Patrones)
    if ($Nombre.StartsWith('.') -or $Nombre.StartsWith('_')) { return $true }
    foreach ($patron in $Patrones) {
        if ($Nombre -like $patron) { return $true }
    }
    return $false
}

# Ruta canonica: una forma como 'carpeta\.' haria que los accesos recien
# creados no coincidieran con los listados y se retiraran en la misma pasada.
$Destino = [IO.Path]::GetFullPath($Destino)

if (-not $Editor) { $Editor = Find-Editor }
if (-not (Test-Path -LiteralPath $Editor -PathType Leaf)) { throw "No existe el editor: $Editor" }

# Reunir proyectos: cada subcarpeta visible de cada raiz.
$proyectos = @()
foreach ($raiz in $Raices) {
    if (-not (Test-Path -LiteralPath $raiz -PathType Container)) {
        Write-Warning "Raiz inexistente, se omite: $raiz"
        continue
    }
    $raizReal = (Resolve-Path -LiteralPath $raiz).ProviderPath
    foreach ($carpeta in (Get-ChildItem -LiteralPath $raizReal -Directory | Sort-Object Name)) {
        if (Test-Excluido -Nombre $carpeta.Name -Patrones $Excluir) { continue }
        $proyectos += [pscustomobject]@{
            Nombre = $carpeta.Name
            Ruta   = $carpeta.FullName
            Raiz   = Split-Path $raizReal -Leaf
        }
    }
}

# Si dos raices tienen una carpeta con el mismo nombre, se distingue por la raiz.
$repetidos = @($proyectos | Group-Object Nombre | Where-Object { $_.Count -gt 1 } | ForEach-Object { $_.Name })
foreach ($proyecto in $proyectos) {
    if ($repetidos -contains $proyecto.Nombre) {
        $proyecto.Nombre = '{0} ({1})' -f $proyecto.Nombre, $proyecto.Raiz
    }
}

if (-not $Simular -and -not (Test-Path -LiteralPath $Destino)) {
    New-Item -ItemType Directory -Path $Destino | Out-Null
}

$shell = New-Object -ComObject WScript.Shell
$vigentes = @{}
$creados = 0
$actualizados = 0

foreach ($proyecto in $proyectos) {
    $archivo = Join-Path $Destino ($proyecto.Nombre + '.lnk')
    $vigentes[$archivo.ToLowerInvariant()] = $true
    $existia = Test-Path -LiteralPath $archivo
    if ($existia) {
        $previo = $shell.CreateShortcut($archivo)
        if (-not $previo.Description.StartsWith($Marca)) {
            Write-Warning "Ya existe un acceso ajeno con ese nombre, se conserva: $archivo"
            continue
        }
    }
    if (-not $Simular) {
        $acceso = $shell.CreateShortcut($archivo)
        $acceso.TargetPath = $Editor
        $acceso.Arguments = '"{0}"' -f $proyecto.Ruta
        $acceso.WorkingDirectory = $proyecto.Ruta
        $acceso.IconLocation = "$Editor,0"
        $acceso.Description = "$Marca $($proyecto.Ruta)"
        $acceso.Save()
    }
    if ($existia) { $actualizados++ } else { $creados++ }
}

# Retirar accesos de este script que ya no corresponden a un proyecto.
$retirados = 0
if (Test-Path -LiteralPath $Destino) {
    foreach ($archivo in (Get-ChildItem -LiteralPath $Destino -Filter '*.lnk' -File)) {
        if ($vigentes.ContainsKey($archivo.FullName.ToLowerInvariant())) { continue }
        if (-not $shell.CreateShortcut($archivo.FullName).Description.StartsWith($Marca)) { continue }
        if (-not $Simular) { Remove-Item -LiteralPath $archivo.FullName }
        $retirados++
    }
}

$modo = ''
if ($Simular) { $modo = ' (simulacion, no se escribio nada)' }
Write-Output "Proyectos: $($proyectos.Count). Creados: $creados. Actualizados: $actualizados. Retirados: $retirados.$modo"
Write-Output "Destino: $Destino"
