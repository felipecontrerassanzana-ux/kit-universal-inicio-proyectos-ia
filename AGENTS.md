# Reglas para mantener este kit

Estas reglas son del mantenimiento de este repositorio. No son la plantilla de reglas para proyectos, que está en `01_Inicio_Universal/05_AGENTS_PLANTILLA.md`. Aquí se mantiene el kit; ningún proyecto usuario se trabaja desde esta carpeta.

Estado: mantenimiento activo. La versión vigente está en `README.md` y el corte, en `Mantenimiento/MEMORIA_PERSISTENTE_KIT.md`.

## Inicio de cada sesión

- Leer el corte vigente de `Mantenimiento/MEMORIA_PERSISTENTE_KIT.md`: dice quién conduce, qué permisos hay y qué sigue.
- Leer `Mantenimiento/CONTINUIDAD_2026-10-13.md`: qué se quería, qué se hizo y por qué, y cuánto del kit se leyó. Vale mientras la memoria no indique un documento de continuidad más reciente.
- Leer `Mantenimiento/ROADMAP_KIT.md`, el resumen de `Mantenimiento/CASOS_DE_TRASPASO.md` y el resumen de `Mantenimiento/REVISION_INTEGRAL_2026-10-13.md`.
- Comprobar Git antes de creer cualquier estado escrito: `git fetch`, `git status` y que la rama principal esté al día con el remoto.
- El chat no es la fuente de contexto. Tras una compresión o una sesión nueva, releer estos archivos.

## Fuentes de verdad

- Estado del mantenimiento, conducción y permisos: `Mantenimiento/MEMORIA_PERSISTENTE_KIT.md`.
- Mejoras pendientes: `Mantenimiento/ROADMAP_KIT.md`.
- Qué pasó en cada uso real: `Mantenimiento/CASOS_DE_TRASPASO.md`.
- Mejoras aplicadas y su fundamento: `Mantenimiento/REGISTRO_MEJORAS_KIT.md`.
- Evolución de versiones: `CHANGELOG.md`.
- Cómo se cambia el kit: `CONTRIBUTING.md`.
- Commits, ramas e integraciones: Git, no la documentación.

## Autoridad y permisos

- La autoridad es el responsable humano que indica la memoria del kit. Sus permisos vigentes están ahí; no se amplían por inferencia.
- Una opinión o una pregunta se responde en el chat, sin crear ni modificar archivos.
- Desde este repositorio no se escribe en proyectos usuarios. Se pueden leer para contrastar lo que el responsable informa de ellos; cada proyecto se modifica en su propia sesión y con sus reglas.
- No reescribir el historial de Git ni los registros históricos. Una corrección se añade con su fecha.

## Cómo se cambia el kit

- Trabajar en una rama, abrir una solicitud de revisión e integrarla en la rama principal. Agrupar varias correcciones chicas en una sola.
- Subir la versión solo cuando cambia una regla del núcleo. Los cambios de comandos, herramientas o registros no cambian la versión.
- No escribir commits, números de solicitud de revisión ni estados de rama en la documentación vigente.
- No agregar una regla sin un fallo observado que la justifique. El núcleo y los recursos se mantienen neutrales: sin nombres ni datos de proyectos; lo particular va en `Mantenimiento/`.
- Antes de escribir algo que dependa del comportamiento de una aplicación, consultar su documentación oficial vigente y, si se puede, observarlo en una prueba.
- Probar lo ejecutable antes de darlo por hecho: pruebas automáticas para Python; analizador estático y ejecución en Windows PowerShell 5.1 y PowerShell 7 para scripts de PowerShell. Decir qué se observó y qué no.
- Después de cambiar un comando en `04_Recursos_Reutilizables/Adaptadores/Claude_Code/skills/`, ejecutar `instalar.py` para actualizar la copia instalada.

## Registro en la misma pasada

- Cada resultado de un comando sobre un proyecto real se anota como caso cuando se conoce.
- Cada mejora propuesta y no aplicada se anota en el roadmap, con su evidencia.
- Al cerrar una unidad, actualizar el corte vigente de la memoria del kit y los documentos que repiten el dato.
