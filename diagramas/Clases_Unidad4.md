# Diagrama de clases — versión integradora

El esquema refleja las clases efectivamente implementadas. Los pedidos se representan mediante diccionarios y tablas SQLite, no mediante una clase Pedido independiente.

```mermaid
classDiagram
  class Producto {
    -int __id
    -str __nombre
    -str __categoria
    -int __precio_centavos
    -int __stock
    +cambiar_precio(valor)
    +ajustar_stock(cantidad)
    +como_dict()
  }
  class Carrito {
    -dict __lineas
    +agregar(producto_id, cantidad)
    +lineas
  }
  class RepositorioTienda {
    <<interface>>
    +listar_productos()
    +listar_categorias()
    +crear_producto()
    +cambiar_stock()
    +comprar()
    +listar_pedidos()
    +cancelar_pedido()
    +indicadores()
  }
  class RepositorioSQLite {
    -str __archivo
    +comprar()
    +cancelar_pedido()
    +indicadores()
  }
  class ServicioTienda {
    -RepositorioTienda __repo
    +confirmar_compra()
    +detalle_producto()
    +stock_bajo()
    +cancelar()
    +resumen()
  }
  class Manejador {
    +do_GET()
    +do_POST()
    +do_PATCH()
  }
  class ErrorNegocio {
    +codigo
    +http
    +mensaje
  }
  class ErrorValidacion
  class SinExistencias
  class NoEncontrado
  class EstadoInvalido
  RepositorioTienda <|-- RepositorioSQLite
  ServicioTienda --> RepositorioTienda : contrato
  ServicioTienda ..> Carrito : valida
  RepositorioSQLite ..> Producto : construye
  Manejador --> ServicioTienda : delega
  Manejador ..> ErrorNegocio : transforma en JSON
  ErrorNegocio <|-- ErrorValidacion
  ErrorNegocio <|-- SinExistencias
  ErrorNegocio <|-- NoEncontrado
  ErrorNegocio <|-- EstadoInvalido
```

## Concurrencia

```mermaid
sequenceDiagram
  participant A as Cliente A
  participant B as Cliente B
  participant S as ThreadingHTTPServer
  participant DB as SQLite
  Note over DB: Stock inicial 5
  par Solicitud A
    A->>S: POST pedido 4
  and Solicitud B
    B->>S: POST pedido 4
  end
  Note over S,DB: BEGIN IMMEDIATE serializa escrituras
  S->>DB: Primera compra: verificar y descontar 4
  DB-->>S: COMMIT; stock 1
  S-->>A: 201 confirmado (ejemplo)
  S->>DB: Segunda compra: verificar stock 1
  DB-->>S: ROLLBACK, no hay 4
  S-->>B: 409 stock insuficiente
  Note over DB: Stock final 1; un pedido
```

El ganador puede variar; los invariantes deben permanecer. Ejecutar concurrencia.bat usa una base temporal y un puerto libre.
