# Dibuja en un FlowDocument de WPF los bloques de modulos/documentos.ps1, con los colores de la ventana.
# Necesita PresentationFramework cargado. Al pulsar un enlace llama a Abrir-EnlaceGuia, que define quien lo use.
# Compatible con Windows PowerShell 5.1 y PowerShell 7.

$script:ColoresGuia = @{
    texto = "#E6E6E6"; suave = "#A9ADB4"; titulo = "#FFFFFF"; enlace = "#6EA8FE"
    codigoFondo = "#1E1F22"; borde = "#3F4248"; encabezadoTabla = "#33363C"; resaltado = "#4D4120"
}

function Obtener-Pincel {
    param([string]$Color)
    return [System.Windows.Media.BrushConverter]::new().ConvertFromString($Color)
}

function Agregar-EnLineaGuia {
    # Agrega a una colección de elementos en línea los segmentos del texto, con su formato y sus enlaces.
    param([Parameter(Mandatory = $true)][object]$Destino, [string]$Texto)
    $lineas = @($Texto -split "`n")
    for ($n = 0; $n -lt $lineas.Count; $n++) {
        if ($n -gt 0) { $Destino.Add((New-Object System.Windows.Documents.LineBreak)) }
        foreach ($segmento in Dividir-EnLinea $lineas[$n]) {
            $trozo = [System.Windows.Documents.Run]::new([string]$segmento.texto)
            if ($segmento.negrita) { $trozo.FontWeight = [System.Windows.FontWeights]::SemiBold }
            if ($segmento.cursiva) { $trozo.FontStyle = [System.Windows.FontStyles]::Italic }
            if ($segmento.codigo) {
                $trozo.FontFamily = [System.Windows.Media.FontFamily]::new("Consolas")
                $trozo.Background = Obtener-Pincel $script:ColoresGuia.codigoFondo
            }
            if ($segmento.enlace) {
                $enlace = [System.Windows.Documents.Hyperlink]::new($trozo)
                $enlace.Foreground = Obtener-Pincel $script:ColoresGuia.enlace
                $enlace.Tag = $segmento.enlace
                $enlace.ToolTip = $segmento.enlace
                $enlace.Add_Click({ Abrir-EnlaceGuia ([string]$this.Tag) })
                $Destino.Add($enlace)
            } else {
                $Destino.Add($trozo)
            }
        }
    }
}

function Nuevo-ParrafoGuia {
    param([string]$Texto, [double]$Tamano = 13, [string]$Color = "", [bool]$Negrita = $false)
    $parrafo = New-Object System.Windows.Documents.Paragraph
    $parrafo.FontSize = $Tamano
    $parrafo.Margin = New-Object System.Windows.Thickness 0, 0, 0, 8
    if ($Color) { $parrafo.Foreground = Obtener-Pincel $Color }
    if ($Negrita) { $parrafo.FontWeight = [System.Windows.FontWeights]::SemiBold }
    Agregar-EnLineaGuia -Destino $parrafo.Inlines -Texto $Texto
    return $parrafo
}

function Nuevo-TablaGuia {
    param([object[]]$Filas)
    $tabla = New-Object System.Windows.Documents.Table
    $tabla.CellSpacing = 0
    $tabla.Margin = New-Object System.Windows.Thickness 0, 0, 0, 10
    $tabla.BorderBrush = Obtener-Pincel $script:ColoresGuia.borde
    $tabla.BorderThickness = New-Object System.Windows.Thickness 1
    $columnas = ($Filas | ForEach-Object { @($_).Count } | Measure-Object -Maximum).Maximum
    for ($n = 0; $n -lt $columnas; $n++) { $tabla.Columns.Add((New-Object System.Windows.Documents.TableColumn)) }
    $grupo = New-Object System.Windows.Documents.TableRowGroup
    $primera = $true
    foreach ($fila in $Filas) {
        $filaTabla = New-Object System.Windows.Documents.TableRow
        if ($primera) { $filaTabla.Background = Obtener-Pincel $script:ColoresGuia.encabezadoTabla }
        foreach ($celda in @($fila)) {
            $parrafo = Nuevo-ParrafoGuia -Texto $celda -Tamano 12 -Negrita $primera
            $parrafo.Margin = New-Object System.Windows.Thickness 0
            $celdaTabla = [System.Windows.Documents.TableCell]::new($parrafo)
            $celdaTabla.BorderBrush = Obtener-Pincel $script:ColoresGuia.borde
            $celdaTabla.BorderThickness = New-Object System.Windows.Thickness 0.5
            $celdaTabla.Padding = New-Object System.Windows.Thickness 6, 3, 6, 3
            $filaTabla.Cells.Add($celdaTabla)
        }
        $grupo.Rows.Add($filaTabla)
        $primera = $false
    }
    $tabla.RowGroups.Add($grupo)
    return $tabla
}

function Nuevo-DocumentoGuia {
    <#
      Devuelve el documento y un mapa del índice de cada bloque a su elemento, para llevar la vista a un
      resultado de búsqueda o a una sección.
    #>
    param([Parameter(Mandatory = $true)][AllowEmptyCollection()][object[]]$Bloques)
    $documento = New-Object System.Windows.Documents.FlowDocument
    $documento.Background = Obtener-Pincel "#2B2D31"
    $documento.Foreground = Obtener-Pincel $script:ColoresGuia.texto
    $documento.FontFamily = [System.Windows.Media.FontFamily]::new("Segoe UI")
    $documento.FontSize = 13
    $documento.PagePadding = New-Object System.Windows.Thickness 16, 12, 16, 12
    $documento.LineHeight = 20
    # FlowDocument justifica por omisión: en celdas angostas y en código abre espacios grandes entre palabras.
    $documento.TextAlignment = [System.Windows.TextAlignment]::Left
    $mapa = @{}
    $tamanos = @{ 1 = 22; 2 = 18; 3 = 15.5; 4 = 14; 5 = 13; 6 = 13 }
    foreach ($bloque in $Bloques) {
        $elemento = $null
        switch ($bloque.tipo) {
            "titulo" {
                $elemento = Nuevo-ParrafoGuia -Texto $bloque.texto -Tamano $tamanos[[int]$bloque.nivel] -Color $script:ColoresGuia.titulo -Negrita $true
                $elemento.Margin = New-Object System.Windows.Thickness 0, $(if ($bloque.nivel -le 2) { 14 } else { 10 }), 0, 6
            }
            "parrafo" { $elemento = Nuevo-ParrafoGuia -Texto $bloque.texto }
            "item" {
                $elemento = Nuevo-ParrafoGuia -Texto $bloque.texto
                $marca = [System.Windows.Documents.Run]::new($bloque.marcador + "  ")
                if ($elemento.Inlines.FirstInline) { $elemento.Inlines.InsertBefore($elemento.Inlines.FirstInline, $marca) } else { $elemento.Inlines.Add($marca) }
                $elemento.Margin = New-Object System.Windows.Thickness (18 + 18 * [int]$bloque.nivel), 0, 0, 4
                $elemento.TextIndent = -14
            }
            "cita" {
                $elemento = Nuevo-ParrafoGuia -Texto $bloque.texto -Color $script:ColoresGuia.suave
                $elemento.BorderBrush = Obtener-Pincel $script:ColoresGuia.borde
                $elemento.BorderThickness = New-Object System.Windows.Thickness 3, 0, 0, 0
                $elemento.Padding = New-Object System.Windows.Thickness 10, 2, 0, 2
            }
            "codigo" {
                $elemento = New-Object System.Windows.Documents.Paragraph
                $elemento.FontFamily = [System.Windows.Media.FontFamily]::new("Consolas")
                $elemento.FontSize = 12
                $elemento.Background = Obtener-Pincel $script:ColoresGuia.codigoFondo
                $elemento.Padding = New-Object System.Windows.Thickness 10, 6, 10, 6
                $elemento.Margin = New-Object System.Windows.Thickness 0, 0, 0, 10
                $lineas = @($bloque.texto -split "`n")
                for ($n = 0; $n -lt $lineas.Count; $n++) {
                    if ($n -gt 0) { $elemento.Inlines.Add((New-Object System.Windows.Documents.LineBreak)) }
                    $elemento.Inlines.Add([System.Windows.Documents.Run]::new([string]$lineas[$n]))
                }
            }
            "tabla" { $elemento = Nuevo-TablaGuia -Filas $bloque.filas }
            "separador" {
                $elemento = New-Object System.Windows.Documents.Paragraph
                $elemento.BorderBrush = Obtener-Pincel $script:ColoresGuia.borde
                $elemento.BorderThickness = New-Object System.Windows.Thickness 0, 0, 0, 1
                $elemento.Margin = New-Object System.Windows.Thickness 0, 4, 0, 12
            }
        }
        if ($null -ne $elemento -and $bloque.tipo -in @("parrafo", "cita", "codigo") -and [int]$bloque.nivel -gt 0) {
            $m = $elemento.Margin
            $elemento.Margin = New-Object System.Windows.Thickness (18 * [int]$bloque.nivel), $m.Top, $m.Right, $m.Bottom
        }
        if ($null -ne $elemento) { $documento.Blocks.Add($elemento); $mapa[[int]$bloque.indice] = $elemento }
    }
    return [PSCustomObject]@{ Documento = $documento; Mapa = $mapa }
}
