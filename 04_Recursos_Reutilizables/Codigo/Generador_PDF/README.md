# Generador de informes en PDF

Herramienta opcional. Convierte un informe escrito en Markdown en un HTML autónomo y lo imprime a PDF con Chrome o Edge sin interfaz. Sirve, por ejemplo, para la [plantilla de informe ejecutivo](../../Plantillas/12_INFORME_EJECUTIVO.md).

Requiere Python 3.9 o posterior, sin dependencias externas, y Chrome o Edge instalado para el PDF.

```text
python generar_pdf.py informe.md --html informe.html --titulo "Título del informe"
python generar_pdf.py informe.md --html informe.html --pdf informe.pdf --titulo "Título" --logo logo.png --color "#1F4E79" --firma "Nombre Apellido|Cargo"
```

## Identidad del proyecto

El kit no guarda logos, colores ni nombres de nadie. Cada proyecto los pasa como parámetros: `--logo`, que se incrusta en el HTML; `--color`, en formato `#RRGGBB`; `--titulo`; y una o más `--firma "Nombre|Cargo"`. El texto del informe y la forma de llamar al generador viven en el proyecto.

## Qué entiende del Markdown

Títulos de uno a cuatro niveles, párrafos, listas con viñetas y numeradas de un nivel, tablas, negrita, cursiva, código en línea, enlaces y líneas horizontales. Lo demás sale como texto. El contenido se escapa: un `<script>` del Markdown no se ejecuta.

## Cuidados con el PDF

- **No forzar saltos de página.** Un salto forzado deja páginas casi vacías cuando el texto anterior cambia de largo. El generador no admite saltos forzados: los títulos no quedan solos al pie y las filas de las tablas no se parten.
- **La firma necesita espacio.** El bloque de firma lleva espacio libre arriba y no se parte entre páginas; si no cabe, pasa entero a la página siguiente.
- **Revisar el PDF entero.** Generarlo no prueba que esté bien: mirarlo página por página antes de entregarlo, según el control de redacción del método de narrativa.

Solo lee el Markdown y el logo indicados, y solo escribe el HTML y el PDF pedidos; no sobrescribe sin `--sobrescribir`. Usa un perfil temporal del navegador, que se borra al terminar.

## Pruebas

```text
python -m unittest discover -s pruebas -v
```

Diez casos: conversión de Markdown, escape, color, logo, firma, errores de uso y una impresión real a PDF, que se omite si el equipo no tiene Chrome ni Edge. Origen: un caso real cuyo informe pasó por muchas versiones, con páginas casi vacías por saltos forzados y una firma sin espacio.
