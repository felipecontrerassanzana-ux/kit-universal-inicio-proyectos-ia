# Propuesta editorial para la siguiente estructura del kit

Estado: aplicado el 2026-11-30 en MK-330 / DK-102. Los bloques inferiores conservan la propuesta y su ensayo anterior; no gobiernan el estado vigente. Origen: RK-193, MK-329 y aporte 04 identificado en el [plan](PLAN_ETAPAS_POST_3_27_1.md). Lo confirmado pasa al README, al manual, a arquitectura y a la plantilla breve cuando se apruebe su aplicación; las aprobaciones se registran en DECISIONES_KIT.md. Preparar este borrador no publica una versión ni aprueba la migración activa.

Aplicación confirmada: README, manual, arquitectura y plantilla breve conciliados; CONTRIBUTING ajusta sus destinos editoriales. La captura antigua sale de portada; la guía ya ofrece texto de la interfaz vigente sin usar esa imagen. Se conserva la nota de cambios Sin publicar y 3.27.2 como última entrega. Publicación y etiqueta requieren su decisión propia.

## Destinatarios y alcance

El README responde a quien llega por primera vez: qué resuelve el kit, qué necesita y cómo empezar. El manual conserva el recorrido operativo para quien trabaja sin programar. Arquitectura reúne el diseño, el inventario y los límites técnicos por cliente. La plantilla breve sigue siendo una instrucción para la IA: solo se propone conciliar cobertura y nombre neutro del comando, sin aplicarle una reescritura narrativa.

La propuesta usa las rutas candidatas del ensayo 2C. El número y la fecha de los bloques conservan la versión publicada como referencia de trabajo; al preparar una entrega autorizada, `unidad.py publicar` debe conciliarlos con el resto de las cabeceras. No instalar estos bloques sobre la estructura antigua.

## Decisiones editoriales propuestas

| Contenido de la portada actual | Destino propuesto y condición |
|---|---|
| Propósito, arranque y comandos | README breve, con los doce nombres reales y enlaces de detalle |
| Diagrama del ciclo completo | Único diagrama de portada; conservar los dos temas y texto alternativo |
| Sesión por dentro y estados | Añadir al manual, después de la introducción de «El ciclo de un proyecto»; conservar texto explicativo y alt de cada figura |
| Capas, ocho componentes y seis módulos | Arquitectura, sección 3; trasladar las tablas existentes, recalculando enlaces desde Documentos/ |
| Herramientas y plantillas | Catálogo de Recursos y una subsección de arquitectura con enlaces; conservar el alcance de transcripción, PDF y núcleo Windows |
| Detalle de usos y pruebas por cliente | Arquitectura, sección 8, con matriz y límites conservados; el README enlaza ese destino |
| Captura del instalador | Omitir de la nueva portada. La imagen inspeccionada muestra «Kit 3.6.0» y no las filas actuales de acceso a GitHub/carpeta de proyectos; renovar la guía con captura verificada antes de presentarla como pantalla vigente |
| Licencia y colaboración | Enlaces breves al final del README, conservando uso no comercial y carácter privado |

No se incorpora la prohibición universal de guiones bajos propuesta por el aporte: DK-021 sigue vigente y no hay decisión que la sustituya. Los archivos son locales; los asistentes y la actualización del kit pueden usar servicios externos.

## README propuesto

Este bloque sustituiría el README completo después de aprobar y aplicar la estructura candidata. Los enlaces se resuelven desde la raíz del kit, no desde esta carpeta de borradores.

```markdown
# Kit Universal de Inicio de Proyectos con IA

**Una forma de trabajar con asistentes de IA en proyectos cuyo estado, decisiones y pendientes deben sobrevivir entre conversaciones.**

**Versión metodológica: 3.27.2 · 2026-11-30 · Repositorio privado, de uso no comercial.**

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
| `kit-revisar` | Revisar el proyecto entero cuando corresponde |
| `kit-retomar` | Abrir la sesión desde los archivos vigentes |
| `kit-cierre` | Dejar resultados y continuidad registrados |
| `kit-pausar` | Registrar una pausa y sus condiciones |
| `kit-reactivar` | Levantar una pausa con el alcance decidido |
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
- **Resultados y autoridad.** El kit ayuda a conservar decisiones y comprobar datos mecánicos; la persona decide el rumbo y revisa lo producido. Cada aplicación mantiene sus propios permisos.
- **Plataformas.** El instalador y el núcleo recuperable son para Windows. Las herramientas Python tienen sus requisitos y límites en sus guías; una prueba de un cliente no acredita todos los demás.

Actualizar el kit y adoptar una versión en un proyecto son pasos distintos. La adopción conserva la organización existente y propone lo necesario; renombrar las carpetas del kit no ordena renombrar las del proyecto.

## Para profundizar

[Manual](MANUAL_USUARIO.md) · [Arquitectura](Documentos/ARQUITECTURA_DEL_KIT.md) · [CHANGELOG](CHANGELOG.md) · [Versiones anteriores](Documentos/CHANGELOG_ANTERIOR.md)

Puedes usar, copiar, adaptar y compartir el kit con atribución para fines no comerciales, según [LICENSE](LICENSE) y sus [textos](Licencias/). Para mantenerlo o tratar información sensible, consulta [CONTRIBUTING](.github/CONTRIBUTING.md) y [SECURITY](.github/SECURITY.md).

**Versión 3.27.2, del 2026-11-30.**
```

## Cambios concretos del manual

Conservar el manual completo y sus anclas. Aplicar primero las rutas del mapa; después hacer estos cambios:

1. En «Retomar una sesión», sustituir la frase que presenta Codex como «Sin publicar» por el bloque «Cobertura del manual» de abajo. Mantener el resto de los límites y el enlace al adaptador.
2. En «Actualizar un proyecto», sustituir el párrafo sobre cambios todavía sin publicar por «Actualización del manual». Es texto candidato para la entrega que lleve el puente, no para afirmar que 3.27.2 lo distribuye.
3. En «El ciclo de un proyecto», añadir los dos picture de sesión por dentro y estados retirados del README. Recalcular solo sus rutas, conservando sus explicaciones y alt. No duplicar el diagrama de portada.
4. Mantener «Organización y nombres»: naturaleza del proyecto, excepciones técnicas y consentimiento para renombrar. No adoptar la nueva prohibición general del aporte.
5. Mantener los doce comandos y todo el glosario. Reducir referencias internas de implementación solo si la persona puede actuar igual con el texto restante; conservar los enlaces de detalle.

### Cobertura del manual

```markdown
Después de leer, la IA pide al programa que compruebe si abrió todos los archivos obligatorios. El programa examina el registro de la conversación: admite Claude Code y, desde la versión 3.27.2, Codex con la sesión identificada y resultados de lectura verificables. En Codex se observó en VS Code. Una lectura recortada o que no se pueda atribuir debe completarse; OpenCode y las sesiones sin registro compatible declaran qué leyeron entero, en parte o no pudieron leer. Los otros clientes de Codex conservan observación propia pendiente. Comprobar aperturas tampoco demuestra comprensión.
```

### Actualización del manual

```markdown
Una actualización puede cambiar las carpetas internas del kit. Si el instalador pide reabrir la ventana, ciérrala y vuelve a ejecutar `Instalador del kit.cmd` desde la raíz del kit. Si tu copia anterior no tenía el puente de actualización y falla al continuar después de descargar los cambios, vuelve a abrir ese mismo archivo y revisa el resultado. Un aviso de reparación pendiente indica qué referencias necesitan atención; compruébalas antes de considerar la actualización completa. Los ganchos existentes conservan su activación y sus permisos.
```

## Cambios concretos de arquitectura

1. En la introducción, sustituir la remisión del inventario al README por «El inventario de capas y componentes está en la sección 3; los cambios de cada entrega, en el CHANGELOG». Conservar propósito y autoría.
2. Dentro de la sección 3, añadir las tablas actuales del README de ocho componentes y seis módulos, con enlaces recalculados desde Documentos/. La tabla de recursos apunta a sus guías: mantener requisitos de PDF/transcripción y el límite del núcleo Windows, que no equivale a una instalación completa.
3. En 5.3, retirar la frase que dice que Codex solo tiene conducción manual de longitud e incorporar «Ganchos Codex» de abajo. Mantener el límite entre mensajes y durante una llamada.
4. En la tabla de la sección 6, sustituir «(en Claude Code)» por «(con un registro compatible de Claude Code o Codex y sesión identificada)» en la fila de lectura; agregar que sin registro se declara la lectura manual, como explica 5.2. La garantía sigue siendo apertura/rangos, no comprensión.
5. En 8, neutralizar `kit-adoptar` y sustituir la remisión de la lista vigente al README por «Esta sección reúne el alcance observado y los límites; la portada enlaza aquí». Añadir la matriz siguiente y trasladar íntegro el detalle de usos/pruebas/consumo/pendientes del README actual. Distinguir qué se configuró, qué se ejecutó directamente y qué se observó disparar al cliente.
6. Añadir «Actualización de la estructura» como 5.9: puente externo, reparación acotada y decisión sobre la migración. No confundirlo con la mudanza de proyectos de 5.5 ni anunciar ejecución activa a partir del ensayo 2C.

### Ganchos Codex

```markdown
- **Avisos en Codex.** Los ganchos opcionales `aviso_modelo.py` y `aviso_consumo.py` aportan información del modelo y del consumo entre mensajes, cuando el cliente los admite y su configuración está aprobada. La consulta de consumo usa la conversación identificada y distingue sus contadores de la cuota compartida de la cuenta. Configurar un gancho o ejecutarlo directamente no prueba que el cliente lo dispare. Los avisos no interrumpen una llamada del modelo en curso; el margen para cerrar debe revisarse antes de iniciarla.
```

### Actualización de la estructura

```markdown
### 5.9. Actualización de la estructura del kit

El actualizador prepara un puente fuera de las carpetas que una actualización puede reemplazar. Ese puente conserva el motor, sus auxiliares y los parámetros, y resuelve los pasos de actualización y reinstalación en la estructura que encuentre. La ventana anterior puede requerir reapertura; la presencia de un directorio antiguo vacío no demuestra que sus scripts sigan disponibles.

Al reinstalar, la reparación explícita revisa referencias existentes de esta copia en ganchos y lanzadores. Exige destinos reales, respalda antes de escribir y comunica los conflictos; no activa ganchos ni amplía permisos. Las instalaciones con destino de prueba omiten por completo el entorno personal.

El motor interno de migración pertenece al mantenimiento del kit: parte del inventario Git, persiste el plan y las huellas y usa una transacción externa para recuperar archivos e índice ante un fallo. Sus ensayos no autorizan mover un proyecto usuario. Preparación, migración del kit activo, integración de una versión MAYOR y publicación tienen decisiones separadas; la evidencia sobre copias no certifica una actualización en vivo.
```

### Matriz de capacidades y evidencia

```markdown
| Capacidad | Claude Code | Codex | OpenCode |
|---|---|---|---|
| Comandos del kit | Perfil instalado y usos reales | Perfil propio; usos y ensayos acotados por cliente | Perfil propio y usos informados con @ |
| Lectura obligatoria | Siempre exigida | Siempre exigida | Siempre exigida |
| Contraste automático del registro de lecturas | Lector compatible con identidad y cobertura | Adaptador desde 3.27.2; observado en VS Code, terminal/escritorio pendientes | Declaración manual |
| Consumo y longitud | Lectores y aviso opcional descritos en su adaptador | Consumo por hilo identificado y cuota compartida; ganchos entre mensajes, observación específica del umbral pendiente | Sin medición acreditada por el kit |
| Pausa | Acta y candado de escritura opcional | Acta y alcance documental | Acta y alcance documental |

La matriz describe capacidades y evidencia acotadas. La instalación de un perfil no certifica la conducta de todos sus comandos; una prueba sobre copia tampoco sustituye el uso real ni la aceptación de otra persona.
```

## Conciliación de la plantilla breve

Tras traducir su ruta al componente 05, reemplazar solo la última frase del punto de declaración de lecturas por el bloque siguiente. Conservar sin cambios las reglas de organización, autoridad, lectura íntegra y pruebas proporcionales.

```markdown
Antes de informar, declarar qué se leyó entero, qué en parte y qué no; con un registro compatible de Claude Code o Codex y la sesión identificada, comprobarlo con `sesion.py cobertura retomar` del kit. Sin registro compatible, conservar la declaración manual.
```

Cambiar también el ejemplo `/kit-reorganizar` por `kit-reorganizar`; la sintaxis se consulta en el adaptador, sin imponer la de Claude Code a otras aplicaciones. No introducir el marcador de ruta prohibido ni una nueva regla de nombres.

## Imágenes y preservación

La búsqueda en el generador y en los doce SVG debe distinguir rutas de etiquetas dibujadas. La propuesta conserva los seis pares; mover una referencia de README al manual no exige regenerar imágenes que no cambiaron. Verificar el claro y el oscuro cuando cambie su contenido o presentación.

La captura revisada es histórica respecto de la interfaz vigente. Omitirla de la portada evita presentar esa pantalla como actual. La guía del instalador debe renovarse con captura local sin datos identificables o con una explicación textual vigente; no se necesita pedir por defecto una imagen al responsable. La aceptación visual de la nueva ventana sigue separada de las pruebas automáticas.

## Verificación y decisiones que faltan

Antes de integrar la edición definitiva, materializar estos textos sobre una copia con las rutas candidatas. Comprobar comandos, versiones, enlaces/anclas y picture/srcset, y que los seis pares de SVG conserven al menos un enlace. Revisar el contenido trasladado con una tabla de origen/destino y comprobar los contratos directamente en comprobar_kit.py, unidad.py y el instalador.

El riesgo nuevo es documental y de representación en el visor: justifican comprobación de contenido, revisión de redacción y probar-guias.ps1 en PowerShell 5.1/7 sobre esa copia. La evidencia transversal de MK-328 sigue válida para el código que no cambió; esta propuesta no justifica repetir todas las suites ni actualizar huellas del núcleo.

Falta decisión sobre la aplicación de la estructura al kit activo e integración MAYOR, sobre aplicar estos textos y sobre publicar/etiquetar. La lectura de corrido por una persona ajena al trabajo sigue pendiente. El modelo intermedio se conserva por elección del responsable para continuar estas tandas; el kit recomienda el más capaz para esquema y revisión editorial final.

## Revisión del borrador del 2026 11 30

MK-329: se materializaron los bloques y traslados en una copia completa temporal sin remoto, con las rutas candidatas. El índice Git de esa copia se concilió antes de comprobarla; una primera comprobación contra el índice antiguo no evaluaba las rutas nuevas y no se acepta como evidencia. La materialización se hizo en UTF-8 explícito después de detectar la codificación predeterminada de Windows.

La versión materializada pasa el comprobador: 0 problemas en 150 documentos, incluidos comandos, versiones, enlaces, anclas y picture/srcset. La portada pasa de 28.981 a 7.345 caracteres (7.531 bytes UTF-8). Los doce comandos y los seis pares de SVG conservan referencias. La búsqueda en el generador y en los SVG no encuentra las cinco etiquetas de rutas antiguas; no se regeneran imágenes sin cambios.

Guías dibuja la propuesta con WPF y pasa 9/9 en PowerShell 7 y 5.1. El apartado técnico 5.9 se añadió después de la primera pasada: se repitió solo Guías en ambos intérpretes y la comprobación documental afectada. La revisión automática de la portada señala el HTML picture, los nombres de aplicaciones y la repetición explicativa de «renombrar»; se conservan porque identifican controles, sintaxis y alcance. Los cinco avisos restantes del borrador corresponden a referencias antes/después, nombres de herramientas y una instrucción de sustitución extensa; se mantienen por precisión operativa.

La medición de frases repetidas entre los tres documentos queda en una coincidencia, igual que antes: pasa de README/arquitectura a manual/arquitectura. Es la frase de continuidad que aparece en los textos alternativos de los diagramas; conservarla mantiene la misma explicación de cierre en ambas figuras. No se presenta como una reducción global de duplicaciones.

Los originales del aporte se conservan y la propuesta se reescribió contra los archivos reales. La captura se inspeccionó como imagen; el dibujo automático de Guías no acredita comprensión humana ni aceptación visual de una actualización en vivo. Los documentos distribuidos no se sustituyen con este ensayo. La copia temporal se retira al concluir y se conserva aquí la propuesta, con resultados y límites.
