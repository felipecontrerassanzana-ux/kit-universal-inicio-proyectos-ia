# Anexo: respuesta a incidentes de seguridad

Anexo del módulo [instalación y mantenimiento recuperable](README.md). Recorrido para cuando un sistema ya intervenido por terceros, por ejemplo un sitio web con código malicioso, hay que limpiarlo y endurecerlo. Se aplica junto con el resto del módulo: inventario, vista previa, reversión y pruebas siguen valiendo aquí.

Viene de un solo caso real: la limpieza de un sitio WordPress comprometido, en un hosting compartido. Por eso es un anexo y no un módulo propio; pasará a serlo si un segundo caso, de otro tipo, lo confirma. Sus pasos no se han probado en otro tipo de sistema.

## Antes de tocar nada

1. **Preservar la evidencia, empezando por los registros.** Los registros de acceso y errores del servidor se borran o se rotan solos al cabo de pocos días: copiarlos es lo primero y lo más urgente. Después, copiar fuera del servidor, con fecha, los archivos sospechosos, y la lista de usuarios y permisos, antes de borrar o modificar algo. Un borrado sin copia elimina la única prueba de qué pasó y por dónde entró.
2. **Delimitar el alcance y los permisos.** Qué sistemas se intervienen, con qué cuentas y qué acciones están autorizadas. Una delegación amplia del responsable sigue sin cubrir lo reservado: comunicar a terceros, gastar o publicar.
3. **Comprobar que se puede volver atrás.** Un respaldo restaurable de archivos y base de datos, y la versión anterior de lo que se vaya a actualizar. Ver «Secuencias seguras» en el módulo: el orden entre cambiar claves y respaldar importa.

## Durante la limpieza

4. **Contener primero.** Bloquear o quitar privilegios a las cuentas sospechosas antes de borrarlas. Borrar una cuenta con su contenido arrastra todo lo que creó: listarlo antes, según la vista previa de borrado del módulo.
5. **Rotar todas las credenciales, no solo la comprometida.** Cuentas del sitio, base de datos, FTP y panel de control, claves de API, las sales y los secretos de la configuración, y el correo asociado. Un atacante con acceso pudo leerlas todas.
6. **Revisar la causa humana, fuera del sistema.** Una clave robada suele venir del equipo desde el que se administraba: puede estar comprometido, y las claves guardadas en su navegador, expuestas. Cambiar las claves desde un equipo limpio y avisar al responsable para que revise el otro.
7. **Limpiar con vista previa y de a un cambio.** Cada archivo o cuenta que se borra queda listado y autorizado. Después de cada cambio, comprobar que el sistema sigue funcionando.

## Revisar fuera del sistema

8. **Lo que se ve desde afuera.** Los resultados de buscadores con el nombre del dominio, las páginas indexadas y los mapas del sitio que no son propios. La diferencia entre lo que ve un buscador y lo que ve una persona. Las listas de sitios maliciosos. Y la reputación del correo, con sus registros SPF, DKIM y DMARC. Un sitio limpio por dentro puede seguir dañado por fuera.

## Endurecer

9. **Después de limpiar, no antes.** Activar la verificación en dos pasos en las cuentas de administración. Bloquear la edición de código desde el panel, que en WordPress se hace con la constante `DISALLOW_FILE_EDIT`. Actualizar los componentes según las «Secuencias seguras» del módulo y quitar lo que no se usa.

## Cerrar

10. **Comunicar al responsable o a la gerencia.** Qué pasó, qué se hizo, qué queda pendiente y qué riesgo persiste, en lenguaje claro. Qué se comunica, a quién y cuándo lo decide el responsable humano; comunicar a terceros está reservado. Para redactarlo, el método de narrativa, «Informes según quién firma y quién lee», y la [plantilla de informe ejecutivo](../../04_Recursos_Reutilizables/Plantillas/12_INFORME_EJECUTIVO.md).
11. **Verificar y registrar.** Comprobar desde afuera que el sitio quedó limpio y funcionando, registrar en la memoria y en decisiones lo hecho, y anotar qué endurecimiento queda como pendiente.
