from typing import Any
import pytest
from app.api import app, preprocess_input, expected_features
import numpy as np


@pytest.fixture
def client() -> Any:
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint(client: Any) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_predict_endpoint(client: Any) -> None:
    test_data = {
        "LIMIT_BAL": 20000,
        "SEX": 1,
        "EDUCATION": 2,
        "MARRIAGE": 1,
        "AGE": 25,
        "PAY_0": -1,
        "PAY_2": -1,
        "PAY_3": -1,
        "PAY_4": -1,
        "PAY_5": -1,
        "PAY_6": -1,
        "BILL_AMT1": 0.0,
        "BILL_AMT2": 0.0,
        "BILL_AMT3": 0.0,
        "BILL_AMT4": 0.0,
        "BILL_AMT5": 0.0,
        "BILL_AMT6": 0.0,
        "PAY_AMT1": 0.0,
        "PAY_AMT2": 0.0,
        "PAY_AMT3": 0.0,
        "PAY_AMT4": 0.0,
        "PAY_AMT5": 0.0,
        "PAY_AMT6": 0.0,
    }

    response = client.post("/predict", json = test_data, content_type = "application/json")
    
    # Выводим ошибку для отладки
    if response.status_code != 200:
        print(f"Error response: {response.get_json()}")
    
    assert response.status_code == 200

    result = response.get_json()
    assert "prediction" in result
    assert "probability" in result
    assert "model_version" in result


def test_preprocess_input() -> None:
    test_data = {feature: 0.0 for feature in expected_features}
    features = preprocess_input(test_data)
    assert features.shape == (1, len(expected_features))
    assert np.all(features == 0.0)
