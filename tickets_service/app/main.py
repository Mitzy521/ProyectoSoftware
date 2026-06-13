from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from .database import get_db, engine
from . import models, crud, schemas
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = FastAPI(title="RetroVolt Tickets & Users Service")

models.Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/users", response_model=List[schemas.UserSchema], tags=["Usuarios"])
def read_users(db: Session = Depends(get_db)):
    return crud.get_all_users(db)

@app.post("/users", response_model=schemas.UserSchema, status_code=status.HTTP_201_CREATED, tags=["Usuarios"])
def sign_up_user(user: schemas.UserSchema, db: Session = Depends(get_db)):
    existing = crud.get_user_by_id(db, user_id=user.id)
    if existing:
        raise HTTPException(status_code=400, detail="El ID de usuario ya se encuentra registrado.")
    return crud.create_new_user(db, user_data=user)

@app.get("/tickets", response_model=List[schemas.TicketResponse], tags=["Tickets"])
def listar_tickets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_tickets(db, skip=skip, limit=limit)

@app.post("/tickets", response_model=schemas.TicketResponse, status_code=status.HTTP_201_CREATED, tags=["Tickets"])
def crear_nuevo_ticket(ticket: schemas.TicketCreate, db: Session = Depends(get_db)):
    return crud.create_ticket(db, ticket=ticket)