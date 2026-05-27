import streamlit as st

from core.engine import run_diagnosis
from core.maps import OPSI_EKG, OPSI_JENIS_KELAMIN, OPSI_KEMIRINGAN_ST, OPSI_NYERI_DADA
from core.ml import form_to_numeric, model_available, predict_from_numeric
from core.storage import save_consultation
from ui.layout import disclaimer, footer, page_shell

page_shell("Konsultasi Pasien", "Lengkapi form di bawah sesuai data pemeriksaan klinis.")

st.info(
    "Isi data seakurat mungkin agar hasil diagnosis awal lebih relevan. "
    "Jika ada nilai yang belum diketahui, gunakan hasil pemeriksaan terakhir pasien."
)

with st.form("form_konsultasi"):
    tab1, tab2, tab3 = st.tabs(["Profil Pasien", "Pemeriksaan Klinis", "Faktor Risiko"])
    with tab1:
        st.markdown('<p class="section-label">Identitas & keluhan</p>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            nama_pasien = st.text_input("Nama pasien", placeholder="Opsional")
            usia = st.number_input("Usia (tahun)", 1, 120, 45)
        with c2:
            jenis_kelamin = st.selectbox("Jenis kelamin", OPSI_JENIS_KELAMIN)
            jenis_nyeri_dada = st.selectbox("Jenis nyeri / keluhan dada", OPSI_NYERI_DADA)
    with tab2:
        st.markdown('<p class="section-label">Hasil pemeriksaan inti</p>', unsafe_allow_html=True)
        c3, c4, c5 = st.columns(3)
        with c3:
            tekanan_darah = st.number_input("Tekanan darah istirahat (mmHg)", 80, 250, 120)
            kolesterol = st.number_input("Kolesterol serum (mg/dl)", 100, 600, 200)
        with c4:
            gula_darah_tinggi = st.checkbox("Gula darah puasa > 120 mg/dl")
            hasil_ekg = st.selectbox("Hasil EKG saat istirahat", OPSI_EKG)
        with c5:
            detak_jantung_maks = st.number_input("Detak jantung maksimum (bpm)", 60, 220, 150)
            angina_olahraga = st.checkbox("Angina saat aktivitas / olahraga")
            penurunan_st = st.number_input("Penurunan segmen ST — oldpeak", 0.0, 10.0, 0.0, 0.1)
            kemiringan_st = st.selectbox("Kemiringan segmen ST", OPSI_KEMIRINGAN_ST)
    with tab3:
        st.markdown('<p class="section-label">Faktor risiko tambahan</p>', unsafe_allow_html=True)
        st.caption("Bagian ini dipakai untuk memperkaya aturan pakar.")
        r1, r2, r3 = st.columns(3)
        with r1:
            merokok = st.checkbox("Perokok / mantan perokok")
            obesitas = st.checkbox("Obesitas (IMT ≥ 30)")
        with r2:
            riwayat_keluarga = st.checkbox("Riwayat penyakit jantung di keluarga")
            diabetes = st.checkbox("Riwayat diabetes")
        with r3:
            olahraga_rutin = st.checkbox("Olahraga teratur ≥ 3x/minggu")

    submitted = st.form_submit_button("Proses diagnosis", type="primary", use_container_width=True)

if submitted:
    form_data = {
        "nama_pasien": nama_pasien.strip() or None,
        "usia": usia,
        "jenis_kelamin": jenis_kelamin,
        "jenis_nyeri_dada": jenis_nyeri_dada,
        "tekanan_darah": tekanan_darah,
        "kolesterol": kolesterol,
        "gula_darah_tinggi": gula_darah_tinggi,
        "hasil_ekg": hasil_ekg,
        "detak_jantung_maks": detak_jantung_maks,
        "angina_olahraga": angina_olahraga,
        "penurunan_st": penurunan_st,
        "kemiringan_st": kemiringan_st,
        "merokok": merokok,
        "obesitas": obesitas,
        "riwayat_keluarga": riwayat_keluarga,
        "diabetes": diabetes,
        "olahraga_rutin": olahraga_rutin,
    }

    hasil = run_diagnosis(form_data)
    if model_available():
        try:
            hasil["ml_prediksi"] = predict_from_numeric(form_to_numeric(form_data))
        except Exception as e:
            hasil["ml_prediksi"] = {"error": str(e)}
    else:
        hasil["ml_prediksi"] = None

    save_consultation(hasil)
    st.session_state.hasil_diagnosis = hasil

    st.success("Diagnosis selesai diproses.")
    if st.button("Buka halaman Hasil Diagnosis", type="primary", use_container_width=True):
        st.switch_page("views/hasil.py")

disclaimer()
footer()
