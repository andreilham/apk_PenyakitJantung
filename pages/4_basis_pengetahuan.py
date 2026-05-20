import pandas as pd
import streamlit as st

from backend.certainty_factor import cf_rule
from backend.knowledge_base import DISEASES, KNOWLEDGE_RULES
from pages._shared import page_header

page_header("Basis Pengetahuan", "Daftar aturan pakar metode Certainty Factor")

st.markdown(
    """
    Setiap aturan memiliki **MB** (*Measure of Belief*) dan **MS** (*Measure of Disbelief*).
    Nilai CF per aturan dihitung: `CF = MB - MS`.
    """
)

rows = []
for r in KNOWLEDGE_RULES:
    rows.append(
        {
            "Kode": r.code,
            "Gejala / Fakta": r.label,
            "Penyakit": DISEASES[r.disease],
            "MB": r.mb,
            "MS": r.ms,
            "CF": round(cf_rule(r.mb, r.ms), 3),
            "Kondisi": str(r.match_value),
        }
    )

df = pd.DataFrame(rows)
st.dataframe(df, use_container_width=True, hide_index=True)

st.subheader("Penyakit dalam sistem")
for code, name in DISEASES.items():
    st.markdown(f"- **{code}**: {name}")

st.subheader("Rumus agregasi CF")
st.latex(r"CF_{gabung} = CF_{lama} + CF_{baru} \times (1 - CF_{lama})")
st.caption("Digunakan saat beberapa gejala mendukung diagnosis penyakit yang sama.")
