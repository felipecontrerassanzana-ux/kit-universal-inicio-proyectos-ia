# Kit Universal de Inicio de Proyectos con IA

**Una forma de trabajar con asistentes de IA en proyectos cuyo estado, decisiones y pendientes deben sobrevivir entre conversaciones.**

**Versión metodológica: 4.0.0 · 2026-11-30 · Repositorio privado, de uso no comercial.**

Esta copia incluye cambios sin publicar: la regla común de pruebas exclusivamente locales para todos los proyectos (MENOR), correcciones de reactivación y revisión, e identificación automática del modelo en Codex cuando falta el aviso del gancho. La última versión publicada sigue siendo 4.0.0.

[Manual de usuario](MANUAL_USUARIO.md) · [Arquitectura](Documentos/ARQUITECTURA_DEL_KIT.md) · [Cambios](CHANGELOG.md)

## Qué resuelve

Un proyecto largo necesita algo más que el historial de un chat. Hay decisiones que conservar, alternativas descartadas y trabajo que otra sesión debe poder continuar. El kit organiza esa información en archivos del propio proyecto, con un estado vigente breve, registros y un historial en Git.

La IA lee esos archivos al empezar y los actualiza al cerrar. Puedes abrir una conversación nueva o cambiar de aplicación sobre la misma carpeta, conservando las decisiones, los permisos y las pausas del proyecto.

| Situación habitual | Qué aporta el kit |
|---|---|
| Volver a explicar el proyecto al abrir otro chat | Retomar desde el estado y los documentos guardados |
| Confundir una idea conversada con una decisión | Separar propuestas, decisiones y trabajo autorizado |
| Perder el motivo de un cambio | Conservar sus fundamentos y la historia de los archivos |
| Reordenar documentos y romper referencias | Proponer movimientos y comprobar rutas y enlaces |

## Cómo funciona

Cada proyecto tiene su carpeta. Se inicia o adopta el método, trabaja por sesiones y deja la continuidad escrita antes de abrir otra conversación. Cambiar de aplicación sobre la misma carpeta de un proyecto que ya sigue el kit se hace con `kit-retomar`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Recursos/Imagenes/ciclo_de_sesiones_oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="Recursos/Imagenes/ciclo_de_sesiones_claro.svg">
  <img alt="Un proyecto nuevo inicia; uno existente adopta el kit. Una recepción evalúa su situación cuando hace falta. Cada sesión retoma desde los archivos, trabaja dentro del permiso vigente y cierra registrando resultados y pendientes. Después de comprobar el cierre se abre otra conversación. Cambiar de aplicación conserva alcance y pausa." src="Recursos/Imagenes/ciclo_de_sesiones_claro.svg">
</picture>

## Qué necesitas

Una aplicación de IA con acceso a la carpeta del proyecto y Git para conservar su historial. Los comandos y las herramientas usan Python 3.9 o posterior; PDF y transcripción tienen requisitos adicionales explicados en sus guías. El instalador de Windows ayuda a preparar el equipo.

Los comandos tienen perfiles para Claude Code, ChatGPT Codex y OpenCode. Para obtener actualizaciones del kit necesitas acceso a su repositorio privado en GitHub. Los documentos del proyecto quedan en tu equipo; el tratamiento de datos por el asistente depende de la aplicación y de su configuración.

## Cómo empezar

1. **Obtén el kit** y déjalo en una carpeta propia, separada de tus proyectos.
2. **Prepara el equipo.** En Windows abre `Instalador del kit.cmd`, revisa qué propone y elige las aplicaciones en las que instalarás los comandos. La [guía del instalador](<Recursos/Herramientas/Instalador/Guía del instalador.md>) explica las pantallas. Para instalar desde terminal, sigue la [guía de comandos](Recursos/Adaptadores/Comandos/README.md).
3. **Abre la carpeta de un proyecto.** Usa `kit-iniciar` si es nuevo o `kit-adoptar` si ya existe. La IA propone lo necesario y escribe dentro del alcance que apruebes. Sin comandos, pide que lea y aplique [Inicio/INICIADOR.md](Inicio/INICIADOR.md).
4. **Trabaja por sesiones.** Empieza con `kit-retomar` y pide `kit-cierre` al terminar. Comprueba el resultado del cierre y abre otra conversación con la acción de tu cliente.

El [manual](MANUAL_USUARIO.md#antes-de-empezar) desarrolla el recorrido, el trabajo sin comandos y los términos que necesitas conocer.

## Comandos

| Comando | Para qué sirve |
|---|---|
| `kit-iniciar` | Iniciar un proyecto nuevo |
| `kit-adoptar` | Incorporar el kit o proponer la adopción de una versión nueva |
| `kit-recibir` | Diagnosticar una recepción y evaluar su conducción |
| `kit-revisar` | Revisar lo vigente y proponer correcciones, distinguiendo la historia |
| `kit-retomar` | Abrir la sesión desde los archivos vigentes |
| `kit-cierre` | Dejar resultados y continuidad registrados |
| `kit-pausar` | Registrar una pausa y sus condiciones |
| `kit-reactivar` | Registrar la reactivación y conciliar el estado con el alcance decidido |
| `kit-redactar` | Escribir o revisar un documento para personas |
| `kit-informe` | Preparar un informe para un destinatario |
| `kit-reorganizar` | Reordenar documentación con corrección de referencias |
| `kit-transcribir` | Pasar audio o video a texto en el equipo |

La tabla muestra nombres neutros. Se escriben con `/` en Claude Code, `$` en Codex terminal o VS Code y `@` en OpenCode; Codex también permite elegirlos con `/skills`. La [guía](Recursos/Adaptadores/Comandos/README.md) precisa la sintaxis por aplicación y cliente.

## Qué incluye

| Carpeta | Contenido |
|---|---|
| [Inicio](Inicio/README.md) | Núcleo común: definición, reglas, memoria, recepción y continuidad |
| [Metodos](Metodos/README.md) | Investigación, fuentes, comparación, organización y redacción |
| [Modulos](Modulos/README.md) | Guías que se eligen según el tipo de proyecto |
| [Recursos](Recursos/README.md) | Plantillas, adaptadores, herramientas y guías de instalación |

Muchas veces bastan el núcleo y algunos métodos. Los módulos se suman cuando hacen falta, manteniendo una sola memoria y las decisiones del proyecto. El [catálogo de recursos](Recursos/README.md) explica las herramientas opcionales y sus requisitos.

## Estado y límites

- **Experiencia de uso.** Hay usos reales y ensayos sobre copias; cada uno acredita su propio alcance. La [arquitectura](Documentos/ARQUITECTURA_DEL_KIT.md#8-alcance-y-límites) conserva el detalle por cliente y las observaciones pendientes.
- **Lectura comprobada.** Claude Code y Codex con registro compatible pueden contrastar aperturas de archivos con la sesión identificada. En Codex se observó en VS Code; otros clientes conservan observación pendiente. OpenCode declara manualmente lo leído. Este control no demuestra comprensión.
- **Pruebas locales.** Las pruebas y los análisis técnicos de todos los proyectos se ejecutan en el equipo. Antes de subir o integrar se comprueba que no se activen pruebas en GitHub; los flujos existentes se desactivan en la sesión de cada proyecto.
- **Resultados y autoridad.** El kit ayuda a conservar decisiones y comprobar datos mecánicos; la persona decide el rumbo y revisa lo producido. Cada aplicación mantiene sus propios permisos.
- **Plataformas.** El instalador y el núcleo recuperable son para Windows. Las herramientas Python tienen sus requisitos y límites en sus guías; una prueba de un cliente no acredita todos los demás.

Actualizar el kit y adoptar una versión en un proyecto son pasos distintos. La adopción conserva la organización existente y propone lo necesario; renombrar las carpetas del kit no ordena renombrar las del proyecto.

## Para profundizar

[Manual](MANUAL_USUARIO.md) · [Arquitectura](Documentos/ARQUITECTURA_DEL_KIT.md) · [CHANGELOG](CHANGELOG.md) · [Versiones anteriores](Documentos/CHANGELOG_ANTERIOR.md)

Puedes usar, copiar, adaptar y compartir el kit con atribución para fines no comerciales, según [LICENSE](LICENSE) y sus [textos](Licencias/). Para mantenerlo o tratar información sensible, consulta [CONTRIBUTING](.github/CONTRIBUTING.md) y [SECURITY](.github/SECURITY.md).

**Versión 4.0.0, del 2026-11-30.**
