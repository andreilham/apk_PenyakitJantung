"""Basis pengetahuan sistem pakar penyakit jantung (Certainty Factor)."""

from dataclasses import dataclass


@dataclass
class SymptomRule:
    code: str
    label: str
    disease: str
    mb: float
    ms: float
    match_value: str | int | float | bool


DISEASES = {
    "PJK": "Penyakit Jantung Koroner",
    "SEHAT": "Tidak Terindikasi Penyakit Jantung",
}

# Aturan CF: gejala/fakta -> MB, MS per penyakit
# Dataset Kaggle/UCI umumnya memakai atribut serupa (usia, cp, chol, dll.)
KNOWLEDGE_RULES: list[SymptomRule] = [
    # Usia
    SymptomRule("usia_tua", "Usia ≥ 55 tahun", "PJK", 0.7, 0.1, True),
    SymptomRule("usia_muda", "Usia < 40 tahun", "SEHAT", 0.6, 0.2, True),
    # Jenis kelamin
    SymptomRule("lk", "Laki-laki", "PJK", 0.5, 0.2, "Laki-laki"),
    # Nyeri dada (cp)
    SymptomRule("cp_typical", "Nyeri dada typikal angina", "PJK", 0.85, 0.05, "Typical Angina"),
    SymptomRule("cp_atypical", "Nyeri dada atypical angina", "PJK", 0.65, 0.15, "Atypical Angina"),
    SymptomRule("cp_non", "Nyeri dada non-anginal", "PJK", 0.4, 0.3, "Non-anginal Pain"),
    SymptomRule("cp_asympt", "Tanpa gejala nyeri dada", "SEHAT", 0.55, 0.2, "Asymptomatic"),
    # Tekanan darah
    SymptomRule("td_tinggi", "Tekanan darah istirahat tinggi (≥140)", "PJK", 0.6, 0.2, True),
    SymptomRule("td_normal", "Tekanan darah normal (<120)", "SEHAT", 0.5, 0.25, True),
    # Kolesterol
    SymptomRule("chol_tinggi", "Kolesterol tinggi (≥240 mg/dl)", "PJK", 0.7, 0.15, True),
    SymptomRule("chol_normal", "Kolesterol normal (<200)", "SEHAT", 0.55, 0.2, True),
    # Gula darah puasa
    SymptomRule("fbs_tinggi", "Gula darah puasa tinggi (>120)", "PJK", 0.55, 0.25, True),
    # EKG
    SymptomRule("ekg_abnormal", "Hasil EKG abnormal", "PJK", 0.65, 0.2, True),
    SymptomRule("ekg_normal", "Hasil EKG normal", "SEHAT", 0.5, 0.25, True),
    # Detak jantung maksimum
    SymptomRule("thalach_rendah", "Detak jantung maksimum rendah (<120)", "PJK", 0.6, 0.2, True),
    SymptomRule("thalach_tinggi", "Detak jantung maksimum baik (≥150)", "SEHAT", 0.55, 0.2, True),
    # Angina olahraga
    SymptomRule("exang_ya", "Angina induksi olahraga", "PJK", 0.8, 0.1, True),
    SymptomRule("exang_tidak", "Tanpa angina olahraga", "SEHAT", 0.5, 0.25, False),
    # Oldpeak
    SymptomRule("oldpeak_tinggi", "Depresi ST (oldpeak) ≥ 2", "PJK", 0.75, 0.1, True),
    SymptomRule("oldpeak_rendah", "Depresi ST (oldpeak) < 1", "SEHAT", 0.55, 0.2, True),
    # ST slope
    SymptomRule("slope_flat", "Kemiringan ST datar (flat)", "PJK", 0.7, 0.15, "Flat"),
    SymptomRule("slope_up", "Kemiringan ST naik (upsloping)", "SEHAT", 0.6, 0.2, "Upsloping"),
    # Faktor risiko tambahan
    SymptomRule("merokok", "Perokok aktif / mantan perokok", "PJK", 0.65, 0.2, True),
    SymptomRule("obesitas", "BMI ≥ 30 (obesitas)", "PJK", 0.55, 0.25, True),
    SymptomRule("riwayat_keluarga", "Riwayat penyakit jantung di keluarga", "PJK", 0.7, 0.15, True),
    SymptomRule("diabetes", "Riwayat diabetes", "PJK", 0.6, 0.2, True),
    SymptomRule("olahraga_rutin", "Olahraga rutin ≥ 3x/minggu", "SEHAT", 0.6, 0.2, True),
]


def build_facts_from_form(data: dict) -> dict:
    """Ubah input form konsultasi menjadi fakta boolean/string."""
    usia = int(data.get("usia", 0))
    trestbps = int(data.get("trestbps", 0))
    chol = int(data.get("chol", 0))
    thalach = int(data.get("thalach", 0))
    oldpeak = float(data.get("oldpeak", 0))

    return {
        "usia_tua": usia >= 55,
        "usia_muda": usia < 40,
        "lk": data.get("sex") == "Laki-laki",
        "cp_typical": data.get("cp") == "Typical Angina",
        "cp_atypical": data.get("cp") == "Atypical Angina",
        "cp_non": data.get("cp") == "Non-anginal Pain",
        "cp_asympt": data.get("cp") == "Asymptomatic",
        "td_tinggi": trestbps >= 140,
        "td_normal": trestbps < 120,
        "chol_tinggi": chol >= 240,
        "chol_normal": chol < 200,
        "fbs_tinggi": data.get("fbs") is True,
        "ekg_abnormal": data.get("restecg") in ("Abnormal ST-T", "Hipertrofi ventrikel"),
        "ekg_normal": data.get("restecg") == "Normal",
        "thalach_rendah": thalach < 120,
        "thalach_tinggi": thalach >= 150,
        "exang_ya": data.get("exang") is True,
        "exang_tidak": data.get("exang") is False,
        "oldpeak_tinggi": oldpeak >= 2.0,
        "oldpeak_rendah": oldpeak < 1.0,
        "slope_flat": data.get("slope") == "Flat",
        "slope_up": data.get("slope") == "Upsloping",
        "merokok": data.get("merokok") is True,
        "obesitas": data.get("obesitas") is True,
        "riwayat_keluarga": data.get("riwayat_keluarga") is True,
        "diabetes": data.get("diabetes") is True,
        "olahraga_rutin": data.get("olahraga_rutin") is True,
    }
