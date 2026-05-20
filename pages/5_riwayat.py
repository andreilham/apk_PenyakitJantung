import streamlit as st

from backend.history import clear_history, load_history
from pages._shared import page_header

page_header("Riwayat Konsultasi", "Daftar diagnosa yang pernah disimpan")

history = load_history()

if not history:
    st.info("Riwayat masih kosong. Lakukan konsultasi di menu Konsultasi.")
    st.stop()

for item in history:
    with st.expander(f"#{item['id']} — {item['waktu']} — {item['diagnosis']} (CF {item['cf']})"):
        st.write(f"**Label:** {item['label']}")
        st.write(f"**Input:** Usia {item['input_ringkas'].get('usia')}, "
                 f"{item['input_ringkas'].get('sex')}, CP: {item['input_ringkas'].get('cp')}")
        if st.button("Lihat detail lengkap", key=f"detail_{item['id']}"):
            st.session_state.hasil_diagnosis = item["detail"]
            st.switch_page("pages/3_hasil.py")

st.divider()
if st.button("Hapus semua riwayat", type="secondary"):
    clear_history()
    st.rerun()
