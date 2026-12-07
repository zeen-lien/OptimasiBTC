# PROJECT STRUCTURE - Skripsi Volatilitas Bitcoin (Study 2)

Repositori ini difokuskan penuh pada **Study 2**: *Prediksi Realized Volatility Bitcoin Menggunakan Long Short-Term Memory dengan Optimasi Hyperparameter Bayesian Tree-Structured Parzen Estimator (TPE) Berbasis Loss Function QLIKE*.  
Seluruh skrip sekali pakai dan draf perantara yang sudah usang telah dibersihkan setelah di-backup ke riwayat Git (`origin/study2-volatility`).

---

## 1. Peta Direktori Utama

```
jurnal/
├── 01_Panduan_Kampus/        # Pedoman skripsi & contoh template resmi FST UNISNU Jepara
├── 02_Pengajuan_Judul/       # Berkas resmi pengajuan judul Study 2 (DOCX, MD, & PDF ACC)
├── 03_Naskah_Skripsi/
│   └── study2/
│       ├── file final/       # Naskah cetak final SEMPRO siap tanda tangan (bab 1-3.docx & BAB 1-3.pdf)
│       ├── figures/          # Diagram Gambar 2.1, 2.2, 3.1, KODE_DIAGRAM_DRAWIO.md, & logo_unisnu.png
│       ├── PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx  # Slide presentasi SEMPRO Obsidian Ice + Morph
│       ├── MOTION_DESIGN_CHANGELOG.md
│       ├── QUALITY_ASSURANCE_REPORT.md
│       ├── SIMULASI_UJIAN_SEMPRO.docx
│       └── SIMULASI_UJIAN_SEMPRO.md
├── 04_Referensi_Ilmiah/      # 33 PDF referensi ilmiah terkurasi (Utama & Tambahan)
├── 05_Source_Code/
│   ├── data/study2/          # Data Realized Volatility harian (2020–2026) & manifest SHA-256
│   ├── generators/           # Generator aktif presentasi Obsidian Ice Glass (build_obsidian_ice_pptx.py)
│   ├── results/study2/       # Hasil HPO Optuna, final run multi-seed, metrik, & 5 figur Bab 4
│   └── study2_volatility/    # 9 modul inti pipeline eksperimen peramalan volatilitas
├── docs/                     # Protokol pre-registered, audit numerik, matriks gap, & catatan audit
├── references/               # Paket bibliografi Mendeley (literature_matrix.csv & README_MENDELEY.md)
├── tests/                    # 34 unit test kontrak, kalender, split/scaler, & analisis Study 2
├── MASTER_CONTEXT_AI.md      # Konteks menyeluruh proyek untuk AI assistant
├── PANDUAN_PPT_PREMIUM_MORPH_OPENBOT.md  # Blueprint desain & animasi PPTX untuk OpenBot
├── PROJECT_STRUCTURE.md      # Peta struktur repositori aktif (dokumen ini)
├── README.md                 # Dokumentasi utama proyek skripsi
├── TODO.MD                   # Roadmap progres penyusunan skripsi
├── requirements.txt          # Dependensi Python
└── pytest.ini                # Konfigurasi pengujian pytest
```

---

## 2. Modul Komputasi Aktif (`05_Source_Code/study2_volatility/`)

- `s2_config.py`: Konfigurasi path, partisi temporal (2020–2023 DEV, 2024–2025 VAL, 2026 evaluasi temporal), search space, dan baseline.
- `s2_data.py`: Ekstraksi kline 1 jam Binance Vision (81 arsip zip), agregasi realized variance harian UTC, aturan bar (`< 20` & strict `24`), dan konstruksi 6 fitur kausal.
- `s2_models.py`: Pembentukan sekuens `build_samples()`, arsitektur LSTM TensorFlow/Keras, HAR-RV (OLS), GARCH(1,1), dan Persistence.
- `s2_stats.py`: Loss asimetris QLIKE, uji Diebold–Mariano (HAC Newey–West `lag = 5`), dan Moving-Block Bootstrap (`block = 20`, `10.000` replikasi).
- `s2_optuna_search.py`: Optimasi Optuna TPE (`50` trial, `MedianPruner`) berbasis `TimeSeriesSplit(5, gap=lookback+1)`.
- `s2_final_run.py`: Pelatihan model final multi-seed (`5` seed) pada DEV, VAL, dan evaluasi temporal 2026.
- `s2_analyze.py`: Validasi alignment tanggal prediksi (`validate_prediction_alignment`) dan komparasi metrik & inferensi statistik.
- `s2_figures.py`: Generasi 5 figur PNG Bab IV.
- `s2_runlog.py`: Pencatatan provenance, manifest, versi pustaka, dan commit hash.
