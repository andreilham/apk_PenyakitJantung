"""Opsi form & pemetaan ke format dataset."""

OPSI_JENIS_KELAMIN = ["Laki-laki", "Perempuan"]
OPSI_NYERI_DADA = [
    "Angina typikal",
    "Angina atipikal",
    "Nyeri non-angina",
    "Tidak ada keluhan nyeri dada",
]
OPSI_EKG = ["Normal", "Gangguan gelombang ST-T", "Hipertrofi otot jantung"]
OPSI_KEMIRINGAN_ST = ["Meningkat (upsloping)", "Datar (flat)", "Menurun (downsloping)"]

_MAP_JK = {"Laki-laki": 1, "Perempuan": 0}
_MAP_NYERI = {
    "Angina typikal": 0,
    "Angina atipikal": 1,
    "Nyeri non-angina": 2,
    "Tidak ada keluhan nyeri dada": 3,
}
_MAP_EKG = {"Normal": 0, "Gangguan gelombang ST-T": 1, "Hipertrofi otot jantung": 2}
_MAP_ST = {"Meningkat (upsloping)": 0, "Datar (flat)": 1, "Menurun (downsloping)": 2}


def form_ke_dataset_numerik(form: dict) -> dict:
    return {
        "age": int(form["usia"]),
        "sex": _MAP_JK[form["jenis_kelamin"]],
        "cp": _MAP_NYERI[form["jenis_nyeri_dada"]],
        "trestbps": int(form["tekanan_darah"]),
        "chol": int(form["kolesterol"]),
        "fbs": 1 if form.get("gula_darah_tinggi") else 0,
        "restecg": _MAP_EKG[form["hasil_ekg"]],
        "thalach": int(form["detak_jantung_maks"]),
        "exang": 1 if form.get("angina_olahraga") else 0,
        "oldpeak": float(form["penurunan_st"]),
        "slope": _MAP_ST[form["kemiringan_st"]],
    }
