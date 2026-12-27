import streamlit as st

st.badge("UAS Bengkel Koding Data Science", icon=":material/school:", color="violet")
st.title("Deteksi keinginan pindah kerja peserta pelatihan")
st.write(
    "Aplikasi ini membantu tim rekrutmen dan penyelenggara pelatihan mengidentifikasi "
    "peserta mana yang sedang aktif mencari pekerjaan baru setelah lulus pelatihan, "
    "sehingga proses seleksi menjadi lebih hemat waktu dan tepat sasaran."
)

st.space("small")

c1, c2, c3 = st.columns(3)
with c1.container(border=True, height="stretch"):
    st.metric("Data pelatihan", "19.158", help="Jumlah peserta unik setelah pembersihan duplikasi.")
    st.caption("Rekaman peserta tervalidasi")
with c2.container(border=True, height="stretch"):
    st.metric("Akurasi model", "86,25%", help="Dievaluasi pada 3.832 data uji yang bebas data leakage.")
    st.caption("Random Forest hasil tuning")
with c3.container(border=True, height="stretch"):
    st.metric("F1-score", "0,7174", help="Keseimbangan Precision (73,52%) dan Recall (70,05%).")
    st.caption("Seimbang & minim salah tebak")

st.space("small")

with st.container(border=True):
    st.subheader("Cara menggunakan aplikasi")
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown("**:material/edit_note: 1. Masukkan profil**")
        st.caption("Isi kondisi kerja, kepuasan, dan latar belakang peserta di halaman Deteksi.")
    with s2:
        st.markdown("**:material/psychology: 2. Jalankan analisis**")
        st.caption("Model memproses data secara otomatis melalui pipeline terstandarisasi.")
    with s3:
        st.markdown("**:material/check_circle: 3. Lihat keputusan**")
        st.caption("Dapatkan status prediksi, tingkat peluang pindah, dan alasan utamanya.")

st.space("small")

with st.container(horizontal=True):
    if st.button("Mulai deteksi peserta", type="primary", icon=":material/arrow_forward:"):
        st.switch_page("app_pages/deteksi.py")
    if st.button("Lihat faktor penentu", icon=":material/bar_chart:"):
        st.switch_page("app_pages/faktor.py")
