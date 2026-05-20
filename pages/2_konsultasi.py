import streamlit as st

from backend.history import save_consultation
from backend.inference import run_diagnosis
from backend.ml_classifier import form_to_numeric, model_available, predict_from_numeric
from pages._shared import medical_disclaimer, page_header

page_header("Konsultasi", "Isi data pasien untuk proses diagnosa sistem pakar")

with st.form("form_konsultasi", clear_on_submit=False):
    st.subheader("Data Demografi")
    c1, c2, c3 = st.columns(3)
    with c1:
        nama = st.text_input("Nama pasien (opsional)", placeholder="Contoh: Budi")
        usia = st.number_input("Usia (tahun)", min_value=1, max_value=120, value=45)
    with c2:
        sex = st.selectbox("Jenis kelamin", ["Laki-laki", "Perempuan"])
        cp = st.selectbox(
            "Jenis nyeri dada",
            ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"],
        )
    with c3:
        trestbps = st.number_input("Tekanan darah istirahat (mm Hg)", 80, 250, 120)
        chol = st.number_input("Kolesterol serum (mg/dl)", 100, 600, 200)

    st.subheader("Parameter Klinis")
    c4, c5, c6 = st.columns(3)
    with c4:
        fbs = st.checkbox("Gula darah puasa > 120 mg/dl")
        restecg = st.selectbox(
            "Hasil EKG istirahat",
            ["Normal", "Abnormal ST-T", "Hipertrofi ventrikel"],
        )
        thalach = st.number_input("Detak jantung maksimum", 60, 220, 150)
    with c5:
        exang = st.checkbox("Angina induksi olahraga")
        oldpeak = st.number_input("Depresi ST olahraga (oldpeak)", 0.0, 10.0, 0.0, 0.1)
        slope = st.selectbox("Kemiringan ST", ["Upsloping", "Flat", "Downsloping"])
    with c6:
        st.markdown("**Faktor risiko tambahan**")
        merokok = st.checkbox("Perokok / mantan perokok")
        obesitas = st.checkbox("Obesitas (BMI ≥ 30)")
        riwayat_keluarga = st.checkbox("Riwayat penyakit jantung keluarga")
        diabetes = st.checkbox("Diabetes")
        olahraga_rutin = st.checkbox("Olahraga rutin ≥ 3x/minggu")

    submitted = st.form_submit_button("Proses Diagnosis", type="primary", use_container_width=True)

if submitted:
    form_data = {
        "nama": nama,
        "usia": usia,
        "sex": sex,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "merokok": merokok,
        "obesitas": obesitas,
        "riwayat_keluarga": riwayat_keluarga,
        "diabetes": diabetes,
        "olahraga_rutin": olahraga_rutin,
    }

    hasil = run_diagnosis(form_data)

    if model_available():
        try:
            numeric = form_to_numeric(form_data)
            hasil["ml_prediksi"] = predict_from_numeric(numeric)
        except Exception as e:
            hasil["ml_prediksi"] = {"error": str(e)}
    else:
        hasil["ml_prediksi"] = None

    save_consultation(hasil)
    st.session_state.hasil_diagnosis = hasil
    st.session_state.form_data = form_data
    st.success("Diagnosis selesai! Buka halaman Hasil Diagnosis.")
    st.balloons()

medical_disclaimer()
