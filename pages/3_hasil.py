import streamlit as st

from pages._shared import medical_disclaimer, page_header

page_header("Hasil Diagnosis", "Ringkasan inferensi Certainty Factor")

hasil = st.session_state.get("hasil_diagnosis")

if not hasil:
    st.warning("Belum ada data diagnosis. Silakan isi form di halaman **Konsultasi** terlebih dahulu.")
    if st.button("Ke Konsultasi"):
        st.switch_page("pages/2_konsultasi.py")
    st.stop()

diag = hasil["diagnosis_utama"]
st.success(f"**{diag['nama']}** — Tingkat keyakinan: **{diag['label']}** (CF = {diag['cf']})")

c1, c2, c3 = st.columns(3)
for code, data in hasil["skor_penyakit"].items():
    with [c1, c2, c3][list(hasil["skor_penyakit"].keys()).index(code)]:
        st.metric(data["nama"], f"{data['cf']}", data["label"])

st.subheader("Rekomendasi")
for i, rec in enumerate(hasil["rekomendasi"], 1):
    st.markdown(f"{i}. {rec}")

if hasil.get("ml_prediksi") and "error" not in hasil.get("ml_prediksi", {}):
    ml = hasil["ml_prediksi"]
    st.subheader("Prediksi Machine Learning (Random Forest)")
    st.info(
        f"Klasifikasi: **{ml['label']}** | "
        f"P(positif)={ml['probabilitas_positif']} | P(negatif)={ml['probabilitas_negatif']}"
    )
elif hasil.get("ml_prediksi") is None:
    st.caption("Model ML belum dilatih. Jalankan `python scripts/train_model.py` setelah menaruh dataset di `data/`.")

st.subheader("Aturan yang Terpicu")
if hasil["aturan_terpicu"]:
    st.dataframe(hasil["aturan_terpicu"], use_container_width=True, hide_index=True)
else:
    st.info("Tidak ada aturan yang cocok dengan input. Periksa kembali data konsultasi.")

with st.expander("Detail input pasien"):
    st.json(hasil["input"])

medical_disclaimer()
