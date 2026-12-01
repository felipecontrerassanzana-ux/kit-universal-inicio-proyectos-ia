# Ahorro de contexto y del límite de uso

Reglas para gastar menos del límite de uso de la cuenta sin perder lo que el kit exige: leer lo necesario, exacto, y dejar el estado en los archivos. Valen para cualquier aplicación; lo propio de cada una está al final. Los niveles de modelo, que son la otra palanca grande, están en [NIVELES_DE_MODELO.md](NIVELES_DE_MODELO.md).

## Qué se observó

El 2026-10-26, en el equipo de quien mantiene el kit, el informe `/usage` de Claude Code de la última semana (1 764 solicitudes, 10 sesiones; aproximado, solo ese equipo, los porcentajes se superponen) atribuyó el gasto a:

- Cambiar de tarea sin empezar de nuevo: 95 %.
- Sesiones que siguieron abiertas, algunas 8 horas o más: 82 %.
- Contexto cargado que se puede revisar con `/context`: 10 %.
- Modelo: 65 % del uso en el más capaz y 35 % en el intermedio.
- Los comandos del kit, juntos, 6 % o menos. El caché de prompt acertaba el 97 %.

La causa es la longitud de la conversación: cada mensaje reenvía todo lo anterior. No lo son las salidas de herramientas ni la falta de caché, que es lo que atacan los compresores de tráfico.

## Reglas

1. **Una sesión, una tarea.** Al terminarla, se cierra con `kit-cierre` y la siguiente va en una sesión nueva; el proyecto se retoma desde sus archivos. Es el ahorro mayor. En Claude Code, `/clear` en la misma ventana y una ventana nueva dan el mismo punto de partida: medido el 2026-10-26 tras `/kit-retomar`, 65,2k y 66,3k tokens de 1M, con la misma base fija. La conversación anterior queda guardada en el equipo y no se envía mientras no se abra con `/resume`; para retomar no hace falta, porque la continuidad sale de los archivos.
2. **Señales para cerrar la sesión.** La IA lo dice, en una línea, cuando ocurre alguna: se cerró la tarea pedida; el usuario pasa a un tema sin relación; la aplicación compactó la conversación; la sesión lleva muchos turnos o el uso de contexto pasa de la mitad de la ventana, si la aplicación lo muestra. No cierra por su cuenta.
3. **Nivel de modelo según la tarea,** con el intermedio como predeterminado. Subir al más capaz solo para lo que lo pide.
4. **Leer según el tamaño, no por costumbre, salvo lo que decide cómo seguir.** Al iniciar, retomar o adoptar, los documentos que el comando o el archivo de reglas mandan leer (el estado vigente, el plan o roadmap, lo citado en la sección de inicio) se leen enteros, sin importar su tamaño: ahorrar ahí es retomar a ciegas, el fallo más caro observado. La lista de cada comando está en el manifiesto `Recursos/Herramientas/Sesion/lecturas.json` y `sesion.py cobertura` la comprueba. Para todo lo demás, antes de leer un documento, mirar su tamaño. Hasta unos 20 KB se lee entero si hace falta. Entre 20 y 60 KB, por secciones o buscando lo que se necesita. Sobre 60 KB, solo buscando; un documento histórico no se lee entero salvo que la tarea lo pida, y se divide según la regla 8. Estos umbrales son iniciales y se calibran con el uso.
5. **Las salidas voluminosas no entran enteras.** Los logs y las salidas de pruebas se filtran antes de leerlos, con `grep` o con la propia herramienta, o se encargan a un subagente que devuelve un resumen.
6. **Lo que no cambia se lee una vez.** No releer un archivo ya leído en la sesión salvo que pudiera haber cambiado.
7. **Medir antes de optimizar.** Mirar el informe de uso de la aplicación y el contexto cargado antes de añadir herramientas. Para medir cuánto cuesta un comando en un proyecto real:
   - Tres puntos en la misma conversación: antes de empezar, al terminar de analizar y proponer, y al terminar de escribir. En cada uno, `/context` y `/usage`, y la hora.
   - Sin `/clear` ni compactar entre un punto y otro, y con el mismo modelo; si cambia, se anota.
   - La cifra limpia es la de contexto, la de mensajes. El informe de uso suma todas las sesiones de la máquina, incluida la de quien mide, así que sus puntos son un techo y no el costo del comando.
   - Escribir cuesta más puntos que tokens, porque cada petición reenvía el contexto ya acumulado; por eso conviene medir el análisis y la escritura por separado.
   - En Claude Code, [`consumo_por_proyecto.py`](Claude/README.md#tokens-por-proyecto-sesión-y-comando) lo mide después y sin intervenir la conversación: lee los registros de la aplicación y da, por proyecto, sesión y comando, cuánto contexto había al empezar y cuánto sumó el comando hasta su primera respuesta. Aísla cada proyecto, cosa que el informe de uso no hace.
   - La medición la hace quien conduce el proyecto, en su propia ventana. Quien mantiene el kit recibe las cifras y no escribe en el proyecto medido.
   Se observó con la adopción de un proyecto de código de unos 145 KB de documentos: el análisis sumó 63,7k tokens de contexto, la escritura 22,5k y en total 86,2k, con a lo sumo 9 puntos de sesión. Es un procedimiento inicial: se afina con más mediciones y con la calibración de los umbrales de la regla 4.
8. **Un registro histórico que crece se divide, no se resume.** La historia de la memoria, las decisiones, el changelog o una bitácora crecen por diseño, y eso está bien; lo que cuesta es leerlos enteros. Cuando uno pasa de unos 200 KB, la IA propone dividirlo y lo hace con autorización. Por debajo de eso no se divide: con 66 KB, dividir no ahorró contexto frente a leerlo entero y arriesgaba perderlo (RK-62, DK-041); hasta ese tamaño basta buscar en él, como dice la regla 4:
   - El archivo original queda como **índice**: un párrafo que dice qué es y cómo se busca, y una línea por entrada con su identificador o fecha y su título, agrupadas por tramo con un enlace a cada uno.
   - El texto pasa a **tramos** de unos 40 KB, en una carpeta junto al índice, **sin cambiar una palabra**: ni resumir, ni corregir, ni reordenar. Cada tramo se nombra por su primera y última entrada; el más reciente, por la primera y `_y_siguientes`, y no se renombra después para no romper enlaces.
   - Las entradas nuevas van al tramo más reciente y a su línea del índice, en la misma pasada. Cuando ese tramo pasa de unos 40 KB, la entrada siguiente abre uno nuevo.
   - Se comprueba antes de dar la división por hecha: cada entrada original está, completa y una sola vez, en algún tramo; los enlaces que apuntaban a una entrada se ajustan a su tramo y ninguno queda roto. Se dice qué se comprobó.
   - Si los tramos quedan en una subcarpeta, los enlaces relativos del propio texto necesitan un `../` más: es lo único que se ajusta, y se dice cuáles. «Sin cambiar una palabra» vale para el texto, no para esa ruta.
   - Un corte congelado, con su manifiesto de huellas, no se toca al ajustar enlaces; se dice cuáles se dejaron.
   - Hay una herramienta que hace la división y la comprobación en código, sin gastar tokens: [`dividir_registro.py`](../Herramientas/Sesion/README.md). Siempre con `--simular` primero, para ver tramos y enlaces afectados antes de escribir.
   - Desde entonces se lee el índice y se busca la entrada en su tramo.
   - Si lo que se encuentra no basta para responder (la entrada remite a otra, dice que sustituye o amplía a una anterior, o la que se buscaba no aparece), se abre el tramo que corresponde, aunque sea uno histórico, antes de contestar. Si no se abre, se dice qué se leyó y qué no: la respuesta no se presenta como completa. Dividir ahorra leer, no autoriza a completar con lo que se supone. Marcar en el índice qué entradas sustituyen o amplían a otras es opcional.
   Se observó con el registro de mejoras del propio kit (249 KB, dividido en un índice de 11 KB y seis tramos el 2026-11-02) y con la memoria de un proyecto que llegó a 188 KB.

## Qué no se adopta, y por qué

- **Proxies que comprimen el tráfico** (por ejemplo Headroom). Atacan salidas de herramientas, no la longitud de la conversación; el kit es sobre todo texto que debe leerse exacto; añaden un tercero por el que pasa todo el tráfico. La documentación de Claude Code dice que, con solo cambiar la dirección base, la suscripción sigue siendo la credencial activa, pero que los gateways de terceros no los audita ni respalda. Si alguien decide probarlo, es en su equipo, fuera del kit, con una sola tarea y el informe de uso antes y después.
- **Un archivo `.claudeignore`.** La documentación consultada de Claude Code no lo describe. Para impedir lecturas se usan reglas `deny` de `Read(...)` en la configuración de permisos.
- **Servidores de empaquetado o navegación de código.** Sirven a proyectos de código con archivos grandes; el kit y los proyectos que conduce son documentos.

## Por aplicación

| Aplicación | Medir | Limpiar o compactar | Otros |
|---|---|---|---|
| Claude Code | `/usage` (la semana con `w`) y `/context` | `/clear` al cambiar de tarea; `/compact` con instrucciones de qué conservar | `/effort` baja el razonamiento; los hooks de `PreToolUse` pueden filtrar salidas de pruebas; un `CLAUDE.md` corto y las instrucciones de tareas específicas en skills; consultar la [página de costos](https://code.claude.com/docs/en/costs) |
| OpenCode | Sin comando de uso documentado en las páginas consultadas | `/new` al cambiar de tarea; `compaction.auto` (activa por defecto) compacta al llenarse; `compaction.prune` quita salidas antiguas de herramientas y viene desactivada | `small_model` para tareas livianas; modelo por agente en la clave `agent` |
| ChatGPT Codex | `sesion.py consumo --aplicacion codex`, con el hilo identificado y un registro compatible; distingue contadores del hilo y cuota compartida de la cuenta | Abrir conversación nueva con la acción del cliente indicada en [NIVELES_DE_MODELO.md](NIVELES_DE_MODELO.md#cómo-abrir-una-conversación-nueva-en-cada-aplicación); no generalizar un comando de terminal a otros clientes | Esfuerzo de razonamiento y límites del lector en el [adaptador de Codex](Codex/README.md) |

Documentación consultada el 2026-10-26: [costos de Claude Code](https://code.claude.com/docs/en/costs), [pasarelas](https://code.claude.com/docs/en/llm-gateway), [configuración de OpenCode](https://opencode.ai/docs/config/) y [modelos de Codex](https://learn.chatgpt.com/docs/models).

La fila de Codex se concilió el 2026-12-01 con su lector local y las instrucciones por cliente. Se contrastaron los [comandos de terminal](https://learn.chatgpt.com/docs/developer-commands?surface=cli) y los [comandos de la extensión](https://learn.chatgpt.com/docs/developer-commands?surface=ide); esta consulta documental no acredita su ejecución en todos los clientes.
