# Pruebas por alcance

Recurso opcional con una herramienta, `pruebas_por_alcance.py`. Dice qué pruebas de un proyecto protegen lo que cambió y, si se le pide, las corre. La selección es una ayuda conservadora: antes de ejecutarla hay que revisar el riesgo del cambio y los resultados anteriores que sigan siendo válidos. Publicar o entregar no exige por sí solo correr todo.

Requiere Python 3.9 o posterior, sin dependencias externas. Funciona en Windows, macOS y Linux. Para saber qué cambió usa Git; sin Git corre todo.

Las órdenes de `pruebas.json` deben ejecutar pruebas en el equipo. La regla común del componente 05 prohíbe usar GitHub Actions u otro ejecutor remoto para ellas; esta herramienta no constituye un bloqueo de red ni desactiva flujos remotos.

## Cómo se usa

El proyecto declara en `pruebas.json`, en su raíz, qué código protege cada grupo de pruebas y cómo se corre:

```json
{
  "grupos": {
    "nucleo": {"codigo": ["src/nucleo/"], "pruebas": ["pruebas/nucleo/"], "orden": ["python", "-m", "unittest", "discover", "-s", "pruebas/nucleo"]},
    "api": {"codigo": ["src/api/"], "pruebas": ["pruebas/api/"], "orden": ["python", "-m", "unittest", "discover", "-s", "pruebas/api"], "depende_de": ["nucleo"]}
  },
  "siempre_todo": ["requirements.txt", "pyproject.toml"],
  "sin_pruebas": ["docs/", "README.md"],
  "referencias_aceptadas": {}
}
```

Las rutas son relativas a la raíz y con `/`; una que termina en `/` es una carpeta y, si no, un archivo. En `orden`, un primer elemento `python` se reemplaza por el intérprete que corre la herramienta. Desde la raíz del proyecto:

```text
python pruebas_por_alcance.py --local --correr      # lo que cambió en el equipo frente a la rama principal del remoto
python pruebas_por_alcance.py --base REF --correr   # lo que cambió de REF a HEAD (una solicitud de revisión)
python pruebas_por_alcance.py --todo --correr       # todo, solo con un motivo que justifique ese alcance
python pruebas_por_alcance.py --local --explicar    # qué correría y por qué, sin correr
python pruebas_por_alcance.py --guardia             # lo declarado frente a las importaciones de Python
```

Con `--local` y sin `--base`, la rama contra la que compara es la principal del remoto: `origin/HEAD` si existe y, si no, `origin/main` u `origin/master`. Dice cuál usó por la salida de error (`base: …`), sin tocar la lista que imprime; `--base REF` la cambia.

Sin `--correr` ni `--explicar` imprime los nombres de los grupos que corresponden. Termina en 0 si todo pasó, en 1 si alguna prueba o la guardia fallan y en 2 si la configuración no sirve.

## Cuando todavía no hay `pruebas.json`

Sin ese archivo la herramienta no corre nada: termina en 2 con el aviso «no hay pruebas.json». No corre todo por omisión; correr todo es lo que hace cuando el archivo existe y no puede decir qué cambió. Un proyecto que adopta la regla y todavía no lo creó corre todas sus pruebas con su propia orden, y crear `pruebas.json` es un trabajo aparte: exige leer las suites para ligar cada una con el código que protege.

## Cómo elige

- Un archivo bajo `codigo` de un grupo hace correr ese grupo y los que dependen de él (`depende_de`), también de forma transitiva. Un archivo bajo `pruebas` hace correr solo ese grupo.
- Un archivo bajo `sin_pruebas`, como la documentación, no corre nada.
- Corre todo si cambia `pruebas.json` o algo de `siempre_todo`, si cambia un archivo que no es de ningún grupo ni está en `sin_pruebas`, o si Git no puede decir qué cambió. Ante la duda no se omite nada.

La misma idea usan las herramientas de selección por cambios como `nx affected`: las entradas de cada tarea se declaran, un cambio en la configuración afecta a todo y una dependencia que solo ordena tareas no propaga el cambio. Por eso `depende_de` se declara y se vigila.

## La guardia

`--guardia` impide que lo declarado envejezca en silencio. En los grupos con código Python falla si un archivo importa código de otro grupo sin que `depende_de` lo declare, o si una dependencia declarada ya no se ve en el código. Una importación que no es una dependencia, o una dependencia que no es una importación (datos, ejecución de otro programa), se justifica en `referencias_aceptadas` (archivo: por qué). Solo lee Python: en otros lenguajes `depende_de` es solo declaración y la guardia no la comprueba. Si ningún grupo tiene código Python, dice «nada que comprobar» y sale con 0, para que no se tome por una comprobación hecha.

## Cómo validar `pruebas.json`

Un `pruebas.json` recién escrito puede declarar bien la forma y ligar mal el código con sus pruebas. Se valida rompiendo, no leyéndolo:

1. Trabajar en una copia o un clon, nunca en el original.
2. Por cada grupo, romper a propósito un archivo de su `codigo` (borrar una llave o un paréntesis, cambiar un valor que la suite comprueba).
3. Pedir lo que corresponde a ese cambio con `python pruebas_por_alcance.py --local --correr` y comprobar dos cosas: que la herramienta eligió ese grupo y que su suite falló con código 1.
4. Deshacer el cambio y pasar al grupo siguiente.

Lo que esto no cubre, y conviene saber de antemano:

- Una suite que solo lee un archivo como texto, o que mira una parte de él, puede pasar con el archivo roto: una llave sobrante en un script puede no hacerla fallar. La herramienta no puede arreglarlo, porque eligió bien el grupo; el límite está en la suite. Si importa, la suite debe ejecutar o analizar el archivo.
- Un archivo de configuración leído por un analizador (por ejemplo, el de un analizador estático) puede estar roto sin que su suite lo valide. Anotarlo como límite conocido del grupo.
- Una ruta guardada en una variable o armada con texto no la ve quien lee el código: ante la duda, declarar la carpeta entera en el `codigo` del grupo. Cubrir de más cuesta una corrida; cubrir de menos deja un cambio sin probar.
- La regla de cuándo se corre cada modo (por cambio, antes de publicar) vive en las reglas del proyecto (`AGENTS.md`, desde la plantilla de reglas breves), no en esta herramienta.

## Qué no hace

No decide si las pruebas son suficientes ni si el código está bien: acredita que corrieron las que la declaración liga a lo que cambió. Si `pruebas.json` está incompleto, la herramienta lo trata como un archivo desconocido y corre todo, pero una prueba que nadie ligó a su código no la corre. Una prueba que lee archivos que no son código, como datos o documentos, se liga declarando esa carpeta en el `codigo` del grupo.
