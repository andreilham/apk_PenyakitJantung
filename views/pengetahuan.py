import pandas as pd
import streamlit as st

from core.cf import cf_rule
from core.rules import DISEASES, KNOWLEDGE_RULES, LABEL_DATASET
from ui.layout import footer, page_shell

page_shell("Basis Pengetahuan", "Aturan pakar MB/MS yang digunakan dalam perhitungan CF.")

rows = [
    {
        "Gejala / Fakta": r.label,
        "Penyakit": DISEASES[r.disease],
        "MB": r.mb,
        "MS": r.ms,
        "CF": round(cf_rule(r.mb, r.ms), 3),
        "Kondisi": str(r.match_value),
    }
    for r in KNOWLEDGE_RULES
]
df = pd.DataFrame(rows)

q = st.text_input("Cari aturan/gejala", placeholder="Contoh: kolesterol, EKG, olahraga")
if q:
    mask = df["Gejala / Fakta"].str.contains(q, case=False, na=False) | df["Penyakit"].str.contains(
        q, case=False, na=False
    )
    df = df[mask]

st.dataframe(df, use_container_width=True, hide_index=True)

with st.expander("Padanan kolom dataset"):
    for key, label in LABEL_DATASET.items():
        st.markdown(f"- `{key}` → {label}")

st.latex(r"CF_{gabung} = CF_{lama} + CF_{baru} \times (1 - CF_{lama})")
footer()
