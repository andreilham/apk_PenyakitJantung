"""Klasifikasi ML opsional (Random Forest)."""

from pathlib import Path

import joblib
import pandas as pd

from core.maps import form_ke_dataset_numerik

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "heart_rf_model.joblib"
FEATURE_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak", "slope",
]


def model_available() -> bool:
    return MODEL_PATH.exists()


def predict_from_numeric(row: dict) -> dict:
    model = joblib.load(MODEL_PATH)
    df = pd.DataFrame([{col: row[col] for col in FEATURE_COLUMNS}])
    pred = int(model.predict(df)[0])
    proba = model.predict_proba(df)[0]
    return {
        "prediksi": pred,
        "label": "Terindikasi penyakit jantung" if pred == 1 else "Tidak terindikasi",
        "probabilitas_positif": round(float(proba[1]), 3),
        "probabilitas_negatif": round(float(proba[0]), 3),
    }


def form_to_numeric(form_data: dict) -> dict:
    return form_ke_dataset_numerik(form_data)
