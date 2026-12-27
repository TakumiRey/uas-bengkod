import pandas as pd
import streamlit as st
from model_utils import (
    FEATURE_ORDER,
    JEDA_MAP,
    PRESET_LEAVE,
    PRESET_STAY,
    SERTIFIKASI_OPTIONS,
    get_model,
)

for key, default_val in PRESET_STAY.items():
    st.session_state.setdefault(f"inp_{key}", default_val)
st.session_state.setdefault("hasil_prediksi", None)


def apply_preset(preset_dict: dict, label_profil: str) -> None:
    for key, val in preset_dict.items():
        st.session_state[f"inp_{key}"] = val
    st.session_state["hasil_prediksi"] = None
    st.session_state["preset_notice"] = label_profil


model = get_model()

st.title("Deteksi peserta pelatihan")
st.caption("Masukkan profil peserta di bawah ini atau gunakan tombol contoh profil untuk simulasi cepat.")

with st.container(horizontal=True):
    st.button(
        "Contoh profil bertahan",
        icon=":material/verified_user:",
        on_click=apply_preset,
        args=(PRESET_STAY, "Contoh profil bertahan"),
    )
    st.button(
        "Contoh profil ingin pindah",
        icon=":material/trending_up:",
        on_click=apply_preset,
        args=(PRESET_LEAVE, "Contoh profil ingin pindah"),
    )

if st.session_state.pop("preset_notice", None):
    st.caption(":material/info: Contoh profil telah dimuat ke formulir. Klik **Analisis potensi pindah kerja** di bawah untuk melihat hasilnya.")

with st.form("form_deteksi"):
    st.markdown("**:material/work: Kondisi kerja & kepuasan utama**")
    kiri, kanan = st.columns(2)

    with kiri:
        akses_lamaran_linkedin = st.selectbox(
            "Frekuensi membuka lowongan di LinkedIn",
            options=["Tidak Pernah", "Kadang", "Sering"],
            key="inp_akses_lamaran_linkedin",
        )
        skor_kepuasan_kerja = st.slider(
            "Skor kepuasan kerja saat ini",
            min_value=30.0,
            max_value=90.0,
            step=0.5,
            key="inp_skor_kepuasan_kerja",
        )
        indeks_pembangunan_kota = st.slider(
            "Indeks pembangunan kota asal",
            min_value=0.448,
            max_value=0.950,
            step=0.001,
            key="inp_indeks_pembangunan_kota",
        )
        lama_pengalaman_thn = st.slider(
            "Lama pengalaman kerja (tahun)",
            min_value=0,
            max_value=21,
            step=1,
            key="inp_lama_pengalaman_thn",
            help="Pilih 0 jika di bawah 1 tahun, atau 21 jika di atas 20 tahun.",
        )

    with kanan:
        estimasi_gaji_bulanan_juta = st.number_input(
            "Estimasi gaji bulanan (juta Rupiah)",
            min_value=0.5,
            max_value=50.0,
            step=0.5,
            key="inp_estimasi_gaji_bulanan_juta",
        )
        persentase_kenaikan_gaji = st.slider(
            "Persentase kenaikan gaji terakhir (%)",
            min_value=0.0,
            max_value=20.0,
            step=0.1,
            key="inp_persentase_kenaikan_gaji",
        )
        tipe_perusahaan = st.selectbox(
            "Tipe perusahaan saat ini",
            options=[
                "Swasta (PT)",
                "Startup berpendanaan",
                "Startup tahap awal",
                "Sektor publik",
                "LSM",
                "Lainnya",
                "Tidak Diketahui",
            ],
            key="inp_tipe_perusahaan",
        )
        ukuran_perusahaan = st.selectbox(
            "Ukuran perusahaan (jumlah karyawan)",
            options=[
                "<10",
                "10-49",
                "50-99",
                "100-500",
                "500-999",
                "1000-4999",
                "5000-9999",
                "10000+",
                "Tidak Diketahui",
            ],
            key="inp_ukuran_perusahaan",
        )

    with st.expander("Detail latar belakang pendidikan & pelatihan", icon=":material/tune:"):
        d1, d2 = st.columns(2)
        with d1:
            pendidikan = st.selectbox(
                "Pendidikan terakhir",
                options=["SD", "SMA", "S1", "S2", "S3"],
                key="inp_pendidikan",
            )
            jurusan = st.selectbox(
                "Bidang jurusan",
                options=["STEM", "Bisnis", "Humaniora", "Seni", "Lainnya", "Tanpa jurusan"],
                key="inp_jurusan",
            )
            status_kuliah = st.selectbox(
                "Status perkuliahan",
                options=["Tidak kuliah", "Kuliah paruh waktu", "Kuliah penuh waktu"],
                key="inp_status_kuliah",
            )
            jenis_kelamin = st.selectbox(
                "Jenis kelamin",
                options=["Laki-laki", "Perempuan", "Lainnya", "Tidak Diketahui"],
                key="inp_jenis_kelamin",
            )
        with d2:
            pengalaman_relevan = st.selectbox(
                "Pengalaman relevan di bidang data",
                options=["Ada", "Tidak ada"],
                key="inp_pengalaman_relevan",
            )
            jeda_label = st.selectbox(
                "Jeda pindah kerja sebelumnya",
                options=list(JEDA_MAP.keys()),
                key="inp_jeda_pindah_kerja_thn",
            )
            jumlah_modul_selesai = st.slider(
                "Modul pelatihan yang diselesaikan",
                min_value=0,
                max_value=44,
                step=1,
                key="inp_jumlah_modul_selesai",
            )
            sertifikasi_it = st.selectbox(
                "Sertifikasi IT",
                options=SERTIFIKASI_OPTIONS,
                key="inp_sertifikasi_it",
            )

    submitted = st.form_submit_button(
        "Analisis potensi pindah kerja",
        type="primary",
        icon=":material/search_check:",
        width="stretch",
    )

if submitted:
    jurusan_clean = "Tanpa jurusan" if pendidikan in ("SD", "SMA") else jurusan
    input_df = pd.DataFrame(
        [
            {
                "indeks_pembangunan_kota": float(indeks_pembangunan_kota),
                "jenis_kelamin": jenis_kelamin,
                "pengalaman_relevan": pengalaman_relevan,
                "status_kuliah": status_kuliah,
                "pendidikan": pendidikan,
                "jurusan": jurusan_clean,
                "lama_pengalaman_thn": float(lama_pengalaman_thn),
                "ukuran_perusahaan": ukuran_perusahaan,
                "tipe_perusahaan": tipe_perusahaan,
                "jeda_pindah_kerja_thn": float(JEDA_MAP[jeda_label]),
                "jumlah_modul_selesai": int(jumlah_modul_selesai),
                "skor_kepuasan_kerja": float(skor_kepuasan_kerja),
                "persentase_kenaikan_gaji": float(persentase_kenaikan_gaji),
                "akses_lamaran_linkedin": akses_lamaran_linkedin,
                "estimasi_gaji_bulanan_juta": float(estimasi_gaji_bulanan_juta),
                "sertifikasi_it": sertifikasi_it,
            }
        ]
    )[FEATURE_ORDER]

    pred_class = int(model.predict(input_df)[0])
    proba = model.predict_proba(input_df)[0]
    st.session_state["hasil_prediksi"] = {
        "pred_class": pred_class,
        "prob_stay": float(proba[0]),
        "prob_leave": float(proba[1]),
    }
    st.toast("Hasil deteksi diperbarui", icon=":material/check_circle:")

hasil = st.session_state.get("hasil_prediksi")
if hasil is not None:
    pred_class = hasil["pred_class"]
    prob_leave = hasil["prob_leave"]
    prob_stay = hasil["prob_stay"]

    with st.container(border=True):
        with st.container(horizontal=True, vertical_alignment="center"):
            st.subheader("Hasil deteksi")
            if pred_class == 1:
                st.badge("Berpotensi ingin pindah kerja", icon=":material/trending_up:", color="orange")
            else:
                st.badge("Cenderung bertahan", icon=":material/verified_user:", color="green")

        m1, m2 = st.columns(2)
        m1.metric("Peluang ingin pindah kerja", f"{prob_leave * 100:.1f}%")
        m2.metric("Peluang bertahan di perusahaan saat ini", f"{prob_stay * 100:.1f}%")

        st.progress(prob_leave, text=f"Skor kecenderungan pindah kerja: {prob_leave * 100:.1f}%")

        if pred_class == 1:
            st.write(
                "Peserta ini menunjukkan sinyal kuat sedang mencari peluang karier baru "
                "dan layak diprioritaskan untuk tindak lanjut rekrutmen setelah pelatihan."
            )
        else:
            st.write(
                "Peserta ini cenderung fokus meningkatkan keahlian untuk pekerjaannya saat ini "
                "dan memiliki risiko rendah untuk berpindah kerja dalam waktu dekat."
            )
