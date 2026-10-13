---
name: kit-adoptar
description: Adopta el Kit Universal, o actualiza su versión, en un proyecto que ya existe, sin reorganizarlo.
disable-model-invocation: true
argument-hint: "[contexto adicional que no esté en archivos]"
---
<!-- kit-universal:adaptador-claude-code -->

Encargo: adoptar el kit en el proyecto existente de la carpeta de trabajo actual. No es una recepción nueva, y adoptar no pausa ni retoma el proyecto.
Kit de referencia, solo lectura: `{{RUTA_DEL_KIT}}`
Contexto aportado por el usuario (vacío si no lo indicó): $ARGUMENTS

1. Determina la situación y dila: (a) el proyecto no tiene entrada, reglas ni memoria persistente; (b) las tiene, pero propias y sin referencia al kit; (c) declara una versión del kit anterior a la de `{{RUTA_DEL_KIT}}/README.md`.
2. Revisa en solo lectura lo que existe: entrada, reglas, memoria, decisiones, README e historial de Git. No leas ni inventaríes entornos virtuales, perfiles de navegador, dependencias instaladas ni datos de ejecución. No ejecutes scripts ni pruebas del proyecto sin preguntar antes.
3. Lee los componentes 04 y 05 de `{{RUTA_DEL_KIT}}/01_Inicio_Universal/`. En el caso (c), lee además en `{{RUTA_DEL_KIT}}/CHANGELOG.md` las entradas entre la versión declarada y la vigente.
4. Presenta la propuesta en el chat, sin escribir todavía:
   - Caso (a): el contenido de `INICIO_PROYECTO.md`, `AGENTS.md` (plantilla breve `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md`) y la memoria persistente. Marca qué proviene de archivos y qué solo de lo que el usuario contó; lo que no se sepa queda como pendiente, no se inventa.
   - Casos (b) y (c): una tabla con lo que el proyecto ya cumple, lo que falta y el cambio concreto que propones en cada archivo. Conserva las reglas, decisiones y nombres propios del proyecto; las reglas del kit se suman, no reemplazan las suyas. Si una regla propia contradice una del kit, muéstralo y deja que el usuario decida.
5. No muevas, renombres ni borres nada. Escribe solo después de que el usuario acepte, y registra en la memoria persistente la versión del kit adoptada, la fecha y qué se dejó sin adoptar.
