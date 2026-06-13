import strawberry
from typing import List, Optional
import models

@strawberry.type
class UserEvent:
    mutation: str
    node: "UserType"

@strawberry.type
class UserType:
    id: int
    name: str
    email: str
    puesto: str
    antiguedad: int
    area: str

    @strawberry.field
    def tickets(self, info: strawberry.types.Info) -> List["TicketType"]:
        db = info.context["db"]
        items = db.query(models.Ticket).filter(models.Ticket.cliente_id == self.id).all()
        return [TicketType(id=t.id, titulo=t.titulo, descripcion=t.descripcion, categoria=t.categoria, prioridad=t.prioridad, estado=t.estado, pedido_id=t.pedido_id, cliente_id=t.cliente_id) for t in items]

@strawberry.type
class TicketType:
    id: int
    titulo: str
    descripcion: str
    categoria: str
    prioridad: str
    estado: str
    pedido_id: int
    cliente_id: int