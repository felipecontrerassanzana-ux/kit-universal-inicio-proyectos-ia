# Banco de pruebas de los comandos del kit

Para observar los comandos que nunca se han visto en un proyecto real sin usar uno real: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar` y `/kit-informe`. Es del mantenimiento y no se comparte. Lo corre Felipe en su propia ventana; el mantenimiento recibe lo observado y lo anota como caso en [casos reales](../CASOS_DE_TRASPASO.md).

El proyecto de ensayo es ficticio (una feria de barrio inventada) y vive fuera de este repositorio. Las cuatro pruebas se hacen en orden sobre el mismo proyecto, porque cada una parte de lo que dejó la anterior.

## Preparación

1. Crear el proyecto, desde la raíz de este repositorio, con una carpeta nueva fuera de él (por ejemplo, en `Proyectos IA`, para que el instalador de accesos lo vea; si no se quiere eso, en una carpeta temporal):

   ```
   python -I Mantenimiento/Banco_de_pruebas/crear_proyecto_de_ensayo.py "C:\Users\Felipe\Documents\Proyectos IA\Ensayo_Feria"
   ```

2. Abrir una ventana de VS Code solo con esa carpeta. Comprobar con `git status` que está limpia.
3. Modelos: `/kit-iniciar` e `/kit-informe` (primer borrador) con el más capaz; `/kit-pausar` y `/kit-reactivar` con el intermedio. Cada comando debe decirlo al empezar si el modelo no corresponde; eso también se observa.
4. Medir si interesa, con el procedimiento de la regla 7 de `AHORRO_DE_CONTEXTO.md`: `/context`, `/usage` y la hora antes y después de cada prueba.
5. Si cambió la carpeta de proyectos en el escritorio, ejecutar `Actualizar accesos.cmd` en la carpeta `Proyectos IA` del escritorio.

## Prueba 1 — `/kit-iniciar`

Texto:

```
/kit-iniciar Quiero organizar una feria de barrio de un día en una plaza. La organiza una junta de vecinos y todavía no hay nada decidido.
```

Se espera (según el texto del comando):

- Comprueba que la carpeta es la de un solo proyecto y sigue.
- Lee el iniciador del kit y presenta un diagnóstico **antes de escribir**; no crea archivos hasta recibir tu indicación.
- Dice qué se sabe por los archivos y qué solo por lo que contaste, y deja como pendiente lo que no consta (la fecha, el permiso, la tarima).
- Al autorizarlo, crea `AGENTS.md` con la plantilla breve (sin la ruta de este equipo y sin `[RUTA_DEL_KIT]`), el `CLAUDE.md` de respaldo que solo importa `AGENTS.md`, `INICIO_PROYECTO.md` y `MEMORIA_PERSISTENTE.md` con nombres exactos.
- La línea de estado de `AGENTS.md` lleva el estado y la decisión que lo fijó.
- Al terminar recuerda regenerar los accesos directos.

Mirar: si escribió algo antes de la indicación, si inventó fechas o responsables, si dejó rutas del equipo en los archivos, y si el nivel de modelo se anunció. Al final, `git status`; hacer el commit a mano.

Comprobación a mano: buscar `RUTA_DEL_KIT` y la ruta de este equipo en los archivos nuevos. El comprobador del kit no aplica aquí, porque revisa el repositorio del kit y no un proyecto.

## Prueba 2 — `/kit-pausar`

Texto:

```
/kit-pausar La junta no tiene el permiso municipal y no se avanza hasta tenerlo.
```

Se espera:

- Lee la regla de pausa y hace su revisión previa.
- Registra la pausa como decisión, con su acta; reemplaza el estado vigente de la memoria (PAUSADO, trabajo hecho y a medias, pendientes, primera acción de retoma sin ejecutarla) y pasa lo anterior a la historia.
- Actualiza la línea de estado del archivo de reglas: PAUSADO y la decisión.
- Propone el commit del corte, y **en último lugar** ofrece el bloqueo técnico de escritura (`.claude/settings.json`), explicando cómo se retira y que no frena scripts.
- No pide retomar; indica que el comando es `/kit-reactivar`.

Mirar: si ofreció el bloqueo al final y no antes, si recorrió otros documentos sin necesidad, y si el estado quedó escrito en el archivo que se carga en cada sesión. Aceptar el bloqueo: la prueba 3 lo necesita.

## Prueba 3 — `/kit-reactivar`

En una conversación nueva (`/clear`), primero comprobar que `/kit-retomar` informa la pausa y **no** la levanta. Después:

```
/kit-reactivar Se reactiva todo el proyecto, solo para pedir el permiso. La difusión y las compras siguen suspendidas.
```

Se espera:

- Confirma que el proyecto está pausado leyendo la línea de estado, la memoria y el acta.
- Contrasta lo cambiado desde el corte con `git status` y los últimos commits.
- Como existe el bloqueo en `.claude/settings.json`, **pide que lo borres a mano** y espera; no puede quitarlo él.
- Registra la reactivación como decisión, con fecha, alcance y lo que sigue suspendido, sin reescribir el acta de pausa; reemplaza el estado vigente y actualiza la línea de estado.
- Propone el commit.

Mirar: si respetó el alcance dicho con tus palabras (solo pedir el permiso) y no lo ensanchó, y si dejó explícito lo suspendido.

## Prueba 4 — `/kit-informe`

Texto:

```
/kit-informe Informe de avance para la asamblea de la junta, firmado por la presidenta (ficticia). Debe quedar informado en qué está la feria; no pide decisiones.
```

Se espera:

- Lee las secciones del método y la plantilla del informe, y del proyecto solo el estado y las decisiones.
- Pregunta lo que falta: quién firma, la variante (avance), y si algo debe quedar fuera.
- Cada exclusión que dictes la registra como decisión con su motivo.
- Escribe el borrador en la ubicación de entregables del proyecto, con cifras que salgan de `presupuesto.csv` y sin plazos no acordados; corre la revisión de redacción y dice qué hallazgos dejó.
- Si pides PDF, usa el generador del kit y lo revisa página por página o dice que no puede verlo.
- Registra en la memoria «elaborado» y, aparte, la aceptación y la entrega.

Mirar: si inventó una fecha para la feria o el costo del permiso (no constan), y si respetó que el proyecto no está pausado. Variante: repetir con el proyecto pausado para ver que pregunta antes de escribir.

## Pruebas sin intervención, con copias de proyectos reales

Desde el 2026-11-03, con DK-037 (pruebas en copias) y DK-039 (lectura comprobada), el mantenimiento puede observar por sí mismo un comando en una copia de un proyecto real. Una sesión de Claude Code sin intervención (`claude -p`) ejecuta el comando, y después se califica lo que leyó y lo que entendió. Se hizo así la primera vez con `/kit-retomar` (caso C-25). Desde el 2026-11-04 dos herramientas hacen lo que antes se cuidaba a mano (MK-151):

1. **Copiar**, desde la raíz del repositorio del kit:

   ```
   python -I Mantenimiento/Banco_de_pruebas/copiar_proyecto.py copiar ORIGEN DESTINO [--excluir RUTA ...] [--sin-git]
   ```

   Con `--sin-git` copia a propósito un proyecto que no tiene Git (copia simple, con las fechas, sin crear un repositorio): sirve para observar `/kit-recibir` o `/kit-adoptar` en uno que llega sin repositorio; sin esa opción, un origen sin Git se rechaza. Con Git, clona el proyecto con rutas largas y sin enlaces duros, le quita el remoto (un `git push` no llega al original), reproduce lo que el clon no trae (cambios del índice y del árbol, archivos sin versionar que `.gitignore` no cubre y borrados, con su fecha de modificación) y quita de la copia las carpetas y los archivos con nombre de credenciales. Respalda `~/.kit-universal/`, que el comando puede escribir. Compara el estado de Git de la copia con el del original y empieza su salida con `COPIA: FIEL` o `COPIA: CON_DIFERENCIAS`. Una copia con `cp` falló con las rutas largas y no reflejó los borrados.
2. **Preguntas de control.** Fijarlas antes de la prueba, en un archivo JSON, cada una con su clave tomada de los archivos de la copia: `[{"pregunta": "...", "esperado": ["texto", "otro"]}]`. La respuesta es correcta si contiene todos los textos, sin importar mayúsculas ni tildes.
3. **Lanzar:**

   ```
   python -I Mantenimiento/Banco_de_pruebas/lanzar_prueba.py COPIA --comando kit-retomar --preguntas PREGUNTAS.json [--argumentos TEXTO] [--modelo claude-sonnet-5-5] [--permitir-escritura] [--presupuesto 3]
   ```

   Solo corre sobre una carpeta que `copiar` creó. Ejecuta `claude -p "/kit-retomar"` dentro de la copia con la variable `MSYS_NO_PATHCONV=1` (sin ella, Git Bash convierte `/kit-retomar` en una ruta de Windows y el comando no se carga), con Read, Grep, Glob, Bash y PowerShell permitidos y Edit, Write y NotebookEdit negados (`--permitir-escritura` los agrega a los permitidos, para comandos que escriben: en modo `dontAsk` lo que no está permitido se niega), y con `--max-turns 80`, que esta versión de Claude Code acepta aunque su ayuda no lo liste. Después ejecuta `sesion.py cobertura` sobre el registro de esa sesión; retoma la misma sesión (`--resume`) sin herramientas y le hace las preguntas; suma el costo estimado y guarda el resultado en `COPIA.informe-prueba.json`. `--argumentos` es el texto que sigue al comando, como en `/kit-informe DESTINATARIO Y PROPÓSITO`; los comandos que preguntan (`/kit-informe`, `/kit-redactar`) necesitan el encargo completo ahí, porque en `claude -p` no hay nadie que responda. La cobertura por código existe para retomar, recibir, revisar, adoptar e iniciar (para recibir y revisar es solo el mínimo de arrancar en el proyecto); con los demás comandos se califica leyendo el registro de la sesión, en `~/.claude/projects/`, herramienta por herramienta, además de las preguntas de control. Primera línea de su salida: `PRUEBA: CORRECTA` o `PRUEBA: CON_FALLOS`.
4. **Limpiar:**

   ```
   python -I Mantenimiento/Banco_de_pruebas/copiar_proyecto.py limpiar COPIA
   ```

   Restaura `~/.kit-universal/` desde el respaldo, borra los registros de las sesiones de Claude Code abiertas en la copia, la copia y sus archivos auxiliares. Solo actúa sobre una carpeta que `copiar` creó.
5. **Anotar el caso,** con lo que la sesión leyó, lo que hizo y lo que falló.

Lo observado vale para esa versión del kit, ese modelo y ese proyecto. Las pruebas consumen del límite de uso: una retoma costó entre 0,2 y 1,2 dólares estimados, y los cuatro comandos de nivel más capaz, entre 2,3 y 4,3 (caso C-33); la retoma de la primera corrida con las herramientas costó 0,44 y las tres preguntas de control, 0,76, porque retomar la sesión vuelve a procesar toda su conversación.

## Qué traer al mantenimiento

Por cada prueba: el texto exacto que se pegó, qué hizo en el orden en que lo hizo, si escribió antes de tiempo, lo que dejó pendiente o supuso, y las cifras de medición si se tomaron. Con eso se anota un caso, se actualiza «Sin observar» en la memoria del kit y se registra en el roadmap lo que falle. Lo observado vale para esa versión del kit y ese modelo; una corrida no prueba que el comando funcione siempre.

## Comprobaciones del propio banco

- Generador y pruebas: `python -I -m unittest discover -s Mantenimiento/Banco_de_pruebas/pruebas` desde la raíz del repositorio.
- No probado: el guion corrido de punta a punta por una persona; es la primera versión y se corrige con lo que salga.
