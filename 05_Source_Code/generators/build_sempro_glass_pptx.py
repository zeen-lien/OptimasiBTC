"""
Generator Presentasi Seminar Proposal Skripsi (SEMPRO) - Edisi Frosted Glass & Liquid Mirror
Inspirasi Visual: Deep Midnight Navy/Indigo Glassmorphism + Obsidian Mirror Refraction + Aksen UNISNU Mint/Cyan/Violet.
Fitur:
- Pre-Cover Logo UNISNU -> Morph ke Cover Identitas -> 3 Gerbang Transisi Bab (I, II, III) -> 16 Slide Lengkap.
- Kartu Kaca Transparan Asli (OOXML alpha transparency + frosted rim highlight).
- Deskripsi informatif siap baca + Catatan Pembicara (Speaker Notes) di setiap slide.
- Transisi Morph Asli (p159:morph byObject) + Animasi Masuk Beragam via PowerPoint COM.
"""

import os
import zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# --- PATHS ---
ROOT = r"d:\OneDrive\Desktop\jurnal"
FIG_DIR = os.path.join(ROOT, "03_Naskah_Skripsi", "study2", "figures")
RES_FIG_DIR = os.path.join(ROOT, "05_Source_Code", "results", "study2", "figures")
OUT_PPTX = os.path.join(ROOT, "03_Naskah_Skripsi", "study2", "PRESENTASI_SEMPRO_ZAINI_LEON.pptx")
BG_DIR = os.path.join(FIG_DIR, "_glass_bgs")

LOGO_PATH = os.path.join(FIG_DIR, "logo_unisnu.png")
G21_PATH = os.path.join(FIG_DIR, "gambar_2_1_arsitektur_lstm.png")
G22_PATH = os.path.join(FIG_DIR, "gambar_2_2_kerangka_pemikiran.jpg")
G31_PATH = os.path.join(FIG_DIR, "gambar_3_1_alur_tahapan.jpg")
F41_PATH = os.path.join(RES_FIG_DIR, "fig_4_1_log_rv_timeseries.png")

# --- GLASSMORPHISM PALETTE (from user references: Midnight Indigo + Cyan + Mint + Mirror Silver) ---
WHITE = RGBColor(248, 250, 252)        # #F8FAFC
TEXT_BODY = RGBColor(219, 230, 245)    # #DBE6F5 Crisp frosted white-blue
TEXT_MUTED = RGBColor(148, 168, 198)   # #94A8C6 Soft cool slate

MINT = RGBColor(52, 211, 153)          # #34D399 UNISNU Mint Emerald
CYAN = RGBColor(56, 189, 248)          # #38BDF8 Ice Cyan
INDIGO = RGBColor(129, 140, 248)       # #818CF8 Electric Indigo/Violet
GOLD = RGBColor(251, 191, 36)          # #FBBF24 Amber Crypto Accent
ROSE = RGBColor(251, 113, 133)         # #FB7185 Soft Rose

GLASS_FILL_HEX = "0D1930"              # Deep midnight frosted glass base
GLASS_ALT_HEX = "11213D"               # Slightly brighter frosted glass
GLASS_EMERALD_HEX = "072924"           # Frosted mint-tinted glass
GLASS_ROSE_HEX = "2A0F1E"              # Frosted rose-tinted glass
GLASS_RIM_HEX = "A5C4FF"               # Frosted glass luminous white-blue edge

FONT_TITLE = "Segoe UI Semibold"
FONT_BODY = "Segoe UI"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def generate_glass_backdrops():
    """Generate crisp 1920x1080 liquid-mirror frosted glass background canvases via PIL + NumPy."""
    os.makedirs(BG_DIR, exist_ok=True)
    W, H = 1920, 1080

    # Base vertical/diagonal midnight indigo gradient (#030612 -> #091532 -> #040814)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H

    def make_canvas(blooms, arcs_alpha=42, variant_name="bg.png"):
        r = 4 + 10 * (1 - nx) * (1 - ny) + 8 * np.sin(nx * 2.2) ** 2
        g = 8 + 20 * (1 - nx * 0.5) * (1 - ny * 0.7) + 12 * np.cos(ny * 2.0) ** 2
        b = 20 + 42 * (1 - 0.4 * nx) * (1 - 0.4 * ny) + 16 * np.sin((nx + ny) * 1.8) ** 2
        arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
        base = Image.fromarray(arr, mode="RGB").convert("RGBA")

        # Soft glowing frosted ambient blooms
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for cx, cy, rad, col in blooms:
            gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
        glow = glow.filter(ImageFilter.GaussianBlur(radius=140))
        base = Image.alpha_composite(base, glow)

        # Liquid mirror glass curved refraction arcs (inspired by Ref #2)
        arcs = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ad = ImageDraw.Draw(arcs)
        ad.arc([-380, -420, 1180, 1240], start=280, end=85, fill=(170, 210, 255, arcs_alpha), width=4)
        ad.arc([-340, -380, 1140, 1200], start=285, end=80, fill=(56, 189, 248, arcs_alpha // 2), width=16)
        ad.arc([780, -320, 2320, 1340], start=105, end=255, fill=(180, 220, 255, arcs_alpha), width=3)
        ad.arc([820, -280, 2280, 1300], start=110, end=250, fill=(129, 140, 248, arcs_alpha // 2), width=14)
        # Subtle mirror floor horizon glow at bottom
        ad.line([(0, H - 115), (W, H - 115)], fill=(140, 185, 255, 28), width=2)
        arcs = arcs.filter(ImageFilter.GaussianBlur(radius=3))
        base = Image.alpha_composite(base, arcs)

        # Crisp mirror hairline arcs on top (unblurred)
        crisp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(crisp)
        cd.arc([-380, -420, 1180, 1240], start=295, end=70, fill=(220, 238, 255, 55), width=2)
        cd.arc([780, -320, 2320, 1340], start=120, end=240, fill=(220, 238, 255, 50), width=2)
        base = Image.alpha_composite(base, crisp)

        out_path = os.path.join(BG_DIR, variant_name)
        base.convert("RGB").save(out_path, quality=94)
        return out_path

    bgs = {
        "hero": make_canvas([
            (320, 260, 420, (37, 99, 235, 95)),      # Deep royal blue bloom
            (1560, 780, 440, (16, 185, 129, 75)),    # Emerald mint bloom
            (960, 520, 360, (99, 102, 241, 65)),     # Indigo center aura
        ], arcs_alpha=52, variant_name="bg_hero.jpg"),
        "gate": make_canvas([
            (960, 540, 460, (56, 189, 248, 85)),     # Centered cyan portal glow
            (460, 220, 350, (99, 102, 241, 80)),     # Violet bloom
            (1480, 860, 350, (16, 185, 129, 75)),    # Mint bloom
        ], arcs_alpha=60, variant_name="bg_gate.jpg"),
        "a": make_canvas([
            (1620, 180, 430, (56, 189, 248, 70)),
            (280, 880, 400, (99, 102, 241, 75)),
            (1100, 620, 340, (16, 185, 129, 45)),
        ], arcs_alpha=40, variant_name="bg_content_a.jpg"),
        "b": make_canvas([
            (260, 200, 420, (99, 102, 241, 75)),
            (1600, 840, 420, (16, 185, 129, 65)),
            (900, 320, 320, (56, 189, 248, 45)),
        ], arcs_alpha=40, variant_name="bg_content_b.jpg"),
    }
    return bgs


def apply_glass_style(shape, fill_hex=GLASS_FILL_HEX, fill_alpha=64000, rim_hex=GLASS_RIM_HEX, rim_alpha=35000, line_pt=1.0):
    """Apply genuine OOXML semi-transparent glass fill & frosted rim border."""
    spPr = shape._element.spPr
    NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    # Remove existing fills/lines
    for tag in ("solidFill", "noFill", "gradFill", "ln"):
        old = spPr.find(f"{{{NS_A}}}{tag}")
        if old is not None:
            spPr.remove(old)

    sf = etree.SubElement(spPr, f"{{{NS_A}}}solidFill")
    clr = etree.SubElement(sf, f"{{{NS_A}}}srgbClr", val=fill_hex)
    etree.SubElement(clr, f"{{{NS_A}}}alpha", val=str(fill_alpha))

    ln = etree.SubElement(spPr, f"{{{NS_A}}}ln", w=str(int(line_pt * 12700)))
    lsf = etree.SubElement(ln, f"{{{NS_A}}}solidFill")
    lclr = etree.SubElement(lsf, f"{{{NS_A}}}srgbClr", val=rim_hex)
    etree.SubElement(lclr, f"{{{NS_A}}}alpha", val=str(rim_alpha))


def set_bg_image(slide, img_path):
    pic = slide.shapes.add_picture(img_path, Inches(0), Inches(0), SLIDE_W, SLIDE_H)
    pic.name = "!!bg_canvas"
    return pic


def add_glass_card(slide, x, y, w, h, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=36000, line_pt=1.0, radius=True, name=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = 0.045
    apply_glass_style(shp, fill_hex=fill_hex, fill_alpha=fill_alpha,
                      rim_hex=rim_hex, rim_alpha=rim_alpha, line_pt=line_pt)
    if name:
        shp.name = name
    return shp


def add_solid_bar(slide, x, y, w, h, fill_rgb, radius=False, name=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = 0.25
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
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
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r.font.bold = bold
    r.font.italic = italic
    if name:
        tb.name = name
    return tb


def add_rich(slide, x, y, w, h, items, size=12, space_after=6, line_spacing=1.22, name=None):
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


def add_picture_fit(slide, path, x, y, max_w, max_h, bg_pad=True, name=None):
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
        frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                       Inches(px - pad), Inches(py - pad),
                                       Inches(w + 2 * pad), Inches(h + 2 * pad))
        frame.adjustments[0] = 0.025
        frame.fill.solid()
        frame.fill.fore_color.rgb = WHITE
        frame.line.color.rgb = CYAN
        frame.line.width = Pt(1.0)
        if name:
            frame.name = name + "_frame"
    pic = slide.shapes.add_picture(path, Inches(px), Inches(py), Inches(w), Inches(h))
    if name:
        pic.name = name
    return pic


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def add_chrome(slide, bg_path, slide_num, total, tag, title, accent_rgb=CYAN, accent_hex="38BDF8"):
    set_bg_image(slide, bg_path)
    # Top progress bar (Morph glides width smoothly!)
    add_glass_card(slide, 0.55, 0.25, 12.23, 0.05, fill_hex="1E293B", fill_alpha=55000,
                   rim_alpha=0, radius=False, name="!!progress_track")
    prog_w = 1.1 + (slide_num / total) * 11.13
    add_solid_bar(slide, 0.55, 0.25, prog_w, 0.05, accent_rgb, radius=False, name="!!progress_fill")

    # Section glass pill
    add_glass_card(slide, 0.55, 0.42, 4.1, 0.30, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex=accent_hex, rim_alpha=70000, line_pt=0.9, name="!!section_pill")
    add_text(slide, 0.62, 0.42, 3.96, 0.30, tag.upper(), size=9.2, color=accent_rgb,
             bold=True, font=FONT_MONO, valign=MSO_ANCHOR.MIDDLE, name="!!section_text")

    # Title
    add_text(slide, 0.55, 0.77, 12.2, 0.52, title, size=22.5, color=WHITE, bold=True,
             font=FONT_TITLE, valign=MSO_ANCHOR.MIDDLE, name="!!slide_title")

    # Footer
    add_glass_card(slide, 0.55, 6.96, 12.23, 0.015, fill_hex=GLASS_RIM_HEX, fill_alpha=28000,
                   rim_alpha=0, radius=False, name="!!footer_line")
    pic = slide.shapes.add_picture(LOGO_PATH, Inches(0.55), Inches(7.04), Inches(0.32), Inches(0.32))
    pic.name = "!!unisnu_logo"
    add_text(slide, 0.94, 7.04, 7.2, 0.32,
             "Teknik Informatika • Fakultas Sains dan Teknologi • UNISNU Jepara",
             size=10, color=TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE, name="!!footer_campus")
    add_text(slide, 8.2, 7.04, 3.8, 0.32,
             "Seminar Proposal Skripsi • 2026",
             size=10, color=TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, name="!!footer_event")
    add_glass_card(slide, 12.15, 7.04, 0.63, 0.30, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex=accent_hex, rim_alpha=70000, line_pt=0.8, name="!!page_badge")
    add_text(slide, 12.15, 7.04, 0.63, 0.30, f"{slide_num:02d}/{total:02d}",
             size=9.5, color=accent_rgb, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!page_num")


def add_chapter_gate(prs, bg_path, slide_num, total, bab_code, bab_title, bab_sub,
                     preview_items, accent_rgb, accent_hex, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_image(slide, bg_path)

    # Progress bar continues seamlessly
    add_glass_card(slide, 0.55, 0.25, 12.23, 0.05, fill_hex="1E293B", fill_alpha=55000,
                   rim_alpha=0, radius=False, name="!!progress_track")
    prog_w = 1.1 + (slide_num / total) * 11.13
    add_solid_bar(slide, 0.55, 0.25, prog_w, 0.05, accent_rgb, radius=False, name="!!progress_fill")

    # Frosted glass portal card centered
    add_glass_card(slide, 1.35, 1.15, 10.63, 5.25, fill_hex=GLASS_FILL_HEX, fill_alpha=60000,
                   rim_hex=accent_hex, rim_alpha=65000, line_pt=1.4, name="!!hero_panel")

    # Luminous glass portal pill
    add_glass_card(slide, 5.20, 1.55, 2.93, 0.42, fill_hex=GLASS_ALT_HEX, fill_alpha=78000,
                   rim_hex=accent_hex, rim_alpha=85000, line_pt=1.0, name="!!section_pill")
    add_text(slide, 5.20, 1.55, 2.93, 0.42, f"GERBANG  {bab_code}", size=11, color=accent_rgb,
             bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!section_text")

    add_text(slide, 1.75, 2.15, 9.83, 0.90, bab_title, size=36, color=WHITE, bold=True,
             font=FONT_TITLE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!slide_title")
    add_text(slide, 2.15, 3.05, 9.03, 0.55, bab_sub, size=14, color=TEXT_BODY,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_solid_bar(slide, 5.45, 3.72, 2.43, 0.045, accent_rgb, radius=True)

    # Preview topic pills inside portal
    for i, (num, label) in enumerate(preview_items):
        px = 1.85 + i * 3.28
        add_glass_card(slide, px, 4.10, 3.08, 1.70, fill_hex=GLASS_ALT_HEX, fill_alpha=68000,
                       rim_hex=accent_hex, rim_alpha=45000, line_pt=0.9, name=f"!!card_{i+1}")
        add_rich(slide, px + 0.18, 4.25, 2.72, 1.40, [
            [(num, accent_rgb, True, FONT_MONO)],
            [(label, WHITE, False)],
        ], size=12, space_after=6)

    # Footer
    add_glass_card(slide, 0.55, 6.96, 12.23, 0.015, fill_hex=GLASS_RIM_HEX, fill_alpha=28000,
                   rim_alpha=0, radius=False, name="!!footer_line")
    pic = slide.shapes.add_picture(LOGO_PATH, Inches(0.55), Inches(7.04), Inches(0.32), Inches(0.32))
    pic.name = "!!unisnu_logo"
    add_text(slide, 0.94, 7.04, 7.2, 0.32,
             "Teknik Informatika • Fakultas Sains dan Teknologi • UNISNU Jepara",
             size=10, color=TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE, name="!!footer_campus")
    add_glass_card(slide, 12.15, 7.04, 0.63, 0.30, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex=accent_hex, rim_alpha=70000, line_pt=0.8, name="!!page_badge")
    add_text(slide, 12.15, 7.04, 0.63, 0.30, f"{slide_num:02d}/{total:02d}",
             size=9.5, color=accent_rgb, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!page_num")

    set_notes(slide, notes)
    return slide


def build_deck():
    bgs = generate_glass_backdrops()
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]
    TOTAL = 16

    # =========================================================================
    # SLIDE 1: PRE-COVER (LOGO UNISNU ONLY — MORPH OPENER)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg_image(s1, bgs["hero"])
    add_glass_card(s1, 0.55, 0.25, 12.23, 0.05, fill_hex="1E293B", fill_alpha=55000,
                   rim_alpha=0, radius=False, name="!!progress_track")
    add_solid_bar(s1, 0.55, 0.25, 1.1, 0.05, MINT, radius=False, name="!!progress_fill")

    # Frosted central mirror halo card behind UNISNU logo
    add_glass_card(s1, 3.66, 1.15, 6.00, 5.10, fill_hex=GLASS_FILL_HEX, fill_alpha=52000,
                   rim_hex="34D399", rim_alpha=55000, line_pt=1.3, name="!!hero_panel")
    logo1 = s1.shapes.add_picture(LOGO_PATH, Inches(5.36), Inches(1.65), Inches(2.60), Inches(2.65))
    logo1.name = "!!unisnu_logo"

    add_text(s1, 3.90, 4.55, 5.52, 0.42, "UNIVERSITAS ISLAM NAHDLATUL ULAMA JEPARA",
             size=13, color=WHITE, bold=True, font=FONT_TITLE, align=PP_ALIGN.CENTER)
    add_text(s1, 3.90, 4.98, 5.52, 0.36, "FAKULTAS SAINS DAN TEKNOLOGI  •  TEKNIK INFORMATIKA",
             size=10.5, color=MINT, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER)
    add_glass_card(s1, 5.36, 5.52, 2.60, 0.36, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex="38BDF8", rim_alpha=60000, line_pt=0.8, name="!!section_pill")
    add_text(s1, 5.36, 5.52, 2.60, 0.36, "SEMINAR PROPOSAL 2026", size=10, color=CYAN,
             bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!section_text")

    add_glass_card(s1, 12.15, 7.04, 0.63, 0.30, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex="34D399", rim_alpha=70000, line_pt=0.8, name="!!page_badge")
    add_text(s1, 12.15, 7.04, 0.63, 0.30, "01/16", size=9.5, color=MINT, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!page_num")
    set_notes(s1, "Salam pembuka: Assalamu'alaikum Wr. Wb. Selamat pagi/siang Bapak/Ibu Dosen Penguji dan Bapak Teguh Tamrin selaku pembimbing. Perkenalkan saya Zaini Leon Musthofa Kamal dari Teknik Informatika UNISNU Jepara.")

    # =========================================================================
    # SLIDE 2: COVER IDENTITAS (LOGO MORPHS LEFT!)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg_image(s2, bgs["hero"])
    add_glass_card(s2, 0.55, 0.25, 12.23, 0.05, fill_hex="1E293B", fill_alpha=55000,
                   rim_alpha=0, radius=False, name="!!progress_track")
    add_solid_bar(s2, 0.55, 0.25, 1.85, 0.05, MINT, radius=False, name="!!progress_fill")

    add_glass_card(s2, 0.70, 0.72, 11.93, 6.00, fill_hex=GLASS_FILL_HEX, fill_alpha=60000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=42000, line_pt=1.2, name="!!hero_panel")
    logo2 = s2.shapes.add_picture(LOGO_PATH, Inches(1.15), Inches(1.18), Inches(1.42), Inches(1.45))
    logo2.name = "!!unisnu_logo"

    add_glass_card(s2, 2.88, 1.22, 5.10, 0.38, fill_hex=GLASS_EMERALD_HEX, fill_alpha=76000,
                   rim_hex="34D399", rim_alpha=75000, line_pt=0.9, name="!!section_pill")
    add_text(s2, 2.94, 1.22, 4.98, 0.38, "PROPOSAL SKRIPSI  •  S-1 TEKNIK INFORMATIKA",
             size=10.5, color=MINT, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER,
             valign=MSO_ANCHOR.MIDDLE, name="!!section_text")

    add_text(s2, 2.88, 1.74, 9.35, 1.65,
             "Optimasi Hyperparameter LSTM Menggunakan Algoritma Optuna pada Peramalan Realized Volatility Bitcoin",
             size=26.5, color=WHITE, bold=True, font=FONT_TITLE, line_spacing=1.18, name="!!slide_title")
    add_solid_bar(s2, 2.88, 3.55, 2.4, 0.055, CYAN, radius=True)

    tags = [("SPOT BTC/USDT 1 JAM", CYAN, "38BDF8"),
            ("LSTM MULTIVARIAT", MINT, "34D399"),
            ("OPTUNA TPE (50 TRIAL)", GOLD, "FBBF24"),
            ("5-FOLD PURGED CV", INDIGO, "818CF8")]
    for i, (lbl, col, hx) in enumerate(tags):
        bx = 2.88 + i * 2.34
        add_glass_card(s2, bx, 3.80, 2.20, 0.36, fill_hex=GLASS_ALT_HEX, fill_alpha=75000,
                       rim_hex=hx, rim_alpha=70000, line_pt=0.9)
        add_text(s2, bx, 3.80, 2.20, 0.36, lbl, size=9, color=col, bold=True, font=FONT_MONO,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_glass_card(s2, 1.15, 4.55, 11.03, 1.72, fill_hex=GLASS_ALT_HEX, fill_alpha=68000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=35000, line_pt=1.0)
    add_rich(s2, 1.48, 4.74, 5.8, 1.35, [
        [("DISUSUN OLEH", TEXT_MUTED, True, FONT_MONO)],
        [("Zaini Leon Musthofa Kamal", WHITE, True)],
        [("NIM: 231240001455  •  Teknik Informatika", CYAN, False, FONT_MONO)],
    ], size=14, space_after=5)
    add_rich(s2, 7.55, 4.74, 4.4, 1.35, [
        [("DOSEN PEMBIMBING", TEXT_MUTED, True, FONT_MONO)],
        [("Teguh Tamrin, S.Kom., M.Kom.", WHITE, True)],
        [("NIY. 4 761220 17 235  •  UNISNU Jepara", MINT, False, FONT_MONO)],
    ], size=13.5, space_after=5)

    add_glass_card(s2, 0.55, 6.96, 12.23, 0.015, fill_hex=GLASS_RIM_HEX, fill_alpha=28000,
                   rim_alpha=0, radius=False, name="!!footer_line")
    add_text(s2, 0.55, 7.04, 8.5, 0.30,
             "Fakultas Sains dan Teknologi • Universitas Islam Nahdlatul Ulama Jepara • 2026",
             size=10, color=TEXT_MUTED, name="!!footer_campus")
    add_glass_card(s2, 12.15, 7.04, 0.63, 0.30, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex="34D399", rim_alpha=70000, line_pt=0.8, name="!!page_badge")
    add_text(s2, 12.15, 7.04, 0.63, 0.30, "02/16", size=9.5, color=MINT, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!page_num")
    set_notes(s2, "Izinkan saya memaparkan proposal skripsi saya berjudul: Optimasi Hyperparameter LSTM Menggunakan Algoritma Optuna pada Peramalan Realized Volatility Bitcoin, di bawah bimbingan Bapak Teguh Tamrin, S.Kom., M.Kom.")

    # =========================================================================
    # SLIDE 3: GATE BAB I (PENDAHULUAN)
    # =========================================================================
    add_chapter_gate(
        prs, bgs["gate"], 3, TOTAL, "BAB I", "PENDAHULUAN",
        "Mengapa peramalan gejolak volatilitas Bitcoin penting diteliti dan apa batasan masalahnya?",
        [("01  LATAR BELAKANG", "Pasar 24/7, volatility clustering, keterbatasan model linier, & kelemahan tuning manual LSTM."),
         ("02  RUMUSAN & TUJUAN", "3 pertanyaan riset: akurasi QLIKE, pengendalian leakage, & uji signifikansi DM/Bootstrap."),
         ("03  BATASAN MASALAH", "Data SPOT BTC/USDT 1h (2020–Sep 2026), proksi RV open-to-close, & evaluasi temporal 2026.")],
        CYAN, "38BDF8",
        "Memasuki BAB I Pendahuluan, saya akan menjelaskan latar belakang urgensi riset, rumusan masalah, tujuan, serta batasan penelitian."
    )

    # =========================================================================
    # SLIDE 4: LATAR BELAKANG (READ-READY DETAIL)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_chrome(s4, bgs["a"], 4, TOTAL, "BAB I  •  LATAR BELAKANG & URGENSI",
               "Mengapa Volatilitas Bitcoin Perlu Diramalkan dengan LSTM-Optuna?", CYAN, "38BDF8")

    add_glass_card(s4, 0.55, 1.48, 5.90, 1.65, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="FBBF24", rim_alpha=55000, line_pt=1.1, name="!!card_1")
    add_rich(s4, 0.76, 1.58, 5.48, 1.45, [
        [("1. MASALAH DI PASAR BITCOIN (24 JAM NON-STOP)", GOLD, True, FONT_MONO)],
        [("Bitcoin bertransaksi 24/7 dan memicu ", TEXT_BODY), ("volatility clustering", WHITE, True),
         (": periode tenang diikuti lonjakan ekstrem berkepanjangan. Mengukur besar gejolak (", TEXT_BODY),
         ("bukan arah naik/turun", GOLD, True), (") sangat krusial untuk manajemen risiko portofolio.", TEXT_BODY)],
    ], size=11.3, space_after=4)

    add_glass_card(s4, 0.55, 3.25, 5.90, 1.65, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="38BDF8", rim_alpha=55000, line_pt=1.1, name="!!card_2")
    add_rich(s4, 0.76, 3.35, 5.48, 1.45, [
        [("2. KETERBATASAN MODEL KLASIK & PROKSI HARIAN", CYAN, True, FONT_MONO)],
        [("Model ekonometrika linier seperti GARCH(1,1) dan HAR-RV sering kaku saat lonjakan non-linier mendadak. Selain itu, harga penutupan harian tidak mampu menangkap pergerakan ekstrem di dalam hari (intra-hari).", TEXT_BODY)],
    ], size=11.3, space_after=4)

    add_glass_card(s4, 0.55, 5.02, 5.90, 1.72, fill_hex=GLASS_EMERALD_HEX, fill_alpha=66000,
                   rim_hex="34D399", rim_alpha=65000, line_pt=1.1, name="!!card_3")
    add_rich(s4, 0.76, 5.12, 5.48, 1.52, [
        [("3. SOLUSI: LSTM + OPTIMASI BAYESIAN OPTUNA (TPE)", MINT, True, FONT_MONO)],
        [("LSTM kuat membaca pola sekuensial non-linier, tetapi penyetelan manual (", TEXT_BODY),
         ("trial-and-error", WHITE, True), (") subjektif & boros waktu. Optuna TPE mencari setelan optimal secara objektif dengan fungsi rugi asimetris QLIKE.", TEXT_BODY)],
    ], size=11.3, space_after=4)

    add_glass_card(s4, 6.68, 1.48, 6.10, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=42000, line_pt=1.1, name="!!hero_panel")
    add_text(s4, 6.90, 1.62, 5.66, 0.34, "DINAMIKA HISTORIS LOG REALIZED VARIANCE BTC/USDT (2020–2026)",
             size=10, color=GOLD, bold=True, font=FONT_MONO)
    add_picture_fit(s4, F41_PATH, 6.90, 2.02, 5.66, 2.90, bg_pad=True)
    add_rich(s4, 6.90, 5.06, 5.66, 1.56, [
        [("CARA MEMBACA GRAFIK:", WHITE, True, FONT_MONO)],
        [("• Terlihat jelas pola pengelompokan lonjakan volatilitas ekstrem di 2020–2022, periode lebih landai di 2023–2025, serta lonjakan baru pada 2026.", TEXT_BODY)],
        [("• Sumber: 81 arsip kline 1 jam Binance Vision SPOT BTC/USDT (2.464 hari valid).", MINT, False)],
    ], size=11.0, space_after=5)
    set_notes(s4, "Slide ini merangkum 3 alasan mengapa penelitian ini penting: (1) Bitcoin bergerak 24/7 dengan gejolak non-linier ekstrem; (2) GARCH dan HAR-RV bersifat linier; (3) LSTM butuh penalaan objektif menggunakan Optuna TPE agar tidak tebak-tebakan.")

    # =========================================================================
    # SLIDE 5: RUMUSAN MASALAH, TUJUAN & BATASAN (READ-READY DETAIL)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_chrome(s5, bgs["b"], 5, TOTAL, "BAB I  •  RUMUSAN, TUJUAN & BATASAN",
               "Rumusan Masalah, Tujuan, dan Batasan Kejujuran Metodologi", MINT, "34D399")

    rms = [
        ("RM 1  •  KOMPARASI AKURASI", GOLD, "FBBF24",
         "Seberapa unggul akurasi model LSTM-Optuna (diukur dengan QLIKE primer serta MAE/RMSE sekunder) dibanding baseline Persistence & HAR-RV (plus GARCH(1,1) & LSTM untuned) pada 2026?"),
        ("RM 2  •  PENGENDALIAN KEBOCORAN", CYAN, "38BDF8",
         "Bagaimana skema 5-fold Purged Rolling-Origin CV (jeda pemisah lookback + 1) dan standardisasi fitur per lipatan mencegah kebocoran data masa depan (data leakage)?"),
        ("RM 3  •  SIGNIFIKANSI INFERENSIAL", MINT, "34D399",
         "Apakah keunggulan prediksi LSTM-Optuna terbukti signifikan secara statistik melalui uji Diebold–Mariano satu sisi (Newey–West) & Moving-Block Bootstrap 95% CI?"),
    ]
    for i, (hdr, col, hx, desc) in enumerate(rms):
        rx = 0.55 + i * 4.16
        add_glass_card(s5, rx, 1.48, 3.92, 2.52, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                       rim_hex=hx, rim_alpha=60000, line_pt=1.2, name=f"!!card_{i+1}")
        add_rich(s5, rx + 0.20, 1.62, 3.52, 2.25, [
            [(hdr, col, True, FONT_MONO)],
            [(desc, TEXT_BODY, False)],
        ], size=11.4, space_after=7)

    add_glass_card(s5, 0.55, 4.18, 5.95, 2.56, fill_hex=GLASS_EMERALD_HEX, fill_alpha=64000,
                   rim_hex="34D399", rim_alpha=60000, line_pt=1.1, name="!!hero_panel")
    add_rich(s5, 0.78, 4.30, 5.50, 2.32, [
        [("TUJUAN PENELITIAN", MINT, True, FONT_MONO)],
        [("1. Membangun pipeline peramalan log(RV) t+1 berbasis LSTM multivariat (6 fitur) yang ditala otomatis oleh Optuna TPE (50 trial + MedianPruner).", TEXT_BODY)],
        [("2. Mengevaluasi performa terhadap 4 model pembanding dengan protokol anti-leakage ketat.", TEXT_BODY)],
        [("3. Membuktikan signifikansi empiris dengan uji DM (α = 0,05) & Bootstrap 95% CI.", TEXT_BODY)],
    ], size=11.1, space_after=5)

    add_glass_card(s5, 6.78, 4.18, 6.00, 2.56, fill_hex=GLASS_ROSE_HEX, fill_alpha=64000,
                   rim_hex="FB7185", rim_alpha=65000, line_pt=1.1, name="!!warn_panel")
    add_rich(s5, 7.00, 4.30, 5.55, 2.32, [
        [("BATASAN PENELITIAN (WAJIB DISAMPAIKAN JUJUR)", ROSE, True, FONT_MONO)],
        [("• Data terbatas pada SPOT BTC/USDT kline 1 jam Binance Vision (Jan 2020–Sep 2026).", TEXT_BODY)],
        [("• Proksi RV hanya menghitung kuadrat return open-to-close per bar 1 jam (tidak mencakup return antar-bar/overnight).", TEXT_BODY)],
        [("• Data uji 2026 (273 hari) ditegaskan sebagai evaluasi temporal dengan keterbatasan paparan terdahulu, bukan ", TEXT_BODY),
         ("pure unseen external holdout", ROSE, True), (".", TEXT_BODY)],
    ], size=11.1, space_after=5)
    set_notes(s5, "Catatan penting untuk penguji: Data 2026 memang tidak dipakai saat training maupun optimasi Optuna, tetapi karena sebagian periode sempat ditinjau pada eksplorasi awal, kami jujur menyebutnya sebagai evaluasi temporal, bukan pure unseen external holdout.")

    # =========================================================================
    # SLIDE 6: GATE BAB II (LANDASAN TEORI)
    # =========================================================================
    add_chapter_gate(
        prs, bgs["gate"], 6, TOTAL, "BAB II", "LANDASAN TEORI",
        "Kebaruan dari 13 penelitian terdahulu, teori RV & QLIKE, arsitektur LSTM, kerangka pemikiran, & hipotesis.",
        [("01  GAP & KEBARUAN", "Sintesis 13 studi (Tabel 2.1): target log(RV), anti-leakage ketat, & Optuna + DM/Bootstrap."),
         ("02  TEORI & ARSITEKTUR", "Proksi Realized Variance, fungsi kerugian asimetris QLIKE, Vanilla LSTM, & 4 pembanding."),
         ("03  KERANGKA & HIPOTESIS", "Gambar 2.2 alur konseptual 6 tahap + 4 jalur error, serta hipotesis nol (H0) vs alternatif (H1).")],
        INDIGO, "818CF8",
        "Sekarang kita masuk ke BAB II Landasan Teori: posisi kebaruan riset, rumus dasar RV dan QLIKE, arsitektur LSTM, kerangka pemikiran, hingga hipotesis."
    )

    # =========================================================================
    # SLIDE 7: KEBARUAN & GAP 13 STUDI TERDAHULU
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_chrome(s7, bgs["a"], 7, TOTAL, "BAB II  •  POSISI RISET & KEBARUAN (TABEL 2.1)",
               "Telaah Kritis 13 Penelitian Terdahulu & 3 Kebaruan Utama", INDIGO, "818CF8")

    add_glass_card(s7, 0.55, 1.46, 12.23, 0.72, fill_hex=GLASS_ALT_HEX, fill_alpha=68000,
                   rim_hex="818CF8", rim_alpha=50000, line_pt=1.0, name="!!hero_panel")
    add_text(s7, 0.78, 1.52, 11.77, 0.60,
             "Berdasarkan sintesis 13 jurnal terdahulu (2017–2026 pada Tabel 2.1), studi sebelumnya masih didominasi model linier in-sample, target harga/arah, atau belum menerapkan kontrol kebocoran data yang ketat.",
             size=12, color=WHITE, valign=MSO_ANCHOR.MIDDLE)

    gaps = [
        ("GAP 01  •  TARGET VOLATILITAS & QLIKE", GOLD, "FBBF24",
         "Temuan Literatur Sebelumnya:\nMayoritas riset kripto berfokus memprediksi harga penutupan atau arah naik/turun memakai MSE/RMSE yang simetris.",
         "Kontribusi Penelitian Ini:\nMemodelkan besar gejolak harian (log RV t+1) dengan metrik asimetris QLIKE yang menghukum keras kesalahan under-prediction risiko."),
        ("GAP 02  •  PENGENDALIAN DATA LEAKAGE", CYAN, "38BDF8",
         "Temuan Literatur Sebelumnya:\nBanyak studi deep learning membagi data secara acak atau menormalisasi seluruh dataset sebelum partisi.",
         "Kontribusi Penelitian Ini:\nMenerapkan 5-fold Purged Rolling-Origin CV (gap = lookback+1) & penskalaan hanya pada data latih per lipatan."),
        ("GAP 03  •  PENALAAN OBJEKTIF & UJI STATISTIK", MINT, "34D399",
         "Temuan Literatur Sebelumnya:\nHyperparameter LSTM kerap disetel manual dan komparasi hanya melihat selisih angka error deskriptif.",
         "Kontribusi Penelitian Ini:\nMenggabungkan Optuna TPE (50 trial) + MedianPruner, 5-seed ensemble, serta uji inferensial Diebold–Mariano & Bootstrap 95% CI."),
    ]
    for i, (hdr, col, hx, old_t, new_t) in enumerate(gaps):
        gx = 0.55 + i * 4.16
        add_glass_card(s7, gx, 2.38, 3.92, 4.35, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                       rim_hex=hx, rim_alpha=60000, line_pt=1.2, name=f"!!card_{i+1}")
        add_rich(s7, gx + 0.20, 2.54, 3.52, 4.05, [
            [(hdr, col, True, FONT_MONO)],
            [(old_t, TEXT_MUTED, False)],
            [("──────────────────────", INDIGO, False)],
            [(new_t, WHITE, False)],
        ], size=11.4, space_after=9)
    set_notes(s7, "Dari 13 studi di Tabel 2.1, ada 3 celah riset utama yang kami isi: pertama fokus ke log Realized Volatility dengan QLIKE; kedua isolasi kebocoran data lewat Purged CV dan fold-specific scaler; ketiga penalaan objektif Optuna plus uji statistik DM dan Bootstrap.")

    # =========================================================================
    # SLIDE 8: TEORI RV & QLIKE (READ-READY DETAIL)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_chrome(s8, bgs["b"], 8, TOTAL, "BAB II  •  LANDASAN TEORI MATEMATIS",
               "Proksi Realized Variance (RV) dan Fungsi Kerugian Asimetris QLIKE", CYAN, "38BDF8")

    add_glass_card(s8, 0.55, 1.48, 5.95, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="38BDF8", rim_alpha=60000, line_pt=1.2, name="!!card_1")
    add_rich(s8, 0.80, 1.66, 5.45, 4.90, [
        [("PROKSI REALIZED VARIANCE (ANDERSEN & BOLLERSLEV, 1998)", CYAN, True, FONT_MONO)],
        [("Volatilitas sejati pasar bersifat laten (tak terlihat langsung), sehingga diestimasi memakai jumlah kuadrat log-return bar 1 jam tiap hari UTC:", TEXT_BODY)],
        [("   RVₜ = Σ [ ln( Cₜ,ₕ / Oₜ,ₕ ) ]²   (h ∈ Hₜ bar 1 jam)", GOLD, True, FONT_MONO)],
        [("• Mengapa ditransformasi ke logaritma?  log RVₜ = ln(RVₜ + 10⁻¹²)", WHITE, True)],
        [("  Data RV asli sangat miring ke kanan (heavy-tailed). Skala log menstabilkan varians agar pelatihan LSTM lebih konvergen, ditambah konstanta 10⁻¹² mencegah ln(0).", TEXT_BODY)],
        [("• Pengakuan Batasan: Dihitung murni dari return open-to-close dalam bar 1 jam, tanpa return antar-bar.", TEXT_MUTED)],
    ], size=11.4, space_after=9)

    add_glass_card(s8, 6.80, 1.48, 5.98, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="34D399", rim_alpha=60000, line_pt=1.2, name="!!card_2")
    add_rich(s8, 7.05, 1.66, 5.48, 4.90, [
        [("FUNGSI KERUGIAN ASIMETRIS QLIKE (PATTON, 2011)", MINT, True, FONT_MONO)],
        [("MSE biasa dapat memberi ranking yang bias ketika proksi volatilitas mengandung derau. QLIKE termasuk loss homogen derajat nol yang konsisten:", TEXT_BODY)],
        [("   QLIKE(eₜ) = exp(eₜ) − eₜ − 1\n   dengan  eₜ = log RVₜ − log RV̂ₜ", GOLD, True, FONT_MONO)],
        [("• Mengapa Asimetris Penting bagi Manajemen Risiko?", MINT, True)],
        [("  Jika prediksi terlalu rendah saat pasar meledak (eₜ > 0 / under-prediction), penaltinya naik eksponensial — jauh lebih berat dibanding prediksi agak ketinggian (eₜ < 0).", TEXT_BODY)],
        [("• Metrik Sekunder: MAE dan RMSE dihitung pada skala log RV sebagai tolok ukur tambahan.", TEXT_MUTED)],
    ], size=11.4, space_after=9)
    set_notes(s8, "Kalau ditanya apa itu RV dan kenapa pakai QLIKE: RV dihitung dari jumlah kuadrat return jam-jaman dalam sehari UTC lalu di-log agar stabil. QLIKE dipilih karena bersifat asimetris: gagal mendeteksi lonjakan risiko dihukum jauh lebih berat daripada menaksir terlalu tinggi.")

    # =========================================================================
    # SLIDE 9: ARSITEKTUR LSTM & 4 PEMBANDING
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_chrome(s9, bgs["a"], 9, TOTAL, "BAB II & III  •  MODEL USULAN & BASELINE",
               "Arsitektur Sel LSTM (Gambar 2.1) & Empat Model Pembanding", MINT, "34D399")

    add_glass_card(s9, 0.55, 1.48, 7.30, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=62000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=45000, line_pt=1.1, name="!!diagram_box")
    add_picture_fit(s9, G21_PATH, 0.72, 1.62, 6.96, 4.50, bg_pad=True)
    add_text(s9, 0.72, 6.22, 6.96, 0.42,
             "Gambar 2.1 Mekanisme 3 Gerbang (Forget, Input, Output) & Pembaruan Memori Jangka Panjang cₜ",
             size=10, color=TEXT_MUTED, italic=True, align=PP_ALIGN.CENTER)

    add_glass_card(s9, 8.08, 1.48, 4.70, 2.30, fill_hex=GLASS_EMERALD_HEX, fill_alpha=64000,
                   rim_hex="34D399", rim_alpha=65000, line_pt=1.1, name="!!card_1")
    add_rich(s9, 8.28, 1.60, 4.30, 2.08, [
        [("MODEL USULAN: VANILLA LSTM + OPTUNA", MINT, True, FONT_MONO)],
        [("• Masukan Tensor: [batch_size, lookback, 6]", WHITE, False, FONT_MONO)],
        [("• Forget Gate (fₜ) menyaring memori usang; Input Gate (iₜ) menyerap guncangan baru ke cₜ; Output Gate (oₜ) & Dense(1) menghasilkan prediksi log RVₜ₊₁.", TEXT_BODY)],
    ], size=11.0, space_after=5)

    add_glass_card(s9, 8.08, 3.94, 4.70, 2.80, fill_hex=GLASS_FILL_HEX, fill_alpha=66000,
                   rim_hex="FBBF24", rim_alpha=60000, line_pt=1.1, name="!!card_2")
    add_rich(s9, 8.28, 4.06, 4.30, 2.56, [
        [("4 MODEL PEMBANDING (TANPA OPTUNA)", GOLD, True, FONT_MONO)],
        [("1. Persistence (Primer): ", CYAN, True), ("Baseline naif log RVₜ₊₁ = log RVₜ (hari berurutan).", TEXT_BODY)],
        [("2. HAR-RV (Primer): ", CYAN, True), ("Regresi OLS 3 horizon (harian, 7h, 22h) pada Train Pool.", TEXT_BODY)],
        [("3. GARCH(1,1) (Sekunder): ", TEXT_MUTED, True), ("QML Normal expanding window bulanan.", TEXT_BODY)],
        [("4. LSTM Untuned (Sekunder): ", TEXT_MUTED, True), ("Setelan baku (L=21, U=64, 5 seed).", TEXT_BODY)],
    ], size=10.9, space_after=5)
    set_notes(s9, "LSTM dipilih karena mampu mengingat memori jangka panjang melalui Cell State c_t dan tiga gerbang adaptifnya. Pembanding utama adalah Persistence dan HAR-RV yang akan diuji signifikansi DM-nya, sementara GARCH dan LSTM Untuned berfungsi sebagai pembanding sekunder.")

    # =========================================================================
    # SLIDE 10: KERANGKA PEMIKIRAN KONSEPTUAL (GAMBAR 2.2)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_chrome(s10, bgs["b"], 10, TOTAL, "BAB II  •  KERANGKA PEMIKIRAN KONSEPTUAL",
               "Alur Logis Kerangka Pemikiran & 4 Jalur Pengaman (Gambar 2.2)", INDIGO, "818CF8")

    add_glass_card(s10, 0.55, 1.46, 5.18, 5.28, fill_hex=GLASS_FILL_HEX, fill_alpha=62000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=45000, line_pt=1.1, name="!!diagram_box")
    add_picture_fit(s10, G22_PATH, 0.68, 1.56, 4.92, 5.08, bg_pad=True)

    add_glass_card(s10, 5.96, 1.46, 6.82, 1.62, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="38BDF8", rim_alpha=55000, line_pt=1.1, name="!!card_1")
    add_rich(s10, 6.18, 1.58, 6.38, 1.40, [
        [("1. ALUR VERTIKAL 6 TAHAP YANG MUDAH DITELUSURI", CYAN, True, FONT_MONO)],
        [("Dimulai dari identifikasi volatilitas 24/7 (t+1), pengumpulan & pembersihan data (6 fitur), partisi kronologis dengan jeda anti-bocor, optimasi vs pembanding, pelatihan final, hingga uji hipotesis H0/H1.", TEXT_BODY)],
    ], size=11.3, space_after=5)

    add_glass_card(s10, 5.96, 3.26, 6.82, 1.62, fill_hex=GLASS_EMERALD_HEX, fill_alpha=64000,
                   rim_hex="34D399", rim_alpha=60000, line_pt=1.1, name="!!card_2")
    add_rich(s10, 6.18, 3.38, 6.38, 1.40, [
        [("2. MENGAPA MODEL PEMBANDING LANGSUNG KE TAHAP 5?", MINT, True, FONT_MONO)],
        [("Hanya Model Usulan (LSTM) yang melewati Optuna TPE (50 trial) dan keputusan konvergensi. Keempat Model Pembanding beraturan tetap tidak ikut Optuna, lalu sama-sama disiapkan pada Train Pool 2020–2025 di Tahap 5.", TEXT_BODY)],
    ], size=11.3, space_after=5)

    add_glass_card(s10, 5.96, 5.06, 6.82, 1.68, fill_hex=GLASS_ROSE_HEX, fill_alpha=64000,
                   rim_hex="FB7185", rim_alpha=60000, line_pt=1.1, name="!!card_3")
    add_rich(s10, 6.18, 5.18, 6.38, 1.46, [
        [("3. EMPAT JALUR ULANG SAAT TERJADI KEGAGALAN", ROSE, True, FONT_MONO)],
        [("• Jalur Ulang Data: berkas rusak / hash SHA-256 salah → unduh ulang.", TEXT_BODY)],
        [("• Jalur Ulang Partisi: lipatan kurang sampel → perbaiki batas partisi.", TEXT_BODY)],
        [("• Umpan Balik Optuna & Latih/Uji: trial NaN dilewati; latihan divergen/prediksi tak selaras diulang di Tahap 5 (khusus LSTM-Optuna berulang kembali ke 4).", TEXT_BODY)],
    ], size=10.8, space_after=4)
    set_notes(s10, "Gambar 2.2 memisahkan tegas cabang Model Usulan yang butuh optimasi Optuna dengan Model Pembanding yang aturannya baku. Keduanya baru bertemu di Tahap 5 (Train Pool 2020-2025) lalu diuji bersama pada Tahap 6.")

    # =========================================================================
    # SLIDE 11: HIPOTESIS STATISTIK (H0 vs H1)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_chrome(s11, bgs["a"], 11, TOTAL, "BAB II  •  HIPOTESIS PENELITIAN",
               "Rumusan Hipotesis Statistik (H0 vs H1) & Syarat Keberhasilan", GOLD, "FBBF24")

    add_glass_card(s11, 0.55, 1.48, 5.95, 3.25, fill_hex=GLASS_ROSE_HEX, fill_alpha=68000,
                   rim_hex="FB7185", rim_alpha=75000, line_pt=1.4, name="!!card_1")
    add_rich(s11, 0.80, 1.66, 5.45, 2.90, [
        [("H0  (HIPOTESIS NOL)", ROSE, True, FONT_MONO)],
        [("E[dₜ] ≥ 0", WHITE, True, FONT_MONO)],
        [("Model peramalan LSTM dengan optimasi Optuna (TPE) TIDAK menghasilkan akurasi realized volatility Bitcoin yang lebih baik secara signifikan daripada Random Walk Persistence dan HAR-RV berdasarkan QLIKE pada evaluasi temporal 2026.", TEXT_BODY)],
    ], size=12.2, space_after=9)

    add_glass_card(s11, 6.82, 1.48, 5.96, 3.25, fill_hex=GLASS_EMERALD_HEX, fill_alpha=68000,
                   rim_hex="34D399", rim_alpha=75000, line_pt=1.4, name="!!card_2")
    add_rich(s11, 7.07, 1.66, 5.45, 2.90, [
        [("H1  (HIPOTESIS ALTERNATIF)", MINT, True, FONT_MONO)],
        [("E[dₜ] < 0", WHITE, True, FONT_MONO)],
        [("Model peramalan LSTM dengan optimasi Optuna (TPE) menghasilkan akurasi realized volatility Bitcoin yang lebih baik secara signifikan dibandingkan kedua baseline tersebut berdasarkan QLIKE pada evaluasi temporal 2026.", TEXT_BODY)],
    ], size=12.2, space_after=9)

    add_glass_card(s11, 0.55, 4.94, 12.23, 1.80, fill_hex=GLASS_FILL_HEX, fill_alpha=66000,
                   rim_hex="FBBF24", rim_alpha=65000, line_pt=1.2, name="!!hero_panel")
    add_rich(s11, 0.80, 5.08, 11.73, 1.54, [
        [("KRITERIA PENGUJIAN INFERENSIAL (POSITIVE OUTCOME)", GOLD, True, FONT_MONO)],
        [("1. Selisih loss harian dₜ = Loss_QLIKE(LSTM-Optuna)ₜ − Loss_QLIKE(Baseline)ₜ diuji menggunakan Diebold–Mariano satu sisi berkoreksi HAC Newey–West (lag = 5, α = 0,05).", TEXT_BODY)],
        [("2. Syarat Penolakan H0 (H1 Diterima): KEDUA uji DM primer (vs Persistence dan vs HAR-RV) harus signifikan (p < 0,05) DAN batas atas Moving-Block Bootstrap 95% CI (blok b = 20 hari, 10.000 repetisi, seed 42) bernilai < 0.", WHITE, True)],
    ], size=11.4, space_after=6)
    set_notes(s11, "Hipotesis kita dirumuskan sebagai H0 dan H1. Agar H1 dinyatakan berhasil, LSTM-Optuna wajib mengalahkan kedua pembanding primer (Persistence dan HAR-RV) dengan p < 0,05 pada uji Diebold-Mariano satu sisi sekaligus batas atas Bootstrap 95% CI di bawah nol.")

    # =========================================================================
    # SLIDE 12: GATE BAB III (METODE PENELITIAN)
    # =========================================================================
    add_chapter_gate(
        prs, bgs["gate"], 12, TOTAL, "BAB III", "METODE PENELITIAN",
        "Bagaimana eksperimen komputasional dijalankan secara terukur, bebas kebocoran, dan teruji otomatis?",
        [("01  DATA & 6 FITUR", "81 arsip bulanan Binance Vision (2.464 hari valid), 6 fitur kausal, & 3 partisi waktu."),
         ("02  OPTUNA & ANTI-LEAKAGE", "50 trial Optuna TPE, purge gap (lookback + 1), & StandardScaler per lipatan."),
         ("03  ALUR & 34 UNIT TEST", "Gambar 3.1 alur 8 tahap, penanganan error, 34 tes pytest fisik, & jadwal 16 minggu.")],
        MINT, "34D399",
        "Sekarang kita memasuki BAB III Metode Penelitian untuk memaparkan rincian teknis data, 6 fitur kausal, partisi waktu, ruang pencarian Optuna, pengendalian kebocoran, alur komputasi, unit testing, dan jadwal penelitian."
    )

    # =========================================================================
    # SLIDE 13: DATA, 6 FITUR & PARTISI WAKTU (READ-READY DETAIL)
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_chrome(s13, bgs["b"], 13, TOTAL, "BAB III  •  DATA, FITUR & PARTISI TEMPORAL",
               "81 Arsip Binance Vision, 6 Fitur Kausal & Jendela Waktu", CYAN, "38BDF8")

    add_glass_card(s13, 0.55, 1.48, 6.22, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="38BDF8", rim_alpha=60000, line_pt=1.2, name="!!card_1")
    add_rich(s13, 0.78, 1.64, 5.76, 4.95, [
        [("DATA & ENAM FITUR MASUKAN KAUSAL (TABEL 3.1)", CYAN, True, FONT_MONO)],
        [("• 81 file zip BTC/USDT 1 jam (2020–Sep 2026) diverifikasi SHA-256 → 2.464 hari valid (hari < 20 bar dibuang; 2024–2026 wajib lengkap 24 bar/hari).", TEXT_BODY)],
        [("1. log_rv     : ", GOLD, True, FONT_MONO), ("ln(RVₜ + 10⁻¹²) — persistensi volatilitas hari ini.", WHITE, False)],
        [("2. log_range  : ", GOLD, True, FONT_MONO), ("ln(max H / min L) — rentang harga ekstrem intra-hari.", WHITE, False)],
        [("3. log_volume : ", GOLD, True, FONT_MONO), ("ln(Σ Vₜ,ₕ + 10⁻¹²) — intensitas aktivitas perdagangan.", WHITE, False)],
        [("4. log_absret : ", GOLD, True, FONT_MONO), ("ln(|ln(Cₜ / Cₜ₋₁)| + 10⁻¹²) — guncangan return absolut.", WHITE, False)],
        [("5. rv_mean_5  : ", GOLD, True, FONT_MONO), ("rata-rata log RV 5 hari terakhir (horizon mingguan).", WHITE, False)],
        [("6. rv_mean_22 : ", GOLD, True, FONT_MONO), ("rata-rata log RV 22 hari terakhir (horizon bulanan).", WHITE, False)],
    ], size=11.0, space_after=7)

    windows = [
        ("PENGEMBANGAN (DEV):  1 JAN 2020 – 31 DES 2023", "1.460 Observasi Valid",
         "Dipakai khusus untuk 5-fold Purged CV dan pencarian 50 kombinasi hyperparameter Optuna.", MINT, "34D399", 1.48),
        ("TRAIN POOL FINAL:  1 JAN 2020 – 31 DES 2025", "2.191 Observasi (1.460 Dev + 731 Val 2024–2025)",
         "Melatih model akhir (90% fit & 10% early stopping kronologis, 5 seed) serta mengestimasi baseline.", CYAN, "38BDF8", 3.25),
        ("EVALUASI TEMPORAL:  1 JAN – 30 SEP 2026*", "273 Observasi Valid (Lengkap 24 Bar UTC)",
         "Diisolasi total dari pelatihan/HPO; ditafsirkan sebagai evaluasi temporal (bukan pure unseen holdout).", GOLD, "FBBF24", 5.02),
    ]
    for idx, (tit, cnt, desc, col, hx, yy) in enumerate(windows):
        add_glass_card(s13, 6.98, yy, 5.80, 1.70, fill_hex=GLASS_ALT_HEX, fill_alpha=68000,
                       rim_hex=hx, rim_alpha=60000, line_pt=1.2, name=f"!!split_{idx+1}")
        add_rich(s13, 7.20, yy + 0.14, 5.36, 1.45, [
            [(tit, col, True, FONT_MONO)],
            [(cnt, WHITE, True)],
            [(desc, TEXT_BODY, False)],
        ], size=11.3, space_after=4)
    set_notes(s13, "Seluruh 6 fitur dibangun murni dari informasi masa lalu sampai hari ke-t untuk meramalkan target hari esok (t+1). Pembagian waktu menjaga urutan kronologis: 2020-2023 untuk Optuna, 2020-2025 untuk pelatihan final 5 seed, dan 2026 untuk evaluasi temporal.")

    # =========================================================================
    # SLIDE 14: OPTUNA TPE & 3 LAPISAN ANTI-LEAKAGE
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_chrome(s14, bgs["a"], 14, TOTAL, "BAB III  •  OPTIMASI OPTUNA & VALIDITAS",
               "Ruang Pencarian Optuna (TPE) & 3 Lapisan Anti-Kebocoran Data", GOLD, "FBBF24")

    add_glass_card(s14, 0.55, 1.48, 6.15, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex="FBBF24", rim_alpha=65000, line_pt=1.2, name="!!card_1")
    add_rich(s14, 0.80, 1.66, 5.65, 4.90, [
        [("RUANG PENCARIAN HYPERPARAMETER (TABEL 3.3)", GOLD, True, FONT_MONO)],
        [("• TPE Sampler: 50 Trial (seed=42)  •  MedianPruner (startup=10, warmup=2)", CYAN, True)],
        [("• Objektif: Meminimalkan rata-rata QLIKE pada 5-Fold Purged CV (maks 100 epoch, early stopping patience=10).", TEXT_BODY)],
        [("  lookback       :  10 – 30 hari  (panjang memori masukan)", WHITE, False, FONT_MONO)],
        [("  units          :  16 – 128 sel  (kapasitas memori LSTM)", WHITE, False, FONT_MONO)],
        [("  layers         :  {1, 2} lapisan berurutan", WHITE, False, FONT_MONO)],
        [("  dropout        :  0,05 – 0,40  (step 0,05, cegah overfit)", WHITE, False, FONT_MONO)],
        [("  learning_rate  :  3×10⁻⁴ – 2×10⁻³  (skala logaritmik)", WHITE, False, FONT_MONO)],
        [("  batch_size     :  {16, 32, 64} sampel per pembaruan", WHITE, False, FONT_MONO)],
    ], size=11.1, space_after=6)

    shields = [
        ("LAPISAN 1  •  KAUSALITAS FITUR & JENDELA BERGESER", MINT, "34D399",
         "Seluruh fitur dibentuk strictly hingga hari ke-t tanpa data masa depan; target selalu log RVₜ₊₁ serta tidak pernah melintasi hari kalender yang hilang.", 1.48),
        ("LAPISAN 2  •  PURGE GAP ANTAR-LIPATAN (ANTI OVERLAP)", CYAN, "38BDF8",
         "TimeSeriesSplit memakai jeda pemisah gap = lookback + 1 pada implementasi kode (dicatat transparan terhadap protokol terkunci gap = lookback) untuk memutus tumpang-tindih sekuens.", 3.25),
        ("LAPISAN 3  •  FOLD-SPECIFIC SCALER & ISOLASI 2026", GOLD, "FBBF24",
         "StandardScaler hanya dihitung pada subset latih tiap lipatan & 90% fit pool (tidak pernah global). Periode 2026 tidak pernah dipakai dalam pelatihan atau Optuna.", 5.02),
    ]
    for idx, (hdr, col, hx, desc, yy) in enumerate(shields):
        add_glass_card(s14, 6.94, yy, 5.84, 1.70, fill_hex=GLASS_ALT_HEX, fill_alpha=68000,
                       rim_hex=hx, rim_alpha=60000, line_pt=1.2, name=f"!!split_{idx+1}")
        add_rich(s14, 7.16, yy + 0.14, 5.40, 1.45, [
            [(hdr, col, True, FONT_MONO)],
            [(desc, TEXT_BODY, False)],
        ], size=11.3, space_after=5)
    set_notes(s14, "Optuna TPE mengevaluasi 50 kombinasi dalam ruang pencarian 6 parameter dan memangkas trial buruk lebih dini dengan MedianPruner. Tiga lapisan anti-kebocoran menjamin tidak ada informasi masa depan yang bocor ke data latih maupun penskalaan.")

    # =========================================================================
    # SLIDE 15: ALUR KOMPUTASI (GAMBAR 3.1) & 34 UNIT TESTS
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    add_chrome(s15, bgs["b"], 15, TOTAL, "BAB III  •  ALUR KOMPUTASI & VERIFIKASI KODE",
               "Alur Tahapan Komputasional (Gambar 3.1) & 34 Unit Testing", MINT, "34D399")

    add_glass_card(s15, 0.55, 1.46, 5.02, 5.28, fill_hex=GLASS_FILL_HEX, fill_alpha=62000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=45000, line_pt=1.1, name="!!diagram_box")
    add_picture_fit(s15, G31_PATH, 0.68, 1.56, 4.76, 5.08, bg_pad=True)

    add_glass_card(s15, 5.82, 1.46, 6.96, 2.34, fill_hex=GLASS_ROSE_HEX, fill_alpha=64000,
                   rim_hex="FB7185", rim_alpha=65000, line_pt=1.1, name="!!card_1")
    add_rich(s15, 6.04, 1.58, 6.52, 2.10, [
        [("MEKANISME PENANGANAN ERROR: SELF-LOOP VS ROLLBACK", ROSE, True, FONT_MONO)],
        [("• Self-Loop Lokal (Tahap 4 & 5): ", WHITE, True),
         ("Bila lipatan kurang sampel atau trial Optuna error/NaN/dipangkas MedianPruner, sistem cukup mengulang di tahap itu tanpa mengunduh ulang data.", TEXT_BODY)],
        [("• Rollback Mundur (Tahap 2→1, 6→5, 7→6): ", WHITE, True),
         ("Bila hash SHA-256 zip rusak, 5 seed LSTM-Optuna gagal/divergen berulang, atau tanggal prediksi tak selaras (dicek otomatis sebelum analisis).", TEXT_BODY)],
    ], size=11.1, space_after=6)

    add_glass_card(s15, 5.82, 3.98, 6.96, 2.76, fill_hex=GLASS_EMERALD_HEX, fill_alpha=66000,
                   rim_hex="34D399", rim_alpha=70000, line_pt=1.2, name="!!card_2")
    add_rich(s15, 6.04, 4.10, 6.52, 2.52, [
        [("KEANDALAN PERANGKAT LUNAK: 34/34 TES LULUS PYTEST LOKAL", MINT, True, FONT_MONO)],
        [("1. tests/test_study2.py (15): ", GOLD, True, FONT_MONO), ("Audit SHA-256, 24 bar, anti-leakage, QLIKE, DM, Bootstrap.", TEXT_BODY)],
        [("2. tests/test_s2_calendar.py (7): ", GOLD, True, FONT_MONO), ("Penanganan celah kalender Persistence, HAR-RV, GARCH(1,1).", TEXT_BODY)],
        [("3. tests/test_s2_split_scaler.py (6): ", GOLD, True, FONT_MONO), ("Isolasi StandardScaler, purge gap, validasi 90/10.", TEXT_BODY)],
        [("4. tests/test_s2_analyze.py (6): ", GOLD, True, FONT_MONO), ("Validasi keselarasan baris tanggal prediksi sebelum DM.", TEXT_BODY)],
    ], size=10.8, space_after=5)
    set_notes(s15, "Gambar 3.1 menjelaskan langkah eksekusi kode dari tahap 1 sampai 8 beserta jalur pemulihan error. Seluruh logika krusial—mulai dari hash data, jeda purge, penskalaan, hingga keselarasan tanggal—diverifikasi lewat 34 skenario pytest pada 4 file tes fisik.")

    # =========================================================================
    # SLIDE 16: JADWAL 16 MINGGU (TABEL 3.6) & PENUTUP
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    add_chrome(s16, bgs["hero"], 16, TOTAL, "BAB III  •  JADWAL PENELITIAN & PENUTUP",
               "Rencana Jadwal 16 Minggu (Tabel 3.6) & Terima Kasih", MINT, "34D399")

    add_glass_card(s16, 0.55, 1.48, 7.68, 5.26, fill_hex=GLASS_FILL_HEX, fill_alpha=64000,
                   rim_hex=GLASS_RIM_HEX, rim_alpha=45000, line_pt=1.1, name="!!hero_panel")
    add_text(s16, 0.78, 1.62, 4.2, 0.32, "MATRIKS JADWAL 8 KEGIATAN (4 BULAN)", size=10.5, color=GOLD, bold=True, font=FONT_MONO)
    for m in range(1, 5):
        mx = 4.95 + (m - 1) * 0.78
        add_text(s16, mx, 1.62, 0.72, 0.32, f"BLN {m}", size=9.5, color=CYAN, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER)

    gantt_rows = [
        ("1. Studi literatur & perumusan research gap", [1]),
        ("2. Akuisisi data Binance Vision & verifikasi SHA-256", [1]),
        ("3. Rekayasa 6 fitur kausal & kalkulasi Realized Variance", [1, 2]),
        ("4. Partisi temporal & implementasi 4 model baseline", [2]),
        ("5. Eksperimen HPO Optuna TPE & 5-fold Purged CV", [2, 3]),
        ("6. Pelatihan final 5-seed ensemble & uji temporal 2026", [3]),
        ("7. Inferensi statistik Diebold–Mariano & Bootstrap", [3, 4]),
        ("8. Penyusunan laporan skripsi & ujian sempro/skripsi", [3, 4]),
    ]
    for idx, (label, months) in enumerate(gantt_rows):
        ry = 2.05 + idx * 0.56
        add_glass_card(s16, 0.75, ry, 7.28, 0.46, fill_hex=GLASS_ALT_HEX if idx % 2 == 0 else GLASS_FILL_HEX,
                       fill_alpha=58000 if idx % 2 == 0 else 42000, rim_alpha=20000, line_pt=0.6)
        add_text(s16, 0.88, ry, 4.05, 0.46, label, size=10.2, color=TEXT_BODY, valign=MSO_ANCHOR.MIDDLE)
        for m in months:
            mx = 4.98 + (m - 1) * 0.78
            col = MINT if m in (1, 2) else (GOLD if m == 3 else CYAN)
            add_solid_bar(s16, mx, ry + 0.10, 0.66, 0.26, col, radius=True)

    add_glass_card(s16, 8.44, 1.48, 4.34, 5.26, fill_hex=GLASS_EMERALD_HEX, fill_alpha=68000,
                   rim_hex="34D399", rim_alpha=75000, line_pt=1.4, name="!!card_1")
    p16 = s16.shapes.add_picture(LOGO_PATH, Inches(10.06), Inches(1.80), Inches(1.10), Inches(1.12))
    p16.name = "!!logo_closing"
    add_rich(s16, 8.68, 3.08, 3.86, 3.40, [
        [("TERIMA KASIH", WHITE, True, FONT_TITLE)],
        [("Demikian pemaparan Proposal Skripsi ini. Mohon arahan, koreksi, dan masukan dari Bapak/Ibu Dosen Penguji untuk kelancaran penelitian ini.", TEXT_BODY, False)],
        [("─────────────────────", MINT, False)],
        [("Zaini Leon Musthofa Kamal\nNIM: 231240001455", GOLD, True, FONT_MONO)],
        [("Pembimbing:\nTeguh Tamrin, S.Kom., M.Kom.", WHITE, False)],
    ], size=11.8, space_after=8)
    set_notes(s16, "Demikian jadwal penelitian selama 4 bulan (16 minggu) dan penutup presentasi proposal saya. Terima kasih atas perhatiannya, saya persilakan apabila Bapak/Ibu Penguji ingin memberikan pertanyaan atau masukan.")

    os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"Saved Glassmorphism base PPTX: {OUT_PPTX} ({os.path.getsize(OUT_PPTX):,} bytes)")


def inject_morph_xml(pptx_path):
    """Inject native PowerPoint Morph (<p159:morph option='byObject'/>) on Slides 2..16."""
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
                if idx_num >= 1:
                    root = etree.fromstring(data)
                    alt = etree.Element(f"{{{NS_MC}}}AlternateContent", nsmap={"mc": NS_MC})
                    choice = etree.SubElement(alt, f"{{{NS_MC}}}Choice",
                                              nsmap={"p159": NS_P159}, Requires="p159")
                    trans = etree.SubElement(choice, f"{{{NS_P}}}transition",
                                             nsmap={"p14": NS_P14}, spd="slow")
                    trans.set(f"{{{NS_P14}}}dur", "900")
                    morph = etree.SubElement(trans, f"{{{NS_P159}}}morph")
                    morph.set("option", "byObject")

                    fb = etree.SubElement(alt, f"{{{NS_MC}}}Fallback")
                    fb_tr = etree.SubElement(fb, f"{{{NS_P}}}transition", spd="med")
                    etree.SubElement(fb_tr, f"{{{NS_P}}}fade")
                    root.append(alt)
                    data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
            zout.writestr(item, data)
    os.replace(tmp_path, pptx_path)
    print("Injected Morph transitions on Slides 2..16.")


if __name__ == "__main__":
    build_deck()
    inject_morph_xml(OUT_PPTX)
