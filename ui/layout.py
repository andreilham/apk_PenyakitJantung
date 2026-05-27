"""Tampilan UI profesional (Streamlit-only, tanpa Flask)."""

import streamlit as st

SITE_NAME = "CardiaExpert"
SITE_TAGLINE = "Sistem Pakar Penyakit Jantung"

STYLES = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

#MainMenu, footer, header {visibility: hidden;}
footer:after {content: ''; display: none;}
[data-testid="stToolbar"] {display: none;}

html, body, [class*="css"] {
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
}
.stApp {
    background: radial-gradient(circle at top right, #fff1f3 0%, #f8fafc 45%, #f8fafc 100%);
}
.block-container {
    padding-top: 1rem;
    max-width: 1120px;
}

.site-topbar {
    background: linear-gradient(115deg, #5d0f1a 0%, #8e1226 50%, #c31b3a 100%);
    color: #fff;
    padding: 1.2rem 1.6rem;
    border-radius: 18px;
    margin-bottom: 1.4rem;
    box-shadow: 0 16px 40px rgba(98, 15, 29, 0.25);
}
.site-topbar .brand {
    font-size: 1.5rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    margin: 0;
}
.site-topbar .tagline {
    margin: 0.25rem 0 0;
    opacity: 0.92;
    font-size: 0.9rem;
}

.page-title {
    font-size: 1.65rem;
    font-weight: 700;
    color: #0f172a;
    margin: 0 0 0.25rem;
    letter-spacing: -0.02em;
}
.page-desc {
    color: #475569;
    font-size: 0.95rem;
    margin: 0 0 1.2rem;
}

.panel {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 1.1rem 1.2rem;
    margin-bottom: 0.85rem;
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
}
.panel h4 {
    margin: 0 0 0.35rem;
    font-size: 0.95rem;
    color: #1e293b;
    font-weight: 600;
}
.panel p {
    margin: 0;
    font-size: 0.86rem;
    color: #64748b;
    line-height: 1.48;
}

.hero {
    background: linear-gradient(140deg, #ffffff 0%, #fff1f3 85%);
    border: 1px solid #fecdd3;
    border-radius: 16px;
    padding: 1.45rem 1.6rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 10px 24px rgba(190, 24, 93, 0.08);
}
.hero h2 {
    margin: 0 0 0.45rem;
    color: #7f1d1d;
    font-size: 1.2rem;
}
.hero p {
    margin: 0;
    color: #334155;
    font-size: 0.9rem;
    line-height: 1.55;
}

.result-hero {
    background: #fff;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    border-left: 5px solid #be123c;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
}
.result-hero .diag-name {
    font-size: 1.2rem;
    font-weight: 700;
    color: #0f172a;
}
.result-hero .diag-meta {
    color: #64748b;
    font-size: 0.88rem;
    margin-top: 0.35rem;
}
.cf-badge {
    display: inline-block;
    background: #fff1f2;
    color: #be123c;
    font-weight: 600;
    font-size: 0.84rem;
    padding: 0.28rem 0.68rem;
    border-radius: 999px;
    margin-top: 0.58rem;
}

.disclaimer {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-radius: 10px;
    padding: 0.8rem 1rem;
    font-size: 0.82rem;
    color: #78350f;
    margin-top: 1.4rem;
}

.site-footer {
    text-align: center;
    color: #94a3b8;
    font-size: 0.78rem;
    padding: 1.4rem 0 0.5rem;
    border-top: 1px solid #e2e8f0;
    margin-top: 1.8rem;
}

div[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 1.45rem 1.6rem 1.7rem;
    box-shadow: 0 10px 28px rgba(15, 23, 42, 0.06);
}
div[data-testid="stSidebar"] {
    background: #fcfcfd;
    border-right: 1px solid #e2e8f0;
}
.sidebar-logo {
    font-weight: 700;
    font-size: 1.12rem;
    color: #be123c;
    margin-bottom: 0.15rem;
}
.section-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #94a3b8;
    margin: 1rem 0 0.45rem;
}

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 0.7rem 0.9rem;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
}
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}
</style>
"""


def inject_styles():
    st.markdown(STYLES, unsafe_allow_html=True)


def site_header():
    st.markdown(
        f"""
        <div class="site-topbar">
            <p class="brand">{SITE_NAME}</p>
            <p class="tagline">{SITE_TAGLINE} · Metode Certainty Factor</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def setup_sidebar():
    with st.sidebar:
        st.markdown('<p class="sidebar-logo">CardiaExpert</p>', unsafe_allow_html=True)
        st.caption("Sistem pakar diagnosis penyakit jantung")
        st.divider()
        if st.session_state.get("hasil_diagnosis"):
            d = st.session_state.hasil_diagnosis["diagnosis_utama"]
            st.success(f"Diagnosis terakhir: {d['nama'][:28]}…" if len(d["nama"]) > 28 else f"Diagnosis terakhir: {d['nama']}")
            st.caption(f"CF: {d['cf']} · {d['label']}")
        else:
            st.info("Belum ada konsultasi hari ini.")
        st.divider()
        st.caption("Gunakan menu di atas untuk berpindah halaman.")


def page_shell(judul: str, deskripsi: str = ""):
    inject_styles()
    site_header()
    setup_sidebar()
    st.markdown(f'<p class="page-title">{judul}</p>', unsafe_allow_html=True)
    if deskripsi:
        st.markdown(f'<p class="page-desc">{deskripsi}</p>', unsafe_allow_html=True)


def panel(judul: str, teks: str):
    st.markdown(
        f'<div class="panel"><h4>{judul}</h4><p>{teks}</p></div>',
        unsafe_allow_html=True,
    )


def kpi_card(label: str, value: str, caption: str = ""):
    st.markdown(
        f"""
        <div class="panel" style="padding:0.95rem 1rem;">
            <p style="margin:0;color:#64748b;font-size:0.78rem;">{label}</p>
            <p style="margin:0.1rem 0 0;font-size:1.3rem;font-weight:700;color:#0f172a;">{value}</p>
            <p style="margin:0.2rem 0 0;color:#94a3b8;font-size:0.76rem;">{caption}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def hero(judul: str, teks: str):
    st.markdown(
        f'<div class="hero"><h2>{judul}</h2><p>{teks}</p></div>',
        unsafe_allow_html=True,
    )


def result_banner(nama_dx: str, label: str, cf: float, ringkas: str):
    st.markdown(
        f"""
        <div class="result-hero">
            <div class="diag-name">{nama_dx}</div>
            <div class="diag-meta">{ringkas}</div>
            <span class="cf-badge">{label} · CF {cf}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def disclaimer():
    st.markdown(
        '<div class="disclaimer"><strong>Catatan medis:</strong> '
        "Hasil ini hanya pendukung penilaian awal, bukan pengganti pemeriksaan dokter.</div>",
        unsafe_allow_html=True,
    )


def footer():
    st.markdown(
        '<div class="site-footer">CardiaExpert · Sistem Pakar Tugas Akhir / Proyek Kuliah</div>',
        unsafe_allow_html=True,
    )


def divider_space():
    st.markdown("<div style='height:0.25rem;'></div>", unsafe_allow_html=True)


def ringkas_pasien(data: dict) -> str:
    nama = data.get("nama_pasien") or "Pasien"
    return (
        f"{nama} · {data.get('usia')} tahun · {data.get('jenis_kelamin')} · "
        f"Keluhan: {data.get('jenis_nyeri_dada', '-')}"
    )
