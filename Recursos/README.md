# Recursos reutilizables

Referencia ejecutable seleccionable: [núcleo recuperable Windows](Codigo/Nucleo_Recuperable_Windows/README.md), con código, pruebas, verificador local y procedencia incluidos. No copiar automáticamente a todos los proyectos.

Herramientas opcionales multiplataforma. Sus interfaces usan la biblioteca estándar de Python; PDF y transcripción pueden requerir componentes externos, descritos en sus guías:

- [Inventario y verificación para traspasos](Codigo/Inventario_y_Verificacion/README.md): solo lee las carpetas indicadas y escribe el inventario donde se le pida.
- [Verificador y reconocimiento de proyecto](Codigo/Verificador_de_proyecto/README.md): comprueban sin IA y solo en lectura la línea de estado, el tamaño de la memoria y de los registros, los secretos y los enlaces, y generan el informe previo con que se empieza a adoptar, recibir o revisar un proyecto.
- [Herramientas de sesión](Codigo/Herramientas_de_sesion/README.md): hacen en código lo mecánico de abrir y cerrar una sesión y de los registros: la lectura del estado para retomar, la detección de un proyecto movido, la línea de la bitácora con la hora real, la verificación del cierre y la división de un registro grande en índice y tramos con comprobación.
- [Mover un proyecto de carpeta](Codigo/Mover_proyecto/README.md): reescribe por código las rutas absolutas escritas en sus archivos; y reordena archivos dentro de un proyecto desde una tabla de movimientos, corrigiendo los enlaces sin dejar ninguno roto (`mover_archivos.py`).
- [Pruebas por alcance](Codigo/Pruebas_por_alcance/README.md): dice qué pruebas de un proyecto protegen lo que cambió y las corre, según un `pruebas.json` que el proyecto declara.
- [Revisión automática de redacción](Codigo/Revision_de_Redaccion/README.md): señala repeticiones y oraciones largas sin modificar nada.
- [Verificación de citas](Codigo/Verificacion_de_citas/README.md): comprueba, sin red, que las citas de una investigación aparezcan en sus fuentes ya descargadas a archivos.
- [Índices de carpeta](Codigo/Indices_de_carpeta/README.md): contrasta cada `INDICE.md` con su carpeta (archivos sin fila, enlaces rotos, descripciones vencidas, carpetas vacías) y arma el mapa total de la documentación para reorganizarla; la retoma y el cierre lo avisan solos.
- [Transcripción de audio y video](Codigo/Transcripcion/README.md): pasa notas de voz, audios y videos a texto en el equipo, sin enviarlos a ningún servicio; es la única de estas herramientas con un motor externo (faster-whisper), que se instala aparte, una vez, en un entorno propio fuera de los proyectos. No toca los originales y marca los tramos dudosos.
- [Generador de informes en PDF](Codigo/Generador_PDF/README.md): de Markdown a HTML y PDF con Chrome o Edge; PyMuPDF permite revisar el PDF y Pillow prepara capturas. Incluye un tema visual opcional (portada, cifras, cajas de color y gráficos).

Adaptadores: los [comandos del kit](Adaptadores/Comandos_del_kit/README.md), comunes a Claude Code, ChatGPT Codex y OpenCode, para iniciar, adoptar, recibir, revisar, retomar, pausar, reactivar, redactar documentos para personas, preparar informes, reordenar archivos, transcribir audios y cerrar sesión, con su instalador; el [adaptador de ChatGPT Codex](Adaptadores/Codex/README.md), con identidad de sesión, consumo y ganchos opcionales; y lo propio de [Claude Code](Adaptadores/Claude_Code/README.md): un bloqueo de escritura para proyectos pausados, accesos directos y horas por proyecto. Los [perfiles de aplicación](Adaptadores/PERFILES_DE_APLICACION.md) dicen qué archivo carga cada una por sí sola. Lo específico de una aplicación vive aquí; las reglas siguen en el núcleo. En Windows, el [instalador del kit](Codigo/Instalador_del_kit/README.md) los instala y los mantiene desde una ventana.

Aquí se conservan [plantillas vacías](Plantillas/README.md), para copiar únicamente cuando respondan a una necesidad y dentro del alcance autorizado. No completar recursos maestros con datos de proyectos.

Las fichas incluyen investigación, contraste, diagramas, prototipos, contenidos y evaluación de productos, configuraciones, presupuestos y aceptación. Los diagramas se registran mediante la ficha de mapas; los prompts están incluidos en el método general y en el núcleo de inicio. No se crean copias ni carpetas vacías para ellos.
