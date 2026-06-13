import strawberry
from strawberry.types import Info
import models
from graphql_types import UserType, TicketType, UserEvent
from user_inputs import UserInput, TicketInput

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_user(self, info: Info, data: UserInput) -> UserType:
        db = info.context["db"]
        new_user = models.User(
            id=data.id, name=data.name, email=data.email, 
            puesto=data.puesto, antiguedad=data.antiguedad, area=data.area
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        user_data = UserType(
            id=new_user.id, name=new_user.name, email=new_user.email, 
            puesto=new_user.puesto, antiguedad=new_user.antiguedad, area=new_user.area
        )
        info.context["pubsub"].publish("USER_EVENTS", UserEvent(mutation="CREATED", node=user_data))
        return user_data

    @strawberry.mutation
    def update_user(self, info: Info, id: int, data: UserInput) -> UserType:
        db = info.context["db"]
        user = db.query(models.User).filter(models.User.id == id).first()
        if not user:
            raise Exception("Usuario no encontrado")
        
        user.name = data.name
        user.email = data.email
        user.puesto = data.puesto
        user.antiguedad = data.antiguedad
        user.area = data.area
        
        db.commit()
        db.refresh(user)
        return UserType(
            id=user.id, name=user.name, email=user.email, 
            puesto=user.puesto, antiguedad=user.antiguedad, area=user.area
        )

    @strawberry.mutation
    def create_ticket(self, info: Info, data: TicketInput) -> TicketType:
        db = info.context["db"]
        new_ticket = models.Ticket(
            titulo=data.titulo, 
            descripcion=data.descripcion,
            categoria=data.categoria, 
            prioridad=data.prioridad,
            pedido_id=data.pedidoId,
            cliente_id=data.clienteId,
            estado="Abierto"
        )
        db.add(new_ticket)
        db.commit()
        db.refresh(new_ticket)
        return TicketType(
            id=new_ticket.id, titulo=new_ticket.titulo, descripcion=new_ticket.descripcion,
            categoria=new_ticket.categoria, prioridad=new_ticket.prioridad, 
            estado=new_ticket.estado, pedido_id=new_ticket.pedido_id, cliente_id=new_ticket.cliente_id
        )