from fastapi import FastAPI
import uvicorn
from infrastructure.api.v1.endpoints import users

app = FastAPI(
    title="User Service API",
    description="CRUD Microservicio de Usuarios - Puerto 8001",
    version="1.0.0"
)

app.include_router(users.router)

@app.get("/")
def root():
    return {
        "service": "User Service",
        "port": 8001,
        "endpoints": {
            "POST /users/": "Crear usuario",
            "GET /users/": "Listar usuarios",
            "GET /users/{id}": "Consultar usuario",
            "PUT /users/{id}": "Actualizar usuario",
            "DELETE /users/{id}": "Eliminar usuario"
        }
    }

if __name__ == "__main__":
    print("🚀 User Service iniciando en puerto 8001...")
    uvicorn.run(
        "main_user:app",
        host="0.0.0.0",
        port=8001,
        reload=True
    )