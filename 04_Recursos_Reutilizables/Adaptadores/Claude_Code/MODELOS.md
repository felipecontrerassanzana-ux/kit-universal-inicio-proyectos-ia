# Niveles de modelo en Claude Code

Este archivo traduce los tres niveles de modelo del kit a los modelos de Claude Code y explica cómo cambiar de uno a otro. Es el único lugar del kit con nombres de modelos: cuando cambien, se actualiza solo esta página. Qué nivel conviene a cada tarea, y por qué, está en el [componente 05](../../../01_Inicio_Universal/05_AGENTS_PLANTILLA.md), sección «Nivel de modelo según la tarea».

Consulta de la documentación oficial: [configuración de modelos](https://code.claude.com/docs/en/model-config) y [skills](https://code.claude.com/docs/en/skills), 2026-10-14. Los nombres corresponden a una cuenta de Anthropic; con otro proveedor los alias pueden apuntar a otros modelos.

## Tabla de niveles

| Nivel del kit | Alias en Claude Code | Modelo al 2026-10-14 | Comandos del kit que lo usan |
|---|---|---|---|
| Más capaz | `opus` | Opus 5.5 | `/kit-iniciar`, `/kit-recibir`, `/kit-adoptar`, `/kit-revisar`, `/kit-redactar` y `/kit-informe` en su esquema o primer borrador y su revisión final |
| Intermedio | `sonnet` | Sonnet 5.5 | `/kit-retomar`, `/kit-pausar`, `/kit-reactivar`, `/kit-cierre` |
| Rápido | `haiku` | Haiku 5.5 | Ninguno; consultas y preguntas puntuales |

Un modelo cuenta como del nivel si es el de la tabla o uno de su misma familia: Opus para el más capaz, Sonnet para el intermedio, Haiku para el rápido.

`/kit-cierre` figura en el nivel intermedio y no en el rápido por decisión del responsable: cerrar una sesión escribe el corte de la memoria, y de él depende la continuidad.

Fable, que la documentación presenta como el modelo más capaz de Claude Code, queda fuera de la tabla a propósito. No es el predeterminado de ninguna cuenta, puede cobrarse con créditos de uso aparte del plan, y ninguna tarea del kit observada hasta ahora lo ha necesitado.

`/kit-recibir` figura en el nivel más capaz por una prueba. Una recepción con Sonnet sobre un proyecto ya recibido con Opus siguió el procedimiento y respetó los permisos, pero leyó 24 de 28 archivos y afirmó una contradicción falsa: corrigió un dato que estaba bien. En una recepción, que es donde se establece qué es cierto antes de tomar un proyecto, ese error se hereda. Costó 0,40 dólares de precio de lista y 56 segundos. El detalle está en el caso C-10 del mantenimiento del kit.

## Cómo cambiar de modelo

| Para | Cómo |
|---|---|
| Cambiar solo en esta sesión | Escribir `/model`, sin nada más, y en el selector pulsar `s` sobre el modelo |
| Abrir una sesión nueva con un modelo | Desde la terminal, `claude --model sonnet`. Vale solo para esa sesión |
| Cambiar el predeterminado de todas las sesiones nuevas | Escribir `/model sonnet`, o pulsar `Enter` en el selector. Queda guardado en el campo `model` de la configuración del usuario |

Los comandos del kit, cuando proponen cambiar de nivel, indican este atajo: `/model` y luego `s`.

Cuidado con la tercera fila: `/model opus` seguido de un nombre no cambia solo la sesión, sino también el predeterminado. Si el predeterminado guardado es el modelo más capaz, toda sesión nueva empieza con él, aunque sea para cerrar o consultar. Conviene dejar como predeterminado el intermedio y subir al más capaz solo para los comandos que lo piden.

En la extensión de VS Code el selector puede verse distinto; esta página no lo comprobó allí.

## Qué hacen los comandos con esta tabla

Cada comando dice al empezar qué nivel le conviene. Si el modelo de la sesión es de otro nivel, pregunta si se cambia o se sigue, y espera la respuesta; si ya es el adecuado, no dice nada. Al terminar sugiere el nivel del paso siguiente, solo cuando es distinto del que está en uso.

Seguir con otro nivel es una decisión válida del responsable. El comando no cambia de modelo por su cuenta.

## Alternativa evaluada: que el comando declare su modelo

La documentación de skills admite un campo `model` en la cabecera de cada comando. Su efecto, según la página consultada: el modelo indicado se usa durante el resto del turno en que se invoca el comando; no se guarda en la configuración, y la sesión vuelve a su modelo con el siguiente mensaje del usuario.

No se aplicó. Queda como propuesta en el roadmap del kit, porque:

- Solo cubre el primer turno. En `/kit-recibir`, `/kit-adoptar` y `/kit-revisar`, la respuesta del usuario y lo que sigue volverían al modelo de la sesión.
- Cambiaría de modelo sin preguntar, también hacia abajo.
- Si la organización bloquea un modelo, la documentación indica que la cabecera se ignora y el comando corre con el modelo de la sesión, sin aviso.

Donde más sentido tendría es en `/kit-cierre`, que cabe en un turno.
