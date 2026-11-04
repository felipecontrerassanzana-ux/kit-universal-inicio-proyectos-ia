# Mover un proyecto de carpeta

Recurso opcional. Mover la carpeta de un proyecto no rompe sus enlaces relativos ni su vínculo con el kit (los proyectos no llevan escrita la ruta del kit: remiten a `~/.kit-universal/ruta.txt`), pero sí las **rutas absolutas del equipo** que haya escritas en sus archivos. Esta herramienta las encuentra y las reescribe por código, en simulación primero, para que la IA no gaste tokens ni se equivoque rehaciéndolas.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux.

## Uso

```text
python mover_proyecto.py ANTES DESPUES                      # simulación: solo muestra qué haría
python mover_proyecto.py ANTES DESPUES --aplicar            # reescribe; la carpeta ya se movió, o se mueve aparte
python mover_proyecto.py ANTES DESPUES --mover --aplicar    # mueve la carpeta y reescribe
```

`ANTES` y `DESPUES` son las rutas absolutas actual y nueva de la carpeta del proyecto. Sin `--proyecto`, revisa la carpeta de `DESPUES` si existe y, si no, la de `ANTES`.

Opciones:

- `--aplicar`: escribe. Sin ella no se escribe nada, nunca.
- `--mover`: además mueve la carpeta de `ANTES` a `DESPUES`, que no debe existir. Solo con `--aplicar`. Si hay una ventana o un programa usando la carpeta, Windows puede impedirlo y la herramienta lo dice.
- `--buscar-en CARPETA` (repetible): revisa, solo para informar, qué otros proyectos de esa carpeta mencionan la ruta antigua. Nunca escribe en ellos: cada proyecto se arregla en su propia sesión.
- `--incluir-historicas`: reescribe también las carpetas cuyo nombre indica historia o copias. Por defecto se dejan, porque son cortes congelados.
- `--forzar`: aplica aunque el proyecto tenga cambios sin guardar en Git. Sin ella, se niega, para que la diferencia que deja sea solo esta y se pueda revisar o deshacer con Git.
- `--proyecto RUTA`: carpeta donde buscar, si no es ninguna de las dos.

## Cómo se sabe que un proyecto se movió

Sin que nadie lo diga: `/kit-retomar` ejecuta `sesion.py ubicacion` (ver [herramientas de sesión](../Herramientas_de_sesion/README.md)), que compara la carpeta actual con la que este equipo tenía registrada para ese proyecto, identificado por la huella de su primer commit de Git. Si la registrada ya no existe, el proyecto se movió: la IA lo dice con la carpeta anterior y la actual, simula esta herramienta y, con la autorización del usuario, la aplica. Si el usuario avisa («la cambié y está aquí») o el equipo no tenía registro, basta pasar las dos rutas a mano. Si el proyecto no tiene Git, no hay identidad y hay que decir la ruta anterior.

## Qué reescribe y qué no

Reescribe la ruta antigua en sus cuatro formas: con `\`, con `/`, con `\\` (como en un JSON) y codificada en un enlace, sin distinguir mayúsculas y solo cuando va seguida de un separador, del cierre de una cadena o de un signo de puntuación. Una aparición seguida de un espacio y una palabra es **ambigua**, porque puede ser el nombre de otra carpeta (`...\Proyecto 2`): no se reescribe y se informa para revisarla a mano.

Trabaja sobre los archivos de texto del proyecto (según Git: los registrados y los nuevos no ignorados, así que los que Git ignora, como registros o credenciales locales, no se tocan; sin Git, todos menos las carpetas de dependencias). Reconoce los archivos de texto por su extensión (incluidos `.mjs`, `.cjs`, `.tsx`, `.sql`, `.php` y otros de código); un archivo de texto con otra extensión que mencione la ruta antigua no se reescribe y se informa para revisarlo a mano. Conserva los saltos de línea y el BOM de cada archivo y no toca los binarios, los que no se leen como UTF-8 ni los de más de 5 MB; dice cuántos dejó fuera.

## Lo que queda fuera de los archivos

La herramienta lo informa siempre y no lo toca:

- **El historial de Claude Code**, que se guarda por ruta en `~/.claude/projects/`: al mover la carpeta queda asociado a la ruta antigua y en la nueva la conversación empieza de cero. La codificación del nombre es una convención observada, no documentada. Por diseño, la continuidad de un proyecto del kit está en sus archivos y no en el historial.
- **Los accesos directos** del escritorio: se regeneran con `accesos_directos.ps1` del adaptador de Claude Code.
- **Las ventanas recientes de VS Code** y los permisos de confianza de las aplicaciones: se vuelve a abrir la carpeta.

## Pruebas

```text
python -I -m unittest discover -s pruebas
```

Veintiún casos sobre carpetas temporales: las cuatro formas de la ruta, simulación sin escritura, otra carpeta cuyo nombre empieza igual, apariciones ambiguas, mayúsculas de la unidad, carpetas históricas con y sin la opción, saltos de línea CRLF y BOM, binarios y extensiones desconocidas, Git con y sin cambios y archivos ignorados, mover la carpeta y sus rechazos, carpeta ya movida a mano, historial de Claude Code, otros proyectos, errores de uso, scripts de módulos de JavaScript y el aviso de un texto con extensión desconocida.

El 2026-11-03 se ejecutó en simulación sobre tres proyectos reales, y con `--aplicar` sobre una copia temporal de uno de ellos: cambió 3 archivos y 4 líneas, el `git diff` mostró solo el cambio de ruta y el original no varió. En esos proyectos la ruta propia aparecía mucho menos de lo que sugería el recuento de rutas absolutas (la mayoría apuntaban a otros lugares o estaban en carpetas históricas). El 2026-11-04 se probó el escenario de renombrar la carpeta que contiene a los proyectos, con `ANTES` y `DESPUES` apuntando a esa carpeta y `--proyecto` a cada uno, sobre copias completas de nueve proyectos reales (cuatro con cambios sin commit): la simulación no escribió, la segunda pasada no encontró nada y en los seis proyectos limpios revertir dejó el árbol idéntico al de Git, con 0 diferencias. Lo que quedó sin reescribir estaba en carpetas históricas, por diseño, salvo tres scripts `.mjs` de un proyecto, que la lista de extensiones no reconocía; se corrigió. Falta lo que rodea a la herramienta: mover una carpeta contenedora completa exige además actualizar el registro de ubicaciones, reinstalar los comandos y mover la memoria automática de cada proyecto, que se guarda por ruta, y eso no está automatizado (RK-101). No se ha usado para mover un proyecto de verdad, y la comprobación sobre Windows PowerShell 5.1 fue solo ejecutar Python.
