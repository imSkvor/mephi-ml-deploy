from typing import Any
import pickle
from pathlib import Path


class ModelHandler:
    def __init__(self, model_path: str) -> None:
        self.model_path = Path(model_path)
        self.model: Any = None

    def load(self) -> None:
        with open(self.model_path, "rb") as f:
            self.model = pickle.load(f)

    def predict(self, features: Any) -> Any:
        if self.model is None:
            raise ValueError("Model not loaded")
        return self.model.predict(features)

    def predict_proba(self, features: Any) -> Any:
        if self.model is None:
            raise ValueError("Model not loaded")
        return self.model.predict_proba(features)
