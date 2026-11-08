# Proyectos para probar los comandos

Registro interno del mantenimiento (por eso nombra proyectos reales): qué trata cada proyecto de `Proyectos IA`, en qué estado está frente al kit y qué comando conviene probar en una copia suya. Sirve para elegir con cuál probar sin tener que reconocer todo de nuevo.

Cómo se usa: las pruebas se hacen en copias completas hechas en la carpeta temporal de la sesión, nunca en los originales (DK-037), con el banco de pruebas (`Banco_de_pruebas/README.md`), y lo observado se anota como caso. Las carpetas de credenciales no se copian. Los originales no se tocan desde aquí.

Este registro es un corte, no una fuente de verdad: el estado de cada proyecto está en su propia memoria. Se vuelve a medir con `reconocer_proyecto.py` antes de elegir uno. Corte: 2026-11-04, con el kit en 3.14.0. Lo marcado `[INFERIDO]` salió del nombre de la carpeta o del reconocimiento mecánico, no de leer el proyecto.

## Proyectos con trabajo vivo

| Proyecto | De qué trata | Estado frente al kit | Casos ya hechos | Para probar |
|---|---|---|---|---|
| Web Tu Punto de Inicio | Sitio web de un negocio, con informes a un cliente, historia y decisiones divididas en índice y tramos | Línea de estado y memoria con historia; el reconocimiento dice que declara la 3.5.0, pero C-23 anotó una adopción de la 3.10.0: contrastar antes de usarlo | C-02, C-03, C-04, C-14, C-23, C-25, C-29 | `/kit-informe` (hace informes); `/kit-adoptar` a la 3.14.0; pausa y reactivación ya vistas en C-29 |
| Web Tecno | Sitio web de la empresa, con informes y una memoria de gobierno propia | Línea de estado y memoria sin versión declarada; adoptó la 3.3.2; roadmap y guía de relevo desfasados según C-27 | C-05, C-06, C-09, C-13, C-27, C-33 | `/kit-informe`; `/kit-adoptar` a la 3.14.0; su desfase de decisión y de maqueta es la evidencia de RK-108 (el aviso `versiones` no lo ve) |
| Proyecto NAS | Proyecto de un NAS, con decisiones en un solo archivo `[INFERIDO]` | Sin Git, sin memoria con el nombre del kit y sin línea de estado | C-31 | `/kit-informe`; `/kit-adoptar` partiendo de un proyecto sin Git |
| Phoenix_Subtitle_Workflow | Flujo de trabajo de subtítulos, de código | Adoptado (3.10.0, C-22); línea de estado, memoria e historia; 0 hallazgos del verificador | C-22, C-26 | `/kit-cierre` y `/kit-retomar` en un proyecto de código |
| limpieza-web-tecnoingenieria | Intervención sobre un sitio web comprometido | Línea de estado y memoria con historia; credenciales locales ignoradas por Git | C-12, C-15, C-30 | `/kit-retomar` en un proyecto de intervención (ya visto); cuidado: toca un sistema real, solo en copia sin credenciales |
| ia-local-piloto | Piloto de IA local con instalador | Reglas de 18 KB sin línea de estado; sin memoria con el nombre del kit; rama de trabajo `mejoras-instalador-tanda-2` | C-16, C-18, C-26 | `/kit-adoptar` (ya se detuvo bien ante la rama); `/kit-cierre` |
| PhoenixChapterManager | Aplicación de gestión de capítulos `[INFERIDO]`, a medio adoptar | Declara la 2.5.26; sin línea de estado y sin estado vigente | C-27 | `/kit-adoptar` desde la 2.5.26 con memoria de 12 KB |
| Informe Qbb | Informe técnico de regularización digital de una empresa | Declara la 2.5.26; sin línea de estado ni estado vigente; proyecto cerrado | C-31 | `/kit-adoptar` desde la 2.5.26; con la carpeta de credenciales fuera de la copia |
| cybersec-research-lab | Laboratorio de investigación en ciberseguridad, con memoria propia en `memory/` | Sin línea de estado y sin memoria con el nombre del kit | C-32 | `/kit-adoptar` en un proyecto con memoria propia; su verificador propio no se ejecuta |

## Proyectos recibidos de otra aplicación

| Proyecto | De qué trata | Estado frente al kit | Casos ya hechos | Para probar |
|---|---|---|---|---|
| PhoenixMultiAgentMethodology | Metodología multiagente con decisiones propias (`PMAM-D-nnn`) | Reglas de 1 KB sin línea de estado, memoria sin estado vigente | Ninguno | `/kit-recibir`: es el caso propuesto de RK-11, una metodología extensa; ver si hay trabajo activo |
| PhoenixDocumentManager | Gestor de documentos con sistema de colaboración multiagente `[INFERIDO]` | Memoria de 18 KB, sin estado vigente; traspasos de 340 KB y gobierno de 195 KB | Ninguno | `/kit-recibir` con archivos grandes; sirve para probar la división de registros |
| PhoenixAgentCoordinator | Coordinador de agentes `[INFERIDO]` | Reglas de 1,2 KB, memoria de 2,1 KB sin estado vigente | Ninguno | `/kit-recibir` en un proyecto chico |
| MultiAI-Work-Methodology | Metodología de trabajo con varias IA | Reglas de 1 KB, sin línea de estado | C-01, C-10 | Ya recibido; sirve para `/kit-adoptar` |
| Piloto_MultiAI | Piloto de la misma metodología `[INFERIDO]` | Igual que el anterior | Ninguno | `/kit-recibir` en un proyecto chico |
| LLM Personality Engineering | Ingeniería de personalidad en modelos de lenguaje | Reglas de 4,4 KB sin línea de estado; sin memoria; traspasos de 759 KB | C-33, C-35 | Ya recibido y revisado; no vuelve a aportar |
| cumplimiento-tecnoingenieria | Cumplimiento normativo de la empresa `[INFERIDO]` | Sin reglas ni memoria | C-33, C-35 | Ya recibido y revisado; no vuelve a aportar |
| ia-tecnoingenieria | IA para la empresa, con cronograma `[INFERIDO]` | Sin reglas ni memoria | C-33 | Ya recibido; no vuelve a aportar |
| Libro | Un libro `[INFERIDO]` | Sin reglas ni memoria | Ninguno | `/kit-iniciar` o `/kit-recibir` en un proyecto no técnico; hay que leerlo antes |
| ia-local | Antecesor de ia-local-piloto `[INFERIDO]` | Sin reglas ni memoria; 2 cambios sin guardar a propósito | Ninguno | Poco útil: es un origen del piloto |

## Nombres neutros para los borradores

Los borradores de `Borradores/` no nombran empresas (DK-054). Cuando una evaluación se hizo en un proyecto cuyo nombre lleva el de una empresa, el borrador usa el nombre neutro de esta tabla y quien necesite saber de cuál se trata viene aquí, que es un registro interno. Un proyecto cuyo nombre no lleva el de una empresa se cita con su nombre y enlaza su fila de las tablas de arriba como referente de qué trata. Se agrega una fila antes de usar un nombre nuevo en un borrador.

| Nombre neutro | Proyecto real | De qué trata |
|---|---|---|
| Sitio web de un negocio | Web Tu Punto de Inicio | Sitio web de un negocio, con informes a un cliente, historia y decisiones divididas en índice y tramos |
| Sitio web de una empresa | Web Tecno | Sitio web de una empresa, con informes y una memoria de gobierno propia |
| Intervención sobre un sitio comprometido | limpieza-web-tecnoingenieria | Intervención sobre un sitio web comprometido, con credenciales locales |
| Cumplimiento normativo de una empresa | cumplimiento-tecnoingenieria | Cumplimiento normativo de una empresa |
| IA para una empresa | ia-tecnoingenieria | IA para una empresa, con cronograma |
| Informe de regularización digital | Informe Qbb | Informe técnico de regularización digital de una empresa; proyecto cerrado |

## No son proyectos para probar

`Claude` (revisión del kit de otra sesión), `OpenCode` (carpeta que agrupa copias, C-17), `Migración IA` y `MIGRACION_TOTAL_IA` (traspasos), `PhoenixAgentCoordinator_archivado_2026-09-29`, `_Archivo` y `_Pruebas`. Hallazgo menor: `Migración IA/docs/entradas/WEB_TECNO.md` enlaza todavía la ruta `ChatGPT/`, anterior a la mudanza.

## Qué probar primero

1. `/kit-recibir` sobre PhoenixMultiAgentMethodology (RK-11) o PhoenixDocumentManager, que son los que ningún caso ha recibido, y con eso RK-107.
2. `/kit-informe` sobre Web Tu Punto de Inicio, Web Tecno o Proyecto NAS, como segundo caso de RK-99.
3. Buscar un proyecto que declare una versión en su README o roadmap, para ver el aviso `versiones` de MK-164 con un caso real: hasta ahora ninguno de los de esta lista lo dispara.
