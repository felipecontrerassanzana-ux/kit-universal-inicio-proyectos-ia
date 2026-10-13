# Continuidad del mantenimiento — traspaso desde la conversación inicial

2026-10-13 · Escrito por Claude al cerrar la conversación en la que tomó el mantenimiento del kit. Esa conversación se abrió sobre la carpeta de usuario de Felipe, no sobre la del kit, así que ni su historial ni su memoria automática se ven desde aquí. Este documento lleva a los archivos lo que solo estaba en ella: qué se quería, qué se hizo y por qué, qué salió mal, y qué falta.

No reemplaza a la [memoria del kit](MEMORIA_PERSISTENTE_KIT.md), que tiene el corte vigente, ni a los [casos reales](CASOS_DE_TRASPASO.md) ni al [roadmap](ROADMAP_KIT.md). Es el relato que los conecta. Describe el estado al 2026-10-13; lo que cambie después se registra en la memoria, no aquí.

## 1. Qué quiere Felipe

Felipe armó este kit durante cerca de un mes con ChatGPT y Codex. Lo que pidió y fue precisando, en orden:

- **Que el kit sea el iniciador de cualquier proyecto**, nuevo o antiguo, y que permita traspasar proyectos entre aplicaciones de IA sin perder contexto.
- **Trabajar en adelante con Claude Code.** Los proyectos viven en `Documents/Proyectos IA/ChatGPT/`; el nombre de la carpeta es histórico y dijo que da lo mismo. No se renombra: hay rutas absolutas en documentos y scripts.
- **Que Claude tome el control de toda la carpeta de proyectos**, proyecto por proyecto, y que en cada uno la IA a cargo lea todo y forme su propia visión, no solo el resumen del traspaso.
- **Un acceso directo por proyecto** que abra VS Code en su carpeta. Lo estableció como regla para todo proyecto, nuevo o antiguo.
- **Saber cuántas horas dedica a cada proyecto**, y más adelante poder estimar cuánto tomará uno nuevo.
- **Que lo aprendido en cada traspaso quede registrado** como base de conocimiento, y las mejoras propuestas como un roadmap.
- **Que el traspaso entre sesiones sea contundente y no un resumen.** Este documento responde a ese pedido.

Cómo decide: delega el criterio técnico («si tú crees que es necesario, entonces tiene que ir») y aprueba con frases cortas como «hazlo». Las decisiones sobre sus proyectos son suyas: pausar, retomar, cambiar de conductor, adoptar. Hace preguntas que parecen de pasada y suelen señalar un hueco real; conviene tomarlas en serio. Varias mejoras salieron de ellas: la diferencia entre recibir y adoptar, el `CLAUDE.md` de respaldo, los accesos directos, el comando de revisión, las horas, la entrada propia del kit y este documento.

Sus preferencias generales de trabajo están en `~/.claude/CLAUDE.md` de su equipo, que se carga en todos sus proyectos.

## 2. Cómo se trabaja con él en este mantenimiento

- Felipe abre una conversación por proyecto, cada una en su ventana de VS Code. En la del kit pega lo que respondieron las otras y pide opinión.
- El mantenedor contrasta lo pegado leyendo el proyecto, con el permiso de lectura que Felipe dio sobre todos los proyectos, y le dice qué responder en la otra conversación. No escribe en esos proyectos.
- Lo que cada caso enseña se anota en los casos reales y, si es una mejora no aplicada, en el roadmap, en la misma pasada.
- Cuando Felipe pega en otra conversación un texto preparado aquí y este contiene una decisión, esa sesión le pide confirmarla con sus palabras. Hay que recordarle que escriba él la primera frase.
- El modo automático de Claude Code bloqueó varias veces la integración en la rama principal, aunque Felipe había dicho «hazlo». Pasó cuando la autorización fue explícita y amplia: «te autorizo a hacer cualquier cambio necesario». Si vuelve a bloquear, explicarlo y darle el comando; no buscar un rodeo.

## 3. Qué se hizo y por qué

### 12 de octubre

**Diagnóstico.** Felipe pidió una opinión sobre el kit. La conclusión fue que el diseño de fondo es bueno y el problema es otro: estaba sobre-especificado y nunca había migrado un proyecto de punta a punta. Tenía 25 versiones en una semana, y cada fallo de un ensayo en papel se había convertido en más párrafos de prohibiciones. El detalle está en la sección 4.

**Orden acordado.** La recomendación inicial fue congelar el kit y hacer un traspaso real antes de tocarlo. Felipe preguntó si no convenía arreglar antes algunos puntos, y tenía razón en parte. Se acordó: primero lo barato que la prueba misma necesita, luego el traspaso real, y recién después los cambios de estructura, con evidencia.

**Kit 2.5.26.** Tres ajustes previos a la prueba: una herramienta de inventario y comparación por SHA-256; los registros de mantenimiento fuera de la raíz, en `Mantenimiento/`, con la lectura del CHANGELOG acotada; y el iniciador de traspaso con un solo procedimiento en lugar de dos. Después, la regla del archivo de entrada por aplicación en el componente 05.

**Cómo tomar el control de los proyectos.** Se descartó copiar: Claude Code lee el mismo disco, así que cada proyecto se recibe en su lugar. Se definieron los pasos por proyecto y que cada uno se trabaja en su propia carpeta.

**Kit 2.5.27, adaptación a Claude Code.** Felipe pidió alinear el kit para trabajar con Claude. Se actualizó su línea de comandos, se creó el adaptador con los comandos `/kit-…` y su instalador, la plantilla breve de reglas y el bloqueo de escritura para pausas. Se probó en sesiones reales que `AGENTS.md` carga solo y que el bloqueo rechaza escrituras.

### 13 de octubre

**Tres proyectos recibidos**: MultiAI-Work-Methodology, Web Tu Punto de Inicio y Web Tecno. En Tu Punto se adoptó además la versión 2.5.27 y se levantó la pausa. Cada caso está en [casos reales](CASOS_DE_TRASPASO.md), con lo que funcionó, lo que falló y lo que se corrigió.

**Correcciones sobre la marcha**, todas sin cambio de versión: no ejecutar scripts del proyecto durante una recepción; no registrar el cambio de conductor sin mirar las reglas del proyecto; identificadores de Git fuera de la documentación; integrar una versión antes de adoptarla; `CLAUDE.md` de respaldo en todos los proyectos; que el estado conste en los archivos que se cargan solos.

**Herramientas nuevas**: `/kit-revisar`, accesos directos por proyecto, horas por proyecto, bitácora de sesiones en `/kit-cierre`.

**Orden del mantenimiento**: base de casos reales, roadmap, entrada propia del repositorio y este documento.

## 4. Diagnóstico del kit

Lo que el kit hace bien, y que explica por qué recibir un proyecto cuesta pocos pasos:

- Saca el contexto del chat: entrada, reglas, memoria y decisiones viven en archivos.
- Deja escrito qué está pausado y qué está autorizado, y separa lo aprobado de lo propuesto.
- Distingue preparado, comprobado y aceptado, y no toma un «entendido» como prueba.
- Declara sus propios límites.

Lo que le falta:

- **Evidencia.** Hasta el 12 de octubre no había un solo traspaso completo. Ahora hay tres recepciones, una adopción y una retoma, todas dentro del mismo disco y con la misma aplicación.
- **Tamaño.** Iniciar un diagnóstico de migración exigía leer íntegros unos 265 KB. El módulo de migración pesa 68 KB, en párrafos de hasta mil caracteres con estilo telegráfico.
- **Duplicación.** La misma regla vive en cuatro o cinco archivos y cada corrección se replica a mano.
- **Mezcla de bitácora y método.** Resuelto en parte al mover los registros a `Mantenimiento/`.
- **Control solo en prosa.** Resuelto en parte con la herramienta de inventario.
- **Costo de adopción.** No es del kit sino de cómo cada proyecto repite su estado, pero el kit lo induce: en un proyecto, cambiar una versión o un estado obligó a editar doce o trece documentos.

La tesis que los casos van confirmando: los comandos cortos más los archivos del proyecto bastan; el aparato de copia, snapshots y doble autoridad del módulo de migración solo se justifica para destinos sin acceso al disco, y eso no se ha probado.

## 5. Errores del mantenedor y lo que enseñan

Se anotan porque cada uno dejó una regla.

| Error | Cómo se detectó | Regla que dejó |
|---|---|---|
| Afirmar que Claude Code no lee `AGENTS.md` por sí solo y proponer un `CLAUDE.md` índice en la carpeta que contiene los proyectos. Desde la versión 2.1.277 sí lo lee, y ese índice habría desactivado la lectura en todos | Al consultar la documentación oficial antes de escribir el cambio | Consultar la documentación vigente antes de afirmar cómo se comporta una aplicación |
| Presentar como «proyectos con entrada del kit» a los que solo tenían archivos de entrada propios y anteriores al kit | Una pregunta de Felipe sobre en qué momento se adopta el kit | Recibir y adoptar son pasos distintos; comprobar la versión declarada, no la presencia de archivos |
| Preparar para otra sesión un texto que daba por integrada una versión que seguía en una rama | La otra sesión lo comprobó y detuvo la adopción | Integrar antes de adoptar; no escribir estados de Git en la prosa |
| El actualizador de accesos creaba los 19 accesos y los borraba en la misma pasada | Al ejecutarlo de verdad, no en la prueba sintética | Probar con la forma real de invocación, no solo con la función |
| Prohibir en un comando «ejecutar cualquier programa», lo que impidió una consulta inofensiva | El caso siguiente | Las prohibiciones amplias generan preguntas innecesarias; nombrar lo que se prohíbe |
| Una ruta de ejemplo dañada en un README | Relectura del resultado | En esta máquina, los textos con barras invertidas no se escriben desde un bloque de comandos de Python embebido; se usa la herramienta de escritura |
| Dejar aprendizajes y mejoras solo dichos en la conversación | Felipe preguntó si se estaban registrando | Casos y roadmap en la misma pasada |

## 6. Estado de cada proyecto

Trece carpetas de trabajo. Las tres primeras tienen caso registrado.

| Proyecto | Recepción | Kit | Estado | Qué sigue |
|---|---|---|---|---|
| Web Tu Punto de Inicio | Hecha; conduce Claude Code | 2.5.27 | Activo | `/kit-revisar` antes de aplicar decisiones de navegación; confirmar `CLAUDE.md` de respaldo |
| Web Tecno | Hecha; conduce Claude Code | Adaptación antigua sin versión; adopción propuesta | Pausado | Aceptar o no la adopción; revisar al retomar |
| MultiAI-Work-Methodology | Informe entregado, sin respuesta | No se adopta | Detenido como antecedente | Responder: recepción documental sin rol |
| PhoenixMultiAgentMethodology | No | Sin versión | Con metodología propia extensa | Siguiente recepción propuesta; de él depende la decisión sobre MultiAI |
| Informe Qbb | No | 2.5.26, adoptado desde otra aplicación | Por comprobar | `/kit-recibir`; tenía cambios sin commitear |
| PhoenixChapterManager | No | 2.5.26, adoptado desde otra aplicación | Por comprobar | `/kit-recibir`; 17 GB, con entorno de Python y perfiles de navegador dentro |
| Proyecto NAS, PhoenixAgentCoordinator, PhoenixDocumentManager, cybersec-research-lab, LLM Personality Engineering | No | Sin versión | Por comprobar | `/kit-recibir` cuando Felipe los abra |
| ia-local, ia-tecnoingenieria, cumplimiento-tecnoingenieria, ia-local-piloto, Migración IA, Libro | No | No siguen el kit | Proyectos de Felipe fuera de `ChatGPT/` | Sin plan; tienen acceso directo |

Felipe prefiere avanzar por los proyectos que necesita trabajar, no por un orden fijo. Lo que se sabe de los no recibidos viene de un relevamiento de solo lectura y de los registros de la coordinación anterior en `Migración IA`, no de haberlos leído.

## 7. Qué hay en el kit y qué hay fuera

En el repositorio, todo integrado en la rama principal:

- Núcleo, métodos, módulos y plantillas originales, en versión 2.5.27.
- `04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/`: inventario y comparación.
- `04_Recursos_Reutilizables/Adaptadores/Claude_Code/`: siete comandos, instalador, bloqueo de pausa, accesos directos y horas por proyecto.
- `Mantenimiento/`: memoria, roadmap, casos, registro de mejoras, relevo anterior y este documento.
- `AGENTS.md` y `CLAUDE.md` en la raíz: reglas de mantenimiento.

En el equipo de Felipe, fuera del repositorio:

- Los comandos instalados en `~/.claude/skills/`, que apuntan al kit por ruta absoluta. Si el kit se mueve, hay que reinstalarlos.
- `~/.claude/CLAUDE.md`, con sus preferencias generales.
- En el escritorio, la carpeta `Proyectos IA`: 19 accesos directos, `Actualizar accesos.cmd` y `Horas por proyecto.cmd`. Los dos `.cmd` contienen sus rutas y exclusiones.
- La carpeta `Historico/` del kit, local y excluida de Git: 79 copias de respaldo de la etapa anterior. Sigue ahí; el mantenedor actual no la usa porque Git ya conserva las versiones. No se decidió qué hacer con ella.

Entorno comprobado: Windows 11, Claude Code 2.1.296 en la línea de comandos y en la extensión de VS Code, PowerShell 7.6.6, Python 3.12.10, GitHub CLI 2.102.0. Git quedó en 2.55.0.3 con un parche menor disponible, sin aplicar.

## 8. Cuánto del kit leyó el mantenedor

Felipe preguntó si el kit se había leído completo. No. El diagnóstico y los cambios se hicieron leyendo alrededor de un tercio del contenido original.

Leído íntegro:

- `README.md`, `00_INICIADOR_PARA_ORQUESTADOR.md`, `CONTRIBUTING.md`.
- Componentes 05 y 08 del núcleo.
- Módulo de migración: `README.md` e `INICIADOR_TRASPASO.md`.
- La memoria y el relevo de mantenimiento tal como estaban al empezar.
- El informe de la revisión anterior de la versión 2.5.24, en `Proyectos IA/Claude/Revision Kit Universal IA/`.

Leído en parte:

- Componente 06: su bloque de reanudación, no el resto.
- `BASE_CONOCIMIENTO_PLATAFORMAS.md`: cabecera, tabla de fuentes y perfil de Claude Code.
- `CHANGELOG.md`: las entradas más recientes y los títulos.
- `REGISTRO_MEJORAS_KIT.md`: solo el final.
- Componentes 01 y 07: líneas sueltas, las que se editaron.

No leído:

- Componentes 02, 03 y 04 del núcleo, y el grueso del 01 y el 07.
- Todos los métodos transversales, incluido `CAPACIDADES_Y_METODO_GENERAL.md`, que el propio kit cita como recorrido común.
- Los otros cinco módulos especializados y sus documentos.
- `MANUAL_USUARIO.md`.
- Las diez plantillas originales y el núcleo técnico de Windows.
- `Historico/`.

Consecuencias:

- La plantilla breve 11 resume el componente 05, que sí se leyó. No se contrastó con el 04 ni con el método común.
- Las propuestas de estructura del roadmap, sobre todo separar el contenido de traspasos y deduplicar reglas, tocan archivos no leídos.
- La revisión anterior de la versión 2.5.24 también fue parcial y lo declara.

Por eso la primera tarea de la próxima sesión es leerlo todo. Ver la sección 10.

## 9. Qué no está comprobado

- Ningún traspaso con copia entre carpetas, ni hacia una aplicación sin acceso al disco.
- Ningún proyecto recibido tenía trabajo activo ni estaba en Git con historial relevante.
- `/kit-iniciar`, `/kit-revisar`, `/kit-pausar` y la bitácora de `/kit-cierre` no se han usado sobre un proyecto.
- El bloqueo de pausa solo se observó en una carpeta de prueba.
- Abrir un acceso directo con doble clic: no se probó para no abrir ventanas en la pantalla de Felipe.
- Los últimos ajustes de comandos del 13 de octubre: adopción sin versión, reglas de primera recepción y línea de estado.
- Que una sesión nueva sobre la carpeta del kit retome bien con estos archivos. Se comprobó que carga las reglas; no que conduzca.

## 10. Qué sigue, en orden

1. **Leer el kit completo.** Ejecutar `/kit-revisar` sobre esta misma carpeta, sin `Historico/`. Debe dejar su revisión en `Mantenimiento/` y decir qué de este documento y del roadmap cambia al haber leído todo. Es además el primer uso real de ese comando.
2. **Cerrar los casos abiertos** cuando Felipe traiga las respuestas: MultiAI, la adopción de Web Tecno y el respaldo en Tu Punto.
3. **Recibir PhoenixMultiAgentMethodology**, o el proyecto que Felipe necesite trabajar.
4. **Decidir los cambios de estructura** del roadmap con la lectura completa y al menos un caso más. Presentárselos a Felipe antes de aplicarlos, agrupados en una sola versión.
5. **Pendientes menores:** explicar en el manual lo del texto pegado; decidir qué hacer con `Historico/`; guardar el detalle de horas cada cierto tiempo.

## 11. Para quien abra la próxima sesión

Las reglas se cargan solas desde `AGENTS.md`. Leer después, en este orden: el corte vigente de la memoria, este documento, el roadmap y los casos. Comprobar Git antes de creer cualquier estado. Y empezar por la tarea 1: hasta leer el kit completo, tratar las propuestas de estructura como hipótesis.
