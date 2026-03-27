# API de Seguimiento de Solicitudes X01

MVP técnico funcional para el control y seguimiento de solicitudes X01 del Departamento de Compras.

## Objetivo
Permitir registrar solicitudes, consultarlas, actualizar su estado y almacenar movimientos de seguimiento del flujo principal.

## Tecnologías
- Python
- FastAPI
- Pydantic
- Uvicorn

## Ejecución local

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

## Documentación interactiva
Disponible en:

- http://127.0.0.1:8000/docs

## Endpoints principales
- POST /x01
- GET /x01
- GET /x01/{x01_id}
- PATCH /x01/{x01_id}/estado
- POST /x01/{x01_id}/movimientos
- GET /x01/{x01_id}/movimientos

## Estructura del proyecto
- `app/`: código fuente de la API
- `docs/`: documentación técnica
- `docs/api/openapi.yaml`: contrato OpenAPI

## Estado del MVP
Funcional con almacenamiento temporal en memoria.
