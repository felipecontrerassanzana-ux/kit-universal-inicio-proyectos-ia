# Memoria persistente del mantenimiento del kit

## Estado vigente — 2026-10-18

Este apartado se reemplaza en cada cambio y no pasa de unos 4 KB. Lo fechado está en la [historia de la memoria](MEMORIA_HISTORIA_KIT.md), que no se reescribe.

- Versión: kit 3.3.1, preparada en MK-068 para que Felipe la vea antes de integrarla; si la rama principal ya dice 3.3.1, se integró. Módulo de migración 1.3.0 y perfiles de aplicación 0.6. Comandos: nueve.
- Conducción: Claude, desde Claude Code en el equipo de Felipe, con acceso comprobado a archivos, Git y GitHub. Felipe es la autoridad humana.
- Permisos: delegación del mantenimiento con lo reservado explícito, en [DK-015](DECISIONES_KIT.md#dk-015--delegación-del-mantenimiento). No cubre escribir en proyectos usuarios.
- Decisiones vigentes de Felipe: en el [registro de decisiones](DECISIONES_KIT.md), DK-001 a DK-023.
- Adopción propia: el mantenimiento sigue el kit 3.0.0 desde el 2026-10-17, por indicación de Felipe. Estado vigente en este archivo, historia aparte y línea de estado en `AGENTS.md`, que remite la versión al README.
- Proyectos: contrastado en solo lectura el 2026-10-18. Web Tecno adoptó la 3.0.0 (WEB-D-043) y Web Tu Punto de Inicio también (D-056), ambos el 2026-10-17; la limpieza web declara la 3.1.0. Los tres pueden adoptar la 3.2.0 con `/kit-adoptar`: la limpieza antes de rotar credenciales, Web Tecno en la sesión de su informe de avance, Tu Punto en su próxima sesión.
- Uso real: quince casos, en [casos reales](CASOS_DE_TRASPASO.md). No observados desde el mantenimiento: `/kit-iniciar`, `/kit-pausar`, `/kit-reactivar`, `/kit-informe`, la bitácora de `/kit-cierre` y lo nuevo de la 3.1.0 y la 3.2.0.
- Fuera del repositorio, en el equipo de Felipe: los comandos instalados en su carpeta personal de Claude Code, reinstalados con la 3.0.0; en `Proyectos IA` del escritorio, los accesos directos, `Actualizar accesos.cmd` y `Horas por proyecto.cmd`; los respaldos anteriores a Git, en `Documents/Proyectos IA/_Archivo/KitUniversalInicioProyectosIA_Historico`.
- Qué sigue: el instalador del kit para Windows, con su [diseño](BORRADOR_INSTALADOR_KIT.md) y las decisiones de DK-023; se construye por etapas en sesiones nuevas, la primera en el nivel intermedio; RK-32, la prueba guiada en ChatGPT Codex, que puede hacer el arquitecto de Felipe, y en OpenCode, con el [borrador de guías](BORRADOR_GUIAS_CODEX_OPENCODE.md); el informe de avance de Web Tecno con `/kit-informe`, en su ventana; recibir PhoenixChapterManager; después PhoenixMultiAgentMethodology, de cuya recepción depende lo que Felipe decida sobre MultiAI. Lo demás, en el [roadmap](ROADMAP_KIT.md).
- Lectura para retomar: este estado, el roadmap y el resumen de los casos. Para el porqué: la [historia](MEMORIA_HISTORIA_KIT.md), la [continuidad](CONTINUIDAD_2026-10-13.md) y la [revisión integral](REVISION_INTEGRAL_2026-10-13.md).
