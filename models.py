from pydantic import BaseModel, Field
from typing import Literal
from datetime import date, datetime


EstadoX01 = Literal["pendiente", "en_proceso", "ejecutado", "no_ejecutado"]


class X01Create(BaseModel):
    unidad: str = Field(..., min_length=3, max_length=100)
    descripcion: str = Field(..., min_length=5, max_length=300)
    fecha: date
    renglon: str = Field(..., min_length=1, max_length=10)
    solicitante: str = Field(..., min_length=3, max_length=100)


class X01Response(BaseModel):
    id: int
    unidad: str
    descripcion: str
    fecha: date
    renglon: str
    solicitante: str
    estado: EstadoX01


class EstadoUpdate(BaseModel):
    estado: EstadoX01


class MovimientoCreate(BaseModel):
    tipo: str = Field(..., min_length=3, max_length=100)
    detalle: str = Field(..., min_length=5, max_length=300)
    fecha_movimiento: datetime


class MovimientoResponse(BaseModel):
    id: int
    x01_id: int
    tipo: str
    detalle: str
    fecha_movimiento: datetime
