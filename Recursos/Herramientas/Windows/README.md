# Núcleo recuperable Windows — referencia interna

Snapshot propio del kit 2.4: código PowerShell, cinco suites y documentación incluidos. No requiere carpetas ni repositorios de origen. No es un instalador completo ni un port Python.

## Contenido y requisitos

Motor con dependencias/eventos y detención; estado migrable; contrato diagnóstico; saneamiento; exportación JSON/HTML; política de recuperación WPF. Pruebas: clasificación, migración, protección, recuperación y flujo simulado.

La regresión requiere Windows y Windows PowerShell 5.1 (los hijos usan powershell.exe). No requiere Python, descargas, aplicaciones de IA, GPU, administrador ni red. PowerShell 7 solo no acredita compatibilidad. Independencia de proyectos no significa independencia del sistema operativo.

## Verificar

Resultado: [validación aislada](VALIDACION.md) y [huellas finales](HUELLAS.json). 14 scripts válidos y cinco suites correctas; no prueba el stack completo.

Desde esta carpeta, ejecutar _verificar-sintaxis.ps1 y pruebas/ejecutar-regresion-nucleo.ps1 con Windows PowerShell. Ambos generan logs locales. Revisar scripts y autorización antes de ejecutar. Las suites usan estados, planes, hijos y archivos ficticios en temporales propios; no instalan servicios. No prueban una GUI completa. El mantenimiento selecciona pruebas locales según el comportamiento afectado y sus dependencias con el instalador. Los cambios de PowerShell se comprueban en Windows PowerShell 5.1 y PowerShell 7 cuando corresponda; GitHub Actions permanece desactivado.

El motor con planes reales sí puede ejecutar scripts: no ejecutarlo sin revisar el alcance y la autorización.

## Procedencia

[Inventario técnico de procedencia](PROCEDENCIA.json) conserva archivos y adaptaciones. Las [atribuciones históricas](Metadatos_Procedencia/ATRIBUCIONES.md) están separadas de las instrucciones generales y no pertenecen al recorrido de inicio. Conservar los metadatos necesarios al redistribuir el recurso; no trasladarlos como contenido del proyecto nuevo. La copia interna no exige acceso al origen ni se sincroniza automáticamente. La procedencia no concede una licencia nueva; comprobar licencias antes de redistribuir fuera del alcance autorizado.

## Omisiones y límites

Adaptaciones locales registradas: verificador sin descargas, agregador de cinco suites, logs contenidos y resolución de rutas predeterminadas después del enlace de parámetros. Las huellas finales no son los hashes de origen.

No incluye asesor de modelos, hardware, visor, GUI completa, inventario de propiedad, motor inverso, protección de datos ni reparadores concretos. Se seleccionó el mínimo necesario del módulo, no el stack.

El registrador de propiedad es opcional y puede estar ausente; eso no demuestra propiedad de recursos. Desde MK-085 la simulación sí exige que el script de cada paso exista, como la rama real. El catch del estado exige revisar la causa, no concluir corrupción automáticamente.

La evidencia disponible cubre el núcleo aislado. No acredita restauración/desinstalación real, integración completa ni operación en el entorno de un proyecto nuevo; esas verificaciones deben definirse y ejecutarse en su propio alcance.

## Adaptación

Declarar componentes, dependencias, verificadores y políticas propios; fijar versión de esta referencia. Leer pruebas antes de modificar. Un port Python sería implementación nueva con pruebas propias.
