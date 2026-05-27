import streamlit as st

from core.storage import clear_history, load_history
from ui.layout import footer, page_shell

page_shell("Riwayat Konsultasi", "Arsip diagnosis tersimpan di komputer ini.")

history = load_history()
if not history:
    st.info("Riwayat masih kosong.")
    footer()
    st.stop()

st.markdown('<p class="section-label">Ringkasan data</p>', unsafe_allow_html=True)
st.dataframe(
    [
        {
            "Waktu": item["waktu"],
            "Diagnosis": item["diagnosis"],
            "CF": item["cf"],
            "Keyakinan": item["label"],
        }
        for item in history
    ],
    use_container_width=True,
    hide_index=True,
)

st.markdown('<p class="section-label">Detail per konsultasi</p>', unsafe_allow_html=True)
for item in history:
    r = item.get("input_ringkas", {})
    with st.expander(f"#{item['id']} · {item['waktu']} · {item['diagnosis']} (CF {item['cf']})"):
        st.write(f"**Keyakinan:** {item['label']}")
        st.write(
            f"Usia {r.get('usia')} · {r.get('jenis_kelamin')} · "
            f"{r.get('jenis_nyeri_dada', '-')}"
        )
        if st.button("Lihat hasil lengkap", key=f"lihat_{item['id']}"):
            st.session_state.hasil_diagnosis = item["detail"]
            st.switch_page("views/hasil.py")

st.divider()
if st.button("Hapus semua riwayat"):
    clear_history()
    st.rerun()

footer()
