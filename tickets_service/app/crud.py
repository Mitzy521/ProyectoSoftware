from sqlalchemy.orm import Session
from . import models
from . import schemas

# Usuarios
def get_all_users(db: Session):
    return db.query(models.User).all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_new_user(db: Session, user_data: schemas.UserSchema):
    db_user = models.User(
        id=user_data.id,
        name=user_data.name,
        email=user_data.email,
        puesto=user_data.puesto,
        antiguedad=user_data.antiguedad,
        area=user_data.area
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Tickets
def get_tickets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Ticket).offset(skip).limit(limit).all()

def get_ticket_by_id(db: Session, ticket_id: int):
    return db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

def create_ticket(db: Session, ticket: schemas.TicketCreate):
    db_ticket = models.Ticket(
        titulo=ticket.titulo,
        descripcion=ticket.descripcion,
        categoria=ticket.categoria,
        prioridad=ticket.prioridad,
        pedido_id=ticket.pedido_id,
        cliente_id=ticket.cliente_id
    )
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket