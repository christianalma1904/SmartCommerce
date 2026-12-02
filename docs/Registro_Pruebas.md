# Registro de pruebas — SmartCommerce v1.0

**Tipo:** pruebas unitarias y de integración de dominio con `unittest` (biblioteca estándar de Python).  
**Entorno de ejecución verificado:** Python 3.13 en entorno de prueba; en Windows se prevé Python 3.10 o superior.  
**Comando:** `python -m unittest discover -s backend/tests -p "test_*.py" -v`.

## Casos implementados

| Prueba | Verifica |
|---|---|
| `test_encapsulacion_y_validacion_precio` | `Producto` impide cambiar precio o stock sin validar |
| `test_carrito_usa_diccionario_encapsulado` | el carrito consolida cantidades y protege su estructura |
| `test_interfaz_abstracta_no_instanciable` | `RepositorioTienda` exige implementación concreta |
| `test_catalogo_categorias` | lectura del catálogo y categorías persistidas |
| `test_crear_producto_y_stock` | alta y actualización con validación |
| `test_compra_aprobada_resta_stock_y_total` | pedido confirmado y descuento correcto |
| `test_pago_rechazado_no_descontar` | no resta inventario ni suma ingresos |
| `test_stock_insuficiente_rollback` | error controlado, sin pedido parcial |
| `test_cancelacion_repone_una_sola_vez` | reembolso de inventario idempotente |
| `test_validaciones_solicitudes` | errores ante datos inválidos |
| `test_dos_compras_simultaneas_no_sobrevenden` | solo se confirma una compra cuando dos clientes compiten por stock 5 |
| `test_precios_historicos_conservados` | detalle del pedido conserva valor histórico |

## Resultados

En el entorno de elaboración, **12 pruebas de 12 superadas** tras corregir el manejo inicial de transacciones de creación de esquema. Esta corrección es parte del aprendizaje: la ejecución de `executescript` maneja el estado transaccional de forma distinta al uso de `BEGIN IMMEDIATE` empleado en las compras.

**Alcance de la evidencia:** estas pruebas comprueban la capa de dominio y persistencia, no equivalen a un análisis exhaustivo de seguridad, carga, accesibilidad, experiencia de usuario o compatibilidad entre navegadores. Debe grabarse además la interfaz funcionando para completar la entrega del docente.

**Reproducción en la computadora del estudiante:** después de descargar la nueva versión, ejecutar `test.bat` y mostrar en video el resultado obtenido **en su propio equipo**.

## Validación final de servicios web (02/12/2026)

Se ejecutó `python -m unittest discover -s backend/tests -p "test_*.py" -v` en una copia local con backend original idéntico al de GitHub y las modificaciones de v1.0. Resultado: **28 pruebas ejecutadas, 28 aprobadas**; 12 de dominio/persistencia, 12 HTTP y 4 de aceptación por API. Las pruebas HTTP usan un servidor en puerto efímero y base SQLite temporal; no modifican la base de la demo.

Se verificaron los 10 servicios, contenido application/json, estados 200/201/400/404/409, compra aprobada/rechazada, cancelación y stock, alertas, historial e indicadores. La suite no evalúa usuarios reales, seguridad de producción ni rendimiento a gran escala. Ejecutar nuevamente `test.bat` en el equipo de presentación.

## Ampliación de Unidad 4: concurrencia, aceptación y optimización

El servidor usa ThreadingHTTPServer para atender solicitudes en hilos. Cada transacción obtiene su conexión SQLite; BEGIN IMMEDIATE serializa escrituras y la condición SQL stock >= cantidad añade una defensa contra sobreventa. Dos clientes sincronizados mediante Barrier solicitan 4 unidades de un stock de 5: una respuesta HTTP 201, otra HTTP 409; stock final 1 y un pedido confirmado. El orden del ganador varía. Ejecutar `concurrencia.bat` o `python backend/demo_concurrencia.py`; no modifica la base habitual.

Las pruebas de aceptación automatizadas verifican, por HTTP, el ciclo de compra/cancelación, gestión de inventario y alertas, disponibilidad de HTML/CSS/JS y concurrencia. **28/28 pruebas aprobadas** en Python 3.13.5 (8,843 s en una ejecución, no benchmark). La prueba independiente de concurrencia también pasó. No se validó un recorrido completo mediante navegador: Chromium bloqueó la URL local por una política del entorno de prueba. Se debe comprobar manualmente la interfaz en el equipo del estudiante; no es un fallo demostrado de la aplicación.

Errores y correcciones: el avance previo tenía un problema al combinar executescript con una transacción activa, corregido separando creación del esquema y datos iniciales. La prueba del conflicto de stock devuelve 409 y la cancelación repetida 409, comportamientos esperados. El error JSON 400 también es esperado. Se corrigió la errata 12/11 del informe anterior. Las optimizaciones aplicadas son agregación SQL, precios enteros en centavos, validación de datos y transacciones cortas; no se afirman mejoras de rendimiento medidas.

[Diagrama de clases y secuencia](../diagramas/Clases_Unidad4.md).
