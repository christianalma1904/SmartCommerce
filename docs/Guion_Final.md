# Guiones — entrega integradora final

## Presentación en clase (6–8 min sugeridos)

1. **Portada y tema:** SmartCommerce, digitalización responsable del comercio minorista. Explica por qué elegiste e-commerce.
2. **Problema y objetivo:** evitar inconsistencias entre ventas y existencias; un flujo comercial verificable.
3. **Cronograma:** Unidad 1 planeación, Unidad 2 clases y datos, Unidad 3 encapsulación/interfaces/errores, Unidad 4 API y pruebas. Aclara que la asignación por tema es una reconstrucción.
4. **Arquitectura:** HTML/CSS/JS, Python, SQLite, fetch y JSON. Muestra Producto, Carrito y RepositorioTienda; explica map/filter/reduce.
5. **API:** enseña tabla de diez servicios. JSON es el formato de intercambio; GET consulta, POST crea o ejecuta una acción, PATCH modifica parcialmente.
6. **Resultados:** enseña test.bat y 28 pruebas aprobadas; comparación de compra, rechazo, cancelación y concurrencia.
7. **Aplicaciones y futuro 2030:** comercio, emprendimientos y patrón de inventario en otras áreas. Explica la visualización: API segura, datos, analítica, supervisión humana. IA es propuesta, no función actual.
8. **Implicaciones y decisión:** beneficios potenciales vs privacidad, brecha digital, seguridad y capacitación. No desplegar el prototipo; migrar solo cuando existan controles. Cierra con una reflexión personal sobre aprendizaje y dificultades.

## Video demostrativo (5–7 min sugeridos)

Antes de grabar: descargar versión final, extraer, ejecutar run.bat y abrir http://127.0.0.1:8000. Usar nombres ficticios. Mantener terminal abierta. Los ejemplos de stock inicial son de una base nueva: si ya usaste la aplicación, anota el stock real de tu demo y compara diferencias. No borres datos sin respaldo.

| Tiempo | Acción en pantalla | Narración orientativa |
|---|---|---|
| 0:00–0:25 | README y terminal | Presento la versión local 1.0; integra las cuatro unidades. |
| 0:25–1:05 | Catálogo, búsqueda, filtro categorías | Consultamos información real de SQLite a través de la API. |
| 1:05–1:45 | Agregar, cambiar cantidad, quitar y volver a agregar | El carrito conserva cantidades por producto; el total visible es orientativo. |
| 1:45–2:35 | Anotar stock, compra APROBADA de 2, administración | Se crea un pedido confirmado y el inventario baja dos unidades. Mostrar total e indicadores. |
| 2:35–3:15 | Compra RECHAZADA | El registro queda rechazado, el stock y las ventas confirmadas no cambian. |
| 3:15–3:55 | Cancelar pedido confirmado | El estado cambia y las dos unidades vuelven una vez; venta deja de contar. |
| 3:55–4:40 | Agregar producto ficticio y ajustar su stock a 3 | La lista se actualiza y aparece alerta de stock bajo. |
| 4:40–5:30 | Navegador: /api/productos/1 y /api/inventario/bajo-stock; luego /api/indicadores | Los dos nuevos servicios retornan JSON; enseñar también categorías, productos y pedidos si no se vieron. |
| 5:30–6:30 | test.bat; mostrar resultado y repositorio | Las pruebas verifican diez operaciones, respuestas HTTP y reglas de dominio. No es un sistema de producción. |

Para demostrar solicitudes de escritura, abrir F12 > Red/Network antes de hacer compra, alta, stock y cancelación; seleccionar una petición y mostrar método, estado y Response/Respuesta. Para los errores, consultar /api/productos/9999 (404) y mostrar las pruebas de JSON inválido y stock insuficiente. No usar tarjetas reales.

**Grabación:** OBS, Clipchamp o PowerPoint; video MP4 1080p, audio claro y pantalla legible. Entregar el enlace/archivo según el aula virtual. Revisar que no haya datos personales, tokens ni ventanas ajenas. Los videos aún deben ser grabados por el estudiante.

## Segmento obligatorio de concurrencia (6:30–7:30)

Abre una segunda terminal o ejecuta `concurrencia.bat`. Narra: «Dos clientes se sincronizan y emiten dos solicitudes HTTP reales de cuatro unidades. El stock inicial es cinco. El servidor procesa solicitudes con hilos, pero SQLite serializa las escrituras mediante BEGIN IMMEDIATE. Una compra obtiene 201 y otra 409; queda una unidad. La prueba es aislada y el ganador puede variar». Muestra el JSON y CONCURRENCIA: APROBADA. Cierra con `test.bat` y sus 28 pruebas. Explica que las cuatro de aceptación se ejecutan vía API; demuestra la interfaz manualmente en tu equipo.
