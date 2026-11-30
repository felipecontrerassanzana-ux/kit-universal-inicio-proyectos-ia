# Generador de informes en PDF

Herramienta opcional. Convierte un informe escrito en Markdown en un HTML autónomo y lo imprime a PDF con Chrome o Edge sin interfaz. Sirve, por ejemplo, para la [plantilla de informe ejecutivo](../../Plantillas/12_INFORME_EJECUTIVO.md).

Requiere Python 3.9 o posterior y Chrome o Edge instalado para el PDF. La conversión de texto a HTML y PDF usa la biblioteca estándar y el navegador local. Para revisar el PDF, `contar_marcas.py --pdf` y `--paginas-png` necesitan PyMuPDF. El tema visual usa Pillow para redimensionar y recortar capturas en bloques `::: pantallas`; el logo en círculo se resuelve con CSS.

PyMuPDF y Pillow son requisitos del kit que el instalador deja instalados (lista única en [`modulos_python.json`](<../modulos_python.json>); a mano, `python -m pip install pymupdf pillow`). Sin PyMuPDF las dos órdenes de revisión salen con error; `/kit-informe` lo confirma antes de empezar.

```text
python generar_pdf.py informe.md --html informe.html --titulo "Título del informe"
python generar_pdf.py informe.md --html informe.html --pdf informe.pdf --titulo "Título" --logo logo.png --color "#1F4E79" --firma "Nombre Apellido|Cargo"
```

## Identidad del proyecto

El kit no guarda logos, colores ni nombres de nadie. Cada proyecto los pasa como parámetros: `--logo`, que se incrusta en el HTML; `--color`, en formato `#RRGGBB`; `--titulo`; y una o más `--firma "Nombre|Cargo"`. El texto del informe y la forma de llamar al generador viven en el proyecto.

## Qué entiende del Markdown

Títulos de uno a cuatro niveles, párrafos, listas con viñetas y numeradas de un nivel, tablas, negrita, cursiva, código en línea, enlaces y líneas horizontales. Lo demás sale como texto. El contenido se escapa: un `<script>` del Markdown no se ejecuta.

## Tema visual

Con `--tema visual` el informe sale con portada, tarjetas de cifras, cajas de color por tipo de mensaje, gráficos de barras, recorridos, diagramas de relación y pantallas incrustadas. Sin la opción, el diseño sigue siendo el sobrio de siempre. El color de todo el tema sale de `--color` (por defecto, un azul oscuro); los datos de los gráficos son los que el informe escribe, sin cálculo ni dato propio.

```text
python generar_pdf.py informe.md --html informe.html --pdf informe.pdf --titulo "Título" --tema visual --color "#0077b6" --logo logo.png --firma "Nombre|Cargo" --paginas-png paginas
```

Los elementos se piden dentro del Markdown con bloques que abren con `::: tipo` y cierran con `:::` (no se anidan). El texto de cada uno se escapa como el resto del informe.

| Bloque | Qué escribir | Qué sale |
|---|---|---|
| `::: hecho`, `decidido`, `necesito`, `propongo`, `limites`, `fuera`, `nota` | Markdown normal | Caja de color con borde a la izquierda; `propongo` en verde, `limites` en ámbar, `decidido` y `fuera` en gris |
| `::: cifras` | Una línea por tarjeta: `- 113 \| productos de ejemplo` | Fila de tarjetas con la cifra grande |
| `::: pasos` | Lista numerada o con viñetas | Pasos con un círculo numerado |
| `::: barras` | `titulo:`, `pie:`, `unidad:`, `maximo:`, `series: A, B` y filas `Etiqueta \| valor \| valor2` | Barras horizontales, una serie o varias, con leyenda. Las cifras salen en formato chileno (`1.234,5`); con `unidad: $`, `CLP` o `pesos` salen como `$6.613`. Los valores se leen con coma decimal y, si traen punto con tres dígitos después (`6.613`), como miles |
| `::: flujo` | `titulo:`, `pie:` y una línea por paso: `Paso \| detalle` | Cadena de cajas con flechas |
| `::: relacion` | `titulo:`, `pie:`, `origen: A \| detalle`, `centro: B \| detalle` y un destino por línea | Una entidad que pasa por un centro hacia varios destinos |
| `::: pantallas` | Una línea por imagen: `carpeta/captura.png \| Título \| Descripción \| alto-máximo` | Capturas en cuadrícula con su texto. Solo lee imágenes dentro de la carpeta del informe |

**Logo en círculo.** `--logo-forma circulo` recorta el logo en círculo, en la portada y en la cabecera. Sirve para un logo con fondo gris o de color, que con el fondo blanco de siempre se ve como un cuadrado.

**Pantallas.** El bloque `::: pantallas` acepta una primera línea `columnas: 1`, `2`, `3` o `4` (por defecto 3); con una o dos columnas las capturas salen más grandes y se leen sus textos. Además, el bloque intenta no quedar separado del párrafo que lo antecede.

**Portada.** Un bloque al inicio del Markdown, entre líneas `---`, con `marca:`, `subtitulo:`, `clave:` (hasta tres, «Grande \| texto»), `para:`, `de:` y `fecha:`. El título es `--titulo`. Sin ese bloque, el informe lleva el encabezado simple con el logo.

**Se aplica solo.** Los títulos `## 3. Texto` y `## Anexo A. Texto` llevan el número o la letra en un círculo; en una tabla, las columnas cuyo encabezado dice «Recomendación» y «Respuesta» salen en verde y en amarillo (y «Sin recomendación» queda en gris), útil para una hoja de decisiones; cada página lleva el título y su número al pie.

**Revisar todas las páginas.** `--paginas-png CARPETA` deja cada página como PNG con PyMuPDF (`pip install pymupdf`), requisito del kit; sin él falla y lo dice. Verlas todas, no una muestra: en una prueba, un número de sección quedó solo al pie de una página, un defecto que solo se vio mirando.

**Dos reglas del tema.** La portada ocupa una página entera y la siguiente empieza sola; es el único salto forzado. Los anexos no fuerzan página, por el cuidado de abajo. Y los gráficos dibujan lo que el informe declara: si una cifra no está en el informe, no hay gráfico.

Origen: un informe real de un proyecto de Felipe armó este diseño sobre el generador. Aquí se reimplementó sin nada de ese proyecto, y cada informe declara lo suyo.

## Contar las marcas «[a confirmar …]»

Un borrador lleva esa marca pegada a cada afirmación que nadie respaldó. Contarlas a ojo falla (se dijeron 26 y eran 27), así que `contar_marcas.py` las cuenta y dice en qué línea está cada una:

```text
python contar_marcas.py informe.md
python contar_marcas.py informe.md --pdf informe.pdf
```

Sale con 0 si no queda ninguna (`RESULTADO: SIN_MARCAS`), con 1 si queda alguna y con 2 si no puede leer un archivo. Con `--pdf` cuenta también las del PDF y las veces que dice «BORRADOR»; necesita PyMuPDF, requisito del kit, y sin él sale con 2. Solo lee los archivos que se le pasan.

## Cuidados con el PDF

- **No forzar saltos de página.** Un salto forzado deja páginas casi vacías cuando el texto anterior cambia de largo. El generador no admite saltos forzados: los títulos no quedan solos al pie y las filas de las tablas no se parten.
- **La firma necesita espacio.** El bloque de firma lleva espacio libre arriba y no se parte entre páginas; si no cabe, pasa entero a la página siguiente.
- **Revisar el PDF entero.** Generarlo no prueba que esté bien: mirarlo página por página antes de entregarlo, según el control de redacción del método de narrativa.

Solo lee el Markdown y el logo indicados, y solo escribe el HTML y el PDF pedidos; no sobrescribe sin `--sobrescribir`. Usa un perfil temporal del navegador, que se borra al terminar.

## Pruebas

```text
python -m unittest discover -s pruebas -v
```

Once casos del diseño sobrio (conversión de Markdown, escape, color, logo, firma, errores de uso y una impresión real a PDF) y veinticuatro del tema visual (bloques, gráficos, escape, límite de carpeta de las imágenes, portada y errores de forma). La impresión real se omite si el equipo no tiene Chrome ni Edge. Origen: un caso real cuyo informe pasó por muchas versiones, con páginas casi vacías por saltos forzados y una firma sin espacio.
