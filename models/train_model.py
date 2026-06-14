from typing import Any
import pickle
import pandas as pd
from numpy import ndarray
from pandas import DataFrame
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score


def load_data(filepath: str) -> DataFrame:
    return pd.read_csv(filepath, sep = ",")


def preprocess_data(df: DataFrame) -> tuple[ndarray, ndarray]:
    X = df.drop(columns=["ID", "default.payment.next.month"]).values
    y = df["default.payment.next.month"].values
    return X, y


def train_model(X: ndarray, y: ndarray) -> tuple[Any, Any]:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train_scaled, y_train)

    y_pred = model.predict(X_test_scaled)
    y_proba = model.predict_proba(X_test_scaled)[:, 1]

    print(classification_report(y_test, y_pred))
    print(f"ROC-AUC: {roc_auc_score(y_test, y_proba):.4f}")

    return model, scaler


def save_model(model: Any, scaler: Any, filepath: str) -> None:
    model_package = {"model": model, "scaler": scaler}
    with open(filepath, "wb") as f:
        pickle.dump(model_package, f)


def main() -> None:
    df = load_data("data/UCI_Credit_Card.csv")
    X, y = preprocess_data(df)
    model, scaler = train_model(X, y)
    save_model(model, scaler, "models/model_v1.pkl")
    print("Model saved successfully")


if __name__ == "__main__":
    main()
