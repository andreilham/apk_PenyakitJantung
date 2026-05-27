"""Orkestrasi diagnosa sistem pakar."""

from core.cf import aggregate_disease, cf_rule, interpret_cf
from core.rules import DISEASES, KNOWLEDGE_RULES, build_facts_from_form


def run_diagnosis(form_data: dict) -> dict:
    facts = build_facts_from_form(form_data)
    disease_symptoms: dict[str, list[float]] = {code: [] for code in DISEASES}
    matched_rules: list[dict] = []

    for rule in KNOWLEDGE_RULES:
        fact_value = facts.get(rule.code)
        if fact_value is None or fact_value != rule.match_value:
            continue
        cf = cf_rule(rule.mb, rule.ms)
        disease_symptoms[rule.disease].append(cf)
        matched_rules.append(
            {
                "Gejala / Fakta": rule.label,
                "Penyakit": DISEASES[rule.disease],
                "MB": rule.mb,
                "MS": rule.ms,
                "Nilai CF": round(cf, 3),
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

    primary_code, primary_data = max(scores.items(), key=lambda x: x[1]["cf"])
    return {
        "fakta": facts,
        "aturan_terpicu": matched_rules,
        "skor_penyakit": scores,
        "diagnosis_utama": {"kode": primary_code, **primary_data},
        "rekomendasi": _recommendations(primary_code, primary_data["cf"]),
        "input": form_data,
    }


def _recommendations(disease_code: str, cf_value: float) -> list[str]:
    if disease_code == "PJK" and cf_value >= 0.2:
        return [
            "Periksakan diri ke dokter spesialis jantung untuk pemeriksaan lanjut.",
            "Kurangi makanan berlemak, asin, dan manis berlebihan.",
            "Berhenti merokok jika masih aktif merokok.",
            "Lakukan aktivitas ringan sesuai anjuran tenaga medis.",
            "Pantau tekanan darah dan kolesterol secara berkala.",
        ]
    return [
        "Teruskan pola hidup sehat: makan teratur, olahraga, istirahat cukup.",
        "Lakukan pemeriksaan kesehatan rutin minimal sekali setahun.",
        "Kurangi rokok, alkohol, dan stres berlebihan.",
    ]
