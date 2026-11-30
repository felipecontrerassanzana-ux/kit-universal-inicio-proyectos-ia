# Referencias técnicas y guía de adaptación

## Propósito

El README explica el método; esta guía permite bajar a contratos, funciones y pruebas. No contiene todo el historial ni autoriza ejecutar código. La biblioteca PowerShell está incluida en el kit como snapshot propio para Windows. No requiere otros proyectos ni una traducción a Python.

## Biblioteca interna seleccionable

Incluidos dentro del kit: [núcleo recuperable](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md) y [matriz de transferencia](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/PROCEDENCIA.json).

Los enlaces son internos y se conservan al mover o compartir la carpeta completa del kit. El núcleo es opcional según el proyecto, pero está incluido: no hay que recuperar otro repositorio.

## Código y pruebas para estudiar

| Concepto | Implementación incluida | Prueba asociada | Límite |
|---|---|---|---|
| Diagnóstico | [Contrato](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/verificadores/_comun.ps1) y [clasificación](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/modulos/clasificacion-diagnostico.ps1) | [Clasificación](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas/probar-clasificacion-diagnostico.ps1) | Requiere verificadores de componentes propios |
| Estado | [Persistencia](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/modulos/estado-instalacion.ps1) | [Migración](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas/probar-migracion-estado.ps1) | Archivos ficticios no prueban todos los fallos de disco |
| Reanudación | [Motor](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/motor-instalacion.ps1) | [Flujo simulado](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas/probar-flujo-integral-simulado.ps1) | No acredita instaladores ni servicios reales |
| Evidencia segura | [Saneamiento](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/modulos/proteccion-secretos.ps1) y [exportador](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/exportar-diagnostico.ps1) | [Canarios ficticios](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas/probar-proteccion-secretos.ps1) | No protege todos los canales externos |
| Interfaz | [Recuperación WPF](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/modulos/recuperacion-interfaz.ps1) | [Política](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas/probar-recuperacion-interfaz.ps1) | Requiere integración y revisión visual |

## Ejemplos comentados en su fuente original

### Verificador por niveles

Estudiar Nueva-Comprobacion y el resultado del contrato común. Relacionar con las pruebas de ausencia, instalación parcial, configuración incorrecta, servicio detenido e intervención manual. Mantener componente, código, causa, acción y evidencia hasta interfaz y log; la presencia no implica salud. La reparación automática requiere política propia.

### Estado y migración

Estudiar Guardar-EstadoInstalacionAtomico: serializar a temporal → validar JSON → reemplazar/mover → limpiar. En Cargar-EstadoInstalacionRecuperable, seguir archivo ausente, respaldo de migración y rechazo de esquema futuro.

Leer «Esquema 2 conserva avance y crea respaldo» y «Esquema futuro permanece intacto». El manejo de excepciones abarca lectura, conversión y persistencia: no concluir corrupción sin revisar la causa. Escritura atómica no garantiza durabilidad ante todo corte eléctrico. El estado guardado no reemplaza reverificar recursos.

### Reanudación

Leer dependencias bloqueantes, evento paso_bloqueado y confirmación del verificador en el motor. Relacionar con «Fallo bloquea dependiente y deja avanzar rama independiente» y «Reanudación ejecuta solo los pasos pendientes».

La referencia inspeccionada comprueba existencia del script en la rama real, no en la simulada. Una simulación correcta no demuestra que el plan ejecutable esté bien conectado. Registrar el límite, no ocultarlo.

### Protección y operación inversa

El núcleo no incluye inventario de recursos, reparaciones especializadas, protección de datos ni motor inverso. No son API genérica lista para cualquier sistema. Antes de adaptar, definir política y adaptadores; restaurar desde evidencia suficiente y comprobar ausencia/residuos. Exportación verificada no equivale a restauración real demostrada.

## Adaptar sin copiar ciegamente

1. Registrar necesidad, autorización, entorno y versión/commit de referencia.
2. Definir contratos y catálogo propios; seleccionar piezas mínimas.
3. Revisar imports, intérprete, rutas, permisos y efectos de cada prueba.
4. Trabajar en copia aislada con recursos ficticios y logs fechados.
5. Ejecutar regresión base y casos propios dentro del alcance autorizado.
6. Integrar y probar fallos, reapertura y recuperación en el entorno objetivo.
7. Registrar evidencia, limitaciones y pendientes en las fichas existentes.

El [agregador](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/pruebas/ejecutar-regresion-nucleo.ps1) contiene cinco suites: clasificación, migración, secretos, recuperación de interfaz y flujo simulado. No cubre todo el módulo. El resultado de la comprobación aislada se registra en el changelog y en la procedencia interna. Algunas pruebas conservan parámetros/nombres heredados como fixtures; revisarlos antes de adoptar.

## Correspondencia entre adaptación y evidencia

Para cada pieza seleccionada, enlazar contrato/versión de referencia → adaptación propia → entorno objetivo → comprobación previa y prueba necesaria. La matriz existente de código/pruebas identifica puntos para estudiar, no resultados del proyecto que la reutiliza. Revalidar efectos de cambios según [compatibilidad y recuperación](README.md); no exigir otra copia editable de los registros.

Antes de afirmar una capacidad, contrastar qué cubre realmente su prueba: análisis estático, fixture, flujo simulado o recursos del entorno objetivo. Por ejemplo, un ensayo ficticio de estado puede apoyar persistencia en sus condiciones, sin demostrar recuperación de un servicio externo. Los límites de [la biblioteca interna](../../04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md) se conservan al adaptar: inventario de propiedad, reparadores concretos y operación inversa requieren definición e implementación propias cuando se autoricen.

Si cambia código, revisar y ejecutar pruebas proporcionales en entorno permitido antes de actualizar evidencia/huellas. Si solo cambia esta guía, no declarar nueva validación del código ni repetir scripts por rutina. Mantener el resultado heredado con fecha/corte y la prueba nueva pendiente donde corresponda.

## Python u otro lenguaje

El aprendizaje transferible es el contrato y sus escenarios, no la extensión del archivo. Un port es implementación nueva: adaptar persistencia, procesos, permisos y verificadores; probar éxito, fallo, interrupción, esquema futuro y seguridad. No declarar equivalencia sin pruebas. No se creó un port Python.

## Mantener profundidad y vigencia

Enlazar el snapshot interno evita fragmentos dispersos. Mantener su versión y procedencia; no se sincroniza automáticamente con el origen. Verificar vigencia de evidencia antes de reutilizar. Pruebas heredadas no son resultados de la sesión actual.

Cada proyecto conserva su mapa problema → causa → decisión → implementación → prueba → límite y su historial íntegro. Al kit se transfieren criterios generalizables autorizados, no datos del caso ni afirmaciones de operación completa con pruebas pendientes.
