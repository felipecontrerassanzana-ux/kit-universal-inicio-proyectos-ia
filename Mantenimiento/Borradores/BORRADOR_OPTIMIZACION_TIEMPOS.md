# Borrador: optimizar los tiempos del flujo de comprobación (RK-143)

> **Estado: aplicado** · origen: RK-143 · lo confirmado pasó a MK-210 y DK-053 (flujo solo en Windows y por alcance); en RK-143 queda la integración automática, que es del responsable. Se lee como historia.

Borrador de investigación, 2026-11-07. Es volátil: lo confirmado pasa a las decisiones y al CHANGELOG, y este archivo se descarta. Lo medido dice cómo se midió; lo que viene de la web dice de dónde y qué tan firme es.

## Qué beneficia el flujo y qué costó

- Medido en `gh run list` (200 corridas, desde el 2026-11-04): 92 corridas de solicitudes de revisión y 5 fallos (5,4 %). Cuatro de los cinco fallaron en Ubuntu; el quinto, en las dos plataformas. **Ninguno falló solo en Windows.** Los pasos que fallaron fueron el comprobador de coherencia (1 vez) y las pruebas de Python (4).
- Las corridas `push` a `main` (después de integrar) no fallaron nunca: repiten lo que ya pasó en la solicitud.
- Lo que el flujo da de verdad es una segunda máquina limpia y un freno al «se me olvidó correr el comprobador». Lo que no ha dado hasta ahora es un hallazgo que solo Windows pueda ver. Esto no prueba que Windows sobre: las pruebas de PowerShell y de mudanza usan comportamiento de Windows, y 92 corridas son pocas.

## Dónde se va el tiempo (medido)

Corrida de una solicitud, 2026-11-07, duración por paso (segundos):

| Paso | Ubuntu | Windows |
|---|---|---|
| Preparar, checkout, Python | 3 | 8 |
| Comprobador de coherencia | 1 | 2 |
| Analizador de PowerShell (instala PSScriptAnalyzer cada vez) | 42 | 40 |
| Analizador de Python (ruff) | 4 | 6 |
| Pruebas de Python | 28 | **185** |

- El camino crítico es Windows: unos 4 minutos de reloj, de los cuales 185 s son pruebas. Ubuntu termina en cerca de 1,5 minutos.
- En Windows, **una sola suite**, `Codigo/Mover_proyecto/pruebas` (153 pruebas), toma 109 s. Las otras diez suman unos 75 s.
- En mi equipo (8 hilos, Python 3.14, Defender activo) esa suite dura 112 s: lo de la nube se reproduce en local.
- No hay una prueba culpable: las más lentas duran de 1,6 a 3,4 s y el promedio es 0,7 s. Perfilada una de ellas: **45 llamadas a `git` por prueba, y el 88 % del tiempo (1,7 s de 1,9 s) está en lanzar y esperar procesos.** Un `git --version` cuesta 24 a 42 ms aquí; `git status` en el repositorio del kit, 53 ms. El problema es la cantidad de procesos, no la lentitud de cada uno.
- El flujo de la sesión w tuvo además cinco corridas `push` y cinco de solicitud: mitad de las esperas fueron por repetir en `main` lo ya probado.

## Fuentes y qué tan firmes son

- Filtros de rutas y comprobaciones requeridas: un `paths:` en el workflow omite el workflow entero y no reporta estado, de modo que una comprobación requerida queda «pendiente». Las soluciones documentadas son un trabajo de decisión que siempre corre con `if:` en los trabajos pesados, o un workflow gemelo con `paths-ignore`; el segundo reporta un verde que no se ganó. Fuentes: [Mergify, path filters are not a CI gate](https://mergify.com/blog/path-filters-are-not-a-ci-gate), [GitHub Docs, troubleshooting required status checks](https://docs.github.com/en/enterprise-server@3.0/github/administering-a-repository/defining-the-mergeability-of-pull-requests/troubleshooting-required-status-checks). Firmeza: media (la búsqueda trajo la versión 3.0 de Enterprise Server de la página de GitHub).
- Defender en los ejecutores de Windows: resultados mezclados; un proyecto midió que desactivarlo no ayuda y otro lo proyecta en 30 a 50 % en pasos de disco, sin medirlo. Dev Drive se recomienda en la documentación de nextest (Rust), no para Python. Fuentes: [actions/runner-images#7320](https://github.com/actions/runner-images/issues/7320), [vite-task#207](https://github.com/voidzero-dev/vite-task/pull/207), [nextest en Windows](https://nexte.st/docs/installation/windows/). Firmeza: baja; hay que medir antes de adoptarlo. Además, no se pueden cambiar exclusiones de Defender del equipo del responsable sin administrador (no se pudo ni leerlas).
- pytest-xdist: la búsqueda no entregó cifras para pruebas que lanzan muchos procesos en Windows. Firmeza: sin dato; no se adopta pytest solo por esto.
- No se pudo leer la protección de la rama: la API responde 403 («Upgrade to GitHub Pro or make this repository public»). Consecuencia: **hoy ninguna comprobación es requerida**; la regla «no se integra en rojo» es de procedimiento, no del repositorio. Eso desactiva el riesgo del «pendiente para siempre» al filtrar por rutas, pero también quiere decir que `gh pr merge --auto` no puede esperar a las pruebas (la integración automática depende de reglas de protección). El repositorio además no permite la integración automática.

## Fórmulas, ordenadas por lo que ahorran y lo que cuestan

1. **Partir el trabajo de Windows en trabajos paralelos** (un trabajo por grupo de pruebas, otro para los analizadores). El reloj pasa de unos 4 minutos a unos 2 (la suite de mudanza, 109 s, más 15 s de preparación). No cambia lo que se comprueba ni DK-040. Costo: más minutos de ejecutor, sin impacto aquí si el repositorio no paga minutos por encima de la cuota gratuita (a confirmar). Dentro de DK-015.
2. **Bajar las 45 llamadas a `git` por prueba de Mover_proyecto**: montar el repositorio de ejemplo una vez por clase (`setUpClass`) y copiarlo por prueba, o agrupar las órdenes de `git` de preparación en una sola. Objetivo: de 112 s a unos 30 s en las dos máquinas, sin perder cobertura. Es un cambio de pruebas, con el riesgo de acoplar casos; se verifica con las mismas 153. Dentro de DK-015.
3. **Instalar PSScriptAnalyzer una vez y guardarlo en caché** (`actions/cache`) o correrlo solo en un sistema: ahorra 40 s en el trabajo que lo corre. Dentro de DK-015.
4. **No repetir en `push` a `main` lo que ya pasó en la solicitud**: no ahorra espera de reloj de quien espera la solicitud, pero ahorra ejecuciones y la espera de quien mira la corrida de `main` antes de etiquetar. Cambia DK-040 (que lo manda en las integraciones). Decide el responsable.
5. **Cambios solo de documentación sin las pruebas de Windows** (filtrar por rutas dentro del workflow, con un trabajo de decisión que siempre corre). Ahorra la espera completa en las solicitudes de documentación, que fueron tres de las cinco de la sesión w. Cambia DK-040 y lo decide el responsable. El dato de arriba (nunca falló solo Windows) sostiene probar con ello, no lo demuestra.
6. **Una sola solicitud por tanda con el cierre dentro**: ya aplicada como regla de trabajo; ahorra una espera por tanda. No requiere decisión.
7. **Esperar sin mirar**: lanzar `gh pr checks --watch` en segundo plano y seguir trabajando; solo ayuda si hay algo que hacer mientras tanto. No acorta el reloj.

Descartadas por ahora: pytest-xdist (sin dato y obliga a migrar), excluir carpetas de Defender (necesita administrador en el equipo y no está probado en el ejecutor), integración automática (el repositorio no la permite y sin reglas de protección no espera a las pruebas).

## Qué falta medir antes de decidir las fórmulas 4 y 5

- Cuánto ahorra la fórmula 2 en las dos plataformas (se mide aplicándola).
- Si la cuota gratuita de minutos del repositorio privado alcanza con la partición de la fórmula 1.
- Si hay pruebas que solo deben correr en Windows, para dejar el resto en Ubuntu.
