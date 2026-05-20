import streamlit as st

from pages._shared import medical_disclaimer, page_header

page_header(
    "Sistem Pakar Diagnosis Penyakit Jantung",
    "Deteksi dini risiko penyakit jantung koroner dengan metode Certainty Factor",
)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Metode Utama", "Certainty Factor")
with col2:
    st.metric("Halaman Aplikasi", "6 Menu")
with col3:
    st.metric("Dataset", "Kaggle UCI")

st.divider()

st.markdown(
    """
    ### Selamat datang

    Aplikasi ini membantu menganalisis **kemungkinan penyakit jantung koroner** berdasarkan:

    - **Gejala & parameter klinis** (usia, nyeri dada, tekanan darah, kolesterol, EKG, dll.)
    - **Basis aturan pakar** dengan perhitungan *Certainty Factor* (CF)
    - **Klasifikasi ML** (Random Forest) — opsional setelah dataset dilatih

    #### Alur penggunaan
    1. Buka menu **Konsultasi** → isi data pasien
    2. Lihat **Hasil Diagnosis** beserta nilai CF dan rekomendasi
    3. Cek **Basis Pengetahuan** untuk melihat aturan yang digunakan
    4. **Riwayat** menyimpan konsultasi sebelumnya
    """
)

st.info(
    "Unduh dataset dari Kaggle: "
    "[Data Penyakit Jantung](https://www.kaggle.com/datasets/jumainzulkaidah/data-penyakit-jantung) "
    "lalu letakkan CSV di folder `data/` untuk melatih model ML."
)

medical_disclaimer()

if st.button("Mulai Konsultasi →", type="primary", use_container_width=True):
    st.switch_page("pages/2_konsultasi.py")
