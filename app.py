"""
Sistem Pakar Diagnosis Penyakit Jantung
Frontend: Streamlit (6 halaman)
Backend: Python - Certainty Factor + ML opsional
"""

import streamlit as st

st.set_page_config(
    page_title="Sistem Pakar Penyakit Jantung",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inisialisasi session state
if "hasil_diagnosis" not in st.session_state:
    st.session_state.hasil_diagnosis = None
if "form_data" not in st.session_state:
    st.session_state.form_data = None

# Navigasi 6 halaman
pages = {
    "Menu": [
        st.Page("pages/1_beranda.py", title="Beranda", icon="🏠", default=True),
        st.Page("pages/2_konsultasi.py", title="Konsultasi", icon="🩺"),
        st.Page("pages/3_hasil.py", title="Hasil Diagnosis", icon="📋"),
        st.Page("pages/4_basis_pengetahuan.py", title="Basis Pengetahuan", icon="📚"),
        st.Page("pages/5_riwayat.py", title="Riwayat", icon="🕐"),
        st.Page("pages/6_tentang.py", title="Tentang", icon="ℹ️"),
    ]
}

pg = st.navigation(pages)
pg.run()
