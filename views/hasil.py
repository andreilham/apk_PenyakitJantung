import streamlit as st

from ui.layout import disclaimer, footer, page_shell, result_banner, ringkas_pasien

page_shell("Hasil Diagnosis", "Ringkasan analisis pasien berdasarkan basis aturan pakar.")

hasil = st.session_state.get("hasil_diagnosis")
if not hasil:
    st.warning("Belum ada hasil. Silakan isi form di halaman **Konsultasi** terlebih dahulu.")
    if st.button("Ke Konsultasi", type="primary"):
        st.switch_page("views/konsultasi.py")
    st.stop()

inp = hasil["input"]
diag = hasil["diagnosis_utama"]
result_banner(diag["nama"], diag["label"], diag["cf"], ringkas_pasien(inp))

st.markdown('<p class="section-label">Skor keyakinan</p>', unsafe_allow_html=True)
cols = st.columns(len(hasil["skor_penyakit"]))
for col, (_, data) in zip(cols, hasil["skor_penyakit"].items()):
    with col:
        st.metric(data["nama"], f"{data['cf']}", data["label"])
        st.progress(min(max((data["cf"] + 1) / 2, 0.0), 1.0))

st.markdown('<p class="section-label">Saran tindak lanjut</p>', unsafe_allow_html=True)
for i, rec in enumerate(hasil["rekomendasi"], 1):
    st.markdown(f"{i}. {rec}")

if hasil.get("ml_prediksi") and "error" not in hasil.get("ml_prediksi", {}):
    ml = hasil["ml_prediksi"]
    st.markdown('<p class="section-label">Prediksi dataset (Random Forest)</p>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Status", ml["label"])
    with c2:
        st.metric("Peluang terindikasi", f"{ml['probabilitas_positif'] * 100:.1f}%")

st.markdown('<p class="section-label">Aturan yang terpenuhi</p>', unsafe_allow_html=True)
if hasil["aturan_terpicu"]:
    st.dataframe(hasil["aturan_terpicu"], use_container_width=True, hide_index=True)
else:
    st.info("Tidak ada aturan yang cocok dengan input.")

with st.expander("Detail input pasien"):
    st.json({k: v for k, v in inp.items() if v is not None})

c1, c2 = st.columns(2)
with c1:
    if st.button("Konsultasi pasien baru", use_container_width=True):
        st.switch_page("views/konsultasi.py")
with c2:
    if st.button("Lihat riwayat diagnosis", use_container_width=True):
        st.switch_page("views/riwayat.py")

disclaimer()
footer()
