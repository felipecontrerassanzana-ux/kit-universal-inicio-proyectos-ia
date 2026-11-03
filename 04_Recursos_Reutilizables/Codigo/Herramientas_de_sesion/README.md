# Herramientas de sesión

Recurso opcional. Hace en código lo mecánico del cierre de una sesión, para que la IA no gaste tokens en ello y no se equivoque. Hoy tiene una orden, `bitacora`; el [roadmap](../../../Mantenimiento/ROADMAP_KIT.md) (RK-68) anota las que siguen. El comando `/kit-cierre` la usa en su paso de bitácora.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## `bitacora`

Agrega una línea a `BITACORA_SESIONES.md` con la fecha y la hora de cierre. **Las toma del reloj del equipo y no admite otras**: en una sesión real la IA escribió una hora inventada, y esta orden existe para que eso no pase.

```text
python sesion.py bitacora "Lo que se hizo en la sesión, en una frase." [--proyecto RUTA] [--simular]
```

- Sin `--proyecto`, trabaja sobre la carpeta actual.
- Si el proyecto ya tiene un `BITACORA_SESIONES.md`, usa el más cercano a la raíz. Si no, lo crea junto a `MEMORIA_PERSISTENTE.md` o, si tampoco existe, en la raíz.
- La línea queda como `| 2026-11-03 | 18:07 | frase |`. El texto se reduce a una sola línea y las barras verticales se escapan para no romper la tabla.
- Conserva los saltos de línea del archivo (LF o CRLF) y no cambia nada más que esa línea nueva al final.
- `--simular` muestra la línea sin escribirla.
- Si el archivo existe y no termina en una tabla, no lo toca y sale con código 2. También sale con 2 si el texto está vacío o la carpeta no existe.

Un proyecto que registra sus sesiones en otro documento, con otra forma, sigue usándolo: esta orden solo escribe `BITACORA_SESIONES.md`.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

Doce casos sobre carpetas temporales: creación junto a la memoria y en la raíz, elección de la bitácora más cercana, agregar sin tocar lo anterior, saltos de línea CRLF, archivo sin salto final, texto en una línea con barras escapadas, texto vacío, archivo que no es una tabla, `--simular`, que la orden toma la hora del reloj y rechaza `--hora`, y carpeta inexistente.

El 2026-11-03 se ejecutó la orden instalada en `/kit-cierre` desde bash, Windows PowerShell 5.1 y PowerShell 7 (en simulación sobre el propio kit). No se ha probado en un cierre real de un proyecto.
