# QUALITY ASSURANCE REPORT — MOTION DESIGN OVERHAUL
**File Diuji:** `PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx` (`3.195.965 bytes`)  
**File Pembanding Sumber:** `PRESENTASI_SEMPRO_ZAINI_LEON.pptx` (`3.183.341 bytes` — utuh tidak tertimpa)  
**Waktu Verifikasi:** 2026-12-06

---

## 1. Ringkasan Eksekutif Hasil Audit & Pengujian

| Kriteria Pemeriksaan | Hasil Pengujian Terukur | Status |
| :--- | :--- | :--- |
| **Jumlah & Urutan Slide** | 17 / 17 slide identik dengan file sumber | LULUS |
| **Integritas Teks & Angka** | `0` perbedaan (`text_mismatches = 0`) pada seluruh teks non-navigasi di 17 slide | LULUS |
| **Integritas Logo UNISNU** | Rasio aspek tetap proporsional (`0.96 <= w/h <= 1.01`) pada seluruh kemunculan; Z-order di atas ornamen Sunflower | LULUS |
| **Transisi Morph** | `EntryEffect = 3954` (`ppEffectMorphByObject`, `0.80s`) aktif & tervalidasi COM di Slide 02–17 | LULUS |
| **Animasi COM Native** | Semua animasi terdaftar di `TimeLine.MainSequence` terbaca PowerPoint tanpa error (Slide 01–17: total 254 efek terstruktur) | LULUS |
| **Hyperlink & Navigasi** | `56` internal slide hyperlink tervalidasi menunjuk target tepat (`Slide 04`, `07`, `13`, `03 HUB`, `PREV`, `NEXT`) | LULUS |
| **Inspeksi Visual Render PNG** | Seluruh **17 / 17 slide PNG (`1280×720`)** dirender via PowerPoint COM dan diperiksa visual satu per satu | LULUS |

---

## 2. Validasi Per Slide (Konten, Transisi, Animasi, & Hyperlink)

| Slide | Tema / Peran | Text Parity | Morph (`3954`) | Animasi (`MainSequence`) | Hyperlink Terverifikasi | Visual Check PNG |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| **01** | Pre-Cover (Sunflower UNISNU) | OK (2 teks) | Root Opening (`Dur=2.00s`) | `12` (Spin/Pulse/Fade) | `0` (sengaja tanpa bar nav) | Bersih, simetris |
| **02** | Main Cover Identitas | OK (13 teks) | `3954` (`0.80s`) | `23` (Staged Title→Sub→Info→Pills) | `3` (`PREV→S01`, `HUB→S03`, `NEXT→S03`) | Bersih, tidak tumpuk |
| **03** | Navigation Hub Interaktif | OK (20 teks) | `3954` (`0.80s`) | `25` (Cards + Breathing Pulse) | `6` (`BAB1→S04`, `BAB2→S07`, `BAB3→S13`, `PREV`, `HUB`, `NEXT`) | Bersih, terbaca jelas |
| **04** | Section Gate — BAB I | OK (8 teks) | `3954` (`0.80s`) | `7` (Pola Gate Standar) | `5` (`BAB2→S07`, `BAB3→S13`, `PREV`, `HUB`, `NEXT`) | Bersih, dock rapi |
| **05** | BAB I — Latar Belakang & Grafik | OK (14 teks) | `3954` (`0.80s`) | `13` (Wipe Grafik + Kartu) | `3` (`PREV→S04`, `HUB→S03`, `NEXT→S06`) | Grafik `fig_4_1` tajam |
| **06** | BAB I — Rumusan, Tujuan & Batasan | OK (12 teks) | `3954` (`0.80s`) | `9` (Sekuensial Kiri→Kanan) | `3` (`PREV→S05`, `HUB→S03`, `NEXT→S07`) | Bersih, whitespace pas |
| **07** | Section Gate — BAB II | OK (8 teks) | `3954` (`0.80s`) | `7` (Pola Gate Standar) | `5` (`BAB1→S04`, `BAB3→S13`, `PREV`, `HUB`, `NEXT`) | Bersih, dock rapi |
| **08** | BAB II — Kebaruan 13 Studi | OK (12 teks) | `3954` (`0.80s`) | `9` (Sekuensial Kiri→Kanan) | `3` (`PREV→S07`, `HUB→S03`, `NEXT→S09`) | Bersih, terbaca jelas |
| **09** | BAB II — Log-RV & Rumus QLIKE | OK (13 teks) | `3954` (`0.80s`) | `13` (Fade + Emphasis Lighten Rumus) | `3` (`PREV→S08`, `HUB→S03`, `NEXT→S10`) | Rumus 1 baris rapi |
| **10** | BAB II — Arsitektur LSTM & 4 Model | OK (12 teks) | `3954` (`0.80s`) | `11` (Zoom Gambar 2.1 + Kartu) | `3` (`PREV→S09`, `HUB→S03`, `NEXT→S11`) | Diagram `2.1` jelas |
| **11** | BAB II — Kerangka Pemikiran | OK (15 teks) | `3954` (`0.80s`) | `20` (Wipe Top Gambar 2.2 + 3 Kartu) | `3` (`PREV→S10`, `HUB→S03`, `NEXT→S12`) | Diagram `2.2` proporsional |
| **12** | BAB II — Hipotesis & Syarat Uji | OK (12 teks) | `3954` (`0.80s`) | `9` (Sekuensial Kiri→Kanan) | `3` (`PREV→S11`, `HUB→S03`, `NEXT→S13`) | Bersih, terbaca jelas |
| **13** | Section Gate — BAB III | OK (8 teks) | `3954` (`0.80s`) | `7` (Pola Gate Standar) | `5` (`BAB1→S04`, `BAB2→S07`, `PREV`, `HUB`, `NEXT`) | Bersih, dock rapi |
| **14** | BAB III — 81 Arsip, 6 Fitur & Split | OK (12 teks) | `3954` (`0.80s`) | `9` (Sekuensial Kiri→Kanan) | `3` (`PREV→S13`, `HUB→S03`, `NEXT→S15`) | Bersih, terbaca jelas |
| **15** | BAB III — Optuna TPE & Anti-Leakage | OK (12 teks) | `3954` (`0.80s`) | `9` (Sekuensial Kiri→Kanan) | `3` (`PREV→S14`, `HUB→S03`, `NEXT→S16`) | Bersih, terbaca jelas |
| **16** | BAB III — Alur Tahapan & 34 Tests | OK (13 teks) | `3954` (`0.80s`) | `12` (Wipe Top Gambar 3.1 + Kartu) | `3` (`PREV→S15`, `HUB→S03`, `NEXT→S17`) | Diagram `3.1` proporsional |
| **17** | Jadwal 16 Minggu & Penutup Q&A | OK (32 teks) | `3954` (`0.80s`) | `44` (Wipe M1–M16 + Trail + Q&A) | `2` (`PREV→S16`, `HUB→S03`) | Tabel `3.6` & Q&A bersih |

---

## 3. Catatan Pengujian Runtime PowerPoint COM

- **Pembukaan File & Ekspor PNG:** File `PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx` dibuka tanpa error di Microsoft PowerPoint (`Office 16.0` COM), seluruh 17 slide diekspor ke PNG `1280×720`, dan seluruh objek tetap berstatus *editable native shapes/textboxes/pictures* (tanpa konversi ke video atau gambar rata).
- **Catatan Slide Show Otomatis Headless:** Saat dipanggil secara terotomasi lewat COM (`SlideShowSettings.Run()`), Slide 01 aktif (`ActivePos = 01`) dan `SlideShowView.Next()` berpindah ke Slide 02. Pemanggilan lompatan beruntun `GotoSlide()` pada jendela latar belakang terotomasi mengembalikan `ActivePos = 00` ketika dipolling di sesi non-interaktif; oleh karena itu seluruh 56 *hyperlink* tujuan diverifikasi eksplisit di tingkat relasi OOXML (`python-pptx` `target_slide`) maupun properti COM `ActionSettings.Item(1).Action == 7`. Disarankan melakukan 1x klik uji cepat tombol Navigation Hub secara manual di layar penuh (**F5**) sebelum presentasi dimulai.
