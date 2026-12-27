import streamlit as st

st.set_page_config(
    page_title="Deteksi pindah kerja peserta pelatihan",
    page_icon=":material/work_history:",
    layout="centered",
)

page = st.navigation(
    {
        "Menu utama": [
            st.Page("app_pages/beranda.py", title="Perkenalan", icon=":material/home:", default=True),
            st.Page("app_pages/deteksi.py", title="Deteksi peserta", icon=":material/person_search:"),
            st.Page("app_pages/faktor.py", title="Faktor & performa", icon=":material/insights:"),
        ]
    },
    position="sidebar",
)

with st.sidebar:
    st.caption("Model aktif: Random Forest (Tuned)")

page.run()
