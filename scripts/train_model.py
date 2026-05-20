"""
Latih model Random Forest dari dataset Kaggle.
Letakkan file CSV di folder data/ (nama bebas, *.csv pertama yang ditemukan).
"""

import sys
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"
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

# Mapping nama kolom Indonesia -> UCI (jika dataset memakai bahasa Indonesia)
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
    "target": "target",
    "penyakit_jantung": "target",
}


def find_csv() -> Path:
    files = list(DATA_DIR.glob("*.csv"))
    if not files:
        raise FileNotFoundError(
            f"Tidak ada CSV di {DATA_DIR}. Unduh dataset Kaggle dan simpan di folder data/."
        )
    return files[0]


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    for indo, eng in COLUMN_ALIASES.items():
        if indo in df.columns and eng not in df.columns:
            df.rename(columns={indo: eng}, inplace=True)
    return df


def detect_target(df: pd.DataFrame) -> str:
    for col in ("target", "num", "penyakit_jantung", "heart_disease", "class"):
        if col in df.columns:
            return col
    return df.columns[-1]


def main():
    csv_path = find_csv()
    print(f"Menggunakan dataset: {csv_path.name}")

    df = normalize_columns(pd.read_csv(csv_path))
    target_col = detect_target(df)

    # Binarisasi target jika perlu
    if df[target_col].dtype == object:
        df[target_col] = df[target_col].map(
            lambda x: 1 if str(x).lower() in ("1", "ya", "yes", "positif", "sakit") else 0
        )
    elif df[target_col].nunique() > 2:
        df[target_col] = (df[target_col] > 0).astype(int)

    available = [c for c in FEATURE_COLUMNS if c in df.columns]
    if len(available) < len(FEATURE_COLUMNS):
        missing = set(FEATURE_COLUMNS) - set(available)
        print(f"Peringatan: kolom tidak ditemukan {missing}. Menggunakan: {available}")

    X = df[available].fillna(df[available].median())
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    acc = accuracy_score(y_test, pred)
    print(f"Akurasi: {acc:.2%}")
    print(classification_report(y_test, pred))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    out = MODEL_DIR / "heart_rf_model.joblib"
    joblib.dump(model, out)
    print(f"Model disimpan: {out}")


if __name__ == "__main__":
    main()
