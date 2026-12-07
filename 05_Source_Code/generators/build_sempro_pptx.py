"""
Generator Presentasi Seminar Proposal Skripsi (SEMPRO) - UNISNU Jepara
Tema: Crypto + Machine Learning Lab (Obsidian Charcoal, UNISNU Emerald, Crypto Gold, ML Cyan)
Fitur: Transisi Morph Asli (p159:morph byObject + objek bernama '!!') & Animasi Masuk Bertahap.
Seluruh angka & istilah 100% sinkron dengan bab 1-3.docx (BAB 1-3.pdf final).
"""

import os
import zipfile
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

# --- PATHS ---
ROOT = r"d:\OneDrive\Desktop\jurnal"
FIG_DIR = os.path.join(ROOT, "03_Naskah_Skripsi", "study2", "figures")
RES_FIG_DIR = os.path.join(ROOT, "05_Source_Code", "results", "study2", "figures")
OUT_PPTX = os.path.join(ROOT, "03_Naskah_Skripsi", "study2", "PRESENTASI_SEMPRO_ZAINI_LEON.pptx")

LOGO_PATH = os.path.join(FIG_DIR, "logo_unisnu.png")
G21_PATH = os.path.join(FIG_DIR, "gambar_2_1_arsitektur_lstm.png")
G22_PATH = os.path.join(FIG_DIR, "gambar_2_2_kerangka_pemikiran.jpg")
G31_PATH = os.path.join(FIG_DIR, "gambar_3_1_alur_tahapan.jpg")
F41_PATH = os.path.join(RES_FIG_DIR, "fig_4_1_log_rv_timeseries.png")

# --- PALETTE ---
BG_DARK = RGBColor(10, 15, 22)        # #0A0F16 Obsidian
BG_CARD = RGBColor(18, 27, 38)        # #121B26 Card dark slate
BG_CARD_ALT = RGBColor(23, 35, 49)    # #172331 Slightly lighter card
BORDER_SUBTLE = RGBColor(38, 56, 76)  # #26384C Subtle border
WHITE = RGBColor(248, 250, 252)       # #F8FAFC
TEXT_BODY = RGBColor(203, 213, 225)   # #CBD5E1
TEXT_MUTED = RGBColor(148, 163, 184)  # #94A3B8

EMERALD = RGBColor(16, 185, 129)      # #10B981 UNISNU / ML Accent
EMERALD_DARK = RGBColor(6, 78, 59)    # #064E3B Deep emerald tint
GOLD = RGBColor(245, 158, 11)         # #F59E0B Crypto Gold
GOLD_DARK = RGBColor(69, 42, 6)       # #452A06 Deep gold tint
CYAN = RGBColor(56, 189, 248)         # #38BDF8 ML Cyan
CYAN_DARK = RGBColor(12, 54, 79)      # #0C364F Deep cyan tint
ROSE = RGBColor(244, 63, 94)          # #F43F5E Alert / Null hypothesis
ROSE_DARK = RGBColor(68, 17, 31)      # #44111F Deep rose tint

FONT_TITLE = "Segoe UI Semibold"
FONT_BODY = "Segoe UI"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def set_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill=None, line=None, line_pt=1.0, radius=True, name=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = 0.04
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    else:
        shp.fill.background()
    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    if name:
        shp.name = name
    return shp


def add_oval(slide, x, y, w, h, fill, name=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    if name:
        shp.name = name
    return shp


def add_text(slide, x, y, w, h, text, size=14, color=WHITE, bold=False, italic=False,
             font=FONT_BODY, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.2, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    if name:
        tb.name = name
    return tb


def add_rich_lines(slide, x, y, w, h, items, size=13.5, space_after=6, line_spacing=1.2, name=None):
    """items: list of tuples or strings. Each tuple is list of (text, color, bold, font)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        if isinstance(item, str):
            r = p.add_run()
            r.text = item
            r.font.name = FONT_BODY
            r.font.size = Pt(size)
            r.font.color.rgb = TEXT_BODY
        else:
            for seg in item:
                txt = seg[0]
                col = seg[1] if len(seg) > 1 else TEXT_BODY
                bld = seg[2] if len(seg) > 2 else False
                fnt = seg[3] if len(seg) > 3 else FONT_BODY
                r = p.add_run()
                r.text = txt
                r.font.name = fnt
                r.font.size = Pt(size)
                r.font.color.rgb = col
                r.font.bold = bld
    if name:
        tb.name = name
    return tb


def add_picture_fit(slide, path, x, y, max_w, max_h, bg_pad=False, name=None):
    im = Image.open(path)
    iw, ih = im.size
    ratio = iw / ih
    if max_w / max_h > ratio:
        h = max_h
        w = h * ratio
    else:
        w = max_w
        h = w / ratio
    px = x + (max_w - w) / 2
    py = y + (max_h - h) / 2
    if bg_pad:
        pad = 0.08
        add_rect(slide, px - pad, py - pad, w + 2 * pad, h + 2 * pad,
                 fill=WHITE, line=BORDER_SUBTLE, line_pt=1.0, radius=True,
                 name=(name + "_frame") if name else None)
    pic = slide.shapes.add_picture(path, Inches(px), Inches(py), Inches(w), Inches(h))
    if name:
        pic.name = name
    return pic


def add_chrome(slide, slide_num, total_slides, section_tag, title_text, orb_positions):
    """Consistent Morph ambient shapes + header + UNISNU footer."""
    set_bg(slide, BG_DARK)
    # Morphing ambient orbs (dark toned subtle shapes behind cards)
    ox1, oy1, os1 = orb_positions[0]
    ox2, oy2, os2 = orb_positions[1]
    add_oval(slide, ox1, oy1, os1, os1, RGBColor(11, 39, 32), name="!!orb_green")
    add_oval(slide, ox2, oy2, os2, os2, RGBColor(38, 28, 12), name="!!orb_gold")

    # Top accent bar that morphs width/position
    bar_w = 1.6 + (slide_num / total_slides) * 10.6
    add_rect(slide, 0.55, 0.28, 12.23, 0.04, fill=RGBColor(24, 36, 50), radius=False, name="!!progress_track")
    add_rect(slide, 0.55, 0.28, bar_w, 0.04, fill=EMERALD, radius=False, name="!!progress_fill")

    # Section pill badge
    add_rect(slide, 0.55, 0.44, 3.6, 0.30, fill=EMERALD_DARK, line=EMERALD, line_pt=0.9, name="!!section_pill")
    add_text(slide, 0.62, 0.44, 3.46, 0.30, section_tag.upper(), size=9.5, color=EMERALD,
             bold=True, font=FONT_MONO, valign=MSO_ANCHOR.MIDDLE, name="!!section_text")

    # Slide title
    add_text(slide, 0.55, 0.80, 12.2, 0.52, title_text, size=23, color=WHITE, bold=True,
             font=FONT_TITLE, valign=MSO_ANCHOR.MIDDLE, name="!!slide_title")

    # Footer separator & UNISNU branding
    add_rect(slide, 0.55, 6.96, 12.23, 0.015, fill=BORDER_SUBTLE, radius=False, name="!!footer_line")
    pic = slide.shapes.add_picture(LOGO_PATH, Inches(0.55), Inches(7.04), Inches(0.32), Inches(0.32))
    pic.name = "!!unisnu_logo"
    add_text(slide, 0.94, 7.04, 7.2, 0.32,
             "Teknik Informatika • Fakultas Sains dan Teknologi • UNISNU Jepara",
             size=10, color=TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE, name="!!footer_campus")
    add_text(slide, 8.2, 7.04, 3.8, 0.32,
             "Seminar Proposal Skripsi • 2026",
             size=10, color=TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, name="!!footer_event")
    add_rect(slide, 12.15, 7.04, 0.63, 0.30, fill=BG_CARD_ALT, line=EMERALD, line_pt=0.8, name="!!page_badge")
    add_text(slide, 12.15, 7.04, 0.63, 0.30, f"{slide_num:02d}/{total_slides:02d}",
             size=9.5, color=EMERALD, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!page_num")


def build_deck():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]
    TOTAL = 12

    # Track non-chrome shape IDs per slide to animate smoothly on entry
    anim_targets = {}

    def track(slide, shapes):
        anim_targets[len(prs.slides) - 1] = [s.shape_id for s in shapes]

    # =========================================================================
    # SLIDE 1: COVER
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, BG_DARK)
    add_oval(s1, -1.2, -1.2, 5.2, 5.2, RGBColor(11, 39, 32), name="!!orb_green")
    add_oval(s1, 9.6, 3.8, 5.0, 5.0, RGBColor(38, 28, 12), name="!!orb_gold")
    add_rect(s1, 0.55, 0.28, 12.23, 0.04, fill=RGBColor(24, 36, 50), radius=False, name="!!progress_track")
    add_rect(s1, 0.55, 0.28, 1.6, 0.04, fill=EMERALD, radius=False, name="!!progress_fill")

    # Hero card
    c1 = add_rect(s1, 0.70, 0.75, 11.93, 5.95, fill=BG_CARD, line=BORDER_SUBTLE, line_pt=1.2, name="!!hero_card")
    # Logo prominent on Cover (morphs to footer on Slide 2!)
    logo1 = s1.shapes.add_picture(LOGO_PATH, Inches(1.15), Inches(1.20), Inches(1.45), Inches(1.48))
    logo1.name = "!!unisnu_logo"

    add_rect(s1, 2.90, 1.25, 4.9, 0.38, fill=EMERALD_DARK, line=EMERALD, line_pt=1.0, name="!!section_pill")
    add_text(s1, 2.95, 1.25, 4.8, 0.38, "SEMINAR PROPOSAL SKRIPSI  •  S-1 TEKNIK INFORMATIKA",
             size=10.5, color=EMERALD, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER,
             valign=MSO_ANCHOR.MIDDLE, name="!!section_text")

    t1 = add_text(s1, 2.90, 1.78, 9.3, 1.65,
                  "Optimasi Hyperparameter LSTM Menggunakan Algoritma Optuna pada Peramalan Realized Volatility Bitcoin",
                  size=26.5, color=WHITE, bold=True, font=FONT_TITLE, line_spacing=1.18, name="!!slide_title")

    # Accent divider
    div1 = add_rect(s1, 2.90, 3.60, 2.2, 0.06, fill=GOLD, radius=False, name="!!gold_bar")

    # Tech stack badges (Crypto + ML tags)
    tags = [("SPOT BTC/USDT 1H", CYAN, CYAN_DARK),
            ("LSTM MULTIVARIAT", EMERALD, EMERALD_DARK),
            ("OPTUNA TPE (50 TRIAL)", GOLD, GOLD_DARK),
            ("5-FOLD PURGED CV", CYAN, CYAN_DARK)]
    tag_shps = []
    for i, (lbl, col, bg) in enumerate(tags):
        bx = 2.90 + i * 2.34
        b = add_rect(s1, bx, 3.85, 2.20, 0.34, fill=bg, line=col, line_pt=0.8)
        bt = add_text(s1, bx, 3.85, 2.20, 0.34, lbl, size=9, color=col, bold=True, font=FONT_MONO,
                      align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        tag_shps.extend([b, bt])

    # Student & Advisor info card
    info = add_rect(s1, 1.15, 4.60, 11.03, 1.65, fill=BG_CARD_ALT, line=BORDER_SUBTLE, line_pt=1.0)
    id_txt = add_rich_lines(s1, 1.45, 4.78, 6.2, 1.30, [
        [("DISUSUN OLEH", TEXT_MUTED, True, FONT_MONO)],
        [("Zaini Leon Musthofa Kamal", WHITE, True)],
        [("NIM: 231240001455  •  Teknik Informatika", GOLD, False, FONT_MONO)],
    ], size=14, space_after=5)
    adv_txt = add_rich_lines(s1, 7.65, 4.78, 4.3, 1.30, [
        [("DOSEN PEMBIMBING", TEXT_MUTED, True, FONT_MONO)],
        [("Teguh Tamrin, S.Kom., M.Kom.", WHITE, True)],
        [("NIY. 4 761220 17 235  •  UNISNU Jepara", EMERALD, False, FONT_MONO)],
    ], size=13.5, space_after=5)

    add_rect(s1, 0.55, 6.96, 12.23, 0.015, fill=BORDER_SUBTLE, radius=False, name="!!footer_line")
    add_text(s1, 0.55, 7.04, 8.5, 0.30,
             "Fakultas Sains dan Teknologi • Universitas Islam Nahdlatul Ulama Jepara • 2026",
             size=10, color=TEXT_MUTED, name="!!footer_campus")
    add_rect(s1, 12.15, 7.04, 0.63, 0.30, fill=BG_CARD_ALT, line=EMERALD, line_pt=0.8, name="!!page_badge")
    add_text(s1, 12.15, 7.04, 0.63, 0.30, "01/12", size=9.5, color=EMERALD, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!page_num")
    track(s1, [div1, *tag_shps, info, id_txt, adv_txt])

    # =========================================================================
    # SLIDE 2: LATAR BELAKANG
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_chrome(s2, 2, TOTAL, "BAB I  •  LATAR BELAKANG",
               "Mengapa Volatilitas Bitcoin Perlu Diramalkan Secara Otomatis?",
               [(9.5, -1.5, 4.8), (-1.5, 4.2, 4.4)])

    # Left: 3 crisp problem cards
    c2a = add_rect(s2, 0.55, 1.55, 5.75, 1.58, fill=BG_CARD, line=GOLD, line_pt=1.2, name="!!card_1")
    t2a = add_rich_lines(s2, 0.78, 1.68, 5.3, 1.35, [
        [("01  FENOMENA PASAR 24/7 & VOLATILITY CLUSTERING", GOLD, True, FONT_MONO)],
        [("Bitcoin bergerak 24 jam tanpa batas perdagangan harian, memicu lonjakan ekstrem dan pengelompokan volatilitas.", TEXT_BODY, False)],
    ], size=12.5, space_after=6)

    c2b = add_rect(s2, 0.55, 3.30, 5.75, 1.58, fill=BG_CARD, line=CYAN, line_pt=1.2, name="!!card_2")
    t2b = add_rich_lines(s2, 0.78, 3.43, 5.3, 1.35, [
        [("02  KETERBATASAN MODEL LINIER KLASIK", CYAN, True, FONT_MONO)],
        [("Model ekonometrika linier (GARCH, HAR-RV) kerap kesulitan menangkap pola non-linier saat terjadi guncangan pasar mendadak.", TEXT_BODY, False)],
    ], size=12.5, space_after=6)

    c2c = add_rect(s2, 0.55, 5.05, 5.75, 1.65, fill=BG_CARD, line=EMERALD, line_pt=1.2, name="!!card_3")
    t2c = add_rich_lines(s2, 0.78, 5.18, 5.3, 1.42, [
        [("03  KELEMAHAN PENALAAN MANUAL LSTM", EMERALD, True, FONT_MONO)],
        [("LSTM mampu memodelkan dependensi non-linier, namun setelan manual (", TEXT_BODY),
         ("trial-and-error", WHITE, True), (") subjektif → diatasi dengan ", TEXT_BODY),
         ("Optuna TPE", EMERALD, True), (".", TEXT_BODY)],
    ], size=12.5, space_after=6)

    # Right: Visual Realized Volatility time series (BTC phenomenon 2020-2026)
    vis_bg = add_rect(s2, 6.55, 1.55, 6.23, 5.15, fill=BG_CARD, line=BORDER_SUBTLE, line_pt=1.2, name="!!hero_panel")
    vt1 = add_text(s2, 6.78, 1.72, 5.8, 0.35, "DINAMIKA LOG REALIZED VARIANCE BTC/USDT (2020–2026)",
                   size=10.5, color=GOLD, bold=True, font=FONT_MONO)
    pic2 = add_picture_fit(s2, F41_PATH, 6.78, 2.15, 5.78, 3.05, bg_pad=True)
    cap2 = add_rich_lines(s2, 6.78, 5.38, 5.8, 1.15, [
        [("• Sumber: ", TEXT_MUTED, True), ("Binance Vision SPOT BTC/USDT 1 jam (81 arsip bulanan, 2.464 hari valid).", TEXT_BODY)],
        [("• Urgensi: ", EMERALD, True), ("Estimasi volatilitas (besar gejolak t+1) krusial untuk manajemen risiko & posisi, bukan menebak arah harga.", TEXT_BODY)],
    ], size=11.5, space_after=6)
    track(s2, [t2a, t2b, t2c, vt1, pic2, cap2])

    # =========================================================================
    # SLIDE 3: RUMUSAN MASALAH, BATASAN & TUJUAN
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_chrome(s3, 3, TOTAL, "BAB I  •  FOKUS PENELITIAN",
               "Rumusan Masalah, Tujuan, dan Batasan Penelitian",
               [(-1.2, -1.2, 4.4), (9.8, 4.2, 4.6)])

    # Top row: 3 Research Questions (Morph from card_1/2/3!)
    q_data = [
        ("RM 1  •  AKURASI KOMPARATIF", GOLD,
         "Seberapa baik akurasi LSTM-Optuna (QLIKE) dibanding Random Walk Persistence & HAR-RV (plus GARCH(1,1) & LSTM untuned) pada periode 2026?"),
        ("RM 2  •  ANTI-KEBOCORAN DATA", CYAN,
         "Bagaimana rancangan Purged Rolling-Origin CV (gap = lookback + 1) dan penskalaan per lipatan mengisolasi kebocoran informasi temporal?"),
        ("RM 3  •  SIGNIFIKANSI STATISTIK", EMERALD,
         "Apakah keunggulan prediksi LSTM-Optuna terbukti signifikan lewat uji Diebold–Mariano (HAC Newey–West) dan Moving-Block Bootstrap 95% CI?"),
    ]
    q_shps = []
    for i, (hdr, col, desc) in enumerate(q_data):
        qx = 0.55 + i * 4.16
        card = add_rect(s3, qx, 1.55, 3.92, 2.45, fill=BG_CARD, line=col, line_pt=1.3, name=f"!!card_{i+1}")
        txt = add_rich_lines(s3, qx + 0.22, 1.72, 3.48, 2.15, [
            [(hdr, col, True, FONT_MONO)],
            [(desc, TEXT_BODY, False)],
        ], size=12, space_after=8)
        q_shps.append(txt)

    # Bottom: Tujuan vs Batasan
    b_left = add_rect(s3, 0.55, 4.22, 5.95, 2.48, fill=BG_CARD_ALT, line=EMERALD, line_pt=1.1, name="!!hero_panel")
    t_left = add_rich_lines(s3, 0.80, 4.38, 5.45, 2.20, [
        [("TUJUAN PENELITIAN", EMERALD, True, FONT_MONO)],
        [("1. Membangun pipeline peramalan log(RV) harian berbasis LSTM + Optuna TPE (50 trial, MedianPruner).", TEXT_BODY)],
        [("2. Mengukur performa terhadap 4 baseline (primer: Persistence, HAR-RV; sekunder: GARCH(1,1), LSTM untuned).", TEXT_BODY)],
        [("3. Menguji signifikansi statistik melalui DM satu sisi (α = 0,05) & Moving-Block Bootstrap.", TEXT_BODY)],
    ], size=11.5, space_after=6)

    b_right = add_rect(s3, 6.78, 4.22, 6.00, 2.48, fill=BG_CARD_ALT, line=ROSE, line_pt=1.1, name="!!warn_panel")
    t_right = add_rich_lines(s3, 7.03, 4.38, 5.50, 2.20, [
        [("BATASAN PENELITIAN (KEJUJURAN METODOLOGI)", ROSE, True, FONT_MONO)],
        [("• Objek terbatas pada SPOT BTC/USDT kline 1 jam (2020–Sep 2026) dengan 6 fitur kausal.", TEXT_BODY)],
        [("• Proksi RV hanya menghitung kuadrat return open-to-close intra-bar (tanpa return antar-bar).", TEXT_BODY)],
        [("• Evaluasi 2026 (273 hari) ditafsirkan sebagai evaluasi temporal (sebagian pernah ditinjau), bukan ", TEXT_BODY),
         ("pure unseen external holdout", ROSE, True), (".", TEXT_BODY)],
    ], size=11.5, space_after=6)
    track(s3, [*q_shps, t_left, t_right])

    # =========================================================================
    # SLIDE 4: KEBARUAN & GAP PENELITIAN TERDAHULU
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_chrome(s4, 4, TOTAL, "BAB II  •  POSISI RISET & KEBARUAN",
               "Kesenjangan 13 Penelitian Terdahulu & Kebaruan Riset Ini",
               [(9.2, -1.0, 4.8), (0.0, 4.5, 4.2)])

    # Top summary pill
    sum4 = add_rect(s4, 0.55, 1.52, 12.23, 0.72, fill=BG_CARD_ALT, line=BORDER_SUBTLE, line_pt=1.0, name="!!hero_panel")
    tsum4 = add_text(s4, 0.80, 1.58, 11.73, 0.60,
                     "Telaah terhadap 13 studi (2017–2026) di Tabel 2.1 menunjukkan pendekatan ekonometrika klasik linier, studi kripto berbasis harga/arah, serta minimnya validasi kronologis anti-kebocoran.",
                     size=12.5, color=WHITE, valign=MSO_ANCHOR.MIDDLE)

    # 3 Novelty Cards
    nov = [
        ("GAP 01  •  TARGET & METRIK ASIMETRIS", GOLD,
         "Studi terdahulu:\nMayoritas memprediksi arah/harga BTC dengan MSE/RMSE simetris.",
         "Kebaruan kita:\nMemodelkan log Realized Variance (t+1) dengan fungsi kerugian asimetris QLIKE yang peka risiko ekstrem."),
        ("GAP 02  •  ISOLASI KEBOCORAN KETAT", CYAN,
         "Studi terdahulu:\nBanyak studi memakai random split atau normalisasi global sebelum partisi.",
         "Kebaruan kita:\n5-fold Purged Rolling-Origin CV (gap = lookback+1) + fold-specific StandardScaler + evaluasi temporal terisolasi."),
        ("GAP 03  •  OPTIMASI & INFERENSI KETAT", EMERALD,
         "Studi terdahulu:\nHyperparameter LSTM kerap dipilih manual & tanpa uji signifikansi statistik.",
         "Kebaruan kita:\nOptuna TPE (50 trial) + MedianPruner, 5-seed ensemble, serta uji Diebold–Mariano (HAC) + Bootstrap 95% CI."),
    ]
    n_shps = [tsum4]
    for i, (hdr, col, old_t, new_t) in enumerate(nov):
        nx = 0.55 + i * 4.16
        add_rect(s4, nx, 2.45, 3.92, 4.25, fill=BG_CARD, line=col, line_pt=1.3, name=f"!!card_{i+1}")
        nt = add_rich_lines(s4, nx + 0.22, 2.65, 3.48, 3.90, [
            [(hdr, col, True, FONT_MONO)],
            [(old_t, TEXT_MUTED, False)],
            [("─────────────────────", BORDER_SUBTLE, False)],
            [(new_t, WHITE, False)],
        ], size=12, space_after=10)
        n_shps.append(nt)
    track(s4, n_shps)

    # =========================================================================
    # SLIDE 5: LANDASAN TEORI - RV & QLIKE
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_chrome(s5, 5, TOTAL, "BAB II  •  LANDASAN TEORI",
               "Konsep Realized Variance (RV) dan Fungsi Kerugian QLIKE",
               [(-1.0, 3.5, 4.8), (8.8, -1.2, 4.8)])

    # Left Card: RV & Log Transform
    add_rect(s5, 0.55, 1.55, 5.95, 5.15, fill=BG_CARD, line=CYAN, line_pt=1.3, name="!!card_1")
    t5l = add_rich_lines(s5, 0.82, 1.75, 5.40, 4.75, [
        [("PROKSI REALIZED VARIANCE (ANDERSEN & BOLLERSLEV, 1998)", CYAN, True, FONT_MONO)],
        [("Volatilitas laten tidak dapat diamati langsung, sehingga didekati dengan jumlah kuadrat return logaritmik bar 1 jam pada hari UTC ke-t:", TEXT_BODY)],
        [("   RVₜ = Σ [ ln( Cₜ,ₕ / Oₜ,ₕ ) ]²   (bar 1 jam ke-h ∈ Hₜ)", GOLD, True, FONT_MONO)],
        [("• Transformasi Logaritmik:  log RVₜ = ln( RVₜ + 10⁻¹² )", WHITE, True)],
        [("  Menstabilkan distribusi yang sangat menceng ke kanan (right-skewed & heavy-tailed) agar pelatihan LSTM lebih stabil.", TEXT_MUTED)],
        [("• Catatan Definisi: Return dihitung per bar open-to-close (tidak mencakup celah antar-bar).", TEXT_MUTED)],
    ], size=12, space_after=10)

    # Right Card: QLIKE
    add_rect(s5, 6.80, 1.55, 5.98, 5.15, fill=BG_CARD, line=EMERALD, line_pt=1.3, name="!!card_2")
    t5r = add_rich_lines(s5, 7.07, 1.75, 5.45, 4.75, [
        [("FUNGSI KERUGIAN ASIMETRIS QLIKE (PATTON, 2011)", EMERALD, True, FONT_MONO)],
        [("Metrik simetris (MSE/MAE) bias ketika mengevaluasi proksi volatilitas yang berderau (noisy proxy). QLIKE bersifat homogen derajat nol & konsisten:", TEXT_BODY)],
        [("   QLIKE(eₜ) = exp(eₜ) − eₜ − 1\n   dengan  eₜ = log RVₜ − log RV̂ₜ", GOLD, True, FONT_MONO)],
        [("• Penalti Asimetris (Krusial di Manajemen Risiko):", EMERALD, True)],
        [("  Under-prediction (eₜ > 0): risiko gagal terdeteksi dihukum eksponensial jauh lebih berat dibanding over-prediction (eₜ < 0).", TEXT_BODY)],
        [("• Metrik Sekunder: MAE dan RMSE pada skala log RV sebagai pembanding pendukung.", TEXT_MUTED)],
    ], size=12, space_after=9)
    track(s5, [t5l, t5r])

    # =========================================================================
    # SLIDE 6: ARSITEKTUR MODEL USULAN (LSTM) & 4 BASELINE
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_chrome(s6, 6, TOTAL, "BAB II & III  •  MODEL USULAN & PEMBANDING",
               "Arsitektur Sel LSTM (Gambar 2.1) & Empat Model Pembanding",
               [(9.0, -1.2, 5.0), (-1.2, 4.0, 4.2)])

    # Left: Gambar 2.1 in clean card
    add_rect(s6, 0.55, 1.52, 7.35, 5.20, fill=BG_CARD, line=BORDER_SUBTLE, line_pt=1.2, name="!!diagram_box")
    pic6 = add_picture_fit(s6, G21_PATH, 0.72, 1.68, 7.00, 4.42, bg_pad=True)
    cap6 = add_text(s6, 0.72, 6.22, 7.00, 0.40,
                    "Gambar 2.1 Arsitektur Sel dan Aliran Informasi Vanilla LSTM Multivariat-Sekuensial",
                    size=10, color=TEXT_MUTED, italic=True, align=PP_ALIGN.CENTER)

    # Right: Spec & Baselines
    add_rect(s6, 8.12, 1.52, 4.66, 2.25, fill=BG_CARD, line=EMERALD, line_pt=1.2, name="!!card_1")
    t6a = add_rich_lines(s6, 8.32, 1.65, 4.26, 2.00, [
        [("MODEL USULAN: LSTM + OPTUNA", EMERALD, True, FONT_MONO)],
        [("• Tensor Input: [batch_size, lookback, 6]", WHITE, False, FONT_MONO)],
        [("• 3 Gerbang Adaptif: Forget, Input, Output + Cell State cₜ.", TEXT_BODY)],
        [("• Regularisasi Dropout + Optimizer Adam + Dense(1) linear.", TEXT_BODY)],
    ], size=11.5, space_after=5)

    add_rect(s6, 8.12, 3.92, 4.66, 2.80, fill=BG_CARD_ALT, line=GOLD, line_pt=1.2, name="!!card_2")
    t6b = add_rich_lines(s6, 8.32, 4.05, 4.26, 2.55, [
        [("4 MODEL PEMBANDING (TANPA OPTUNA)", GOLD, True, FONT_MONO)],
        [("1. Persistence (Primer): ", CYAN, True), ("Random Walk log RVₜ₊₁ = log RVₜ.", TEXT_BODY)],
        [("2. HAR-RV (Primer): ", CYAN, True), ("Regresi OLS 3 horizon (harian, 7h, 22h).", TEXT_BODY)],
        [("3. GARCH(1,1) (Sekunder): ", TEXT_MUTED, True), ("QML Normal expanding bulanan.", TEXT_BODY)],
        [("4. LSTM Untuned (Sekunder): ", TEXT_MUTED, True), ("Setelan tetap (L=21, U=64, 5 seed).", TEXT_BODY)],
    ], size=11.3, space_after=5)
    track(s6, [pic6, cap6, t6a, t6b])

    # =========================================================================
    # SLIDE 7: KERANGKA PEMIKIRAN KONSEPTUAL (GAMBAR 2.2)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_chrome(s7, 7, TOTAL, "BAB II  •  KERANGKA PEMIKIRAN KONSEPTUAL",
               "Alur Logika Penelitian & Penanganan Kegagalan (Gambar 2.2)",
               [(-1.0, -1.0, 4.6), (9.6, 3.6, 4.8)])

    # Left: Gambar 2.2 portrait cleanly framed
    add_rect(s7, 0.55, 1.50, 5.20, 5.25, fill=BG_CARD, line=BORDER_SUBTLE, line_pt=1.2, name="!!diagram_box")
    pic7 = add_picture_fit(s7, G22_PATH, 0.68, 1.60, 4.94, 5.05, bg_pad=True)

    # Right: 3 clear explanation cards
    c7a = add_rect(s7, 5.98, 1.50, 6.80, 1.62, fill=BG_CARD, line=CYAN, line_pt=1.2, name="!!card_1")
    t7a = add_rich_lines(s7, 6.20, 1.64, 6.36, 1.38, [
        [("ALUR 6 TAHAPAN KONSEPTUAL (MASALAH → H0/H1)", CYAN, True, FONT_MONO)],
        [("Mengalir vertikal dari identifikasi volatilitas 24/7 (t+1), pengumpulan & pembersihan data, pembagian kronologis, optimasi vs pembanding, pelatihan final, hingga uji hipotesis.", TEXT_BODY)],
    ], size=11.8, space_after=6)

    c7b = add_rect(s7, 5.98, 3.30, 6.80, 1.62, fill=BG_CARD, line=EMERALD, line_pt=1.2, name="!!card_2")
    t7b = add_rich_lines(s7, 6.20, 3.44, 6.36, 1.38, [
        [("PEMISAHAN MODEL USULAN VS PEMBANDING", EMERALD, True, FONT_MONO)],
        [("Hanya Model Usulan (LSTM) yang melewati pencarian Optuna TPE (50 trial) & belah ketupat konvergensi. Keempat Model Pembanding beraturan baku langsung masuk Tahap 5.", TEXT_BODY)],
    ], size=11.8, space_after=6)

    c7c = add_rect(s7, 5.98, 5.10, 6.80, 1.65, fill=BG_CARD_ALT, line=ROSE, line_pt=1.2, name="!!card_3")
    t7c = add_rich_lines(s7, 6.20, 5.24, 6.36, 1.40, [
        [("4 JALUR ULANG PENGAMAN KEGAGALAN", ROSE, True, FONT_MONO)],
        [("Menangani berkas korup / hash SHA-256 tak cocok (unduh ulang), sampel fold kurang (perbaiki partisi), trial Optuna gagal/belum layak (loop TPE), dan latihan divergen/prediksi tak selaras.", TEXT_BODY)],
    ], size=11.8, space_after=6)
    track(s7, [pic7, t7a, t7b, t7c])

    # =========================================================================
    # SLIDE 8: HIPOTESIS PENELITIAN (H0 vs H1)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_chrome(s8, 8, TOTAL, "BAB II  •  HIPOTESIS PENELITIAN",
               "Rumusan Hipotesis Statistik (H0 vs H1) & Kriteria Uji",
               [(9.4, -1.2, 4.6), (-1.2, 4.0, 4.6)])

    # Left: H0
    add_rect(s8, 0.55, 1.55, 5.95, 3.25, fill=ROSE_DARK, line=ROSE, line_pt=1.5, name="!!card_1")
    t8_h0 = add_rich_lines(s8, 0.82, 1.75, 5.40, 2.85, [
        [("H0  (HIPOTESIS NOL)", ROSE, True, FONT_MONO)],
        [("E[dₜ] ≥ 0", WHITE, True, FONT_MONO)],
        [("Model LSTM-Optuna (TPE) tidak menghasilkan akurasi peramalan realized volatility Bitcoin yang lebih baik secara signifikan dibandingkan baseline Random Walk Persistence dan HAR-RV berdasarkan metrik QLIKE pada evaluasi temporal 2026.", TEXT_BODY)],
    ], size=12.8, space_after=10)

    # Right: H1
    add_rect(s8, 6.82, 1.55, 5.96, 3.25, fill=EMERALD_DARK, line=EMERALD, line_pt=1.5, name="!!card_2")
    t8_h1 = add_rich_lines(s8, 7.10, 1.75, 5.40, 2.85, [
        [("H1  (HIPOTESIS ALTERNATIF)", EMERALD, True, FONT_MONO)],
        [("E[dₜ] < 0", WHITE, True, FONT_MONO)],
        [("Model LSTM-Optuna (TPE) menghasilkan akurasi peramalan realized volatility Bitcoin yang lebih baik secara signifikan dibandingkan kedua baseline tersebut berdasarkan metrik QLIKE pada evaluasi temporal 2026.", TEXT_BODY)],
    ], size=12.8, space_after=10)

    # Bottom banner: Criteria
    add_rect(s8, 0.55, 5.02, 12.23, 1.70, fill=BG_CARD, line=GOLD, line_pt=1.2, name="!!hero_panel")
    t8_crit = add_rich_lines(s8, 0.82, 5.16, 11.70, 1.45, [
        [("OPERASIONALISASI & KRITERIA KEBERHASILAN (POSITIVE OUTCOME)", GOLD, True, FONT_MONO)],
        [("1. Selisih loss harian dₜ = Loss_QLIKE(LSTM-Optuna)ₜ − Loss_QLIKE(Baseline)ₜ diuji dengan Diebold–Mariano satu sisi (HAC Newey–West lag = 5, α = 0,05).", TEXT_BODY)],
        [("2. Syarat H1 diterima: KEDUA perbandingan primer (vs Persistence & vs HAR-RV) signifikan (p < 0,05) DAN batas atas Moving-Block Bootstrap 95% CI (b = 20, 10.000 reps) bernilai < 0.", WHITE, True)],
    ], size=11.8, space_after=6)
    track(s8, [t8_h0, t8_h1, t8_crit])

    # =========================================================================
    # SLIDE 9: DATA, 6 FITUR KAUSAL & PARTISI TEMPORAL
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_chrome(s9, 9, TOTAL, "BAB III  •  DATA, FITUR & PARTISI WAKTU",
               "Dataset 81 Arsip Bulanan, 6 Fitur Kausal & Jendela Temporal",
               [(-1.0, -1.2, 4.6), (9.5, 4.2, 4.6)])

    # Left: Data + 6 Features
    add_rect(s9, 0.55, 1.52, 6.20, 5.20, fill=BG_CARD, line=CYAN, line_pt=1.2, name="!!card_1")
    t9_l = add_rich_lines(s9, 0.78, 1.70, 5.76, 4.85, [
        [("DATA SPOT BTC/USDT 1 JAM & 6 FITUR KAUSAL (TABEL 3.1)", CYAN, True, FONT_MONO)],
        [("• 81 berkas zip Binance Vision (Jan 2020–Sep 2026) diverifikasi SHA-256 → 2.464 hari valid (hari < 20 bar dibuang; 2024–2026 lengkap 24 bar/hari).", TEXT_BODY)],
        [("1. log_rv     : ", GOLD, True, FONT_MONO), ("ln(RVₜ + 10⁻¹²) — persistensi volatilitas terkini", WHITE, False)],
        [("2. log_range  : ", GOLD, True, FONT_MONO), ("ln(max H / min L) — rentang dispersi intra-hari", WHITE, False)],
        [("3. log_volume : ", GOLD, True, FONT_MONO), ("ln(Σ Vₜ,ₕ + 10⁻¹²) — intensitas transaksi pasar", WHITE, False)],
        [("4. log_absret : ", GOLD, True, FONT_MONO), ("ln(|ln(Cₜ / Cₜ₋₁)| + 10⁻¹²) — guncangan return", WHITE, False)],
        [("5. rv_mean_5  : ", GOLD, True, FONT_MONO), ("rata-rata log RV 5 hari terakhir (mingguan)", WHITE, False)],
        [("6. rv_mean_22 : ", GOLD, True, FONT_MONO), ("rata-rata log RV 22 hari terakhir (bulanan)", WHITE, False)],
    ], size=11.2, space_after=7)

    # Right: Temporal Timeline Cards (3 windows)
    w_cards = [
        ("PENGEMBANGAN (DEV):  2020–2023", "1.460 Observasi Valid",
         "Khusus pelatihan lipatan CV & penalaan hyperparameter Optuna (50 trial).", EMERALD, 1.52),
        ("TRAIN POOL FINAL:  2020–2025", "2.191 Observasi (1.460 + 731)",
         "Pelatihan ulang model final (90% fit / 10% early stopping cronologis, 5 seed) & estimasi baseline.", CYAN, 3.28),
        ("EVALUASI TEMPORAL:  JAN–SEP 2026*", "273 Observasi Valid (24 bar penuh)",
         "Diisolasi dari pelatihan/HPO; ditafsirkan sebagai evaluasi temporal (bukan pure unseen holdout).", GOLD, 5.04),
    ]
    t9_shps = [t9_l]
    for idx, (tit, cnt, desc, col, yy) in enumerate(w_cards):
        add_rect(s9, 6.98, yy, 5.80, 1.66, fill=BG_CARD_ALT, line=col, line_pt=1.3, name=f"!!split_{idx+1}")
        tt = add_rich_lines(s9, 7.22, yy + 0.14, 5.32, 1.40, [
            [(tit, col, True, FONT_MONO)],
            [(cnt, WHITE, True)],
            [(desc, TEXT_BODY, False)],
        ], size=11.8, space_after=4)
        t9_shps.append(tt)
    track(s9, t9_shps)

    # =========================================================================
    # SLIDE 10: OPTIMASI OPTUNA & ANTI-LEAKAGE
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_chrome(s10, 10, TOTAL, "BAB III  •  OPTIMASI & VALIDITAS DATA",
               "Ruang Pencarian Optuna (TPE) & Pengendalian Kebocoran",
               [(9.2, -1.2, 4.8), (-1.2, 4.0, 4.4)])

    # Left: Search Space Table Card
    add_rect(s10, 0.55, 1.52, 6.15, 5.20, fill=BG_CARD, line=GOLD, line_pt=1.2, name="!!card_1")
    t10_l = add_rich_lines(s10, 0.80, 1.70, 5.65, 4.85, [
        [("RUANG PENCARIAN OPTUNA TPE (TABEL 3.3)", GOLD, True, FONT_MONO)],
        [("• 50 Trial (seed=42)  •  MedianPruner (startup=10, warmup=2)", CYAN, True)],
        [("• Objektif: Rata-rata QLIKE pada 5-Fold Purged CV (max 100 epoch, patience=10).", TEXT_BODY)],
        [("  lookback       :  10 – 30 hari  (integer, step 1)", WHITE, False, FONT_MONO)],
        [("  units          :  16 – 128 sel  (integer, step 1)", WHITE, False, FONT_MONO)],
        [("  layers         :  {1, 2} lapisan LSTM", WHITE, False, FONT_MONO)],
        [("  dropout        :  0,05 – 0,40  (step 0,05)", WHITE, False, FONT_MONO)],
        [("  learning_rate  :  3 × 10⁻⁴ – 2 × 10⁻³  (log-uniform)", WHITE, False, FONT_MONO)],
        [("  batch_size     :  {16, 32, 64}", WHITE, False, FONT_MONO)],
    ], size=11.6, space_after=6)

    # Right: 3 Anti-Leakage Shields
    shields = [
        ("LAPISAN 1  •  KAUSALITAS FITUR & JENDELA", EMERALD,
         "Seluruh fitur dibentuk strictly dari data historis hingga t; target y selalu log RVₜ₊₁ tanpa melintasi celah kalender.", 1.52),
        ("LAPISAN 2  •  PURGE GAP (ANTI OVERLAP)", CYAN,
         "TimeSeriesSplit memakai gap = lookback + 1 di kode (catatan deviasi atas protokol terkunci gap = lookback).", 3.28),
        ("LAPISAN 3  •  FOLD-SPECIFIC SCALER & ISOLASI 2026", GOLD,
         "StandardScaler hanya di-fit pada subset latih tiap lipatan & 90% fit pool. Data 2026 tidak pernah ikut HPO/pelatihan.", 5.04),
    ]
    t10_shps = [t10_l]
    for idx, (hdr, col, desc, yy) in enumerate(shields):
        add_rect(s10, 6.95, yy, 5.83, 1.66, fill=BG_CARD_ALT, line=col, line_pt=1.3, name=f"!!split_{idx+1}")
        st = add_rich_lines(s10, 7.18, yy + 0.14, 5.36, 1.40, [
            [(hdr, col, True, FONT_MONO)],
            [(desc, TEXT_BODY, False)],
        ], size=12, space_after=6)
        t10_shps.append(st)
    track(s10, t10_shps)

    # =========================================================================
    # SLIDE 11: ALUR KOMPUTASI (GAMBAR 3.1) & UNIT TESTING
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_chrome(s11, 11, TOTAL, "BAB III  •  ALUR KOMPUTASI & VERIFIKASI",
               "Alur Tahapan Komputasional (Gambar 3.1) & Unit Testing",
               [(-1.0, -1.0, 4.4), (9.6, 3.8, 4.8)])

    # Left: Gambar 3.1 framed cleanly
    add_rect(s11, 0.55, 1.50, 5.05, 5.25, fill=BG_CARD, line=BORDER_SUBTLE, line_pt=1.2, name="!!diagram_box")
    pic11 = add_picture_fit(s11, G31_PATH, 0.68, 1.60, 4.79, 5.05, bg_pad=True)

    # Right Top: Failure handling logic
    add_rect(s11, 5.85, 1.50, 6.93, 2.28, fill=BG_CARD, line=ROSE, line_pt=1.2, name="!!card_1")
    t11_top = add_rich_lines(s11, 6.08, 1.64, 6.45, 2.02, [
        [("PENANGANAN ERROR: SELF-LOOP VS ROLLBACK", ROSE, True, FONT_MONO)],
        [("• Self-Loop Lokal (Tahap 4 & 5): ", WHITE, True), ("Saat lipatan kurang sampel atau trial Optuna error/dipangkas MedianPruner, perbaikan cukup berputar di tahap tersebut.", TEXT_BODY)],
        [("• Rollback Mundur (Tahap 2→1, 6→5, 7→6): ", WHITE, True), ("Saat hash SHA-256 rusak, seluruh seed divergen, atau tanggal prediksi gagal lolos cek keselarasan.", TEXT_BODY)],
    ], size=11.5, space_after=6)

    # Right Bottom: 34 Unit Tests (4 physical files)
    add_rect(s11, 5.85, 3.96, 6.93, 2.79, fill=BG_CARD_ALT, line=EMERALD, line_pt=1.3, name="!!card_2")
    t11_bot = add_rich_lines(s11, 6.08, 4.10, 6.45, 2.52, [
        [("UNIT TESTING MANDIRI: 34/34 SKENARIO LULUS PYTEST LOKAL", EMERALD, True, FONT_MONO)],
        [("1. test_study2.py (15): ", GOLD, True, FONT_MONO), ("SHA-256, 24 bar, anti-leakage, QLIKE, DM, Bootstrap.", TEXT_BODY)],
        [("2. test_s2_calendar.py (7): ", GOLD, True, FONT_MONO), ("Gap kalender Persistence, HAR-RV, dan GARCH(1,1).", TEXT_BODY)],
        [("3. test_s2_split_scaler.py (6): ", GOLD, True, FONT_MONO), ("Isolasi StandardScaler, purge gap, split 90/10.", TEXT_BODY)],
        [("4. test_s2_analyze.py (6): ", GOLD, True, FONT_MONO), ("Validasi keselarasan baris tanggal sebelum DM.", TEXT_BODY)],
    ], size=11.0, space_after=6)
    track(s11, [pic11, t11_top, t11_bot])

    # =========================================================================
    # SLIDE 12: JADWAL PENELITIAN (TABEL 3.6) & PENUTUP
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_chrome(s12, 12, TOTAL, "BAB III  •  JADWAL & PENUTUP",
               "Rencana Jadwal Pelaksanaan (16 Minggu) & Terima Kasih",
               [(9.0, -1.2, 4.8), (-1.2, 4.2, 4.4)])

    # Left: 8-row Gantt visualization matching Tabel 3.6
    add_rect(s12, 0.55, 1.52, 7.65, 5.20, fill=BG_CARD, line=BORDER_SUBTLE, line_pt=1.2, name="!!hero_panel")
    hdr12 = add_text(s12, 0.78, 1.65, 4.2, 0.32, "TAHAPAN KEGIATAN (TABEL 3.6)", size=10.5, color=GOLD, bold=True, font=FONT_MONO)
    gantt_shps = [hdr12]
    for m in range(1, 5):
        mx = 4.95 + (m - 1) * 0.78
        mh = add_text(s12, mx, 1.65, 0.72, 0.32, f"BLN {m}", size=9.5, color=CYAN, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER)
        gantt_shps.append(mh)

    gantt_rows = [
        ("1. Studi literatur & perumusan research gap", [1]),
        ("2. Akuisisi data Binance Vision & hash SHA-256", [1]),
        ("3. Rekayasa 6 fitur kausal & hitung RV", [1, 2]),
        ("4. Partisi temporal & 4 model baseline", [2]),
        ("5. Eksperimen HPO Optuna TPE & Purged CV", [2, 3]),
        ("6. Pelatihan final 5-seed & uji temporal 2026", [3]),
        ("7. Inferensi statistik DM & Bootstrap 95% CI", [3, 4]),
        ("8. Penyusunan laporan skripsi & sidang", [3, 4]),
    ]
    for idx, (label, months) in enumerate(gantt_rows):
        ry = 2.08 + idx * 0.55
        row_bg = add_rect(s12, 0.75, ry, 7.25, 0.45, fill=BG_CARD_ALT if idx % 2 == 0 else BG_DARK, radius=True)
        rt = add_text(s12, 0.88, ry, 4.05, 0.45, label, size=10.5, color=TEXT_BODY, valign=MSO_ANCHOR.MIDDLE)
        gantt_shps.extend([row_bg, rt])
        for m in months:
            mx = 4.98 + (m - 1) * 0.78
            col = EMERALD if m in (1, 2) else (GOLD if m == 3 else CYAN)
            bar = add_rect(s12, mx, ry + 0.09, 0.66, 0.27, fill=col, radius=True)
            gantt_shps.append(bar)

    # Right: Closing / Thank You card
    add_rect(s12, 8.42, 1.52, 4.36, 5.20, fill=EMERALD_DARK, line=EMERALD, line_pt=1.5, name="!!card_1")
    pic12 = s12.shapes.add_picture(LOGO_PATH, Inches(10.05), Inches(1.85), Inches(1.10), Inches(1.12))
    t12_r = add_rich_lines(s12, 8.65, 3.15, 3.90, 3.30, [
        [("TERIMA KASIH", WHITE, True, FONT_TITLE)],
        [("Mohon arahan, koreksi, dan masukan dari Bapak/Ibu Dosen Penguji untuk penyempurnaan penelitian ini.", TEXT_BODY, False)],
        [("─────────────────────", EMERALD, False)],
        [("Zaini Leon Musthofa Kamal\nNIM: 231240001455", GOLD, True, FONT_MONO)],
        [("Pembimbing:\nTeguh Tamrin, S.Kom., M.Kom.", WHITE, False)],
    ], size=12, space_after=8)
    track(s12, [*gantt_shps, pic12, t12_r])

    os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"Saved base PPTX: {OUT_PPTX} ({os.path.getsize(OUT_PPTX):,} bytes)")
    return anim_targets


def inject_morph_and_animations(pptx_path, anim_targets):
    """
    Inject native PowerPoint 2016+/365 Morph (<mc:AlternateContent>...<p159:morph option="byObject"/>)
    on Slides 2..12 and smooth staggered Fade-In (<p:timing>) on content blocks.
    """
    NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
    NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
    NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

    tmp_path = pptx_path + ".tmp"
    with zipfile.ZipFile(pptx_path, "r") as zin, zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("ppt/slides/slide") and item.filename.endswith(".xml"):
                idx_num = int(item.filename.replace("ppt/slides/slide", "").replace(".xml", "")) - 1
                root = etree.fromstring(data)

                # 1. Inject staggered auto fade animations for content elements (so it plays smoothly after transition)
                sids = anim_targets.get(idx_num, [])
                if sids:
                    timing_xml = build_timing_xml(sids, NS_P)
                    old_timing = root.find(f"{{{NS_P}}}timing")
                    if old_timing is not None:
                        root.remove(old_timing)
                    root.append(timing_xml)

                # 2. Inject native PowerPoint Morph on slides 2..12
                if idx_num >= 1:
                    alt = etree.Element(f"{{{NS_MC}}}AlternateContent", nsmap={"mc": NS_MC})
                    choice = etree.SubElement(alt, f"{{{NS_MC}}}Choice",
                                              nsmap={"p159": NS_P159}, Requires="p159")
                    trans = etree.SubElement(choice, f"{{{NS_P}}}transition",
                                             nsmap={"p14": NS_P14}, spd="slow")
                    trans.set(f"{{{NS_P14}}}dur", "850")
                    morph = etree.SubElement(trans, f"{{{NS_P159}}}morph")
                    morph.set("option", "byObject")

                    fb = etree.SubElement(alt, f"{{{NS_MC}}}Fallback")
                    fb_tr = etree.SubElement(fb, f"{{{NS_P}}}transition", spd="med")
                    etree.SubElement(fb_tr, f"{{{NS_P}}}fade")

                    # Place AlternateContent right before <p:timing> if timing exists, else at end
                    t_el = root.find(f"{{{NS_P}}}timing")
                    if t_el is not None:
                        t_el.addprevious(alt)
                    else:
                        root.append(alt)

                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
            zout.writestr(item, data)

    os.replace(tmp_path, pptx_path)
    print(f"Injected native Morph transitions & staggered animations into {pptx_path}")


def build_timing_xml(shape_ids, NS_P):
    """Build valid OOXML <p:timing> with staggered automatic fade-in right after slide opens."""
    NSMAP = {"p": NS_P}
    timing = etree.Element(f"{{{NS_P}}}timing", nsmap=NSMAP)
    tnLst = etree.SubElement(timing, f"{{{NS_P}}}tnLst")
    par_root = etree.SubElement(tnLst, f"{{{NS_P}}}par")
    cTn_root = etree.SubElement(par_root, f"{{{NS_P}}}cTn", id="1", dur="indefinite", restart="never", nodeType="tmRoot")
    ch_root = etree.SubElement(cTn_root, f"{{{NS_P}}}childTnLst")

    seq = etree.SubElement(ch_root, f"{{{NS_P}}}seq", concurrent="1", nextAc="seek")
    cTn_seq = etree.SubElement(seq, f"{{{NS_P}}}cTn", id="2", dur="indefinite", nodeType="mainSeq")
    ch_seq = etree.SubElement(cTn_seq, f"{{{NS_P}}}childTnLst")

    par_step = etree.SubElement(ch_seq, f"{{{NS_P}}}par")
    cTn_step = etree.SubElement(par_step, f"{{{NS_P}}}cTn", id="3", fill="hold")
    st_step = etree.SubElement(cTn_step, f"{{{NS_P}}}stCondLst")
    etree.SubElement(st_step, f"{{{NS_P}}}cond", delay="0")
    ch_step = etree.SubElement(cTn_step, f"{{{NS_P}}}childTnLst")

    nid = 4
    # Group shapes into smooth staggered waves (cap at ~10 waves so busy slides animate cleanly in <1.2s)
    max_waves = 8
    chunk = max(1, (len(shape_ids) + max_waves - 1) // max_waves)
    waves = [shape_ids[i:i + chunk] for i in range(0, len(shape_ids), chunk)]

    for w_idx, wave_ids in enumerate(waves):
        delay_ms = str(w_idx * 90)
        par_w = etree.SubElement(ch_step, f"{{{NS_P}}}par")
        cTn_w = etree.SubElement(par_w, f"{{{NS_P}}}cTn", id=str(nid), fill="hold")
        nid += 1
        st_w = etree.SubElement(cTn_w, f"{{{NS_P}}}stCondLst")
        etree.SubElement(st_w, f"{{{NS_P}}}cond", delay=delay_ms)
        ch_w = etree.SubElement(cTn_w, f"{{{NS_P}}}childTnLst")

        for s_idx, spid in enumerate(wave_ids):
            par_e = etree.SubElement(ch_w, f"{{{NS_P}}}par")
            ntype = "withEffect" if (w_idx == 0 and s_idx == 0) else "withEffect"
            cTn_e = etree.SubElement(par_e, f"{{{NS_P}}}cTn", id=str(nid), presetID="10",
                                     presetClass="entr", presetSubtype="0", fill="hold", nodeType=ntype)
            nid += 1
            st_e = etree.SubElement(cTn_e, f"{{{NS_P}}}stCondLst")
            etree.SubElement(st_e, f"{{{NS_P}}}cond", delay="0")
            ch_e = etree.SubElement(cTn_e, f"{{{NS_P}}}childTnLst")

            set_el = etree.SubElement(ch_e, f"{{{NS_P}}}set")
            cBhvr_s = etree.SubElement(set_el, f"{{{NS_P}}}cBhvr")
            cTn_s = etree.SubElement(cBhvr_s, f"{{{NS_P}}}cTn", id=str(nid), dur="1", fill="hold")
            nid += 1
            st_s = etree.SubElement(cTn_s, f"{{{NS_P}}}stCondLst")
            etree.SubElement(st_s, f"{{{NS_P}}}cond", delay="0")
            tgt_s = etree.SubElement(cBhvr_s, f"{{{NS_P}}}tgtEl")
            etree.SubElement(tgt_s, f"{{{NS_P}}}spTgt", spid=str(spid))
            attr_lst = etree.SubElement(cBhvr_s, f"{{{NS_P}}}attrNameLst")
            etree.SubElement(attr_lst, f"{{{NS_P}}}attrName").text = "style.visibility"
            to_el = etree.SubElement(set_el, f"{{{NS_P}}}to")
            etree.SubElement(to_el, f"{{{NS_P}}}strVal", val="visible")

            anim_eff = etree.SubElement(ch_e, f"{{{NS_P}}}animEffect", transition="in", filter="fade")
            cBhvr_a = etree.SubElement(anim_eff, f"{{{NS_P}}}cBhvr")
            etree.SubElement(cBhvr_a, f"{{{NS_P}}}cTn", id=str(nid), dur="320")
            nid += 1
            tgt_a = etree.SubElement(cBhvr_a, f"{{{NS_P}}}tgtEl")
            etree.SubElement(tgt_a, f"{{{NS_P}}}spTgt", spid=str(spid))

    # Empty prev/next cond lists required by strict OOXML
    prev_lst = etree.SubElement(seq, f"{{{NS_P}}}prevCondLst")
    etree.SubElement(prev_lst, f"{{{NS_P}}}cond", evt="onPrev", delay="0")
    next_lst = etree.SubElement(seq, f"{{{NS_P}}}nextCondLst")
    etree.SubElement(next_lst, f"{{{NS_P}}}cond", evt="onNext", delay="0")
    return timing


if __name__ == "__main__":
    build_deck()
    inject_morph_and_animations(OUT_PPTX, {})
