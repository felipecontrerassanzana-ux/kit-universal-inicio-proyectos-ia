"""Genera el diagrama del ciclo de sesiones en dos versiones, para tema claro y oscuro.

Las dos salen de la misma plantilla, así que no se desalinean: un cambio de texto o de
posición se hace aquí y se vuelven a generar. Los colores son los de GitHub (Primer),
para que el diagrama continúe la página en cada tema. Sin dependencias.

    python generar_diagramas.py
"""
from pathlib import Path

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

PLANTILLA = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 912 320" width="912" height="320" role="img" aria-labelledby="titulo desc">
  <title id="titulo">Ciclo de trabajo con el kit</title>
  <desc id="desc">Un proyecto entra al kit una sola vez: si es nuevo con /kit-iniciar, si ya existe con /kit-adoptar y si viene de otra IA con /kit-recibir, luego /kit-adoptar y /kit-revisar. Eso crea los documentos en la carpeta del proyecto. Después, cada sesión retoma leyendo la carpeta, trabaja y cierra escribiendo en ella, y Git guarda cada cierre como una versión; la sesión siguiente empieza en una conversación nueva.</desc>
  <defs>
    <marker id="gris" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="$flecha"/>
    </marker>
    <marker id="acento" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="$acento"/>
    </marker>
  </defs>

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
    <line x1="818" y1="122" x2="818" y2="192" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="828" y="162" font-size="12" font-weight="600" fill="$acento_texto">escribe</text>
    <line x1="451" y1="194" x2="451" y2="124" stroke="$acento" stroke-width="1.8" marker-end="url(#acento)"/>
    <text x="461" y="162" font-size="12" font-weight="600" fill="$acento_texto">lee</text>

    <rect x="386" y="194" width="490" height="84" rx="12" fill="$carpeta" stroke="$acento" stroke-width="2"/>
    <path d="M512,212 h13 l5,6 h20 v22 h-38 z" fill="$acento"/>
    <text x="648" y="222" font-size="15.5" font-weight="700" fill="$carpeta_titulo" text-anchor="middle">Carpeta del proyecto</text>
    <text x="648" y="243" font-size="12.5" fill="$carpeta_texto" text-anchor="middle">estado · decisiones · pendientes</text>
    <text x="648" y="265" font-size="11.5" font-style="italic" fill="$carpeta_texto" text-anchor="middle">Git guarda cada cierre como una versión</text>
  </g>
</svg>
"""


def main():
    from string import Template
    for tema, colores in PALETAS.items():
        destino = CARPETA / f"ciclo_de_sesiones_{tema}.svg"
        destino.write_text(Template(PLANTILLA).substitute(colores), encoding="utf-8", newline="\n")
        print(destino.name)


if __name__ == "__main__":
    main()
