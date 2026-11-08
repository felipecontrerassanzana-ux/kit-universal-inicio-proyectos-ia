# Borrador: app de escritorio de Claude y extensión de VS Code, qué alcance da cada una

> **Estado: abierto** · origen: pedido del responsable tras la prueba de RK-140; une RK-135 · lo confirmado pasa al manual o al adaptador de Claude Code cuando se observe lo marcado «sin observar».

Borrador de investigación, 2026-11-07. No es documentación vigente: pasa al manual o a un adaptador cuando se confirme lo que dice «sin observar». Pedido del responsable, tras la prueba de RK-140 (método de investigación): saber si leer páginas que bloquean la lectura automática conviene hacerlo desde la app de escritorio o desde VS Code, y qué cambia para el kit.

## Fuentes y lo que se leyó

Documentación oficial, descargada con `curl` el 2026-11-07:

- <https://code.claude.com/docs/en/chrome> (entera).
- <https://code.claude.com/docs/en/vs-code> (entera, salvo la sección de accesibilidad).
- <https://code.claude.com/docs/en/desktop>: leídos el comienzo, «Preview your app», «Browse external sites», «Let Claude use your computer» y «Extend Claude Code». **No leídos:** sesiones en paralelo, entornos, SSH, Dispatch y la nube. Quien los necesite debe leerlos antes de afirmar algo.
- <https://code.claude.com/docs/en/computer-use> se descargó y no se leyó: lo de computer use sale de la página de escritorio.

Nada de esto se observó en una ventana real. Toda cifra o capacidad es lo que dice la documentación.

## Comparación

| Capacidad | App de escritorio (pestaña Code) | Extensión de VS Code |
|---|---|---|
| Leer una página web como lo haría una persona | Panel «Browser» integrado, con pestañas. Perfil limpio, sin tus sesiones ni historial. Se puede iniciar sesión dentro. Claude pide permiso por sitio (permitir una vez, siempre o negar) | Solo con la extensión Claude in Chrome y `@browser`, en tu navegador real, con tus sesiones |
| Actuar con tus sesiones iniciadas | Solo con la extensión Claude in Chrome | Con la extensión Claude in Chrome |
| Control de pantalla de otras aplicaciones (computer use) | Sí, en Windows y macOS, vista previa. Exige plan Pro, Max o Ultra; no Team ni Enterprise. En Windows el interruptor de Settings basta. Los navegadores quedan solo en vista; terminales y editores, solo clic | No aparece en su documentación |
| Conectores (servidores MCP con instalación gráfica) | Sí: botón «+» y directorio de conectores, sincronizados con la cuenta de claude.ai | Servidores MCP con `/mcp` en el panel o `claude mcp add`; sin directorio gráfico en la documentación leída |
| Skills y comandos | Los personales de `~/.claude/skills/` en sesiones locales, más los de la cuenta | Un subconjunto de los comandos de la CLI (se ven con `/`) |
| Plugins | Navegador de plugins integrado | Pestaña Plugins con marketplaces |
| Vista previa de la aplicación en construcción | Sí, con servidores configurables en `.claude/launch.json` y verificación automática | Solo a través de `@browser` |
| Varias sesiones en paralelo | Sí, en la barra lateral, con carpeta de trabajo propia por sesión | Varias conversaciones en pestañas o ventanas |
| Revisión de cambios | Diff con comentarios y seguimiento de la solicitud de revisión | Diff nativo del editor, puntos de control y rebobinado |
| Diagnósticos del editor | No aplica | Sí (`getDiagnostics`) |
| Sesiones remotas y en la nube | SSH, nube y Dispatch desde el teléfono | Pestaña Web para reanudar sesiones de la nube |
| Historial compartido con la CLI | No leído | Sí, con `claude --resume` |

## Lo que dice la documentación sobre el costo

- Chrome «activado por defecto» carga siempre las herramientas del navegador y sus instrucciones: **sube el uso de contexto**. La documentación recomienda conectarlo solo cuando haga falta (`@browser`).
- No hay ninguna cifra oficial que compare el costo de la app de escritorio con el de VS Code. Lo que sí es medible: `consumo_por_proyecto.py` lee los registros de las dos.
- Sin observar: si el panel Browser también carga herramientas de forma permanente y cuánto contexto añade.

## Qué cambia para el kit

1. **Leer páginas que bloquean (el 403 de `help.ui.com`).** Para sitios públicos que no piden sesión, el panel Browser de la app de escritorio basta y no necesita la extensión de Chrome. La extensión se reserva para páginas que exigen tu cuenta. La documentación dice que navegar por esos paneles no salta captchas ni compras sin la persona.
2. **RK-135 (probar computer use sobre la ventana del instalador).** La documentación lo confirma para Windows, plan Pro, Max o Ultra, con el interruptor en Settings. Sigue pendiente de probar, y VS Code no es el lugar.
3. **Método de investigación (RK-140).** El paso «descargar la fuente y citar desde el archivo» no depende de la superficie. Cuando una fuente bloquee la descarga directa, la salida lícita es el panel Browser, el Chrome de la persona o la descarga manual.
4. **Manual y guías de inicio.** Hoy dicen cómo abrir el kit en VS Code. Falta una línea sobre la app de escritorio como segunda forma de abrir un proyecto, una vez que se pruebe que los comandos `/kit-…` y los ganchos del kit corren allí.
5. **Ahorro de contexto.** Una regla breve para `AHORRO_DE_CONTEXTO.md`: no dejar las herramientas del navegador activadas por defecto; conectarlas cuando la tarea las pida.

## Sin observar (para probar en la app de escritorio)

- Que `/kit-retomar` y el resto de los comandos del kit se invoquen igual que en VS Code.
- Que el gancho de aviso de contexto del kit (el `UserPromptSubmit`) corra en la app de escritorio.
- Que `sesion.py cobertura` lea el registro de una sesión de escritorio, en la misma carpeta `~/.claude/projects/`.
- Que `consumo_por_proyecto.py` cuente las sesiones de escritorio.
- Que el panel Browser lea `help.ui.com` sin el 403 de la lectura automática.
- Cuánto contexto añade el panel Browser frente a `@browser`.

## Decisiones que quedan en manos del responsable

- Si abre la app de escritorio para esta prueba y qué plan tiene (computer use exige Pro, Max o Ultra).
- Si el kit pasa a declarar la app de escritorio como superficie admitida; hoy solo declara VS Code y la CLI.
