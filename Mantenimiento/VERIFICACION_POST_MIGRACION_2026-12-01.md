# Verificación posterior a la migración 4.0.0

Fecha: 2026-12-01. Unidad: MK-333. Encargo de Felipe: verificar los cambios profundos y buscar errores, inconsistencias y elementos que no correspondan en el propio kit.

## Resultado y alcance

No se detectaron archivos perdidos ni diferencias de código/configuración respecto del plan aplicado. El comprobador actual, con análisis estático, terminó con **0 problemas en 152 documentos** antes de las correcciones de esta unidad. Se confirmaron cuatro desfases documentales y se conciliaron dos documentos. Este resultado no es una garantía de ausencia de cualquier error ni una auditoría línea por línea de todo el código histórico.

Se revisaron el plan de las etapas, los registros MK-328 a MK-332, la evidencia persistente de la aplicación, el inventario real y los cambios posteriores a la entrega. Se inspeccionaron motor de migración y recuperación, reparación del entorno, instalación de comandos, puente externo, selección de pasos y detección de rutas antiguas/nuevas. El contraste editorial incluyó portada, secciones afectadas del manual y arquitectura, guía de comandos y ahorro de contexto. No se realizó una nueva revisión visual de los SVG: sus bytes no cambiaron y se conserva la revisión anterior.

## Evidencia nueva sobre el árbol actual

Base independiente: `plan.json`, `manifiesto.json` y `validacion-activa.md` del respaldo persistente de la migración, situado en `~/.kit-universal/respaldos/estructura-2026-11-30-bbb8672faf154dc4a7a2952b0b47ca5c/`. No se modificó ese respaldo.

| Control | Método | Resultado |
|---|---|---|
| Integridad del inventario anterior | Resolver el destino de cada una de las 336 entradas del plan y comprobar su existencia | 336 destinos presentes; ninguno ausente |
| Código y configuración aplicados | SHA-256 de cada destino frente a `nuevo_sha256`, o a la huella original si no cambiaba; extensiones py, ps1, psd1, json, yml, yaml, cmd, xaml y toml | 168 archivos idénticos; cero diferencias |
| Respaldo de ignorados | SHA-256 de cada copia en `ignorados/` frente al manifiesto | 723 copias verificadas; cero faltas o diferencias |
| Registros restaurados | SHA-256 de los destinos no clasificados como caché frente al manifiesto | 612 archivos idénticos |
| Núcleo recuperable | SHA-256 del código frente a `Recursos/Herramientas/Windows/HUELLAS.json` | 14 scripts coinciden; no se actualizaron huellas |
| Comandos instalados | Generar en memoria con `contenido_para` y comparar el texto completo; comprobar también `agents/openai.yaml` | 12 de Claude Code, 12 de Codex y 12 de OpenCode idénticos; metadatos Codex correctos |
| Cambios posteriores a la entrega | Comparación Git entre la etiqueta 4.0.0 y el corte inspeccionado | Solo registros; sin cambio ejecutable que invalide las pruebas previas |
| Coherencia y análisis actuales | `python -I Mantenimiento/Herramientas/comprobar_kit.py` | Código 0; 0 problemas en 152 documentos |
| Cobertura real de esta retoma | `sesion.py cobertura retomar --aplicacion codex`, con el hilo identificado | COMPLETA; no acredita comprensión ni todos los clientes |

Los 168 archivos incluyen pruebas y configuración; los 14 scripts son un subconjunto, no una cifra que deba sumarse. La comparación de los comandos importa el generador sin instalar ni inspeccionar credenciales; no ejecuta los cuerpos de los skills. Las verificaciones de respaldos leen bytes para calcular huellas, sin incorporar textos de registros al informe.

La búsqueda de nombres de las carpetas anteriores en lo distribuible se contrastó con sus usos: historia, mapa de compatibilidad, candidatos de detección y fixtures. Las rutas antiguas conservadas en esos lugares permiten atender copias previas; no se eliminan para conseguir una búsqueda vacía. No se halló en ese barrido una referencia operativa antigua sin justificación.

## Pruebas anteriores que siguen siendo válidas

La selección por cambios locales no propuso pruebas, porque el árbol estaba sin diferencias frente al remoto. Esa salida no acredita la migración; se contrastó con la evidencia que sí la cubre:

- **MK-327:** motor y recuperación con fallos e interrupciones; instalación y reparación aisladas; mantenimiento, pasos y ventana en PowerShell 5.1 y 7; puente y controles de reapertura.
- **MK-328:** migración en dos copias completas; corrida transversal de 41 grupos, con 39 aprobados inicialmente y complementos correctos de los fallidos. El registro conserva 69 pruebas del selector y dos casos de sesión en el complemento, sin volver a ejecutar los otros 39 grupos. Incluye pruebas en ambos PowerShell y análisis global de la copia.
- **MK-330:** comparación del código aplicado con el plan ensayado, preservación de históricos y scripts, análisis global y selección complementaria 5/5. Se abrió y leyó ahora el resumen persistente: guardia del mapa, Guías en ambos PowerShell y dos casos de protección de la raíz; 23,9 segundos.

No se volvió a ejecutar una suite completa: el contraste de huellas no encontró código o configuración nuevos y los cambios de esta unidad son documentales. La incertidumbre editorial se atendió mediante lectura y conciliación, no repitiendo pruebas que no detectan esas frases. No se ejecutaron pruebas remotas.

## Desfases documentales corregidos

| Hallazgo | Efecto | Conciliación |
|---|---|---|
| La fila Codex de `AHORRO_DE_CONTEXTO.md` decía no disponer de datos de medición y recomendaba `/new` sin distinguir cliente | Podía ocultar el lector existente y repetir la recomendación incorrecta observada en VS Code | Remite al lector por hilo y a la lista por cliente; conserva límites de identidad y cuota compartida |
| La guía de comandos llamaba «Preparación sin publicar» a `--migrar-entorno` y afirmaba que la estructura actual no requería reparación | Contradecía la entrega 4.0.0 y podía confundir un equipo aún con referencias antiguas | Describe la capacidad desde 4.0.0 y la ausencia de cambios solo cuando las referencias ya coinciden |
| La tabla de retoma decía informar empezando por la comprobación de cobertura | Contradecía el paso 5 del skill, que omite anunciar una cobertura completa | La tabla conserva la información de lecturas incompletas y diferencias que requieren acción |
| El resumen de OpenCode terminaba en los casos de 2.1.3 y decía no haber observado el resto de los comandos | Omitía el contraste posterior de apertura/cierre y la corrección del modo reducido | Incorpora el alcance acotado de OpenCode 2.4.3; mantiene pendiente observar el flujo corregido |

La fila Codex, la descripción de retoma y el resumen de OpenCode arrastraban desfases anteriores; la descripción de la reparación quedó desactualizada al entregar 4.0.0. No se atribuyen todos a la migración. No cambian obligaciones, comportamientos ejecutables ni números de versión. Las fuentes de comandos/skills permanecen intactas; no corresponde reinstalarlas por editar su guía.

Antes de conciliar la fila Codex se consultaron los [comandos oficiales de terminal](https://learn.chatgpt.com/docs/developer-commands?surface=cli) y de [la extensión](https://learn.chatgpt.com/docs/developer-commands?surface=ide), el 2026-12-01. El lector del kit se comprobó localmente; no se deduce su funcionamiento de esas páginas.

## Límites y continuidad

1. **Actualización interactiva desde versiones distribuidas:** sigue pendiente de observar en un equipo/copia apropiados. El puente sintético y la migración en copia no acreditan una actualización completa manejada por una persona. Las copias sin puente, incluida 3.27.2, conservan la contingencia de reapertura documentada.
2. **Ganchos de Codex:** se conserva el diagnóstico de confianza vencida de MK-332. Felipe revisa y aprueba las definiciones actuales en el cliente; después el agente observa apertura nueva y mensaje real. No se cambió la confianza por archivo ni se declara resuelta por verificar rutas.
3. **Lectura editorial externa y otros clientes:** siguen pendientes con sus dueños en el roadmap. Esta revisión no acredita aceptación humana, adopción de proyectos usuarios ni ejecución en otras plataformas.
4. **Preservación:** conservar el respaldo persistente, las cachés respaldadas y los registros restaurados. No borrar material para que una comprobación pase.

README revisado: propósito, cuatro capas, doce comandos y límites siguen correspondiendo al resultado; no requiere otra versión ni cambios de portada por esta conciliación. Validación final con el informe nuevo incluido en el inventario Git: `comprobar_kit.py --sin-analisis`, código 0, **0 problemas en 153 documentos**; `git diff --cached --check`, código 0. No se repitió el análisis de código ya válido, porque solo cambió documentación. El resultado de guardado se consulta en Git, sin fijar estados de ramas en este informe.
