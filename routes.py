from fastapi import APIRouter, HTTPException
from typing import List
from .models import (
    X01Create,
    X01Response,
    EstadoUpdate,
    MovimientoCreate,
    MovimientoResponse,
)
from .store import store

router = APIRouter()


@router.post("/x01", response_model=X01Response, status_code=201)
def create_x01(payload: X01Create):
    return store.create_x01(payload)


@router.get("/x01", response_model=List[X01Response])
def list_x01():
    return store.list_x01()


@router.get("/x01/{x01_id}", response_model=X01Response)
def get_x01(x01_id: int):
    item = store.get_x01(x01_id)
    if not item:
        raise HTTPException(status_code=404, detail="Solicitud X01 no encontrada")
    return item


@router.patch("/x01/{x01_id}/estado", response_model=X01Response)
def update_estado(x01_id: int, payload: EstadoUpdate):
    item = store.update_estado(x01_id, payload)
    if not item:
        raise HTTPException(status_code=404, detail="Solicitud X01 no encontrada")
    return item


@router.post("/x01/{x01_id}/movimientos", response_model=MovimientoResponse, status_code=201)
def add_movimiento(x01_id: int, payload: MovimientoCreate):
    mov = store.add_movimiento(x01_id, payload)
    if not mov:
        raise HTTPException(status_code=404, detail="Solicitud X01 no encontrada")
    return mov


@router.get("/x01/{x01_id}/movimientos", response_model=List[MovimientoResponse])
def get_movimientos(x01_id: int):
    movimientos = store.get_movimientos(x01_id)
    if movimientos is None:
        raise HTTPException(status_code=404, detail="Solicitud X01 no encontrada")
    return movimientos
