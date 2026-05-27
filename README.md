# CardiaExpert — Sistem Pakar Penyakit Jantung

Aplikasi diagnosis awal penyakit jantung koroner

## Struktur folder (ringkas)

```
apk_penyakitjantung/
├── app.py              # Jalankan aplikasi
├── train.py            # Latih model ML (opsional)
├── core/               # Logika sistem pakar
│   ├── cf.py           # Certainty Factor
│   ├── rules.py        # Basis pengetahuan
│   ├── engine.py       # Inferensi diagnosa
│   ├── maps.py         # Opsi form & mapping dataset
│   ├── ml.py           # Random Forest
│   └── storage.py      # Riwayat konsultasi
├── ui/
│   └── layout.py       # Tampilan profesional
├── views/              # 6 halaman aplikasi
├── data/               # Dataset CSV
└── models/             # Model hasil training
```

## Cara menjalankan

```powershell
cd "d:\semester 6\apk_penyakitjantung"
pip install -r requirements.txt
streamlit run app.py
```

## Cara melihat hasil diagnosis

1. Buka menu **Konsultasi** → isi form → klik **Proses diagnosis**
2. Klik **Buka halaman Hasil Diagnosis** (atau menu **Hasil Diagnosis** di atas)
3. Di sana tampil: diagnosis, nilai CF, saran, dan aturan yang aktif

## Dataset & training ML

1. Unduh CSV dari [Kaggle](https://www.kaggle.com/datasets/jumainzulkaidah/data-penyakit-jantung)
2. Simpan di folder `data/`
3. `python train.py`

## Metode

- **Certainty Factor** (utama) — sistem pakar
- **Random Forest** (opsional) — klasifikasi dari dataset
