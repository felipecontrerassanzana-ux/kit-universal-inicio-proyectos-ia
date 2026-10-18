# Anexo: respuesta a incidentes de seguridad

Anexo del módulo [instalación y mantenimiento recuperable](README.md). Recorrido para cuando un sistema ya intervenido por terceros, por ejemplo un sitio web con código malicioso, hay que limpiarlo y endurecerlo. Se aplica junto con el resto del módulo: inventario, vista previa, reversión y pruebas siguen valiendo aquí.

Viene de un solo caso real: la limpieza de un sitio WordPress comprometido. Por eso es un anexo y no un módulo propio; pasará a módulo si un segundo caso lo confirma. Sus pasos no se han probado en otro tipo de sistema.

## Antes de tocar nada

1. **Preservar la evidencia.** Copiar fuera del servidor, con fecha, los archivos sospechosos, los registros de acceso y errores, y la lista de usuarios y permisos, antes de borrar o modificar algo. Un borrado sin copia elimina la única prueba de qué pasó y por dónde entró.
2. **Delimitar el alcance y los permisos.** Qué sistemas se intervienen, con qué cuentas y qué acciones están autorizadas. Una delegación amplia del responsable sigue sin cubrir lo reservado: comunicar a terceros, gastar o publicar.
3. **Comprobar que se puede volver atrás.** Un respaldo restaurable de archivos y base de datos, y la versión anterior de lo que se vaya a actualizar. Ver «Secuencias seguras» en el módulo: el orden entre cambiar claves y respaldar importa.

## Durante la limpieza

4. **Contener primero.** Bloquear o quitar privilegios a las cuentas sospechosas antes de borrarlas. Borrar una cuenta con su contenido arrastra todo lo que creó: listar ese contenido antes, según la vista previa de borrado del módulo.
5. **Rotar todas las credenciales, no solo la comprometida.** Cuentas del sitio, base de datos, FTP y panel de control, claves de API, sales y claves secretas de la configuración, y el correo asociado. Un atacante con acceso pudo leerlas todas.
6. **Limpiar con vista previa y de a un cambio.** Cada archivo o cuenta que se borra queda listado y autorizado. Después de cada cambio, comprobar que el sistema sigue funcionando.

## Revisar fuera del sistema

7. **Lo que se ve desde afuera.** Resultados de buscadores con el nombre del dominio, páginas indexadas que no son del sitio, diferencias entre lo que ve un buscador y lo que ve un visitante, listas de sitios maliciosos y la reputación del correo del dominio. Un sitio limpio por dentro puede seguir dañado por fuera.

## Cerrar

8. **Comunicar al responsable o a la gerencia.** Qué pasó, qué se hizo, qué queda pendiente y qué riesgo persiste, en lenguaje claro. Qué se comunica, a quién y cuándo lo decide el responsable humano; comunicar a terceros está reservado.
9. **Verificar y registrar.** Comprobar desde afuera que el sitio quedó limpio y funcionando, registrar en la memoria y en decisiones lo hecho, y anotar qué endurecimiento queda como pendiente.
