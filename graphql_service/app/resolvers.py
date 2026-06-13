import strawberry
import models
from graphql_types import UserType, TicketType

def resolve_users(info):
    db = info.context["db"]
    return db.query(models.User).all()

def resolve_user(info, id: int):
    db = info.context["db"]
    return db.query(models.User).filter(models.User.id == id).first()

def resolve_tickets(info: strawberry.types.Info):
    db = info.context["db"]
    tickets = db.query(models.Ticket).all()
    return [TicketType(id=t.id, titulo=t.titulo, descripcion=t.descripcion, categoria=t.categoria, prioridad=t.prioridad, estado=t.estado, pedido_id=t.pedido_id, cliente_id=t.cliente_id) for t in tickets]