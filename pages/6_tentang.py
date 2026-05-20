import streamlit as st

from pages._shared import page_header

page_header("Tentang Sistem", "Informasi aplikasi dan teknologi")

st.markdown(
    """
    ### Sistem Pakar Diagnosis Penyakit Jantung

    | Komponen | Teknologi |
    |----------|-----------|
    | Frontend | Streamlit (6 halaman) |
    | Backend | Python 3.10+ |
    | Inferensi | Certainty Factor (Forward Chaining) |
    | ML Opsional | Random Forest (scikit-learn) |
    | Dataset | [Kaggle - Data Penyakit Jantung](https://www.kaggle.com/datasets/jumainzulkaidah/data-penyakit-jantung) |

    ### Halaman aplikasi
    1. **Beranda** — Pengenalan sistem
    2. **Konsultasi** — Input gejala & parameter klinis
    3. **Hasil Diagnosis** — Output CF + rekomendasi
    4. **Basis Pengetahuan** — Aturan MB/MS
    5. **Riwayat** — Log konsultasi
    6. **Tentang** — Dokumentasi

    ### Metode Certainty Factor
    Metode CF dikembangkan Shortliffe & Buchanan untuk menangani ketidakpastian
    dalam sistem pakar medis. Nilai CF berkisar **-1** (sangat tidak percaya) hingga **+1** (sangat percaya).

    ### Tim / Mahasiswa
    Isi nama kelompok dan NIM Anda di sini untuk keperluan laporan proyek.
    """
)

st.subheader("Alternatif Frontend Flask")
st.code("python flask_app.py  # API + halaman web sederhana", language="bash")
