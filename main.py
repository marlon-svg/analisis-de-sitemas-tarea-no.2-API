from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="API de Seguimiento de Solicitudes X01",
    description="MVP técnico funcional para registrar, consultar y dar seguimiento a solicitudes X01.",
    version="1.0.0",
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "API X01 funcionando correctamente",
        "docs": "/docs",
    }
