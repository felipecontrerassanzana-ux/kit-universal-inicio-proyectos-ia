# Plantilla de CHANGELOG del proyecto

Plantilla vacía para el `CHANGELOG.md` de un proyecto. Sigue [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/). Copiarla a la raíz del proyecto cuando el proyecto tenga que contar qué cambió, y reemplazar lo que está entre corchetes. No inventar entradas: cada una consta en un archivo, un commit o una decisión del proyecto.

## Reglas de la plantilla

- Se escribe para personas, no para máquinas. No es un volcado de commits: cada línea dice un cambio notable y por qué le importa a quien lee.
- Una entrada por versión o por entrega, la más reciente primero, con fecha `AAAA-MM-DD`. Los proyectos sin números de versión usan la fecha de la entrega como identificador.
- Los cambios van agrupados por tipo: **Agregado**, **Cambiado**, **Obsoleto**, **Eliminado**, **Corregido** y **Seguridad**. Se omiten los tipos vacíos.
- Lo que aún no se entrega va en **Sin publicar** y pasa a la entrada nueva cuando se entrega.
- No se escriben en él identificadores de commit ni estados de rama: eso lo consulta Git. Las decisiones y su fundamento viven en el registro de decisiones y en la memoria; el CHANGELOG enumera, no analiza.
- Lo que ya está escrito no se reescribe ni se borra. Una corrección se añade con su fecha.
- Un CHANGELOG que pasa de unos 60 KB se divide en un índice y tramos sin cambiar su texto, como dice la regla 8 de `AHORRO_DE_CONTEXTO.md`.

## Texto para copiar

```markdown
# Cambios de [NOMBRE DEL PROYECTO]

Este archivo registra los cambios notables del proyecto, el más reciente primero. Sigue el formato de [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/). [Si hay versiones: la numeración es X.Y.Z y significa …; si no, las entradas llevan la fecha de entrega.]

## [Sin publicar]

### Agregado

- [Cambio notable que todavía no se entrega.]

## [VERSIÓN O ENTREGA] - AAAA-MM-DD

### Agregado

- [Lo nuevo.]

### Cambiado

- [Lo que se modificó en algo existente.]

### Corregido

- [Lo que estaba mal y se arregló.]
```
