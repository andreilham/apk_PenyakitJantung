"""
Alternatif frontend Flask (API + halaman web sederhana).
Jalankan: python flask_app.py
"""

from pathlib import Path

from flask import Flask, jsonify, render_template, request

from backend.history import load_history, save_consultation
from backend.inference import run_diagnosis
from backend.ml_classifier import form_to_numeric, model_available, predict_from_numeric

app = Flask(__name__, template_folder="templates", static_folder="static")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/diagnose", methods=["POST"])
def api_diagnose():
    data = request.get_json(force=True)
    hasil = run_diagnosis(data)
    if model_available():
        try:
            hasil["ml_prediksi"] = predict_from_numeric(form_to_numeric(data))
        except Exception:
            hasil["ml_prediksi"] = None
    save_consultation(hasil)
    return jsonify(hasil)


@app.route("/api/history")
def api_history():
    return jsonify(load_history())


@app.route("/api/rules")
def api_rules():
    from backend.knowledge_base import DISEASES, KNOWLEDGE_RULES
    from backend.certainty_factor import cf_rule

    rules = [
        {
            "gejala": r.label,
            "penyakit": DISEASES[r.disease],
            "mb": r.mb,
            "ms": r.ms,
            "cf": cf_rule(r.mb, r.ms),
        }
        for r in KNOWLEDGE_RULES
    ]
    return jsonify(rules)


if __name__ == "__main__":
    Path("templates").mkdir(exist_ok=True)
    app.run(debug=True, port=5000)
