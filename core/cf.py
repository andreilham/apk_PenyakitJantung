"""Mesin inferensi Certainty Factor."""


def cf_rule(mb: float, ms: float) -> float:
    return mb - ms


def combine_cf(cf_old: float, cf_new: float) -> float:
    return cf_old + cf_new * (1 - cf_old)


def aggregate_disease(symptom_cfs: list[float]) -> float:
    if not symptom_cfs:
        return 0.0
    total = symptom_cfs[0]
    for cf in symptom_cfs[1:]:
        total = combine_cf(total, cf)
    return max(-1.0, min(1.0, total))


def interpret_cf(value: float) -> tuple[str, str]:
    if value >= 0.8:
        return "Sangat yakin", "danger"
    if value >= 0.5:
        return "Yakin", "warning"
    if value >= 0.2:
        return "Cukup yakin", "info"
    if value > 0:
        return "Kurang yakin", "secondary"
    if value == 0:
        return "Netral", "secondary"
    return "Tidak terindikasi", "success"
