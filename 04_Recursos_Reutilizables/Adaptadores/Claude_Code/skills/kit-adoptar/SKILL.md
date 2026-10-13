---
name: kit-adoptar
description: Adopta el Kit Universal en un proyecto que ya existe y no lo sigue, sin reorganizarlo.
disable-model-invocation: true
argument-hint: "[contexto adicional que no esté en archivos]"
---
<!-- kit-universal:adaptador-claude-code -->

Encargo: adoptar el kit en el proyecto existente de la carpeta de trabajo actual. No es una recepción nueva.
Kit de referencia, solo lectura: `{{RUTA_DEL_KIT}}`
Contexto aportado por el usuario (vacío si no lo indicó): $ARGUMENTS

1. Comprueba que el proyecto no tenga ya `INICIO_PROYECTO.md`, `AGENTS.md` o una memoria persistente. Si los tiene, detente y propone `/kit-retomar` o `/kit-recibir`.
2. Revisa en solo lectura lo que existe: README, documentos, código e historial de Git. No leas ni inventaríes entornos virtuales, perfiles de navegador, dependencias instaladas ni datos de ejecución.
3. Lee los componentes 04 y 05 de `{{RUTA_DEL_KIT}}/01_Inicio_Universal/`.
4. Presenta en el chat el contenido propuesto de tres archivos, sin escribirlos todavía: `INICIO_PROYECTO.md`, `AGENTS.md` (plantilla breve `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Plantillas/11_AGENTS_BREVE.md`) y la memoria persistente. En la memoria, marca qué proviene de archivos y qué solo de lo que el usuario contó; lo que no se sepa queda como pendiente, no se inventa.
5. No muevas, renombres ni borres nada. Escribe los tres archivos solo después de que el usuario los acepte.
