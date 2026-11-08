# Borrador: guía para construir y evaluar instaladores y lanzadores

> **Estado: abierto** · origen: RK-38 (DK-028) · pasa a `04_Recursos_Reutilizables/`, sin nombres de proyectos, cuando cumpla su sección 9; el comando que la aplica es RK-39.

Lo pidió el responsable el 2026-10-25, después de la primera prueba real del instalador del kit: que cuando haga falta un instalador se sepa cómo hacerlo de la mejor manera, en estructura, programación y experiencia de uso, según la necesidad, y que otro chat pueda evaluar con esa guía un instalador que ya existe. Estado: **borrador**. No pasa a `04_Recursos_Reutilizables/` hasta cumplir lo de la sección 9.

## 1. Para qué sirve y cómo se usará

La guía tiene dos usos con los mismos criterios:

- **Construir.** Antes de escribir un instalador o lanzador, se responden las preguntas de la sección 2, que dicen qué nivel construir, y se parte de los criterios de ese nivel.
- **Evaluar.** Un chat, dentro del proyecto dueño del instalador, aplica los criterios y entrega un informe con evidencia (sección 7). Es la forma de que el piloto de IA local, Phoenix Chapter Manager o el propio instalador del kit se revisen con la misma vara.

Después de validada, se agrega un comando del kit que ejecute la evaluación (RK-39). Hacerlo antes sería fijar un comando sobre criterios que todavía pueden cambiar.

## 2. Qué nivel construir

| Nivel | Cuándo | Ejemplo | Qué suma |
|---|---|---|---|
| **1. Lanzador** | Una aplicación propia que solo necesita su entorno listo | Phoenix Chapter Manager (`.bat`, 130 líneas) | Comprobar requisitos, pedir permiso antes de instalar, entorno aislado, log con hora, mensajes que dicen qué hacer |
| **2. Instalador por pasos** | Instala o configura cosas de terceros, o lo usan otras personas | Instalador del kit | Ventana, motor con eventos, un paso por proceso, diagnóstico antes de instalar, aceptación explícita, registro de lo instalado, resumen |
| **3. Recuperable** | Dejar el equipo a medias es caro: servicios, administrador, descargas largas | Instalador del piloto de IA local | Estado persistente con reanudación, verificadores por niveles, reparación, registro de propiedad con desinstalación, regresión automática |

Las preguntas que deciden el nivel:

1. ¿Instala software de terceros o cambia la configuración del equipo? Si no, nivel 1.
2. ¿Lo usará alguien que no es quien lo escribió? Si sí, mínimo nivel 2.
3. ¿Qué pasa si se corta a la mitad? Si el equipo queda inservible o hay que repetir descargas largas, nivel 3.
4. ¿Necesita administrador, servicios o tareas programadas? Si sí, nivel 3.
5. ¿Se actualiza o se repite en el tiempo? Si sí, mínimo nivel 2, con registro de lo instalado.

Un nivel incluye todo lo del anterior. Subir de nivel después es posible porque la estructura es la misma; por eso conviene empezar con la separación de capas de la sección 3.E aunque sea un lanzador.

## 3. Criterios

Cada criterio se puede comprobar. Columnas: nivel mínimo donde aplica (1, 2 o 3), y cómo se comprueba. «Origen» indica de dónde sale: **K** es el instalador del kit (MK-072 a MK-083) y **P** el catálogo y diseño del piloto de IA local.

### E. Estructura

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| E1 | Interfaz, motor, pasos y módulos están separados; la ventana no contiene lógica de instalación | 2 | Cada paso se puede ejecutar por consola, sin ventana, con sus parámetros |
| E2 | Cada paso es un script que corre en su propio proceso | 2 | El motor lanza un proceso por paso; un `exit` dentro de un paso no cierra el motor |
| E3 | Un paso es repetible: la segunda ejecución seguida no cambia nada y lo dice | 1 | Ejecutarlo dos veces y comparar el estado y la salida |
| E4 | El resultado de un paso es su código de salida. «Ya estaba» se declara de una de dos formas, y el resumen la entiende: una marca en el texto del paso, o un verificador independiente que lo comprueba después. Nunca con un código de salida distinto | 2 | Un paso que no hace nada termina con código 0 y el resumen lo cuenta como «ya estaba» |
| E5 | El diagnóstico previo es de solo lectura: nada cambia hasta que la persona acepta | 1 | Revisar que los scripts del diagnóstico solo escriban en su carpeta de resultados |
| E6 | Un solo punto de entrada público; cada acceso alternativo tiene una razón escrita | 2 | Contar los lanzadores de la raíz |
| E7 | Cada dependencia entre pasos apunta a un paso que está en el plan | 2 | Armar planes de equipo vacío, parcial y completo; ninguno deja un paso esperando algo que nunca corre |
| E8 | El plan contiene solo los pasos que harán algo, y es la lista exacta de lo que se mostrará a la persona | 2 | Comparar el plan generado con lo que la ventana anuncia |

### P. Programación

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| P1 | Todo `.ps1` lleva BOM UTF-8; el `.cmd` o `.bat` es ASCII con CRLF | 1 | Prueba automática de bytes iniciales y de caracteres no ASCII |
| P2 | Funciona en Windows PowerShell 5.1, que trae Windows, y en PowerShell 7 si se promete; las pruebas corren en ambos | 1 | Ejecutar la regresión con `powershell.exe` y con `pwsh` |
| P3 | PSScriptAnalyzer sin hallazgos; las reglas excluidas están justificadas por escrito | 1 | Ejecutarlo con el archivo de configuración |
| P4 | Después de instalar algo se vuelve a leer el PATH del registro; ningún paso depende de que su proceso padre lo haya visto | 1 | Instalar algo en una prueba y buscar el comando desde un proceso ya abierto |
| P5 | Los comandos se resuelven descartando los accesos falsos de la Tienda de Windows (`WindowsApps`) | 1 | En un equipo con el acceso de Python de la Tienda, la detección no lo toma como Python real |
| P6 | Las rutas se calculan desde la ubicación del script, no del directorio actual, y funcionan con espacios y tildes | 1 | Ejecutar desde otro directorio y desde una ruta con espacios y tildes |
| P7 | Ningún paso espera una respuesta interactiva: lo que pide confirmación recibe el parámetro que la da, o el paso se declara manual | 2 | Ejecutar el paso con la entrada cerrada; no se cuelga |
| P8 | Toda llamada a un programa externo comprueba su código de salida; los errores no terminantes de operaciones importantes se vuelven terminantes | 1 | Hacer fallar el programa externo y ver que el paso falla |
| P9 | La salida de programas externos se lee y se vuelve a escribir con la misma codificación | 2 | Prueba con tildes, en el motor, lanzado en una consola nueva y oculta |
| P10 | Los parámetros con valor vacío no se pasan a procesos hijos, y esto lo garantiza el motor y no solo quien arma el plan | 2 | Probar, a través del motor y en 5.1, un paso con un parámetro vacío seguido de otro con valor |
| P11 | Para cada software de terceros se consultó la documentación oficial vigente y quedó anotado el método y el identificador oficial | 1 | Un enlace a la fuente por cada instalación; sin identificadores inventados |
| P12 | Nada se instala sin aceptación expresa, y lo instalado queda en un registro | 1 | Ejecutar un paso de instalación sin confirmación: se niega |
| P13 | Lo que un programa o paso escribe por stderr es texto y no un fallo: si termina con código 0 cuenta como correcto, no se pierde el resto de su salida y las líneas quedan marcadas como error en el log. Aplica al motor y a cada llamada a un programa externo con `2>&1` | 1 | Un paso de prueba con `Write-Error` y otro con un programa externo que escribe por stderr, entre dos líneas normales, ejecutados por el motor en Windows PowerShell 5.1: terminan correctos y el log trae las tres partes |

### L. Registro y logs

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| L1 | Cada ejecución crea su carpeta con el plan, los eventos, el resumen y un log por paso | 2 | Listar la carpeta tras una ejecución |
| L2 | El log de un paso trae cabecera (inicio, entorno, script, parámetros), hora en cada línea, marca de las líneas de error, y cierre con código, fin y duración | 1 | Leer el log de un paso real |
| L3 | El log se escribe línea a línea | 1 | Detener el proceso a mitad de un paso y ver lo que alcanzó a emitir |
| L4 | Los eventos traen el entorno al inicio y la duración de cada paso y total | 2 | Leer `motor_iniciado` y `paso_completado` |
| L5 | Los secretos se protegen antes de escribir en logs, eventos e informes, y no viajan en la línea de comandos | 1 | Pasar un valor con forma de clave y buscarlo en todo lo escrito; revisar el evento 4688 si hay un servicio |
| L6 | Hay una carpeta de logs canónica, la misma que muestra la ventana; la creación de la carpeta y la primera escritura se comprueban | 1 | Hacer que la escritura falle (carpeta protegida) y ver que el paso falla en voz alta |
| L7 | Las tildes del texto de los pasos llegan intactas al log y a los eventos | 2 | Prueba con una salida con tildes, leída por el motor |
| L8 | El resumen distingue hecho, ya estaba, omitido, fallido, bloqueado y manual; un paso que cambió algo no cuenta como omitido | 2 | Un paso que instala y otro que no hace nada, y ver cómo salen en el resumen |
| L9 | Lo que un paso cambia se registra con el valor anterior, el nuevo y cómo deshacerlo | 1 | Cambiar una configuración y leer su línea |
| L10 | Se puede exportar un diagnóstico sin secretos | 2 | Exportar y buscar datos personales y claves |

### U. Experiencia de uso (aplica desde el nivel 2; en el nivel 1 vale lo equivalente en consola)

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| U1 | La ventana se abre a un tamaño proporcional al área útil de la pantalla, y se maximiza si la pantalla es más chica que el mínimo | 2 | Leer el tamaño de la ventana en dos resoluciones |
| U2 | La primera pantalla se entiende sin leer párrafos: estado en etiquetas, una fila por cosa, y la explicación al pasar el mouse | 2 | Captura de la primera pantalla; ningún bloque de texto largo a la vista |
| U3 | Antes de pedir aceptación, cada cosa a instalar dice qué es y para qué sirve | 2 | Leer la ayuda de cada fila |
| U4 | Antes de cualquier cambio, la persona ve la lista exacta de lo que se hará, calculada con lo que está marcado, y, si algo impide seguir, la razón. En una ventana, una barra siempre visible | 2 | Marcar y desmarcar opciones y ver que la lista cambia, sin pulsar nada |
| U5 | El cambio solo empieza con una acción explícita sobre esa lista: una casilla de aceptación y un botón, o un botón cuyo texto nombra lo que hará y que se pulsa con la lista a la vista. El botón se activa solo si hay algo que hacer y nada bloquea | 2 | Estado del botón en cada combinación; ningún camino inicia cambios sin pasar por esa acción |
| U6 | Lo que ya está bien no se ofrece; lo que falta viene marcado; lo opcional está plegado | 2 | Simular equipo completo y equipo vacío |
| U7 | En un equipo limpio, el flujo dice qué falta, por qué y qué es obligatorio, recomendado u opcional | 2 | Simulación de equipo vacío y prueba en Windows Sandbox |
| U8 | Lo que no se puede instalar solo explica cómo hacerlo a mano y permite volver a revisar | 2 | Elegir una aplicación que se instala a mano |
| U9 | La ventana nunca queda en «No responde»; cerrar durante una operación crítica está controlado; una excepción libera los controles | 2 | Provocar una excepción y un cierre durante un paso |
| U10 | El avance muestra el estado de cada paso y la salida en vivo; el resumen final cuenta lo que se hizo y lo que falta de la persona | 2 | Ejecutar un plan con un fallo |
| U11 | Tema legible, tipografía del sistema, sin fuentes externas | 2 | Revisar la captura y el XAML |
| U12 | El texto está en el idioma de la persona, en la variedad que ella usa (por ejemplo, sin voseo si trata de tú) y sin jerga; los códigos y rutas van aparte | 2 | Lectura de la pantalla por alguien que no escribió el instalador; búsqueda de formas de otra variedad (por ejemplo «Presioná») |
| U13 | Todo mensaje que nombra un archivo, un botón o un comando nombra uno que existe | 1 | Buscar en el código cada nombre mencionado en un mensaje |
| U14 | La ayuda y las guías están dentro de la herramienta, con búsqueda | 2 | Abrir la pestaña de guías y buscar una palabra |

### T. Pruebas

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| T1 | Hay pruebas automáticas por capa (módulos, pasos, planes, motor, ventana) y un solo comando las corre | 1 | Ejecutarlo |
| T2 | Las pruebas aíslan el sistema y no tocan el estado real del equipo: carpetas temporales, configuración de Git propia, claves de registro de prueba, y ningún manifiesto, estado o registro de propiedad en `%ProgramData%`, `%LOCALAPPDATA%` o el registro, ni tareas, servicios o reglas de cortafuegos reales | 1 | Leer las rutas que escriben las pruebas; o comparar `%ProgramData%`, `%LOCALAPPDATA%` y las tareas antes y después de la regresión |
| T3 | Las pruebas del motor lo lanzan como lo hace el instalador: consola nueva y oculta, con la página de códigos del sistema | 2 | Leer cómo lanza el motor la prueba |
| T4 | Cada defecto corregido tiene una prueba que falla con el código anterior | 1 | Reponer el código viejo y ver que la prueba falla |
| T5 | La ventana se prueba abriéndola y leyendo sus controles con UI Automation; las capturas usan PrintWindow; nunca `SendKeys` ni teclas globales | 2 | Leer la prueba de la ventana |
| T6 | `-Simular` valida lo mismo que la ejecución real (existencia del script, parámetros), o se declara lo que no valida | 2 | Un plan con un script mal escrito falla también en simulación |
| T7 | Una simulación de equipo vacío cubre el flujo de equipo limpio | 2 | Ejecutarla |
| T8 | Antes de darlo por probado hubo una prueba real, en un equipo o en Windows Sandbox, y el informe dice lo que no se pudo probar | 2 | Existe el registro de esa prueba |
| T9 | La regresión corre sola en el repositorio y conserva sus logs aunque falle | 3 | Ver el flujo de CI y un artefacto |

### S. Seguridad

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| S1 | No pide administrador salvo que un paso lo necesite; si lo necesita, lo dice antes y solo para ese paso | 1 | Abrirlo sin elevar; revisar qué paso eleva |
| S2 | Lo que se descarga fuera de un gestor oficial lleva versión fijada y SHA-256 verificado; si no está firmado, se declara | 2 | Revisar el catálogo de descargas |
| S3 | Se instala por el método que documenta el fabricante; si no lo documenta, es manual y no se inventa un identificador | 1 | Comparar cada identificador con la documentación |
| S4 | Un servicio que escucha en red lo hace solo en el equipo local, salvo una decisión explícita registrada | 3 | Revisar la dirección de enlace y la regla de cortafuegos |

### R. Recuperación (nivel 3)

| ID | Criterio | Niv. | Cómo se comprueba |
|---|---|---|---|
| R1 | El estado persistente se escribe de forma atómica, con esquema versionado; si está dañado se respalda y se reconstruye desde comprobaciones | 3 | Corromper el archivo y abrir |
| R2 | El diagnóstico real manda sobre el estado guardado | 3 | Cambiar el equipo a mano y ver que se nota |
| R3 | La reanudación omite lo sano, bloquea solo a los dependientes directos y continúa lo independiente | 3 | Hacer fallar un componente y reabrir |
| R4 | Los verificadores distinguen instalación, configuración y funcionamiento, y devuelven estado, código estable, acción recomendada y si se repara solo; «existe el archivo» no basta | 3 | Dañar la configuración sin borrar el programa |
| R5 | La reparación muestra una vista previa por defecto, pide confirmación, verifica después y no reinstala lo sano; un puerto ocupado por un proceso desconocido nunca se termina solo | 3 | Ejecutar la reparación en vista previa |
| R6 | Hay un registro de propiedad (qué creó el instalador y qué ya existía), y la desinstalación toca solo lo propio | 3 | Instalar, desinstalar y comparar con el estado inicial |
| R7 | Un paso largo en segundo plano tiene monitor, plazo y corte del árbol de procesos | 3 | Provocar un cuelgue |
| R8 | Una comprobación previa de arranque, con código estable, bloquea solo lo imprescindible (Windows, PowerShell, WPF) antes de pedir elevación | 3 | Ejecutarla en un equipo sin los componentes |
| R9 | Al mover la carpeta del proyecto se detectan las rutas absolutas guardadas (tareas, comandos) | 3 | Mover la carpeta y verificar |

### V. Variante: lanzador de una aplicación de Python (nivel 1)

| ID | Criterio | Cómo se comprueba |
|---|---|---|
| V1 | El entorno de la aplicación vive en su carpeta, no en el Python global, y el Python global no se actualiza | Revisar dónde se instalan las dependencias |
| V2 | La versión mínima se comprueba con el intérprete real; un acceso falso de la Tienda no se confunde con «versión antigua» | Equipo con el acceso de la Tienda delante en el PATH |
| V3 | Si el entorno está dañado (por ejemplo `pip`), se reconstruye solo y lo anota | Dañar `pip` y abrir |
| V4 | Los programas externos obligatorios se comprueban antes de abrir, y se ofrece instalarlos con el método oficial | Quitar uno y abrir |
| V5 | El lanzador escribe un log con hora, incluso cuando falla | Forzar un fallo y leer el log |
| V6 | Abre la aplicación sin dejar una consola esperando | Cerrar la aplicación y ver que no queda ninguna ventana |

## 4. Catálogo de fallas

Consolida el catálogo del piloto (P) y lo aprendido en el instalador del kit (K). Cada una apunta al criterio que la evita.

| Falla | Causa | Criterio |
|---|---|---|
| Un fallo de escritura de logs pasa en silencio y el paso figura bien (P §1, §2.1) | Carpeta protegida (Defender, OneDrive, solo lectura) y errores no terminantes | L6, P8 |
| Dos carpetas de logs distintas, y la ventana muestra una vacía (P §1) | Cada script resuelve su ruta desde su propia ubicación | L6, P6 |
| `$PSScriptRoot` vacío o ruta relativa al directorio actual (P §2.2) | Script lanzado sin `-File` y ruta completa | P6 |
| Rutas de más de 260 caracteres (P §2.3) | Repositorio en una ruta profunda | R8 |
| El instalador parece detenido durante un paso largo (P §2.4) | El trabajo corre dentro del proceso de la ventana | E2, U9, U10 |
| Estado «OK» engañoso (P §2.5) | Se verifica que el archivo exista, no que funcione | R4 |
| El paso sigue tras un error (P §2.6) | Errores no terminantes sin `-ErrorAction Stop` | P8 |
| La reanudación repite un componente sano (P §2.7) | Se confía en el estado guardado | R1, R2 |
| Un archivo generado ensucia el repositorio, y una tarea queda con la ruta vieja (P §2.8) | Rutas absolutas escritas al instalar | R9 |
| Algo probado en PowerShell 7 falla vía `.bat` (P §2.9) | El lanzador usa 5.1 | P2 |
| Tildes corruptas (P §2.10) | `.ps1` sin BOM en 5.1 | P1 |
| Un paso espera una entrada que nadie dará (P §2.12) | `winget` o un asistente piden confirmar | P7 |
| Un paso que termina con código 0 queda fallido y se pierde el resto de su salida (K y P, MK-086) | Con `ErrorActionPreference` en Stop, Windows PowerShell 5.1 convierte en excepción la primera línea que se escribe por stderr (`Write-Error`, avisos de `pip` o `winget`) | P13 |
| Un token viaja en la línea de comandos y queda en el registro de eventos (P §2.13) | Se pasa como parámetro al instalar un servicio | L5 |
| Un monitor publica sin autenticación en todas las interfaces (P §2.14) | Enlace a todas las direcciones | S4 |
| `New-NetFirewallRule` falla con «Clase no válida» (P §2.16) | Proveedor CIM dañado | R4 (respaldo `netsh` y verificador honesto) |
| Un instalador sin firma se ejecuta sin comprobar (P §2.17) | El fabricante no lo firma | S2 |
| `-Simular` da un falso positivo (P §2.15) | La simulación no comprueba lo que comprueba la ejecución real | T6 |
| La salida de un paso sale con `Aplicaci├│n` en vez de `Aplicación` (K, MK-083) | PowerShell 5.1 lee la salida UTF-8 de Python con la página 850 y la reescribe con otra | P9, L7 |
| La prueba pasa mientras el defecto existe (K, MK-083) | La prueba usaba la consola de quien la corre, no una nueva y oculta | T3, T4 |
| Un paso que cambió una configuración queda «omitido» en el resumen (K, MK-083) | Se contaba como omitido cualquier paso que dijera «ya instalado» | L8 |
| `á` aparece literal en el texto (K) | PowerShell no interpreta esa secuencia | P1 |
| Un parámetro vacío desaparece en 5.1 y desplaza los demás (K) | 5.1 descarta argumentos vacíos | P10 |
| El motor no encuentra `powershell.exe` (K) | Se llama por nombre y su carpeta no está en el PATH de la prueba | T3 |
| Una lista JSON de un solo elemento deja de ser lista en 5.1 y se pierden entradas (K) | `ConvertFrom-Json` de 5.1 envuelve los arreglos | P2 |
| Un comando recién instalado «no existe» en la misma sesión (K) | PATH leído antes de instalar | P4 |
| Se detecta el Python de la Tienda como si fuera Python (K, P) | El acceso de `WindowsApps` aparece antes que el real | P5, V2 |
| Un paso espera una dependencia que nunca corre (K, MK-081) | El plan no incluía el paso del que depende | E7 |
| La identidad de Git aparecía como ausente aunque estaba (K) | Se leía fuera del repositorio | T2 |
| Un mensaje nombra un archivo que no existe (Phoenix: «vuelve a abrir Ejecutar como administrador.bat») | El nombre cambió y el mensaje no | U13 |
| Un lanzador pide administrador siempre, aunque no lo necesita (Phoenix) | El acceso principal eleva antes de saber si hace falta | S1 |
| Una captura contenía otra aplicación, y una tecla fue a una ventana ajena (K) | `SendKeys` actúa sobre la ventana en primer plano | T5 |

## 5. Patrones de experiencia de uso que ya funcionaron

- **Primera pantalla.** Etiquetas de estado arriba, una fila por aplicación o herramienta con su estado, sus casillas y un ⓘ que explica al pasar el mouse. Lo opcional va en un desplegable.
- **Barra fija abajo.** «Qué se hará», la razón de lo que bloquea, la casilla «Acepto lo que se hará» y los botones. Es lo único que debe estar siempre a la vista.
- **«Qué necesitas».** En un equipo limpio, tres grupos: obligatorio, recomendado, opcional, con el porqué de cada cosa. No se elige una aplicación por la persona.
- **Lo que está bien no se ofrece.** El estado de los comandos por aplicación evita proponer lo que ya está al día.
- **Dos vistas de lo mismo.** El resumen para la persona y los logs para quien evalúa el desempeño; nunca mezclados.
- **Explicar lo técnico en lenguaje simple.** Por ejemplo, `core.quotepath` se presenta como «que Git muestre bien los nombres con tildes y ñ», con el efecto concreto y cómo deshacerlo.

## 6. Tecnología recomendada

- **Instaladores (niveles 2 y 3):** PowerShell con WPF. Viene con Windows y no pide instalar nada antes. El lanzador es un `.cmd` en ASCII que solo comprueba lo imprescindible y abre el `.ps1` con Windows PowerShell 5.1.
- **Una aplicación que ya es de Python:** el lanzador sigue siendo simple (nivel 1) y la interfaz va dentro de la aplicación.
- **Cuándo no hacerlo así:** si el destino no es Windows, o si la audiencia no tiene Windows PowerShell 5.1, esta guía no aplica sin cambios.
- **Piezas ya existentes en el kit** que un instalador puede reutilizar: el núcleo recuperable (motor, estado migrable, protección de secretos, recuperación de interfaz) y, del instalador del kit, la detección, el registro de lo instalado, el visor de guías y los planes por equipo.

## 7. Cómo se evalúa un instalador existente

Esto es lo que haría el chat evaluador y, más adelante, el comando de RK-39.

1. **Solo lectura.** No instala nada ni modifica el instalador. Antes de ejecutar las pruebas del proyecto comprueba el criterio T2 leyendo qué rutas escriben. Si no están aisladas, no las ejecuta sin que la persona lo autorice, y si las ejecuta dice qué cambiaron en el equipo. Una evaluación no debe ensuciar el estado real que el instalador usa para decidir qué es suyo.
2. **Clasificar.** Decir qué nivel es hoy y qué nivel debería ser según las preguntas de la sección 2, con las respuestas a la vista.
3. **Recorrer los criterios** de ese nivel y de los inferiores. Para cada uno, un veredicto: **cumple**, **no cumple**, **no aplica** o **no pude comprobarlo**, con evidencia (archivo y línea, o la salida de lo que se ejecutó). «No pude comprobarlo» no es lo mismo que «no cumple»: se dice por qué.
4. **Priorizar.** Primero lo que puede dañar el equipo o esconder un fallo (P8, L6, L5, P7, T6), después lo que hace perder trabajo o tiempo, al final la experiencia de uso.
5. **Informe.** Una tabla de veredictos con la evidencia de cada uno (archivo y línea, o la salida), una lista de mejoras ordenada con su criterio, el esfuerzo estimado de cada una (chico, medio, grande) y lo que no se comprobó. Se entrega en el chat; se guarda como archivo en el proyecto evaluado, nunca en el kit, solo si la persona lo autoriza. Las mejoras se aplican en la sesión del proyecto, con sus reglas.
6. **No inventar.** Si un criterio no se puede comprobar con lo que hay, se dice cómo comprobarlo.

**Qué se puede comprobar leyendo y qué exige ejecutar.** Se comprueban leyendo el código y los documentos: E1, E2, E4, E6 a E8, P1 a P3, P8, P10 a P12, L1, L2, L4, L5, L8, L10, U3, U8, U11, U13, U14, T1 a T3, T5, T6, T9, S2 a S4 y la mayoría de R. Exigen ejecutar algo o abrir la ventana: E3, P4 a P7, P9, L3, L6, L7, U1, U2, U6, U7, U9, T4, T8 y la prueba real de R1, R2, R3, R5, R6 y R9. Cuando el evaluador no pueda ejecutar, esos criterios quedan como «no pude comprobarlo», con lo que habría que hacer.

## 8. Lo que no sabemos

- El instalador del kit todavía no se probó en un equipo limpio ni con una instalación real por `winget` o por el gestor de Python. Los criterios U7 y T8 se apoyan en simulación y en una prueba real en un equipo que ya tenía todo.
- Los criterios salen de tres ejemplos: el del kit, el del piloto y el lanzador de Phoenix. Pueden faltar los de otros tipos de instalador.
- Los criterios de experiencia de uso se redactaron para que se puedan comprobar, pero algunos (U12) dependen de la lectura de una persona.
- La matriz de verificación de módulos y el documento de desinstalación del piloto no los leí al escribir R4 y R6; esos criterios se basaron en el diseño y en el código de los verificadores. Quien evaluó el piloto indica que ambos documentos existen y respaldan esos criterios, sin que eso se haya contrastado aquí.
- Los criterios de nivel 3 se probaron con un solo instalador, el del piloto. Los de nivel 1 (lanzador) todavía no se aplicaron a ninguno.
- El piloto y el kit tienen cada uno su `motor-instalacion.ps1`, y ya no son iguales: el del kit recibió el contrato de logs de MK-083. Falta decidir cuál es la fuente y cómo viaja un cambio de una a otra.

## 9. Cuándo pasa a ser guía vigente

1. Aplicarla al instalador del piloto, en la sesión de ese proyecto y sin cambiarlo: un chat evalúa y entrega el informe. Lo que le resulte confuso o imposible de comprobar se corrige en la guía. **Hecho el 2026-10-25;** resultado y correcciones en la sección 10.
2. La prueba real del instalador del kit en un equipo limpio, que alimenta U7 y T8.
3. Hacer lo mismo con Phoenix Chapter Manager como caso de nivel 1.
4. Con esas pasadas, mover la guía a `04_Recursos_Reutilizables/` **sin nombres de proyectos** (el kit es neutral: los ejemplos de esta versión se reemplazan por casos genéricos), con una página de entrada de media página para quien construye, una entrada en el índice de módulos y la indicación en el bloque de reglas de leerla cuando la tarea sea crear o modificar un instalador o lanzador. Recién entonces crear el comando de RK-39, que es la forma más confiable de aplicarla: lleva el procedimiento dentro y no depende de que alguien recuerde pedir la lectura.

## 10. Primera validación: el instalador del piloto, 2026-10-25

Un chat dentro del proyecto del piloto aplicó la guía a su instalador, sin cambiar nada. Lo clasificó en el nivel 3, que es el que debe tener, y entregó el informe en el chat, con 11 hallazgos priorizados, el veredicto y la evidencia de cada criterio, y una lista de lo que no pudo comprobar. El informe vive en ese proyecto; aquí queda solo lo que enseñó sobre la guía.

**Lo que funcionó.** Clasificar el nivel con las cinco preguntas, recorrer los criterios con evidencia de archivo y línea, separar «no cumple» de «no pude comprobarlo», priorizar por riesgo y estimar el esfuerzo. Encontró defectos que el catálogo de fallas del piloto ya tenía anotados sin cerrar (el modo simulado que no valida y el monitor que escucha en todas las interfaces), y otros nuevos.

**Lo que enseñó sobre la guía, y ya está corregido arriba.**
- E4: el piloto decide «ya estaba» con un verificador y no con una marca en el texto; la guía acepta las dos formas.
- T2: la evaluación misma ensució el estado real del equipo. La regresión del piloto escribe en el manifiesto de propiedad de `%ProgramData%`, el que el mantenimiento usa para decidir qué es suyo. T2 nombra ahora esas rutas, y el procedimiento de la sección 7 exige comprobar T2 leyendo antes de ejecutar pruebas.
- U4 y U5: pedían una casilla, y lo que importa es que la persona vea la lista exacta antes de cambiar algo y confirme con una acción explícita. Se redactaron así.
- P10: lo garantiza el motor, no solo quien arma el plan.
- Informe: se entrega en el chat y se guarda como archivo solo si la persona lo autoriza.
- Se agregó la lista de criterios que se comprueban leyendo y los que exigen ejecutar.
- Tanda 2 del piloto (2026-10-25): al trabajar el log, halló que un paso que escribe por stderr cortaba la lectura del motor y quedaba fallido aunque terminara bien. Probado en el motor del kit, ocurría igual. Se agregó P13 y la entrada del catálogo (MK-086).
- U12 pasó a nombrar la variedad del idioma: el piloto tiene textos con voseo en su ventana.

**Lo que también aplica al instalador del kit.** La misma vara, vista desde aquí, deja en el motor del kit los dos defectos del motor del piloto: `-Simular` no comprueba que el script del paso exista (T6) y los parámetros con texto vacío pasan a los pasos (P10). El instalador del kit los esquiva porque sus planes descartan los valores vacíos, pero el defecto estaba en el motor, que es la fuente común. Se corrigió en el motor del kit (MK-085, RK-40), con una prueba para cada defecto que falla con el código anterior; el piloto lo corrige en su sesión.
