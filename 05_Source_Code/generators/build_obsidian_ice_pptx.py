"""
Generator Presentasi Seminar Proposal Skripsi (SEMPRO)
Edisi: OBSIDIAN ICE GLASS × VIDEO MORPH CHOREOGRAPHY (Synced 100% with bab 1-3.docx)

Menggabungkan:
1. Palet & Material Pilihan User: Obsidian Black (#05070B), Smoked Glass (#0C1320),
   Titanium Silver (#CBD5E1 / #F8FAFC), dan 1 Aksen Tunggal Ice Blue (#7DD3FC).
2. Mekanik Morph dari 4 Video Referensi:
   - Pre-Cover Starburst/Sunflower Crystal -> Cover Pill-Capsule Morph (Video 1 & 4).
   - Navigation Hub Karosel 3 Kartu + Bayangan Refleksi Cermin + 3-Sector Hub (Video 1 & 3).
   - Sweeping Crescent Glass Arcs yang menyapu dan bertukar sisi tiap transisi (Video 2 & 3).
   - Sidebar 4-Sector Segmented Donut Wheel (BLOCK_ARC) berputar + menyala aktif tiap subtopik,
     disertai Stage Card Morph meluncur vertikal dari off-canvas ke on-canvas (Video 1 & 4).
   - Interaktivitas penuh: Hyperlink Hub (BAB I/II/III), Section Dock links, & footer PREV/HUB/NEXT.
3. Substansi 100% identik dengan naskah final ACC (`03_Naskah_Skripsi/study2/file final/bab 1-3.docx`):
   - Judul resmi, NIM, Pembimbing (NIY. 4 761220 17 235), 2.464 hari (81 arsip, Amandemen A1),
     6 fitur kausal (Tabel 3.1), partisi 3-blok (Tabel 3.2), search space Optuna (Tabel 3.3),
     4 baseline (Tabel 3.4), QLIKE/DM/Bootstrap (Tabel 3.5), H0 vs H1, 34 unit test, & Tabel 3.6.
"""

import os
import shutil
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
OUT_MAIN = os.path.join(ROOT, "03_Naskah_Skripsi", "study2", "PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx")
OUT_SEMPRO_DIR = os.path.join(ROOT, "SEMPRO_PPT_ZAINI", "PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx")
BG_DIR = os.path.join(FIG_DIR, "_obsidian_video_bgs")

LOGO_PATH = os.path.join(FIG_DIR, "logo_unisnu.png")
G21_PATH = os.path.join(FIG_DIR, "gambar_2_1_arsitektur_lstm.jpg")
G22_PATH = os.path.join(FIG_DIR, "gambar_2_2_kerangka_pemikiran.jpg")
G31_PATH = os.path.join(FIG_DIR, "gambar_3_1_alur_tahapan.jpg")
F41_PATH = os.path.join(RES_FIG_DIR, "fig_4_1_log_rv_timeseries.png")

# --- OBSIDIAN ICE GLASS PALETTE ---
WHITE = RGBColor(248, 250, 252)         # #F8FAFC Frost White
SILVER = RGBColor(203, 213, 225)        # #CBD5E1 Titanium Silver
GRAPHITE_TEXT = RGBColor(148, 163, 184) # #94A3B8 Slate Secondary
MUTED = RGBColor(100, 116, 139)         # #64748B Muted Meta

ICE = RGBColor(125, 211, 252)           # #7DD3FC Single Restrained Ice Blue
GLACIER = RGBColor(186, 230, 253)       # #BAE6FD Bright Glacier Accent

GLASS_FILL_HEX = "0C1320"               # Deep Obsidian Smoked Glass
GLASS_ALT_HEX = "111D30"                # Elevated Glass Card
GLASS_ICE_HEX = "0A1D2E"                # Ice-Tinted Active Glass
GLASS_SHARD_HEX = "162840"              # Translucent Crystal Ornament
GLASS_LIGHT_FRAME_HEX = "E2E8F0"        # Clean Titanium Frame for light diagrams
RIM_SILVER_HEX = "4B5E78"               # Titanium Hairline Rim
RIM_ICE_HEX = "7DD3FC"                  # Specular Ice Blue Rim

FONT_TITLE = "Segoe UI Semibold"
FONT_BODY = "Segoe UI"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL_SLIDES = 17

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"


def generate_backdrops():
    """Generate clean 1920x1080 Obsidian Ice Glass liquid-mirror canvases."""
    os.makedirs(BG_DIR, exist_ok=True)
    W, H = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H

    def make_canvas(blooms, shards, perspective_floor=True, name="bg.jpg"):
        wave = np.sin(nx * 2.5 + ny * 1.4) ** 2
        r = 4 + 7 * (1 - nx) * (1 - ny) + 4 * wave
        g = 6 + 13 * (1 - 0.55 * nx) * (1 - 0.65 * ny) + 7 * wave
        b = 11 + 25 * (1 - 0.45 * nx) * (1 - 0.40 * ny) + 13 * wave
        arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
        base = Image.fromarray(arr, mode="RGB").convert("RGBA")

        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for cx, cy, rad, col in blooms:
            gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
        glow = glow.filter(ImageFilter.GaussianBlur(radius=170))
        base = Image.alpha_composite(base, glow)

        facets = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fd = ImageDraw.Draw(facets)
        for poly, fcol, ecol in shards:
            fd.polygon(poly, fill=fcol)
            fd.line(poly + [poly[0]], fill=ecol, width=2)
        facets = facets.filter(ImageFilter.GaussianBlur(radius=1))
        base = Image.alpha_composite(base, facets)

        crisp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(crisp)
        if perspective_floor:
            horizon_y = H - 140
            cd.line([(0, horizon_y), (W, horizon_y)], fill=(125, 211, 252, 32), width=1)
            vp_x, vp_y = W // 2, horizon_y - 250
            for k in range(-9, 10):
                bx = W // 2 + k * 210
                t = (horizon_y - vp_y) / (H - vp_y)
                hx = int(vp_x + t * (bx - vp_x))
                cd.line([(hx, horizon_y), (bx, H)], fill=(148, 163, 184, 20), width=1)
        for gx in range(1590, 1890, 28):
            for gy in range(44, 210, 28):
                cd.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(186, 230, 253, 26))
        base = Image.alpha_composite(base, crisp)

        out_path = os.path.join(BG_DIR, name)
        base.convert("RGB").save(out_path, quality=95)
        return out_path

    return {
        "hero": make_canvas(
            [(960, 440, 440, (56, 189, 248, 48)), (320, 240, 340, (59, 130, 246, 30)), (1600, 820, 360, (148, 163, 184, 24))],
            [([(0, 0), (500, 0), (190, 430), (0, 260)], (14, 26, 46, 56), (125, 211, 252, 36)),
             ([(1920, 0), (1460, 0), (1760, 490), (1920, 360)], (16, 29, 50, 50), (203, 213, 225, 32))],
            perspective_floor=True, name="bg_hero.jpg"
        ),
        "portal": make_canvas(
            [(960, 480, 460, (125, 211, 252, 44)), (320, 760, 320, (59, 130, 246, 26)), (1600, 240, 320, (203, 213, 225, 22))],
            [([(0, 100), (400, 0), (540, 300), (110, 490)], (15, 28, 48, 48), (125, 211, 252, 32)),
             ([(1920, 160), (1520, 0), (1390, 320), (1810, 510)], (15, 28, 48, 46), (186, 230, 253, 30))],
            perspective_floor=True, name="bg_portal.jpg"
        ),
        "content": make_canvas(
            [(1580, 220, 390, (125, 211, 252, 28)), (280, 840, 360, (59, 130, 246, 22))],
            [([(0, 0), (320, 0), (100, 260), (0, 160)], (13, 24, 42, 40), (125, 211, 252, 24)),
             ([(1920, 760), (1620, 1080), (1920, 1080)], (13, 24, 42, 40), (203, 213, 225, 24))],
            perspective_floor=False, name="bg_content.jpg"
        ),
    }


def apply_glass_style(shape, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                      rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9):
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


def set_bg_image(slide, img_path):
    pic = slide.shapes.add_picture(img_path, Inches(0), Inches(0), SLIDE_W, SLIDE_H)
    pic.name = "!!bg_canvas"
    return pic


def add_glass_card(slide, x, y, w, h, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9,
                   radius=True, rad_val=0.045, rot=0.0, name=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = rad_val
    apply_glass_style(shp, fill_hex=fill_hex, fill_alpha=fill_alpha,
                      rim_hex=rim_hex, rim_alpha=rim_alpha, line_pt=line_pt)
    if rot:
        shp.rotation = rot
    if name:
        shp.name = name
    return shp


def add_solid_bar(slide, x, y, w, h, fill_rgb, radius=False, rad_val=0.35, rot=0.0, name=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = rad_val
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
    shp.line.fill.background()
    if rot:
        shp.rotation = rot
    if name:
        shp.name = name
    return shp


def add_geo_shape(slide, shape_type, x, y, w, h, fill_alpha=0, fill_hex=GLASS_FILL_HEX,
                  rim_hex=RIM_ICE_HEX, rim_alpha=45000, line_pt=1.0,
                  adj=None, rot=0.0, name=None):
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if adj is not None:
        if isinstance(adj, (tuple, list)):
            for idx, val in enumerate(adj):
                if idx < len(shp.adjustments):
                    shp.adjustments[idx] = val
        elif len(shp.adjustments) > 0:
            shp.adjustments[0] = adj
    apply_glass_style(shp, fill_hex=fill_hex, fill_alpha=fill_alpha,
                      rim_hex=rim_hex, rim_alpha=rim_alpha, line_pt=line_pt)
    if rot:
        shp.rotation = rot
    if name:
        shp.name = name
    return shp


def add_picture_fit(slide, img_path, bx, by, bw, bh, name=None):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = bw / bh
    if ratio >= box_ratio:
        tw = bw
        th = bw / ratio
        tx = bx
        ty = by + (bh - th) / 2.0
    else:
        th = bh
        tw = bh * ratio
        tx = bx + (bw - tw) / 2.0
        ty = by
    pic = slide.shapes.add_picture(img_path, Inches(tx), Inches(ty), Inches(tw), Inches(th))
    if name:
        pic.name = name
    return pic


def add_text(slide, x, y, w, h, text, size=12, color=SILVER, bold=False, italic=False,
             font=FONT_BODY, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.20, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.03)
    tf.margin_right = Inches(0.03)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    if name:
        tb.name = name
    return tb


def add_bullets(slide, x, y, w, h, items, size=10.8, color=SILVER, accent_color=ICE,
                space_after=5.5, line_spacing=1.18, bullet_char="›", name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.03)
    tf.margin_right = Inches(0.03)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            lead, body = item
            rb = p.add_run()
            rb.text = f"{bullet_char}  "
            rb.font.name = FONT_TITLE
            rb.font.size = Pt(size)
            rb.font.color.rgb = accent_color

            rl = p.add_run()
            rl.text = lead + " "
            rl.font.name = FONT_TITLE
            rl.font.size = Pt(size)
            rl.font.bold = True
            rl.font.color.rgb = WHITE

            rt = p.add_run()
            rt.text = body
            rt.font.name = FONT_BODY
            rt.font.size = Pt(size)
            rt.font.color.rgb = color
        else:
            rb = p.add_run()
            rb.text = f"{bullet_char}  "
            rb.font.name = FONT_TITLE
            rb.font.size = Pt(size)
            rb.font.color.rgb = accent_color

            rt = p.add_run()
            rt.text = item
            rt.font.name = FONT_BODY
            rt.font.size = Pt(size)
            rt.font.color.rgb = color
    if name:
        tb.name = name
    return tb


def add_sweeping_arcs(slide, ax1, ay1, d1, r1, ax2, ay2, d2, r2):
    """
    Signature Video 2 & 3 Morph Ornaments: Huge frosted sweeping crescent rings
    (`!!arc_sweep_1`, `!!arc_sweep_2`) that glide smoothly across corners between slides!
    """
    add_geo_shape(
        slide, MSO_SHAPE.BLOCK_ARC, ax1, ay1, d1, d1,
        fill_alpha=24000, fill_hex=GLASS_SHARD_HEX,
        rim_hex=RIM_ICE_HEX, rim_alpha=42000, line_pt=1.0,
        adj=(0.0, 130.0 * 0.6, 0.14), rot=r1, name="!!arc_sweep_1"
    )
    add_geo_shape(
        slide, MSO_SHAPE.BLOCK_ARC, ax2, ay2, d2, d2,
        fill_alpha=20000, fill_hex=GLASS_ALT_HEX,
        rim_hex="CBD5E1", rim_alpha=36000, line_pt=0.9,
        adj=(0.0, 120.0 * 0.6, 0.11), rot=r2, name="!!arc_sweep_2"
    )


def add_segmented_wheel(slide, cx, cy, outer_d, num_sectors, active_idx, wheel_rot=0.0,
                        with_sunflower=False, with_logo=True):
    """
    Signature Video 1 & 4 Morph Hub Wheel:
    4 `BLOCK_ARC` wedges (`!!wedge_0..3`) cleanly calibrated with *0.6 deg factor!
    Inactive wedges glow subtle smoked obsidian; the active wedge illuminates bright Ice Blue!
    Keeping all 4 names present (tucking wedge_3 silently behind center when 3-sector) keeps Morph 1-to-1!
    """
    if with_sunflower:
        d_sf1 = outer_d * 1.24
        add_geo_shape(
            slide, MSO_SHAPE.STAR_16_POINT,
            cx - d_sf1 / 2, cy - d_sf1 / 2, d_sf1, d_sf1,
            fill_alpha=12000, fill_hex=GLASS_ICE_HEX,
            rim_hex=RIM_ICE_HEX, rim_alpha=34000, line_pt=0.8,
            adj=0.34, rot=wheel_rot * 0.6, name="!!sunflower_outer"
        )
        d_sf2 = outer_d * 1.06
        add_geo_shape(
            slide, MSO_SHAPE.STAR_12_POINT,
            cx - d_sf2 / 2, cy - d_sf2 / 2, d_sf2, d_sf2,
            fill_alpha=14000, fill_hex=GLASS_SHARD_HEX,
            rim_hex="BAE6FD", rim_alpha=38000, line_pt=0.75,
            adj=0.30, rot=wheel_rot * 0.6 + 15.0, name="!!sunflower_inner"
        )

    step = 360.0 / num_sectors
    span_deg = step - 7.0  # Crisp 7-deg visual separator gap between sectors
    adj_span = span_deg * 0.6

    for i in range(4):
        if i < num_sectors:
            is_active = (i == active_idx)
            w_d = outer_d
            w_rot = wheel_rot + i * step + 3.5
            f_hex = "7DD3FC" if is_active else "111D30"
            f_alp = 86000 if is_active else 72000
            r_hex = "BAE6FD" if is_active else "4B5E78"
            r_alp = 88000 if is_active else 40000
        else:
            # Unused 4th sector when showing 3-sector wheel -> cleanly collapsed tiny disc behind logo
            w_d = outer_d * 0.25
            w_rot = wheel_rot
            f_hex = "0C1320"
            f_alp = 0
            r_hex = "0C1320"
            r_alp = 0

        add_geo_shape(
            slide, MSO_SHAPE.BLOCK_ARC,
            cx - w_d / 2, cy - w_d / 2, w_d, w_d,
            fill_alpha=f_alp, fill_hex=f_hex,
            rim_hex=r_hex, rim_alpha=r_alp, line_pt=0.85 if r_alp > 0 else 0,
            adj=(0.0, adj_span, 0.22), rot=w_rot, name=f"!!wedge_{i}"
        )

    # Light sweep thin arc hugging outside of wheel
    d_sw = outer_d * 1.10
    add_geo_shape(
        slide, MSO_SHAPE.ARC,
        cx - d_sw / 2, cy - d_sw / 2, d_sw, d_sw,
        fill_alpha=0, rim_hex="BAE6FD", rim_alpha=68000, line_pt=1.6,
        adj=(-60.0 * 0.6, 45.0 * 0.6), rot=wheel_rot * 0.9, name="!!light_sweep"
    )

    # Inner frosted disc & UNISNU emblem
    disc_d = outer_d * 0.56
    add_glass_card(
        slide, cx - disc_d / 2, cy - disc_d / 2, disc_d, disc_d,
        fill_hex=GLASS_FILL_HEX, fill_alpha=88000,
        rim_hex=RIM_ICE_HEX, rim_alpha=52000, line_pt=1.0,
        radius=True, rad_val=0.5, name="!!logo_disc"
    )
    if with_logo:
        logo_d = disc_d * 0.78
        add_picture_fit(slide, LOGO_PATH, cx - logo_d / 2, cy - logo_d / 2, logo_d, logo_d, name="!!unisnu_logo")


def add_transparent_hotspot(slide, x, y, w, h, target_slide, name):
    hit = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    hit.adjustments[0] = 0.05
    apply_glass_style(hit, fill_hex="7DD3FC", fill_alpha=100, rim_hex="7DD3FC", rim_alpha=0, line_pt=0)
    hit.name = name
    hit.click_action.target_slide = target_slide
    return hit


def add_nav_pill(slide, x, y, w, h, label, target_slide, name, active=False):
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    pill.adjustments[0] = 0.35
    apply_glass_style(
        pill,
        fill_hex="0E2439" if active else "0C1320",
        fill_alpha=82000 if active else 72000,
        rim_hex="7DD3FC" if active else "4B5E78",
        rim_alpha=56000 if active else 38000,
        line_pt=0.85 if active else 0.7
    )
    tf = pill.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = FONT_MONO
    r.font.size = Pt(8.0)
    r.font.bold = True
    r.font.color.rgb = ICE if active else SILVER
    pill.name = name
    if target_slide is not None:
        pill.click_action.target_slide = target_slide
    return pill


def add_standard_header_footer(slide, kicker, title, subtitle, slide_num, bg_path, prs_slides):
    set_bg_image(slide, bg_path)
    add_solid_bar(slide, 0.70, 0.38, 11.93, 0.015, RGBColor(40, 56, 78), name="!!top_hairline")
    add_text(slide, 0.70, 0.44, 6.2, 0.24, kicker.upper(),
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(slide, 8.20, 0.44, 4.43, 0.24, "SEMINAR PROPOSAL SKRIPSI",
             size=9.0, color=MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!header_meta")
    add_text(slide, 0.70, 0.68, 11.93, 0.44, title,
             size=22, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_text(slide, 0.70, 1.12, 11.93, 0.30, subtitle,
             size=11.2, color=GRAPHITE_TEXT, font=FONT_BODY, name="slide_sub")

    # Progress track + fill + compact interactive footer nav pills
    add_glass_card(slide, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    prog_w = max(0.65, 11.93 * (slide_num / TOTAL_SLIDES))
    add_solid_bar(slide, 0.70, 6.94, prog_w, 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(slide, 0.70, 7.03, 6.2, 0.26,
             "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(slide, 10.60, 7.03, 2.03, 0.26,
             f"{slide_num:02d} / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")

    if slide_num >= 2:
        idx = slide_num - 1
        add_nav_pill(slide, 7.30, 7.01, 0.88, 0.27, "‹ PREV", prs_slides[idx - 1], f"nav_prev_s{slide_num}")
        add_nav_pill(slide, 8.26, 7.01, 0.86, 0.27, "⌂ HUB", prs_slides[2], f"nav_hub_s{slide_num}", active=(slide_num == 3))
        if slide_num < TOTAL_SLIDES:
            add_nav_pill(slide, 9.20, 7.01, 0.88, 0.27, "NEXT ›", prs_slides[idx + 1], f"nav_next_s{slide_num}")


def add_sidebar_wheel_stage(slide, chap_label, chap_steps, active_step_idx, active_sector, wheel_rot, slide_num):
    """
    Video 1 & Video 4 signature Left Wheel Navigation Sidebar (`x=0.70..3.35`)
    + Right Off-Canvas Morph Stage setup!
    """
    # Left frosted panel
    add_glass_card(slide, 0.70, 1.54, 2.68, 5.20, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.05, name="!!wheel_panel")
    add_text(slide, 0.88, 1.72, 2.32, 0.28, chap_label,
             size=10, color=ICE, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="!!side_chap_lbl")

    # 4-Sector Rotating Donut Wheel centered in left sidebar
    add_segmented_wheel(slide, cx=2.04, cy=3.12, outer_d=1.96, num_sectors=4,
                        active_idx=active_sector, wheel_rot=wheel_rot, with_sunflower=False, with_logo=True)

    # Big Topic Index indicator (`01` / `02` ... like Video 1)
    add_text(slide, 0.88, 4.24, 2.32, 0.36, f"TOPIK  {active_step_idx + 1:02d}",
             size=13, color=WHITE, bold=True, font=FONT_TITLE, align=PP_ALIGN.CENTER, name="side_topic_num")
    add_solid_bar(slide, 1.44, 4.62, 1.20, 0.025, ICE, radius=True, rad_val=0.5, name="!!side_div")

    # Vertical chapter step checklist inside sidebar
    step_items = []
    for i, st_txt in enumerate(chap_steps):
        if i == active_step_idx:
            step_items.append((f"0{i+1}.", st_txt))
        else:
            step_items.append(f"0{i+1}. {st_txt}")
    add_bullets(slide, 0.86, 4.78, 2.36, 1.85, step_items, size=9.6,
                space_after=5, line_spacing=1.16, bullet_char="›", name="side_steps")


def add_sidebar_hexagon_queue(slide, chap_label, chap_steps, active_idx, prs_slides=None,
                              bab_slide_indices=(7, 8, 9, 10, 11)):
    """
    Video 6 (`@bellionn.creative` Hexagon Morph Queue) + Video 5 Top Pill Progress Strip:
    - Top horizontal step pills `01..05` (clickable direct jump across BAB II Slides 8..12)
    - Center focal Hexagon (`!!hex_{active_idx}`) rotating 60*active_idx deg with unrotated upright
      text (`!!hex_lbl_{i}`) + concentric glowing crystal halo (`!!hex_halo`)
    - Bottom miniature 4-slot queue where inactive hexagons wait and smoothly swap/grow/rotate via Morph!
    """
    short_labels = ["GAP\n13 STUDI", "RV &\nQLIKE", "LSTM &\n4 BASE", "ALUR &\nLOOP 2.2", "UJI\nH0 / H1"]
    add_glass_card(slide, 0.70, 1.54, 2.68, 5.20, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.05, name="!!wheel_panel")
    add_text(slide, 0.88, 1.66, 2.32, 0.24, chap_label,
             size=10, color=ICE, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="!!side_chap_lbl")

    # Video 5: Top horizontal step progress pills (01..05)
    for idx_p in range(5):
        px = 0.86 + idx_p * 0.48
        target_s = prs_slides[bab_slide_indices[idx_p]] if prs_slides is not None else None
        add_nav_pill(slide, px, 1.94, 0.44, 0.22, f"0{idx_p + 1}", target_s,
                     f"bab2_top_pill_{idx_p}", active=(idx_p == active_idx))

    # Concentric crystal halo behind active focal hexagon
    add_geo_shape(
        slide, MSO_SHAPE.HEXAGON, 2.04 - 1.76 / 2, 3.08 - 1.54 / 2, 1.76, 1.54,
        fill_alpha=24000, fill_hex=GLASS_ICE_HEX, rim_hex=RIM_ICE_HEX, rim_alpha=42000,
        line_pt=0.9, rot=active_idx * 60.0, name="!!hex_halo"
    )

    # Active focal hexagon + 4 miniature bottom-queue hexagons (all sharing `!!hex_0..4` for Morph swap)
    mini_slot = 0
    for i in range(5):
        target_s = prs_slides[bab_slide_indices[i]] if prs_slides is not None else None
        if i == active_idx:
            fw, fh = 1.48, 1.30
            fx, fy = 2.04 - fw / 2, 3.08 - fh / 2
            add_geo_shape(
                slide, MSO_SHAPE.HEXAGON, fx, fy, fw, fh,
                fill_alpha=88000, fill_hex=GLASS_ICE_HEX,
                rim_hex=RIM_ICE_HEX, rim_alpha=80000, line_pt=1.55,
                rot=active_idx * 60.0, name=f"!!hex_{i}"
            )
            add_text(
                slide, fx + 0.08, fy + 0.14, fw - 0.16, fh - 0.28,
                f"0{i + 1}\n{short_labels[i]}",
                size=10.5, color=WHITE, bold=True, font=FONT_MONO,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.12,
                name=f"!!hex_lbl_{i}"
            )
        else:
            mw, mh = 0.46, 0.40
            mcx = 1.15 + mini_slot * 0.59
            mcy = 4.24
            mx, my = mcx - mw / 2, mcy - mh / 2
            mini_slot += 1
            add_geo_shape(
                slide, MSO_SHAPE.HEXAGON, mx, my, mw, mh,
                fill_alpha=76000, fill_hex=GLASS_FILL_HEX,
                rim_hex=RIM_SILVER_HEX, rim_alpha=44000, line_pt=0.85,
                rot=0.0, name=f"!!hex_{i}"
            )
            add_text(
                slide, mx + 0.02, my + 0.02, mw - 0.04, mh - 0.04,
                f"0{i + 1}",
                size=8.5, color=SILVER, bold=True, font=FONT_MONO,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                name=f"!!hex_lbl_{i}"
            )
            if target_s is not None:
                add_transparent_hotspot(slide, mx, my, mw, mh, target_s, f"hex_hit_{i}")

    add_solid_bar(slide, 1.44, 4.62, 1.20, 0.025, ICE, radius=True, rad_val=0.5, name="!!side_div")
    step_items = []
    for i, st_txt in enumerate(chap_steps):
        if i == active_idx:
            step_items.append((f"0{i+1}.", st_txt))
        else:
            step_items.append(f"0{i+1}. {st_txt}")
    add_bullets(slide, 0.86, 4.76, 2.36, 1.88, step_items, size=9.5,
                space_after=4.8, line_spacing=1.15, bullet_char="›", name="side_steps")


def add_stage_cards_with_offcanvas_queue(slide, active_idx, queue_names=("!!stage_card_a", "!!stage_card_b", "!!stage_card_c")):
    """
    Video 1 Card-Glide Morph!
    - Cards with index < active_idx sit neatly OFF TOP EDGE (`y = -6.2`) so previous slide glides UP off screen.
    - Active card sits cleanly on stage (`x=3.58, y=1.54, w=9.05, h=4.34`)!
    - Cards with index > active_idx wait cleanly OFF BOTTOM EDGE (`y = 8.2`) ready to glide UP!
    """
    for i, qname in enumerate(queue_names):
        if i < active_idx:
            add_glass_card(slide, 3.58, -6.20, 9.05, 4.34, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                           rim_hex=RIM_ICE_HEX, rim_alpha=42000, line_pt=0.95, rad_val=0.04, name=qname)
        elif i == active_idx:
            add_glass_card(slide, 3.58, 1.54, 9.05, 4.34, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                           rim_hex=RIM_ICE_HEX, rim_alpha=44000, line_pt=1.0, rad_val=0.04, name=qname)
        else:
            add_glass_card(slide, 3.58, 8.20, 9.05, 4.34, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                           rim_hex=RIM_ICE_HEX, rim_alpha=42000, line_pt=0.95, rad_val=0.04, name=qname)


def add_stage_takeaway(slide, text):
    """KEY TAKEAWAY glass strip aligned cleanly below the Right Stage (`x=3.58..12.63, y=6.00..6.74`)."""
    add_glass_card(slide, 3.58, 6.00, 9.05, 0.74, fill_hex=GLASS_ICE_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.14, name="!!takeaway_box")
    add_solid_bar(slide, 3.58, 6.12, 0.055, 0.50, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(slide, 3.78, 6.06, 8.70, 0.22, "KEY TAKEAWAY",
             size=8.8, color=ICE, bold=True, font=FONT_MONO, name="takeaway_hdr")
    add_text(slide, 3.78, 6.27, 8.70, 0.44, text,
             size=10.5, color=WHITE, font=FONT_BODY, line_spacing=1.14, name="takeaway_body")


def add_chapter_dock_pills(slide, active_chap, prs_slides):
    """Clickable dock pills for non-active chapters on Section Gates (04, 07, 13)."""
    gate_targets = {1: prs_slides[3], 2: prs_slides[6], 3: prs_slides[12]}
    dock_x = [9.55, 11.12]
    d_idx = 0
    for cnum in (1, 2, 3):
        if cnum == active_chap:
            continue
        dx = dock_x[d_idx]
        d_idx += 1
        add_glass_card(slide, dx, 0.52, 1.48, 0.44, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                       rim_hex=RIM_SILVER_HEX, rim_alpha=40000, line_pt=0.85, rad_val=0.22,
                       name=f"!!bab{cnum}_card")
        add_text(slide, dx + 0.06, 0.57, 1.36, 0.34, f"CHAPTER 0{cnum}",
                 size=8.8, color=GRAPHITE_TEXT, bold=True, font=FONT_MONO,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name=f"!!dock_lbl_{cnum}")
        add_transparent_hotspot(slide, dx, 0.52, 1.48, 0.44, gate_targets[cnum], f"dock_hit_bab{cnum}")


def set_notes(slide, txt):
    slide.notes_slide.notes_text_frame.text = txt


def inject_morph_xml(pptx_path):
    tmp = pptx_path + ".tmp"
    with zipfile.ZipFile(pptx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("ppt/slides/slide") and item.filename.endswith(".xml"):
                snum = int(item.filename.replace("ppt/slides/slide", "").replace(".xml", ""))
                if snum >= 2:
                    root = etree.fromstring(data)
                    for old in list(root.findall(f"{{{NS_P}}}transition")) + list(root.findall(f"{{{NS_MC}}}AlternateContent")):
                        root.remove(old)
                    ac = etree.Element(f"{{{NS_MC}}}AlternateContent", nsmap={"mc": NS_MC})
                    choice = etree.SubElement(ac, f"{{{NS_MC}}}Choice", Requires="p159", nsmap={"p159": NS_P159})
                    tr_c = etree.SubElement(choice, f"{{{NS_P}}}transition",
                                            attrib={f"{{{NS_P14}}}dur": "850", "spd": "med"},
                                            nsmap={"p14": NS_P14})
                    etree.SubElement(tr_c, f"{{{NS_P159}}}morph", option="byObject")
                    fb = etree.SubElement(ac, f"{{{NS_MC}}}Fallback")
                    tr_f = etree.SubElement(fb, f"{{{NS_P}}}transition", attrib={"spd": "med"})
                    etree.SubElement(tr_f, f"{{{NS_P}}}fade")
                    timing = root.find(f"{{{NS_P}}}timing")
                    if timing is not None:
                        root.insert(list(root).index(timing), ac)
                    else:
                        root.append(ac)
                    data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
            zout.writestr(item, data)
    os.replace(tmp, pptx_path)


def build_deck():
    bgs = generate_backdrops()
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # Pre-create all 17 slides so hyperlinks work across forward & backward targets cleanly!
    slides = [prs.slides.add_slide(blank) for _ in range(TOTAL_SLIDES)]

    # =========================================================================
    # SLIDE 1: CINEMATIC PRE-COVER — UNISNU × SUNFLOWER × 4-SECTOR PORTAL
    # =========================================================================
    s1 = slides[0]
    set_bg_image(s1, bgs["hero"])
    add_sweeping_arcs(s1, -2.5, -2.0, 7.0, 20.0, 8.8, 2.5, 7.0, 200.0)

    # Center Pill Capsule collapsed softly around UNISNU disc (expands wide on Slide 2!)
    add_glass_card(s1, 5.266, 1.85, 2.80, 2.80, fill_hex=GLASS_FILL_HEX, fill_alpha=68000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=44000, line_pt=1.0, radius=True, rad_val=0.5, name="!!cover_capsule")

    add_segmented_wheel(s1, cx=6.666, cy=3.25, outer_d=3.70, num_sectors=4,
                        active_idx=0, wheel_rot=0.0, with_sunflower=True, with_logo=True)

    add_glass_card(s1, 2.90, 5.54, 7.533, 0.92, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=44000, line_pt=0.9, rad_val=0.22, name="!!takeaway_box")
    add_text(s1, 3.00, 5.63, 7.333, 0.34,
             "UNIVERSITAS ISLAM NAHDLATUL ULAMA (UNISNU) JEPARA",
             size=13, color=ICE, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="!!kicker_tag")
    add_text(s1, 3.00, 5.99, 7.333, 0.34,
             "TEKNIK INFORMATIKA  •  FAKULTAS SAINS & TEKNOLOGI  •  SEMINAR PROPOSAL SKRIPSI",
             size=10.5, color=WHITE, font=FONT_BODY, align=PP_ALIGN.CENTER, name="slide_sub")

    add_glass_card(s1, 3.966, 6.94, 5.40, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s1, 3.966, 6.94, 1.60, 0.032, ICE, radius=True, rad_val=0.5, name="!!progress_fill")
    set_notes(s1, "Opening Pre-Cover: Logo UNISNU berada tepat di tengah portal Sunflower Crystal dan 4-Sector Wheel yang akan meluncur menjadi Pill Capsule pada Slide 2.")

    # =========================================================================
    # SLIDE 2: COVER IDENTITAS — VIDEO 1 PILL-CAPSULE MORPH + OFFICIAL bab 1-3.docx METADATA
    # =========================================================================
    s2 = slides[1]
    set_bg_image(s2, bgs["hero"])
    add_sweeping_arcs(s2, -2.8, 3.2, 6.8, -35.0, 9.2, -2.8, 7.2, 135.0)

    # Signature Video 1 Capsule expanding smoothly from Slide 1 center circle into wide rounded capsule!
    add_glass_card(s2, 0.70, 1.10, 11.93, 5.25, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=46000, line_pt=1.05, radius=True, rad_val=0.48, name="!!cover_capsule")

    # Left focal Wheel + Sunflower + UNISNU Emblem docked neatly inside rounded capsule head!
    add_segmented_wheel(s2, cx=2.82, cy=3.72, outer_d=3.35, num_sectors=4,
                        active_idx=1, wheel_rot=90.0, with_sunflower=True, with_logo=True)

    add_solid_bar(s2, 4.86, 1.68, 0.06, 2.35, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s2, 5.18, 1.48, 6.40, 0.28, "SEMINAR PROPOSAL SKRIPSI  •  BAB I – III",
             size=10.5, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")

    add_text(s2, 5.18, 1.84, 6.95, 1.55,
             "Optimasi Hyperparameter LSTM Menggunakan Algoritma Optuna pada Peramalan Realized Volatility Bitcoin",
             size=23, color=WHITE, bold=True, font=FONT_TITLE, line_spacing=1.22, name="slide_title")
    add_text(s2, 5.18, 3.44, 6.95, 0.34,
             "Eksperimen Komputasional Bebas Kebocoran Data dengan Evaluasi Asimetris QLIKE",
             size=11.5, color=GLACIER, italic=True, font=FONT_BODY, name="slide_sub")

    # Official Student & Advisor Glass Strip (Synced 100% with bab 1-3.docx TABLE 1: NIY 4 761220 17 235)
    add_glass_card(s2, 5.18, 3.92, 6.75, 1.26, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=38000, line_pt=0.85, rad_val=0.08, name="!!takeaway_box")
    add_text(s2, 5.42, 4.06, 3.15, 1.00,
             "PENYUSUN\nZaini Leon Musthofa Kamal\nNIM. 231240001455",
             size=11.5, color=WHITE, bold=True, font=FONT_BODY, line_spacing=1.30, name="cov_student")
    add_text(s2, 8.68, 4.06, 3.12, 1.00,
             "DOSEN PEMBIMBING\nTeguh Tamrin, S.Kom., M.Kom.\nNIY. 4 761220 17 235",
             size=11.5, color=SILVER, font=FONT_BODY, line_spacing=1.30, name="cov_advisor")

    cov_pills = ["2.464 Hari Valid", "50 Trial Optuna TPE", "Purge Gap L + 1", "5 Seed × QLIKE"]
    for i, plbl in enumerate(cov_pills):
        px = 5.18 + i * 1.71
        add_glass_card(s2, px, 5.38, 1.60, 0.50, fill_hex=GLASS_ICE_HEX, fill_alpha=74000,
                       rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.8, rad_val=0.22, name=f"cov_pill_bg_{i}")
        add_text(s2, px + 0.04, 5.42, 1.52, 0.42, plbl, size=9.2, color=GLACIER, bold=True,
                 font=FONT_BODY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name=f"cov_pill_tx_{i}")

    add_glass_card(s2, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s2, 0.70, 6.94, 11.93 * (2 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s2, 0.70, 7.03, 6.2, 0.26, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s2, 10.60, 7.03, 2.03, 0.26, f"02 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    add_nav_pill(s2, 7.30, 7.01, 0.88, 0.27, "‹ PREV", slides[0], "nav_prev_s2")
    add_nav_pill(s2, 8.26, 7.01, 0.86, 0.27, "⌂ HUB", slides[2], "nav_hub_s2")
    add_nav_pill(s2, 9.20, 7.01, 0.88, 0.27, "NEXT ›", slides[2], "nav_next_s2")
    set_notes(s2, "Cover Utama: Perkenalkan nama, NIM 231240001455, Dosen Pembimbing Bapak Teguh Tamrin, S.Kom., M.Kom. (NIY. 4 761220 17 235), dan judul resmi skripsi.")

    # =========================================================================
    # SLIDE 3: NAVIGATION HUB — VIDEO 1 REFLECTION CAROUSEL + VIDEO 3 3-SECTOR WHEEL
    # =========================================================================
    s3 = slides[2]
    add_standard_header_footer(
        s3, "NAVIGATION HUB  •  PETA PEMBAHASAN",
        "Portal Navigasi Seminar Proposal (BAB I – BAB III)",
        "Klik kartu bab di bawah ini untuk langsung melompat menuju gerbang materi yang diinginkan.",
        3, bgs["portal"], slides
    )
    add_sweeping_arcs(s3, 9.6, -2.5, 6.5, 160.0, -2.5, 3.8, 6.5, 25.0)

    # Top-right/center 3-Sector Segmented Hub Wheel (Video 3 style!)
    add_segmented_wheel(s3, cx=11.65, cy=1.65, outer_d=1.35, num_sectors=3,
                        active_idx=0, wheel_rot=150.0, with_sunflower=True, with_logo=True)

    hub_specs = [
        ("!!bab1_card", "!!refl_1", 0.70, "01", "PENDAHULUAN",
         "• Mengapa volatilitas harian Bitcoin (bukan harga nominal) penting diteliti.\n• Celah metode klasik & data leakage riset terdahulu.\n• 3 Rumusan Masalah, Tujuan, & 6 Batasan Masalah.",
         "Slide 04 – 06", slides[3], "nav_hit_bab1"),
        ("!!bab2_card", "!!refl_2", 4.78, "02", "LANDASAN TEORI",
         "• Konsep Realized Variance & transformasi $\\log RV$.\n• Sel LSTM (Gambar 2.1), Optuna TPE, QLIKE & DM/Bootstrap.\n• Celah 13 studi terdahulu, Kerangka (2.2), & Hipotesis H0/H1.",
         "Slide 07 – 12", slides[6], "nav_hit_bab2"),
        ("!!bab3_card", "!!refl_3", 8.86, "03", "METODE PENELITIAN",
         "• 81 arsip Spot BTC/USDT (2.464 hari, Amandemen A1).\n• 6 Fitur Kausal (Tabel 3.1) & Partisi 3-Blok (Tabel 3.2).\n• Search Space (3.3), Anti-Leakage, 34 Unit Test, & Jadwal (3.6).",
         "Slide 13 – 17", slides[12], "nav_hit_bab3"),
    ]
    for idx_h, (cname, rname, cx, cnum, ctitle, cdesc, crange, tgt, hname) in enumerate(hub_specs):
        # Main interactive frosted portal card
        add_glass_card(s3, cx, 2.38, 3.77, 3.34, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                       rim_hex=RIM_ICE_HEX if idx_h == 0 else RIM_SILVER_HEX,
                       rim_alpha=52000 if idx_h == 0 else 42000, line_pt=1.05, rad_val=0.05, name=cname)
        # Video 1 signature bottom mirror reflection strip!
        add_glass_card(s3, cx + 0.14, 5.80, 3.49, 0.36, fill_hex=GLASS_ICE_HEX, fill_alpha=24000,
                       rim_hex=RIM_ICE_HEX, rim_alpha=18000, line_pt=0.6, rad_val=0.20, name=rname)

        add_text(s3, cx + 0.24, 2.58, 2.0, 0.26, f"CHAPTER {cnum}", size=10.5, color=ICE, bold=True, font=FONT_MONO, name=f"hub_tag_{cnum}")
        add_text(s3, cx + 2.30, 2.58, 1.24, 0.26, crange, size=9.2, color=MUTED, bold=True,
                 font=FONT_MONO, align=PP_ALIGN.RIGHT, name=f"hub_rng_{cnum}")
        add_solid_bar(s3, cx + 0.24, 2.90, 1.30, 0.03, ICE, radius=True, rad_val=0.5, name=f"hub_bar_{cnum}")
        add_text(s3, cx + 0.24, 3.04, 3.29, 0.38, ctitle, size=17, color=WHITE, bold=True, font=FONT_TITLE, name=f"hub_tit_{cnum}")
        add_text(s3, cx + 0.24, 3.48, 3.29, 2.05, cdesc.replace("$\\log RV$", "log RV"),
                 size=11.0, color=SILVER, font=FONT_BODY, line_spacing=1.30, name=f"hub_dsc_{cnum}")
        add_transparent_hotspot(s3, cx, 2.38, 3.77, 3.34, tgt, hname)

    add_glass_card(s3, 0.70, 6.24, 11.93, 0.54, fill_hex=GLASS_ICE_HEX, fill_alpha=72000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=36000, line_pt=0.85, rad_val=0.18, name="!!takeaway_box")
    add_solid_bar(s3, 0.70, 6.32, 0.05, 0.38, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s3, 0.90, 6.34, 11.55, 0.34,
             "INTERACTIVE HUB  ›  Klik kartu Chapter 01, 02, atau 03 untuk langsung masuk lewat animasi Morph.",
             size=10.6, color=WHITE, font=FONT_BODY, valign=MSO_ANCHOR.MIDDLE, name="takeaway_body")
    set_notes(s3, "Hub Interaktif: bisa klik kartu mana pun (Bab I, II, III) untuk langsung melompat via transisi Morph.")

    # =========================================================================
    # SLIDE 4: SECTION GATE — BAB I PENDAHULUAN
    # =========================================================================
    s4 = slides[3]
    set_bg_image(s4, bgs["portal"])
    add_sweeping_arcs(s4, -2.5, 3.5, 6.5, -20.0, 9.2, -2.2, 6.5, 160.0)
    add_chapter_dock_pills(s4, active_chap=1, prs_slides=slides)
    add_segmented_wheel(s4, cx=2.25, cy=3.70, outer_d=2.85, num_sectors=4,
                        active_idx=0, wheel_rot=200.0, with_sunflower=True, with_logo=True)

    add_glass_card(s4, 4.10, 1.58, 8.53, 4.55, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.1, rad_val=0.04, name="!!bab1_card")
    add_solid_bar(s4, 4.10, 2.02, 0.065, 3.65, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s4, 4.55, 1.98, 5.0, 0.30, "CHAPTER 01  •  SECTION GATE",
             size=11, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s4, 4.55, 2.38, 7.65, 0.65, "PENDAHULUAN",
             size=34, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_solid_bar(s4, 4.55, 3.12, 2.40, 0.04, ICE, radius=True, rad_val=0.5, name="gate_div")
    add_text(s4, 4.55, 3.40, 7.65, 1.30,
             "Alasan pemilihan target Realized Volatility Bitcoin dibanding harga nominal, celah model klasik serta kebocoran data pada riset deep learning terdahulu, 3 rumusan masalah, tujuan, dan 6 batasan masalah.",
             size=13.5, color=SILVER, font=FONT_BODY, line_spacing=1.35, name="slide_sub")
    add_text(s4, 4.55, 5.10, 7.65, 0.42,
             "Slide 05: Latar Belakang & Dinamika Log-RV   |   Slide 06: Rumusan Masalah, Tujuan & 6 Batasan",
             size=10.2, color=GLACIER, bold=True, font=FONT_MONO, name="gate_scope")

    add_glass_card(s4, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s4, 0.70, 6.94, 11.93 * (4 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s4, 0.70, 7.03, 6.2, 0.26, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s4, 10.60, 7.03, 2.03, 0.26, f"04 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    add_nav_pill(s4, 7.30, 7.01, 0.88, 0.27, "‹ PREV", slides[2], "nav_prev_s4")
    add_nav_pill(s4, 8.26, 7.01, 0.86, 0.27, "⌂ HUB", slides[2], "nav_hub_s4")
    add_nav_pill(s4, 9.20, 7.01, 0.88, 0.27, "NEXT ›", slides[4], "nav_next_s4")
    set_notes(s4, "Gerbang BAB I Pendahuluan: kartu BAB I melebar dari Navigation Hub, roda 4-sektor aktif di sektor 01.")

    # =========================================================================
    # SLIDE 5: BAB I (01) — LATAR BELAKANG & DINAMIKA LOG-RV
    # =========================================================================
    s5 = slides[4]
    add_standard_header_footer(
        s5, "01 / PENDAHULUAN",
        "Latar Belakang & Kompleksitas Volatilitas Bitcoin",
        "Mengapa meramalkan Realized Volatility harian lebih rasional daripada menebak harga penutupan nominal.",
        5, bgs["content"], slides
    )
    add_sweeping_arcs(s5, 9.8, -2.8, 6.0, 150.0, -2.5, 4.5, 5.5, -15.0)
    add_sidebar_wheel_stage(s5, "CHAPTER 01", ["Latar Belakang", "Rumusan & Tujuan", "6 Batasan Masalah"], 0, 0, 290.0, 5)
    add_stage_cards_with_offcanvas_queue(s5, active_idx=0, queue_names=("!!stage_card_a", "!!stage_card_b", "!!stage_card_c"))

    # Stage Content (left plot + right detailed explanations inside 9.05-in stage!)
    add_text(s5, 3.80, 1.66, 4.30, 0.24, "DINAMIKA LOG-RV HARIAN (2020–2026)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s5_plot_hdr")
    add_glass_card(s5, 3.80, 1.94, 4.30, 2.40, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=95000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=36000, line_pt=0.8, rad_val=0.03, name="s5_plot_bg")
    add_picture_fit(s5, F41_PATH, 3.85, 1.99, 4.20, 2.30, name="fig_4_1_plot")
    add_text(s5, 3.80, 4.42, 4.30, 1.32,
             "• Pasar 24/7 memicu volatility clustering & perubahan rezim tajam antara periode Pengembangan (2020–2023), Validasi/Train Pool (2024–2025), dan Evaluasi Temporal 2026.\n• Volatilitas (varians) jauh lebih terpola dibanding harga nominal yang acak.",
             size=10.2, color=SILVER, font=FONT_BODY, line_spacing=1.22, name="s5_plot_cap")

    add_text(s5, 8.28, 1.66, 4.18, 0.24, "3 CELAH METODOLOGIS YANG DIPECAHKAN",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s5_right_hdr")
    add_bullets(s5, 8.28, 1.96, 4.18, 3.80, [
        ("1. Keterbatasan Model Linier:", "GARCH(1,1) dan HAR-RV mengasumsikan hubungan parametrik linier statis sehingga kinerjanya perlu diuji terhadap lonjakan non-linear."),
        ("2. Tuning Manual Trial-and-Error:", "Penetapan lookback, neuron, dropout, dan learning rate LSTM secara manual boros komputasi & rawan konfigurasi suboptimal."),
        ("3. Risiko Data Leakage:", "Pembagian data acak atau normalisasi global membocorkan informasi masa depan — dicegah melalui kronologis, purge gap lookback+1, & scaler per fold."),
        ("4. Metrik Evaluasi QLIKE:", "MSE bias terhadap proksi berderau; QLIKE konsisten & menghukum under-forecasting lebih berat."),
    ], size=10.2, space_after=5.5, line_spacing=1.18, name="s5_bullets")

    add_stage_takeaway(s5, "Skripsi ini menguji sinergi LSTM + Optuna TPE di bawah protokol anti-leakage ketat dan metrik asimetris QLIKE untuk meramalkan log RV(t+1) Bitcoin.")
    set_notes(s5, "Slide 5: Jelaskan kenapa kita memprediksi volatilitas (bukan harga nominal), tunjuk grafik Log-RV 2020-2026, lalu simpulkan 3 celah (linier kaku, manual tuning, data leakage).")

    # =========================================================================
    # SLIDE 6: BAB I (02) — RUMUSAN MASALAH, TUJUAN & 6 BATASAN (VERTICAL MORPH GLIDE!)
    # =========================================================================
    s6 = slides[5]
    add_standard_header_footer(
        s6, "01 / PENDAHULUAN",
        "Rumusan Masalah, Tujuan & 6 Batasan Penelitian",
        "Pertanyaan penelitian yang dijawab langsung oleh eksperimen dan batas lingkup sesuai Bab I naskah.",
        6, bgs["content"], slides
    )
    add_sweeping_arcs(s6, 9.8, 3.8, 6.0, 210.0, -2.5, -2.5, 5.5, 45.0)
    add_sidebar_wheel_stage(s6, "CHAPTER 01", ["Latar Belakang", "Rumusan & Tujuan", "6 Batasan Masalah"], 1, 1, 380.0, 6)
    add_stage_cards_with_offcanvas_queue(s6, active_idx=1, queue_names=("!!stage_card_a", "!!stage_card_b", "!!stage_card_c"))

    # Left Sub-Block inside Stage: Rumusan & Tujuan
    add_text(s6, 3.80, 1.66, 4.30, 0.24, "3 RUMUSAN MASALAH & TUJUAN (BAB I)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s6_left_hdr")
    add_bullets(s6, 3.80, 1.96, 4.30, 3.80, [
        ("RM 1 (Pipeline & Anti-Bocor):", "Bagaimana merancang pipeline LSTM-Optuna dengan validasi rolling-origin dan purge gap, serta batasan pengendalian kebocoran datanya?"),
        ("RM 2 (vs Persistence):", "Sejauh mana peningkatan QLIKE LSTM-Optuna dibanding baseline Persistence pada evaluasi temporal 2026?"),
        ("RM 3 (vs HAR-RV & GARCH):", "Apakah QLIKE LSTM-Optuna lebih rendah dari HAR-RV pada 2026, serta bagaimana kinerja GARCH(1,1) sebagai pembanding sekunder?"),
        ("Tujuan Sejalan:", "Membangun pipeline leakage-free, menguji performa 2026 secara objektif, dan melaporkannya transparan."),
    ], size=10.1, space_after=5.5, line_spacing=1.18, name="s6_left_bul")

    # Right Sub-Block inside Stage: 6 Batasan Masalah Exact bab 1-3.docx
    add_text(s6, 8.28, 1.66, 4.18, 0.24, "6 BATASAN MASALAH TERKUNCI (BAB I.C)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s6_right_hdr")
    add_bullets(s6, 8.28, 1.96, 4.18, 3.80, [
        ("1. Data Spot BTC/USDT:", "Kline 1 jam Binance Vision (1 Jan 2020 – 30 Sep 2026)."),
        ("2. Target & Aturan Bar:", "Target log RV(t+1); hari < 20 bar dibuang (20–23 bar dipertahankan)."),
        ("3. 6 Fitur Kausal:", "log RV, log range, log volume, log absret, rv_mean_5, rv_mean_22 (tanpa data masa depan/berita/on-chain)."),
        ("4. Model & HPO:", "LSTM multivariat 50 trial Optuna TPE + MedianPruner (Tabel 3.3)."),
        ("5. Split Kronologis:", "Dev 2020–2023 (1.460), Val/Train Pool 2024–2025 (731), Evaluasi Temporal 2026 (273)."),
        ("6. Evaluasi & Uji:", "Primer: QLIKE + DM HAC vs Persistence & HAR-RV (α=0,05) + Bootstrap 10.000; Sekunder: GARCH & LSTM untuned."),
    ], size=9.8, space_after=4.0, line_spacing=1.15, name="s6_right_bul")

    add_stage_takeaway(s6, "Ketiga rumusan masalah dan keenam batasan masalah dikunci apriori di Bab I untuk mencegah manipulasi pasca-hasil (p-hacking).")
    set_notes(s6, "Slide 6: Bacakan 3 Rumusan Masalah dan 6 Batasan Masalah — khususnya batas 5 (2024-2025 ikut Train Pool, 2026 evaluasi temporal) & batas 6 (pembanding primer vs sekunder).")

    # =========================================================================
    # SLIDE 7: SECTION GATE — BAB II LANDASAN TEORI
    # =========================================================================
    s7 = slides[6]
    set_bg_image(s7, bgs["portal"])
    add_sweeping_arcs(s7, 9.2, 3.2, 6.5, 220.0, -2.5, -2.2, 6.5, 35.0)
    add_chapter_dock_pills(s7, active_chap=2, prs_slides=slides)
    add_segmented_wheel(s7, cx=2.25, cy=3.70, outer_d=2.85, num_sectors=4,
                        active_idx=1, wheel_rot=290.0, with_sunflower=True, with_logo=True)

    add_glass_card(s7, 4.10, 1.58, 8.53, 4.55, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.1, rad_val=0.04, name="!!bab2_card")
    add_solid_bar(s7, 4.10, 2.02, 0.065, 3.65, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s7, 4.55, 1.98, 5.2, 0.30, "CHAPTER 02  •  SECTION GATE",
             size=11, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s7, 4.55, 2.38, 7.65, 0.65, "LANDASAN TEORI",
             size=34, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_solid_bar(s7, 4.55, 3.12, 2.40, 0.04, ICE, radius=True, rad_val=0.5, name="gate_div")
    add_text(s7, 4.55, 3.40, 7.65, 1.30,
             "Tinjauan kritis 13 studi terdahulu (Tabel 2.1), formulasi Log-RV & QLIKE, mekanisme sel LSTM (Gambar 2.1), 4 model pembanding, Kerangka Pemikiran dengan Decision Loop (Gambar 2.2), serta Hipotesis H0 vs H1.",
             size=13.5, color=SILVER, font=FONT_BODY, line_spacing=1.35, name="slide_sub")
    add_text(s7, 4.55, 5.10, 7.65, 0.42,
             "Slide 08: Kebaruan  |  09: RV & QLIKE  |  10: LSTM & Baseline  |  11: Kerangka  |  12: Hipotesis",
             size=10.0, color=GLACIER, bold=True, font=FONT_MONO, name="gate_scope")

    add_glass_card(s7, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s7, 0.70, 6.94, 11.93 * (7 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s7, 0.70, 7.03, 6.2, 0.26, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s7, 10.60, 7.03, 2.03, 0.26, f"07 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    add_nav_pill(s7, 7.30, 7.01, 0.88, 0.27, "‹ PREV", slides[5], "nav_prev_s7")
    add_nav_pill(s7, 8.26, 7.01, 0.86, 0.27, "⌂ HUB", slides[2], "nav_hub_s7")
    add_nav_pill(s7, 9.20, 7.01, 0.88, 0.27, "NEXT ›", slides[7], "nav_next_s7")
    set_notes(s7, "Gerbang BAB II: kartu BAB II berkembang ke tengah, roda bergeser ke sektor 02.")

    bab2_steps = ["13 Studi & Gap", "RV & Rumus QLIKE", "LSTM & 4 Baseline", "Kerangka (2.2)", "Hipotesis H0/H1"]

    # =========================================================================
    # SLIDE 8: BAB II (01) — KEBARUAN & 13 STUDI TERDAHULU
    # =========================================================================
    s8 = slides[7]
    add_standard_header_footer(
        s8, "02 / LANDASAN TEORI",
        "Tinjauan Kritis 13 Studi Terdahulu & Posisi Kebaruan",
        "Pemetaan celah metodologis literatur volatilitas & harga kripto (Tabel 2.1) terhadap desain skripsi ini.",
        8, bgs["content"], slides
    )
    add_sweeping_arcs(s8, -2.5, -2.5, 5.5, 40.0, 9.8, 3.8, 6.0, 210.0)
    add_sidebar_hexagon_queue(s8, "CHAPTER 02", bab2_steps, 0, slides)
    add_stage_cards_with_offcanvas_queue(s8, active_idx=0)

    add_text(s8, 3.80, 1.66, 4.25, 0.24, "CELAH PADA 13 STUDI (TABEL 2.1)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s8_left_hdr")
    add_bullets(s8, 3.80, 1.96, 4.25, 3.80, [
        ("1. Fokus Harga Nominal:", "Mayoritas studi ML/LSTM menebak harga penutupan yang mendekati random walk, bukan realized variance."),
        ("2. Ekonometrika In-Sample / Linier:", "Studi AR-CGARCH, MSGARCH, & HAR-RV (Corsi, 2009) terbatas formulasi parametrik/linier atau butuh kovariat eksternal."),
        ("3. Penalaan Manual / Split Dasar:", "Banyak riset deep learning memakai Grid/manual tuning tanpa purge gap atau normalisasi lokal, serta mengabaikan uji DM & Bootstrap."),
    ], size=10.2, space_after=6, line_spacing=1.18, name="s8_left_bul")

    add_text(s8, 8.25, 1.66, 4.22, 0.24, "4 KONTRIBUSI KEBARUAN SKRIPSI INI",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s8_right_hdr")
    add_bullets(s8, 8.25, 1.96, 4.22, 3.80, [
        ("1. Target Proksi Log-RV 1 Jam:", "Mengukur varians harian langsung dari bar kline 1 jam (Andersen et al., 2003) dengan Amandemen Data A1."),
        ("2. Optuna TPE + MedianPruner:", "50 trial pencarian Bayesian berbasis CV pada 2020–2023 sehingga hemat komputasi & objektif."),
        ("3. 4 Benteng Anti-Leakage:", "Kronologis murni, purge gap lookback + 1, StandardScaler per fold, & isolasi evaluasi 2026."),
        ("4. Evaluasi Asimetris + Uji Formal:", "Loss primer QLIKE (Patton, 2011) + DM HAC lag 5 + Moving-Block Bootstrap 10.000 reps + 5 seed."),
    ], size=10.1, space_after=5.5, line_spacing=1.18, name="s8_right_bul")

    add_stage_takeaway(s8, "Skripsi ini mengisi kekosongan literatur dengan menyatukan target RV, Optuna TPE, kontrol anti-leakage ketat, dan pembuktian QLIKE/DM dalam satu pipeline.")
    set_notes(s8, "Slide 8: Soroti pembeda penelitian kita dari 13 studi pada Tabel 2.1 — bukan cuma soal LSTM, tapi paket metodologi anti-bocor & uji statistiknya.")

    # =========================================================================
    # SLIDE 9: BAB II (02) — FORMULASI RV & LOSS QLIKE
    # =========================================================================
    s9 = slides[8]
    add_standard_header_footer(
        s9, "02 / LANDASAN TEORI",
        "Formulasi Realized Variance & Fungsi Kerugian QLIKE",
        "Konstruksi target log RV harian dari bar 1 jam dan justifikasi matematis asimetri QLIKE (Patton, 2011).",
        9, bgs["content"], slides
    )
    add_sweeping_arcs(s9, 9.8, -2.5, 5.8, 160.0, -2.5, 3.8, 5.8, -20.0)
    add_sidebar_hexagon_queue(s9, "CHAPTER 02", bab2_steps, 1, slides)
    add_stage_cards_with_offcanvas_queue(s9, active_idx=1)

    add_text(s9, 3.80, 1.66, 4.25, 0.24, "REALIZED VARIANCE & LOG TRANSFORM",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s9_left_hdr")
    add_bullets(s9, 3.80, 1.96, 4.25, 3.80, [
        ("Return Intrahari 1 Jam:", "r(t,h) = ln(Close) − ln(Open) pada setiap bar jam UTC sepanjang hari t."),
        ("Agregasi RV & Transformasi Log:", "RV(t) = Σ r(t,h)² lalu log RV(t) = ln(RV(t) + 10⁻¹²) agar sebaran simetris & hasil exp() selalu positif."),
        ("Audit Bar (Amandemen A1):", "Hari dengan < 20 bar dieliminasi (19 Feb 2020 = 19 bar dibuang); hari 20–23 bar dipertahankan → total 2.464 hari valid."),
    ], size=10.2, space_after=6.5, line_spacing=1.18, name="s9_left_bul")

    add_text(s9, 8.25, 1.66, 4.22, 0.24, "LOSS ASIMETRIS QLIKE (TABEL 3.5)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s9_right_hdr")
    add_glass_card(s9, 8.25, 1.98, 4.22, 0.72, fill_hex=GLASS_ICE_HEX, fill_alpha=80000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=0.95, rad_val=0.14, name="s9_formula_box")
    add_text(s9, 8.30, 2.04, 4.12, 0.60,
             "QLIKE = exp(e_t) − e_t − 1\n[dengan e_t = log RV_t − log RV_pred_t]",
             size=10.2, color=GLACIER, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18, name="s9_formula_txt")
    add_bullets(s9, 8.25, 2.82, 4.22, 2.95, [
        ("Tahan Derau Proksi (Patton, 2011):", "Ranking model tetap konsisten meski RV berderau, berbeda dengan MSE."),
        ("Penalti Asimetris > 4x:", "Jika RV aktual = 0,10: under-forecast 0,05 dihukum QLIKE 0,307, sedangkan over-forecast 0,15 hanya 0,072!"),
        ("Metrik Sekunder:", "MAE dan RMSE pada skala log RV tetap dilaporkan mendampingi QLIKE."),
    ], size=10.1, space_after=5.5, line_spacing=1.18, name="s9_right_bul")

    add_stage_takeaway(s9, "QLIKE menghindari bias proksi berderau sekaligus memberi penalti jauh lebih berat saat model meremehkan lonjakan risiko (under-prediction).")
    set_notes(s9, "Slide 9: Jelaskan rumus RV, konstanta 10^-12, Amandemen A1 (buang 19 Feb 2020), dan contoh penalti QLIKE 0,307 vs 0,072.")

    # =========================================================================
    # SLIDE 10: BAB II (03) — ARSITEKTUR LSTM (GAMBAR 2.1) & 4 PEMBANDING (TABEL 3.4)
    # =========================================================================
    s10 = slides[9]
    add_standard_header_footer(
        s10, "02 / LANDASAN TEORI",
        "Arsitektur Sel LSTM (Gambar 2.1) & Empat Pembanding",
        "Aliran memori tiga gerbang LSTM dan spesifikasi 4 model baseline pada grid tanggal identik (Tabel 3.4).",
        10, bgs["content"], slides
    )
    add_sweeping_arcs(s10, -2.5, 3.8, 5.8, -25.0, 9.8, -2.5, 5.8, 155.0)
    add_sidebar_hexagon_queue(s10, "CHAPTER 02", bab2_steps, 2, slides)
    add_stage_cards_with_offcanvas_queue(s10, active_idx=2)

    add_text(s10, 3.80, 1.66, 4.30, 0.24, "GAMBAR 2.1  •  ARSITEKTUR SEL LSTM",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s10_left_hdr")
    add_glass_card(s10, 3.80, 1.94, 4.30, 2.38, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=95000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=36000, line_pt=0.8, rad_val=0.03, name="s10_img_bg")
    add_picture_fit(s10, G21_PATH, 3.85, 1.99, 4.20, 2.28, name="gambar_2_1_lstm")
    add_text(s10, 3.80, 4.40, 4.30, 1.34,
             "• Forget Gate (f_t) menyaring memori usang; Input Gate (i_t, c̃_t) menambah info baru.\n• Jalur horizontal atas Cell State (c_t) menjaga aliran gradien bebas vanishing gradient, lalu Output Gate (o_t, h_t) memproyeksikan log RV(t+1).",
             size=10.0, color=SILVER, font=FONT_BODY, line_spacing=1.20, name="s10_img_cap")

    add_text(s10, 8.28, 1.66, 4.18, 0.24, "4 MODEL PEMBANDING (TABEL 3.4)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s10_right_hdr")
    add_bullets(s10, 8.28, 1.96, 4.18, 3.80, [
        ("1. Random Walk Persistence (Primer):", "Prediksi log RV(t+1) = log RV(t) tanpa estimasi parameter (sanity check minimum)."),
        ("2. HAR-RV Corsi (Primer):", "Regresi OLS 3 skala horizon (harian, mingguan 7 hari, bulanan 22 hari) di Train Pool."),
        ("3. GARCH(1,1) Expanding (Sekunder):", "Varians bersyarat σ² = ω + αε² + βσ² estimasi QML dengan refit bulanan expanding window."),
        ("4. LSTM Untuned Heuristik (Sekunder):", "Konfigurasi baku tanpa Optuna: Lookback=21, Units=64, Layers=1, Dropout=0,20, lr=10⁻³, Batch=32 (5-seed)."),
    ], size=10.1, space_after=5.5, line_spacing=1.18, name="s10_right_bul")

    add_stage_takeaway(s10, "Perbandingan terhadap HAR-RV, GARCH(1,1), Persistence, dan LSTM Untuned (L=21) mengisolasi kontribusi nyata dari optimasi Optuna TPE.")
    set_notes(s10, "Slide 10: Jelaskan cara kerja sel LSTM Gambar 2.1 (Forget/Input/Cell State/Output) dan keempat pembanding Tabel 3.4.")

    # =========================================================================
    # SLIDE 11: BAB II (04) — KERANGKA PEMIKIRAN (GAMBAR 2.2 + DECISION LOOP)
    # =========================================================================
    s11 = slides[10]
    add_standard_header_footer(
        s11, "02 / LANDASAN TEORI",
        "Kerangka Pemikiran Konseptual & Decision Loop (Gambar 2.2)",
        "Enam tahap alur logis penelitian dengan umpan balik adaptif Optuna sebelum pelatihan model final.",
        11, bgs["content"], slides
    )
    add_sweeping_arcs(s11, 9.8, -2.5, 5.8, 180.0, -2.5, 3.8, 5.8, 10.0)
    add_sidebar_hexagon_queue(s11, "CHAPTER 02", bab2_steps, 3, slides)
    add_stage_cards_with_offcanvas_queue(s11, active_idx=0, queue_names=("!!stage_card_b", "!!stage_card_a", "!!stage_card_c"))

    add_text(s11, 3.80, 1.66, 3.45, 0.24, "GAMBAR 2.2  •  6 TAHAP & LOOP",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s11_left_hdr")
    add_glass_card(s11, 3.80, 1.94, 3.45, 3.76, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=96000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.8, rad_val=0.03, name="s11_img_bg")
    add_picture_fit(s11, G22_PATH, 3.85, 1.99, 3.35, 3.66, name="gambar_2_2_kerangka")

    add_text(s11, 7.45, 1.66, 5.00, 0.24, "PENJELASAN 6 TAHAP & DECISION DIAMOND",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s11_right_hdr")
    add_bullets(s11, 7.45, 1.96, 5.00, 3.80, [
        ("Tahap 1–2 (Masalah, Data & 6 Fitur):", "Ketidakstabilan harga & keterbatasan linier diatasi dengan 81 arsip BTC/USDT + 6 fitur kausal log RV."),
        ("Tahap 3 (Partisi Anti-Leakage):", "Pemisahan kronologis Dev (2020–2023), Train Pool (2020–2025), & Evaluasi 2026 dengan purge gap (lookback + 1)."),
        ("Tahap 4 (Optuna TPE + Decision Loop):", "50 trial 5-fold CV; bila kriteria konvergensi QLIKE belum tercapai → Feedback Loop memperbarui distribusi TPE."),
        ("Tahap 5–6 (Pelatihan Final & Uji H0/H1):", "Model optimal vs 4 baseline pada 273 hari 2026 diuji dengan DM HAC lag 5 & Block Bootstrap 10.000 reps."),
    ], size=10.1, space_after=6.0, line_spacing=1.18, name="s11_right_bul")

    add_stage_takeaway(s11, "Decision Diamond pada Gambar 2.2 memastikan hanya arsitektur LSTM yang lolos validasi CV konvergen yang dilanjutkan ke pelatihan Train Pool.")
    set_notes(s11, "Slide 11: Bila penguji tanya arah panah merah/kuning di Gambar 2.2, jelaskan bahwa itu Feedback Loop Optuna TPE saat hasil CV belum optimal/overfit.")

    # =========================================================================
    # SLIDE 12: BAB II (05) — HIPOTESIS H0 VS H1 & KRITERIA STATISTIK
    # =========================================================================
    s12 = slides[11]
    add_standard_header_footer(
        s12, "02 / LANDASAN TEORI",
        "Hipotesis Penelitian (H0 vs H1) & Uji Inferensial",
        "Rumusan pasangan hipotesis berarah dan dua pengujian statistik primer sesuai revisi bimbingan Bab II.",
        12, bgs["content"], slides
    )
    add_sweeping_arcs(s12, -2.5, -2.5, 5.8, 30.0, 9.8, 3.8, 5.8, 200.0)
    add_sidebar_hexagon_queue(s12, "CHAPTER 02", bab2_steps, 4, slides)
    add_stage_cards_with_offcanvas_queue(s12, active_idx=1, queue_names=("!!stage_card_b", "!!stage_card_a", "!!stage_card_c"))

    add_text(s12, 3.80, 1.66, 4.30, 0.24, "PASANGAN HIPOTESIS (d_t = L_LSTM − L_Base)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s12_left_hdr")
    add_bullets(s12, 3.80, 1.98, 4.30, 3.76, [
        ("H0 (Hipotesis Nol): E[d_t] ≥ 0", "LSTM-Optuna tidak menghasilkan akurasi QLIKE yang lebih baik secara signifikan dibanding Persistence dan HAR-RV pada evaluasi 2026."),
        ("H1 (Hipotesis Alternatif): E[d_t] < 0", "LSTM-Optuna menghasilkan QLIKE lebih rendah secara signifikan dibanding kedua baseline primer pada evaluasi 2026."),
        ("Mengapa d_t < 0?", "Karena loss QLIKE lebih kecil berarti lebih akurat; maka selisih L_LSTM − L_Baseline negatif membuktikan LSTM unggul."),
    ], size=10.2, space_after=7, line_spacing=1.20, name="s12_left_bul")

    add_text(s12, 8.28, 1.66, 4.18, 0.24, "KRITERIA & PROTOKOL INFERENSI (TABEL 3.5)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s12_right_hdr")
    add_bullets(s12, 8.28, 1.98, 4.18, 3.76, [
        ("Uji Diebold–Mariano Satu Sisi:", "Koreksi HAC Newey–West lag = 5 pada α = 0,05 untuk dua pasangan primer: vs Persistence (d1,t) & vs HAR-RV (d2,t)."),
        ("Moving-Block Bootstrap:", "Panjang blok 20 hari × 10.000 resampel (seed=42); batas atas 95% CI harus < 0."),
        ("Klasifikasi Hasil Apriori:", "Ditetapkan 3 verdict objektif sebelum uji: Positive (unggul keduanya), Mixed, atau Negative."),
        ("5 Seed + Pembanding Sekunder:", "Seed (42, 123, 2024, 7, 99); GARCH(1,1) & LSTM untuned dilaporkan deskriptif."),
    ], size=10.1, space_after=6, line_spacing=1.18, name="s12_right_bul")

    add_stage_takeaway(s12, "H0 ditolak hanya apabila rata-rata d_t < 0 secara konsisten di 5 seed serta lolos uji DM HAC (p < 0,05) dan 95% CI Block Bootstrap < 0.")
    set_notes(s12, "Slide 12: Hafalkan arah d_t = L_LSTM - L_Baseline < 0 dan bahwa uji hipotesis formal berfokus ke Persistence & HAR-RV (GARCH & untuned sekunder).")

    # =========================================================================
    # SLIDE 13: SECTION GATE — BAB III METODE PENELITIAN
    # =========================================================================
    s13 = slides[12]
    set_bg_image(s13, bgs["portal"])
    add_sweeping_arcs(s13, -2.5, 3.4, 6.5, -15.0, 9.2, -2.2, 6.5, 165.0)
    add_chapter_dock_pills(s13, active_chap=3, prs_slides=slides)
    add_segmented_wheel(s13, cx=2.25, cy=3.70, outer_d=2.85, num_sectors=4,
                        active_idx=2, wheel_rot=830.0, with_sunflower=True, with_logo=True)

    add_glass_card(s13, 4.10, 1.58, 8.53, 4.55, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.1, rad_val=0.04, name="!!bab3_card")
    add_solid_bar(s13, 4.10, 2.02, 0.065, 3.65, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s13, 4.55, 1.98, 5.2, 0.30, "CHAPTER 03  •  SECTION GATE",
             size=11, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s13, 4.55, 2.38, 7.65, 0.65, "METODE PENELITIAN",
             size=34, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_solid_bar(s13, 4.55, 3.12, 2.40, 0.04, ICE, radius=True, rad_val=0.5, name="gate_div")
    add_text(s13, 4.55, 3.40, 7.65, 1.30,
             "Desain eksperimental komputasional kuantitatif: akuisisi 81 arsip BTC/USDT, 6 fitur kausal (Tabel 3.1), partisi 3-blok (Tabel 3.2), ruang pencarian Optuna (Tabel 3.3), alur 8 tahap (Gambar 3.1), 34 unit test, dan jadwal 16 minggu.",
             size=13.5, color=SILVER, font=FONT_BODY, line_spacing=1.35, name="slide_sub")
    add_text(s13, 4.55, 5.10, 7.75, 0.36,
             "Slide 14: Data & Split  |  15: Optuna & Leakage  |  16: Alur 3.1 & Tests  |  17: Jadwal & Q&A",
             size=9.4, color=GLACIER, bold=True, font=FONT_MONO, name="gate_scope")

    add_glass_card(s13, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s13, 0.70, 6.94, 11.93 * (13 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s13, 0.70, 7.03, 6.2, 0.26, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s13, 10.60, 7.03, 2.03, 0.26, f"13 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    add_nav_pill(s13, 7.30, 7.01, 0.88, 0.27, "‹ PREV", slides[11], "nav_prev_s13")
    add_nav_pill(s13, 8.26, 7.01, 0.86, 0.27, "⌂ HUB", slides[2], "nav_hub_s13")
    add_nav_pill(s13, 9.20, 7.01, 0.88, 0.27, "NEXT ›", slides[13], "nav_next_s13")
    set_notes(s13, "Gerbang BAB III Metode Penelitian: kartu BAB III membesar ke tengah, roda 4-sektor pindah ke sektor 03.")

    bab3_steps = ["Data, Fitur & Split", "Optuna & Anti-Bocor", "Alur 3.1 & 34 Tests", "Jadwal 16 Minggu"]

    # =========================================================================
    # SLIDE 14: BAB III (01) — DATASET, 6 FITUR (TABEL 3.1) & PARTISI (TABEL 3.2)
    # =========================================================================
    s14 = slides[13]
    add_standard_header_footer(
        s14, "03 / METODE PENELITIAN",
        "Dataset 81 Arsip, 6 Fitur Kausal & Partisi Temporal",
        "Formulasi fitur harian kausal bebas informasi masa depan (Tabel 3.1) dan pembagian waktu 3 peran (Tabel 3.2).",
        14, bgs["content"], slides
    )
    add_sweeping_arcs(s14, 9.8, 3.8, 5.8, 220.0, -2.5, -2.5, 5.8, 30.0)
    add_sidebar_wheel_stage(s14, "CHAPTER 03", bab3_steps, 0, 0, 920.0, 14)
    add_stage_cards_with_offcanvas_queue(s14, active_idx=0, queue_names=("!!stage_card_a", "!!stage_card_b", "!!stage_card_c"))

    add_text(s14, 3.80, 1.66, 4.30, 0.24, "SUMBER DATA & 6 FITUR KAUSAL (TABEL 3.1)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s14_left_hdr")
    add_bullets(s14, 3.80, 1.96, 4.30, 3.80, [
        ("Spot BTC/USDT Binance Vision:", "81 arsip bulanan kline 1 jam (1 Jan 2020 – 30 Sep 2026) dicek SHA-256 → 2.464 hari valid (Amandemen A1 buang 19 Feb 2020)."),
        ("1) log RVt:", "ln(RV_t + 10⁻¹²) — persistensi volatilitas harian."),
        ("2) log ranget:", "ln(max_h H / min_h L) — dispersi ekstrem intrahari."),
        ("3) log volumet:", "ln(Σ V_{t,h} + 10⁻¹²) — intensitas aktivitas pasar."),
        ("4) log absrett:", "ln(|ln(C_t / C_{t−1})| + 10⁻¹²) — kejutan return harian."),
        ("5–6) rv_mean_5 & 22:", "Rata-rata log RV 5 hari & 22 hari terakhir."),
    ], size=9.9, space_after=4.5, line_spacing=1.16, name="s14_left_bul")

    add_text(s14, 8.28, 1.66, 4.18, 0.24, "PARTISI TEMPORAL KRONOLOGIS (TABEL 3.2)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s14_right_hdr")
    add_bullets(s14, 8.28, 1.96, 4.18, 3.80, [
        ("Pengembangan (1.460 hari):", "1 Jan 2020 – 31 Des 2023. Eksklusif untuk 5-fold Purged CV dan penalaan Optuna TPE."),
        ("Validasi / Train Pool (731 hari):", "1 Jan 2024 – 31 Des 2025. Ikut Train Pool gabungan (2020–2025 = 2.191 baris) + early stopping, bukan set uji independen."),
        ("Train Pool Final (2.191 baris):", "90% kronologis awal untuk fit model & scaler; 10% akhir untuk early stopping."),
        ("Evaluasi Temporal 2026 (273 hari):", "1 Jan – 30 Sep 2026 di luar pelatihan & HPO (dengan keterbatasan paparan terdahulu)."),
    ], size=10.0, space_after=5.5, line_spacing=1.17, name="s14_right_bul")

    add_stage_takeaway(s14, "Ke-6 fitur hanya memakai data ≤ hari t untuk memprediksi log RV(t+1), dengan isolasi tegas penalaan Optuna di 2020–2023 dan uji di 2026.")
    set_notes(s14, "Slide 14: Cocokkan semua angka Tabel 3.1 dan 3.2 tepat dengan naskah bab 1-3.docx.")

    # =========================================================================
    # SLIDE 15: BAB III (02) — OPTUNA TPE (TABEL 3.3) & 4 BENTENG ANTI-LEAKAGE
    # =========================================================================
    s15 = slides[14]
    add_standard_header_footer(
        s15, "03 / METODE PENELITIAN",
        "Ruang Pencarian Optuna TPE & Kendali Kebocoran Data",
        "Domain 50 trial Bayesian Optuna (Tabel 3.3) serta empat benteng pencegahan look-ahead bias (Bab III.I).",
        15, bgs["content"], slides
    )
    add_sweeping_arcs(s15, -2.5, -2.5, 5.8, 35.0, 9.8, 3.8, 5.8, 215.0)
    add_sidebar_wheel_stage(s15, "CHAPTER 03", bab3_steps, 1, 1, 1010.0, 15)
    add_stage_cards_with_offcanvas_queue(s15, active_idx=1, queue_names=("!!stage_card_a", "!!stage_card_b", "!!stage_card_c"))

    add_text(s15, 3.80, 1.66, 4.30, 0.24, "RUANG PENCARIAN OPTUNA TPE (TABEL 3.3)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s15_left_hdr")
    add_bullets(s15, 3.80, 1.96, 4.30, 3.80, [
        ("Sampler & Pruner:", "50 trial TPESampler meminimalkan mean CV QLIKE, dilengkapi MedianPruner penghenti trial buruk lebih awal."),
        ("lookback (L):", "10 – 30 hari (integer, langkah 1)."),
        ("units (U) & layers:", "16 – 128 sel tersembunyi; 1 atau 2 lapisan LSTM."),
        ("dropout (p):", "0,05 – 0,40 (langkah 0,05) untuk regularisasi."),
        ("learning_rate & batch:", "3 × 10⁻⁴ – 2 × 10⁻³ (skala log Adam); batch_size ∈ {16, 32, 64}."),
    ], size=10.1, space_after=6.0, line_spacing=1.18, name="s15_left_bul")

    add_text(s15, 8.28, 1.66, 4.18, 0.24, "4 BENTENG ANTI-DATA LEAKAGE (BAB III.I)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s15_right_hdr")
    add_bullets(s15, 8.28, 1.96, 4.18, 3.80, [
        ("1. Partisi Kronologis Ketat:", "Tidak pernah mengacak urutan hari (random K-fold dilarang keras)."),
        ("2. Purge Gap = lookback + 1 hari:", "Pada 5-fold Purged Rolling-Origin CV, menyisipkan jeda lookback + 1 hari (buffer konservatif +1 memutus autokorelasi lag pertama)."),
        ("3. StandardScaler per Fold:", "Rata-rata & deviasi standar fitur hanya di-fit pada data latih fold/blok terkait."),
        ("4. Isolasi Evaluasi 2026:", "Optuna sama sekali tidak mengakses tahun 2024–2026 dalam pemilihan hyperparameter terbaik."),
    ], size=10.1, space_after=6.0, line_spacing=1.18, name="s15_right_bul")

    add_stage_takeaway(s15, "Purge gap (lookback + 1) dan fold-specific StandardScaler memastikan tidak ada satu pun informasi masa depan bocor saat CV maupun pelatihan akhir.")
    set_notes(s15, "Slide 15: Angka Tabel 3.3 sekarang 100% akurat (lookback 10-30, units 16-128, dropout 0.05-0.40, lr 3e-4..2e-3, batch 16/32/64).")

    # =========================================================================
    # SLIDE 16: BAB III (03) — ALUR 8 TAHAP (GAMBAR 3.1) & 34 UNIT TESTS
    # =========================================================================
    s16 = slides[15]
    add_standard_header_footer(
        s16, "03 / METODE PENELITIAN",
        "Alur 8 Tahapan (Gambar 3.1) & Verifikasi 34 Unit Test",
        "Prosedur komputasional terstruktur dari akuisisi hingga pelaporan, tervalidasi 100% melalui pytest.",
        16, bgs["content"], slides
    )
    add_sweeping_arcs(s16, 9.8, -2.5, 5.8, 165.0, -2.5, 3.8, 5.8, -15.0)
    add_sidebar_wheel_stage(s16, "CHAPTER 03", bab3_steps, 2, 2, 1100.0, 16)
    add_stage_cards_with_offcanvas_queue(s16, active_idx=2, queue_names=("!!stage_card_a", "!!stage_card_b", "!!stage_card_c"))

    add_text(s16, 3.80, 1.66, 3.45, 0.24, "GAMBAR 3.1  •  ALUR 8 TAHAPAN",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s16_left_hdr")
    add_glass_card(s16, 3.80, 1.94, 3.45, 3.76, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=96000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.8, rad_val=0.03, name="s16_img_bg")
    add_picture_fit(s16, G31_PATH, 3.85, 1.99, 3.35, 3.66, name="gambar_3_1_alur")

    add_text(s16, 7.45, 1.66, 5.00, 0.24, "PELATIHAN FINAL & 34 UNIT TEST (PYTEST)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="s16_right_hdr")
    add_bullets(s16, 7.45, 1.96, 5.00, 3.80, [
        ("Tahap 1–5 (Data → Optuna):", "Akuisisi 81 arsip → Audit A1 (2.464 hari) → 6 Fitur → Split → 50 Trial TPE + Feedback bila belum konvergen."),
        ("Tahap 6 (Train Pool 90%/10%):", "Fit akhir pada Train Pool (90% fit, 10% akhir early stopping kronologis) dengan 5 seed tetap & 4 baseline."),
        ("Tahap 7–8 (Uji & Pelaporan):", "Penyelarasan indeks prediksi (validate_prediction_alignment) → QLIKE, DM HAC lag 5, Bootstrap 10.000."),
        ("34 Unit Test Fisik di tests/:", "test_study2.py (15), test_s2_calendar.py (7), test_s2_split_scaler.py (6), test_s2_analyze.py (6) — 100% passed!"),
    ], size=10.1, space_after=5.5, line_spacing=1.18, name="s16_right_bul")

    add_stage_takeaway(s16, "Sebelum eksekusi eksperimen akhir, integritas kode, hash SHA-256 data, scaler, purge gap, & formula QLIKE telah diverifikasi lulus 34 unit test.")
    set_notes(s16, "Slide 16: Jelaskan 8 tahap Gambar 3.1 dan sebutkan secara fisik 4 file unit test (34 skenario) yang sudah 100% lulus pytest.")

    # =========================================================================
    # SLIDE 17: TABEL 3.6 JADWAL 16 MINGGU + VIDEO 1 CLOSING CAPSULE & Q&A
    # =========================================================================
    s17 = slides[16]
    add_standard_header_footer(
        s17, "03 / METODE PENELITIAN  •  PENUTUP",
        "Jadwal Penelitian (Tabel 3.6) & Penutup Seminar Proposal",
        "Matriks pelaksanaan 4 bulan (16 minggu) dan sesi tanya jawab bersama Bapak/Ibu Dosen Penguji.",
        17, bgs["hero"], slides
    )
    add_sweeping_arcs(s17, -2.5, -2.5, 6.0, 35.0, 9.5, 3.5, 6.2, 210.0)

    # Top Glass Card: Tabel 3.6 (8 stages across Bulan 1-4 / M1-M16)
    add_glass_card(s17, 0.70, 1.54, 11.93, 2.98, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_schedule")
    add_text(s17, 0.92, 1.62, 4.0, 0.24, "TABEL 3.6  •  JADWAL 16 MINGGU (BULAN 1–4)",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="sched_hdr")

    bar_x0 = 5.10
    bar_w_total = 7.25
    col_w = bar_w_total / 16.0
    for m in range(1, 17):
        add_text(s17, bar_x0 + (m - 1) * col_w, 1.62, col_w, 0.22, f"M{m}",
                 size=7.8, color=MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name=f"wk_lbl_{m}")

    # Exact 8 stages matching bab 1-3.docx Table 8 (Tabel 3.6)
    sched_rows = [
        ("1. Studi literatur & perumusan research gap", 1, 4, SILVER),
        ("2. Akuisisi 81 arsip & verifikasi hash SHA-256", 1, 4, SILVER),
        ("3. Rekayasa 6 fitur kausal & kalkulasi RV", 2, 7, GLACIER),
        ("4. Partisi data temporal & 4 model baseline", 5, 8, SILVER),
        ("5. Eksperimen HPO Optuna TPE & Purged CV", 6, 11, ICE),
        ("6. Pelatihan final 5-seed & evaluasi temporal 2026", 9, 12, GLACIER),
        ("7. Uji statistik Diebold–Mariano & Bootstrap", 11, 15, ICE),
        ("8. Penyusunan laporan & seminar proposal/skripsi", 12, 16, ICE),
    ]
    for idx, (lbl, st_m, en_m, col) in enumerate(sched_rows):
        ry = 1.90 + idx * 0.315
        add_text(s17, 0.92, ry, 4.10, 0.26, lbl, size=9.2, color=SILVER, font=FONT_BODY,
                 valign=MSO_ANCHOR.MIDDLE, name=f"sched_lbl_{idx}")
        add_glass_card(s17, bar_x0, ry + 0.05, bar_w_total, 0.16,
                       fill_hex="09101C", fill_alpha=76000, rim_hex="1E293B",
                       rim_alpha=35000, line_pt=0.5, rad_val=0.4, name=f"sched_trk_{idx}")
        bx = bar_x0 + (st_m - 1) * col_w
        bw = (en_m - st_m + 1) * col_w
        add_solid_bar(s17, bx, ry + 0.05, bw, 0.16, col, radius=True, rad_val=0.45, name=f"sched_bar_{idx}")

    # Bottom Cinematic Closing Pill Capsule returning to Sunflower UNISNU Emblem!
    add_glass_card(s17, 0.70, 4.68, 11.93, 2.08, fill_hex=GLASS_ICE_HEX, fill_alpha=78000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.0, radius=True, rad_val=0.45, name="!!cover_capsule")
    add_segmented_wheel(s17, cx=1.96, cy=5.72, outer_d=1.62, num_sectors=4,
                        active_idx=3, wheel_rot=1190.0, with_sunflower=True, with_logo=True)
    add_solid_bar(s17, 3.12, 4.92, 0.055, 1.56, ICE, radius=True, rad_val=0.4, name="!!accent_beam")

    add_text(s17, 3.36, 4.86, 5.80, 0.26, "FINAL SLIDE  •  TERIMA KASIH & Q&A",
             size=10, color=ICE, bold=True, font=FONT_MONO, name="close_tag")
    add_text(s17, 3.36, 5.14, 5.80, 0.50, "Terima Kasih & Sesi Tanya Jawab",
             size=23, color=WHITE, bold=True, font=FONT_TITLE, name="close_title")
    add_text(s17, 3.36, 5.68, 5.80, 0.88,
             "Mohon masukan, kritik konstruktif, dan arahan dari Bapak/Ibu Dosen Penguji dan Pembimbing guna menyempurnakan penelitian ke tahap Bab IV–V.",
             size=10.8, color=SILVER, font=FONT_BODY, line_spacing=1.24, name="close_msg")

    add_glass_card(s17, 9.36, 4.92, 2.98, 1.58, fill_hex=GLASS_FILL_HEX, fill_alpha=78000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.85, rad_val=0.10, name="close_id_bg")
    add_text(s17, 9.48, 5.02, 2.74, 1.38,
             "Zaini Leon Musthofa Kamal\nNIM. 231240001455\nTeknik Informatika UNISNU\nPembimbing:\nTeguh Tamrin, S.Kom., M.Kom.\nNIY. 4 761220 17 235",
             size=9.5, color=GLACIER, bold=True, font=FONT_BODY,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22, name="close_id_txt")

    set_notes(s17, "Penutup: Sajikan Jadwal 16 Minggu (Tabel 3.6 - 8 tahapan) dan buka sesi Tanya Jawab dengan penuh percaya diri.")

    os.makedirs(os.path.dirname(OUT_MAIN), exist_ok=True)
    os.makedirs(os.path.dirname(OUT_SEMPRO_DIR), exist_ok=True)
    prs.save(OUT_MAIN)
    inject_morph_xml(OUT_MAIN)
    print(f"OK: Video-Morph Obsidian Ice PPTX built -> {OUT_MAIN} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_deck()
