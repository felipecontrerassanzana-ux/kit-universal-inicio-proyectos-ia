"""Genera los diagramas del README y de la arquitectura del kit, cada uno en dos versiones, para tema claro y oscuro.

Las dos versiones de cada diagrama salen de la misma plantilla, así que no se desalinean:
un cambio de texto o de posición se hace aquí y se vuelven a generar. Los colores son los
de GitHub (Primer), para que el diagrama continúe la página en cada tema. Sin dependencias.

    python generar_diagramas.py
"""
from pathlib import Path
from string import Template

CARPETA = Path(__file__).resolve().parent

PALETAS = {
    "claro": {
        "fondo": "#f6f8fa", "borde_fondo": "#d0d7de",
        "caja": "#ffffff", "borde_caja": "#d0d7de", "borde_paso": "#8c959f",
        "texto": "#1f2328", "texto_suave": "#59636e", "rotulo": "#59636e",
        "flecha": "#8c959f",
        "acento": "#0969da", "acento_texto": "#0969da",
        "carpeta": "#ddf4ff", "carpeta_titulo": "#0a3069", "carpeta_texto": "#0550ae",
    },
    "oscuro": {
        "fondo": "#161b22", "borde_fondo": "#30363d",
        "caja": "#0d1117", "borde_caja": "#30363d", "borde_paso": "#6e7681",
        "texto": "#e6edf3", "texto_suave": "#9198a1", "rotulo": "#9198a1",
        "flecha": "#6e7681",
        "acento": "#4493f8", "acento_texto": "#58a6ff",
        "carpeta": "#0c2d6b", "carpeta_titulo": "#cae8ff", "carpeta_texto": "#79c0ff",
    },
}

MARCADORES = """  <defs>
    <marker id="gris" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="$flecha"/>
    </marker>
    <marker id="acento" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="$acento"/>
    </marker>
  </defs>"""

CICLO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 320" width="912" height="320" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Ciclo de trabajo con el kit</title>
  <desc id="desc">Un proyecto entra al kit una sola vez: si es nuevo con /kit-iniciar, si ya existe con /kit-adoptar y si viene de otra IA con /kit-recibir, luego /kit-adoptar y /kit-revisar. Eso crea los documentos en la carpeta del proyecto. Después, cada sesión retoma leyendo la carpeta, trabaja y cierra escribiendo en ella, y Git guarda una versión de cada trabajo terminado y de cada cierre; la sesión siguiente empieza en una conversación nueva.</desc>
$marcadores

  <rect x="0.5" y="0.5" width="911" height="319" rx="16" fill="$fondo" stroke="$borde_fondo"/>

  <g transform="translate(16,16)" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">

    <!-- Entrar al kit, una sola vez -->
    <text x="12" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">UNA SOLA VEZ</text>
    <rect x="0" y="26" width="290" height="252" rx="14" fill="none" stroke="$borde_caja" stroke-width="1.5" stroke-dasharray="6 5"/>

    <rect x="16" y="42" width="258" height="50" rx="10" fill="$caja" stroke="$borde_caja" stroke-width="1.2"/>
    <text x="32" y="63" font-size="14" font-weight="600" fill="$texto">Proyecto nuevo</text>
    <text x="32" y="82" font-size="12" fill="$texto_suave" font-family="Consolas, Menlo, monospace">/kit-iniciar</text>

    <rect x="16" y="102" width="258" height="50" rx="10" fill="$caja" stroke="$borde_caja" stroke-width="1.2"/>
    <text x="32" y="123" font-size="14" font-weight="600" fill="$texto">Proyecto existente</text>
    <text x="32" y="142" font-size="12" fill="$texto_suave" font-family="Consolas, Menlo, monospace">/kit-adoptar</text>

    <rect x="16" y="162" width="258" height="68" rx="10" fill="$caja" stroke="$borde_caja" stroke-width="1.2"/>
    <text x="32" y="183" font-size="14" font-weight="600" fill="$texto">Viene de otra IA</text>
    <text x="32" y="202" font-size="12" fill="$texto_suave" font-family="Consolas, Menlo, monospace">/kit-recibir → /kit-adoptar</text>
    <text x="32" y="219" font-size="12" fill="$texto_suave" font-family="Consolas, Menlo, monospace">→ /kit-revisar</text>

    <text x="145" y="258" font-size="12.5" font-style="italic" fill="$texto_suave" text-anchor="middle">la IA propone · tú apruebas</text>

    <!-- De la entrada a la carpeta -->
    <line x1="290" y1="226" x2="382" y2="226" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="336" y="204" font-size="11" fill="$acento_texto" text-anchor="middle">crea los</text>
    <text x="336" y="217" font-size="11" fill="$acento_texto" text-anchor="middle">documentos</text>

    <!-- Cada sesión -->
    <text x="386" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">EN CADA SESIÓN</text>

    <path d="M818,58 V42 H451 V54" fill="none" stroke="$flecha" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#gris)"/>
    <text x="634" y="36" font-size="11.5" fill="$texto_suave" text-anchor="middle">la sesión siguiente empieza en una conversación nueva</text>

    <rect x="386" y="58" width="130" height="64" rx="10" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="451" y="85" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Retomar</text>
    <text x="451" y="105" font-size="12" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-retomar</text>

    <line x1="516" y1="90" x2="548" y2="90" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <rect x="550" y="58" width="176" height="64" rx="10" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="638" y="85" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Trabajar</text>
    <text x="638" y="105" font-size="11.5" fill="$texto_suave" text-anchor="middle">la IA propone · tú apruebas</text>

    <line x1="726" y1="90" x2="758" y2="90" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <rect x="760" y="58" width="116" height="64" rx="10" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="818" y="85" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Cerrar</text>
    <text x="818" y="105" font-size="12" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-cierre</text>

    <!-- La carpeta del proyecto, puente entre sesiones -->
    <line x1="451" y1="194" x2="451" y2="124" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="461" y="162" font-size="12" font-weight="600" fill="$acento_texto">lee</text>
    <line x1="638" y1="122" x2="638" y2="192" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="648" y="162" font-size="12" font-weight="600" fill="$acento_texto">escribe</text>
    <line x1="818" y1="122" x2="818" y2="192" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="828" y="162" font-size="12" font-weight="600" fill="$acento_texto">escribe</text>

    <rect x="386" y="194" width="490" height="84" rx="12" fill="$carpeta" stroke="$acento" stroke-width="2"/>
    <path d="M512,212 h13 l5,6 h20 v22 h-38 z" fill="$acento"/>
    <text x="648" y="222" font-size="15.5" font-weight="700" fill="$carpeta_titulo" text-anchor="middle">Carpeta del proyecto</text>
    <text x="648" y="243" font-size="12.5" fill="$carpeta_texto" text-anchor="middle">estado · decisiones · pendientes</text>
    <text x="648" y="265" font-size="11.5" font-style="italic" fill="$carpeta_texto" text-anchor="middle">Git guarda una versión de cada trabajo terminado y de cada cierre</text>
  </g>
</svg>
"""

SESION = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 360" width="912" height="360" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Una sesión por dentro</title>
  <desc id="desc">Una sesión tiene tres tramos. Retomar, con /kit-retomar: la IA lee la carpeta del proyecto, la compara con Git, te dice en qué quedó, propone cómo seguir y avisa si conviene otro modelo. Trabajar, por cada parte: tú pides, la IA propone, tú apruebas, la IA ejecuta y comprueba, y se guarda una versión; si lo que se hace es un documento para personas se usa /kit-redactar, y si es un informe, /kit-informe. Cerrar, con /kit-cierre: memoria al día, decisiones y bitácora, versión guardada y verificación de que todo quedó escrito; después puedes hacer /clear (o /new en Codex y OpenCode) y la sesión siguiente empieza en una conversación nueva.</desc>
$marcadores

  <rect x="0.5" y="0.5" width="911" height="359" rx="16" fill="$fondo" stroke="$borde_fondo"/>

  <g transform="translate(16,16)" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">
    <text x="12" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">DENTRO DE UNA SESIÓN</text>

    <!-- Retomar -->
    <rect x="0" y="28" width="230" height="250" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="115" y="56" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Retomar</text>
    <text x="115" y="76" font-size="12" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-retomar</text>
    <g font-size="12.5" fill="$texto">
      <text x="18" y="112">• lee la carpeta del proyecto</text>
      <text x="18" y="136">• la compara con Git</text>
      <text x="18" y="160">• te dice en qué quedó</text>
      <text x="18" y="184">• propone cómo seguir</text>
      <text x="18" y="208">• avisa si la tarea pide</text>
      <text x="30" y="226">otro modelo</text>
    </g>

    <line x1="230" y1="153" x2="248" y2="153" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- Trabajar -->
    <rect x="250" y="28" width="380" height="250" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="440" y="56" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Trabajar</text>
    <text x="440" y="76" font-size="12" fill="$texto_suave" text-anchor="middle">por cada parte del trabajo</text>

    <g font-size="12.5" text-anchor="middle">
      <rect x="300" y="88" width="250" height="24" rx="12" fill="$fondo" stroke="$borde_caja"/>
      <text x="425" y="104" fill="$texto">tú pides</text>
      <line x1="425" y1="112" x2="425" y2="121" stroke="$flecha" stroke-width="1.5" marker-end="url(#gris)"/>
      <rect x="300" y="122" width="250" height="24" rx="12" fill="$fondo" stroke="$borde_caja"/>
      <text x="425" y="138" fill="$texto">la IA propone</text>
      <line x1="425" y1="146" x2="425" y2="155" stroke="$flecha" stroke-width="1.5" marker-end="url(#gris)"/>
      <rect x="300" y="156" width="250" height="24" rx="12" fill="$fondo" stroke="$borde_caja"/>
      <text x="425" y="172" fill="$texto">tú apruebas</text>
      <line x1="425" y1="180" x2="425" y2="189" stroke="$flecha" stroke-width="1.5" marker-end="url(#gris)"/>
      <rect x="300" y="190" width="250" height="24" rx="12" fill="$fondo" stroke="$borde_caja"/>
      <text x="425" y="206" fill="$texto">la IA ejecuta y comprueba</text>
      <line x1="425" y1="214" x2="425" y2="223" stroke="$acento" stroke-width="1.5" marker-end="url(#acento)"/>
      <rect x="300" y="224" width="250" height="24" rx="12" fill="$carpeta" stroke="$acento"/>
      <text x="425" y="240" fill="$carpeta_titulo" font-weight="600">se guarda una versión en Git</text>
    </g>
    <path d="M550,236 H584 V100 H554" fill="none" stroke="$flecha" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#gris)"/>
    <text x="602" y="168" font-size="11" fill="$texto_suave" text-anchor="middle" transform="rotate(-90 602 168)">otra parte</text>

    <text x="440" y="268" font-size="11.5" fill="$texto_suave" text-anchor="middle">documento: <tspan font-family="Consolas, Menlo, monospace">/kit-redactar</tspan> · informe: <tspan font-family="Consolas, Menlo, monospace">/kit-informe</tspan></text>

    <line x1="630" y1="153" x2="648" y2="153" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- Cerrar -->
    <rect x="650" y="28" width="230" height="250" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="765" y="56" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Cerrar</text>
    <text x="765" y="76" font-size="12" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-cierre</text>
    <g font-size="12.5" fill="$texto">
      <text x="668" y="112">• deja la memoria al día</text>
      <text x="668" y="136">• registra decisiones</text>
      <text x="680" y="154">y la bitácora</text>
      <text x="668" y="178">• guarda la versión</text>
      <text x="668" y="202">• verifica que todo</text>
      <text x="680" y="220">quedó escrito</text>
    </g>
    <text x="765" y="258" font-size="12" font-weight="600" fill="$acento_texto" text-anchor="middle">puedes hacer <tspan font-family="Consolas, Menlo, monospace">/clear</tspan> o <tspan font-family="Consolas, Menlo, monospace">/new</tspan></text>

    <!-- A la sesión siguiente -->
    <path d="M765,278 V304 H115 V282" fill="none" stroke="$flecha" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#gris)"/>
    <text x="440" y="322" font-size="11.5" fill="$texto_suave" text-anchor="middle">la sesión siguiente empieza en una conversación nueva y retoma desde los archivos</text>
  </g>
</svg>
"""

ESTADOS = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 280" width="912" height="280" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Estados de un proyecto</title>
  <desc id="desc">Un proyecto sin el kit entra en ejecución con /kit-iniciar, /kit-adoptar o /kit-recibir. En ejecución, cada sesión retoma, trabaja y cierra. Con /kit-pausar pasa a pausado, donde no se hace trabajo nuevo y retomar solo informa la pausa; vuelve a ejecución con /kit-reactivar, con el alcance que decidas. Cuando sale una versión nueva del kit, el proyecto la adopta con /kit-adoptar, cuando tú lo decides y sin reorganizarse.</desc>
$marcadores

  <rect x="0.5" y="0.5" width="911" height="279" rx="16" fill="$fondo" stroke="$borde_fondo"/>

  <g transform="translate(16,16)" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">
    <text x="12" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">ESTADOS DE UN PROYECTO</text>

    <!-- Sin el kit -->
    <rect x="0" y="70" width="180" height="96" rx="12" fill="$caja" stroke="$borde_caja" stroke-width="1.2" stroke-dasharray="6 5"/>
    <text x="90" y="110" font-size="14.5" font-weight="600" fill="$texto" text-anchor="middle">Sin el kit</text>
    <text x="90" y="132" font-size="12" fill="$texto_suave" text-anchor="middle">nuevo, existente</text>
    <text x="90" y="149" font-size="12" fill="$texto_suave" text-anchor="middle">o de otra IA</text>

    <g font-size="11.5" fill="$acento_texto" text-anchor="middle" font-family="Consolas, Menlo, monospace">
      <text x="260" y="78">/kit-iniciar</text>
      <text x="260" y="94">/kit-adoptar</text>
      <text x="260" y="110">/kit-recibir</text>
    </g>
    <line x1="180" y1="122" x2="338" y2="122" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="260" y="140" font-size="11" fill="$texto_suave" text-anchor="middle">entra una sola vez</text>

    <!-- En ejecución -->
    <rect x="340" y="70" width="200" height="96" rx="12" fill="$carpeta" stroke="$acento" stroke-width="2"/>
    <text x="440" y="110" font-size="15.5" font-weight="700" fill="$carpeta_titulo" text-anchor="middle">En ejecución</text>
    <text x="440" y="134" font-size="12" fill="$carpeta_texto" text-anchor="middle">cada sesión retoma,</text>
    <text x="440" y="151" font-size="12" fill="$carpeta_texto" text-anchor="middle">trabaja y cierra</text>

    <!-- Pausar y reactivar -->
    <line x1="540" y1="96" x2="698" y2="96" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>
    <text x="619" y="86" font-size="11.5" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-pausar</text>
    <line x1="700" y1="142" x2="542" y2="142" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>
    <text x="619" y="162" font-size="11.5" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-reactivar</text>
    <text x="619" y="177" font-size="11" fill="$texto_suave" text-anchor="middle">con el alcance que decidas</text>

    <!-- Pausado -->
    <rect x="700" y="70" width="180" height="96" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="790" y="110" font-size="14.5" font-weight="600" fill="$texto" text-anchor="middle">Pausado</text>
    <text x="790" y="132" font-size="12" fill="$texto_suave" text-anchor="middle">sin trabajo nuevo;</text>
    <text x="790" y="149" font-size="12" fill="$texto_suave" text-anchor="middle">retomar solo informa</text>

    <!-- Versión nueva del kit -->
    <path d="M400,166 V208 H480 V170" fill="none" stroke="$flecha" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#gris)"/>
    <text x="440" y="228" font-size="12" fill="$texto" text-anchor="middle">versión nueva del kit: <tspan font-family="Consolas, Menlo, monospace" fill="$acento_texto">/kit-adoptar</tspan></text>
    <text x="440" y="245" font-size="11" fill="$texto_suave" text-anchor="middle">cuando tú lo decides, sin reorganizar el proyecto</text>
  </g>
</svg>
"""

CAPAS = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 400" width="912" height="400" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Las capas del kit</title>
  <desc id="desc">De arriba abajo: la persona escribe un comando y decide. Los comandos del kit, once procedimientos instalados para Claude Code, ChatGPT Codex y OpenCode, llaman a las herramientas locales, escritas en Python y PowerShell sin dependencias externas. Las herramientas leen y escriben los archivos del proyecto bajo Git, que son la única fuente de verdad: reglas, memoria, decisiones, registros y entregables. A un lado, las reglas y el método, que son texto que lee la IA: el núcleo común, los métodos transversales y los módulos por tipo de proyecto.</desc>
$marcadores

  <rect x="0.5" y="0.5" width="911" height="399" rx="16" fill="$fondo" stroke="$borde_fondo"/>

  <g transform="translate(16,16)" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">
    <text x="12" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">CAPAS DEL KIT</text>

    <!-- Persona -->
    <rect x="0" y="28" width="560" height="52" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="280" y="52" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Persona</text>
    <text x="280" y="70" font-size="12" fill="$texto_suave" text-anchor="middle">escribe el comando, aprueba y decide</text>
    <line x1="280" y1="80" x2="280" y2="98" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- Comandos -->
    <rect x="0" y="100" width="560" height="72" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="280" y="126" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Comandos del kit</text>
    <text x="280" y="145" font-size="12" fill="$texto_suave" text-anchor="middle">once procedimientos que la persona invoca, instalados para</text>
    <text x="280" y="161" font-size="12" fill="$texto_suave" text-anchor="middle">Claude Code, ChatGPT Codex y OpenCode</text>
    <line x1="280" y1="172" x2="280" y2="190" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>
    <text x="292" y="185" font-size="11" fill="$texto_suave">llaman a</text>

    <!-- Herramientas -->
    <rect x="0" y="192" width="560" height="72" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="280" y="218" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Herramientas locales</text>
    <text x="280" y="237" font-size="12" fill="$texto_suave" text-anchor="middle">Python y PowerShell, sin dependencias externas:</text>
    <text x="280" y="253" font-size="12" fill="$texto_suave" text-anchor="middle">lo mecánico se resuelve aquí, no en el modelo</text>
    <line x1="280" y1="264" x2="280" y2="282" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="292" y="277" font-size="11" fill="$acento_texto">leen y escriben</text>

    <!-- Archivos -->
    <rect x="0" y="284" width="560" height="84" rx="12" fill="$carpeta" stroke="$acento" stroke-width="2"/>
    <path d="M136,296 h13 l5,6 h20 v22 h-38 z" fill="$acento"/>
    <text x="300" y="312" font-size="15.5" font-weight="700" fill="$carpeta_titulo" text-anchor="middle">Archivos del proyecto bajo Git</text>
    <text x="280" y="341" font-size="12.5" fill="$carpeta_texto" text-anchor="middle">reglas · memoria · decisiones · registros · entregables</text>
    <text x="280" y="357" font-size="11.5" font-style="italic" fill="$carpeta_texto" text-anchor="middle">la única fuente de verdad; la conversación es desechable</text>

    <!-- Reglas y método -->
    <line x1="600" y1="136" x2="562" y2="136" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>
    <rect x="602" y="100" width="278" height="164" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="741" y="126" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Reglas y método</text>
    <text x="741" y="145" font-size="12" fill="$texto_suave" text-anchor="middle">texto que lee la IA</text>
    <g font-size="12.5" fill="$texto">
      <text x="622" y="180">• núcleo común del proyecto</text>
      <text x="622" y="204">• métodos transversales</text>
      <text x="622" y="228">• módulos por tipo de trabajo</text>
    </g>
  </g>
</svg>
"""

SESION_CODIGO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 372" width="912" height="372" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Qué hace el código y qué hace la IA en una sesión</title>
  <desc id="desc">En cada tramo de una sesión, el código local hace lo mecánico y la IA el juicio. Al retomar, con /kit-retomar, el código reúne el estado y revisa Git, lista la lectura obligatoria y comprueba que cada documento se abrió de verdad; la IA lee entero lo que decide el rumbo, contrasta, informa y propone cómo seguir. Al trabajar, el código mide horas y tokens por proyecto y avisa si la conversación pasa de 150 mil tokens; la persona pide, la IA propone, la persona aprueba y la IA ejecuta y comprueba. Al cerrar, con /kit-cierre, el código cruza los pendientes del estado anterior con el nuevo, archiva sin duplicar la historia y detecta un cierre interrumpido; la IA redacta el nuevo estado vigente, registra decisiones y bitácora, y la persona autoriza el commit. La sesión siguiente empieza en una conversación nueva y retoma desde los archivos.</desc>
$marcadores

  <rect x="0.5" y="0.5" width="911" height="371" rx="16" fill="$fondo" stroke="$borde_fondo"/>

  <g transform="translate(16,16)" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">
    <text x="12" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">QUÉ HACE CADA UNO EN UNA SESIÓN</text>

    <!-- Retomar -->
    <rect x="0" y="28" width="262" height="268" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="131" y="56" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Retomar</text>
    <text x="131" y="76" font-size="12" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-retomar</text>
    <rect x="14" y="90" width="234" height="104" rx="10" fill="$carpeta" stroke="$acento" stroke-width="1.4"/>
    <text x="28" y="108" font-size="11" font-weight="700" fill="$acento_texto" letter-spacing="0.8">EL CÓDIGO</text>
    <g font-size="12" fill="$carpeta_titulo">
      <text x="28" y="128">• reúne el estado y revisa Git</text>
      <text x="28" y="146">• lista la lectura obligatoria</text>
      <text x="28" y="164">• comprueba que se abrió de</text>
      <text x="38" y="180">verdad cada documento</text>
    </g>
    <rect x="14" y="204" width="234" height="80" rx="10" fill="$fondo" stroke="$borde_caja" stroke-width="1.2"/>
    <text x="28" y="222" font-size="11" font-weight="700" fill="$rotulo" letter-spacing="0.8">LA IA</text>
    <g font-size="12" fill="$texto">
      <text x="28" y="242">• lee entero lo que decide el rumbo</text>
      <text x="28" y="260">• contrasta y señala discrepancias</text>
      <text x="28" y="278">• informa y propone cómo seguir</text>
    </g>

    <line x1="262" y1="162" x2="307" y2="162" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- Trabajar -->
    <rect x="309" y="28" width="262" height="268" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="440" y="56" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Trabajar</text>
    <text x="440" y="76" font-size="12" fill="$texto_suave" text-anchor="middle">por cada parte del trabajo</text>
    <rect x="323" y="90" width="234" height="104" rx="10" fill="$carpeta" stroke="$acento" stroke-width="1.4"/>
    <text x="337" y="108" font-size="11" font-weight="700" fill="$acento_texto" letter-spacing="0.8">EL CÓDIGO</text>
    <g font-size="12" fill="$carpeta_titulo">
      <text x="337" y="128">• mide horas y tokens por</text>
      <text x="347" y="144">proyecto, sesión y comando</text>
      <text x="337" y="164">• avisa si la conversación</text>
      <text x="347" y="180">pasa de 150k tokens</text>
    </g>
    <rect x="323" y="204" width="234" height="80" rx="10" fill="$fondo" stroke="$borde_caja" stroke-width="1.2"/>
    <text x="337" y="222" font-size="11" font-weight="700" fill="$rotulo" letter-spacing="0.8">LA IA Y TÚ</text>
    <g font-size="12" fill="$texto">
      <text x="337" y="242">• tú pides, la IA propone</text>
      <text x="337" y="260">• tú apruebas</text>
      <text x="337" y="278">• la IA ejecuta y comprueba</text>
    </g>

    <line x1="571" y1="162" x2="616" y2="162" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- Cerrar -->
    <rect x="618" y="28" width="262" height="268" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="749" y="56" font-size="15" font-weight="600" fill="$texto" text-anchor="middle">Cerrar</text>
    <text x="749" y="76" font-size="12" fill="$texto_suave" text-anchor="middle" font-family="Consolas, Menlo, monospace">/kit-cierre</text>
    <rect x="632" y="90" width="234" height="104" rx="10" fill="$carpeta" stroke="$acento" stroke-width="1.4"/>
    <text x="646" y="108" font-size="11" font-weight="700" fill="$acento_texto" letter-spacing="0.8">EL CÓDIGO</text>
    <g font-size="12" fill="$carpeta_titulo">
      <text x="646" y="128">• cruza los pendientes del</text>
      <text x="656" y="144">estado anterior con el nuevo</text>
      <text x="646" y="162">• archiva sin duplicar la historia</text>
      <text x="646" y="180">• detecta un cierre interrumpido</text>
    </g>
    <rect x="632" y="204" width="234" height="80" rx="10" fill="$fondo" stroke="$borde_caja" stroke-width="1.2"/>
    <text x="646" y="222" font-size="11" font-weight="700" fill="$rotulo" letter-spacing="0.8">LA IA Y TÚ</text>
    <g font-size="12" fill="$texto">
      <text x="646" y="242">• la IA redacta el nuevo estado</text>
      <text x="646" y="260">• registra decisiones y bitácora</text>
      <text x="646" y="278">• tú autorizas el commit</text>
    </g>

    <!-- A la sesión siguiente -->
    <path d="M749,296 V322 H131 V300" fill="none" stroke="$flecha" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#gris)"/>
    <text x="440" y="340" font-size="11.5" fill="$texto_suave" text-anchor="middle">la sesión siguiente empieza en una conversación nueva y retoma desde los archivos</text>
  </g>
</svg>
"""

MUDANZA = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 284" width="912" height="284" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Mudanza verificada de carpetas</title>
  <desc id="desc">Una mudanza tiene cinco pasos. Comprobar: calcula el manifiesto del origen, prevé los restos de la ruta antigua y dice NO si alguno bloquea. Copiar: sin seguir enlaces simbólicos ni uniones de dependencias. Verificar: con código independiente, la copia es idéntica byte por byte. Reescribir: rutas absolutas, enlaces relativos, archivos del escritorio y configuración de la aplicación, con respaldo. Barrer: busca restos de la ruta antigua en todo lo movido y en los vecinos. Si no queda ninguno, la mudanza queda completa y se puede borrar el original; si queda uno, queda incompleta y se bloquea el borrado.</desc>
$marcadores

  <rect x="0.5" y="0.5" width="911" height="283" rx="16" fill="$fondo" stroke="$borde_fondo"/>

  <g transform="translate(16,16)" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">
    <text x="12" y="14" font-size="11.5" font-weight="700" fill="$rotulo" letter-spacing="0.8">MUDANZA VERIFICADA</text>

    <!-- 1 Comprobar -->
    <rect x="0" y="28" width="156" height="120" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="78" y="54" font-size="14.5" font-weight="600" fill="$texto" text-anchor="middle">1 · Comprobar</text>
    <g font-size="12" fill="$texto_suave">
      <text x="14" y="80">• manifiesto del origen</text>
      <text x="14" y="97">• prevé los restos de</text>
      <text x="22" y="112">la ruta antigua</text>
      <text x="14" y="130">• dice NO si bloquea</text>
    </g>
    <line x1="156" y1="88" x2="179" y2="88" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- 2 Copiar -->
    <rect x="181" y="28" width="156" height="120" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="259" y="54" font-size="14.5" font-weight="600" fill="$texto" text-anchor="middle">2 · Copiar</text>
    <g font-size="12" fill="$texto_suave">
      <text x="195" y="80">• sin seguir enlaces</text>
      <text x="203" y="96">simbólicos</text>
      <text x="195" y="114">• sin uniones de</text>
      <text x="203" y="130">dependencias</text>
    </g>
    <line x1="337" y1="88" x2="360" y2="88" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- 3 Verificar -->
    <rect x="362" y="28" width="156" height="120" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="440" y="54" font-size="14.5" font-weight="600" fill="$texto" text-anchor="middle">3 · Verificar</text>
    <g font-size="12" fill="$texto_suave">
      <text x="376" y="80">• código independiente</text>
      <text x="376" y="97">• copia idéntica, byte</text>
      <text x="384" y="112">por byte</text>
      <text x="376" y="130">• huella SHA-256</text>
    </g>
    <line x1="518" y1="88" x2="541" y2="88" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- 4 Reescribir -->
    <rect x="543" y="28" width="156" height="120" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4"/>
    <text x="621" y="54" font-size="14.5" font-weight="600" fill="$texto" text-anchor="middle">4 · Reescribir</text>
    <g font-size="12" fill="$texto_suave">
      <text x="557" y="80">• rutas absolutas</text>
      <text x="557" y="97">• enlaces relativos</text>
      <text x="557" y="114">• escritorio y aplicación,</text>
      <text x="565" y="130">con respaldo</text>
    </g>
    <line x1="699" y1="88" x2="722" y2="88" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>

    <!-- 5 Barrer -->
    <rect x="724" y="28" width="156" height="120" rx="12" fill="$carpeta" stroke="$acento" stroke-width="2"/>
    <text x="802" y="54" font-size="14.5" font-weight="700" fill="$carpeta_titulo" text-anchor="middle">5 · Barrer</text>
    <g font-size="12" fill="$carpeta_texto">
      <text x="738" y="80">• busca restos de la</text>
      <text x="746" y="96">ruta antigua</text>
      <text x="738" y="114">• en lo movido y en</text>
      <text x="746" y="130">los vecinos</text>
    </g>

    <!-- Resultado -->
    <path d="M770,148 V172 H640 V196" fill="none" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="705" y="166" font-size="11" fill="$acento_texto" text-anchor="middle">ningún resto</text>
    <line x1="810" y1="148" x2="810" y2="196" stroke="$flecha" stroke-width="1.8" marker-end="url(#gris)"/>
    <text x="820" y="176" font-size="11" fill="$texto_suave">algún resto</text>

    <rect x="560" y="198" width="160" height="64" rx="12" fill="$carpeta" stroke="$acento" stroke-width="2"/>
    <text x="640" y="222" font-size="14" font-weight="700" fill="$carpeta_titulo" text-anchor="middle">Completa</text>
    <text x="640" y="239" font-size="12" fill="$carpeta_texto" text-anchor="middle">se puede borrar</text>
    <text x="640" y="254" font-size="12" fill="$carpeta_texto" text-anchor="middle">el original</text>

    <rect x="740" y="198" width="140" height="64" rx="12" fill="$caja" stroke="$borde_paso" stroke-width="1.4" stroke-dasharray="6 5"/>
    <text x="810" y="222" font-size="14" font-weight="600" fill="$texto" text-anchor="middle">Incompleta</text>
    <text x="810" y="239" font-size="12" fill="$texto_suave" text-anchor="middle">se bloquea</text>
    <text x="810" y="254" font-size="12" fill="$texto_suave" text-anchor="middle">el borrado</text>

    <text x="0" y="232" font-size="11.5" font-style="italic" fill="$texto_suave">el original solo se borra si la mudanza quedó completa</text>
  </g>
</svg>
"""

DIAGRAMAS = {"ciclo_de_sesiones": CICLO, "sesion_por_dentro": SESION, "estados_del_proyecto": ESTADOS,
             "capas_del_kit": CAPAS, "sesion_codigo_e_ia": SESION_CODIGO, "mudanza_verificada": MUDANZA}


def main():
    for nombre, plantilla in DIAGRAMAS.items():
        for tema, colores in PALETAS.items():
            marcadores = Template(MARCADORES).substitute(colores)
            destino = CARPETA / f"{nombre}_{tema}.svg"
            destino.write_text(Template(plantilla).substitute(colores, marcadores=marcadores), encoding="utf-8", newline="\n")
            print(destino.name)


if __name__ == "__main__":
    main()
