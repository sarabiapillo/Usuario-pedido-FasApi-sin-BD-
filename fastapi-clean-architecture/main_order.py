from fastapi import FastAPI
import uvicorn
from infrastructure.api.v1.endpoints import products

app = FastAPI(
    title="Order Service API",
    description="CRUD Microservicio de Pedidos - Puerto 8002",
    version="1.0.0"
)

app.include_router(products.router)

@app.get("/")
def root():
    return {
        "service": "Order Service",
        "port": 8002,
        "endpoints": {
            "POST /products/": "Crear pedido",
            "GET /products/": "Listar pedidos",
            "GET /products/{id}": "Consultar pedido",
            "PUT /products/{id}": "Actualizar pedido",
            "DELETE /products/{id}": "Eliminar pedido"
        }
    }

if __name__ == "__main__":
    print("🚀 Order Service iniciando en puerto 8002...")
    uvicorn.run(
        "main_order:app",
        host="0.0.0.0",
        port=8002,
        reload=True
    )