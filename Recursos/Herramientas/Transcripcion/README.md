# Transcripción de audio y video

Recurso opcional con una herramienta, `transcribir.py`, que pasa a texto notas de voz, audios y videos. Todo ocurre en el equipo: el audio no se envía a ningún servicio. Existe porque una sesión, al pedirle transcribir un audio, no halló una herramienta en el kit y armó por su cuenta un entorno aislado; con esto hay un solo lugar, que se instala una vez y sirve a todos los proyectos.

`transcribir.py` requiere Python 3.9 o posterior y solo usa su biblioteca estándar. A diferencia de las demás herramientas del kit, el trabajo lo hace un motor externo, [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (licencia MIT), que no se instala en el Python del equipo ni en ningún proyecto, sino en un entorno propio. No necesita ffmpeg: decodifica el audio con PyAV, que viene con el motor. Usa la red dos veces: al instalar el motor y la primera vez que se usa cada modelo de voz, para bajarlo. Después funciona sin red.

## Qué instala y dónde

`python transcribir.py instalar` crea un entorno virtual de Python en `~/.kit-universal/transcripcion/venv` e instala ahí faster-whisper y sus dependencias. Los modelos de voz se guardan al lado, en `~/.kit-universal/transcripcion/modelos`. La variable de entorno `KIT_TRANSCRIPCION_DIR` cambia esa carpeta. Para desinstalarlo se borra la carpeta: nada más del equipo cambia.

Instalar pide la autorización de la persona, porque baja programas de internet y ocupa espacio. `instalar --simular` muestra las órdenes sin ejecutar nada.

| Qué | Tamaño observado |
|---|---|
| El entorno con el motor (Windows 11, Python 3.14) | 290 MB |
| El modelo `small`, que es el predeterminado | 464 MB |

Se fija `av` por debajo de la versión 19: en la prueba del 2026-11-12, `pip install faster-whisper` a secas eligió `av` 19, que quitó un parámetro que faster-whisper 1.2.1 sigue usando, y toda transcripción falla con un `TypeError` (observado el 2026-11-12). Una prueba lo protege.

## Órdenes

```text
python transcribir.py estado
python transcribir.py instalar [--python RUTA] [--simular]
python transcribir.py transcribir ENTRADA [ENTRADA ...] [--salida CARPETA] [--idioma es] [--modelo small]
                                  [--dispositivo auto|cpu|cuda] [--recursivo]
```

- **`estado`** dice `TRANSCRIPCION: LISTO`, con la versión del motor y su carpeta, o `TRANSCRIPCION: FALTA`. Sale con 0 o con 1. La detección de `sesion.py` distingue `SIN_COMPROBAR` de ausencia real ante errores de acceso o de consulta. Lo mismo aparece en el bloque «Entorno disponible» de `sesion.py retomar`, en la línea `TRANSCRIPCION`, y un proyecto que lo necesite puede declararlo con `requiere: transcripcion` en su memoria.
- **`instalar`** crea el entorno y deja el motor. Si ya está, lo dice y no hace nada. Si falla a medias, se borra la carpeta `venv` y se repite.
- **`transcribir`** recibe archivos o carpetas. De una carpeta toma los archivos de audio y video que reconoce por su extensión (`.opus`, `.ogg`, `.m4a`, `.mp3`, `.wav`, `.aac`, `.flac`, `.amr`, `.mp4`, `.mkv`, `.webm`, `.mov` y otros), sin entrar en las subcarpetas salvo con `--recursivo`. Sin el motor instalado sale con 3 y dice cómo instalarlo; sin nada que transcribir, con 2; si algún archivo falla o una entrada no existe, con 1, después de haber transcrito los demás.

`--idioma` es el código del idioma (`es`); vacío, el motor lo detecta, con más riesgo de error en audios cortos. `--modelo` es el nombre de un modelo de faster-whisper: `tiny` y `base` son rápidos y sirven para probar; `small` es el predeterminado; `medium` y `large-v3` aciertan más y tardan y pesan más. `--dispositivo auto` usa una tarjeta de NVIDIA si el motor la ve y, si no, la CPU.

## Qué escribe

Por cada audio, dos archivos en la carpeta de salida (por defecto `transcripciones/` en la carpeta actual), con el nombre del original:

- Un `.txt` para leer: una cabecera con el aviso de que es una transcripción automática sin revisar, el nombre del archivo, el SHA-256 del original, el idioma con su probabilidad, la duración, el modelo, la fecha y cuántos tramos quedaron de baja confianza; y después un tramo por línea con su hora de inicio y de fin.
- Un `.json` con lo mismo y, por tramo, los valores de los que sale la confianza.

Un tramo se marca `[BAJA CONFIANZA: revisar con el audio]` si cumple alguno de los umbrales con que el propio motor duda de un tramo: probabilidad media baja, texto demasiado repetitivo o probabilidad alta de que no haya voz. La marca dice dónde mirar primero; un tramo sin marca también puede estar mal.

Nunca modifica, mueve ni convierte los originales, y nunca pisa una transcripción anterior: si el nombre existe, agrega `-2`, `-3`. El SHA-256 permite comprobar después a qué archivo exacto corresponde un texto.

## Cómo se usa lo transcrito

Una transcripción automática no es una fuente hasta que una persona la contraste con el audio. Si se usa para resumir, citar o decidir, se cita la hora del tramo y se dice que viene de una transcripción sin revisar. Los nombres propios, las cifras y las palabras poco comunes son lo que más falla.

Las transcripciones llevan el contenido de los audios, que puede incluir datos de otras personas: si la carpeta de salida está en un repositorio, la persona decide si entran en Git.

El comando `/kit-transcribir` sigue estos pasos sin tener que recordarlos.

## Comprobado y no comprobado

Tiene pruebas automáticas en `pruebas/`, que corren sin el motor instalado: las rutas del entorno, la instalación simulada y con un ejecutor falso, la reunión de las entradas, los códigos de salida (también el de una entrada que no existe), el formato del `.txt`, la regla de confianza, el nombre que no pisa y la versión fijada de `av`.

```text
python -m unittest discover -s pruebas
```

Observado en un equipo con Windows 11, Python 3.14, sin tarjeta de NVIDIA y sin ffmpeg: la instalación limpia con `instalar`, y la transcripción de extremo a extremo de una nota de voz en formato Opus dentro de OGG con el modelo `tiny`, y de un audio WAV en español con el modelo `small`. Los dos audios eran sintéticos, hechos con una voz del sistema.

Con `small` en la CPU, un audio de 17 segundos tardó unos 8 segundos, con el modelo ya descargado, y el texto salió igual al que se había dictado, con las cifras escritas en números («2,500,000 pesos»). Es una sola medida, con una voz sintética y limpia: no dice cuánto tarda ni cuánto acierta con una grabación real.

Los modelos se bajan de Hugging Face y la velocidad varía mucho: el mismo día, `tiny` (unos 75 MB) tardó 59 y 210 segundos en dos descargas, y la de `small` llegó a unos 17 KB por segundo, con cortes, y se abandonó; a esa velocidad habría tardado horas. Esa prueba se hizo copiando la carpeta del modelo desde otra ubicación del equipo a `modelos/`, y funcionó sin red. No se probó si una descarga interrumpida se reanuda sola al repetir la orden.

Ensayo con grabación real en español: Opus de 76,08 s, modelo `small` en CPU, 9 segmentos y ninguno marcado de baja confianza. Tardó 127,75 s con descarga/carga inicial y 30,27 s en una segunda ejecución sin red. El original conservó su SHA-256. Esto comprueba ejecución y tiempo; la persona confirmó la fidelidad de ese audio. Es un solo caso aceptado y no una medida general de calidad en español.

Falta probar audios largos, ruido y varios hablantes, una tarjeta de NVIDIA, macOS y Linux y modelos distintos de `tiny` y `small`. La revisión editorial es de IA; falta lectura por una persona ajena al desarrollo.

## Lo que no hace

- No separa a los hablantes: el texto no dice quién habla.
- No traduce ni corrige: escribe lo que el motor oyó.
- No reanuda una transcripción interrumpida: se repite el archivo.
- No instala ffmpeg ni controladores de tarjetas de video.
