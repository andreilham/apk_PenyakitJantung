"""Entry point — jalankan: streamlit run app.py"""

import streamlit as st

st.set_page_config(
    page_title="CardiaExpert | Sistem Pakar Jantung",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "hasil_diagnosis" not in st.session_state:
    st.session_state.hasil_diagnosis = None

pg = st.navigation(
    {
        "CardiaExpert": [
            st.Page("views/beranda.py", title="Beranda", icon="🏠", default=True),
            st.Page("views/konsultasi.py", title="Konsultasi", icon="🩺"),
            st.Page("views/hasil.py", title="Hasil Diagnosis", icon="📋"),
            st.Page("views/pengetahuan.py", title="Basis Pengetahuan", icon="📚"),
            st.Page("views/riwayat.py", title="Riwayat", icon="🕐"),
            st.Page("views/tentang.py", title="Tentang", icon="ℹ️"),
        ]
    }
)
pg.run()
