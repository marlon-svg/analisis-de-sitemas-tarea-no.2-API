from typing import Dict, List, Optional
from .models import X01Create, EstadoUpdate, MovimientoCreate


class InMemoryStore:
    def __init__(self):
        self.x01_data: Dict[int, dict] = {}
        self.movimientos: Dict[int, List[dict]] = {}
        self.x01_id_seq = 1
        self.mov_id_seq = 1

    def create_x01(self, data: X01Create) -> dict:
        record = {
            "id": self.x01_id_seq,
            "unidad": data.unidad,
            "descripcion": data.descripcion,
            "fecha": data.fecha,
            "renglon": data.renglon,
            "solicitante": data.solicitante,
            "estado": "pendiente",
        }
        self.x01_data[self.x01_id_seq] = record
        self.movimientos[self.x01_id_seq] = []
        self.x01_id_seq += 1
        return record

    def list_x01(self) -> List[dict]:
        return list(self.x01_data.values())

    def get_x01(self, x01_id: int) -> Optional[dict]:
        return self.x01_data.get(x01_id)

    def update_estado(self, x01_id: int, data: EstadoUpdate) -> Optional[dict]:
        if x01_id not in self.x01_data:
            return None
        self.x01_data[x01_id]["estado"] = data.estado
        return self.x01_data[x01_id]

    def add_movimiento(self, x01_id: int, data: MovimientoCreate) -> Optional[dict]:
        if x01_id not in self.x01_data:
            return None

        mov = {
            "id": self.mov_id_seq,
            "x01_id": x01_id,
            "tipo": data.tipo,
            "detalle": data.detalle,
            "fecha_movimiento": data.fecha_movimiento,
        }
        self.movimientos[x01_id].append(mov)
        self.mov_id_seq += 1
        return mov

    def get_movimientos(self, x01_id: int) -> Optional[List[dict]]:
        if x01_id not in self.x01_data:
            return None
        return self.movimientos[x01_id]


store = InMemoryStore()
