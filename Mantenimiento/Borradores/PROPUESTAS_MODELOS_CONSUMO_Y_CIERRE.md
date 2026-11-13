# Propuestas para la siguiente tanda: modelos, consumo y cierre

Estado: descartado como documento operativo el 2026-11-13 (DK-061, MK-273). El contenido vigente se consolidó en RK-187 y RK-186 del [roadmap](../ROADMAP_KIT.md); decisiones en DK-060/061 y hechos en C-72. Se conserva este texto como antecedente, sin nuevas actualizaciones. No se lee como pendiente vigente.

Estado original: abierto. Origen: RK-187 (modelos y consumo), RK-186 (cumplimiento operativo), MK-272. Destino de lo confirmado: adaptador Codex, skills del ciclo, herramientas y registros responsables. No modifica el núcleo por inferencia.
Fecha: 2026-11-13. Autor: Codex, gpt-6.1-sol; decisiones del responsable humano en DK-060.

## Aprobado y aplicado

GPT-6.1 Sol con esfuerzo Medium como predeterminado de Codex. Se cambió model_reasoning_effort de low a medium en la configuración del usuario y se verificó leyendo TOML. Modelo conservado: gpt-6.1-sol. Es configuración predeterminada, no prueba de cambio del esfuerzo efectivo del hilo abierto. No constituye regla universal del kit ni equivalencia con Opus.

## Propuestas conservadas, pendientes de aprobación e implementación

1. Evaluar Sol Medium como base habitual, con criterios por tarea para subir esfuerzo. La recomendación anterior de Low habitual no se validó y queda retirada. Sol High para una reparación acotada fue una alternativa conversada, no una configuración aprobada. Medir calidad, cumplimiento y consumo con tareas comparables antes de fijar equivalencias.
2. Evaluar Astra Light/Low como excepción acotada, sin Ultra por defecto ni agentes por rutina. No está aprobada su configuración ni se promete ahorro o equivalencia con Opus.
3. Preparar un medidor propio de Codex: identidad de sesión y proyecto; tokens de entrada/salida y caché; contexto de la última solicitud; agentes y revisores separados; deduplicación por respuesta y forks. No sumar caché o razonamiento dos veces, ni confundir acumulados con ventana de contexto, dinero o cuota.
4. Preparar avisos de consumo con fuente, fecha, ventanas de cinco horas y semanal, reinicios, concurrencia y datos ausentes. 80/90 % sigue siendo una propuesta sin aprobar. Distinguir cuota de cuenta y consumo del hilo. Observar avisos dentro del turno en el cliente real: un aviso entre mensajes no protege por sí solo el turno completo y PostModelRequest no puede bloquear solicitudes.
5. Reparar la verificación semántica del cierre bajo RK-186: enumerar propuestas, aprobaciones, resultados y pendientes de la sesión y contrastar cada uno con su destino persistente. Probar sesiones nuevas con muchos pendientes y trabajo aislado. El verde de la herramienta no acredita que el agente guardó todo. No añadir reglas al núcleo sin revisión de alcance.

## Fallo observado y límites

En esta sesión el agente dejó las cuatro propuestas en el chat y declaró completo el cierre después de verificar solo memoria fechada, bitácora y Git. El responsable humano detectó la omisión. El agente además pidió autorización para corregir una omisión dentro del trabajo ya autorizado. La sesión usaba Sol Low; no hay comparación controlada que demuestre que Low causó el fallo ni que Medium o High lo eviten. Se conserva como evidencia adicional de RK-186; no como diagnóstico causal.

## Orden y aceptación

Primero RK-187, después RK-186, manteniendo DK-059. Acordar el alcance de medidor y avisos; no implementarlos por esta anotación. Mantener pendiente la aceptación interactiva, integración, instalación y publicación de continuidad. Transcripción conservada aparte.

Se acepta una reparación cuando requisitos, acciones, evidencia, registros persistentes y respuesta final coincidan en sesiones nuevas. El cambio de modelo solo no acredita esa aceptación.

Fuentes oficiales consultadas el 2026-11-13: [configuración](https://learn.chatgpt.com/docs/config-file/config-basic), [modelos](https://learn.chatgpt.com/docs/models), [uso](https://learn.chatgpt.com/docs/pricing), [ganchos](https://learn.chatgpt.com/docs/hooks). Los formatos de transcripción pueden cambiar; su lector debe fallar de forma explícita ante incompatibilidad.
