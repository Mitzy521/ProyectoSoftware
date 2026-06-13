from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base
import datetime

# Usuarios
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    puesto = Column(String(50), nullable=False)
    antiguedad = Column(Integer, nullable=False)
    area = Column(String(50), nullable=False)

# Tickets
class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    descripcion = Column(Text, nullable=False)
    categoria = Column(String(50), nullable=False)
    prioridad = Column(String(20), nullable=False)
    estado = Column(String(20), default="Abierto")
    pedido_id = Column(Integer, nullable=False)
    cliente_id = Column(Integer, nullable=False)
    tecnico_id = Column(Integer, nullable=True)
    fecha_creacion = Column(DateTime, default=datetime.datetime.now)
    fecha_actualizacion = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)