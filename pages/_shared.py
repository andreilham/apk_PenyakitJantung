"""Komponen UI bersama."""

import streamlit as st

CUSTOM_CSS = """
<style>
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        color: #c0392b;
        margin-bottom: 0.25rem;
    }
    .sub-header {
        color: #555;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
    .card-metric {
        background: linear-gradient(135deg, #fff5f5 0%, #ffffff 100%);
        border: 1px solid #fadbd8;
        border-radius: 12px;
        padding: 1rem 1.25rem;
    }
    .disclaimer {
        background: #fff9e6;
        border-left: 4px solid #f39c12;
        padding: 0.75rem 1rem;
        border-radius: 0 8px 8px 0;
        font-size: 0.9rem;
    }
</style>
"""


def page_header(title: str, subtitle: str = ""):
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    st.markdown(f'<p class="main-header">{title}</p>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<p class="sub-header">{subtitle}</p>', unsafe_allow_html=True)


def medical_disclaimer():
    st.markdown(
        """
        <div class="disclaimer">
        <strong>Disclaimer:</strong> Sistem ini hanya membantu diagnosis awal berbasis aturan pakar
        dan/atau machine learning. Hasil <em>bukan</em> pengganti pemeriksaan medis profesional.
        </div>
        """,
        unsafe_allow_html=True,
    )
