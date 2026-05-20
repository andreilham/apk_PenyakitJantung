"""Orkestrasi diagnosa sistem pakar."""

from backend.certainty_factor import aggregate_disease, cf_rule, combine_cf, interpret_cf
from backend.knowledge_base import DISEASES, KNOWLEDGE_RULES, build_facts_from_form


def run_diagnosis(form_data: dict) -> dict:
    """Jalankan inferensi CF dari data form konsultasi."""
    facts = build_facts_from_form(form_data)
    disease_symptoms: dict[str, list[float]] = {code: [] for code in DISEASES}
    matched_rules: list[dict] = []

    for rule in KNOWLEDGE_RULES:
        fact_value = facts.get(rule.code)
        if fact_value is None:
            continue
        if fact_value != rule.match_value:
            continue

        cf = cf_rule(rule.mb, rule.ms)
        disease_symptoms[rule.disease].append(cf)
        matched_rules.append(
            {
                "gejala": rule.label,
                "penyakit": DISEASES[rule.disease],
                "mb": rule.mb,
                "ms": rule.ms,
                "cf": round(cf, 3),
            }
        )

    scores = {}
    for code, name in DISEASES.items():
        cf_total = aggregate_disease(disease_symptoms[code])
        label, level = interpret_cf(cf_total)
        scores[code] = {
            "nama": name,
            "cf": round(cf_total, 3),
            "label": label,
            "level": level,
        }

    primary = max(scores.items(), key=lambda x: x[1]["cf"])
    primary_code, primary_data = primary

    rekomendasi = _recommendations(primary_code, primary_data["cf"])

    return {
        "fakta": facts,
        "aturan_terpicu": matched_rules,
        "skor_penyakit": scores,
        "diagnosis_utama": {
            "kode": primary_code,
            **primary_data,
        },
        "rekomendasi": rekomendasi,
        "input": form_data,
    }


def _recommendations(disease_code: str, cf_value: float) -> list[str]:
    if disease_code == "PJK" and cf_value >= 0.2:
        return [
            "Segera konsultasi ke dokter spesialis jantung untuk pemeriksaan lanjutan (EKG, treadmill test, dll.).",
            "Kurangi konsumsi makanan berlemak dan tinggi gula.",
            "Hindari rokok dan kelola stres.",
            "Lakukan aktivitas fisik ringan sesuai anjuran dokter.",
            "Pantau tekanan darah dan kolesterol secara berkala.",
        ]
    return [
        "Pertahankan pola hidup sehat: diet seimbang, olahraga teratur, dan tidur cukup.",
        "Lakukan pemeriksaan kesehatan rutin minimal setahun sekali.",
        "Hindari faktor risiko: rokok, obesitas, dan stres berlebihan.",
    ]
