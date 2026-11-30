# Documentos de consulta de la pestaña Guías: cuáles se ofrecen, su Markdown convertido en bloques y la búsqueda
# en todos ellos. No usa la ventana: el dibujo de los bloques está en interfaz/visor.ps1.
# Cubre el Markdown que usa el kit: títulos, párrafos, listas, citas, código, tablas, separadores, negrita,
# cursiva, código en línea y enlaces, incluidos los de la forma [texto](<ruta con espacios>).
# Compatible con Windows PowerShell 5.1 y PowerShell 7.

function Obtener-ListaGuias {
    param([Parameter(Mandatory = $true)][string]$KitRaiz, [Parameter(Mandatory = $true)][string]$CarpetaInstalador)
    $adaptadores = Join-Path $KitRaiz "04_Recursos_Reutilizables\Adaptadores"
    $candidatas = @(
        @{ titulo = "Guía del instalador"; ruta = (Join-Path $CarpetaInstalador "Guía del instalador.md") },
        @{ titulo = "Manual de uso"; ruta = (Join-Path $KitRaiz "MANUAL_USUARIO.md") },
        @{ titulo = "Qué es el kit"; ruta = (Join-Path $KitRaiz "README.md") },
        @{ titulo = "Arquitectura del kit"; ruta = (Join-Path $KitRaiz "Documentos\ARQUITECTURA_DEL_KIT.md") },
        @{ titulo = "Comandos del kit"; ruta = (Join-Path $adaptadores "Comandos_del_kit\README.md") },
        @{ titulo = "Niveles de modelo"; ruta = (Join-Path $adaptadores "NIVELES_DE_MODELO.md") },
        @{ titulo = "Claude Code"; ruta = (Join-Path $adaptadores "Claude_Code\README.md") },
        @{ titulo = "Ahorro de contexto"; ruta = (Join-Path $adaptadores "AHORRO_DE_CONTEXTO.md") },
        @{ titulo = "Modelos de Claude Code"; ruta = (Join-Path $adaptadores "Claude_Code\MODELOS.md") },
        @{ titulo = "ChatGPT Codex"; ruta = (Join-Path $adaptadores "Codex\README.md") },
        @{ titulo = "Modelos de Codex"; ruta = (Join-Path $adaptadores "Codex\MODELOS.md") },
        @{ titulo = "Perfiles de aplicación"; ruta = (Join-Path $adaptadores "PERFILES_DE_APLICACION.md") },
        @{ titulo = "Cambios del kit"; ruta = (Join-Path $KitRaiz "CHANGELOG.md") },
        @{ titulo = "Instalador, detalle técnico"; ruta = (Join-Path $CarpetaInstalador "README.md") }
    )
    return @($candidatas | Where-Object { Test-Path -LiteralPath $_.ruta -PathType Leaf } | ForEach-Object { [PSCustomObject]$_ })
}

# --- Texto en línea ---

$script:PatronEnLinea = '(?<codigo>`(?<ct>[^`]+)`)' +
    '|(?<imagen>!\[(?<alt>[^\]]*)\]\((?:<[^>]*>|[^)\s]*)\))' +
    '|(?<enlace>\[(?<et>[^\]]+)\]\((?<destino><[^>]*>|[^)\s]+)\))' +
    '|(?<negrita>\*\*(?<bt>.+?)\*\*)' +
    '|(?<cursiva>(?<![\*\w])\*(?<it>[^*\s][^*]*?)\*(?![\*\w]))'

function Nuevo-Segmento {
    param([string]$Texto, [bool]$Negrita = $false, [bool]$Cursiva = $false, [bool]$Codigo = $false, [string]$Enlace = "")
    return [PSCustomObject]@{ texto = $Texto; negrita = $Negrita; cursiva = $Cursiva; codigo = $Codigo; enlace = $Enlace }
}

function Dividir-EnLinea {
    # Parte un texto en segmentos con su formato. Negrita, cursiva y enlaces pueden llevar código adentro.
    param([string]$Texto)
    $segmentos = [System.Collections.Generic.List[object]]::new()
    if (-not $Texto) { return @() }
    $posicion = 0
    foreach ($m in [regex]::Matches($Texto, $script:PatronEnLinea)) {
        if ($m.Index -gt $posicion) { $segmentos.Add((Nuevo-Segmento -Texto $Texto.Substring($posicion, $m.Index - $posicion))) }
        if ($m.Groups["codigo"].Success) {
            $segmentos.Add((Nuevo-Segmento -Texto $m.Groups["ct"].Value -Codigo $true))
        } elseif ($m.Groups["imagen"].Success) {
            $segmentos.Add((Nuevo-Segmento -Texto ("[imagen: " + $m.Groups["alt"].Value + "]") -Cursiva $true))
        } elseif ($m.Groups["enlace"].Success) {
            $destino = $m.Groups["destino"].Value.Trim("<", ">")
            foreach ($s in Dividir-EnLinea $m.Groups["et"].Value) { $s.enlace = $destino; $segmentos.Add($s) }
        } elseif ($m.Groups["negrita"].Success) {
            foreach ($s in Dividir-EnLinea $m.Groups["bt"].Value) { $s.negrita = $true; $segmentos.Add($s) }
        } elseif ($m.Groups["cursiva"].Success) {
            foreach ($s in Dividir-EnLinea $m.Groups["it"].Value) { $s.cursiva = $true; $segmentos.Add($s) }
        }
        $posicion = $m.Index + $m.Length
    }
    if ($posicion -lt $Texto.Length) { $segmentos.Add((Nuevo-Segmento -Texto $Texto.Substring($posicion))) }
    return @($segmentos)
}

function Quitar-MarcasEnLinea {
    param([string]$Texto)
    return ((Dividir-EnLinea $Texto) | ForEach-Object { $_.texto }) -join ""
}

# --- Bloques ---

function Nuevo-Bloque {
    param([string]$Tipo, [string]$Texto = "", [int]$Nivel = 0, [string]$Marcador = "", [object[]]$Filas = @())
    return [PSCustomObject]@{ tipo = $Tipo; texto = $Texto; nivel = $Nivel; marcador = $Marcador; filas = $Filas; indice = 0 }
}

function Dividir-FilaTabla {
    param([string]$Linea)
    $contenido = $Linea.Trim()
    if ($contenido.StartsWith("|")) { $contenido = $contenido.Substring(1) }
    if ($contenido.EndsWith("|") -and -not $contenido.EndsWith("\|")) { $contenido = $contenido.Substring(0, $contenido.Length - 1) }
    return @([regex]::Split($contenido, '(?<!\\)\|') | ForEach-Object { $_.Replace("\|", "|").Trim() })
}

function Convertir-MarkdownABloques {
    param([string]$Texto)
    $lineas = @(($Texto -replace "`r`n", "`n") -split "`n")
    $bloques = [System.Collections.Generic.List[object]]::new()
    $parrafo = [System.Collections.Generic.List[string]]::new()
    $patronItem = '^(?<sangria>\s*)(?<marca>[-*+]|\d+[.)])\s+(?<texto>.*)$'
    # Lo sangrado bajo un elemento de lista (citas, párrafos, código) pertenece a él: lleva su nivel más uno.
    $contexto = @{ nivel = 0; parrafo = 0 }
    $nivelDe = { param($Linea) if ($Linea -match '^\s{2,}' -and $contexto.nivel -gt 0) { $contexto.nivel } else { 0 } }
    $cerrarParrafo = {
        if ($parrafo.Count -gt 0) { $bloques.Add((Nuevo-Bloque -Tipo "parrafo" -Nivel $contexto.parrafo -Texto (($parrafo -join " ").Trim()))); $parrafo.Clear() }
    }
    $i = 0
    while ($i -lt $lineas.Count) {
        $linea = $lineas[$i].TrimEnd()
        $recortada = $linea.TrimStart()
        if ($recortada.StartsWith('```')) {
            & $cerrarParrafo
            $nivelCodigo = & $nivelDe $linea
            $codigo = [System.Collections.Generic.List[string]]::new()
            $i++
            while ($i -lt $lineas.Count -and -not $lineas[$i].TrimStart().StartsWith('```')) { $codigo.Add($lineas[$i].TrimEnd()); $i++ }
            $bloques.Add((Nuevo-Bloque -Tipo "codigo" -Nivel $nivelCodigo -Texto (($codigo | ForEach-Object { if ($nivelCodigo -gt 0) { $_ -replace '^\s{1,3}', '' } else { $_ } }) -join "`n")))
            $i++
            continue
        }
        if (-not $recortada) {
            & $cerrarParrafo
            # Una línea en blanco dentro de una lista: si lo que sigue va sangrado y no es otro elemento, continúa el último.
            $ultimo = if ($bloques.Count -gt 0) { $bloques[$bloques.Count - 1] } else { $null }
            $j = $i + 1
            while ($j -lt $lineas.Count -and -not $lineas[$j].Trim()) { $j++ }
            if ($ultimo -and $ultimo.tipo -eq "item" -and $j -lt $lineas.Count -and $lineas[$j] -match '^\s{2,}\S' -and $lineas[$j] -notmatch $patronItem -and $lineas[$j] -notmatch '^\s*>' -and -not $lineas[$j].TrimStart().StartsWith('```')) {
                $ultimo.texto += "`n" + $lineas[$j].Trim()
                $i = $j + 1
                continue
            }
            $i++
            continue
        }
        if ($recortada -match '^</?(p|div)(\s[^>]*)?>$') {
            # Las etiquetas que solo centran un bloque (<p align="center">...</p>) no se muestran: el visor ya centra el bloque.
            & $cerrarParrafo
            $i++
            continue
        }
        if ($recortada -match '^<picture\b') {
            # Un bloque <picture> (imagen según el tema) se muestra como la imagen de Markdown, con el texto alternativo de su <img>.
            & $cerrarParrafo
            $html = [System.Collections.Generic.List[string]]::new()
            while ($i -lt $lineas.Count) {
                $html.Add($lineas[$i]); $i++
                if ($html[$html.Count - 1] -match '</picture>') { break }
            }
            $alt = if (($html -join " ") -match '<img\b[^>]*\balt="(?<alt>[^"]*)"') { ([string]$Matches["alt"]).Replace("]", ")").Replace("[", "(") } else { "" }
            $bloques.Add((Nuevo-Bloque -Tipo "parrafo" -Nivel (& $nivelDe $linea) -Texto ("![" + $alt + "](imagen)")))
            continue
        }
        if ($linea -match '^(?<marcas>#{1,6})\s+(?<texto>.*?)\s*#*\s*$') {
            & $cerrarParrafo
            $contexto.nivel = 0
            $bloques.Add((Nuevo-Bloque -Tipo "titulo" -Nivel ([string]$Matches["marcas"]).Length -Texto ([string]$Matches["texto"])))
            $i++
            continue
        }
        if ($linea -match '^\s*(-{3,}|\*{3,}|_{3,})\s*$' -and $parrafo.Count -eq 0) {
            $contexto.nivel = 0
            $bloques.Add((Nuevo-Bloque -Tipo "separador"))
            $i++
            continue
        }
        if ($recortada.StartsWith("|") -and ($i + 1) -lt $lineas.Count -and $lineas[$i + 1] -match '^\s*\|?\s*:?-{2,}') {
            & $cerrarParrafo
            $contexto.nivel = 0
            $filas = [System.Collections.Generic.List[object]]::new()
            $filas.Add((Dividir-FilaTabla $linea))
            $i += 2
            while ($i -lt $lineas.Count -and $lineas[$i].TrimStart().StartsWith("|")) { $filas.Add((Dividir-FilaTabla $lineas[$i])); $i++ }
            $bloques.Add((Nuevo-Bloque -Tipo "tabla" -Filas @($filas)))
            continue
        }
        if ($recortada -match '^>\s?(?<texto>.*)$') {
            & $cerrarParrafo
            $nivelCita = & $nivelDe $linea
            if ($nivelCita -eq 0) { $contexto.nivel = 0 }
            $cita = [System.Collections.Generic.List[string]]::new()
            while ($i -lt $lineas.Count -and $lineas[$i].TrimStart() -match '^>\s?(?<texto>.*)$') { $cita.Add(([string]$Matches["texto"]).Trim()); $i++ }
            $bloques.Add((Nuevo-Bloque -Tipo "cita" -Nivel $nivelCita -Texto (($cita | Where-Object { $_ }) -join " ")))
            continue
        }
        if ($linea -match $patronItem) {
            & $cerrarParrafo
            # Los grupos se leen antes de cualquier otro -match, que reemplazaría $Matches.
            $marca = ([string]$Matches["marca"])
            $sangria = ([string]$Matches["sangria"])
            $textoItem = ([string]$Matches["texto"])
            $marcador = if ($marca -match '^\d') { $marca.TrimEnd(")").TrimEnd(".") + "." } else { "•" }
            $nivel = [int][Math]::Floor($sangria.Replace("`t", "    ").Length / 2)
            $bloques.Add((Nuevo-Bloque -Tipo "item" -Nivel $nivel -Marcador $marcador -Texto $textoItem))
            $contexto.nivel = $nivel + 1
            $i++
            continue
        }
        # Línea sangrada pegada a un elemento de lista: lo continúa.
        $ultimo = if ($bloques.Count -gt 0) { $bloques[$bloques.Count - 1] } else { $null }
        if ($parrafo.Count -eq 0 -and $ultimo -and $ultimo.tipo -eq "item" -and $linea -match '^\s{2,}\S') {
            $ultimo.texto += " " + $recortada
            $i++
            continue
        }
        if ($parrafo.Count -eq 0) {
            $contexto.parrafo = & $nivelDe $linea
            if ($contexto.parrafo -eq 0) { $contexto.nivel = 0 }
        }
        $parrafo.Add($recortada)
        $i++
    }
    & $cerrarParrafo
    for ($n = 0; $n -lt $bloques.Count; $n++) { $bloques[$n].indice = $n }
    return @($bloques)
}

function Obtener-TextoBloque {
    param([Parameter(Mandatory = $true)][object]$Bloque)
    switch ($Bloque.tipo) {
        "codigo" { return $Bloque.texto }
        "tabla" { return (@($Bloque.filas | ForEach-Object { (@($_) | ForEach-Object { Quitar-MarcasEnLinea $_ }) -join " | " }) -join "`n") }
        "separador" { return "" }
        default { return (Quitar-MarcasEnLinea $Bloque.texto) }
    }
}

# --- Búsqueda ---

function Normalizar-ParaBuscar {
    # Sin tildes y en minúsculas: «sesion» encuentra «sesión». Conserva el largo del texto original escrito con
    # caracteres compuestos, como los de los documentos del kit, para poder recortar el fragmento.
    param([string]$Texto)
    if (-not $Texto) { return "" }
    $descompuesto = $Texto.Normalize([Text.NormalizationForm]::FormD)
    $limpio = New-Object System.Text.StringBuilder
    foreach ($caracter in $descompuesto.ToCharArray()) {
        if ([Globalization.CharUnicodeInfo]::GetUnicodeCategory($caracter) -ne [Globalization.UnicodeCategory]::NonSpacingMark) { [void]$limpio.Append($caracter) }
    }
    return $limpio.ToString().Normalize([Text.NormalizationForm]::FormC).ToLowerInvariant()
}

function Buscar-EnGuias {
    <#
      Busca un texto en todas las guías. Devuelve, por cada bloque que lo contiene, el documento, la sección
      (el último título antes del bloque), un fragmento alrededor de lo encontrado y el índice del bloque.
    #>
    param(
        [Parameter(Mandatory = $true)][object[]]$Guias,
        [Parameter(Mandatory = $true)][string]$Termino,
        [hashtable]$Cache = @{},
        [int]$Maximo = 200
    )
    $buscado = Normalizar-ParaBuscar $Termino.Trim()
    $resultados = [System.Collections.Generic.List[object]]::new()
    if ($buscado.Length -lt 2) { return @() }
    foreach ($guia in $Guias) {
        if (-not $Cache.ContainsKey($guia.ruta)) { $Cache[$guia.ruta] = Convertir-MarkdownABloques (Get-Content -LiteralPath $guia.ruta -Raw -Encoding UTF8) }
        $seccion = ""
        foreach ($bloque in $Cache[$guia.ruta]) {
            if ($bloque.tipo -eq "titulo") { $seccion = Quitar-MarcasEnLinea $bloque.texto }
            $texto = (Obtener-TextoBloque $bloque) -replace "\s+", " "
            $posicion = (Normalizar-ParaBuscar $texto).IndexOf($buscado)
            if ($posicion -lt 0) { continue }
            $desde = [Math]::Max(0, $posicion - 40)
            $hasta = [Math]::Min($texto.Length, $posicion + $buscado.Length + 60)
            $fragmento = $texto.Substring($desde, $hasta - $desde).Trim()
            if ($desde -gt 0) { $fragmento = "…" + $fragmento }
            if ($hasta -lt $texto.Length) { $fragmento += "…" }
            $resultados.Add([PSCustomObject]@{
                titulo = $guia.titulo; ruta = $guia.ruta; seccion = $seccion; fragmento = $fragmento; indice = $bloque.indice
                etiqueta = "$($guia.titulo)$(if ($seccion) { ' › ' + $seccion })`n$fragmento"
            })
            if ($resultados.Count -ge $Maximo) { return @($resultados) }
        }
    }
    return @($resultados)
}

function Resolver-EnlaceGuia {
    # A dónde lleva un enlace de una guía: una página web, otro documento Markdown del kit (con su sección, si la
    # trae) u otro archivo o carpeta. Las rutas relativas se resuelven desde la carpeta del documento que se lee.
    param([Parameter(Mandatory = $true)][string]$Destino, [Parameter(Mandatory = $true)][string]$DocumentoActual)
    if ($Destino -match '^(https?|mailto):') { return [PSCustomObject]@{ tipo = "web"; ruta = $Destino; ancla = "" } }
    $partes = $Destino.Split("#", 2)
    $ancla = if ($partes.Count -gt 1) { $partes[1] } else { "" }
    if (-not $partes[0]) { return [PSCustomObject]@{ tipo = "ancla"; ruta = $DocumentoActual; ancla = $ancla } }
    $relativa = [Uri]::UnescapeDataString($partes[0]).Replace("/", "\")
    $ruta = [IO.Path]::GetFullPath((Join-Path (Split-Path -Parent $DocumentoActual) $relativa))
    $tipo = if (-not (Test-Path -LiteralPath $ruta)) { "inexistente" } elseif ($ruta -match '\.md$') { "documento" } else { "archivo" }
    return [PSCustomObject]@{ tipo = $tipo; ruta = $ruta; ancla = $ancla }
}

function Buscar-IndiceAncla {
    # El bloque de título que corresponde a un ancla de GitHub (#mi-titulo), o -1.
    param([object[]]$Bloques, [string]$Ancla)
    if (-not $Ancla) { return -1 }
    $buscada = [Uri]::UnescapeDataString($Ancla).ToLowerInvariant()
    foreach ($bloque in $Bloques) {
        if ($bloque.tipo -ne "titulo") { continue }
        $slug = ((Quitar-MarcasEnLinea $bloque.texto).ToLowerInvariant() -replace '[^\w\- ]', '').Replace(" ", "-")
        if ($slug -eq $buscada) { return $bloque.indice }
    }
    return -1
}
