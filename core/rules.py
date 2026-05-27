"""Basis pengetahuan Certainty Factor."""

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

KNOWLEDGE_RULES: list[SymptomRule] = [
    SymptomRule("usia_tua", "Usia 55 tahun ke atas", "PJK", 0.7, 0.1, True),
    SymptomRule("usia_muda", "Usia di bawah 40 tahun", "SEHAT", 0.6, 0.2, True),
    SymptomRule("lk", "Jenis kelamin laki-laki", "PJK", 0.5, 0.2, "Laki-laki"),
    SymptomRule("cp_typical", "Keluhan angina typikal", "PJK", 0.85, 0.05, "Angina typikal"),
    SymptomRule("cp_atypical", "Keluhan angina atipikal", "PJK", 0.65, 0.15, "Angina atipikal"),
    SymptomRule("cp_non", "Keluhan nyeri non-angina", "PJK", 0.4, 0.3, "Nyeri non-angina"),
    SymptomRule("cp_asympt", "Tidak ada keluhan nyeri dada", "SEHAT", 0.55, 0.2, "Tidak ada keluhan nyeri dada"),
    SymptomRule("td_tinggi", "Tekanan darah istirahat tinggi (≥140 mmHg)", "PJK", 0.6, 0.2, True),
    SymptomRule("td_normal", "Tekanan darah normal (<120 mmHg)", "SEHAT", 0.5, 0.25, True),
    SymptomRule("chol_tinggi", "Kolesterol tinggi (≥240 mg/dl)", "PJK", 0.7, 0.15, True),
    SymptomRule("chol_normal", "Kolesterol normal (<200 mg/dl)", "SEHAT", 0.55, 0.2, True),
    SymptomRule("fbs_tinggi", "Gula darah puasa di atas 120 mg/dl", "PJK", 0.55, 0.25, True),
    SymptomRule("ekg_abnormal", "Hasil EKG tidak normal", "PJK", 0.65, 0.2, True),
    SymptomRule("ekg_normal", "Hasil EKG normal", "SEHAT", 0.5, 0.25, True),
    SymptomRule("thalach_rendah", "Detak jantung maksimum rendah (<120 bpm)", "PJK", 0.6, 0.2, True),
    SymptomRule("thalach_tinggi", "Detak jantung maksimum baik (≥150 bpm)", "SEHAT", 0.55, 0.2, True),
    SymptomRule("exang_ya", "Ada angina saat aktivitas fisik", "PJK", 0.8, 0.1, True),
    SymptomRule("exang_tidak", "Tidak ada angina saat aktivitas", "SEHAT", 0.5, 0.25, False),
    SymptomRule("oldpeak_tinggi", "Penurunan segmen ST tinggi (≥2)", "PJK", 0.75, 0.1, True),
    SymptomRule("oldpeak_rendah", "Penurunan segmen ST rendah (<1)", "SEHAT", 0.55, 0.2, True),
    SymptomRule("slope_flat", "Kemiringan segmen ST datar", "PJK", 0.7, 0.15, "Datar (flat)"),
    SymptomRule("slope_up", "Kemiringan segmen ST meningkat", "SEHAT", 0.6, 0.2, "Meningkat (upsloping)"),
    SymptomRule("merokok", "Perokok aktif atau mantan perokok", "PJK", 0.65, 0.2, True),
    SymptomRule("obesitas", "Indeks massa tubuh ≥ 30", "PJK", 0.55, 0.25, True),
    SymptomRule("riwayat_keluarga", "Ada riwayat penyakit jantung di keluarga", "PJK", 0.7, 0.15, True),
    SymptomRule("diabetes", "Riwayat diabetes", "PJK", 0.6, 0.2, True),
    SymptomRule("olahraga_rutin", "Olahraga teratur minimal 3 kali seminggu", "SEHAT", 0.6, 0.2, True),
]

LABEL_DATASET = {
    "age": "Usia",
    "sex": "Jenis kelamin",
    "cp": "Jenis nyeri dada",
    "trestbps": "Tekanan darah istirahat",
    "chol": "Kolesterol",
    "fbs": "Gula darah puasa",
    "restecg": "Hasil EKG",
    "thalach": "Detak jantung maksimum",
    "exang": "Angina saat aktivitas",
    "oldpeak": "Penurunan segmen ST",
    "slope": "Kemiringan segmen ST",
    "target": "Status penyakit jantung",
}


def build_facts_from_form(data: dict) -> dict:
    usia = int(data.get("usia", 0))
    tekanan = int(data.get("tekanan_darah", 0))
    kolesterol = int(data.get("kolesterol", 0))
    detak = int(data.get("detak_jantung_maks", 0))
    penurunan_st = float(data.get("penurunan_st", 0))
    ekg = data.get("hasil_ekg", "")
    kemiringan = data.get("kemiringan_st", "")
    ekg_abnormal = ekg in ("Gangguan gelombang ST-T", "Hipertrofi otot jantung")

    return {
        "usia_tua": usia >= 55,
        "usia_muda": usia < 40,
        "lk": data.get("jenis_kelamin") == "Laki-laki",
        "cp_typical": data.get("jenis_nyeri_dada") == "Angina typikal",
        "cp_atypical": data.get("jenis_nyeri_dada") == "Angina atipikal",
        "cp_non": data.get("jenis_nyeri_dada") == "Nyeri non-angina",
        "cp_asympt": data.get("jenis_nyeri_dada") == "Tidak ada keluhan nyeri dada",
        "td_tinggi": tekanan >= 140,
        "td_normal": tekanan < 120,
        "chol_tinggi": kolesterol >= 240,
        "chol_normal": kolesterol < 200,
        "fbs_tinggi": data.get("gula_darah_tinggi") is True,
        "ekg_abnormal": ekg_abnormal,
        "ekg_normal": ekg == "Normal",
        "thalach_rendah": detak < 120,
        "thalach_tinggi": detak >= 150,
        "exang_ya": data.get("angina_olahraga") is True,
        "exang_tidak": data.get("angina_olahraga") is False,
        "oldpeak_tinggi": penurunan_st >= 2.0,
        "oldpeak_rendah": penurunan_st < 1.0,
        "slope_flat": kemiringan == "Datar (flat)",
        "slope_up": kemiringan == "Meningkat (upsloping)",
        "merokok": data.get("merokok") is True,
        "obesitas": data.get("obesitas") is True,
        "riwayat_keluarga": data.get("riwayat_keluarga") is True,
        "diabetes": data.get("diabetes") is True,
        "olahraga_rutin": data.get("olahraga_rutin") is True,
    }
