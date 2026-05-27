"""Penyimpanan riwayat konsultasi lokal."""

import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORY_FILE = ROOT / "data" / "riwayat_konsultasi.json"


def _ensure_file():
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not HISTORY_FILE.exists():
        HISTORY_FILE.write_text("[]", encoding="utf-8")


def load_history() -> list[dict]:
    _ensure_file()
    return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))


def save_consultation(result: dict) -> dict:
    _ensure_file()
    history = load_history()
    entry = {
        "id": len(history) + 1,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "diagnosis": result["diagnosis_utama"]["nama"],
        "cf": result["diagnosis_utama"]["cf"],
        "label": result["diagnosis_utama"]["label"],
        "input_ringkas": {
            "usia": result["input"].get("usia"),
            "jenis_kelamin": result["input"].get("jenis_kelamin"),
            "jenis_nyeri_dada": result["input"].get("jenis_nyeri_dada"),
        },
        "detail": result,
    }
    history.insert(0, entry)
    HISTORY_FILE.write_text(json.dumps(history, indent=2, ensure_ascii=False), encoding="utf-8")
    return entry


def clear_history():
    _ensure_file()
    HISTORY_FILE.write_text("[]", encoding="utf-8")
