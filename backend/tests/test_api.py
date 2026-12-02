"""Pruebas HTTP reales, con puerto efímero y base de datos aislada."""
import json
import sys
import threading
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from servidor import crear_servidor
from smartcommerce.repositorio_sqlite import RepositorioSQLite
from smartcommerce.servicios import ServicioTienda


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        servicio = ServicioTienda(RepositorioSQLite(Path(self.tmp.name) / "api.db"))
        self.server = crear_servidor(servicio, 0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.addCleanup(self.detener)
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def detener(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)

    def llamada(self, ruta, metodo="GET", datos=None, codigo=200, crudo=None):
        cuerpo = crudo if crudo is not None else (json.dumps(datos).encode() if datos is not None else None)
        req = Request(self.base + ruta, data=cuerpo, method=metodo,
                      headers={"Content-Type": "application/json"})
        try:
            respuesta = urlopen(req, timeout=5)
        except HTTPError as exc:
            respuesta = exc
        with respuesta as r:
            self.assertEqual(r.code, codigo)
            self.assertEqual(r.headers.get_content_type(), "application/json")
            return json.loads(r.read().decode("utf-8"))

    def compra(self, pago="APROBADO", cantidad=2, codigo=201):
        return self.llamada("/api/pedidos", "POST", {"cliente": "Cliente Demo",
            "pago": pago, "lineas": [{"producto_id": 1, "cantidad": cantidad}]}, codigo)

    def test_catalogo(self):
        self.assertEqual(len(self.llamada("/api/productos")), 8)

    def test_categorias(self):
        self.assertEqual(len(self.llamada("/api/categorias")), 3)

    def test_detalle_producto(self):
        self.assertEqual(self.llamada("/api/productos/1")["id"], 1)
        self.llamada("/api/productos/9999", codigo=404)

    def test_stock_bajo(self):
        d = self.llamada("/api/inventario/bajo-stock")
        self.assertEqual(d["umbral"], 5)
        self.assertEqual(len(d["productos"]), 2)
        self.assertTrue(all(p["stock"] <= 5 for p in d["productos"]))

    def test_alta_producto(self):
        p = self.llamada("/api/productos", "POST", {"nombre": "Producto Demo",
            "categoria_id": 1, "precio_centavos": 1000, "stock": 3}, 201)
        self.assertEqual(self.llamada(f"/api/productos/{p['id']}")["stock"], 3)

    def test_actualizar_stock(self):
        self.llamada("/api/productos/1/stock", "PATCH", {"cantidad": 7})
        self.assertEqual(self.llamada("/api/productos/1")["stock"], 7)
        self.llamada("/api/productos/1/stock", "PATCH", {"cantidad": -1}, 400)

    def test_compra_aprobada(self):
        p = self.compra()
        self.assertEqual(p["estado"], "CONFIRMADO")
        self.assertEqual(p["total_centavos"], 9180)
        self.assertEqual(self.llamada("/api/productos/1")["stock"], 10)

    def test_compra_rechazada(self):
        self.assertEqual(self.compra("RECHAZADO")["estado"], "RECHAZADO")
        self.assertEqual(self.llamada("/api/productos/1")["stock"], 12)

    def test_pedidos(self):
        p = self.compra()
        self.assertEqual(self.llamada("/api/pedidos")[0]["id"], p["id"])

    def test_cancelar_pedido(self):
        p = self.compra()
        ruta = f"/api/pedidos/{p['id']}/cancelar"
        self.llamada(ruta, "POST", {})
        self.llamada(ruta, "POST", {}, 409)
        self.assertEqual(self.llamada("/api/productos/1")["stock"], 12)

    def test_indicadores(self):
        self.compra()
        self.compra("RECHAZADO")
        i = self.llamada("/api/indicadores")
        self.assertEqual(i["pedidos_confirmados"], 1)
        self.assertEqual(i["ventas_centavos"], 9180)

    def test_errores_json_y_stock(self):
        self.llamada("/api/pedidos", "POST", codigo=400, crudo=b"{")
        self.compra(cantidad=99, codigo=409)
        self.assertEqual(self.llamada("/api/pedidos"), [])
        self.llamada("/api/no-existe", codigo=404)
