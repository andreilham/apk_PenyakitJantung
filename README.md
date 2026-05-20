# Sistem Pakar Diagnosis Penyakit Jantung

Aplikasi **sistem pakar** untuk diagnosis awal penyakit jantung koroner dengan:

- **Frontend:** Streamlit (6 halaman) + alternatif Flask API
- **Backend:** Python — metode **Certainty Factor** + **Random Forest** (opsional)
- **Dataset:** [Data Penyakit Jantung (Kaggle)](https://www.kaggle.com/datasets/jumainzulkaidah/data-penyakit-jantung)

## Struktur proyek

```
apk_penyakitjantung/
├── app.py                 # Entry point Streamlit
├── flask_app.py           # Alternatif Flask
├── backend/
│   ├── certainty_factor.py
│   ├── knowledge_base.py
│   ├── inference.py
│   ├── ml_classifier.py
│   └── history.py
├── pages/                 # 6 halaman UI
├── data/                  # Dataset CSV + riwayat
├── models/                # Model ML hasil training
└── scripts/train_model.py
```

## 6 Halaman Streamlit

| No | Halaman | Fungsi |
|----|---------|--------|
| 1 | Beranda | Pengenalan & navigasi |
| 2 | Konsultasi | Form input gejala pasien |
| 3 | Hasil Diagnosis | Output CF + rekomendasi |
| 4 | Basis Pengetahuan | Daftar aturan MB/MS |
| 5 | Riwayat | Log konsultasi |
| 6 | Tentang | Dokumentasi sistem |

## Instalasi

```bash
cd "d:\semester 6\apk_penyakitjantung"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Menjalankan aplikasi

**Streamlit (disarankan):**

```bash
streamlit run app.py
```

**Flask (API):**

```bash
python flask_app.py
```

## Dataset Kaggle

1. Unduh dari: https://www.kaggle.com/datasets/jumainzulkaidah/data-penyakit-jantung
2. Simpan file `.csv` ke folder `data/`
3. Latih model ML:

```bash
python scripts/train_model.py
```

Sample data sudah tersedia di `data/heart_disease_sample.csv` untuk uji coba.

## Metode

- **Certainty Factor:** `CF = MB - MS`, agregasi gejala dengan rumus kombinasi CF
- **Random Forest:** klasifikasi biner (terindikasi / tidak) dari fitur numerik dataset UCI

## Catatan akademik

Sistem ini untuk **penelitian / tugas kuliah**. Hasil diagnosa bukan pengganti pemeriksaan dokter.

## Push ke GitHub

Repositori Git lokal sudah diinisialisasi. Untuk menghubungkan ke GitHub:

1. Buat repository baru di [github.com/new](https://github.com/new) (nama misalnya `apk-penyakit-jantung`, **tanpa** README/gitignore — sudah ada di lokal).
2. Jalankan di folder proyek (ganti `USERNAME` dan nama repo):

```powershell
cd "d:\semester 6\apk_penyakitjantung"
git remote add origin https://github.com/USERNAME/apk-penyakit-jantung.git
git branch -M main
git push -u origin main
```

Setelah push, clone di komputer lain: `git clone https://github.com/USERNAME/apk-penyakit-jantung.git`
