# PANDUAN ARSITEKTUR & MOTION DESIGN PPTX PREMIUM (UNTUK REFERENSI OPENBOT)

> **Tujuan File Ini:** Menjadi cetak biru (*blueprint*) teknis lengkap agar AI Agent / OpenBot mampu merancang dan men-generate presentasi PowerPoint (`.pptx`) kelas profesional dengan **Glassmorphism**, **Background Berdimensi**, **Native PowerPoint Morph (`!!`-continuity)**, **Animasi PowerPoint COM Terkoreografi**, **Navigation Hub Interaktif**, serta **Validasi Visual PNG Otomatis** — tanpa hasil yang norak, lambat, bertabrakan, atau sekadar template default.

---

## 1. PRINSIP DESAIN INTI (ANTI-NORAK & EDITORIAL)

1. **Strict 5-Tone Color System (Sedikit Warna Tapi Elegan)**
   - Jangan campur aduk 5–6 warna aksen sekaligus (merah/kuning/hijau/ungu bersamaan). Gunakan pola **Obsidian / Minimalist Glass**:
     - **Kanvas Utama:** Gelap pekat terstruktur (`#05070B` s.d. `#0B1526`).
     - **Kartu Kaca Transparan (*Smoked Glass*):** `#0C1320` / `#111C2E` (`alpha` ~`68%–76%`) dengan garis tepi tipis `#4B5E78` (`alpha` ~`40%`, `0.85–1.0 pt`).
     - **Teks Primer:** Frost White `#F8FAFC`.
     - **Teks Sekunder / Body:** Titanium Silver `#CBD5E1`, Slate `#94A3B8`.
     - **1 Aksen Tunggal Dominan:** Misalnya Ice Blue `#7DD3FC` / Glacier `#BAE6FD` untuk highlight penting, progress bar, garis tepi aktif, dan angka kunci.
2. **Grid Layout 16:9 Widescreen (`13.333 × 7.5 in`) yang Lega (*Spacious*)**
   - Gunakan margin aman konsisten (`x = 0.70` hingga `12.63 in`, lebar konten `11.93 in`).
   - **Maksimal 2 kolom** pada slide isi (`2–4` kartu kaca + 1 kotak **`KEY TAKEAWAY`** di bawah `y = 5.96..6.78`).
   - **Tipografi Konsisten:** Pilih font yang **benar-benar terpasang di Windows** agar tidak berubah saat diekspor PowerPoint (contoh aman: `Segoe UI Semibold` untuk judul, `Segoe UI` untuk isi, `Consolas` untuk kicker/angka/rumus). Cek font dengan Python sebelum merender!
   - **Aspect-Ratio Lock untuk Gambar & Grafik:** Selalu baca dimensi asli gambar lewat `PIL.Image.open(path).size` dan hitung skala proporsional agar diagram/logo tidak pernah gepeng (*stretched*). Jika diagram punya background putih, letakkan di atas sub-bingkai terang (`#E2E8F0`) di dalam kartu gelap agar tetap rapi.

---

## 2. ARSITEKTUR PIPELINE 4 TAHAP (WAJIB UNTUK OPENBOT)

Jangan mengandalkan `python-pptx` saja! `python-pptx` unggul untuk struktur, teks, gambar, dan OOXML dasar, tetapi **tidak mendukung penuh Timeline Animasi & PowerPoint COM rendering**. Gunakan arsitektur **Dual-Engine**:

1. **Tahap 1 — Generator Kanvas & Struktur (`Python` + `PIL/NumPy` + `python-pptx` + `lxml`)**
   - Generate background resolusi tinggi (`1920×1080`).
   - Bangun seluruh slide, kartu kaca transparan (lewat OOXML `alpha`), ornamen geometris, *hyperlink* internal, dan *Speaker Notes*.
   - Beri nama deterministik `!!nama_objek` untuk objek yang akan **di-Morph**.
2. **Tahap 2 — Suntik XML Transisi Native Morph (`lxml` / `zipfile`)**
   - Suntik elemen `<p159:morph option="byObject"/>` di dalam `<mc:AlternateContent>` pada Slide `2..N`.
3. **Tahap 3 — Koreografi Animasi & Pengujian (`PowerShell` + `PowerPoint.Application` COM)**
   - **PENTING (Windows):** Gunakan `PowerShell` `New-Object -ComObject PowerPoint.Application`, **jangan** bergantung pada `win32com.client` Python jika rawan error cache `gen_py`.
   - Pasang *Entrance*, *Emphasis*, *Timing*, dan *Direction* via COM `TimeLine.MainSequence`.
4. **Tahap 4 — Export PNG & Inspeksi Visual Mandiri**
   - Export semua slide ke PNG (`$pres.Export($outDir, "PNG", 1280, 720)`).
   - **Wajib dilihat satu per satu** oleh agent (atau cek bounding box & teks) untuk mendeteksi teks terpotong, formula bertumpuk, atau kartu meluber sebelum diserahkan ke user.

---

## 3. MEMBUAT BACKGROUND FUTURISTIK & KARTU KACA TRANSPARAN ASLI

### A. Resep Kanvas Background `1920×1080` (PIL + NumPy)
Agar background tidak terlihat polos atau murahan, lapis 4 unsur secara halus:
1. **Gradasi Gelap Bergelombang Lembut:** Base `#04060B` → `#0B1526` menggunakan gelombang sinus tipis di NumPy (`np.sin(nx * 2.6 + ny * 1.4) ** 2`).
2. **Volumetric Blooms:** 2–3 elips aksen lembut (`alpha ~25–52`) lalu blur besar (`GaussianBlur(radius=170)`).
3. **Faceted Crystal Shards:** Poligon sudut tajam transparan (`alpha ~44–65`) dengan garis tepi tipis (`alpha ~28–42`) untuk kesan kaca obsidian berpotongan.
4. **Specular Mirror Hairlines & Perspective Floor:** Garis lengkung tipis (`arc` `1–2 px`) + garis perspektif lantai di 14% area bawah + matriks titik mikro (*micro-dot grid*) tipis di sudut kosong.

### B. Kartu Glassmorphism Asli via OOXML (`python-pptx`)
API standar `.fill.fore_color` di `python-pptx` tidak punya kontrol transparansi *alpha* pada *shape*. Gunakan helper OOXML langsung pada `shape._element.spPr`:

```python
from lxml import etree

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"

def apply_glass_style(shape, fill_hex="0C1320", fill_alpha=72000,
                      rim_hex="4B5E78", rim_alpha=42000, line_pt=0.9):
    """fill_alpha: 0..100000 (72000 = 72% opacity, 28% transparan)."""
    spPr = shape._element.spPr
    for tag in ("solidFill", "noFill", "gradFill", "ln"):
        old = spPr.find(f"{{{NS_A}}}{tag}")
        if old is not None:
            spPr.remove(old)

    if fill_alpha > 0:
        sf = etree.SubElement(spPr, f"{{{NS_A}}}solidFill")
        clr = etree.SubElement(sf, f"{{{NS_A}}}srgbClr", val=fill_hex)
        etree.SubElement(clr, f"{{{NS_A}}}alpha", val=str(fill_alpha))
    else:
        etree.SubElement(spPr, f"{{{NS_A}}}noFill")

    if line_pt > 0 and rim_alpha > 0:
        ln = etree.SubElement(spPr, f"{{{NS_A}}}ln", w=str(int(line_pt * 12700)))
        lsf = etree.SubElement(ln, f"{{{NS_A}}}solidFill")
        lclr = etree.SubElement(lsf, f"{{{NS_A}}}srgbClr", val=rim_hex)
        etree.SubElement(lclr, f"{{{NS_A}}}alpha", val=str(rim_alpha))
    else:
        ln = etree.SubElement(spPr, f"{{{NS_A}}}ln")
        etree.SubElement(ln, f"{{{NS_A}}}noFill")
```

---

## 4. RAHASIA UTAMA NATIVE POWERPOINT MORPH (`!!`-CONTINUITY)

Fitur **Morph by Object** di PowerPoint mencocokkan dua shape lintas slide berurutan apabila **keduanya diawali prefiks `!!` dengan nama persis sama** (mis. `!!unisnu_logo` di Slide 1 dan `!!unisnu_logo` di Slide 2).

### Aturan Wajib Agar Morph Selalu Mulus & Berasa
1. **Nama `!!` Harus Unik 1-to-1 per Slide:** Jangan pernah ada dua shape bernama sama (mis. dua `!!crystal_diamond`) di satu slide yang sama! Audit & hapus duplikat.
2. **Aturan Emas Koeksistensi Morph + Animasi (SANGAT KRUSIAL):**
   - **JANGAN PERNAH** menaruh animasi *Entrance* (`Fade`, `Wipe`, `Float`, dll.) ke shape yang namanya diawali `!!`. Jika diberi *Entrance*, PowerPoint menyembunyikan objek tersebut saat transisi berlangsung sehingga efek Morph hancur!
   - Objek `!!` **BOLEH** diberi animasi **Emphasis** (`Spin`, `GrowShrink`, `Transparency`, `Lighten`) karena *Emphasis* tidak menyembunyikan shape di `t = 0`.
3. **Pola Koreografi Morph Kelas Pro:**
   - **Pre-Cover → Cover:** Logo + ornamen radial (`!!sunflower_petals_outer`, `!!sunflower_petals_inner`, `!!ring_outer`, `!!ring_mid`, `!!ring_inner`, `!!light_sweep`) berada di tengah Slide 1 → mengecil, berputar (`shape.rotation += 35°..45°`), dan meluncur ke kiri di Slide 2; sayap kaca `!!hero_frame` mengembang menjadi kartu judul kanan.
   - **Navigation Hub → Section Gates (Portal Effect):** Di Slide 3 terdapat 3 kartu sejajar (`!!bab1_card`, `!!bab2_card`, `!!bab3_card`). Saat masuk Slide 4 (Gate BAB I), `!!bab1_card` membesar menjadi kartu gerbang utama, sementara `!!bab2_card` dan `!!bab3_card` menyusut rapi menjadi *dock pill* di pojok kanan atas! Pola identik diterapkan untuk Slide 7 (`!!bab2_card` membesar) dan Slide 13 (`!!bab3_card` membesar).
   - **Micro-Parallax Kontinu:** `!!shard_tl`, `!!shard_br`, `!!progress_fill`, dan sudut rotasi lambang kristal kanan atas digeser/diputar bertahap pada setiap pergantian slide.
4. **Kontrol Z-Order (`spTree`) untuk Ornamen:**
   - Shape baru di `python-pptx` selalu ditambahkan di lapisan paling atas. Saat menambah kelopak *Sunflower Crystal* (`STAR_16_POINT`, `STAR_12_POINT`, `ARC`) di belakang logo, pindahkan elemen XML-nya tepat **sebelum** `!!ring_outer` / `!!logo_disc` di `slide.shapes._spTree` agar tidak menutup logo atau teks.

### XML Injection untuk Transisi Morph Asli (`byObject`)
```python
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

ac = etree.Element(f"{{{NS_MC}}}AlternateContent", nsmap={"mc": NS_MC})
choice = etree.SubElement(ac, f"{{{NS_MC}}}Choice", Requires="p159", nsmap={"p159": NS_P159})
tr_c = etree.SubElement(choice, f"{{{NS_P}}}transition",
                        attrib={f"{{{NS_P14}}}dur": "800", "spd": "med"},
                        nsmap={"p14": NS_P14})
etree.SubElement(tr_c, f"{{{NS_P159}}}morph", option="byObject")
fb = etree.SubElement(ac, f"{{{NS_MC}}}Fallback")
tr_f = etree.SubElement(fb, f"{{{NS_P}}}transition", attrib={"spd": "med"})
etree.SubElement(tr_f, f"{{{NS_P}}}fade")
slide._element.append(ac)
```
*(Bisa juga diset via COM: `$slide.SlideShowTransition.EntryEffect = 3954; $slide.SlideShowTransition.Duration = 0.80`.)*

---

## 5. KOREOGRAFI ANIMASI MODERN VIA POWERSHELL COM

### Referensi Integer `MsoAnimEffect` Terverifikasi (Office 16.0 PowerPoint COM)
| Efek | Enum ID | Cocok Untuk |
| :--- | :---: | :--- |
| `Fade` | `10` | Teks body, subjudul, pembimbing, keterangan |
| `Wipe` | `22` | Grafik timeline & progress jadwal (`Direction = 4` Left-to-Right), Flowchart vertikal (`Direction = 1` Top-to-Bottom), Garis pembatas |
| `Zoom` | `23` | Diagram blok arsitektur (mis. Arsitektur LSTM) |
| `Float` | `30` | Judul slide (`slide_title`) agar naik halus tanpa kaku |
| `FadedZoom` | `48` | Reveal cepat kombinasi scale + fade |
| `GrowShrink` *(Emphasis)* | `59` | Denyut ringan kartu Hub (`1.012x`) / kristal inti (`1.06x`) dengan `AutoReverse = msoTrue` |
| `Spin` *(Emphasis)* | `61` | Rotasi perlahan ornamen radial (`Duration = 22–34s`, `SmoothStart = False`, `SmoothEnd = False`, `RepeatCount = 50`; `Amount = -360` untuk putaran berlawanan) |
| `Transparency` *(Emphasis)* | `62` | Pergeseran transparansi ornamen dekoratif |
| `Lighten` *(Emphasis)* | `78` | Sorotan halus sesudah rumus (`QLIKE`) atau garis `!!accent_beam` di `KEY TAKEAWAY` |

### Prinsip Timing Anti-Nunggu & Anti-"Typing Effect"
- **Hindari** `Wipe` atau antrean panjang per-kotak di teks isi dengan total delay `> 1 detik` (membuat presenter menunggu seperti efek mesin tik).
- Gunakan **`WithPrevious` (`Trigger = 2`)** dengan pengelompokan **4 tahap logis**:
  1. `0.00s` — Judul Slide (`Float 0.45s`)
  2. `0.10s` — Subjudul (`Fade 0.38s`)
  3. `0.20s–0.40s` — Kolom Kiri / Grafik / Diagram → disusul Kolom Kanan (`0.34s+`)
  4. `0.54s–0.85s` — `KEY TAKEAWAY` (`Fade 0.42s`) + *Emphasis glow* (`Lighten 0.70s`)
- Untuk **Opening & Cover (Slide 1–2)**: semua cincin `!!ring_*`, `!!sunflower_petals_*`, dan `!!light_sweep` langsung aktif berputar sejak `t = 0` tanpa *Entrance* hide, sementara di Slide 2 teks Judul → Tagline → Penyusun/Pembimbing → 4 Stat Pills masuk bertahap secara sadar agar hierarki terbaca elegan.

---

## 6. INTERAKTIVITAS NATIVE `.pptx` (HUB & NAVIGASI)

1. **Trik *Transparent Full-Card Clickable Overlay*:**
   - Di PowerPoint, jika kamu hanya memberi `hyperlink` ke kotak latar kartu (`!!bab1_card`), klik tepat di atas teks bullet di dalam kartu sering kali tidak memicu link.
   - **Solusi:** Tambahkan shape `ROUNDED_RECTANGLE` persis seukuran kartu **di lapisan teratas**, beri `fill_alpha = 100` (`0.1%` hampir transparan total, tanpa border `line_pt = 0`), lalu pasang `hit.click_action.target_slide = target_slide`! Seluruh area kartu menjadi tombol klik sempurna tanpa merubah tampilan visual dan tanpa mengganggu `!!babX_card` yang dipakai Morph!
2. **Bilah Navigasi Footer Konsisten (`‹ PREV` | `⌂ HUB` | `NEXT ›`):**
   - Letakkan 3 tombol pill mini seragam di ruang kosong footer (`y = 7.01, h = 0.28`) pada Slide `2..N`:
     - Di Slide 01 (Pre-Cover): **hilangkan** bar navigasi agar pembukaan sinematik bersih.
     - Di Slide 03 (Hub): sorot tombol `⌂ HUB` sebagai *active pill*.
     - Di Slide Terakhir (`N`): hilangkan tombol `NEXT ›` agar tidak keluar Slide Show tanpa sengaja.
   - Jangan lupa pasang hyperlink juga di dock pills (`CHAPTER 01..03`) pada tiap Section Gate!
3. **Batasan Teknis Jujur `.pptx`:**
   - Format standar bebas-makro (`.pptx`) tidak mendukung animasi perubahan warna CSS `:hover` secara dinamis (butuh macro VBA `.pptm` yang memicu peringatan keamanan). Gunakan kombinasi **tepi aksen Ice Blue**, **pulse ringan `1.012x`**, dan **kursor hyperlink native** sebagai gantinya.

---

## 7. CHECKLIST VALIDASI WAJIB SEBELUM SELESAI

OpenBot **DILARANG** menyatakan selesai sebelum mengecek daftar ini pada file hasil akhir:
- [ ] **Non-Destructive:** Jika meng-overhaul file lama, simpan ke file baru (`*_MOTION_FINAL.pptx`) — jangan menimpa sumber.
- [ ] **Content & Aspect Parity:** Cek terprogram lewat Python bahwa jumlah slide, isi teks non-navigasi, rumus, grafik, tabel, serta rasio aspek logo (`w/h`) tidak bergeser atau berubah.
- [ ] **1-to-1 Morph Integrity:** Pastikan tidak ada nama shape `!!` ganda pada slide yang sama, dan tidak ada shape `!!` yang diberi animasi *Entrance*.
- [ ] **Hyperlink Audit:** Verifikasi seluruh link (`click_action.target_slide` & COM `ActionSettings.Item(1).Action == 7`) menunjuk nomor slide tujuan yang tepat.
- [ ] **Render & Visual Inspection PNG:** Export semua slide ke PNG via PowerPoint COM (`$pres.Export(..., "PNG", 1280, 720)`), lalu baca/cek setiap PNG untuk memastikan nol teks bertumpuk, nol simbol Unicode yang hilang (mis. combining hat `σ̂` di Consolas lebih aman ditulis `σ_pred`), dan nol diagram meluber.

---

## 8. TEMPLATE PROMPT SIAP PAKAI UNTUK OPENBOT

Salin blok di bawah ini ke *system instructions* atau prompt awal OpenBot setiap kali ingin membuat presentasi baru:

```text
Saat membuat atau meng-upgrade file PowerPoint (.pptx), ikuti standar arsitektur berikut:
1. DESAIN & LAYOUT: Gunakan rasio 16:9 (13.333 x 7.5 in), palet 5 warna maksimal (dark canvas + smoked glass cards + titanium/frost text + 1 warna aksen tunggal), font terpasang Windows (Segoe UI / Consolas), maks 2 kolom per slide isi + kotak KEY TAKEAWAY di bawah, dan kunci aspect ratio setiap gambar/logo.
2. BACKGROUND & GLASS: Generate background 1920x1080 berlapis via PIL/NumPy (radial bloom + crystal facets + mirror hairline arcs). Terapkan transparansi kaca asli lewat OOXML `<a:alpha>` pada `solidFill` dan `ln` (jangan solid opaque).
3. MORPH CONTINUITY: Beri nama `!!nama_unik` pada elemen lintas slide (logo, cincin kristal, kartu hub/gerbang, progress bar, shard sudut). Pastikan 1-to-1 unik per slide dan suntik XML `<p159:morph option="byObject"/>` (durasi ~0.80s). JANGAN pernah memberi animasi Entrance pada objek `!!` (hanya boleh Emphasis seperti Spin/GrowShrink/Lighten).
4. ANIMASI VIA POWERSHELL COM: Gunakan PowerShell COM `PowerPoint.Application` (bukan python win32com) untuk mengatur animasi native (`Float=30`, `Fade=10`, `Wipe=22`, `Zoom=23`, `Spin=61`, `GrowShrink=59`, `Lighten=78`) dengan trigger `WithPrevious (2)` dan urutan logis (Judul -> Subjudul -> Grafik/Kiri -> Kanan -> Takeaway) tanpa efek mengetik yang lambat.
5. INTERAKTIVITAS: Untuk kartu Hub yang dapat diklik seluruh areanya, tambahkan transparent overlay hotspot (`alpha=100`, tanpa garis) dengan `click_action.target_slide`. Tambahkan footer bar mini `PREV | HUB | NEXT` yang konsisten.
6. QA VISUAL WAJIB: Export seluruh slide menjadi PNG 1280x720 via PowerPoint COM dan periksa visual satu per satu sebelum menyatakan selesai.
```
