# Architecture

## Descripción general
La solución utiliza una arquitectura simple por capas para implementar el MVP del flujo principal del sistema.

## Bloques principales
- **FastAPI App**: expone los endpoints HTTP.
- **Routes**: define operaciones del flujo de negocio.
- **Models**: valida requests y responses con Pydantic.
- **Store**: almacena temporalmente la información en memoria.

## Responsabilidades
### API / Router
Recibir solicitudes HTTP, validar rutas y devolver respuestas.

### Models
Garantizar que la entrada y la salida tengan estructura correcta.

### Store
Administrar la lógica básica del flujo y mantener los datos en memoria.

## Decisión arquitectónica justificada
Se decidió usar **almacenamiento en memoria** en lugar de una base de datos porque el objetivo del MVP es demostrar el flujo principal del negocio con una API funcional y fácil de ejecutar localmente. Esta decisión reduce complejidad técnica y permite enfocarse en endpoints, validación y documentación. En una siguiente iteración podría reemplazarse por PostgreSQL o SQL Server.

## Diagrama Mermaid

```mermaid
flowchart TD
    A[Cliente / Swagger / Postman] --> B[FastAPI app]
    B --> C[Routes]
    C --> D[Models Pydantic]
    C --> E[Store en memoria]
    E --> F[Solicitudes X01]
    E --> G[Movimientos]
```
