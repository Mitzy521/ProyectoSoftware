from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Esquema del usuario
class UserSchema(BaseModel):
    id: int
    name: str
    email: str
    puesto: str
    antiguedad: int
    area: str

    class Config:
        from_attributes = True

# Esquema del ticket
class TicketBase(BaseModel):
    titulo: str
    descripcion: str
    categoria: str
    prioridad: str
    pedido_id: int
    cliente_id: int

class TicketCreate(TicketBase):
    pass

class TicketResponse(TicketBase):
    id: int
    estado: str
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    tecnico_id: Optional[int] = None

    class Config:
        from_attributes = True