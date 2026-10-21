---
name: kit-recibir
description: Recibe en Claude Code un proyecto que hasta ahora condujo otra aplicación de IA, en el lugar y sin copiarlo.
disable-model-invocation: true
---
<!-- kit-universal:adaptador-claude-code -->

Nivel de modelo: más capaz. Si el modelo de esta sesión es de otro nivel según `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/Claude_Code/MODELOS.md`, dilo en una línea antes de empezar, pregunta si cambio de modelo o sigo, y espera la respuesta. Si cambio, indica cómo hacerlo solo para esta sesión: `/model` sin nada más y, en el selector, la tecla `s` sobre el modelo; escribir `/model` seguido del nombre cambia también el predeterminado de las sesiones siguientes. Si ya es de este nivel, no digas nada sobre el modelo.

Encargo: recepción, en la carpeta de trabajo actual, de un proyecto con entrada y reglas propias que conducía otra aplicación de IA, siga o no el kit. No es retoma de negocio ni implementación.
Kit de referencia, solo lectura: `{{RUTA_DEL_KIT}}`

Hasta el paso 4 trabaja en solo lectura. Puedes ejecutar el inventario del paso 1 y consultas que solo leen el entorno, como `claude --version` o `git status`. No ejecutes scripts, verificadores ni pruebas del proyecto: léelos, di qué leen y qué escriben, y pregunta antes de ejecutarlos.

1. Inventario: ejecuta `python "{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Codigo/Inventario_y_Verificacion/inventario_traspaso.py" inventariar . --segun-git --salida "RUTA"`, con RUTA en una carpeta temporal fuera del proyecto. En un proyecto con Git, `--segun-git` inventaría solo lo que Git no ignora, es decir, los archivos registrados y los nuevos no ignorados, y lista lo que dejó fuera: infórmalo como no inventariado y no lo leas salvo pedido expreso. En un proyecto sin Git esa opción no cambia nada: ahí, antes de ejecutarlo, mira las carpetas de primer nivel y, si hay entornos virtuales, dependencias instaladas, perfiles de navegador, cachés o datos de ejecución, añade un `--excluir NOMBRE` por cada una, por ejemplo `--excluir .venv --excluir node_modules --excluir __pycache__`. El inventario calcula la huella de cada archivo y sin esas exclusiones puede tardar mucho. Di qué excluiste. Informa cuántos archivos hay y cuáles no vas a leer, con el motivo.
2. Lectura: sigue el orden de `INICIO_PROYECTO.md` y `AGENTS.md`. Lee íntegro el corte vigente de la memoria persistente y las decisiones que condicionan el siguiente trabajo.
3. Informe de recepción en el chat, con el archivo y la sección de cada afirmación: propósito y a quién sirve; estado, incluida cualquier pausa; qué está autorizado y qué no; trabajo concluido y a medias; siguiente acción y su condición; si declara qué versión del kit sigue, o que no sigue ninguna; si el estado, incluida una pausa, consta en los archivos que se cargan en cada sesión o solo en la memoria; contradicciones entre documentos; qué no pudiste leer.
4. Espera la aceptación del usuario. Si señala errores, corrige el informe desde las fuentes y vuelve a presentarlo.
5. Tras la aceptación, y solo entonces: registra en la memoria persistente del proyecto la fecha de la recepción y que la pausa, si existe, se conserva. Registra además que la conducción pasa a Claude Code solo si las reglas del proyecto lo permiten sin más: si fijan condiciones para cambiar de conductor, de proveedor o de roles, muéstralas en el informe y deja que el usuario decida entre cumplirlas, exceptuarlas expresamente o registrar solo una recepción documental sin rol. En un proyecto detenido, propone por defecto la recepción documental. Propón además el `CLAUDE.md` de respaldo del perfil P-02 de `{{RUTA_DEL_KIT}}/04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md`: una importación de `AGENTS.md`, sin reglas propias. Si el proyecto ya tiene un `CLAUDE.md`, no lo reemplaces; comprueba que importe `AGENTS.md` y dilo. Si una pausa no consta en los archivos que se cargan en cada sesión, propón añadir ahí una línea de estado con el estado y la decisión, como único ajuste.

Recibir no es adoptar: este comando no cambia las reglas ni la versión del kit del proyecto. Si no sigue el kit o sigue una versión anterior, dilo al final y propone `/kit-adoptar` como paso aparte, a decisión del usuario.

Al terminar: si lo siguiente es `/kit-adoptar` o `/kit-revisar`, el nivel sigue siendo el más capaz; si el responsable va a trabajar el proyecto directamente, el intermedio. Sugiérelo en una línea solo si es distinto del nivel en uso; si es el mismo, no digas nada sobre el modelo.
