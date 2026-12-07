# MOTION DESIGN CHANGELOG — OBSIDIAN ICE GLASS
**File Target:** `PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx`  
**File Sumber (Dipertahankan Utuh):** `PRESENTASI_SEMPRO_ZAINI_LEON.pptx`  
**Jumlah Slide:** 17 Slide (Urutan, Substansi, Grafik, Tabel, Rumus, & Layout Utama Dipertahankan 100%)

---

## 1. Arsitektur Sistem Motion & Transisi Global

| Kategori | Implementasi Teknis PowerPoint Native | Durasi / Ritme |
| :--- | :--- | :--- |
| **Signature Transition** | Native PowerPoint Morph (`EntryEffect = 3954` / `<p159:morph option="byObject"/>`) pada Slide 02–17 | `0.80 detik` (`spd="med"`) |
| **Title Entrance** | `msoAnimEffectFloat` (`30`) atau `msoAnimEffectWipe` (`22`, Dir Left) pada gerbang bab | `0.45–0.55 detik` |
| **Body & Card Text** | `msoAnimEffectFade` (`10`) berurutan logis: Kolom Kiri → Kolom Kanan → Key Takeaway | `0.38–0.55 detik` (jeda `0.10–0.20s`) |
| **Grafik & Jadwal** | `msoAnimEffectWipe` (`22`, Dir Left `4`) agar deret waktu & progress M1–M16 terbaca kronologis | `0.48–0.62 detik` |
| **Diagram Alur Vertikal** | `msoAnimEffectWipe` (`22`, Dir Top `1`) untuk diagram `2.2` & `3.1`; `msoAnimEffectZoom` (`23`) untuk sel LSTM `2.1` | `0.52–0.62 detik` |
| **Emphasis & Ambient Motion** | `msoAnimEffectSpin` (`61`), `msoAnimEffectGrowShrink` (`59` + `AutoReverse`), & `msoAnimEffectLighten` (`78`) | `16–34 detik` (rotasi halus) / `0.65–0.70s` (glow) |

---

## 2. Keluarga Ornamen Baru & Audit Visual

1. **Sunflower Crystal Geometry (`!!sunflower_petals_outer`, `!!sunflower_petals_inner`):**
   - Kelopak kristal radial 16-titik (`STAR_16_POINT`) dan 12-titik (`STAR_12_POINT`) berlapis transparan yang ditempatkan rapi **di belakang** `!!logo_disc` dan `!!unisnu_logo` (Z-order terjaga).
   - Hadir pada Opening (Slide 01), Main Cover (Slide 02), Hub (Slide 03), Gerbang Bab I–III (Slide 04, 07, 13), dan Closing (Slide 17) dengan rotasi lambat kontinyu berlawanan arah (`28s` CW & `34s` CCW).
2. **Light Sweep & Light Trail (`!!light_sweep`, `light_trail_close`):**
   - Busur cahaya tipis (`ARC`) mengorbit lambat di sekitar emblem UNISNU (`16s`), plus garis cahaya (`light_trail_close`) pada Slide 17 yang menyapu halus di atas kartu Penutup & Q&A.
3. **Perbaikan Duplikasi Morph Slide 01:**
   - Membersihkan duplikat `!!crystal_star` dan `!!crystal_diamond` pada Slide 01 file sumber dan melengkapi `!!ring_inner` agar korespondensi objek Morph `1-to-1` berjalan konsisten hingga Slide 17.

---

## 3. Daftar Navigasi Interaktif & Hyperlink (Total 56 Link Aktif)

| Lokasi | Elemen / Tombol | Target Tujuan | Mekanisme PowerPoint |
| :--- | :--- | :--- | :--- |
| **Slide 03 (Navigation Hub)** | `nav_hit_bab1` (Overlay penuh Kartu BAB I) | Slide 04 (`CHAPTER 01 Gate`) | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 03 (Navigation Hub)** | `nav_hit_bab2` (Overlay penuh Kartu BAB II) | Slide 07 (`CHAPTER 02 Gate`) | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 03 (Navigation Hub)** | `nav_hit_bab3` (Overlay penuh Kartu BAB III) | Slide 13 (`CHAPTER 03 Gate`) | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 04 (Gate BAB I)** | `dock_hit_bab2`, `dock_hit_bab3` | Slide 07, Slide 13 | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 07 (Gate BAB II)** | `dock_hit_bab1`, `dock_hit_bab3` | Slide 04, Slide 13 | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 13 (Gate BAB III)** | `dock_hit_bab1`, `dock_hit_bab2` | Slide 04, Slide 07 | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 02–17 (Footer Chrome)** | `nav_prev_s*` (`‹ PREV`) | Slide `N - 1` | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 02–17 (Footer Chrome)** | `nav_hub_s*` (`⌂ HUB`) | Slide 03 (`Navigation Hub`) | Internal Hyperlink (`ppActionHyperlink`) |
| **Slide 02–16 (Footer Chrome)** | `nav_next_s*` (`NEXT ›`) | Slide `N + 1` | Internal Hyperlink (`ppActionHyperlink`) |

---

## 4. Ringkasan Perubahan Per Slide (Slide 01–17)

- **Slide 01 (Pre-Cover):** Duplikasi kristal dibersihkan; ditambah `!!sunflower_petals_outer/inner`, `!!light_sweep`, & `!!ring_inner`; seluruh radial kristal berputar & berdenyut lambat mengelilingi logo UNISNU (`12` animasi), sedangkan identitas teks masuk bertahap (`Fade`).
- **Slide 02 (Main Cover):** Morph dari Pre-Cover menggeser Sunflower + cincin ke kiri (`0.80s`) sambil mempertahankan rotasi halus; judul, tagline, penyusun/pembimbing, serta 4 stat pills masuk bertahap (`Float`, `Fade`, `Wipe`, `23` animasi).
- **Slide 03 (Navigation Hub):** 3 kartu bab diberi *transparent full-card clickable hotspot*, subtle pulse (`1.012x`), masuk berurutan Kartu 1 → 2 → 3 → Key Takeaway (`25` animasi, `6` link).
- **Slide 04, 07, & 13 (Section Gates):** Sistem gerak disamakan 100%: Morph kartu aktif + Sunflower rotation + `Wipe` Judul → `Wipe` Garis Pemisah → `Fade` Deskripsi → `Fade` Daftar Slide (`7` animasi, `5` link termasuk dock antar-bab).
- **Slide 05 (Latar Belakang & Grafik `fig_4_1`):** Grafik Log-RV terbuka melalui `Wipe` kiri-ke-kanan; kartu kanan menyusul berurutan; `!!accent_beam` memperoleh emphasis `Lighten` (`13` animasi, `3` link).
- **Slide 06, 08, 12, 14, & 15 (Slide Teks / Tabel Logis):** Judul `Float` → Subjudul `Fade` → Kolom Kiri → Kolom Kanan → Key Takeaway + glow accent (`9` animasi, `3` link per slide).
- **Slide 09 (Rumus QLIKE):** Kotak rumus `QLIKE(σ², σ_pred²)` masuk halus (`Fade 0.50s`) diikuti emphasis `Lighten` agar persamaan menjadi pusat fokus visual (`13` animasi, `3` link).
- **Slide 10 (Arsitektur LSTM `Gambar 2.1`):** Diagram sel LSTM masuk dengan `Zoom (0.52s)`, disusul 4 model pembanding berurutan (`11` animasi, `3` link).
- **Slide 11 (`Gambar 2.2`) & Slide 16 (`Gambar 3.1`):** Flowchart penelitian terbuka vertikal atas-ke-bawah (`Wipe Dir Top`) mengikuti arah baca diagram (`20` & `12` animasi, `3` link per slide).
- **Slide 17 (Jadwal 16 Minggu & Penutup):** 5 bar progress jadwal (`M1–M16`) muncul berurutan via `Wipe` kiri-ke-kanan; disusul `light_trail_close` + `Terima Kasih & Q&A` (`Fade`) + informasi penyusun + halo Sunflower UNISNU di kanan atas (`44` animasi, `2` link: `PREV` & `HUB`).

---

## 5. Catatan Fitur & Keterbatasan PowerPoint `.pptx`

- **Efek Hover CSS (`mouseOver` visual color swap):** Microsoft PowerPoint pada format standar bebas-makro (`.pptx`) tidak mendukung perubahan warna/glow hover CSS secara dinamis tanpa skrip VBA `.pptm` (yang memicu peringatan makro). Sebagai solusi aman dan kompatibel di semua PC penguji, tombol Hub dilengkapi kursor pointer aktif pada *hyperlink*, border highlight aksen Ice Blue, serta animasi *breathing pulse* ringan (`1.012x`).
