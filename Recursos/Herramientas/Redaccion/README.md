# Revisión automática de redacción

Herramienta opcional para el «Control de redacción antes de entregar a terceros» del método de [narrativa y continuidad de lectura](../../../02_Metodos_Transversales/NARRATIVA_Y_CONTINUIDAD_DE_LECTURA.md). Señala en un documento Markdown o de texto lo que una relectura suele dejar pasar después de varias versiones. No modifica nada.

Requiere Python 3.9 o posterior, sin dependencias externas.

```text
python revision_redaccion.py informe.md
python revision_redaccion.py informe.md anexo.md --max-palabras 35
```

## Qué señala

| Hallazgo | Qué es |
|---|---|
| Palabra repetida | Una misma palabra de cuatro letras o más dos veces en una oración. No cuenta artículos, preposiciones ni palabras muy comunes, e ignora tildes y mayúsculas |
| Oración larga | Más de 30 palabras; `--max-palabras` cambia el límite |
| Oración repetida | La misma oración, de seis palabras o más, en dos lugares del documento |
| Resumen copiado | Una oración de una sección cuyo título contiene «Resumen» que repite seis o más palabras seguidas del cuerpo |

Omite los bloques de código y las tablas. Cada elemento de una lista cuenta como una oración aparte.

Termina con código 0 si no encuentra nada, 1 si hay hallazgos y 2 si un archivo no existe.

## Qué no hace

- No decide: una repetición puede ser énfasis deliberado, y una oración de 32 palabras puede estar bien. Cada hallazgo es un candidato para que una persona lo mire.
- No revisa el sentido, el orden del relato, las fechas contradictorias ni si las tablas siguen ese orden.
- No revisa el PDF: títulos sueltos al pie, páginas casi vacías o el espacio de la firma se miran en el archivo final.

## Pruebas

```text
python -m unittest discover -s pruebas -v
```

Trece casos con textos sintéticos. Omite la cabecera YAML al inicio de un archivo. Origen: un caso real en el que un informe pasó por muchas versiones y llegó con redundancias y palabras repetidas en una misma línea.
