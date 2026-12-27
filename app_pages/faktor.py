import altair as alt
import pandas as pd
import streamlit as st
from model_utils import FEATURE_DESCRIPTIONS, MODEL_PATH, get_top_feature_importance

st.title("Faktor penentu & performa model")
st.caption("Ringkasan faktor yang paling mempengaruhi prediksi model Random Forest terbaik.")

df_fi = get_top_feature_importance(MODEL_PATH.stat().st_mtime)
df_top8 = df_fi.head(8)

with st.container(border=True):
    st.subheader("8 faktor paling berpengaruh")
    chart = (
        alt.Chart(df_top8)
        .mark_bar(cornerRadiusEnd=6, color="#4F46E5")
        .encode(
            x=alt.X("Kontribusi (%):Q", title="Pengaruh terhadap keputusan model (%)"),
            y=alt.Y("Faktor:N", sort="-x", title=None),
            tooltip=["Faktor", "Kontribusi (%)"],
        )
        .properties(height=300)
    )
    st.altair_chart(chart, width="stretch")
    st.caption(
        "Aktivitas mencari lowongan di LinkedIn, indeks kemajuan kota asal, serta tingkat kepuasan kerja "
        "menyumbang lebih dari separuh keputusan model."
    )

st.space("small")

r1c1, r1c2 = st.columns(2)
r1c1.container(border=True).metric("Accuracy", "86,25%")
r1c2.container(border=True).metric("F1-score", "0,7174")

r2c1, r2c2 = st.columns(2)
r2c1.container(border=True).metric("Precision", "73,52%")
r2c2.container(border=True).metric("Recall", "70,05%")

with st.expander("Lihat penjelasan singkat fitur input", icon=":material/help_outline:"):
    st.dataframe(pd.DataFrame(FEATURE_DESCRIPTIONS), hide_index=True, width="stretch")
