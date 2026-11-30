# Plantilla de CHANGELOG del proyecto

Plantilla vacía para el `CHANGELOG.md` de un proyecto que tiene versiones o entregas. Sigue la estructura de [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/). Copiarla a la raíz del proyecto, elegir la variante que corresponde y reemplazar lo que está entre corchetes. No inventar entradas: cada una consta en un archivo, un commit o una decisión del proyecto.

## Reglas comunes

- Se escribe para personas, no para máquinas. No es un volcado de commits: cada línea dice un cambio con sentido para quien lee.
- Una entrada por versión o por entrega, la más reciente primero, con fecha `AAAA-MM-DD`. Un proyecto sin números de versión usa la fecha de la entrega como identificador.
- Los cambios van agrupados por tipo y se omiten los tipos vacíos. Lo que aún no se entrega va en **Sin publicar** y pasa a la entrada nueva cuando se entrega.
- No se escriben identificadores de commit en el texto: se desactualizan. Las decisiones y su fundamento viven en el registro de decisiones y en la memoria; el CHANGELOG enumera qué cambió y dónde, no por qué.
- Lo ya escrito no se reescribe ni se borra. Una corrección se añade con su fecha.
- Un CHANGELOG que pasa de unos 200 KB se divide en un índice y tramos sin cambiar su texto, como dice la regla 8 de `AHORRO_DE_CONTEXTO.md`.

## Elegir la variante

- **De software o de producto** (herramientas, sitios, código): los tipos son los de Keep a Changelog y cada línea dice qué cambia para quien usa el producto.
- **Documental** (investigación, informes, métodos, expedientes): el CHANGELOG es el registro de cambios del proyecto. Los tipos se adaptan a lo que se hace con un documento (Agregado, Cambiado, Corregido, Retirado) y cada línea nombra el documento o el tema que cambió. Cada entrega lleva además una etiqueta de Git, y la entrada la cita: así el registro sirve para volver atrás.

## Variante de software o de producto

```markdown
# Cambios de [NOMBRE DEL PROYECTO]

Este archivo registra los cambios notables del proyecto, el más reciente primero. Sigue el formato de [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/). [Si hay versiones: la numeración es X.Y.Z y significa …; si no, las entradas llevan la fecha de entrega.]

## [Sin publicar]

### Agregado

- [Cambio que todavía no se entrega.]

## [VERSIÓN O ENTREGA] - AAAA-MM-DD

### Agregado

- [Lo nuevo.]

### Cambiado

- [Lo que se modificó en algo existente.]

### Corregido

- [Lo que estaba mal y se arregló.]
```

## Variante documental

```markdown
# Registro de cambios de [NOMBRE DEL PROYECTO]

Este archivo registra qué cambió en el proyecto en cada entrega, la más reciente primero. Sigue la estructura de [Keep a Changelog 1.1.0](https://keepachangelog.com/es-ES/1.1.0/), adaptada a un proyecto documental. Cada entrega tiene una etiqueta de Git con el nombre indicado en su entrada. Las decisiones y su fundamento están en [REGISTRO DE DECISIONES] y en [MEMORIA PERSISTENTE].

## [Sin publicar]

- [Cambio que todavía no se entrega.]

## [NOMBRE DE LA ENTREGA] - AAAA-MM-DD

Etiqueta de Git: `entrega-AAAA-MM-DD`.

### Agregado

- [Documento o tema nuevo, con su ruta.]

### Cambiado

- [Documento o tema que cambió, con su ruta, y qué cambió en él.]

### Corregido

- [Error corregido en un documento, con su ruta.]

### Retirado

- [Documento o tema que sale del proyecto vigente y a dónde pasó.]
```

## Volver atrás con una entrega

La entrada dice qué documentos cambiaron y cuál es la etiqueta de esa entrega. Para ver cómo estaba un documento en ella, o recuperarlo, la IA usa Git:

- Ver la versión de la entrega: `git show entrega-AAAA-MM-DD:ruta/del/documento.md`
- Restaurar un documento a esa entrega: `git restore --source=entrega-AAAA-MM-DD -- ruta/del/documento.md`

Restaurar sobrescribe el archivo de trabajo, así que se hace con autorización y después de ver qué cambia con `git diff`. Crear la etiqueta es una decisión del responsable: la IA la propone al cerrar una entrega y no la crea ni la sube por su cuenta.
