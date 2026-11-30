# Verificación de citas

Recurso opcional con una herramienta, `verificar_citas.py`. Es la «verificación por código» del método de [investigación con muchas fuentes](../../../02_Metodos_Transversales/Investigacion/INVESTIGACION_CON_MUCHAS_FUENTES.md): comprueba, sobre fuentes que ya se descargaron a archivos, que cada cita de una investigación aparece en su fuente. Lo hace un programa y no la IA que escribió la cita.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux. No usa la red, a propósito: las páginas se descargan aparte, con las reglas de consultas públicas del método, y esta herramienta solo lee archivos. No modifica nada.

## Cómo se usa

Las entradas van en un archivo JSON, una por afirmación, con los campos del método:

```json
[
  {
    "pregunta": "¿Cuánta potencia entrega cada puerto?",
    "afirmacion": "Cada puerto entrega hasta 30 W",
    "fuente": "fuentes/ficha-switch.txt",
    "direccion": "https://ejemplo.org/ficha-switch",
    "cita": "Tabla de puertos: \"entrega hasta 30 W por puerto\"",
    "fecha": "2026-11-08",
    "confianza": "alta"
  }
]
```

```text
python verificar_citas.py citas.json
python verificar_citas.py citas.json --fuentes CARPETA
```

- `fuente` es el archivo de texto donde se guardó la página; su ruta es relativa a la carpeta de `citas.json`, o a `--fuentes` si se indica. `direccion` es opcional y no se comprueba.
- De la `cita` se comprueban las frases entre comillas; lo que va fuera de ellas, como la ubicación («Tabla de puertos»), no. Si la cita no tiene comillas, se busca entera.
- `confianza` es `alta`, `media` o `baja`. El archivo puede ser una lista o un objeto con la lista en `entradas`.

## Qué dice de cada entrada

| Estado | Significa |
|---|---|
| `VERIFICADA` | Todas las frases de la cita aparecen en el archivo de la fuente |
| `FRASE_AUSENTE` | Alguna frase no aparece; se nombra. Se corrige o la afirmación pasa a «no confirmado» |
| `FUENTE_SIN_LEER` | El archivo de la fuente no existe, no se puede leer o está vacío |
| `INCOMPLETA` | Falta un campo de los obligatorios o la confianza no es alta, media o baja |

Al final cuenta cuántas quedaron verificadas. Termina en 0 si todas, en 1 si alguna no y en 2 si `citas.json` no se puede leer. Una frase de menos de 15 caracteres se avisa con `!` aunque aparezca, porque una frase así coincide casi por azar.

## Cómo compara

Sin distinguir mayúsculas y normalizando: espacios y saltos de línea, guiones de distinto largo, tildes compuestas, caracteres invisibles (guion blando, espacio de ancho cero) y comillas de cualquier tipo, que no cuentan ni en la cita ni en la fuente. Un archivo con bytes que no son UTF-8 se lee igual, con los caracteres inválidos reemplazados.

## Lo que no hace

Dice que el texto está donde se afirma, no que la fuente tenga razón ni que la cita esté bien interpretada: eso sigue siendo de quien investiga y de la persona que decide. Tampoco sabe si el archivo de la fuente es de verdad la página que la entrada dice: la dirección y la fecha son lo que el método pide guardar junto al archivo. Si la fuente es HTML sin limpiar, el texto puede estar partido por etiquetas y una frase presente en la página no coincidir; se guarda como texto.
