from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    puesto = Column(String(50), nullable=False)
    antiguedad = Column(Integer, nullable=False)
    area = Column(String(50), nullable=False)

    tickets = relationship("Ticket", back_populates="cliente")

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150), nullable=False)
    descripcion = Column(String(255), nullable=False)
    categoria = Column(String(50), nullable=False)
    prioridad = Column(String(20), nullable=False)
    estado = Column(String(20), default="Abierto")
    pedido_id = Column(Integer, nullable=False)
    cliente_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    cliente = relationship("User", back_populates="tickets")