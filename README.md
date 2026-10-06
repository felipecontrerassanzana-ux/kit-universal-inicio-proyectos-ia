# Kit Universal de Inicio de Proyectos con IA

Versión 2.4.4 · 2026-10-05. Metodología neutral e independiente de proveedor, modelo y disciplina. Incluye una referencia ejecutable Windows seleccionable; la metodología no obliga a utilizar esa plataforma. No contiene datos operativos privados de otros proyectos.

## Puerta de entrada

El kit es autónomo respecto de otros proyectos: documentación y [núcleo técnico con pruebas](04_Recursos_Reutilizables/Codigo/Nucleo_Recuperable_Windows/README.md) viajan en esta carpeta. Para distribuir la biblioteca completa, conservar las rutas de sus componentes vigentes. El código Windows requiere Windows PowerShell, no carpetas del proyecto de origen.

Abrir [el iniciador](00_INICIADOR_PARA_ORQUESTADOR.md), reemplazar la ruta y copiar su bloque al chat. El kit puede permanecer como referencia externa de solo lectura.

## Organización por función

| Espacio | Función | Uso |
|---|---|---|
| [01_Inicio_Universal](01_Inicio_Universal/README.md) | Recepción, alcance, reglas, memoria y pausa | Núcleo común |
| [02_Metodos_Transversales](02_Metodos_Transversales/README.md) | Investigación, análisis, comparación y organización | Selección por pregunta |
| [03_Modulos_Especializados](03_Modulos_Especializados/README.md) | Documentación, productos y soluciones, web, procesos y montaje recuperable de sistemas | Selección por requerimiento |
| [04_Recursos_Reutilizables](04_Recursos_Reutilizables/README.md) | Plantillas, código de referencia y pruebas | Selección según necesidad |
| Historico/ | Versiones anteriores y respaldo | Consulta para comparación o recuperación |

## Secuencia

1. Leer el núcleo universal y las reglas propias del proyecto. Diagnosticar en solo lectura e inventariar.
2. Presentar propósito, alcance, fuentes, vacíos, estructura recomendada y primera acción; no crear carpetas antes de esa respuesta.
3. Identificar módulos y métodos pertinentes. Un proyecto puede combinar módulos; no tiene que leerlos todos.
4. Dentro de autorización documental disponible, instanciar matriz, memoria, decisiones y demás documentos necesarios, con pendientes explícitos.
5. Completar recepción persistida. No confundirla con autorización de diseño, desarrollo o publicación.
6. Mantener coherencia y continuidad; aplicar protocolo de pausa/retoma cuando corresponda.

## Adaptación

La biblioteca del kit no es la estructura de carpetas del proyecto. Adaptar el componente 03 del núcleo, escogiendo una única organización. No copiar toda la biblioteca, respaldos o módulos innecesarios a cada proyecto. Puede conservarse una referencia al kit y registrar versión y módulos utilizados.

### Dos modalidades de distribución

- **Biblioteca completa:** compartir los componentes vigentes manteniendo su árbol y rutas relativas. Historico es opcional para una distribución de uso; no forma parte de las instrucciones actuales. Conservar atribuciones/licencias del código incluido.
- **Paquete seleccionado para un proyecto:** incluir el núcleo y los módulos, métodos, recursos y documentos enlazados que necesite. Mantener rutas relativas o adaptarlas y comprobarlas. Preparar un índice propio de lo incluido para que los selectores generales no apunten a módulos ausentes. Si se incluye la referencia Windows, incorporar sus scripts, pruebas, documentación, huellas y metadatos necesarios; no basta copiar un README.

En ambos casos registrar versión, selección y dependencias. Una copia seleccionada no es toda la biblioteca; comprobar que pueda utilizarse sin el proyecto de origen. No sobrescribir una estructura existente ni migrarla por estética.

La conversación no es la única fuente de verdad. Preservar fundamentos y fuentes, con corte vigente y estado verificable. Históricos son consultables, pero no instrucciones vigentes. La reorganización del kit no actualiza automáticamente proyectos existentes.

El [módulo de instalación, configuración y mantenimiento recuperable](03_Modulos_Especializados/Instalacion_y_Mantenimiento_Recuperable/README.md) aporta criterios de ejecución técnica, no una garantía de funcionamiento ni un método completo de desarrollo de software. Utiliza las fichas existentes y exige validar cada sistema en su entorno.

## Organización de resultados por módulo

Los cinco módulos describen dónde guardar sus resultados y cuándo crear las carpetas. Integrarlos con el [mapa único de ubicación](01_Inicio_Universal/03_ESTRUCTURA_BASE_CARPETAS.md), sin crear cinco proyectos dentro de uno. La selección queda registrada en la matriz y el checklist; la creación sigue dependiendo del alcance autorizado.

## Estructura propia y crecimiento del proyecto

Cada recepción debe proponer un árbol propio completo para el alcance conocido y explicar sus carpetas, sin confundirlo con la biblioteca del kit. La creación es progresiva y autorizada. Al crecer o cambiar la información, evaluar si el esquema sigue siendo adecuado; mantener o ajustar con fundamento y reflejarlo en fuentes de continuidad. Aplicar el componente 03 para la revisión evolutiva.

## Distribución y colaboración mediante Git

El contenido versionable conserva núcleo, métodos, módulos y recursos. `Historico/` permanece solo como respaldo local y está excluido junto con logs y temporales. El historial de cambios distribuido está en CHANGELOG y en los commits que se creen.

Para comenzar, usar el iniciador y reemplazar las rutas del proyecto y del kit por las del entorno actual. Revisar [colaboración](CONTRIBUTING.md) y [seguridad](SECURITY.md) antes de contribuir. Las plantillas de GitHub están en `.github/`.

Licencia de distribución pendiente: no se otorgan permisos nuevos sobre el código incluido. Conservar atribuciones y comprobar derechos antes de publicar como código abierto. Repositorio privado autorizado: [kit-universal-inicio-proyectos-ia](https://github.com/felipecontrerassanzana-ux/kit-universal-inicio-proyectos-ia), en la cuenta seleccionada por el responsable. Rama principal: `main`. La distribución pública y licencia permanecen pendientes.
