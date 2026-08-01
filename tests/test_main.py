from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "smart Expense Tracker API is running!"
    }

def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200