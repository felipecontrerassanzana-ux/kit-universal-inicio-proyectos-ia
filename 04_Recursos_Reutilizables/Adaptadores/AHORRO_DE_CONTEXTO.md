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
4. **Leer según el tamaño, no por costumbre.** Antes de leer un documento, mirar su tamaño. Hasta unos 20 KB se lee entero si hace falta. Entre 20 y 60 KB, por secciones o buscando lo que se necesita. Sobre 60 KB, solo buscando; un documento histórico no se lee entero salvo que la tarea lo pida. Estos umbrales son iniciales y se calibran con el uso.
5. **Las salidas voluminosas no entran enteras.** Los logs y las salidas de pruebas se filtran antes de leerlos, con `grep` o con la propia herramienta, o se encargan a un subagente que devuelve un resumen.
6. **Lo que no cambia se lee una vez.** No releer un archivo ya leído en la sesión salvo que pudiera haber cambiado.
7. **Medir antes de optimizar.** Mirar el informe de uso de la aplicación y el contexto cargado antes de añadir herramientas.

## Qué no se adopta, y por qué

- **Proxies que comprimen el tráfico** (por ejemplo Headroom). Atacan salidas de herramientas, no la longitud de la conversación; el kit es sobre todo texto que debe leerse exacto; añaden un tercero por el que pasa todo el tráfico. La documentación de Claude Code dice que, con solo cambiar la dirección base, la suscripción sigue siendo la credencial activa, pero que los gateways de terceros no los audita ni respalda. Si alguien decide probarlo, es en su equipo, fuera del kit, con una sola tarea y el informe de uso antes y después.
- **Un archivo `.claudeignore`.** La documentación consultada de Claude Code no lo describe. Para impedir lecturas se usan reglas `deny` de `Read(...)` en la configuración de permisos.
- **Servidores de empaquetado o navegación de código.** Sirven a proyectos de código con archivos grandes; el kit y los proyectos que conduce son documentos.

## Por aplicación

| Aplicación | Medir | Limpiar o compactar | Otros |
|---|---|---|---|
| Claude Code | `/usage` (la semana con `w`) y `/context` | `/clear` al cambiar de tarea; `/compact` con instrucciones de qué conservar | `/effort` baja el razonamiento; los hooks de `PreToolUse` pueden filtrar salidas de pruebas; un `CLAUDE.md` corto y las instrucciones de tareas específicas en skills; consultar la [página de costos](https://code.claude.com/docs/en/costs) |
| OpenCode | Sin comando de uso documentado en las páginas consultadas | `compaction.auto` (activa por defecto) compacta al llenarse; `compaction.prune` quita salidas antiguas de herramientas y viene desactivada | `small_model` para tareas livianas; modelo por agente en la clave `agent` |
| ChatGPT Codex | Sin dato en las páginas consultadas | Sin dato | Esfuerzo de razonamiento en `/model` |

Documentación consultada el 2026-10-26: [costos de Claude Code](https://code.claude.com/docs/en/costs), [pasarelas](https://code.claude.com/docs/en/llm-gateway), [configuración de OpenCode](https://opencode.ai/docs/config/) y [modelos de Codex](https://learn.chatgpt.com/docs/models).
