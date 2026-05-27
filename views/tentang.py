import streamlit as st

from ui.layout import footer, page_shell

page_shell("Tentang", "Informasi aplikasi dan teknologi yang digunakan.")

st.markdown(
    """
    | Komponen | Detail |
    |----------|--------|
    | Antarmuka | Streamlit multi-halaman |
    | Metode utama | Certainty Factor |
    | Bahasa input | Indonesia  |
    | Penyimpanan riwayat | JSON lokal |
    | Dataset referensi | [Kaggle — Data Penyakit Jantung](https://www.kaggle.com/datasets/jumainzulkaidah/data-penyakit-jantung) |

    ### Anggota Kelompok
    - Ilham Andre C — 2313010634
    - Aditya Tri P — 2313010648
    - Zayyan Hafizd F — 2313010626
    """
)
footer()
