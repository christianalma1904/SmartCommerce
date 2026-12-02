"""Demostración reproducible de dos solicitudes HTTP concurrentes; BD temporal."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier, Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from servidor import crear_servidor
from smartcommerce.repositorio_sqlite import RepositorioSQLite
from smartcommerce.servicios import ServicioTienda


def peticion(base, ruta, metodo="GET", datos=None):
    cuerpo = None if datos is None else json.dumps(datos).encode("utf-8")
    req = Request(base + ruta, data=cuerpo, method=metodo,
                  headers={"Content-Type": "application/json"})
    try:
        respuesta = urlopen(req, timeout=20)
    except HTTPError as exc:
        respuesta = exc
    with respuesta as r:
        return r.code, json.loads(r.read())


def ejecutar():
    with TemporaryDirectory() as tmp:
        servicio = ServicioTienda(RepositorioSQLite(Path(tmp) / "demo.db"))
        servidor = crear_servidor(servicio, 0)
        hilo = Thread(target=servidor.serve_forever, daemon=True)
        hilo.start()
        base = f"http://127.0.0.1:{servidor.server_port}"
        try:
            codigo, _ = peticion(base, "/api/productos/1/stock", "PATCH", {"cantidad": 5})
            if codigo != 200:
                raise RuntimeError("No se pudo preparar inventario")
            barrera = Barrier(2)

            def comprar(cliente):
                # Ambos clientes se sincronizan antes de emitir la solicitud real.
                barrera.wait(timeout=10)
                codigo, datos = peticion(base, "/api/pedidos", "POST", {
                    "cliente": cliente, "pago": "APROBADO",
                    "lineas": [{"producto_id": 1, "cantidad": 4}]})
                return {"cliente": cliente, "http": codigo,
                        "resultado": datos.get("estado", datos.get("error"))}

            with ThreadPoolExecutor(max_workers=2) as pool:
                resultados = list(pool.map(comprar, ["Cliente A", "Cliente B"]))
            _, producto = peticion(base, "/api/productos/1")
            _, indicadores = peticion(base, "/api/indicadores")
            return {"stock_inicial": 5, "unidades_por_cliente": 4,
                    "solicitudes": resultados, "stock_final": producto["stock"],
                    "pedidos_confirmados": indicadores["pedidos_confirmados"]}
        finally:
            servidor.shutdown()
            servidor.server_close()
            hilo.join(timeout=3)


if __name__ == "__main__":
    resultado = ejecutar()
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    correcto = (sorted(x["http"] for x in resultado["solicitudes"]) == [201, 409]
                and resultado["stock_final"] == 1
                and resultado["pedidos_confirmados"] == 1)
    print("CONCURRENCIA: " + ("APROBADA" if correcto else "FALLIDA"))
    raise SystemExit(0 if correcto else 1)
