import strawberry

@strawberry.input
class UserInput:
    id: int
    name: str
    email: str
    puesto: str
    antiguedad: int
    area: str

@strawberry.input
class TicketInput:
    titulo: str
    descripcion: str
    categoria: str
    prioridad: str
    pedidoId: int
    clienteId: int