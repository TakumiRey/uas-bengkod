from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

MODEL_PATH = Path(__file__).resolve().parent / "model_pindah_kerja.joblib"

FEATURE_ORDER = [
    "indeks_pembangunan_kota",
    "jenis_kelamin",
    "pengalaman_relevan",
    "status_kuliah",
    "pendidikan",
    "jurusan",
    "lama_pengalaman_thn",
    "ukuran_perusahaan",
    "tipe_perusahaan",
    "jeda_pindah_kerja_thn",
    "jumlah_modul_selesai",
    "skor_kepuasan_kerja",
    "persentase_kenaikan_gaji",
    "akses_lamaran_linkedin",
    "estimasi_gaji_bulanan_juta",
    "sertifikasi_it",
]

FEATURE_LABELS = {
    "akses_lamaran_linkedin": "Frekuensi akses lowongan LinkedIn",
    "indeks_pembangunan_kota": "Indeks pembangunan kota",
    "skor_kepuasan_kerja": "Skor kepuasan kerja",
    "persentase_kenaikan_gaji": "Persentase kenaikan gaji",
    "ukuran_perusahaan": "Ukuran perusahaan saat ini",
    "estimasi_gaji_bulanan_juta": "Estimasi gaji bulanan",
    "tipe_perusahaan": "Tipe perusahaan saat ini",
    "lama_pengalaman_thn": "Lama pengalaman kerja",
    "jumlah_modul_selesai": "Jumlah modul pelatihan selesai",
    "status_kuliah": "Status perkuliahan",
    "pendidikan": "Jenjang pendidikan",
    "jeda_pindah_kerja_thn": "Jeda pindah kerja sebelumnya",
    "jenis_kelamin": "Jenis kelamin",
    "jurusan": "Bidang jurusan",
    "pengalaman_relevan": "Pengalaman relevan Data Science",
    "sertifikasi_it": "Sertifikasi IT",
}

FEATURE_DESCRIPTIONS = [
    {"Fitur": "Frekuensi akses lowongan LinkedIn", "Tipe": "Pilihan", "Keterangan": "Seberapa sering peserta mencari lowongan di LinkedIn (Tidak Pernah / Kadang / Sering)"},
    {"Fitur": "Indeks pembangunan kota", "Tipe": "Skala 0.45 – 0.95", "Keterangan": "Tingkat kemajuan kota domisili peserta"},
    {"Fitur": "Skor kepuasan kerja", "Tipe": "Skala 30 – 90", "Keterangan": "Tingkat kepuasan peserta terhadap pekerjaannya saat ini"},
    {"Fitur": "Persentase kenaikan gaji", "Tipe": "0% – 20%", "Keterangan": "Kenaikan gaji terakhir yang diterima peserta"},
    {"Fitur": "Ukuran perusahaan saat ini", "Tipe": "Pilihan", "Keterangan": "Rentang jumlah karyawan di kantor saat ini (atau Tidak Diketahui)"},
    {"Fitur": "Estimasi gaji bulanan", "Tipe": "Juta Rupiah", "Keterangan": "Perkiraan pendapatan bulanan peserta saat ini"},
    {"Fitur": "Tipe perusahaan saat ini", "Tipe": "Pilihan", "Keterangan": "Jenis institusi tempat bekerja (Swasta, Startup, Sektor publik, LSM, dll.)"},
    {"Fitur": "Lama pengalaman kerja", "Tipe": "0 – 21 tahun", "Keterangan": "Total pengalaman kerja (0 = kurang dari 1 tahun, 21 = lebih dari 20 tahun)"},
    {"Fitur": "Jumlah modul pelatihan selesai", "Tipe": "0 – 44 modul", "Keterangan": "Banyaknya modul pelatihan yang berhasil dituntaskan peserta"},
    {"Fitur": "Status perkuliahan", "Tipe": "Pilihan", "Keterangan": "Apakah peserta sedang kuliah aktif (penuh/paruh waktu) atau tidak kuliah"},
    {"Fitur": "Jenjang pendidikan & jurusan", "Tipe": "Pilihan", "Keterangan": "Pendidikan formal terakhir (SD s/d S3) beserta bidang jurusannya"},
    {"Fitur": "Jeda pindah kerja sebelumnya", "Tipe": "0 – 5 tahun", "Keterangan": "Selisih tahun sejak perpindahan kerja terakhir"},
    {"Fitur": "Pengalaman relevan & sertifikasi IT", "Tipe": "Pilihan", "Keterangan": "Latar belakang pengalaman relevan di bidang data serta sertifikasi IT"},
]

SERTIFIKASI_OPTIONS = [
    "Tidak Ada",
    "Data Science Bootcamp",
    "Analytics Translator",
    "Applied Statistics Pr",
    "AutoML Practitioner",
    "BI Dashboard Master",
    "Big Data Architect Li",
    "Certified Data Wrangl",
    "Cloud ETL Associate",
    "Computer Vision Start",
    "Data Ethics Officer",
    "Data Governance Basic",
    "Deep Learning Practit",
    "Experiment Design Pro",
    "Feature Store Admin",
    "Graph Analytics Cert",
    "ML Ops Foundations",
    "NLP Engineer Basic",
    "Python Automation Cer",
    "SQL Performance Speci",
    "Streaming Data Engine",
    "Time Series Specialis",
]

JEDA_MAP = {
    "Belum pernah": 0.0,
    "1 tahun": 1.0,
    "2 tahun": 2.0,
    "3 tahun": 3.0,
    "4 tahun": 4.0,
    "Lebih dari 4 tahun": 5.0,
}

PRESET_STAY = {
    "akses_lamaran_linkedin": "Tidak Pernah",
    "skor_kepuasan_kerja": 82.0,
    "persentase_kenaikan_gaji": 15.5,
    "estimasi_gaji_bulanan_juta": 24.5,
    "indeks_pembangunan_kota": 0.920,
    "lama_pengalaman_thn": 10,
    "tipe_perusahaan": "Swasta (PT)",
    "ukuran_perusahaan": "100-500",
    "pengalaman_relevan": "Ada",
    "pendidikan": "S1",
    "jurusan": "STEM",
    "status_kuliah": "Tidak kuliah",
    "jeda_pindah_kerja_thn": "2 tahun",
    "jumlah_modul_selesai": 12,
    "sertifikasi_it": "Data Science Bootcamp",
    "jenis_kelamin": "Laki-laki",
}

PRESET_LEAVE = {
    "akses_lamaran_linkedin": "Sering",
    "skor_kepuasan_kerja": 41.5,
    "persentase_kenaikan_gaji": 2.0,
    "estimasi_gaji_bulanan_juta": 8.5,
    "indeks_pembangunan_kota": 0.624,
    "lama_pengalaman_thn": 3,
    "tipe_perusahaan": "Tidak Diketahui",
    "ukuran_perusahaan": "Tidak Diketahui",
    "pengalaman_relevan": "Tidak ada",
    "pendidikan": "S1",
    "jurusan": "STEM",
    "status_kuliah": "Kuliah penuh waktu",
    "jeda_pindah_kerja_thn": "1 tahun",
    "jumlah_modul_selesai": 5,
    "sertifikasi_it": "Tidak Ada",
    "jenis_kelamin": "Laki-laki",
}


@st.cache_resource
def load_pipeline(model_mtime: float):
    _ = model_mtime
    return joblib.load(MODEL_PATH)


def get_model():
    return load_pipeline(MODEL_PATH.stat().st_mtime)


@st.cache_data(max_entries=2)
def get_top_feature_importance(model_mtime: float) -> pd.DataFrame:
    pipeline = load_pipeline(model_mtime)
    encoded_names = pipeline.named_steps["preprocessor"].get_feature_names_out()
    importances = pipeline.named_steps["classifier"].feature_importances_
    raw_series = pd.Series(importances, index=encoded_names)

    grouped = {}
    for orig_col in FEATURE_ORDER:
        total = 0.0
        for enc_name, val in raw_series.items():
            clean_name = enc_name.split("__", 1)[1]
            if clean_name == orig_col or clean_name.startswith(orig_col + "_"):
                total += float(val)
        grouped[orig_col] = round(total * 100, 2)

    df_fi = (
        pd.Series(grouped, name="Kontribusi (%)")
        .sort_values(ascending=False)
        .reset_index()
        .rename(columns={"index": "Kode"})
    )
    df_fi["Faktor"] = df_fi["Kode"].map(FEATURE_LABELS)
    return df_fi[["Faktor", "Kontribusi (%)"]]
