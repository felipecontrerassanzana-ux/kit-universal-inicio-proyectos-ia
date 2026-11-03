# Historia de la memoria del mantenimiento del kit

Lo que fue vigente y dejó de serlo. No se reescribe: una corrección se añade con su fecha. El estado vigente está en la [memoria persistente](MEMORIA_PERSISTENTE_KIT.md).

Separado de la memoria el 2026-10-17, al adoptar la versión 3.0.0 en el propio mantenimiento. Todo lo que sigue estaba hasta ese día en la memoria persistente y se trasladó sin cambios, en el mismo orden; las entradas más recientes van primero.

## 2026-11-03 · Cierre de la cuarta sesión

Retomada con Sonnet 5.5 y sin encargo. Felipe indicó leer en solo lectura `docs/06-gobierno/PRUEBA_DIVISION_DECISIONES.md` de Web Tu Punto de Inicio: la división de decisiones en dos tramos no perdió contexto (6 de 6) y no ahorró contexto con 66 KB. Se anotó como C-23. Se leyó ia-local-piloto en solo lectura (registros de 58 a 190 KB, decisiones D-0NN que se sustituyen) y se dejó la prueba equivalente preparada en un borrador local, `BORRADOR_PRUEBA_DIVISION_IA_LOCAL_PILOTO.md` en la raíz, que Felipe pidió excluir de Git porque es para uso interno; se excluyó en `.git/info/exclude`, solo en este equipo.

Se verificaron los tres hallazgos del aviso contra el kit y se aplicaron en MK-118, sin cambio de versión: dos líneas en la regla 8 (enlaces relativos en subcarpeta, cortes congelados) y la ruta `[RUTA_DEL_KIT]` fuera de la plantilla 11. RK-62 (umbral de 60 KB) y RK-63 (marcas en el índice) quedaron en el roadmap esperando la prueba de ia-local-piloto. Felipe autorizó con «haz los 3» aplicar, anotar e integrar la solicitud de revisión de `cierre-rk-56`.

Estado que dejó de ser vigente: MK-117 «sin integrar»; «veintidós casos»; el pendiente de observar la división de registros en otra adopción, que pasó a ser la prueba de ia-local-piloto con RK-62 y RK-63.

## 2026-11-02 · Cierre de la tercera sesión

Retomada tras `/clear` con Sonnet 5.5 y sin encargo; Felipe midió la adopción de la 3.10.0 en Phoenix_Subtitle_Workflow desde la ventana de ese proyecto, y aquí se contrastó en solo lectura. Antes de medir, Felipe reorganizó esa carpeta (era una subcarpeta de Phoenix_OS) y se comprobó con `git status` que quedaba igual. Cifras de la medición (C-22): contexto de 42,4k a 106,1k tras el análisis y a 128,6k tras escribir (+86,2k), sesión de 35 % a 44 %, 183 a 212 peticiones; `/usage` suma todas las sesiones de la máquina, así que sus puntos son un techo. Se verificó el resultado de la adopción (ocho archivos, sin rutas del equipo, imports de `CLAUDE.md`, `Iniciar_Phoenix.bat` borrado) y se corrigió el conteo de archivos del commit, que la IA dio como nueve y diez. Se ajustó con la documentación oficial de la extensión de Python el `settings.json` del proyecto, que fijaba el Python del sistema contra su propia regla; ese ajuste lo hizo la IA del proyecto con un texto redactado aquí.

Decisiones de Felipe: cerrar RK-56 (sin evidencia para recortar `/kit-adoptar`, sin probar el modelo intermedio) y registrar el procedimiento de medición, RK-60 y RK-61. En la rama `cierre-rk-56`: RK-56 cerrada y C-22 anotado, MK-117 (regla 7 de `AHORRO_DE_CONTEXTO.md`, sin cambio de versión), evidencia en RK-44 y RK-47, RK-60 anotada esperando un segundo caso y RK-61, la idea de Felipe de instalar solo lo que es kit en una carpeta fija, con redacción provisional. Corrección propia: se dio por fallo a `/kit-cierre` sin adopción antes de leer su texto; al leerlo, hacía lo que dice (C-22). Aprendizaje anotado en los casos: la IA afirma contenido sin haberlo leído (C-21 y este). Felipe autorizó cambiar o crear ramas en este repositorio.

Estado que dejó de ser vigente (el texto anterior de la memoria, resumido): la medición de RK-56 como pendiente de Felipe en Phoenix_OS; «veintiún casos»; la idea sin registrar de la carpeta fija, ahora RK-61; y el recuento de lo nuevo de la 3.6.1 a la 3.10.0 como novedad del día, que sigue en las entradas de la sesión anterior.

Mejoras conexas vistas y no hechas: la lista de siete tareas para Phoenix_Subtitle_Workflow (respaldo de `Historico/`, revisión de los cinco archivos de `phoenix/core/`, cifras de calidad, referencias a su ubicación, saltos de línea, la pestaña «Acerca de» y el primer trabajo de código) se entregó a Felipe para su ventana y no se aplicó desde aquí. Descartada: que `/kit-adoptar` diga el nivel de modelo antes de leer (sin consecuencia observada). A observar: que `/kit-adoptar` no comprueba una carpeta con un solo proyecto dentro de una subcarpeta, que era el caso de Phoenix_OS; no hay fallo documentado.

## 2026-11-02 · Cierre de la segunda sesión

Cerrada con Sonnet 5.5 tras usar Opus 5.5 para el registro, el iniciador y las reglas. En orden: registro de mejoras partido en índice y tramos (MK-111, RK-45); iniciador al día y corrección de «íntegros» (MK-112, 3.6.1); división de registros y CHANGELOG del kit (MK-113, 3.7.0, RK-06); CHANGELOG de los proyectos (MK-114, 3.8.0, RK-59); variante documental y etiquetas (MK-115, 3.9.0); regla de ser propositivo (MK-116, 3.10.0). Se sacó de Claude Code, sin borrarla, la conversación de la adopción de Phoenix_OS. La IA afirmó sin mirar que la adopción seguía en los archivos de Phoenix_OS y no era cierto; se corrigió (C-21).

Estado que dejó de ser vigente (el texto anterior de la memoria, resumido): la versión 3.6.0 como vigente; los comandos instalados en 3.6.0; «pueden adoptar la 3.6.0»; el seguimiento de MK-110 y de las pruebas del 2026-10-27, que se conservan en las entradas de esas fechas; y el detalle de las versiones 3.6.1 a 3.9.0, que está en sus entradas de esta fecha.

## 2026-11-02 · Versión 3.10.0, el kit pide proponer por iniciativa (MK-116)

Felipe preguntó si la conducta de proponer y agrupar era parte del kit o solo de la memoria de Claude; era lo segundo, y no llegaba a otras IA ni a los proyectos. Se llevó al bloque de reglas y a la plantilla breve, y al mantenimiento se le agregó publicar una versión por unidad o sesión.

Estado que dejó de ser vigente: versión 3.9.0; la conducta solo en la memoria automática.

## 2026-11-02 · Versión 3.9.0, CHANGELOG documental y etiquetas de entrega (MK-115)

Felipe propuso que en un proyecto documental el CHANGELOG sea el registro de cambios y que sirva para volver atrás. Claude aclaró que volver atrás es de Git y que el registro es el índice para encontrar el punto, con una etiqueta por entrega, y esperó la aprobación; Felipe la dio y pidió algo más: que Claude proponga por iniciativa propia las mejoras al núcleo y las agrupe, porque cuatro versiones en un día eran demasiadas. Quedó como conducta (memoria automática, «Proponer y agrupar cambios al núcleo»).

Estado que dejó de ser vigente: versión 3.8.0.

## 2026-11-02 · Versión 3.8.0, formato del CHANGELOG de los proyectos (MK-114)

Felipe preguntó si el formato llegaba a los módulos, a los proyectos nuevos y a las adopciones. La IA había dejado el formato como propuesta (RK-59) para esperar; Felipe respondió que una mejora al kit debe llegar a los proyectos nuevos y a los antiguos, no quedarse en el kit. Se aplicó en la 3.8.0 y RK-59 pasó a cerradas. Lección para el mantenimiento: una mejora transversal se aplica donde llega a los proyectos, y no se deja como idea para esperar sin un fallo que lo justifique.

Estado que dejó de ser vigente: versión 3.7.0; RK-59 abierta.

## 2026-11-02 · Versión 3.7.0, registros que crecen y CHANGELOG (MK-113)

Felipe aprobó las dos propuestas que quedaban en conversación y preguntó si llegarían a los proyectos al adoptar. Para que lleguen, la división de registros se escribió como regla del núcleo (versión MENOR) y no solo como recomendación en un recurso, y `/kit-adoptar` la propone. El CHANGELOG del kit es propio del mantenimiento y no viaja a los proyectos.

Estado que dejó de ser vigente: versión 3.6.1; RK-06 abierta; propuestas sin decidir sobre el CHANGELOG y los registros que crecen.

## 2026-11-02 · Versión 3.6.1, iniciador al día (MK-112)

Felipe preguntó si el iniciador para el orquestador seguía teniendo sentido o debía pasar al manual o al README, y pidió hacer las mejoras sustanciales «porque es parte del motor». Se conservó como archivo, porque `/kit-iniciar` lo aplica e `instalar.py` lo usa para reconocer el kit, y se reescribió en pasos numerados sin quitar reglas. Al hacerlo apareció una contradicción del núcleo: cuatro documentos mandaban leer los componentes 01 a 08 «íntegros». Se corrigió en la 3.6.1. En la misma conversación se respondieron, sin escribir, dos preguntas sobre el CHANGELOG y los registros que crecen; quedan como propuestas en «qué sigue».

Estado que dejó de ser vigente: versión 3.6.0.

## 2026-11-02 · Registro de mejoras en índice y tramos (MK-111)

Primera sesión con el `/kit-retomar` de MK-110: Felipe respondió por número a las siete propuestas (C-21). Pidió sacar de Claude Code la conversación de la adopción de Phoenix_OS para que no se retome y poder medir desde cero (RK-56); se movió a una carpeta temporal de la sesión, sin borrarla, advirtiendo que la adopción sigue en los archivos del proyecto y que las horas de ese proyecto dejan de contarse. Dejó para más adelante formular la medición que calibre los umbrales de RK-44. Subió a Opus 5.5 con `/model opus`, que cambia también el predeterminado, y se aplicó RK-45 en MK-111: el registro de mejoras es un índice y el texto está en tramos; las cerradas del roadmap, en su archivo.

Estado que dejó de ser vigente: «qué sigue» daba como siguiente observar el nuevo `/kit-retomar`, y RK-45 figuraba sin hacer.

Corrección del mismo día: no hace falta una copia anterior a la adopción. La carpeta de Phoenix_OS ya no tenía rastros del kit (C-21).

## 2026-11-02 · Git obligatorio y `/kit-retomar` con propuestas numeradas (MK-110)

Felipe respondió a la propuesta de `/kit-retomar`: la lectura de corrido del README por una persona ajena estaba lista; RK-48 funciona (el cierre termina y avisa que puede hacer `/clear`); la barra oscura quedó bien en Windows 11, que es el que usa; VS Code sin instalar y el instalador en un equipo limpio siguen sin probar. Descartó convertir el README a PDF en herramienta del kit (fue algo puntual). Pidió que los códigos como RK-56 se expliquen al citarlos y que las propuestas vayan numeradas, y decidió que Git es obligatorio (DK-035, RK-58). Phoenix_OS ya estaba adoptado, por lo que RK-56 necesita otro proyecto o una copia.

Estado que dejó de ser vigente: «qué sigue» daba la lectura ajena, RK-58 y RK-48 como pendientes.

## 2026-10-27 · Captura del instalador, barra oscura y ventana maximizada (MK-107 a MK-109)

Felipe preguntó si valía la pena una imagen del instalador en el README; se le recomendó una sola, en el inicio rápido, y aportó la captura (de un equipo ya preparado, aceptada así tras advertirlo). Se recortó la barra de título y se redujo a 1200 px (MK-107, solicitud 129). Después pidió la barra de título negra: se consultó la documentación de Microsoft (`DwmSetWindowAttribute`, desde Windows 11 compilación 22000) y se aplicó con falla silenciosa (MK-108, solicitud 130); lo vio en una ventana de prueba con PowerShell 7, y en Windows PowerShell 5.1 pasaron las pruebas de ventana y guías 8/8 que Felipe ejecutó porque el clasificador de permisos bloqueó dos veces el `-ExecutionPolicy Bypass` y no se evadió; abrió el instalador real y la vio bien. Por último, la ventana se abre siempre maximizada, opción elegida entre tres (MK-109, solicitud 131), vista por Felipe. La captura del README no se rehizo porque se recortó sin la barra. Sin decisión nueva ni cambio de versión.

Estado que dejó de ser vigente: la lista de MK integrados llegaba a MK-106.

## 2026-10-27 · Diagramas de operación y `/kit-cierre` funcional (MK-106, DK-034)

Siguiendo con `/kit-redactar` sobre el README, Felipe declaró `/kit-cierre` funcional por su uso repetido de cierre y retoma (DK-034) y pidió verificar el diagrama contra la operación. Se halló que Git guarda también cada trabajo terminado y que «Trabajar» escribe; Felipe planteó que un solo diagrama podía no bastar y, tras un malentendido (se entendió un diagrama de `/kit-redactar` y luego diagramas para el manual), aprobó el esquema de tres diagramas en el README. Hechos y vistos en claro y oscuro; la frase sobre Git se alineó en el manual, la guía y la ventana del instalador. Felipe pidió después el README en PDF para enviarlo a un amigo: se generó con el generador del kit más un script de la sesión (imágenes incrustadas, enlaces internos como texto) y se dejó en su escritorio; el script no se guardó en el kit.

Estado que dejó de ser vigente: «Sin observar» incluía la bitácora de `/kit-cierre` y el nuevo `/kit-retomar`.

## 2026-10-27 · Manual verificado y comandos al día (MK-105)

En la misma sesión, Felipe pidió `/kit-redactar` para verificar el manual; se cambió a Opus 5.5. VS Code se agregó al paso 2 y se fundió la repetición del ciclo de sesiones. Felipe preguntó si los comandos estaban en todos los documentos: se cruzaron con doce archivos y se corrigieron la guía de comandos (`/kit-redactar` observado) y `NIVELES_DE_MODELO.md` (`kit-redactar` y `kit-informe` en el nivel más capaz). Caso C-20.

Estado que dejó de ser vigente: «Uso real» contaba diecinueve casos.

## 2026-10-27 · VS Code visible en el instalador (MK-104)

Con Sonnet 5.5, tras `/kit-retomar` (sin encargo), Felipe preguntó por VS Code en el instalador y dijo que no aparecía entre las aplicaciones. La casilla existía desde MK-091 pero se ocultaba cuando VS Code ya estaba instalado, como en su equipo, y no había señal de detección. Primero se propuso mostrar el estado; Felipe pidió que se muestre siempre. Fila «VS Code» en «Herramientas», con «Instalado» o «Falta» y la casilla solo si falta; guía del instalador ajustada. Pruebas de ventana y aplicaciones en 7 y 5.1 sin fallos; no se vio la ventana abierta ni se instaló VS Code con la casilla.

Estado que dejó de ser vigente: «Pruebas de Felipe» listaba «la casilla de VS Code» sin precisar que estaba oculta si el editor ya estaba instalado.

## 2026-10-27 · RK-50 cerrado, README y manual revisados (MK-101 a MK-103)

Con Sonnet 5.5, tras `/kit-retomar`, Felipe cerró RK-50 y sacó de la cola lo que queda de RK-49 («eso lo decido yo cuándo y cómo»): DK-033, MK-101, solicitud 118. Después subió a Opus 5.5 para `/kit-redactar readme`, con el lector fijado en una persona invitada que usa la IA en el chat y revisión completa sin cambiar el orden. README (MK-102, solicitud 119): términos presentados en su primer uso, comandos como camino recomendado y no «opcionales», paso 1 sin carpeta fija (Felipe recordó que el instalador resuelve mover el kit; se comprobó en `instalar.py`, el paso 04 y la guía, no en uso), límites con lo no observado. A Felipe se le mostró el README en una rama antes de integrarlo; vio el diagrama en capturas de Edge con tema claro y oscuro y pidió las dos mejoras: los tres comandos de la entrada desde otra IA en orden y Git en la carpeta. Se cambió `generar_diagramas.py` y se regeneraron los SVG. Felipe pidió además integrar `/kit-redactar` en el README y el manual y revisar el manual: MK-103 (solicitud 120) corrigió OpenCode y Codex (comandos instalables, `@` en OpenCode, C-17 y C-18), el orden de los cinco pasos, la tabla de niveles de modelo, retomar que propone y cierre que verifica, y añadió «Comando» al glosario; solicitud 121, el README precisa que OpenCode se instala a mano. Pruebas de guías 8/8 en PowerShell 7; en 5.1 no se corrieron porque el permiso con `-ExecutionPolicy Bypass` se rechazó. No se vio el diagrama en GitHub ni en un teléfono. Las cuatro solicitudes, de la 118 a la 121, están integradas y solo queda `main`.

Estado que dejó de ser vigente: «Qué sigue (2)» listaba RK-50 y el resto de RK-49 entre los pasos de Felipe; «Sin observar» incluía `/kit-redactar`.

## 2026-10-27 · RK-57 y RK-48 (MK-100)

Con Sonnet 5.5, tras `/kit-retomar`, Felipe pidió «hace las rk»; se entendieron como las dos de la cola del nivel intermedio, RK-57 y RK-48, y se dejó fuera RK-58, que la memoria condiciona a su decisión. RK-57: la causa no era el instalador de PowerShell sino `instalar.py`, que omitía el UTF-8 si existía `PYTHONIOENCODING` aunque se lance con `-I`; en este equipo la sesión de Claude Code define esa variable. Se corrigió y se añadió una prueba de Python. RK-48: la documentación oficial de hooks no ofrece ninguno que bloquee `/clear`; `kit-cierre` recibió la verificación de solo lectura. Comandos reinstalados. Detalle y pruebas en MK-100.

Estado que dejó de ser vigente: «Qué sigue (3)» incluía RK-57 y RK-48, y «(1)» decía que no quedaba unidad a medias.

## 2026-10-27 · Versión 3.6.0

Con Opus 5.5, tras `/clear` y `/kit-retomar`, Felipe pidió hacer la unidad RK-53 + RK-54 + RK-55 en la rama `version-3.6.0` (MK-099): Git como requisito, revisión editorial con `/kit-redactar`, `/kit-informe` reducido y `/kit-retomar` que propone cómo seguir. Antes de reducir `/kit-informe` se leyó entero: la mitad era general y lo propio (firma, variantes, exclusiones, PDF) justificaba mantenerlo aparte; cita el proceso del método en vez de invocar a `/kit-redactar`. El criterio propio de que un proyecto sin Git siguiera con un pendiente anotado lo corrigió Felipe (DK-032): la falta de Git se resuelve en el momento, con el instalador del kit o instalándolo la IA. Windows PowerShell 5.1 se pudo ejecutar por primera vez en el equipo y mostró dos fallos de tildes que ya existían (RK-57); el instalador solo cambió el rótulo de Git (RK-58).

Estado que dejó de ser vigente: «Qué sigue (1)» era esta unidad.

## 2026-10-27 · Cola del modelo intermedio y un recorte revertido

Tras `/clear` y `/kit-retomar`, sin encargo del día, Felipe pidió seguir con el modelo intermedio. Se hizo RK-49 en parte (#106, MK-095: nombres neutralizados; las cinco pruebas del núcleo de Windows pasan en PowerShell 7, no en 5.1 por la política de ejecución del equipo), RK-52 (#108, MK-097, con una prueba nueva) y RK-46 (#109, MK-098, flujo en texto y tabla de qué vive dónde).

Un mensaje en inglés, enviado por un clic accidental en la sección de uso, pidió abaratar `/kit-adoptar` por un 25% de consumo que no se vio en ningún informe. Se mostraron tres cambios y, tras un «sigue y aplica» ambiguo, se aplicaron dos (leer menos) en la #107 (MK-096). Felipe dudó de que leer menos conservara la comprensión de la continuidad y pidió revertir; la reversión se integró y la copia instalada volvió al texto de la 3.5.0. Aprendizaje: ante una instrucción ambigua que toca un comando de entrada, preguntar el alcance antes de aplicar. RK-56 queda en medir antes de recortar.

Felipe aprobó el enfoque de RK-54: un proceso editorial único, `/kit-redactar` general y `/kit-informe` reducido a lo propio del informe. Se ejecuta con Opus 5.5.

## 2026-10-27 · Integración de la #103 y plan de sesiones

Tras `/clear` y `/kit-retomar`, Felipe aprobó integrar la #103 (hecho: README como presentación en `main`), confirmó el nombre `/kit-redactar` para RK-54 y pidió incluir RK-55 (que `/kit-retomar` proponga cómo seguir) en la misma unidad de la 3.6.0. Plan: esa unidad con el modelo más capaz; RK-49 y RK-50, y luego RK-52, RK-46 y RK-48, con el intermedio. El estado vigente trae el orden.

## 2026-10-27 · MK-093 y MK-094, cierre de sesión

Cierre de la sesión larga del 26 al 27 de octubre. Resuelto: `/clear` equivale a una ventana nueva (MK-092, medido con `/context`: 65,2k y 66,3k tokens). Licencia de uso no comercial, CC BY-NC 4.0 para la documentación y PolyForm Noncommercial 1.0.0 para el código (MK-093, DK-030, solicitud 102 integrada), con la aclaración de Felipe de que el núcleo de Windows parte de un archivo suyo que otra persona probó y mejoró. Dos reglas nuevas en `AGENTS.md` y `CONTRIBUTING.md`: lo que viene de otro proyecto entra adaptado, neutral y con procedencia registrada, y el README se revisa cuando cambia lo que ve una persona. README reescrito en cinco pasadas (MK-094, RK-51), con la lección de que acortar oraciones por la herramienta de redacción lo dejó entrecortado y de que el orden por las preguntas del lector y «cada sección prepara la siguiente» es lo que da hilo; el primer diagrama no se había contrastado con el manual y omitía el camino de otro origen. Diagrama SVG en versión clara y oscura, verificado con Chrome. Git pasa a requisito (DK-031). Quedaron fuera del README los registros internos y las tres formas de usar una copia, que pasan a `CONTRIBUTING.md`. Registradas RK-48 a RK-54. La solicitud 103 quedó abierta: el clasificador de permisos bloqueó su integración. Antes de este cierre, el estado vigente decía que MK-093 estaba en una rama.

## 2026-10-26 · MK-092

`/clear` equivale a una ventana nueva, por indicación de Felipe, que prefirió `/clear` para no acumular conversaciones y pidió comparar. Medido con `/context` tras `/kit-retomar`: 65,2k tokens tras `/clear` y 66,3k en ventana nueva, con la misma base fija (~35k). El motivo de «no con `/clear`» en `AGENTS.md` no constaba en ningún registro. `AGENTS.md`, el manual y `AHORRO_DE_CONTEXTO.md` quedan alineados; se anota RK-48. Antes de este cambio, el estado vigente decía que la 3.5.0 seguía en su rama; ya estaba en `main` (solicitud 100). Detalle en el registro de mejoras, MK-092.

## 2026-10-26 · MK-091

Ubicación del kit portable y VS Code en el instalador, versión 3.5.0 (MENOR), por indicación de Felipe, que pidió algo efectivo para que un proyecto se ejecute limpio sin importar la carpeta ni si llegó por GitHub o AnyDesk, y añadir VS Code al instalador. Decisión DK-029. RK-43 aplicado: el archivo de reglas referencia el kit por nombre y remite a `~/.kit-universal/ruta.txt`, que escribe `instalar.py` (y por tanto el instalador de Windows); `--versiones` avisa si falta o apunta a otra copia; `kit-adoptar` sustituye una ruta escrita y `kit-iniciar` no escribe la del equipo. VS Code: winget `Microsoft.VisualStudioCode`, documentado en la documentación de winget de Microsoft (la página de VS Code no lo menciona) y observado como instalador de usuario; casilla «Instalar VS Code» junto a los accesos, que esperan a ese paso. Comprobado: 25 pruebas de `instalar.py`; las seis suites del instalador en PowerShell 7 y 5.1 (la de guías falló una vez al cerrar con una excepción de DLL tras 7/7 y no se repitió); PSScriptAnalyzer limpio. No comprobado: instalación real de VS Code, la ventana con una persona, OpenCode y Codex leyendo `ruta.txt`, un segundo equipo. Felipe informó que ejecutó `instalar.py` al inicio de la sesión y que cerró la sesión anterior y retomó con `/clear` en la misma ventana; falta medir el peso con `/context` para decidir `/clear` frente a ventana nueva.

## 2026-10-26 · MK-090

Ahorro de contexto en el bloque de reglas, versión 3.4.0 (MENOR), por indicación de Felipe, que preguntó si el ahorro debía ser parte de la operativa del núcleo y no solo de los comandos. Medido en bytes: el bloque completo 15 KB y la plantilla breve 7 KB; la regla suma unos 500 bytes a cada una. Sin recortes: no hay evidencia en los casos de que alguna línea falle o sobre. Fusionadas las solicitudes de revisión 98 y 99 en `main`. En el roadmap: RK-46 con el formato decidido (texto, no Mermaid ni imagen, por el renderizador del instalador), RK-47 nuevo (contabilizador de consumo por proyecto, con la evidencia de que los registros de Claude Code traen los tokens) y RK-44 al día. Documentación consultada: conteo de tokens de Anthropic (gratuito, exige clave de API, estimación, tokenizador nuevo con cerca de un 30 % más de tokens). Comprobado: 21 pruebas del instalador de comandos y búsqueda de la versión anterior en lo vigente. No comprobado: la regla en un proyecto real ni su costo con `/context`. Quedó abierta la contradicción sobre `/clear` frente a una ventana nueva.

## 2026-10-25 · MK-087

- Felipe probó `@kit-adoptar` en OpenCode 2.1.3 en otro equipo, primero en una carpeta que agrupa proyectos y luego en el piloto de IA local. Mostró que en OpenCode los comandos se usan con `@` y no con `/`, y varios fallos de los comandos de entrada (C-17 y C-18). Se corrigieron los comandos y la documentación (MK-087). Quedan RK-42, perfil por aplicación y modelo, y RK-43, la ruta del kit portable en los proyectos.

## 2026-10-25 · MK-086

- La tanda 2 del piloto halló que un paso que escribía por stderr cortaba la lectura del motor y quedaba fallido aunque terminara bien. Se reprodujo en el motor del kit y se corrigió en el motor y en las llamadas a programas externos de los pasos, con una prueba para cada lugar que falla con el código anterior. La guía de instaladores ganó el criterio P13.

## 2026-10-25 · MK-085

- La evaluación del piloto con la guía halló dos defectos que el motor del kit compartía: la simulación no validaba que el script existiera y los parámetros con valor vacío se pasaban a los pasos. Se corrigieron en el motor, con una prueba para cada uno que falla con el código anterior.

## 2026-10-25 · MK-084

- Felipe pidió definir cómo construir bien un instalador y poder pedir a otro chat que evalúe con esa definición el de su proyecto. Se revisaron en solo lectura el instalador del piloto de IA local y el lanzador de Phoenix Chapter Manager y se escribió el borrador de la guía (DK-028): tres niveles, criterios comprobables y catálogo de fallas. Se aplicó el mismo día al instalador del piloto, en su sesión: lo clasificó en el nivel 3 con 11 hallazgos, y dejó seis correcciones a la guía y un hallazgo para el motor del kit (RK-40). El comando que la ejecuta espera la prueba real del instalador del kit y revisar Phoenix.

## 2026-10-25 · MK-083

- Felipe hizo la primera prueba real del instalador: cuatro pasos, cero fallos. Los logs mostraron tildes rotas en el paso 04 y un paso 01 contado como omitido aunque cambió `core.quotepath`. Pidió logs lo más completos posible, porque permiten evaluar el desempeño y lo que puede salir mal. Se enriquecieron el motor y los pasos 01 y 04. Codex y OpenCode comparten carpeta pero no se deduplican: OpenCode agrega metadatos propios.

## 2026-10-25 · MK-082

- Felipe encontró Inicio cargado de texto y pidió que la ventana se ajuste a la pantalla. Inicio pasó a filas con insignias y ayuda al pasar el mouse, lo opcional desplegable y una barra fija abajo; la ventana toma su tamaño del área útil de la pantalla.

## 2026-10-25 · MK-081

- Felipe vio que el instalador ofrecía comandos que Claude Code ya tenía y preguntó qué pasa en un equipo sin nada. Inicio pasó a «Qué necesitas»: cuatro niveles con su porqué, casillas por cosa, estado de los comandos por aplicación y bloqueos con su razón. La prueba en un equipo limpio queda descrita con Windows Sandbox.

## 2026-10-24 · MK-080

- Guía del instalador para personas, primera en la pestaña Guías. Al escribirla se vio que el aviso de `core.quotepath` no tenía casilla de aceptación cuando no había nada más que instalar; ahora cuenta como pendiente.

## 2026-10-24 · MK-079 y DK-027

- La aplicación de escritorio de OpenCode no deja el comando `opencode`; ahora se detecta por su entrada de desinstalación. Felipe propuso integrar Qwen Code con el modelo local de su piloto: queda como DK-027 y RK-37, condicionado a que el modelo pase la prueba de herramientas y a una prueba guiada.

## 2026-10-24 · MK-078

- Pestaña Guías para consulta: ocho documentos con formato, búsqueda en todos y enlaces. Para verla sin repetir el incidente de las teclas simuladas, la ventana se manejó con UI Automation sobre su propio proceso y se capturó con PrintWindow.

## 2026-10-24 · Caso C-16

- Anotada como caso la revisión de ia-local-piloto con `/kit-revisar` del 2026-10-23; el reflog del kit muestra que su copia estaba en la rama `instalador-etapa-2`. Fecha del estado vigente puesta al día.

## 2026-10-24 · MK-077

- Etapa 4b del instalador: aplicaciones de IA con el método que documenta su fabricante y accesos de los proyectos en el escritorio. La documentación oficial corrigió dos supuestos de DK-026: OpenCode no documenta `winget` y la aplicación de escritorio de ChatGPT es la que trae Codex. Al intentar desplazar la ventana con teclas simuladas, las teclas llegaron a otra ventana de Felipe; la captura se borró y el método se dejó de usar.

## 2026-10-24 · MK-076

- Etapas 4 y 5 del instalador: mantenimiento con sus comprobaciones, lanzador `Instalador del kit.cmd` y documentos al día. En el equipo de Felipe, la identidad de Git es por proyecto y no global: el aviso se rehízo para leer la que Git ve dentro del kit. Un `git checkout .` escrito por error, que habría descartado el trabajo sin confirmar, fue bloqueado por el control de permisos; después se confirmó el trabajo en la rama como punto seguro.

## 2026-10-24 · DK-026

- Felipe aprobó ampliar el instalador: instalar las aplicaciones de IA que falten y elegir con cuáles trabajar, más seis comprobaciones salidas de lo vivido (rama del kit, comandos de otra copia, accesos del escritorio, Git, modelo predeterminado y registro de lo instalado). Al roadmap: cambiar de aplicación (RK-35) y mover proyectos de equipo (RK-36). Lo que vio en ia-local-piloto fue, por las fechas, la copia del kit en la rama `instalador-etapa-2` durante su revisión del 2026-10-23; no está escrito en ese proyecto.

## 2026-10-24 · MK-075

- Etapa 3 del instalador: ventana WPF con tema oscuro y seis pestañas, que diagnostica al abrir y ejecuta los pasos con el motor del núcleo. Antes, Felipe preguntó si un instalador afecta a las sesiones que usan el kit; la respuesta, en el chat, fue que no: ningún comando lo lee, no cambia reglas y escribe fuera del kit.

## 2026-10-24 · MK-074

- Etapa 2 del instalador completa: pasos 02 (Python con el gestor oficial, DK-025) y 03 (detección de aplicaciones), y módulo de detección que no ejecuta los accesos de `WindowsApps`. La solicitud de revisión 74 se integró antes. Felipe pasó la sesión al modelo más capaz con `/model opus`, que cambia también el predeterminado.

## 2026-10-21 · MK-073

- Etapa 2 del instalador, parcial: pasos 00, 01, 01b, 04 y 05 en `Codigo/Instalador_del_kit/`, con su suite de 12 casos en 5.1 y 7. Quedaron para el nivel más capaz el paso 02 (Python) y el 03 (aplicaciones). La etapa 1 se integró antes, en la solicitud de revisión 73.

## 2026-10-20 · MK-072

- Etapa 1 del instalador: los comandos y `instalar.py` pasaron a `Adaptadores/Comandos_del_kit/`; cada comando instalado lleva la versión del kit; `--versiones` y `--retirar-obsoletos` (RK-17 cerrada). Comandos reinstalados en Claude Code.

## 2026-10-20 · Revisión de los registros

- A pedido de Felipe se revisó que todo quedara registrado. Se actualizaron el título del estado vigente, la versión recomendada para los proyectos, lo no observado, los comandos instalados y la adopción propia; se añadió la entrada de MK-065 que faltaba en el registro de mejoras y se actualizó RK-28.

## 2026-10-20 · MK-071

- DK-024 corrige DK-023: Git y su hook siempre; GitHub CLI o GitLab CLI según la cuenta. Versión 3.3.2: GitHub como un servicio remoto entre otros.

## 2026-10-20 · DK-023

- Felipe decidió el lanzador, Git solo con cuenta de GitHub, tema oscuro y el hook donde haya Git.

## 2026-10-20 · Diseño del instalador

- Felipe propuso un instalador en PowerShell con pestaña de mantenimiento, tomando como patrón el de su proyecto ia-local-piloto. Diseño escrito para su revisión, en Opus.

## 2026-10-20 · MK-070

- Requisitos en tres niveles y primeros pasos en el manual, y primeros pasos de cada aplicación en el borrador de guías, por indicación de Felipe.

## 2026-10-20 · MK-069

- Instalador de los comandos para ChatGPT Codex y OpenCode y borrador de sus guías, por indicación de Felipe en DK-022.

## 2026-10-20 · MK-068

- Felipe aprobó la estructura del manual común. Versión 3.3.1 preparada para que la vea antes de integrarla.

## 2026-10-20 · DK-022

- Felipe definió el alcance del kit, agentes con acceso a archivos, y pidió un manual común con guías para Claude Code, ChatGPT Codex y OpenCode: DK-022 y RK-32.

## 2026-10-20 · MK-067

- Convención de nombres con el criterio de Felipe, DK-021. Felipe aprobó la 3.3.0 con tildes y ñ permitidas fuera de lo técnico, e indicó integrarla.

## 2026-10-18 · MK-066

- Tercer seguimiento del caso C-12: pertinencia de cada sección en informes a terceros, aprobado por Felipe en DK-020. Sin cambio de versión.

## 2026-10-18 · RK-30

- Felipe planteó que el criterio de tamaño de la memoria se fijó en una sesión extrema de la limpieza web. Anotado en el roadmap para observar, sin cambiar la regla.

## 2026-10-18 · MK-065

- Corrección: el estado vigente decía que ningún proyecto usuario había adoptado la 3.0.0. Web Tecno y Tu Punto la adoptaron el 2026-10-17 y la limpieza web declara la 3.1.0. Casos C-13 a C-15.

## 2026-10-18 · MK-064

- Felipe aprobó e indicó integrar la 3.2.0, y pidió `/kit-informe`: DK-019.

## 2026-10-18 · MK-063

- Segunda tanda de observaciones del caso C-12, con las prioridades de DK-018. Versión 3.2.0 preparada para que Felipe la vea antes de integrarla.

## 2026-10-18 · MK-062

- Felipe trajo seis observaciones de la intervención en el sitio del proyecto de limpieza web, caso C-12, y decidió prioridades y la forma del recorrido de incidentes: DK-017. Versión 3.1.0, MENOR, integrada dentro de la delegación DK-015.

## 2026-10-17 · MK-061

- Las decisiones del responsable pasan a un registro propio, `DECISIONES_KIT.md`, extraídas de esta historia, de la continuidad y de los casos. El estado vigente las enlaza en vez de resumirlas.
- La autorización del mantenimiento queda registrada como delegación, DK-015, con la lista de lo reservado.
- Las unidades sin cambio de versión se anotan en el changelog con una línea que enlaza su entrada del registro de mejoras.

## 2026-10-17 · MK-059 y MK-060

- Felipe trajo diez observaciones de su trabajo en Web Tu Punto de Inicio, escritas por él; caso C-11. De ellas salió la versión 3.0.0, preparada en MK-059.
- Felipe indicó integrarla después de verla, lo que aprobó el número MAYOR que exige la regla de numeración, y reinstalar los comandos. Pidió además adoptarla en el propio kit; Tu Punto la adopta él desde su ventana, y Web Tecno cuando lo reactive.
- MK-060: adopción en el mantenimiento. La memoria se separó en este archivo y un estado vigente breve.

## Corte vigente — 2026-10-14

- Versión: kit 2.7.0, nivel de modelo según la tarea, integrada el 2026-10-14 por indicación de Felipe después de verla. Módulo de migración 1.3.0 y perfiles de aplicación 0.6. Qué commit o solicitud de revisión corresponde a cada cosa se consulta en Git.
- Conducción: Claude, desde Claude Code en el equipo de Felipe, con acceso comprobado a archivos, Git y GitHub. Felipe es la autoridad humana. Codex y OpenCode no participan.
- Permisos vigentes: Felipe autorizó expresamente a Claude a hacer los cambios necesarios en el kit e integrarlos en la rama principal. No cubre escribir en proyectos usuarios desde el mantenimiento del kit: cada proyecto se trabaja en su propia sesión y con sus reglas.
- Decisiones vigentes de Felipe, del 2026-10-13: el kit sigue sirviendo para pegar en un chat que no lee archivos, con un solo bloque de reglas; el estado de un proyecto va en una línea de su archivo de reglas y en su memoria; no se prevé un traspaso con copia, y esa parte del módulo de migración queda en un anexo; los datos del proyecto de origen en el núcleo de Windows se dejan hasta que haya distribución. El mantenimiento del kit adoptó la 2.6.0, con la versión de su línea de estado referida al README.
- Qué se sabe por uso real: diez casos, en [casos reales](CASOS_DE_TRASPASO.md). Observados `/kit-recibir`, `/kit-adoptar`, `/kit-retomar` y `/kit-revisar`. No observados: `/kit-iniciar`, `/kit-pausar`, la bitácora de `/kit-cierre`, la versión 2.6.0 en un proyecto usuario y el inventario según Git dentro de un comando.
- Casos abiertos: ninguno de los tres que había. Contrastado en solo lectura el 2026-10-13: MultiAI registró la recepción aceptada y el cambio de conducción como excepción expresa a su regla, y sigue como antecedente; Web Tecno adoptó la 2.5.27 con su decisión WEB-D-041, sigue pausado y tiene su revisión integral; Web Tu Punto de Inicio tiene su `CLAUDE.md` de respaldo y comprobó la versión de la línea de comandos. Queda sin observar en Tu Punto la carga de reglas con el respaldo presente y la versión de la extensión del editor. Los tres declaran 2.5.27 o ninguna: ninguno ha adoptado la 2.6.0.
- Fuera del repositorio, en el equipo de Felipe: los comandos instalados en su carpeta personal de Claude Code; en `Proyectos IA` del escritorio, los accesos directos, `Actualizar accesos.cmd` y `Horas por proyecto.cmd`; los respaldos anteriores a Git, archivados en `Documents/Proyectos IA/_Archivo/KitUniversalInicioProyectosIA_Historico`.
- Qué sigue: recibir PhoenixChapterManager en su ventana, que será la primera prueba del inventario según Git; después PhoenixMultiAgentMethodology, de cuya recepción depende lo que Felipe decida sobre la línea de MultiAI. Los proyectos que declaran 2.5.27 pueden adoptar la 2.6.0 con `/kit-adoptar`, que solo exige añadir la línea de estado. Lo demás, en el [roadmap](ROADMAP_KIT.md).
- Decisión de Felipe del 2026-10-14, escrita por él: que el kit recomiende un nivel de modelo según la tarea, con la regla en el núcleo sin nombres de producto, una sola tabla con los nombres en el adaptador, aviso en cada comando, recomendaciones en el manual y una línea en el README; que se pruebe antes una recepción con el modelo intermedio; y que se reescriban en prosa el README y el manual. Pidió ver la tanda antes de integrarla. Al verla decidió que `/kit-cierre` pase al nivel intermedio, porque escribe el corte de la memoria y de eso depende la continuidad, y que el campo `model` no se aplique en ningún comando por ahora: RK-20 cerrada. Su configuración de usuario fija Opus 5.5 como modelo predeterminado.
- 2026-10-17 · MK-059, versión 3.0.0 preparada en su rama y pendiente de la aprobación de Felipe, que es obligatoria por ser MAYOR. Origen: sus diez observaciones del trabajo en Web Tu Punto de Inicio, escritas por él, caso C-11.
- Lectura para retomar: este corte, el roadmap y el resumen de los casos reales. Para el porqué: [continuidad](CONTINUIDAD_2026-10-13.md), [revisión integral](REVISION_INTEGRAL_2026-10-13.md) y el apartado siguiente.

## Unidades del 2026-10-13 · MK-047 a MK-057 (histórico)

Corte vigente tal como estaba el 2026-10-13 antes de reducirlo, por decisión de Felipe al adoptar la 2.6.0 en el mantenimiento. Sus viñetas se conservan sin cambios; las de versión, casos observados, casos abiertos, pendientes y lectura quedaron sustituidas por el corte de arriba.

- Versión: kit 2.6.0, módulo de migración 1.3.0 y perfiles de aplicación 0.6. Felipe indicó integrarla el 2026-10-13 después de verla. La versión anterior fue 2.5.27, con Migración 1.2.2 y criterios 0.5. Qué commit o solicitud de revisión corresponde a cada cosa se consulta en Git; desde este corte la memoria no copia esos identificadores.
- Conducción: Claude, desde Claude Code en el equipo de Felipe, con acceso comprobado a archivos, Git y GitHub. Felipe es la autoridad humana. Codex y OpenCode no participan en este corte.
- Permisos vigentes: Felipe autorizó expresamente a Claude a hacer los cambios necesarios en el kit e integrarlos en la rama principal. No cubre escribir en proyectos usuarios desde el mantenimiento del kit: cada proyecto se trabaja en su propia sesión y con sus reglas.
- Casos reales observados: dos recepciones con `/kit-recibir` (un antecedente detenido de 28 archivos y un proyecto pausado de 285) y una propuesta de adopción con `/kit-adoptar`, de 2.5.19 a 2.5.27. En ninguna se modificó el proyecto antes de la aceptación humana.
- Hecho en MK-047: la documentación vigente deja de copiar commits, solicitudes de revisión y fechas de integración; se quita la columna de último cambio de la tabla de módulos; CONTRIBUTING lo establece como regla y exige integrar antes de adoptar; `/kit-adoptar` comprueba la rama del kit. Motivo: un texto afirmó que una versión estaba integrada cuando no lo estaba, y una sesión de proyecto lo detectó al comprobarlo.
- Hecho en MK-048: el `CLAUDE.md` que importa `AGENTS.md` pasa de «solo si hace falta» a respaldo recomendado en todos los proyectos; perfil P-02 y comandos alineados. Felipe lo planteó como duda y dejó la decisión al criterio de Claude. Motivos: proyectos abiertos desde otra instalación, primera sesión tras actualizar y visibilidad en `/memory`.
- Hecho en MK-049: comando `/kit-revisar`, a propuesta de Felipe. La recepción lee lo mínimo para no romper nada; para conducir hace falta leer completo lo vigente y dejarlo escrito. El comando lo hace por partes, escribe una revisión en el proyecto y no corrige ni reescribe la memoria. Observado el mismo día sobre este repositorio: caso C-07.
- Tercer y cuarto caso real, 2026-10-13: recepción de un proyecto pausado de 351 archivos sin versión del kit, y retoma de otro. Hallazgo del primero: los dos archivos de entrada no mencionaban la pausa, que constaba solo en memoria y README. Hallazgo repetido del segundo: cada cambio de estado obliga a editar una docena de documentos porque el proyecto repite su estado en todos.
- Hecho en MK-050, a pedido de Felipe, que quiere saber cuántas horas dedica a cada proyecto: `tiempo_por_proyecto.py` calcula el tiempo activo por proyecto desde los registros de sesión de Claude Code, y `/kit-cierre` anota cada sesión en una bitácora del proyecto. Las rutas de su equipo quedan fuera del kit, en un `.cmd` de su carpeta de accesos. Estimar cuánto tomará un proyecto nuevo requiere acumular historia; no hay base todavía.
- Hecho en MK-051, a pedido de Felipe: los casos reales quedan registrados en [CASOS_DE_TRASPASO.md](CASOS_DE_TRASPASO.md) y las mejoras pendientes en [ROADMAP_KIT.md](ROADMAP_KIT.md); hasta ahora estaban repartidas entre este corte, el registro y las conversaciones. Tres mejoras de comandos aplicadas en la misma unidad: adopción sin versión declarada, búsqueda de reglas de primera recepción y estado en los archivos que se cargan en cada sesión.
- Hecho en MK-052: el repositorio del kit tiene su propia entrada, `AGENTS.md` y `CLAUDE.md` en la raíz, con las reglas de mantenimiento. Hasta ahora una sesión abierta sobre esta carpeta no cargaba ninguna regla, y el mantenimiento se había conducido desde una conversación abierta en otra carpeta, cuya memoria automática no se ve desde aquí.
- Fuera del kit, en el equipo de Felipe: los comandos instalados en su carpeta personal de Claude Code y, en `Proyectos IA` de su escritorio, los accesos directos por proyecto, `Actualizar accesos.cmd` y `Horas por proyecto.cmd`.
- Casos abiertos al cerrar este corte: respuesta de Felipe al informe de recepción de MultiAI; aceptación de la propuesta de adopción en Web Tecno; `CLAUDE.md` de respaldo y versión comprobada en Web Tu Punto de Inicio, pedidos en su sesión.
- Hecho en MK-053, a pedido de Felipe, que cerrará la conversación inicial y abrirá la siguiente sobre esta carpeta: [CONTINUIDAD_2026-10-13.md](CONTINUIDAD_2026-10-13.md) lleva a los archivos lo que solo estaba en esa conversación. Incluye una declaración que importa: el mantenedor leyó alrededor de un tercio del kit; el diagnóstico y los cambios se hicieron sin haber leído los componentes 02, 03 y 04, los métodos transversales, cinco módulos ni el manual.
- 2026-10-13 · Revisión integral hecha con `/kit-revisar`: [REVISION_INTEGRAL_2026-10-13.md](REVISION_INTEGRAL_2026-10-13.md). Lectura completa de lo vigente, sin corregir nada. Precisa el documento de continuidad: la duplicación está medida, con un bloque de catorce reglas copiado seis veces; el problema está en la capa de conducción y en el módulo de migración; los métodos y módulos de dominio, una cuarta parte del kit, están sanos.
- Decisiones de Felipe del 2026-10-13 sobre las siete preguntas de la revisión, escritas por él en la conversación del kit: (1) el kit sigue sirviendo para pegar en un chat que no lee archivos, pero con un solo bloque completo y no seis; (2) acepta la línea de estado en `AGENTS.md`; (3) no prevé un traspaso con copia: esa parte del módulo de migración pasa a anexo, sin borrarla; (4) archivar `Historico/` fuera de la carpeta del kit sin borrarlo, y borrar `temp/` y la carpeta vacía; (5) los datos del proyecto de origen en el núcleo de Windows se dejan hasta que haya distribución; (6) autoriza el lote de correcciones chicas, incluida la exclusión de entornos en el inventario; (7) autoriza preparar la versión nueva y quiere verla antes de integrarla.
- Hecho en MK-054: lote de correcciones chicas sin cambio de versión, roadmap reescrito con esas decisiones y caso C-07 anotado. Fuera de Git: `Historico/` archivado, con sus 792 archivos, en `Documents/Proyectos IA/_Archivo/KitUniversalInicioProyectosIA_Historico`; `temp/` enviado a la papelera de reciclaje; carpeta vacía de los métodos borrada.
- Hecho en MK-055, versión 2.6.0: un solo bloque de reglas en el componente 05; línea de estado en el archivo de reglas; adopción sin secciones acumuladas; traspasos fuera del núcleo y del manual; módulo de migración con ruta corta y anexo; perfiles de aplicación junto a los adaptadores. Ninguna regla cambia de sentido. No observado en uso. Comandos reinstalados en el equipo de Felipe tras integrarla.
- Los proyectos que declaran 2.5.27 pueden adoptar la 2.6.0 con `/kit-adoptar`, que solo exige añadir la línea de estado.
- Hecho en MK-056, a pedido de Felipe antes de recibir PhoenixChapterManager: el inventario acepta `--segun-git` y `/kit-recibir` y `/kit-revisar` la usan. Probado en solo lectura sobre ese proyecto: 59 archivos inventariados en lugar de 17 GB. Su recepción queda como siguiente caso, en su propia ventana.
- Hecho en MK-057, 2026-10-13: el mantenimiento del kit adopta el kit 2.6.0 con `/kit-adoptar`, por decisión de Felipe escrita en la conversación. Aplicado en `AGENTS.md`: línea de estado, que por excepción aceptada remite la versión al README en vez de escribir el número; reglas del bloque del componente 05; el dato se escribe en dos lugares; lecturas de cada sesión reducidas a este corte, el roadmap y los casos. No adoptado, con motivo: `INICIO_PROYECTO.md`, porque «Inicio de cada sesión» cumple esa función, y la plantilla breve 11, porque las reglas de mantenimiento son propias. Aceptado y pendiente de escribir: reducir este corte y pasar las unidades del día a un apartado histórico, después de que Felipe vea el texto.
- Pendientes: los del roadmap. Siguiente caso propuesto: recibir PhoenixMultiAgentMethodology.
- Lectura para retomar: este corte, el roadmap y el resumen de los casos reales; el documento de continuidad y la revisión integral, para el porqué. Los apartados siguientes son históricos y conservan sus identificadores.

## Cortes anteriores — 2026-10-12 · MK-043 a MK-046 (histórico)

Unidad MK-046: kit 2.5.27, en la rama `adaptacion-claude-code-2.5.27`, que contiene también MK-045; detalle en el último apartado. Unidad MK-045: kit 2.5.26 y Migración 1.2.2, en la rama `herramienta-y-recorrido-2.5.26`. La integración se comprueba en Git y en su solicitud de revisión, no en esta prosa. Antecedente: main dcedef1 (PR33, cierre de MK-044) y 23190b2 (PR32 MERGED, MK-044: registro del recorrido de la prueba de continuidad, sin cambio de versión). Kit 2.5.25 publicado e integrado por PR30, corte bd537218d0e814f418338ff0634b57ad1d0db3d9, 2026-10-12T21:34:37Z; Migración 1.2.1 y criterios 0.5 conservados. Base main 231cdb321c0d5258b29b100a096244f6212d8869 (PR29); rama consolidacion-claude-2.5.25 integrada y registro posterior registro-integracion-2.5.25. Antecedente metodológico 2.5.24 por PR27/28. Sin tag/release ni adopción automática en consumidores.

## Encargo, turnos y permisos

Felipe autoriza «hazlo» para cerrar/versionar/publicar la unidad de Claude y mantener su conducción posterior. Codex concluye este turno acotado de revisión, conciliación y Git mediante el registro final. Claude conserva la conducción y queda responsable de la siguiente unidad; relee este corte y registra su turno antes de editar. No mantener escrituras concurrentes. Git/GitHub funcionan desde Codex; Claude declara falta de acceso en su sesión, no se presupone reparada por la capacidad de otro participante.

Permiso persistente del mismo kit para commits, PR/publicación e integración main; no permiso para distribución pública, secretos, reescritura de Git, modificación de consumidores, migración o retoma de negocio. Tu Punto conserva pausa. Big Pickle es ayuda opcional, no dependencia ni decisión pendiente de cada entrega. PMAM sigue como referencia acotada de colaboración, sin adopción formal o ejecución de su operación.

## Recorrido y fuentes

Leer esta MP, [relevo](RELEVO_MANTENIMIENTO_KIT.md), README, CONTRIBUTING, cambios 2.5.25 y MK-042/043 en REGISTRO_MEJORAS_KIT. Fuentes originales externas: informe/revisión de Claude y encargo opcional en la carpeta de revisión declarada en el relevo, solo lectura desde este mantenimiento. Archivos del kit prevalecen sobre resúmenes de actividad; instrucción humana vigente prevalece dentro de su alcance. La MP anterior de Claude y los archivos recibidos se preservan íntegros en Historico/ANTES_CONSOLIDACION_CLAUDE_2_5_25_2026-10-12 con SHA-256; Git conserva la base publicada. No borrar las incidencias de persistencia ni atribuciones inciertas.

## Resultados de esta unidad

Correcciones de Claude recibidas en 12 archivos: R-01 en 00/01/05/08, R-02 neutralización en 00/01/02, R-05 definición no bloqueante en 05/anotación 03, R-07 editorial delimitado y R-06 ordenación del changelog. MP/registro sí persistidos al corte recibido. R-04 matizado, sin contradicción demostrada ni modificación. R-03 conserva antecedentes; no requiere decidir distribución futura para cerrar esta unidad.

Codex revisa diferencias/cobertura y concilia referencias, versión e instrucciones de retoma. El cambio del núcleo exige versión 2.5.25; la ordenación del changelog por sí sola es editorial. Las referencias de módulos sin versión propia remiten al kit nuevo; versión del módulo Migración y criterios no cambian. El relevo identifica la unidad inicial como antecedente tratado y remite al corte actual para evitar repetirla.

## Comprobación y publicación

Controles finales: 60 Markdown, 279 destinos locales presentes, UTF-8 y bloques/saltos correctos, 18 originales recibidos SHA-256 íntegros, reglas de contraste en bloques 00/01/05 y neutralidad 00/01/02 comprobadas. Definición no bloqueante y etapa 0 según información contrastadas; cada párrafo previo del CHANGELOG sigue presente tras normalizar espacios/posición. Diferencias sin errores de espacio; revisión selectiva de cambios afectados, no auditoría exhaustiva de la biblioteca. Seis filas Git conciliadas tras commit 22dc581. PR30 MERGED comprobado y main sincronizado; registro posterior conserva su resultado en Git. No se probó eficacia con otra IA ni recepción/transferencia/continuidad del proyecto migrado. Preparado, comprobado, publicado y aceptado siguen distintos.

## Próxima unidad de Claude

Leer este corte y la publicación real, comprobar cambios del kit y acceso propio. Contrastar pendientes R-08, A-01–A-04 y M-01–M-03 por necesidad/efecto antes de modificar; resolver los defectos pertinentes y conservar mejoras opcionales como propuestas, sin completar toda la biblioteca por rutina. Revalidación de perfiles por disparadores ya presentes, no caducidad inventada. R-03 solo cambia con finalidad/audiencia/datos concretos y decisión aplicable; no anonimizar/reabrir distribución como requisito rutinario.

La prueba del flujo completo permanece pendiente: requiere objeto, originales, permisos del receptor y acceso efectivos, criterios y evidencia observada. No iniciar transferencia ni declarar listo el paquete de Migración IA desde esta publicación. Disponibilidad de Codex/Big Pickle no condiciona análisis autorizado; si se encarga revisión independiente específica, registrar evidencia o pendiente sin simularla.

Tabla Git conciliada tras commit 22dc5819e0c049c4a49b6740a5c1cddf897c352f: seis carpetas contrastadas; Migración 1.2.1 tiene revisión de referencias 22dc581, otros cinco módulos mantienen f6eb441/2026-10-10 y remiten al kit 2.5.25. Publicación metodológica comprobada por PR30.

## Entrega y criterio de continuación

PR30 revisado OPEN/MERGEABLE/CLEAN con 18 archivos y sin checks automáticos configurados. MERGED comprobado; commits 22dc581 (consolidación) y904325b (tabla). Preparación/persistencia de Claude y publicación de Codex quedan separadas, sin atribuir Git o pruebas no realizadas a Claude. Cuatro originales de este registro íntegros; total 22 entre consolidación y publicación. El registro posterior se integra por revisión propia, identificable en Git. No quedan cambios de esta unidad pendientes de commit al finalizar la integración.

Turno de Codex concluido al entregar. Claude continúa desde este corte, sin reimplementar R-01/02/05/06 ni repetir publicación. R-04 matizado y R-03 condicionado, no bloqueantes. No pedir decidir distribución pública por rutina. Siguiente acción: contrastar los pendientes pertinentes del informe con fuentes, priorizar por efecto y mantener mejoras opcionales como propuestas. Prueba real del flujo y aceptación conservan condiciones propias; no se declara lista o migrada la colección de proyectos. No mensaje enviado al otro chat ni activación de Big Pickle.

## Turno de Claude · preparación de la prueba de continuidad (2026-10-12)

- Relectura del corte MK-043 antes de editar: kit 2.5.25 publicado, PR30 MERGED y main 22dc581/904325b según el corte. Esta sesión de Claude no comprueba Git ni GitHub; no se presupone acceso ni estado remoto desde aquí.
- Bloqueantes de la prueba en el kit: ninguno identificado en esta pasada. Los pendientes R-08, A-01 a A-04 y M-01 a M-03 no bloquean la prueba y quedan como propuestas, sin cambios en esta unidad.
- Prueba sobre MultiAI-Work-Methodology (Migración IA): origen real `ChatGPT/MultiAI-Work-Methodology`, 28 archivos inventariados. El verificador del proyecto cubre 27 (26 de paquete y fuentes más su manifiesto); `TRASPASO_TOTAL_IA.md` queda fuera de esa cobertura sin tratamiento decidido. Verificador del proyecto en snapshot: MIGRACION_OK, 16 fuentes, huellas de manifiesto coincidentes. Las 13 fuentes de la entrada R004 coinciden en tamaño y SHA-256 con el origen, pero no bastan: el propio proyecto exige 27 archivos. `TRASPASO_TOTAL_IA.md` es duplicado byte a byte de `MIGRACION_IA/FUENTES_INTEGRAS.md` (mismo SHA-256), pero no se excluye por obligación: su tratamiento se decide en la sesión de migración íntegra.
- Detalle y tratamiento de archivos: `PREPARACION_PRUEBA_CONTINUIDAD_MULTIAI.md` y `inventario.tsv` (fuera del kit; no versionados en el kit). La entrada R004 se corrige en Migración IA, no aquí.
- Estado de la prueba: preparación hecha. Copia no ejecutada. Sesión receptora no observada. Aceptación humana pendiente. Sin escrituras en Migración IA, en el origen ni en el destino `Claude\Piloto_MultiAI`.
- Siguiente acción ejecutable: esperar la autorización de copia (una solicitud concreta: origen, destino, 28 archivos, verificación por SHA-256 y verificador, sin adaptación ni Git). Tras autorizarla: copiar, comprobar y registrar aquí el resultado.
- Decisión humana imprescindible: autorizar el alcance íntegro de 28 archivos, con tratamiento de `TRASPASO_TOTAL_IA.md` en la sesión de migración. Si se mantienen las 13 fuentes, el verificador del proyecto fallará y ese límite debe declararse.

## Turno de Claude · recorrido del kit para la prueba (2026-10-12)

- Base: main 1386ee9 (PR31 MERGED; kit 2.5.25). Lectura del módulo de migración v1.2.1 (README íntegro en secuencia, responsabilidades, permisos, copia y continuidad), del iniciador INICIADOR_TRASPASO.md (íntegro) y de los enlaces de la ruta: 21 archivos, 0 enlaces relativos rotos.
- Separación de responsabilidades que el kit ya define y que se comprueba en la ruta: mantenimiento del kit (este registro, Claude); coordinación de la migración (preparación de entrada, control y MP propia del coordinador; Migración IA); recepción (sesión nueva, lee solo la entrada y fuentes permitidas, declara acceso y no hereda comprensión ni permisos del preparador).
- Etapas comprobadas documentalmente: adopción de reglas (iniciador, pasos 1–8), inventario completo con tratamiento por archivo, preparación de la entrada, contraste de alcance, copia con permiso humano, comprobación de integridad y verificador, recepción y continuidad desde archivos. Cada etapa del módulo declara siguiente acción y condición.
- Hallazgo de la prueba: la discrepancia de alcance (13 fuentes frente a 27 archivos exigidos por el verificador del proyecto) está prevista por el módulo («no reutilizar selección anterior», «exclusiones con motivo»). El fallo está en la entrada de coordinación de Migración IA, no en el kit. Por tanto no se corrige el kit.
- Defectos bloqueantes del kit para este recorrido: ninguno identificado. Mejora opcional registrada como pendiente: el módulo es extenso (README ≈69 KB, iniciador ≈27 KB) y exige leer en su totalidad varios documentos; una sesión nueva puede necesitar varias lecturas por tramos. No se simplifica en este turno.
- Prueba: preparación documental hecha; copia no ejecutada (autorización humana pendiente); recepción en sesión nueva no observada; aceptación pendiente. Esta sesión no acredita ninguna de esas fases.
- Siguiente acción ejecutable: esperar la autorización de copia de Migración IA y la corrección de su entrada R004 (responsabilidad del coordinador). Mientras, no cambiar el kit.
- Decisión humana imprescindible: solo la autorización de copia (28 archivos, incluido el tratamiento de `TRASPASO_TOTAL_IA.md`) y la decisión sobre la entrada R004.
- Entregable de inicio para una sesión nueva: `03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/INICIADOR_TRASPASO.md`. Mensaje mínimo: «Lee íntegramente el iniciador de traspaso del kit en [RUTA] y aplica sus instrucciones para comenzar el diagnóstico en [CARPETA], en solo lectura.»

## Cierre del mantenimiento (2026-10-12)

- Publicación comprobada: PR32 MERGED, merge commit 23190b2 en main; la MP publicada coincide con la copia de trabajo.
- Cobertura del verificador: 27 de 28 archivos. El restante (`TRASPASO_TOTAL_IA.md`) no se trata como excluido por obligación.
- Transferencia no ejecutada. Migración IA y su entrada R004 no modificadas desde esta sesión.
- Próxima sesión de migración: recorrido íntegro sobre los 28 archivos, con autorizaciones humanas de copia y destino; el kit no cambia por esta prueba.
- Mantenimiento del kit: sin pendientes bloqueantes. Mejora opcional pendiente: extensión del módulo de migración.

## Turno de Claude · MK-045 · herramienta, recorrido de lectura e iniciador (2026-10-12)

- Sesión: Claude Code en el equipo de Felipe, con acceso comprobado a los archivos, a Git y a GitHub. Antes de editar: main local sincronizado con origin en dcedef1; el único cambio local previo era idéntico a lo ya publicado.
- Autoridad: Felipe pidió una opinión sobre el kit, acordó el orden propuesto (herramienta, registros fuera del recorrido de lectura, limpieza acotada del iniciador de traspaso, en rama con solicitud de revisión como 2.5.26) y lo habilitó con «hazlo». La integración en main no se ejecutó en este turno y queda a su indicación.
- Hecho: herramienta opcional en `04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/`; esta memoria, el relevo y el registro movidos a `Mantenimiento/` con sus enlaces ajustados; lectura del CHANGELOG acotada en 00, 01, método común e iniciador de traspaso; iniciador de traspaso con un único procedimiento de ocho pasos y sin el párrafo repetido. README, manual, módulo, criterios, índice de recursos y CHANGELOG conciliados.
- Hallazgos del informe que esto trata: A-01 (lectura del CHANGELOG) y A-04 (dos procedimientos). M-03 queda tratado solo en parte: los registros de mantenimiento salen de la raíz, pero el CHANGELOG conserva su contenido operativo. M-01 y M-02 siguen abiertos por decisión: se recortan después de un traspaso real.
- Comprobado: 9 pruebas de la herramienta (8 correctas; la de enlaces simbólicos se omite porque Windows no permitió crearlos); 61 Markdown, 288 destinos locales sin roturas, bloques equilibrados, sin BOM; sin referencias activas a 2.5.25 o 1.2.1 fuera de antecedentes. Ejecución de solo lectura sobre el origen de MultiAI: 28 archivos inventariados, coincide con el conteo anterior. Comparado con `Piloto_MultiAI`: 13 idénticos, 15 solo en el origen y 3 solo en el destino (los tres documentos de recepción). El inventario de esa ejecución quedó fuera del kit y de ambos proyectos.
- No hecho: copia, recepción, aceptación ni escritura en proyectos consumidores o en Migración IA. No se probó el iniciador nuevo con otra IA.
- Ampliación de la misma unidad, por indicación de Felipe de alinear el kit con Claude Code para los proyectos futuros: el componente 05 define el archivo de entrada por aplicación, el checklist 07 lo comprueba y el perfil P-02 queda revalidado contra la documentación oficial (consulta 2026-10-12) con su adaptador `CLAUDE.md` de importación. Va en la misma rama y solicitud de revisión, que seguía sin integrar.
- Corrección de lo dicho antes en la conversación: Claude Code sí lee `AGENTS.md` directamente desde la versión 2.1.277, salvo que exista un `CLAUDE.md` en la carpeta o en alguna superior. Por eso se descarta colocar un `CLAUDE.md` índice en la carpeta que contiene los proyectos: desactivaría esa lectura en todos.
- Observado en este equipo: `claude --version` informa 2.1.243, anterior a 2.1.277, y no hay `CLAUDE.md` en las carpetas superiores a los proyectos. La versión de la extensión del editor no se comprobó. Con ese dato, cada proyecto necesita el adaptador mientras no se actualice la aplicación. No se creó ningún `CLAUDE.md` en proyectos consumidores.
- Efecto fuera del kit: los documentos de `Claude/Revision Kit Universal IA` nombran los tres registros en la raíz; son antecedentes fechados y no se modifican.
- Siguiente acción propuesta: traspaso real de MultiAI con los 28 archivos, usando la herramienta para el inventario con tratamiento y el contraste final. Requiere que Felipe autorice la copia y el destino, y que decida el tratamiento de `TRASPASO_TOTAL_IA.md`. Después, con lo observado, deduplicar reglas y dividir el módulo de migración.

## Turno de Claude · MK-046 · reglas breves y adaptador para Claude Code (2026-10-12)

- Autoridad: tras conversar qué más convenía adaptar para trabajar con Claude Code, Felipe indicó «iniciemos los ajustes». La solicitud de revisión de MK-045 seguía abierta: la aplicación impidió a Claude integrarla por sí mismo, y la integración queda en manos de Felipe.
- Hecho en el kit: plantilla 11 con las reglas del componente 05 resumidas; adaptador en `04_Recursos_Reutilizables/Adaptadores/Claude_Code/` con seis comandos, instalador y regla de bloqueo para pausas; frase neutral en el componente 08 sobre el refuerzo técnico; perfil P-02 con lo observado; índices, manual y versiones conciliados.
- Hecho fuera del kit, en el equipo de Felipe: línea de comandos de Claude Code actualizada de 2.1.243 a 2.1.296, con lo que `AGENTS.md` carga directamente; la extensión del editor ya estaba en 2.1.296. Comandos del kit instalados en su carpeta personal de skills.
- Observado en carpetas sintéticas, sesiones no interactivas: carga directa de `AGENTS.md` (no en la primera sesión tras actualizar, sí desde la segunda), carga por importación desde `CLAUDE.md` y rechazo de escritura con la regla de pausa.
- Con esto, los proyectos que ya tienen `AGENTS.md` no necesitan `CLAUDE.md` en este equipo. Sigue descartado un `CLAUDE.md` en la carpeta que contiene los proyectos.
- No hecho: ningún comando usado todavía en sesión interactiva sobre un proyecto real; ningún archivo escrito en proyectos consumidores. M-01 y M-02 siguen abiertos: la plantilla breve es un derivado del componente 05, no su deduplicación.
- Siguiente acción propuesta: abrir Claude Code en la carpeta de MultiAI y ejecutar `/kit-recibir`. Es la primera prueba real del recorrido y de los comandos.
- Primeros resultados de esa prueba, informados por Felipe: en la extensión de VS Code las reglas de `AGENTS.md` estaban cargadas, pero `/memory` no las listó; el perfil P-02 y el adaptador se corrigieron para comprobar la carga preguntando por las reglas. El paso de recepción comenzó bien.
- Brecha detectada por una pregunta de Felipe: recibir un proyecto no lo hace adoptar el kit, y `/kit-adoptar` se detenía si el proyecto ya tenía entrada propia. Se amplió para cubrir tres casos: sin entrada, con entrada propia sin referencia al kit y con versión anterior. `/kit-recibir` ahora informa la versión declarada y propone la adopción como paso aparte.
- Dato de los consumidores, solo lectura: de los proyectos de la carpeta, declaran versión del kit Web Tu Punto de Inicio (2.5.19), Informe Qbb y PhoenixChapterManager (2.5.26, adoptados durante esta jornada desde otra aplicación). Los demás tienen entrada y reglas propias, anteriores al kit.
- Regla pedida por Felipe y añadida al adaptador: todo proyecto, nuevo o antiguo, tiene un acceso directo que abre VS Code en su carpeta. `accesos_directos.ps1` los genera; las rutas y exclusiones de su equipo quedan fuera del kit, en un `.cmd` de su carpeta de accesos del escritorio. Generados 19 accesos; la primera ejecución real descubrió un fallo de normalización de ruta, corregido y cubierto con una prueba de regresión manual.
- Primer caso real completo de `/kit-recibir`, sobre MultiAI-Work-Methodology, en sesión interactiva nueva de Claude Code con la extensión de VS Code: informe entregado sin escribir en el proyecto. Comprobado después con la herramienta de inventario: 28 archivos idénticos al corte previo a la prueba. El informe citó archivo y sección, detectó la detención del proyecto y siete contradicciones; dos de sus hallazgos coinciden con registros anteriores e independientes. Aceptación humana del informe: pendiente al escribir esta nota.
- Tres correcciones derivadas de ese caso: el comando no prohibía ejecutar scripts del proyecto y la sesión ejecutó su verificador, que no escribe; el registro del cambio de conducción era incondicional y el proyecto tenía una regla propia que lo condicionaba; la salida de las herramientas Python dañaba los acentos al redirigirse. Las tres están aplicadas.
- Límite: un solo caso, proyecto pequeño y detenido. No basta para recortar el módulo de migración; se necesitan más recepciones.
- Segundo caso real de `/kit-recibir`, 2026-10-13, sobre un proyecto pausado de 285 archivos que declara kit 2.5.19, con el comando ya corregido: no ejecutó el script del proyecto y declaró qué lee y escribe; informó la versión del kit; reconoció la pausa con su fuente; presentó tres formas de registrar la conducción. Sin archivos modificados en el proyecto. Ajuste derivado: la prohibición de ejecutar programas era tan amplia que la sesión no comprobó `claude --version`; ahora se permiten las consultas que solo leen el entorno.
