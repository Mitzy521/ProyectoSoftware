import pytest
from fastapi.testclient import TestClient
from main import app
from database import get_db
from models import User 

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    db = next(get_db())
    test_user = User(
        id=45, name="Test User", email="test@test.com", 
        puesto="Admin", antiguedad=1, area="Soporte"
    )
    if not db.query(User).filter(User.id == 45).first():
        db.add(test_user)
        db.commit()
    yield

def test_crear_ticket():
    payload = {
        "titulo": "Game Boy Advance",
        "descripcion": "Problema de pantalla",
        "categoria": "Reparación",
        "prioridad": "Media",
        "pedido_id": 202,
        "cliente_id": 45
    }
    response = client.post("/tickets", json=payload)
    assert response.status_code == 201
    assert response.json()["cliente_id"] == 45