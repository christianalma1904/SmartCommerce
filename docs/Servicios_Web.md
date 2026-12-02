# Servicios web — SmartCommerce v1.0

**URL local:** http://127.0.0.1:8000  
**Formato:** JSON UTF-8, `Content-Type: application/json`.  
**Alcance:** prototipo académico; no publicar en Internet.

## Contrato de operaciones HTTP

| N.º | Método | Ruta | Función | Éxito |
|---:|---|---|---|---|
| 1 | GET | /api/productos | Listar catálogo | 200 |
| 2 | GET | /api/categorias | Listar categorías | 200 |
| 3 | GET | /api/productos/{id} | Consultar producto individual | 200 |
| 4 | GET | /api/inventario/bajo-stock | Consultar alertas de stock ≤ 5 | 200 |
| 5 | POST | /api/productos | Crear producto | 201 |
| 6 | PATCH | /api/productos/{id}/stock | Ajustar existencias | 200 |
| 7 | POST | /api/pedidos | Registrar compra con pago ficticio | 201 |
| 8 | GET | /api/pedidos | Consultar historial | 200 |
| 9 | POST | /api/pedidos/{id}/cancelar | Cancelar y reponer existencias una vez | 200 |
| 10 | GET | /api/indicadores | Consultar dashboard | 200 |

El conteo corresponde a **10 operaciones de negocio distintas**, aunque algunos recursos comparten ruta con diferentes métodos. Los servicios 3 y 4 se incorporaron en la entrega final; se demuestran directamente desde el navegador o terminal. Los otros ocho son consumidos por la interfaz.

## Serialización

`json.loads` transforma el cuerpo UTF-8 de la solicitud en un objeto Python. `json.dumps(..., ensure_ascii=False)` serializa la respuesta a JSON, y JavaScript utiliza `JSON.stringify` y `response.json()`. El nombre correcto del formato es JSON (JavaScript Object Notation), no JASON.

Ejemplo de creación de pedido, **datos ficticios**:

```json
{"cliente":"Cliente Demo","pago":"APROBADO","lineas":[{"producto_id":1,"cantidad":2}]}
```

Ejemplo ilustrativo de resultado parcial en una base nueva:

```json
{"id":1,"cliente":"Cliente Demo","estado":"CONFIRMADO","total_centavos":9180}
```

La respuesta completa contiene además los detalles del pedido. El precio se calcula en el servidor en centavos de dólar, no se confía en el total enviado por el cliente. Un pago RECHAZADO crea un registro de pedido rechazado sin descontar inventario. HTTP 201 indica creación de registro, no aprobación financiera.

## Cuerpos de escritura

- POST /api/productos: {"nombre":"Producto Demo","categoria_id":1,"precio_centavos":1000,"stock":3}.
- PATCH /api/productos/1/stock: {"cantidad":7}.
- POST /api/pedidos: ejemplo anterior; pago APROBADO o RECHAZADO.
- POST /api/pedidos/1/cancelar: {} (usar ID real de un pedido confirmado).

## Errores y pruebas

400: JSON mal formado o dato inválido. 404: recurso/ruta inexistente. 409: stock insuficiente o cancelación repetida. 500: error interno inesperado. Se devuelve un objeto con `error` y `mensaje`.

En una base de prueba aislada, las 12 pruebas de dominio, 12 HTTP y 4 de aceptación por API pasaron: 28/28. Ejecutar `test.bat` o `python -m unittest discover -s backend/tests -p "test_*.py" -v`.

Referencias: [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html), [Python JSON](https://docs.python.org/3/library/json.html), [Python http.server](https://docs.python.org/3/library/http.server.html).
