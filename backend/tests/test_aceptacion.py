"""Aceptación automatizada por API: recorridos completos y concurrencia HTTP."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo_concurrencia import ejecutar, peticion
from servidor import crear_servidor
from smartcommerce.repositorio_sqlite import RepositorioSQLite
from smartcommerce.servicios import ServicioTienda


class TestAceptacion(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        servicio = ServicioTienda(RepositorioSQLite(Path(tmp.name) / "aceptacion.db"))
        servidor = crear_servidor(servicio, 0)
        hilo = Thread(target=servidor.serve_forever, daemon=True)
        hilo.start()
        self.base = f"http://127.0.0.1:{servidor.server_port}"

        def cerrar():
            servidor.shutdown()
            servidor.server_close()
            hilo.join(timeout=3)

        self.addCleanup(cerrar)

    def llamar(self, ruta, metodo="GET", datos=None, esperado=200):
        codigo, respuesta = peticion(self.base, ruta, metodo, datos)
        self.assertEqual(codigo, esperado)
        return respuesta

    def test_aceptacion_ciclo_compra_cancelacion(self):
        producto = self.llamar("/api/productos")[0]
        ruta = f"/api/productos/{producto['id']}"
        compra = {"cliente": "Cliente Demo", "pago": "APROBADO", "lineas": [
            {"producto_id": producto["id"], "cantidad": 2}]}
        pedido = self.llamar("/api/pedidos", "POST", compra, 201)
        self.assertEqual(pedido["estado"], "CONFIRMADO")
        self.assertEqual(self.llamar(ruta)["stock"], producto["stock"] - 2)
        self.assertEqual(self.llamar("/api/indicadores")["ventas_centavos"], producto["precio_centavos"] * 2)
        self.assertEqual(self.llamar("/api/pedidos")[0]["id"], pedido["id"])
        self.llamar(f"/api/pedidos/{pedido['id']}/cancelar", "POST", {})
        self.assertEqual(self.llamar(ruta)["stock"], producto["stock"])
        self.assertEqual(self.llamar("/api/indicadores")["ventas_centavos"], 0)

    def test_aceptacion_gestion_inventario(self):
        categoria = self.llamar("/api/categorias")[0]
        p = self.llamar("/api/productos", "POST", {"nombre": "Producto Aceptacion",
            "categoria_id": categoria["id"], "precio_centavos": 1500, "stock": 8}, 201)
        self.llamar(f"/api/productos/{p['id']}/stock", "PATCH", {"cantidad": 3})
        alertas = self.llamar("/api/inventario/bajo-stock")["productos"]
        self.assertIn({"nombre": "Producto Aceptacion", "stock": 3}, alertas)
        self.assertEqual(self.llamar("/api/indicadores")["total_productos"], 9)

    def test_aceptacion_recursos_web(self):
        for ruta, tipo in [("/", "text/html"), ("/styles.css", "text/css"), ("/app.js", "application/javascript")]:
            with urlopen(self.base + ruta, timeout=5) as r:
                self.assertEqual(r.status, 200)
                self.assertEqual(r.headers.get_content_type(), tipo)
                self.assertTrue(r.read())

    def test_aceptacion_concurrencia_http(self):
        resultado = ejecutar()
        self.assertEqual(sorted(x["http"] for x in resultado["solicitudes"]), [201, 409])
        self.assertEqual(resultado["stock_final"], 1)
        self.assertEqual(resultado["pedidos_confirmados"], 1)
