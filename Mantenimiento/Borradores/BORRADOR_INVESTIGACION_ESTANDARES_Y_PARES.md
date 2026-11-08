# Borrador: estándares abiertos y proyectos parecidos

> **Estado: aplicado** · origen: RK-66 a RK-73 · cerradas RK-66 a RK-70 y RK-72 (MK-124 a MK-127, MK-131, MK-137 y MK-185); siguen en el roadmap RK-71 y RK-73. Se lee como historia.

Investigación del 2026-11-03, volátil. Pasa a un documento final cuando esté confirmada. Lo que se decide de ella entra al [roadmap](../ROADMAP_KIT.md) (RK-66 a RK-73) y lo aplicado, al [registro de mejoras](../REGISTRO_MEJORAS_KIT.md). Casi todo viene de páginas oficiales leídas por un subagente; lo que es resumen de un modelo o de una fuente secundaria está marcado.

## Estándares abiertos

| Qué | Hallazgo | Fuente | Estado |
|---|---|---|---|
| `AGENTS.md` | Donado en diciembre de 2025 a la Agentic AI Foundation, de la Linux Foundation, con Anthropic y Block como cofundadores. Es Markdown sin campos obligatorios; el archivo más cercano gana. Cifras de adopción dispares (40.000 a 60.000 proyectos), de fuentes secundarias | [agents.md](https://agents.md), [OpenAI](https://openai.com/index/agentic-ai-foundation/) | Leído |
| Agent Skills (`SKILL.md`) | Publicado como estándar abierto en diciembre de 2025. Obligatorios: `name` (igual a la carpeta, 64 caracteres) y `description` (1024). Opcionales: `license`, `compatibility`, `metadata`, `allowed-tools` (experimental). Menos de 500 líneas y unos 5.000 tokens por skill. No define invocación manual ni argumentos ni qué hacer con campos desconocidos. Validador: `skills-ref` | [especificación](https://agentskills.io/specification), [guía de implementación](https://agentskills.io/client-implementation/adding-skills-support.md) | Leído; la lista de clientes no cargó |
| Claude Code | Ignora en silencio los campos que no reconoce. Soporta `disable-model-invocation` y `argument-hint`. Lee `AGENTS.md` solo si no hay `CLAUDE.md`; el patrón `@AGENTS.md` dentro de `CLAUDE.md` es el que su documentación muestra. El subagente dijo que la lectura directa existe desde la v2.1.277: no verificado | [skills](https://code.claude.com/docs/en/skills), [memoria](https://code.claude.com/docs/en/memory) | Leído |
| Codex | Lee `AGENTS.md` con tope de 32 KiB y skills de `.agents/skills/`. La invocación implícita se controla en `<skill>/agents/openai.yaml` con `policy.allow_implicit_invocation` (verdadera por defecto; con `false`, la invocación explícita con `$` sigue funcionando; texto literal). Se invoca con `$nombre` o `/skills`. Del frontmatter solo dice que `name` y `description` son obligatorios; no dice nada de otros campos ni de `.claude/skills`. El instalador del kit ya escribe ese archivo | [AGENTS.md](https://learn.chatgpt.com/codex/agent-configuration/agents-md), [skills](https://learn.chatgpt.com/codex/build-skills), [skills y plugins](https://learn.chatgpt.com/codex/skills-and-plugins) | Leído |
| OpenCode | Lee skills de `.opencode/`, `.claude/` y `.agents/`; ignora los campos desconocidos; no procesa `@` dentro de `AGENTS.md`; usa `CLAUDE.md` de respaldo. No leída la documentación de OpenCode 2 | [reglas](https://opencode.ai/docs/rules/), [skills](https://opencode.ai/docs/skills/), [comandos](https://opencode.ai/docs/commands/) | Leído (versión 1) |

## Proyectos parecidos

Leídos el README y el archivo de licencia el 2026-11-03. Ninguno muestra a la vez decisiones con su motivo, pausa y reactivación formales, módulos para proyectos que no son de software y casos reales documentados; esto no prueba que no exista, solo que no apareció.

| Proyecto | Licencia | Qué aporta | Madurez |
|---|---|---|---|
| okf-agent-memory (sknr y colaboradores) | MIT, verificada en su archivo | Memoria en dos capas (`AGENTS.md` de unos 400 tokens y `knowledge/` con búsqueda local), validación sin IA con puntaje mínimo y detección de contenido vencido, campo de quién verificó cada dato (`human/*` o `generated`), `log.md` automático | 851 estrellas, 236 commits, ritmo alto |
| ai-memory (Fabio Akita) | MIT, verificada | Captura por hooks, traspaso entre agentes que se reclama una sola vez, instalador que verifica SHA-256, índice derivable desde los archivos, camino por defecto sin llamadas a un modelo | 15.000 estrellas, 5.373 commits; Windows nativo experimental |
| agent-memory-system (Gaurav Singh, RavByte) | MIT, verificada | Etiquetas `[INFERRED]`, `[INCOMPLETE]`, `[PLANNED]`; escáner de secretos; `worklog` de solo agregar y `handoff` con siguiente paso; comprobación de memoria vencida para CI | 15 estrellas, joven |
| codex-context-memory (GRBY-NICE) | Dice MIT en el README, **sin archivo LICENSE** | `memory/` con estado actual, decisiones, tareas y traspaso; un experimento documentado de recuperación en una sesión limpia | 100 estrellas, una persona, sin herramienta aún |
| agent-state-framework (davidru) | Dice MIT en el README, **sin archivo LICENSE** | Estado en capas, `corrections.md` y `open-questions.md` de solo agregar, notas diarias inmutables, «el agente documenta errores, la persona los corrige» | 0 estrellas, 5 commits |
| agent-handover (PyPI) | No leído: la página exige un desafío del navegador | Traspaso de sesiones en Markdown y un archivo PAUSE, según una descripción de búsqueda | Pendiente (RK-72) |

## Licencia y procedencia

El kit usa PolyForm Noncommercial 1.0.0. Las ideas y los nombres genéricos de archivos no están protegidos; el código sí. Se reimplementa lo que sirve, adaptado y neutral, y se registra de qué proyecto salió la idea. El código ajeno solo entra con autoría y licencia verificadas en el archivo de licencia, no en el README, y conservando su aviso de copyright (regla de `AGENTS.md`). Los dos proyectos sin archivo de licencia solo sirven como fuente de ideas. Esto es lectura de las licencias, no asesoría legal.

## Sin verificar

- Las especificaciones de Codex y OpenCode 2 en su texto literal completo.
- Dónde busca cada aplicación los skills en la práctica (no se probó ninguna).
- Parte del detalle de ai-memory (carpetas de datos, algunos comandos), que vino de un resumen de modelo.
- Los archivos internos de los repositorios: solo se leyeron README y licencia.
