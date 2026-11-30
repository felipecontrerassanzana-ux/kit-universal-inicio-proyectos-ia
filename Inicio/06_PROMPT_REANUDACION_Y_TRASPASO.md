# Reanudación y traspaso entre IAs

Cambiar de aplicación sobre la misma carpeta usa esta retoma y las fuentes comunes; no exige una recepción o copia por rutina. Se conservan permisos y pausa; el cambio no amplía delegaciones personales. El [bloque de reglas](05_AGENTS_PLANTILLA.md#bloque-de-reglas) y los [perfiles](../04_Recursos_Reutilizables/Adaptadores/PERFILES_DE_APLICACION.md#contexto-efectivo-de-ejecución) precisan la identificación de sesión y los límites de la cobertura.

## Prompt de reanudación

```text
Retoma el proyecto desde sus archivos, no desde supuestos del chat.
Al pedir leer y aplicar un iniciador accesible por su ruta, realiza el mismo procedimiento que al recibir su bloque copiado, dentro del encargo humano y sin ampliar permisos. Una petición de lectura solamente no activa ejecución por sí sola. Conduce las referencias exigidas sin recordatorios del usuario; recupera salidas truncadas por tramos y completa las lecturas requeridas antes de conclusiones dependientes. Si persiste la inaccesibilidad, declara cobertura, efecto y alternativa; no inventes contenido. Reutiliza datos explícitos del encargo y fuentes autorizadas; pregunta solo faltantes bloqueantes. Carpeta vacía no equivale a propósito desconocido. No deduzcas rutas de lectura ni escritura desde carpetas superiores, nombres o campos de plantilla.
Lee el orden
de INICIO_PROYECTO.md, verifica la memoria persistente contra el árbol físico,
revisa decisiones, riesgos y autorizaciones. Repite pruebas cuando cambios,
vigencia o riesgo lo justifiquen y explica qué evidencia previa sigue siendo válida.
Comprueba estado y fundamento: en ejecución, pausado, terminado o por confirmar,
respetando la terminología propia y distinguiendo cierre de fase de cierre global.
Inactividad no acredita pausa; ausencia de pendientes no acredita terminación.
Adoptar el kit o aceptar recepción no pausa ni reactiva el proyecto.
Comprueba si existe pausa: sin indicación humana de retoma, ejecuta solo la revisión
o ajuste excepcional expresamente autorizado y mantén el resto suspendido. Explica discrepancias y limita el trabajo dependiente. Después informa
qué trabajo está realmente habilitado y cuál es su criterio de cierre, y propón
cómo seguir: el encargo de hoy o, si no lo hay, la primera acción registrada que
esté habilitada, con el nivel de modelo que le corresponde si es distinto del actual.

Identifica la cobertura real de lectura: fuente/corte/localizador, fragmentos leídos, inaccesibles y efecto. Inventario o resumen no acredita lectura integral. Lee enteros, sin importar su tamaño, los documentos que deciden cómo seguir: el estado vigente de la memoria, el plan o roadmap y lo que el archivo de reglas manda leer al inicio; la salida de una herramienta no sustituye esa lectura, y con Claude Code `sesion.py cobertura retomar` del kit la comprueba antes de informar. Si falta autoridad, estado o evidencia esencial para una decisión, limita ese paso y declara pendiente; continúa solo unidades independientes autorizadas. Reconstruye desde fuentes responsables tras pérdida de contexto, sin inventar desde el chat. Alternativas de copia/exportación requieren alcance autorizado y conservan origen/corte; no amplían transferencia ni retoman proyectos pausados.

Localiza el esquema organizacional propio vigente y compáralo con el árbol real.
Evalúa si los contenidos, relaciones, alcance o hitos cambiaron desde la última
revisión. Mantén o propone ajustar la estructura con fundamento, sin crear un
expediente por módulo. Ante ajustes autorizados, preserva fuentes, comprueba
rutas/dependencias y actualiza índices, memoria y registro de cambios.
Conserva el historial sustantivo y sus fundamentos; no lo reemplaces por un
resumen. Usa el protocolo de pausa/retoma identificado por el proyecto y no
interpretes esta lectura como autorización de implementación o publicación.

Reglas de trabajo:
Aplica las reglas del AGENTS.md del proyecto. Si no las tiene o no puedes leerlo, aplica el bloque de reglas del kit de referencia, componente 05 (05_AGENTS_PLANTILLA.md), sección «Bloque de reglas»; si tampoco puedes leerlo, dilo y pide que te lo peguen antes de continuar.

Si el encargo es preparar, recibir o evaluar un traspaso entre aplicaciones o carpetas, aplica además el módulo de migración del kit; esta retoma no lo activa por sí sola. Contrasta siempre el encargo humano vigente con cualquier selección o plan anterior antes de reutilizarlo.
```

## Contenido mínimo de un traspaso

- identidad, propósito, fase y versión;
- orden íntegro de lectura;
- fuentes de verdad y precedencia;
- arquitectura y estructura de carpetas;
- estado real de código, documentación, datos y pruebas;
- decisiones vigentes, reemplazadas y pendientes, fundamentos y alternativas descartadas pertinentes con fuentes o vacío explícito;
- autorizaciones y prohibiciones;
- riesgos, incidentes y excepciones;
- estado Git y cambios locales, cuando exista;
- comandos reproducibles y último resultado;
- trabajo activo/parcial, dependencias, próximo paso propuesto/autorizado/suspendido y criterio de aceptación;
- inventario o manifiesto con hashes cuando el riesgo lo justifique.

Un resumen conversacional no es un traspaso. Para proyectos extensos, usar un
paquete por capas con acceso al historial sustantivo y fuentes necesarias, sin mezclar proyectos ni copiar todo por defecto. Registrar cobertura y corte; si se acuerda un anexo de copias, identificarlo como snapshot autorizado y mantener las fuentes originales responsables para ese corte. Si se encarga un espacio operativo sucesor, registrar explícitamente autoridad por materia y continuidad según el módulo, preservando origen y decisiones; una copia de recepción no activa esa transición.

## Revisión antes de retomar

Comprobar estado global, último corte, autoridad de fuentes, pendientes por materia, artefactos reales y vigencia de autorizaciones. Explicar qué cambió y qué permanece comprobado. No confundir abrir un archivo con verificarlo visualmente.

Un proyecto pausado requiere indicación humana de retoma. Una vez recibida, revisar su acta según `08_PAUSA_Y_REVISION_CONTINUIDAD.md`; conservarla como antecedente y registrar el nuevo estado. No dar por autorizadas acciones de otra fase.

El paquete por capas debe conducir desde el corte vigente al historial íntegro y sus evidencias, sin reemplazarlo por una selección abreviada. Documentar excepciones y pendientes transferidos, con responsables y condiciones.

## Cambio de proveedor o aplicación

Para compatibilidad, adaptación y recepción verificable, seleccionar cuando corresponda el [módulo de migración y continuidad entre proveedores](../03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/README.md). Este componente sigue como entrada universal de retoma. El módulo no activa cargas a terceros, adaptadores o pruebas por defecto ni levanta pausas.

Las reglas para preparar, recibir y transferir un traspaso están en ese módulo, no en este prompt. Para un traspaso ya definido puede usarse el [iniciador específico opcional](../03_Modulos_Especializados/Migracion_y_Continuidad_entre_Proveedores_IA/INICIADOR_TRASPASO.md). Distingue proyecto existente de coordinación de varios; remite al núcleo y no reinicia recepción ni autoriza cambios por seleccionar módulo.

Criterios comunes de estado: [componente 04](04_MEMORIA_PERSISTENTE_PLANTILLA.md). Revisión y retoma tienen objetos distintos; no usar el verbo retomar para activar trabajo cuando solo se pidió revisión.
