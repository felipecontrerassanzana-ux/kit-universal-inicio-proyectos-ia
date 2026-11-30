# Validación del snapshot interno

2026-10-05 · Windows PowerShell 5.1 · copia de distribución vigente en carpeta aislada sin proyectos de origen vecinos.

Sintaxis/BOM: 14 scripts, cero fallos. Regresión: cinco suites correctas de cinco (clasificación, migración, secretos, recuperación y flujo simulado). Enlaces locales contenidos en el kit, sin proyectos externos. No se instalaron aplicaciones ni se probó integración completa o GUI completa.

La primera ejecución falló al resolver logs en valores predeterminados de parámetros. Se trasladó su resolución al cuerpo del script. Revalidación final: código cero para sintaxis y regresión. El verificador es nuevo y no descarga linter. Se ajustaron logs locales y agregador a cinco suites; se excluyó asesor/catalogo.

PROCEDENCIA.json conserva hashes de origen; HUELLAS.json identifica los 14 scripts finales. La copia no es idéntica binariamente ni se sincroniza. No se validan cortes eléctricos, todos los fallos de disco, restauración real ni integración completa. Este documento conserva el resultado histórico declarado y las huellas incluidas; no constituye una nueva ejecución ni sustituye registros detallados de pruebas. Revalidar al cambiar código o entorno.

## Revisión documental posterior

2026-10-05: separados metadatos de atribución y eliminadas referencias a pendientes de proyectos particulares. Código sin cambios; no se ejecutó nuevamente la regresión. Los resultados anteriores conservan su fecha y límites.

## Revalidación de huellas — 2026-11-28

Comparados los 14 scripts con las huellas anteriores: nueve coinciden y cinco difieren. La revisión del historial confirma los siguientes cambios posteriores al registro de huellas; no se modifica ningún script del núcleo en esta revalidación:

| Archivo | Cambio que explica la diferencia |
|---|---|
| `exportar-diagnostico.ps1` | Neutralización de la etiqueta de salida a `diagnostico-instalacion` (2026-10-27, MK-095). El esquema y los conteos se conservan |
| `pruebas/probar-flujo-integral-simulado.ps1` | Nombre de carpeta temporal neutralizado (MK-095); sustitución de la variable de salida sin uso por `$null` (2026-11-05, MK-190) |
| `pruebas/probar-migracion-estado.ps1` | Nombre de carpeta temporal neutralizado (MK-095) |
| `pruebas/probar-proteccion-secretos.ps1` | Nombres temporales y control de limpieza neutralizados (MK-095) |
| `pruebas/probar-recuperacion-interfaz.ps1` | Prefijo temporal y control de limpieza neutralizados (MK-095) |

Los cambios del motor de MK-083, MK-085 y MK-086 ya tenían su huella actualizada y no explican estas cinco diferencias. `PROCEDENCIA.json` conserva los hashes de origen y añade las adaptaciones posteriores; `HUELLAS.json` contiene las huellas comprobadas del estado actual.

Validación local en Windows, con Windows PowerShell 5.1 y PowerShell 7: sintaxis y BOM de 14 scripts sin fallos; PSScriptAnalyzer sin hallazgos con la configuración del kit. Pasan las cinco suites: clasificación 20/20, migración 8/8, secretos 9/9, recuperación 5/5 y flujo simulado 8/8, en cada intérprete. El agregador usa hijos de Windows PowerShell 5.1; para comprobar PowerShell 7 se ejecutó cada suite directamente con `pwsh`. Algunos pasos internos de las pruebas siguen lanzando `powershell.exe`; esta ejecución no demuestra independencia de Windows PowerShell 5.1.

Se actualizan las cinco huellas después de esos resultados. Esta evidencia cubre los scripts y escenarios aislados; no acredita interfaz completa, instalación de aplicaciones, restauración real ni funcionamiento en otro equipo. Los registros anteriores conservan su fecha y límites.
