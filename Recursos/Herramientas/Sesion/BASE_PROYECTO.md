# Base del proyecto y recepción de aportes

`base_proyecto.py` prepara los archivos comunes desde un plan acordado con la persona. No decide la estructura, el contenido de la memoria ni los permisos; tampoco inicializa Git. Sirve después del diagnóstico de iniciar o de aprobar una adopción. Usa la plantilla breve del kit instalado y la biblioteca estándar de Python (Python 3.11 o posterior).

## Preparar y aplicar la base

La IA presenta primero los destinos y contenidos para aprobación. El plan JSON lleva los siguientes campos; este ejemplo es sintético, no una propuesta de estructura para todos los proyectos:

```json
{
  "nombre": "Proyecto de ejemplo",
  "responsable": "Responsable humano",
  "fecha": "2026-11-28",
  "estado": "EN_EJECUCION",
  "decision": "D-1",
  "modalidad": "git",
  "bandeja": "Documentos/00 Aportes del usuario",
  "ruta_memoria": "MEMORIA_PERSISTENTE.md",
  "memoria": "# Memoria\n\n## Estado vigente — 2026-11-28\n\nPropósito y alcance acordados. Git pendiente de inicializar con autorización.",
  "protocolo_pausa": "Pendiente de acordar",
  "changelog": "documental",
  "claude": false,
  "carpetas": [],
  "fuentes": {
    "Alcance y orientación": "MEMORIA_PERSISTENTE.md",
    "Memoria persistente": "MEMORIA_PERSISTENTE.md",
    "Decisiones": "MEMORIA_PERSISTENTE.md, sección de decisiones",
    "Código o configuración": "Sin definir; no hay código todavía",
    "Pruebas y evidencia": "Pendiente de acordar"
  }
}
```

`modalidad` se elige por proyecto: `git` para originales revisados en Git, o `externo` para originales excluidos y un índice versionado. La modalidad externa requiere además `respaldo`, con la ubicación o medio declarado; no comprueba automáticamente que ese respaldo exista. README y registro de recepción permanecen en Git en ambas modalidades. No modifica originales ya versionados ni reescribe historial.

`changelog` admite `software`, `documental` o `ninguno`. Genera solo el encabezado y «Sin publicar», sin inventar una primera versión o entrega. El software registra cambios del producto; el documental registra documentos y propone etiquetas de entrega a la persona, según la [plantilla 13](../../Plantillas/13_CHANGELOG.md).

Desde la carpeta del proyecto, indicando la ruta de la herramienta del kit:

```text
python base_proyecto.py crear PLAN.json --proyecto RUTA
python base_proyecto.py crear PLAN.json --proyecto RUTA --aplicar
```

La primera orden simula sin crear carpetas. La segunda crea `AGENTS.md`, la memoria aprobada, `INICIO_PROYECTO.md`, la bandeja, su README y registro y `.gitattributes` con preservación de bytes. Agrega `CLAUDE.md` solo con `claude: true`, y `.gitignore` solo para la modalidad externa. No ejecuta Git ni crea commits.

Si existe algún destino, rechaza toda la operación antes de escribir. Para adoptar en un proyecto existente, `solo` permite enumerar los destinos ausentes aprobados, por ejemplo `"solo": ["CLAUDE.md"]`. Los archivos existentes, especialmente `.gitignore`, `.gitattributes` y reglas, requieren conciliación explícita fuera del generador. Nunca usarlo para reemplazar su contenido. Rechaza rutas absolutas, escapes, patrones y enlaces simbólicos/junctions. Un fallo de permisos durante la escritura puede dejar parte de la base creada: revisar lo que existe antes de repetir; no hay deshacer automático.

## Registrar y comprobar aportes

```text
python base_proyecto.py aportes BANDEJA --fecha AAAA-MM-DD --modalidad git
python base_proyecto.py aportes BANDEJA --fecha AAAA-MM-DD --modalidad externo --respaldo CARPETA
```

Estas órdenes solo leen. Entregan JSON con fecha, ruta relativa, bytes, SHA-256, modalidad, respaldo y revisión pendiente por archivo. La IA incorpora esas filas al registro de recepción, preservando sus entradas previas. No confundir inventariado con revisado: el contenido sigue siendo un antecedente que evaluar.

La segunda compara las copias bajo la misma ruta relativa en la carpeta de respaldo. Devuelve 1 si falta alguna o su huella difiere, 2 si hay un error de uso o acceso y 0 cuando las copias encontradas coinciden. Un respaldo sin archivos no acredita que haya recibido material. Nunca sustituye ni borra originales o copias. Para medios sin acceso local, mantener la verificación pendiente en el registro.

Con aportes sin clasificar, agregar a Git solo rutas revisadas, sin `git add -A` ni `git add .`. Excluir archivos no los respalda: verificar su copia y conservar el índice. Las pruebas usan proyectos temporales y datos sintéticos; falta observar el flujo en una recepción o adopción real. La revisión editorial es de IA, sin prueba de comprensión por otra persona.

Los patrones de exclusión y preservación se contrastaron con la documentación oficial de [gitignore](https://git-scm.com/docs/gitignore) y [gitattributes](https://git-scm.com/docs/gitattributes), consultada el 2026-11-28, y con Git local en una carpeta temporal con espacios.
