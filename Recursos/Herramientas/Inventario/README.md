# Inventario y verificación para traspasos

Recurso opcional. Automatiza tres controles que el [módulo de migración](../../../Modulos/Migracion/README.md) pide hacer antes y después de una copia: inventariar todo el proyecto original, comprobar que cada archivo tenga tratamiento explícito y contrastar origen y destino por contenido. Los comandos `/kit-recibir` y `/kit-revisar` del adaptador de Claude Code usan además su inventario como primer paso, sin pasar por ese módulo. La metodología no depende de este script; los mismos controles pueden hacerse a mano.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## Qué hace y qué no

Solo lee las carpetas que recibe. El único archivo que escribe es el inventario indicado en `--salida`, que debe quedar fuera de la carpeta inventariada. No copia, no mueve, no borra y no sigue enlaces simbólicos: los anota como `ENLACE_NO_SEGUIDO`. La carpeta `.git` se excluye siempre y la exclusión queda escrita en la cabecera del inventario.

Un resultado sin diferencias comprueba presencia y bytes. No acredita lectura, comprensión, vigencia de permisos ni aceptación; esos controles siguen siendo los del módulo. Ejecutarlo sobre un proyecto requiere el mismo permiso de lectura que revisarlo a mano.

## Uso

```text
python inventario_traspaso.py inventariar RUTA_ORIGEN --salida RUTA_FUERA_DEL_ORIGEN/inventario.tsv
python inventario_traspaso.py inventariar RUTA_ORIGEN --segun-git --salida RUTA_FUERA_DEL_ORIGEN/inventario.tsv
python inventario_traspaso.py tratamiento RUTA/inventario.tsv
python inventario_traspaso.py comparar RUTA_ORIGEN RUTA_DESTINO
python inventario_traspaso.py comparar RUTA/inventario.tsv RUTA_DESTINO --solo-incluidos
```

1. **`inventariar`** crea un archivo de texto separado por tabuladores con una fila por archivo: `ruta`, `bytes`, `sha256`, `tratamiento` y `motivo`. Las dos últimas columnas quedan vacías.
2. Quien prepara el traspaso completa `tratamiento` en cada fila con uno de cuatro valores: `incluido`, `historia`, `excluido` o `pendiente`. Una fila `excluido` necesita `motivo`.
3. **`tratamiento`** comprueba que ninguna fila quede sin valor y cuenta cada categoría. Termina con código 1 si falta un tratamiento, hay un valor no reconocido o una exclusión sin motivo. Las filas `pendiente` son válidas, pero se informan: el conjunto todavía no está decidido.
4. **`comparar`** contrasta dos carpetas, o un inventario guardado contra una carpeta, por ruta, tamaño y SHA-256. Informa lo que está solo en un lado y lo que difiere. Con `--solo-incluidos` espera en el destino únicamente las filas `incluido` y avisa si aparece algún archivo que no lo estaba. Termina con código 0 sin diferencias y 1 con diferencias.

Opciones de `inventariar`: `--segun-git` limita el inventario, en una carpeta que está dentro de un repositorio Git, a lo que Git no ignora: los archivos registrados y los nuevos no ignorados. Lo que Git ignora no se recorre ni se le calcula huella; queda listado en la salida y en la cabecera del inventario. Para saberlo consulta a Git en solo lectura. Si la carpeta no es un repositorio o Git no está disponible, avisa e inventaría todo. Un inventario así no sirve para comprobar una copia íntegra de la carpeta, porque omite a propósito lo ignorado. `--excluir PATRON` agrega exclusiones por nombre o ruta y se puede repetir, y conviene usarlo para entornos virtuales, dependencias instaladas y perfiles de aplicación, porque el inventario calcula la huella de cada archivo sin límite de tamaño; `--previo inventario_anterior.tsv` conserva el tratamiento ya asignado al volver a inventariar e informa cuántos de esos archivos cambiaron de contenido; `--sobrescribir` permite reemplazar un inventario existente.

Los errores de uso terminan con código 2 y no escriben nada.

## Verificar un paquete de traspaso por dimensiones

`verificar_paquete.py` contrasta una carpeta de paquete (un manifiesto JSON con `package_files`, `sources` con ruta, bytes y SHA-256, `technical_inventory` y `excluded`; documentos de paquete y tramos con cada fuente incrustada bajo `## Fuente: `ruta``) en cuatro dimensiones que no se sustituyen entre sí. Existe porque un verificador que solo compara las huellas del manifiesto con los archivos vivos da «OK» aunque el paquete esté viejo, alterado o incompleto (C-89, C-92, RK-197).

```text
python -I verificar_paquete.py RUTA/MIGRACION_IA
python -I verificar_paquete.py RUTA/MIGRACION_IA --raiz RUTA_DEL_PROYECTO --huella-manifiesto SHA256 --solo vigencia
```

| Dimensión | Qué comprueba | Qué no |
|---|---|---|
| CORTE | Manifiesto legible y completo, archivos de paquete presentes, entradas de fuente bien formadas. Con `--huella-manifiesto` (la huella registrada fuera del manifiesto), que el corte no se reescribió | Sin esa huella dice `NO_COMPROBADO` y da la huella actual: el manifiesto no trae sello propio |
| PAQUETE | Cada fuente del manifiesto incrustada una vez, sin sobrantes; la huella y el tamaño escritos en el paquete coinciden con el manifiesto; el texto incrustado tiene la huella que declara | No distingue una adaptación legítima (enlaces, saltos de línea) de una alteración: informa cuántos textos difieren y cuáles |
| VIGENCIA | Las fuentes vivas siguen teniendo la huella del corte | No dice si el cambio fue autorizado |
| COBERTURA | Cada archivo del inventario técnico existe y ningún archivo vivo queda fuera de fuentes, inventario y exclusiones declaradas | El manifiesto solo guarda la ruta de los técnicos: comprueba existencia, no contenido |

Cada dimensión sale `SIN_DIFERENCIAS`, `DIFERENCIAS`, `NO_COMPROBADO` o `NO_EJECUTADO` (con `--solo`). No hay un «OK» global: `RESULTADO` es `TODAS_LAS_DIMENSIONES_SIN_DIFERENCIAS` (código 0) solo si las cuatro se ejecutaron y no difieren; `CON_DIFERENCIAS` (código 1) si alguna difiere; `INCOMPLETO` (código 3) si no hay diferencias pero algo quedó sin comprobar. Los errores de uso dan código 2. Solo lee, no ejecuta nada del proyecto y no escribe. Un resultado sin diferencias no acredita lectura, comprensión, vigencia de autorizaciones ni aceptación. El formato es el del paquete observado en proyectos reales (MK-341); otro formato da `NO_COMPROBADO`, no un resultado inventado.

Trece casos sobre un paquete sintético en carpeta temporal: paquete íntegro y vivo con corte sin sello, corte con huella registrada, corte reescrito, paquete intacto pero antiguo, contenido del paquete alterado, archivo técnico ausente, huellas del manifiesto recalculadas con paquete sin renovar, control sin ejecutar, formato desconocido, archivo vivo sin lugar, manifiesto ausente, errores de uso y que no modifica nada.

## Dónde guardar el inventario

En la ubicación de control del traspaso que ya use el proyecto o su coordinación, no dentro del origen ni en este kit. El inventario contiene la ruta absoluta del origen y los nombres de sus archivos: es un dato del caso, no un recurso neutral.

## Pruebas

```text
python -m unittest discover -s pruebas -v
```

Once casos sobre carpetas temporales sintéticas: inventario completo, rechazo de salida dentro del origen, no sobrescritura, origen sin cambios, validación de tratamiento, conservación desde un inventario previo, comparación con faltantes, sobrantes y contenido distinto, selección de incluidos, enlaces simbólicos, inventario según Git y su comportamiento fuera de un repositorio. El caso de enlaces se omite cuando el sistema no permite crearlos, como ocurre en Windows sin privilegios de administrador o modo de desarrollador.
