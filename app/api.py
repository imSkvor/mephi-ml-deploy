from flask import Flask, request, jsonify
from typing import Any
import pickle
import numpy as np
from numpy.typing import NDArray

app = Flask(__name__)

expected_features = [
    "LIMIT_BAL", "SEX", "EDUCATION", "MARRIAGE", "AGE",
    "PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6",
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3", "BILL_AMT4", "BILL_AMT5", "BILL_AMT6",
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3", "PAY_AMT4", "PAY_AMT5", "PAY_AMT6",
]

model: Any = None
scaler: Any = None


def load_model() -> tuple[Any, Any]:
    with open("models/model_v1.pkl", "rb") as f:
        model_package = pickle.load(f)
    return model_package["model"], model_package["scaler"]


model, scaler = load_model()


@app.route("/predict", methods = ["POST"])
def predict() -> tuple[Any, int]:
    try:
        data = request.get_json()

        missing_features = [f for f in expected_features if f not in data]
        if missing_features:
            return jsonify({"error": f"Missing features: {missing_features}"}), 400


        features = preprocess_input(data)
        features_scaled = scaler.transform(features)
        
        prediction = model.predict(features_scaled)
        probability = model.predict_proba(features_scaled)[0][1]

        return jsonify(
            {
                "prediction": int(prediction[0]),
                "probability": float(probability),
                "model_version": "v1",
            }
        ), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/health", methods = ["GET"])
def health() -> tuple[Any, int]:
    return jsonify({"status": "healthy"}), 200


def preprocess_input(data: dict[str, Any]) -> NDArray[np.float64]:
    features = np.array([data[key] for key in expected_features]).reshape(1, -1)
    return features


if __name__ == "__main__":
    app.run(host = "0.0.0.0", port = 5000, debug = False)
