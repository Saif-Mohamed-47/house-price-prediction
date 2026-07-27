import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict_happy_path():
    payload = {
        "location": "thane",
        "carpet_area_sqft": 1200.0,
        "floor_num": 3.0,
        "bathroom": 2.0,
        "balcony": 1.0,
        "furnishing": "Semi-Furnished",
        "transaction": "Resale",
        "ownership": "Freehold",
        "facing": "East"
    }
    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "predicted_price" in data
    assert "formatted_price" in data
    assert data["predicted_price"] > 0

def test_predict_invalid_input_422():
    # Missing required fields and negative area
    payload = {
        "location": "thane",
        "carpet_area_sqft": -100.0,
        "floor_num": 3.0
        # missing bathrooms, balcony, furnishing, etc.
    }
    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 422
