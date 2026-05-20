"""Klasifikasi ML opsional (Random Forest) dari dataset Kaggle."""

from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "heart_rf_model.joblib"
FEATURE_COLUMNS = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
]


def model_available() -> bool:
    return MODEL_PATH.exists()


def load_model():
    if not model_available():
        raise FileNotFoundError(
            f"Model belum ada di {MODEL_PATH}. Jalankan: python scripts/train_model.py"
        )
    return joblib.load(MODEL_PATH)


def predict_from_numeric(row: dict) -> dict:
    """Prediksi dengan model RF (fitur numerik seperti dataset UCI)."""
    model = load_model()
    df = pd.DataFrame([{col: row[col] for col in FEATURE_COLUMNS}])
    pred = int(model.predict(df)[0])
    proba = model.predict_proba(df)[0]
    return {
        "prediksi": pred,
        "label": "Terindikasi" if pred == 1 else "Tidak Terindikasi",
        "probabilitas_positif": round(float(proba[1]), 3),
        "probabilitas_negatif": round(float(proba[0]), 3),
    }


def form_to_numeric(form_data: dict) -> dict:
    """Konversi input form ke format numerik dataset."""
    sex_map = {"Laki-laki": 1, "Perempuan": 0}
    cp_map = {
        "Typical Angina": 0,
        "Atypical Angina": 1,
        "Non-anginal Pain": 2,
        "Asymptomatic": 3,
    }
    restecg_map = {"Normal": 0, "Abnormal ST-T": 1, "Hipertrofi ventrikel": 2}
    slope_map = {"Upsloping": 0, "Flat": 1, "Downsloping": 2}

    return {
        "age": int(form_data["usia"]),
        "sex": sex_map[form_data["sex"]],
        "cp": cp_map[form_data["cp"]],
        "trestbps": int(form_data["trestbps"]),
        "chol": int(form_data["chol"]),
        "fbs": 1 if form_data.get("fbs") else 0,
        "restecg": restecg_map[form_data["restecg"]],
        "thalach": int(form_data["thalach"]),
        "exang": 1 if form_data.get("exang") else 0,
        "oldpeak": float(form_data["oldpeak"]),
        "slope": slope_map[form_data["slope"]],
    }
