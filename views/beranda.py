import streamlit as st

from ui.layout import disclaimer, divider_space, footer, hero, kpi_card, page_shell, panel

page_shell(
    "Beranda",
    "Aplikasi diagnosis awal penyakit jantung dengan tampilan klinis modern dan alur yang ringkas.",
)

hero(
    "Selamat datang di CardiaExpert",
    "Masukkan data pemeriksaan pasien, sistem akan menghitung tingkat keyakinan "
    "menggunakan metode Certainty Factor dan menampilkan rekomendasi tindak lanjut.",
)

c1, c2, c3 = st.columns(3)
with c1:
    panel("Metode", "Certainty Factor + forward chaining")
with c2:
    panel("Bahasa form", "Indonesia, selaras atribut dataset Kaggle")
with c3:
    panel("Modul", "6 halaman — konsultasi hingga riwayat")

divider_space()
m1, m2, m3, m4 = st.columns(4)
with m1:
    kpi_card("Halaman aktif", "6", "Beranda s.d. Tentang")
with m2:
    kpi_card("Metode utama", "CF", "Certainty Factor")
with m3:
    kpi_card("Mode aplikasi", "Streamlit", "Tanpa Flask")
with m4:
    kpi_card("Sumber data", "Kaggle", "Heart disease dataset")

st.markdown('<p class="section-label">Alur kerja</p>', unsafe_allow_html=True)
st.markdown(
    """
    | Langkah | Halaman |
    |--------|---------|
    | 1 | **Konsultasi** — input data pasien |
    | 2 | **Hasil** — diagnosis & nilai CF |
    | 3 | **Basis Pengetahuan** — aturan MB/MS |
    | 4 | **Riwayat** — arsip konsultasi lokal |
    """
)

col_a, col_b = st.columns([1.2, 1])
with col_a:
    st.markdown('<p class="section-label">Keunggulan aplikasi</p>', unsafe_allow_html=True)
    panel("Input terstruktur", "Form disusun sesuai istilah klinis agar mudah dipakai saat konsultasi.")
    panel("Hasil transparan", "Diagnosis utama disertai nilai CF dan daftar aturan yang aktif.")
    panel("Riwayat lokal", "Semua konsultasi tersimpan otomatis dan bisa dibuka kembali kapan saja.")
with col_b:
    st.markdown('<p class="section-label">Aksi cepat</p>', unsafe_allow_html=True)
    if st.button("Mulai konsultasi pasien", type="primary", use_container_width=True):
        st.switch_page("views/konsultasi.py")
    if st.button("Lihat basis pengetahuan", use_container_width=True):
        st.switch_page("views/pengetahuan.py")
    if st.button("Buka riwayat konsultasi", use_container_width=True):
        st.switch_page("views/riwayat.py")

disclaimer()

footer()
