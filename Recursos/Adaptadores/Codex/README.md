# Adaptador de ChatGPT Codex

Lo propio de Codex dentro del kit. Los comandos se instalan con `instalar.py --aplicacion codex` (o desde el instalador del kit) en `~/.agents/skills/`; la traducción de los niveles del kit a modelos de Codex está en [MODELOS.md](MODELOS.md).

## Cobertura de lecturas

La versión 3.27.2 incorpora `sesion.py cobertura retomar --aplicacion codex`. El lector identifica el hilo por CODEX_THREAD_ID o CODEX_SESSION_ID, valida su carpeta y rechaza registros ajenos, forks y subagentes. La identidad no necesita eventos de consumo. Si no puede establecerla, devuelve SIN_REGISTRO con motivo y la IA declara sus lecturas manualmente.

Con registro válido, COMPLETA indica que se entregaron todos los rangos obligatorios; INCOMPLETA dice cuáles faltan. No demuestra comprensión. Se observó lectura acreditada y rechazo de llamadas no verificables en VS Code; terminal y escritorio necesitan observación propia. No se usan registros de otra sesión para suplirla.

En `functions.exec`, la forma acreditable es una sola llamada con objeto JSON literal estricto y resultado completo:

```javascript
text(await tools.exec_command({"cmd":"Get-Content -LiteralPath \"AGENTS.md\" -Raw","max_output_tokens":5000}));
```

La herramienta debe terminar con código cero, sin recortes, y entregar el texto que corresponde al archivo vigente. Proyectar solo `.output` pierde el código de salida y no cuenta. Tampoco cuentan resultados pendientes, salidas agregadas truncadas, variables, bucles o envoltorios arbitrarios. El formato del registro es interno; una variante desconocida queda sin acreditar.

Se admite un archivo literal por ejecución: Get-Content con Raw, TotalCount/First/Head/Tail, `Select-Object -Skip/-First`, `cat`, `type`, `head`, `tail`, `sed -n 'a,bp'` y `python -I` con la ruta real a `leer_seccion.py` del kit y una sección literal. Raw no se combina con filtros de líneas. No se expanden patrones ni variables y no se admiten secuencias de comandos; para completar un archivo grande, leer rangos separados hasta cubrirlo sin huecos. Búsquedas, listados e importaciones de CLAUDE.md no acreditan lectura. AGENTS se lee explícitamente.

El detalle de los requisitos comunes está en [herramientas de sesión](../../Herramientas/Sesion/README.md#cobertura-lectura-comprobada). Los tipos de llamada y resultado se contrastaron con el [protocolo oficial](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/models.rs) y tres registros identificados de VS Code; los eventos públicos de [codex exec](https://github.com/openai/codex/blob/main/codex-rs/exec/src/exec_events.rs) tienen otro esquema y no sustituyen el rollout de la sesión.

## Aviso del modelo en uso

Los comandos del kit piden un nivel de modelo según la tarea. [aviso_modelo.py](aviso_modelo.py) es un gancho (hook) `SessionStart`: Codex lo ejecuta al empezar, reanudar o limpiar una sesión y le pasa por la entrada estándar un JSON con el campo `model`, el identificador del modelo activo. El script escribe una línea, que Codex agrega como contexto para la IA:

> AVISO DEL KIT: el modelo en uso en esta sesión es `gpt-6.1-sol`, que el kit traduce al nivel intermedio (traducción provisional, Adaptadores/Codex/MODELOS.md). Úsalo para el aviso de nivel de modelo del comando.

Con esa línea, un comando compara el nivel que pide con el del modelo y avisa solo si difieren. Si el identificador no está en la traducción de MODELOS.md, la línea lo dice y no inventa un nivel.

Si falta el aviso, los comandos de Codex consultan automáticamente `python sesion.py modelo --aplicacion codex` de las herramientas de sesión antes de preguntar o detenerse. La retoma también incluye ese resultado. Se valida el hilo identificado por CODEX_THREAD_ID o CODEX_SESSION_ID y su proyecto, y se leen modelo y esfuerzo del contexto del turno abierto. Se rechazan otros hilos, forks, subagentes, turnos terminados, contexto ausente o incompatible y registros truncados durante esta lectura. No se toma el modelo predeterminado de config.toml ni el último registro por fecha. `MODELO: DATOS` permite continuar sin pedir que la persona declare de nuevo el modelo; `MODELO: SIN_DATOS` conserva el motivo y permite la consulta humana si aún hace falta. La traducción de nivel sigue siendo provisional.

Este respaldo lee el registro local: no aprueba ni activa ganchos, no cambia el modelo y no ejecuta una solicitud al modelo. El formato interno puede cambiar; la ausencia de datos compatibles no acredita que el gancho funcione o esté aprobado. La migración de rutas puede exigir revisar de nuevo su confianza aunque este respaldo evite la pregunta de identificación.

**Cómo se activa** (una vez por equipo):

1. Copia el bloque de [hooks.json](hooks.json) a `~/.codex/hooks.json` (en Windows, `C:\Users\<usuario>\.codex\hooks.json`). Si ya existe, suma el bloque a la lista `SessionStart` de `hooks`. Cambia `RUTA_DEL_KIT` por la carpeta del kit, escrita con barras normales (`/`).
2. Abre Codex. Un gancho que no es gestionado debe ser aprobado antes de correr: Codex avisa al iniciar que hay ganchos por revisar. En la terminal, abre `/hooks`; en la aplicación de escritorio, «Review hooks» en el cuadro de texto o «Settings > Hooks». Aprueba el de `aviso_modelo.py`.
3. Abre una conversación nueva. El gancho corre al iniciarla.

Se desactiva quitando el bloque, o desde `/hooks`. Si cambia la definición del gancho (por ejemplo, la ruta), Codex pide aprobarlo de nuevo.

**Qué hace y qué no**

- Solo lee el JSON de la entrada; no escribe en disco ni lee archivos. Ante cualquier problema (entrada vacía, JSON roto, identificador raro) termina en silencio con código 0.
- Agrega una línea de unos 60 tokens por sesión, no por mensaje.
- La traducción de la familia del modelo (`astra`, `sol`, `terra`, `luna`) a un nivel es la de MODELOS.md y es provisional: se actualiza en el script y en ese archivo a la vez.
- Requiere Python 3.9 o posterior, que el instalador del kit ya deja instalado.

**Lo que no está confirmado** (documentación consultada el 2026-11-06, [ganchos de Codex](https://learn.chatgpt.com/codex/hooks)):

- Visto el 2026-11-06 (caso C-47, relato de Felipe): el gancho corrió, Codex agregó la línea al contexto y la IA la usó («Estoy usando gpt-6-luna, que el kit clasifica provisionalmente como nivel rápido»). No se supo en cuál cliente ni si la conversación era nueva.
- Que `/new` produzca un inicio de sesión que dispare el gancho: la documentación solo dice que `source` puede valer `startup`, `resume`, `clear`, `compact` o `fork`.
- Actualización del 2026-11-30: un registro identificado de VS Code contiene dos contextos de aviso de modelo SessionStart. Eso acredita su recepción en esa sesión, sin probar todos los eventos ni clientes. UserPromptSubmit de consumo no aparece como aviso entregado; la configuración local solo conserva trusted_hash para SessionStart, no para ese evento.
- Con qué shell ejecuta Codex el comando en Windows: la página no lo dice. El comando del ejemplo (`python -I "ruta"`) se probó a mano en `cmd.exe`, PowerShell 7 y Windows PowerShell 5.1, no dentro de Codex.
- Que la persona vea la línea: la documentación habla de contexto para la IA («developer context») y no dice si la interfaz la muestra.

## Aviso preventivo entre mensajes

[aviso_consumo.py](aviso_consumo.py) consulta el hilo recibido en `UserPromptSubmit`: avisa desde 150k tokens del último pedido observado o ante nuevos umbrales de cuota. No suma caché a la entrada de Codex. La cuota pertenece a la cuenta compartida; el aviso incluye su reinicio. El bloque opcional está en [hooks.json](hooks.json): se activa sumando `UserPromptSubmit` a la configuración y aprobándolo en el cliente, conservando los ganchos existentes. Instalar comandos no activa este gancho. Ante datos incompatibles termina en silencio.

El lector admite identificadores alfanuméricos con guion o guion bajo. Tolera una línea final incompleta por escritura concurrente; un JSON dañado en medio del registro invalida la medición. El formato interno puede cambiar. Contrato contrastado con la [documentación oficial](https://learn.chatgpt.com/docs/hooks) el 2026-11-27; pruebas locales no acreditan observación interactiva.

### Si no llega el aviso

Comprueba que UserPromptSubmit esté configurado y revisado en el cliente. Codex exige confiar en la definición exacta: un cambio de ruta puede volver a dejar el gancho pendiente, aunque el script funcione al ejecutarlo a mano. No se debe editar la aprobación por archivo para suplir esa revisión. En Codex de terminal se revisa con `/hooks`; la [documentación oficial](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks) explica el proceso y los controles de otros clientes.

El texto normal de este evento entra como contexto para la IA; no garantiza una ventana visible para la persona. La IA comunica los avisos recibidos. Consultar manualmente el consumo antes y después de tandas largas sigue siendo necesario. Una prueba directa correcta no acredita que el cliente haya disparado el evento.

## Lectura explícita de consumo (experimental)

`python -I consumo_sesion.py REGISTRO --sesion ID --proyecto CARPETA` lee un JSONL de Codex cuya identidad y proyecto deben coincidir. No descubre la sesión por fecha. Devuelve el último acumulado del hilo y el último pedido sin sumarlos, más la cuota observada y avisos al 80/90 %. Datos de más de cinco minutos no generan avisos. El porcentaje corresponde a la cuenta, con posible actividad concurrente, y no se calcula desde tokens.

El ciclo la consulta con `sesion.py consumo --aplicacion codex` y `sesion.py cierre --aplicacion codex --consumo`. La identidad procede de CODEX_THREAD_ID o CODEX_SESSION_ID; si falta, informa SIN_DATOS. La consulta del ciclo conserva avisos en `~/.kit-universal/avisos-codex/`, una reserva atómica por hilo, límite, ventana y umbral. La CLI directa activa esa reserva con `--avisos-dir CARPETA`. Los comandos generados indican consultar antes y después de tandas largas y comunicar avisos nuevos. El gancho opcional descrito abajo avisa entre mensajes; no bloquea ni supervisa una solicitud del modelo. Rechaza forks y subagentes hasta disponer de atribución fiable. El esquema JSONL es interno y puede cambiar: un formato incompatible produce SIN_DATOS. La aprobación de la política no acredita comparación de modelos ni que el cliente muestre avisos dentro del turno.

Si la reserva de avisos falla por permisos, conserva los contadores válidos con `estado_avisos: SIN_RESERVA` y su motivo; los avisos pueden repetirse. Sin avisos no intenta crear esa carpeta.

El aviso de modelo y la cuota no miden longitud de conversación. La conducción debe advertir manualmente cuando conviene guardar continuidad y abrir otra conversación. Según la [documentación de ganchos](https://learn.chatgpt.com/docs/hooks), `UserPromptSubmit` puede aportar contexto al enviar un mensaje; `PostModelRequest` es diagnóstico y no puede cambiar el contexto ni bloquear solicitudes. La consulta manual antes y después de tandas largas sigue siendo necesaria.
