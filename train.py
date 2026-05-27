"""Latih model Random Forest — python train.py"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"

FEATURE_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak", "slope",
]

COLUMN_ALIASES = {
    "usia": "age",
    "jenis_kelamin": "sex",
    "jenis_sakit_dada": "cp",
    "tekanan_darah": "trestbps",
    "kolesterol": "chol",
    "gula_darah": "fbs",
    "ekg": "restecg",
    "detak_jantung_maks": "thalach",
    "angina_olahraga": "exang",
    "penyakit_jantung": "target",
}


def main():
    files = list(DATA_DIR.glob("*.csv"))
    if not files:
        raise FileNotFoundError(f"Tidak ada CSV di {DATA_DIR}")

    csv_path = files[0]
    df = pd.read_csv(csv_path)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    for indo, eng in COLUMN_ALIASES.items():
        if indo in df.columns and eng not in df.columns:
            df.rename(columns={indo: eng}, inplace=True)

    target_col = next(
        (c for c in ("target", "num", "penyakit_jantung", "heart_disease", "class") if c in df.columns),
        df.columns[-1],
    )
    if df[target_col].dtype == object:
        df[target_col] = df[target_col].map(
            lambda x: 1 if str(x).lower() in ("1", "ya", "yes", "positif", "sakit") else 0
        )
    elif df[target_col].nunique() > 2:
        df[target_col] = (df[target_col] > 0).astype(int)

    available = [c for c in FEATURE_COLUMNS if c in df.columns]
    X = df[available].fillna(df[available].median())
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    print(f"Dataset: {csv_path.name}")
    print(f"Akurasi: {accuracy_score(y_test, pred):.2%}")
    print(classification_report(y_test, pred))

    MODEL_DIR.mkdir(exist_ok=True)
    out = MODEL_DIR / "heart_rf_model.joblib"
    joblib.dump(model, out)
    print(f"Model disimpan: {out}")


if __name__ == "__main__":
    main()
