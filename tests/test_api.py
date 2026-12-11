
import pytest
from fastapi.testclient import TestClient

from app.api.main import app


# --------------------------------------------------
# TestClient Fixture
# --------------------------------------------------

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


# --------------------------------------------------
# 1. Health Check
# --------------------------------------------------

def test_health_check(client):

    response = client.get("/health")

    assert response.status_code == 200

    print("Health Check:", response.json())


# --------------------------------------------------
# 2. Late Delivery Prediction - Success
# --------------------------------------------------


def test_late_delivery_prediction_success(client):

    payload = {
        "total_item_price": 120.0,
        "total_freight_value": 15.0,
        "total_items": 1,
        "total_payment_value": 135.0,
        "estimated_lead_days": 15,

        # Missing fields
        "max_installments": 1,
        "purchase_month": 6,
        "purchase_day_of_week": 2,
        "purchase_hour": 14,
        "primary_payment_type": "credit_card",

        "primary_product_category": "health_beauty",
        "primary_seller_state": "SP",
        "customer_state": "RJ"
    }

    response = client.post(
        "/predict/late-delivery",
        json=payload
    )

    print("Late Delivery Response:", response.json())

    assert response.status_code == 200

    result = response.json()

    assert "late_delivery_probability" in result
    assert "risk_label" in result
    assert "threshold_used" in result

    assert 0 <= result["late_delivery_probability"] <= 1


# --------------------------------------------------
# 3. Late Delivery - Invalid Input
# --------------------------------------------------

def test_late_delivery_invalid_input(client):

    payload = {
        "total_item_price": -120,
        "total_freight_value": 15,
        "total_items": 1
    }

    response = client.post(
        "/predict/late-delivery",
        json=payload
    )

    assert response.status_code == 422


# --------------------------------------------------
# 4. Sentiment Analysis - Success
# --------------------------------------------------

def test_sentiment_analysis_success(client):

    payload = {
        "text": "O produto chegou antes do prazo e é de excelente qualidade!"
    }

    response = client.post(
        "/analyze/review",
        json=payload
    )

    print("Sentiment Response:", response.json())

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)
    assert "sentiment" in data
    assert "confidence" in data


# --------------------------------------------------
# 5. Sentiment Analysis - Empty Text
# --------------------------------------------------

def test_sentiment_empty_text(client):

    payload = {
        "text": ""
    }

    response = client.post(
        "/analyze/review",
        json=payload
    )

    print("Empty Text Response:", response.json())

    assert response.status_code in [200, 422]


# --------------------------------------------------
# 6. Delivery Duration Prediction
# --------------------------------------------------

def test_delivery_duration_prediction(client):

    payload = {
        "total_item_price": 120.0,
        "total_freight_value": 15.0,
        "total_items": 1,
        "total_payment_value": 135.0,
        "primary_product_category": "health_beauty",
        "primary_seller_state": "SP",
        "customer_state": "RJ",
        "purchase_month": 6,
        "purchase_weekday": 2,
        "purchase_day": 15
    }

    response = client.post(
        "/predict/delivery-duration",
        json=payload
    )

    print("Delivery Duration Response:", response.json())

    assert response.status_code == 200

    data = response.json()

    assert "estimated_delivery_days" in data
    assert isinstance(data["estimated_delivery_days"], int)
