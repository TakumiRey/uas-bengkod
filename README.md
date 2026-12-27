# Prediksi Keinginan Pindah Kerja Peserta Pelatihan — UAS Bengkel Koding Data Science

Proyek *Capstone* Ujian Akhir Semester (UAS) Bengkel Koding Data Science Universitas Dian Nuswantoro untuk memprediksi keinginan pindah kerja peserta pelatihan (`ingin_pindah_kerja`: `1` = ingin pindah, `0` = tidak ingin pindah) beserta deployment model terbaik ke **Streamlit Cloud**.

- **Nama:** Raihan Ramadhan Hamzah (`A11.2023.15095` — Kelompok `DS-01`)
- **Live Aplikasi Streamlit:** https://prediksi-pindah-kerja-raihan.streamlit.app/

## Struktur File Proyek
- `UAS_Bengkod.ipynb` — Notebook eksperimen lengkap (EDA, Direct Modeling, Modeling dengan Preprocessing bebas *data leakage*, Hyperparameter Tuning 5-Fold Stratified CV, Perbandingan 9 Model, Feature Importance, dan ekspor model).
- `UAS_DS_BENGKOD.csv` — Dataset awal peserta pelatihan (25.000 baris, 27 kolom).
- `model_pindah_kerja.joblib` — Pipeline model terbaik (`ColumnTransformer` + `RandomForestClassifier Tuned`).
- `app.py` — Entry point navigasi utama aplikasi Streamlit.
- `app_pages/` — Halaman-halaman menu aplikasi (`beranda.py`, `deteksi.py`, `faktor.py`).
- `model_utils.py` — Modul pemuatan pipeline model dan konfigurasi fitur.
- `requirements.txt` — Daftar pustaka Python untuk deployment di Streamlit Cloud.
- `.streamlit/config.toml` — Konfigurasi tema tampilan aplikasi Streamlit.

## Ringkasan Performa Model Terbaik (`Random Forest Tuned`)
- **Accuracy:** `86.25%`
- **Precision:** `73.52%`
- **Recall:** `70.05%`
- **F1-Score:** `0.7174`

## Menjalankan Aplikasi Secara Lokal
```bash
pip install -r requirements.txt
streamlit run app.py
```
