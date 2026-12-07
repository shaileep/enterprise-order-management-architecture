from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_valid_order():
    order = {
        "order_id": "ORD-1001",
        "customer_id": "CUST-101",
        "amount": 2500,
        "currency": "INR"
    }

    response = client.post("/orders", json=order)

    assert response.status_code == 200
    assert response.json()["order_id"] == "ORD-1001"


def test_order_with_invalid_amount():
    order = {
        "order_id": "ORD-1002",
        "customer_id": "CUST-102",
        "amount": -100,
        "currency": "INR"
    }

    response = client.post("/orders", json=order)

    assert response.status_code == 422
