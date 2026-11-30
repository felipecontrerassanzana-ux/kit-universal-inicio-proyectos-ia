<#
.SINOPSIS
  Pruebas de la pestaña Guías: lista de documentos, conversión de Markdown a bloques, búsqueda, enlaces y dibujo
  con WPF de cada guía. Convierte todos los .md del kit para comprobar que ninguno falla.
  Correr en Windows PowerShell 5.1 y en PowerShell 7.
#>
[CmdletBinding()]
param([string]$CarpetaLogs = "")
$ErrorActionPreference = "Stop"
$instalador = Split-Path -Parent $PSScriptRoot
if (-not $CarpetaLogs) { $CarpetaLogs = Join-Path $instalador "logs" }
New-Item -ItemType Directory -Path $CarpetaLogs -Force | Out-Null
. (Join-Path $instalador "modulos\comun.ps1")
. (Join-Path $instalador "modulos\documentos.ps1")
Add-Type -AssemblyName PresentationFramework, PresentationCore, WindowsBase
. (Join-Path $instalador "interfaz\visor.ps1")
# El visor llama a esta función al pulsar un enlace; en las pruebas no se pulsa.
function Abrir-EnlaceGuia { param([string]$Destino) [void]$Destino }

$kit = Obtener-RaizKit
$resultados = [System.Collections.Generic.List[object]]::new()
$temporal = Join-Path ([IO.Path]::GetTempPath()) ("KitGuiasPruebas " + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temporal -Force | Out-Null

function Exigir([bool]$Condicion, [string]$Mensaje) { if (-not $Condicion) { throw $Mensaje } }
function Probar-Caso([string]$Nombre, [scriptblock]$Prueba) {
    try { & $Prueba; $ok = $true; $detalle = "Correcto" } catch { $ok = $false; $detalle = $_.Exception.Message }
    $resultados.Add([PSCustomObject]@{ nombre = $Nombre; correcto = $ok; detalle = $detalle })
}

$muestra = @'
# Título del documento

Primera línea del párrafo
que sigue en la siguiente.

## Sección con `código`

- Elemento uno
  que continúa sangrado.
- Elemento con **negrita y `código`** y *cursiva*.
  - Subelemento.

1. Paso uno.
2. Paso dos:

   > Una cita dentro del paso.

   Texto que continúa el paso dos.
3. Paso tres.

> Cita suelta
> en dos líneas.

```text
python instalar.py --simular
segunda línea
```

| Columna | Otra |
|---|---|
| Con `a\|b` escapado | [Enlace](<ruta con espacios/README.md>) |
| Comandos_del_kit | celda |

---

Un [enlace web](https://example.com) y una ![imagen](x.png).
'@

try {
    Probar-Caso "Lista de guías: catorce documentos del kit, la del instalador primera, todos existentes" {
        $guias = @(Obtener-ListaGuias -KitRaiz $kit -CarpetaInstalador $instalador)
        Exigir ($guias.Count -eq 14) "Debían ser catorce guías y son $($guias.Count)"
        Exigir ($guias[0].titulo -eq "Guía del instalador" -and $guias[1].titulo -eq "Manual de uso") "La primera debe ser la guía del instalador, y la segunda el manual"
        Exigir (@($guias | Where-Object { -not (Test-Path -LiteralPath $_.ruta) }).Count -eq 0) "Hay guías que no existen"
    }

    Probar-Caso "Markdown: títulos, párrafos, listas, citas, código, tablas y separador" {
        $b = @(Convertir-MarkdownABloques $muestra)
        $tipos = ($b | ForEach-Object { $_.tipo }) -join ","
        Exigir ($b[0].tipo -eq "titulo" -and $b[0].nivel -eq 1 -and $b[0].texto -eq "Título del documento") "El primer título no se leyó bien"
        Exigir ($b[1].tipo -eq "parrafo" -and $b[1].texto -eq "Primera línea del párrafo que sigue en la siguiente.") "Las líneas de un párrafo deben unirse: '$($b[1].texto)'"
        $items = @($b | Where-Object tipo -eq "item")
        Exigir ($items.Count -eq 6) "Debían ser seis elementos de lista y son $($items.Count): $tipos"
        Exigir ($items[0].texto -eq "Elemento uno que continúa sangrado.") "La línea sangrada debía continuar el elemento: '$($items[0].texto)'"
        Exigir ($items[2].nivel -eq 1 -and $items[2].marcador -eq "•") "El subelemento debía quedar en el nivel 1"
        Exigir ($items[3].marcador -eq "1." -and $items[5].marcador -eq "3.") "Las listas numeradas deben conservar su número"
        $citas = @($b | Where-Object tipo -eq "cita")
        Exigir ($citas.Count -eq 2 -and $citas[1].texto -eq "Cita suelta en dos líneas.") "Las citas no se leyeron bien"
        Exigir ($citas[0].nivel -eq 1 -and $citas[1].nivel -eq 0) "La cita dentro del paso debía quedar en el nivel 1 y la suelta en el 0"
        $sigue = @($b | Where-Object { $_.tipo -eq "parrafo" -and $_.texto -match "Texto que continúa el paso dos" })
        Exigir ($sigue.Count -eq 1 -and $sigue[0].nivel -eq 1) "El párrafo sangrado del paso dos debía quedar en el nivel 1"
        $ultimo = @($b | Where-Object tipo -eq "parrafo")[-1]
        Exigir ($ultimo.nivel -eq 0) "El párrafo final, sin sangría, debía quedar fuera de la lista"
        $codigo = @($b | Where-Object tipo -eq "codigo")
        Exigir ($codigo.Count -eq 1 -and $codigo[0].texto -eq "python instalar.py --simular`nsegunda línea") "El bloque de código no se conservó tal cual"
        $tabla = @($b | Where-Object tipo -eq "tabla")
        Exigir ($tabla.Count -eq 1 -and @($tabla[0].filas).Count -eq 3) "La tabla debía tener encabezado y dos filas"
        Exigir ((@($tabla[0].filas)[1])[0] -eq 'Con `a|b` escapado') "La barra escapada no debe partir la celda: '$((@($tabla[0].filas)[1])[0])'"
        Exigir (@($b | Where-Object tipo -eq "separador").Count -eq 1) "Falta el separador"
        Exigir ((($b | ForEach-Object { $_.indice }) -join ",") -eq ((0..($b.Count - 1)) -join ",")) "Los índices deben seguir el orden de los bloques"
    }

    Probar-Caso "En línea: negrita con código adentro, cursiva, enlaces con ángulos y guiones bajos que no son cursiva" {
        $s = @(Dividir-EnLinea 'Elemento con **negrita y `código`** y *cursiva*.')
        Exigir (@($s | Where-Object { $_.negrita -and $_.codigo -and $_.texto -eq "código" }).Count -eq 1) "El código dentro de la negrita debía quedar negrita y código"
        Exigir (@($s | Where-Object { $_.cursiva -and $_.texto -eq "cursiva" }).Count -eq 1) "Falta la cursiva"
        $enlace = @(Dividir-EnLinea '[Enlace](<ruta con espacios/README.md>)')
        Exigir ($enlace.Count -eq 1 -and $enlace[0].enlace -eq "ruta con espacios/README.md" -and $enlace[0].texto -eq "Enlace") "El enlace con ángulos no se leyó bien"
        Exigir ((Quitar-MarcasEnLinea "Comandos_del_kit y snake_case_x") -eq "Comandos_del_kit y snake_case_x") "Los guiones bajos de los nombres no deben tocarse"
        Exigir ((Quitar-MarcasEnLinea "Un [enlace web](https://example.com) y una ![imagen](x.png).") -eq "Un enlace web y una [imagen: imagen].") "Quitar marcas no dio el texto esperado"
        Exigir ((Quitar-MarcasEnLinea "2 * 3 * 4") -eq "2 * 3 * 4") "Los asteriscos sueltos no son cursiva"
    }

    Probar-Caso "Un bloque <picture> se muestra como [imagen: texto alternativo]" {
        $html = "Antes.`n`n<picture>`n  <source media=`"(prefers-color-scheme: dark)`" srcset=`"o.svg`">`n  <img alt=`"Ciclo de trabajo`" src=`"c.svg`">`n</picture>`n`nDespués."
        $b = @(Convertir-MarkdownABloques $html)
        Exigir ($b.Count -eq 3) "Se esperaban 3 bloques y hay $($b.Count)"
        Exigir ((Quitar-MarcasEnLinea $b[1].texto) -eq "[imagen: Ciclo de trabajo]") "El bloque no quedó como imagen: $($b[1].texto)"
        Exigir ($b[2].texto -eq "Después.") "El texto posterior se perdió"
        $sinAlt = @(Convertir-MarkdownABloques "<picture>`n<img src=`"c.svg`">`n</picture>")
        Exigir ($sinAlt.Count -eq 1 -and (Quitar-MarcasEnLinea $sinAlt[0].texto) -eq "[imagen: ]") "Sin texto alternativo debía quedar una imagen vacía"
    }

    Probar-Caso "Un <picture> centrado con <p align> no deja las etiquetas como texto" {
        $html = "Antes.`n`n<p align=`"center`">`n<picture>`n  <img alt=`"Capas`" src=`"c.svg`">`n</picture>`n</p>`n`nDespués."
        $b = @(Convertir-MarkdownABloques $html)
        Exigir ($b.Count -eq 3) "Se esperaban 3 bloques y hay $($b.Count): $(($b | ForEach-Object { $_.texto }) -join ' | ')"
        Exigir ((Quitar-MarcasEnLinea $b[1].texto) -eq "[imagen: Capas]") "El bloque no quedó como imagen: $($b[1].texto)"
        Exigir (@($b | Where-Object { $_.texto -match '<' }).Count -eq 0) "Quedó alguna etiqueta como texto"
    }

    Probar-Caso "Todos los .md del kit se convierten sin errores" {
        $archivos = @(Get-ChildItem -LiteralPath $kit -Recurse -Filter "*.md" -File | Where-Object { $_.FullName -notlike "*\.git\*" })
        $fallos = @()
        foreach ($archivo in $archivos) {
            try { $null = Convertir-MarkdownABloques (Get-Content -LiteralPath $archivo.FullName -Raw -Encoding UTF8) } catch { $fallos += "$($archivo.Name): $($_.Exception.Message)" }
        }
        Exigir ($archivos.Count -gt 50) "Se esperaban más de 50 documentos y hay $($archivos.Count)"
        Exigir ($fallos.Count -eq 0) "Fallaron: $($fallos -join '; ')"
    }

    Probar-Caso "Visor: cada guía se dibuja con WPF, con un elemento por bloque y sus enlaces" {
        $guias = @(Obtener-ListaGuias -KitRaiz $kit -CarpetaInstalador $instalador)
        $enlaces = 0
        foreach ($guia in $guias) {
            $bloques = @(Convertir-MarkdownABloques (Get-Content -LiteralPath $guia.ruta -Raw -Encoding UTF8))
            $r = Nuevo-DocumentoGuia -Bloques $bloques
            Exigir ($r.Documento.Blocks.Count -eq $bloques.Count -and $r.Mapa.Count -eq $bloques.Count) "$($guia.titulo): $($r.Documento.Blocks.Count) elementos para $($bloques.Count) bloques"
            $enlaces += @($r.Documento.Blocks | ForEach-Object { if ($_ -is [System.Windows.Documents.Paragraph]) { $_.Inlines } } | Where-Object { $_ -is [System.Windows.Documents.Hyperlink] }).Count
        }
        Exigir ($enlaces -gt 0) "Ninguna guía dibujó enlaces"
        $muestraDibujada = Nuevo-DocumentoGuia -Bloques @(Convertir-MarkdownABloques $muestra)
        Exigir (@($muestraDibujada.Documento.Blocks | Where-Object { $_ -is [System.Windows.Documents.Table] }).Count -eq 1) "La tabla de la muestra no se dibujó como tabla"
        Exigir ((Nuevo-DocumentoGuia -Bloques @()).Documento.Blocks.Count -eq 0) "Un documento vacío debe dibujarse vacío"
        Exigir ((Nuevo-DocumentoGuia -Bloques @(Convertir-MarkdownABloques "- ")).Documento.Blocks.Count -ge 0) "Un elemento de lista vacío no debe fallar"
    }

    Probar-Caso "Búsqueda: sin tildes, con sección y fragmento, y un mínimo de dos letras" {
        $doc = Join-Path $temporal "Guía de prueba.md"
        Set-Content -LiteralPath $doc -Value "# Inicio`n`nTexto cualquiera.`n`n## Cerrar la sesión`n`nAl terminar la sesión se escribe la bitácora del día." -Encoding UTF8
        $guias = @([PSCustomObject]@{ titulo = "Prueba"; ruta = $doc })
        $r = @(Buscar-EnGuias -Guias $guias -Termino "SESION")
        Exigir ($r.Count -eq 2) "«SESION» debía encontrar el título y el párrafo: $($r.Count)"
        Exigir ($r[1].seccion -eq "Cerrar la sesión" -and $r[1].fragmento -match "bitácora" -and $r[1].indice -eq 3) "El resultado no trae la sección, el fragmento o el índice correctos"
        Exigir ($r[1].etiqueta -match "^Prueba › Cerrar la sesión") "La etiqueta debe nombrar el documento y la sección"
        Exigir (@(Buscar-EnGuias -Guias $guias -Termino "s").Count -eq 0) "Con una letra no se busca"
        Exigir (@(Buscar-EnGuias -Guias $guias -Termino "no aparece nunca").Count -eq 0) "Una búsqueda sin coincidencias debe dar cero"
        $todas = @(Buscar-EnGuias -Guias @(Obtener-ListaGuias -KitRaiz $kit -CarpetaInstalador $instalador) -Termino "kit" -Maximo 50)
        Exigir ($todas.Count -eq 50) "El máximo de resultados no se respetó: $($todas.Count)"
    }

    Probar-Caso "Enlaces: web, otro documento con espacios, sección del mismo documento y destino inexistente" {
        $manual = Join-Path $kit "MANUAL_USUARIO.md"
        Exigir ((Resolver-EnlaceGuia -Destino "https://example.com/x" -DocumentoActual $manual).tipo -eq "web") "Un enlace http es web"
        $readme = Resolver-EnlaceGuia -Destino "04_Recursos_Reutilizables/Adaptadores/Comandos_del_kit/README.md#instalación" -DocumentoActual $manual
        Exigir ($readme.tipo -eq "documento" -and $readme.ancla -eq "instalación" -and (Test-Path -LiteralPath $readme.ruta)) "Un enlace relativo a otro .md debe resolverse: $($readme.ruta)"
        $espacios = Join-Path $temporal "carpeta con espacios"
        New-Item -ItemType Directory -Path $espacios -Force | Out-Null
        Set-Content -LiteralPath (Join-Path $espacios "nota.md") -Value "# Nota" -Encoding UTF8
        $origen = Join-Path $temporal "origen.md"
        Exigir ((Resolver-EnlaceGuia -Destino "carpeta%20con%20espacios/nota.md" -DocumentoActual $origen).tipo -eq "documento") "Los espacios codificados deben resolverse"
        Exigir ((Resolver-EnlaceGuia -Destino "carpeta con espacios/nota.md" -DocumentoActual $origen).tipo -eq "documento") "Los espacios del enlace con ángulos deben resolverse"
        Exigir ((Resolver-EnlaceGuia -Destino "#seccion" -DocumentoActual $origen).tipo -eq "ancla") "Un enlace a una sección del mismo documento es un ancla"
        Exigir ((Resolver-EnlaceGuia -Destino "no-existe.md" -DocumentoActual $origen).tipo -eq "inexistente") "Un destino que no existe debe decirse"
        $bloques = @(Convertir-MarkdownABloques "# Primero`n`ntexto`n`n## Antes de empezar`n`nmás")
        Exigir ((Buscar-IndiceAncla -Bloques $bloques -Ancla "antes-de-empezar") -eq 2) "El ancla debía llevar al título «Antes de empezar»"
        Exigir ((Buscar-IndiceAncla -Bloques $bloques -Ancla "no-esta") -eq -1) "Un ancla inexistente debe dar -1"
    }
} finally {
    $marca = Get-Date -Format "yyyyMMdd-HHmmss-fff"
    $correctas = @($resultados | Where-Object correcto).Count
    $total = $resultados.Count
    $lineas = @($resultados | ForEach-Object { "[{0}] {1}: {2}" -f $(if ($_.correcto) { "OK" } else { "FALLO" }), $_.nombre, $_.detalle })
    @("=== Guías ($($PSVersionTable.PSEdition) $($PSVersionTable.PSVersion)) ===", "Resultado: $correctas/$total") + $lineas |
        Set-Content -LiteralPath (Join-Path $CarpetaLogs "pruebas-guias-$marca.log") -Encoding UTF8
    $lineas | ForEach-Object { Write-Host $_ }
    Write-Host "Guías: $correctas/$total"
    $base = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\') + '\'
    if ([IO.Path]::GetFullPath($temporal).StartsWith($base + "KitGuiasPruebas ", [StringComparison]::OrdinalIgnoreCase)) { Remove-Item -LiteralPath $temporal -Recurse -Force }
}
if (@($resultados | Where-Object { -not $_.correcto }).Count -gt 0) { exit 1 }
