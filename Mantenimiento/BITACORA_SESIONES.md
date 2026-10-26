# Bitácora de sesiones del mantenimiento del kit

Una línea por sesión de trabajo: fecha, hora de cierre y qué se hizo. La duración no se anota; se calcula aparte con `tiempo_por_proyecto.py`, en el [adaptador de Claude Code](../04_Recursos_Reutilizables/Adaptadores/Claude_Code/README.md).

| Fecha | Cierre | Qué se hizo |
|---|---|---|
| 2026-10-20 | 20:48 | Versiones 3.3.0 a 3.3.2; manual común; requisitos y primeros pasos; instalador de comandos para ChatGPT Codex y OpenCode; borrador de las guías; diseño del instalador (RK-34, DK-023 y DK-024); memoria y registros al día |
| 2026-10-20 | 21:07 | Instalador, etapa 1 (MK-072): comandos y `instalar.py` en `Comandos_del_kit/`, versión escrita en cada comando, `--versiones` y `--retirar-obsoletos` (RK-17) |
| 2026-10-24 | 13:59 | Instalador del kit para Windows, etapas 2 a 6 parcial (MK-073 a MK-080): pasos 00 a 06 con Python por el gestor oficial, ventana con seis pestañas, mantenimiento y comprobaciones, lanzador `Instalador del kit.cmd`, aplicaciones de IA con método oficial, accesos del escritorio, pestaña Guías con formato y búsqueda, OpenCode de escritorio y guía para personas; decisiones DK-025 a DK-027 (Python con el gestor oficial, ampliación del instalador, Qwen Code con modelo local); caso C-16; roadmap RK-35 a RK-37; faltan la prueba real de Felipe (etapa 6) |
| 2026-10-25 | 11:48 | Instalador: «Qué necesitas» con el porqué de cada cosa, estado de los comandos por aplicación y bloqueos con su razón (MK-081); `core.quotepath` explicado en lenguaje simple; Inicio compacto con ayuda al pasar el mouse y ventana a la medida de la pantalla (MK-082); prueba en equipo limpio descrita con Windows Sandbox; falta la prueba real de Felipe |
| 2026-10-25 | 20:00 | Primera prueba real del instalador y logs completos (MK-083); guía de instaladores en borrador, aplicada al piloto, y los defectos del motor que halló (MK-084 a MK-086); dos pruebas de `@kit-adoptar` en OpenCode y comandos de entrada corregidos (MK-087, C-17, C-18); quedan RK-42 y RK-43, las solicitudes de revisión sin fusionar y las pruebas de Felipe |
| 2026-10-26 | 10:28 | Niveles de modelo por capacidad y modo reducido (MK-088), reglas de ahorro de contexto y ciclo de sesiones (MK-089) tras revisar el informe de uso y dos propuestas externas sobre un proxy; cuatro solicitudes fusionadas en `main`; quedan RK-42 parcial, RK-44, RK-45 y RK-46 |
