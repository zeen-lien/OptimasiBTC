"""
Generator Presentasi Seminar Proposal Skripsi (SEMPRO)
Tema: OBSIDIAN ICE GLASS v2 — Kinetic Cover, Crystal Facet Backdrops & Snappy Morph

Pembaruan v2:
- Background Obsidian Ice Glass berdimensi tinggi: faceted crystal shards, glacial aurora,
  lantai refleksi cermin perspektif (obsidian mirror stage), & micro-grid teknis.
- Slide 1 (Pre-Cover) & Slide 2 (Cover Identitas) dengan elemen kristal bergerak kontinu
  (Spin & Pulse via PowerPoint COM Emphasis) + kepak shard kaca pemanis yang me-Morph mulus.
- Objek Morph diperkaya lintas seluruh 17 slide (`!!unisnu_logo`, `!!ring_outer/mid/inner`,
  `!!crystal_diamond/star`, `!!shard_tl/br`, `!!accent_beam`, `!!bab1..3_card`, `!!progress_fill`).
- Animasi isi bebas efek lambat/"typing": Morph cepat 0.65s + FadedZoom/Fade simultan ~0.22s.
"""

import os
import math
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
BG_DIR = os.path.join(FIG_DIR, "_obsidian_ice_bgs_v2")

LOGO_PATH = os.path.join(FIG_DIR, "logo_unisnu.png")
G21_PATH = os.path.join(FIG_DIR, "gambar_2_1_arsitektur_lstm.png")
G22_PATH = os.path.join(FIG_DIR, "gambar_2_2_kerangka_pemikiran.jpg")
G31_PATH = os.path.join(FIG_DIR, "gambar_3_1_alur_tahapan.jpg")
F41_PATH = os.path.join(RES_FIG_DIR, "fig_4_1_log_rv_timeseries.png")

# --- OBSIDIAN ICE GLASS PALETTE ---
WHITE = RGBColor(248, 250, 252)         # #F8FAFC Primary Frost White
SILVER = RGBColor(203, 213, 225)        # #CBD5E1 Titanium Silver
GRAPHITE_TEXT = RGBColor(148, 163, 184) # #94A3B8 Cool Graphite Slate
MUTED = RGBColor(100, 116, 139)         # #64748B Muted Meta

ICE = RGBColor(125, 211, 252)           # #7DD3FC Primary Restrained Ice Blue
GLACIER = RGBColor(186, 230, 253)       # #BAE6FD Pale Glacier Highlight

GLASS_FILL_HEX = "0C1320"               # Deep obsidian smoked glass
GLASS_ALT_HEX = "111C2E"                # Elevated graphite mirror glass
GLASS_ICE_HEX = "0A1D2E"                # Subtle ice-tinted glass
GLASS_SHARD_HEX = "162840"              # Decorative luminous glass shard fill
GLASS_LIGHT_FRAME_HEX = "E2E8F0"        # Clean titanium frame for white-bg diagrams
RIM_SILVER_HEX = "4B5E78"               # Specular titanium hairline
RIM_ICE_HEX = "7DD3FC"                  # Ice-blue specular rim

FONT_TITLE = "Segoe UI Semibold"
FONT_BODY = "Segoe UI"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL_SLIDES = 17


def generate_obsidian_backdrops():
    """Generate 1920x1080 futuristic Obsidian Crystal + Liquid Mirror + Facet Shard canvases."""
    os.makedirs(BG_DIR, exist_ok=True)
    W, H = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H

    def make_canvas(blooms, shards, perspective_floor=True, grid_dots=True, variant_name="bg.jpg"):
        # Deep obsidian core (#04060B -> #0B1526) with subtle volumetric aurora wave
        wave = np.sin(nx * 2.6 + ny * 1.4) ** 2
        r = 4 + 8 * (1 - nx) * (1 - ny) + 5 * wave
        g = 6 + 14 * (1 - 0.55 * nx) * (1 - 0.65 * ny) + 8 * wave
        b = 11 + 26 * (1 - 0.45 * nx) * (1 - 0.40 * ny) + 14 * wave
        arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
        base = Image.fromarray(arr, mode="RGB").convert("RGBA")

        # 1) Volumetric Glacial Aurora Blooms
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for cx, cy, rad, col in blooms:
            gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
        glow = glow.filter(ImageFilter.GaussianBlur(radius=170))
        base = Image.alpha_composite(base, glow)

        # 2) Faceted Crystalline Glass Shards (translucent obsidian prisms in background)
        facets = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fd = ImageDraw.Draw(facets)
        for poly, fcol, ecol in shards:
            fd.polygon(poly, fill=fcol)
            fd.line(poly + [poly[0]], fill=ecol, width=2)
        facets = facets.filter(ImageFilter.GaussianBlur(radius=1))
        base = Image.alpha_composite(base, facets)

        # 3) Liquid-Mirror Sweeping Arcs & Specular Ribbons
        arcs = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ad = ImageDraw.Draw(arcs)
        ad.arc([-460, -480, 1120, 1220], start=285, end=80, fill=(125, 211, 252, 26), width=18)
        ad.arc([840, -340, 2400, 1340], start=110, end=250, fill=(148, 163, 184, 22), width=14)
        ad.arc([340, 620, 1580, 1660], start=195, end=345, fill=(125, 211, 252, 22), width=10)
        arcs = arcs.filter(ImageFilter.GaussianBlur(radius=6))
        base = Image.alpha_composite(base, arcs)

        # 4) Sharp Unblurred Specular Hairline Ribbons + Perspective Mirror Floor Grid
        crisp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(crisp)
        cd.arc([-460, -480, 1120, 1220], start=295, end=70, fill=(226, 232, 240, 52), width=1)
        cd.arc([840, -340, 2400, 1340], start=120, end=240, fill=(186, 230, 253, 44), width=1)

        if perspective_floor:
            horizon_y = H - 148
            # Glowing horizon specular line
            cd.line([(0, horizon_y), (W, horizon_y)], fill=(125, 211, 252, 36), width=1)
            # Converging perspective floor rays toward center vanishing point
            vp_x, vp_y = W // 2, horizon_y - 260
            for k in range(-9, 10):
                bx = W // 2 + k * 210
                # Clip line cleanly from horizon_y to H
                t = (horizon_y - vp_y) / (H - vp_y)
                hx = int(vp_x + t * (bx - vp_x))
                cd.line([(hx, horizon_y), (bx, H)], fill=(148, 163, 184, 22), width=1)
            # Horizontal perspective depth rungs
            for step_y in (horizon_y + 22, horizon_y + 52, horizon_y + 92):
                cd.line([(0, step_y), (W, step_y)], fill=(148, 163, 184, 16), width=1)

        if grid_dots:
            # Subtle futuristic micro-dot matrix on upper-right & lower-left corners
            for gx in range(1580, 1890, 26):
                for gy in range(44, 220, 26):
                    cd.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(186, 230, 253, 28))
            for gx in range(36, 320, 26):
                for gy in range(840, 960, 26):
                    cd.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(148, 163, 184, 22))

        base = Image.alpha_composite(base, crisp)

        out_path = os.path.join(BG_DIR, variant_name)
        base.convert("RGB").save(out_path, quality=95)
        return out_path

    hero_shards = [
        ([(0, 0), (540, 0), (210, 460), (0, 280)], (15, 28, 48, 65), (125, 211, 252, 42)),
        ([(1920, 0), (1440, 0), (1760, 520), (1920, 390)], (18, 32, 54, 58), (203, 213, 225, 38)),
        ([(160, 1080), (620, 740), (880, 1080)], (12, 22, 40, 50), (125, 211, 252, 30)),
        ([(1780, 1080), (1320, 760), (1120, 1080)], (14, 26, 46, 48), (203, 213, 225, 28)),
    ]
    portal_shards = [
        ([(0, 120), (420, 0), (580, 320), (120, 520)], (16, 30, 52, 55), (125, 211, 252, 38)),
        ([(1920, 180), (1500, 0), (1380, 340), (1800, 540)], (16, 30, 52, 52), (186, 230, 253, 35)),
        ([(580, 1080), (960, 680), (1340, 1080)], (12, 24, 42, 44), (125, 211, 252, 28)),
    ]
    content_shards_a = [
        ([(0, 0), (360, 0), (120, 300), (0, 180)], (14, 25, 44, 44), (125, 211, 252, 28)),
        ([(1920, 740), (1600, 1080), (1920, 1080)], (14, 25, 44, 44), (203, 213, 225, 26)),
    ]
    content_shards_b = [
        ([(1920, 0), (1560, 0), (1800, 300), (1920, 180)], (14, 25, 44, 44), (125, 211, 252, 28)),
        ([(0, 740), (320, 1080), (0, 1080)], (14, 25, 44, 44), (203, 213, 225, 26)),
    ]

    return {
        "hero": make_canvas([
            (960, 450, 440, (56, 189, 248, 52)),
            (360, 260, 360, (59, 130, 246, 34)),
            (1580, 780, 380, (148, 163, 184, 28)),
        ], hero_shards, perspective_floor=True, grid_dots=True, variant_name="bg_v2_hero.jpg"),
        "portal": make_canvas([
            (960, 500, 480, (125, 211, 252, 48)),
            (320, 780, 340, (59, 130, 246, 28)),
            (1600, 240, 340, (203, 213, 225, 24)),
        ], portal_shards, perspective_floor=True, grid_dots=True, variant_name="bg_v2_portal.jpg"),
        "a": make_canvas([
            (1640, 180, 380, (125, 211, 252, 30)),
            (240, 860, 360, (59, 130, 246, 22)),
        ], content_shards_a, perspective_floor=False, grid_dots=True, variant_name="bg_v2_a.jpg"),
        "b": make_canvas([
            (240, 200, 380, (148, 163, 184, 24)),
            (1640, 840, 380, (125, 211, 252, 30)),
        ], content_shards_b, perspective_floor=False, grid_dots=True, variant_name="bg_v2_b.jpg"),
    }


def apply_glass_style(shape, fill_hex=GLASS_FILL_HEX, fill_alpha=68000,
                      rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9):
    """Apply genuine OOXML translucent obsidian glass fill & frosted specular border."""
    spPr = shape._element.spPr
    NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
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

    ln = etree.SubElement(spPr, f"{{{NS_A}}}ln", w=str(int(line_pt * 12700)))
    lsf = etree.SubElement(ln, f"{{{NS_A}}}solidFill")
    lclr = etree.SubElement(lsf, f"{{{NS_A}}}srgbClr", val=rim_hex)
    etree.SubElement(lclr, f"{{{NS_A}}}alpha", val=str(rim_alpha))


def set_bg_image(slide, img_path):
    pic = slide.shapes.add_picture(img_path, Inches(0), Inches(0), SLIDE_W, SLIDE_H)
    pic.name = "!!bg_canvas"
    return pic


def add_glass_card(slide, x, y, w, h, fill_hex=GLASS_FILL_HEX, fill_alpha=68000,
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


def add_solid_bar(slide, x, y, w, h, fill_rgb, radius=False, rad_val=0.25, rot=0.0, name=None):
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
                  rim_hex=RIM_ICE_HEX, rim_alpha=45000, line_pt=1.1,
                  adj=None, rot=0.0, name=None):
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if adj is not None and len(shp.adjustments) > 0:
        shp.adjustments[0] = adj
    apply_glass_style(shp, fill_hex=fill_hex, fill_alpha=fill_alpha,
                      rim_hex=rim_hex, rim_alpha=rim_alpha, line_pt=line_pt)
    shp.rotation = rot
    if name:
        shp.name = name
    return shp


def add_picture_fit(slide, img_path, bx, by, bw, bh, name=None):
    """Insert picture proportionally scaled and centered within (bx, by, bw, bh)."""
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


def add_text(slide, x, y, w, h, text, size=13, color=SILVER, bold=False, italic=False,
             font=FONT_BODY, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.22, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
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


def add_bullets(slide, x, y, w, h, items, size=11.3, color=SILVER, accent_color=ICE,
                space_after=7, line_spacing=1.22, bullet_char="›", name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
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


def add_crystal_emblem(slide, cx, cy, outer_d, rot_deg, accent_alpha=58000, silver_alpha=44000, kinetic=False):
    """
    Multi-layered Morph-persistent crystal emblem (`!!ring_*`, `!!crystal_*`).
    Exact !!-prefixed names stay identical across Slides 1..17 so PowerPoint Morph
    glides & scales every ring seamlessly, while COM adds live Spin/Pulse on Slides 1-2.
    """
    # 1. Segmented outer octagon bezel
    add_geo_shape(
        slide, MSO_SHAPE.OCTAGON,
        cx - outer_d / 2, cy - outer_d / 2, outer_d, outer_d,
        fill_alpha=8000, fill_hex=GLASS_SHARD_HEX,
        rim_hex=RIM_ICE_HEX, rim_alpha=accent_alpha,
        line_pt=1.25, adj=0.22, rot=rot_deg, name="!!ring_outer"
    )
    # 2. Inner orbital circle
    mid_d = outer_d * 0.84
    add_geo_shape(
        slide, MSO_SHAPE.OVAL,
        cx - mid_d / 2, cy - mid_d / 2, mid_d, mid_d,
        fill_alpha=0, rim_hex="CBD5E1", rim_alpha=silver_alpha,
        line_pt=0.9, rot=-rot_deg * 0.75, name="!!ring_mid"
    )
    # 3. Inner hexagon
    inner_d = outer_d * 0.70
    add_geo_shape(
        slide, MSO_SHAPE.HEXAGON,
        cx - inner_d / 2, cy - inner_d / 2, inner_d, inner_d,
        fill_alpha=12000, fill_hex=GLASS_ICE_HEX,
        rim_hex=RIM_ICE_HEX, rim_alpha=int(accent_alpha * 0.75),
        line_pt=0.95, rot=rot_deg * 0.55, name="!!ring_inner"
    )
    # 4. Crisp rotated diamond bezel
    diamond_d = outer_d * 0.90
    add_geo_shape(
        slide, MSO_SHAPE.DIAMOND,
        cx - diamond_d / 2, cy - diamond_d / 2, diamond_d, diamond_d,
        fill_alpha=0, rim_hex="BAE6FD", rim_alpha=int(accent_alpha * 0.55),
        line_pt=0.85, rot=rot_deg * 0.8 + 18.0, name="!!crystal_diamond"
    )
    # 5. Center 4-point glacial starburst aura
    star_d = outer_d * 0.62
    add_geo_shape(
        slide, MSO_SHAPE.STAR_4_POINT,
        cx - star_d / 2, cy - star_d / 2, star_d, star_d,
        fill_alpha=18000, fill_hex=GLASS_ICE_HEX,
        rim_hex="BAE6FD", rim_alpha=int(accent_alpha * 0.75),
        line_pt=0.85, adj=0.16, rot=-rot_deg * 0.4, name="!!crystal_star"
    )


def add_ambient_shards(slide, variant_idx, rot_base=0.0):
    """
    Corner & margin floating Obsidian Ice crystal shards (`!!shard_*`) that smoothly
    glide, pivot, and resize via Morph across every slide without obstructing content!
    """
    positions = [
        # (x1, y1, w1, h1, r1,   x2, y2, w2, h2, r2)
        (0.18, 0.24, 0.52, 0.52, 22.0,   12.64, 6.68, 0.46, 0.46, 15.0),
        (12.66, 6.70, 0.48, 0.48, 48.0,  0.18, 6.72, 0.44, 0.44, -20.0),
        (0.22, 6.68, 0.42, 0.42, -32.0,  12.68, 0.20, 0.48, 0.48, 38.0),
    ]
    x1, y1, w1, h1, r1, x2, y2, w2, h2, r2 = positions[variant_idx % len(positions)]

    add_geo_shape(
        slide, MSO_SHAPE.DIAMOND, x1, y1, w1, h1,
        fill_alpha=24000, fill_hex=GLASS_SHARD_HEX,
        rim_hex=RIM_ICE_HEX, rim_alpha=42000, line_pt=0.85,
        rot=r1 + rot_base * 0.2, name="!!shard_tl"
    )
    add_geo_shape(
        slide, MSO_SHAPE.OCTAGON, x2, y2, w2, h2,
        fill_alpha=22000, fill_hex=GLASS_SHARD_HEX,
        rim_hex="CBD5E1", rim_alpha=36000, line_pt=0.85,
        adj=0.25, rot=r2 - rot_base * 0.2, name="!!shard_br"
    )


def add_obsidian_chrome(slide, chapter_tag, title, subtitle, slide_num, bg_path,
                        rot_deg=0.0, logo_in_corner=True):
    """Standard Obsidian Ice Glass header, rotating corner crystal emblem, shards & Morph progress."""
    set_bg_image(slide, bg_path)
    add_ambient_shards(slide, slide_num, rot_base=rot_deg)

    # Top thin Ice-Blue hairline divider
    add_solid_bar(slide, 0.70, 0.42, 11.93, 0.015, RGBColor(42, 58, 82), name="!!top_hairline")

    # Left chapter kicker + right section label (both instant Morph-stable names `!!kicker_txt`)
    add_text(slide, 0.70, 0.50, 5.4, 0.28, chapter_tag.upper(),
             size=10.5, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(slide, 7.60, 0.50, 4.10, 0.28, "SEMINAR PROPOSAL SKRIPSI",
             size=9.5, color=MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!header_meta")

    # Persistent rotating crystal emblem miniature in top-right (smooth Morph rotation per slide!)
    add_crystal_emblem(slide, cx=12.38, cy=0.86, outer_d=0.68, rot_deg=rot_deg,
                       accent_alpha=50000, silver_alpha=38000, kinetic=False)

    if logo_in_corner:
        add_picture_fit(slide, LOGO_PATH, 12.16, 0.64, 0.44, 0.44, name="!!unisnu_logo")

    # Slide Title + concise subtitle (kept Morph-immediate via `!!`? Better: crisp fast Fade/Zoom!)
    add_text(slide, 0.70, 0.80, 11.1, 0.48, title, size=24, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_text(slide, 0.70, 1.26, 11.1, 0.34, subtitle, size=12, color=GRAPHITE_TEXT, font=FONT_BODY, name="slide_sub")

    # Footer separator & Obsidian Ice footer text + Morph progress bar + slide count
    add_glass_card(slide, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    prog_w = max(0.55, 11.93 * (slide_num / TOTAL_SLIDES))
    add_solid_bar(slide, 0.70, 6.94, prog_w, 0.032, ICE, radius=False, name="!!progress_fill")

    add_text(slide, 0.70, 7.03, 7.6, 0.28,
             "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.8, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(slide, 10.60, 7.03, 2.03, 0.28,
             f"{slide_num:02d} / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")


def add_key_takeaway(slide, takeaway_text, y=5.96, h=0.82):
    """Obsidian Ice spec bottom KEY TAKEAWAY translucent glass box with Morph accent beam."""
    add_glass_card(slide, 0.70, y, 11.93, h, fill_hex=GLASS_ICE_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.9, rad_val=0.14, name="!!takeaway_box")
    add_solid_bar(slide, 0.70, y + 0.14, 0.058, h - 0.28, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(slide, 0.94, y + 0.10, 11.4, 0.24, "KEY TAKEAWAY",
             size=9.5, color=ICE, bold=True, font=FONT_MONO, name="takeaway_hdr")
    add_text(slide, 0.94, y + 0.34, 11.4, h - 0.40, takeaway_text,
             size=11.5, color=WHITE, bold=False, font=FONT_BODY, line_spacing=1.18, name="takeaway_body")


def set_notes(slide, notes_text):
    slide.notes_slide.notes_text_frame.text = notes_text


def add_chapter_dock(slide, active_chap):
    """Persistent `!!bab1_card`..`!!bab3_card` dock pills in top-right when inside a Section Gate."""
    dock_specs = [
        (1, "01", "BAB I — PENDAHULUAN"),
        (2, "02", "BAB II — LANDASAN TEORI"),
        (3, "03", "BAB III — METODE PENELITIAN"),
    ]
    dock_x_positions = [9.55, 11.12]
    dock_idx = 0
    for chap_num, short_code, _ in dock_specs:
        if chap_num == active_chap:
            continue
        dx = dock_x_positions[dock_idx]
        dock_idx += 1
        add_glass_card(
            slide, dx, 0.54, 1.48, 0.46,
            fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
            rim_hex=RIM_SILVER_HEX, rim_alpha=38000, line_pt=0.85, rad_val=0.22,
            name=f"!!bab{chap_num}_card"
        )
        add_text(slide, dx + 0.08, 0.59, 1.32, 0.36, f"CHAPTER {short_code}",
                 size=9.0, color=GRAPHITE_TEXT, bold=True, font=FONT_MONO,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="!!dock_lbl_" + short_code)


def inject_morph_xml(pptx_path):
    """Inject snappy 0.65s native PowerPoint Morph (`p159:morph option="byObject"`) on slides 2..N."""
    tmp_path = pptx_path + ".morph_tmp"
    NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
    NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
    NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

    with zipfile.ZipFile(pptx_path, "r") as zin, zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zout:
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
                                            attrib={f"{{{NS_P14}}}dur": "650", "spd": "fast"},
                                            nsmap={"p14": NS_P14})
                    etree.SubElement(tr_c, f"{{{NS_P159}}}morph", option="byObject")

                    fb = etree.SubElement(ac, f"{{{NS_MC}}}Fallback")
                    tr_f = etree.SubElement(fb, f"{{{NS_P}}}transition", attrib={"spd": "fast"})
                    etree.SubElement(tr_f, f"{{{NS_P}}}fade")

                    timing = root.find(f"{{{NS_P}}}timing")
                    if timing is not None:
                        root.insert(list(root).index(timing), ac)
                    else:
                        root.append(ac)
                    data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
            zout.writestr(item, data)
    os.replace(tmp_path, pptx_path)


def build_deck():
    bgs = generate_obsidian_backdrops()
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: KINETIC PRE-COVER — LOGO UNISNU + LIVE SPINNING CRYSTAL PORTAL
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg_image(s1, bgs["hero"])

    # Corner & wing crystalline Morph shards (beveled diamonds & frosted pillars)
    add_geo_shape(s1, MSO_SHAPE.DIAMOND, 1.05, 1.35, 0.92, 0.92, fill_alpha=30000,
                  fill_hex=GLASS_SHARD_HEX, rim_hex=RIM_ICE_HEX, rim_alpha=50000, line_pt=0.95,
                  rot=15.0, name="!!shard_tl")
    add_geo_shape(s1, MSO_SHAPE.OCTAGON, 11.35, 5.05, 0.92, 0.92, fill_alpha=28000,
                  fill_hex=GLASS_SHARD_HEX, rim_hex="CBD5E1", rim_alpha=46000, line_pt=0.95,
                  adj=0.25, rot=-18.0, name="!!shard_br")

    # Symmetric glowing obsidian-ice wing blades flanking the portal (Morph seamlessly into Slide 2 Hero Card & left bar!)
    add_glass_card(s1, 1.55, 3.09, 2.38, 0.065, fill_hex="94A3B8", fill_alpha=45000,
                   rim_hex="CBD5E1", rim_alpha=55000, line_pt=0.7, radius=True, rad_val=0.5, name="!!hero_frame")
    add_solid_bar(s1, 9.40, 3.09, 2.38, 0.065, ICE, radius=True, rad_val=0.5, name="!!accent_beam")

    # Centered Live-Spinning Crystal Portal (outer octagon + dashed mid circle + inner hex + starburst)
    add_crystal_emblem(s1, cx=6.666, cy=3.12, outer_d=4.15, rot_deg=0.0,
                       accent_alpha=62000, silver_alpha=46000, kinetic=True)

    # Central Obsidian Mirror Disc housing UNISNU Emblem
    add_glass_card(s1, 5.516, 1.97, 2.30, 2.30, fill_hex=GLASS_FILL_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=56000, line_pt=1.1, radius=True, rad_val=0.5, name="!!logo_disc")
    add_picture_fit(s1, LOGO_PATH, 5.796, 2.25, 1.74, 1.74, name="!!unisnu_logo")

    # Frosted Identity Pill beneath crystal portal
    add_glass_card(s1, 3.25, 5.42, 6.833, 0.96, fill_hex=GLASS_ALT_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=44000, line_pt=0.9, rad_val=0.18, name="!!takeaway_box")
    add_text(s1, 3.35, 5.50, 6.633, 0.36,
             "UNIVERSITAS ISLAM NAHDLATUL ULAMA (UNISNU) JEPARA",
             size=13.5, color=ICE, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="!!kicker_tag")
    add_text(s1, 3.35, 5.88, 6.633, 0.36,
             "TEKNIK INFORMATIKA  •  FAKULTAS SAINS & TEKNOLOGI  •  SEMINAR PROPOSAL",
             size=10.8, color=WHITE, bold=False, font=FONT_BODY, align=PP_ALIGN.CENTER, name="slide_sub")

    add_glass_card(s1, 3.966, 6.94, 5.40, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s1, 3.966, 6.94, 1.80, 0.032, ICE, radius=True, rad_val=0.5, name="!!progress_fill")
    set_notes(s1, "Pre-Cover kinetik: cincin kristal dan shard kaca berputar halus secara live di sekitar Logo UNISNU sebelum melakukan Morph cepat ke Cover Identitas (Slide 2).")

    # =========================================================================
    # SLIDE 2: COVER IDENTITAS SKRIPSI (DRAMATIC MORPH + KINETIC RINGS)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg_image(s2, bgs["hero"])

    # Corner crystal shards glide outward cleanly from Slide 1
    add_geo_shape(s2, MSO_SHAPE.DIAMOND, 0.24, 0.32, 0.56, 0.56, fill_alpha=28000,
                  fill_hex=GLASS_SHARD_HEX, rim_hex=RIM_ICE_HEX, rim_alpha=46000, line_pt=0.9,
                  rot=45.0, name="!!shard_tl")
    add_geo_shape(s2, MSO_SHAPE.OCTAGON, 12.52, 6.62, 0.56, 0.56, fill_alpha=26000,
                  fill_hex=GLASS_SHARD_HEX, rim_hex="CBD5E1", rim_alpha=42000, line_pt=0.9,
                  adj=0.25, rot=32.0, name="!!shard_br")

    # Crystal wheel & UNISNU emblem glide smoothly to the left focal zone and rotate +45° while keeping live spin!
    add_crystal_emblem(s2, cx=2.36, cy=3.52, outer_d=3.20, rot_deg=45.0,
                       accent_alpha=56000, silver_alpha=42000, kinetic=True)
    add_glass_card(s2, 1.41, 2.57, 1.90, 1.90, fill_hex=GLASS_FILL_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.0, radius=True, rad_val=0.5, name="!!logo_disc")
    add_picture_fit(s2, LOGO_PATH, 1.63, 2.79, 1.46, 1.46, name="!!unisnu_logo")

    add_text(s2, 0.80, 5.26, 3.12, 0.64,
             "PROGRAM STUDI TEKNIK INFORMATIKA\nFAKULTAS SAINS & TEKNOLOGI",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, line_spacing=1.35)

    # !!hero_frame Morphs from left wing pill into the Hero Obsidian Glass Cover Card!
    add_glass_card(s2, 4.45, 0.82, 8.18, 5.82, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=46000, line_pt=1.0, rad_val=0.035, name="!!hero_frame")
    # !!accent_beam Morphs from right wing bar into left glowing Ice Blue edge bar!
    add_solid_bar(s2, 4.45, 1.38, 0.065, 2.90, ICE, radius=True, rad_val=0.4, name="!!accent_beam")

    add_text(s2, 4.85, 1.06, 4.8, 0.28, "SEMINAR PROPOSAL SKRIPSI  •  BAB I – III",
             size=10.5, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s2, 10.60, 1.06, 1.70, 0.28, "OBSIDIAN ICE",
             size=9.5, color=MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!header_meta")

    add_text(s2, 4.85, 1.46, 7.45, 1.90,
             "Prediksi Realized Volatility Bitcoin Menggunakan Long Short-Term Memory dengan Optimasi Hyperparameter Bayesian Tree-Structured Parzen Estimator (TPE) Berbasis Loss Function QLIKE",
             size=21, color=WHITE, bold=True, font=FONT_TITLE, line_spacing=1.24, name="slide_title")
    add_text(s2, 4.85, 3.45, 7.45, 0.34,
             "Precision. Statistical Rigor. Zero Data Leakage.",
             size=12, color=GLACIER, italic=True, font=FONT_BODY, name="slide_sub")

    add_glass_card(s2, 4.85, 4.02, 7.38, 1.38, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=38000, line_pt=0.85, rad_val=0.08, name="!!takeaway_box")
    add_text(s2, 5.10, 4.18, 3.55, 1.08,
             "PENYUSUN\nZaini Leon Musthofa Kamal\nNIM. 231240001455",
             size=12, color=WHITE, bold=True, font=FONT_BODY, line_spacing=1.32)
    add_text(s2, 8.80, 4.18, 3.25, 1.08,
             "DOSEN PEMBIMBING\nTeguh Tamrin, S.Kom., M.Kom.\nNIDN. 0613068401",
             size=12, color=SILVER, bold=False, font=FONT_BODY, line_spacing=1.32)

    pills = ["2.464 Hari (81 Arsip)", "50 Trial Optuna TPE", "5 Seed Independen", "QLIKE Asymmetric Loss"]
    for i, label in enumerate(pills):
        px = 4.85 + i * 1.87
        add_glass_card(s2, px, 5.64, 1.76, 0.56, fill_hex=GLASS_ICE_HEX, fill_alpha=74000,
                       rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.85, rad_val=0.18)
        add_text(s2, px + 0.06, 5.70, 1.64, 0.44, label,
                 size=9.5, color=GLACIER, bold=True, font=FONT_BODY,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_glass_card(s2, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s2, 0.70, 6.94, 11.93 * (2 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s2, 0.70, 7.03, 7.6, 0.28, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.8, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s2, 10.60, 7.03, 2.03, 0.28, f"02 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    set_notes(s2, "Salam pembuka: perkenalkan nama, NIM, pembimbing Bapak Teguh Tamrin, dan judul lengkap penelitian.")

    # =========================================================================
    # SLIDE 3: PORTAL KAROSEL / DAFTAR ISI (3 KARTU BAB YANG AKAN MORPH)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg_image(s3, bgs["portal"])
    add_ambient_shards(s3, 3, rot_base=90.0)

    add_solid_bar(s3, 0.70, 0.42, 11.93, 0.015, RGBColor(42, 58, 82), name="!!top_hairline")
    add_crystal_emblem(s3, cx=12.38, cy=0.86, outer_d=0.68, rot_deg=90.0,
                       accent_alpha=54000, silver_alpha=40000, kinetic=False)
    add_picture_fit(s3, LOGO_PATH, 12.16, 0.64, 0.44, 0.44, name="!!unisnu_logo")

    add_text(s3, 0.70, 0.50, 6.0, 0.28, "NAVIGATION HUB  •  PETA PEMBAHASAN",
             size=10.5, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s3, 7.60, 0.50, 4.10, 0.28, "SEMINAR PROPOSAL SKRIPSI",
             size=9.5, color=MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!header_meta")
    add_text(s3, 0.70, 0.80, 10.8, 0.48, "Struktur Paparan Seminar Proposal (BAB I – BAB III)",
             size=24, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_text(s3, 0.70, 1.26, 10.8, 0.34,
             "Setiap kartu bab berfungsi sebagai portal interaktif yang akan mengembang mulus ke fokus materi masing-masing.",
             size=12, color=GRAPHITE_TEXT, font=FONT_BODY, name="slide_sub")

    portal_cards = [
        ("!!bab1_card", 0.70, "CHAPTER 01", "PENDAHULUAN",
         "• Mengapa volatilitas harian Bitcoin krusial.\n• Celah optimasi manual hyperparameter.\n• 3 Rumusan Masalah & 3 Tujuan terukur.\n• 4 Batasan eksperimen yang dikunci.",
         "Slide 04 – 06"),
        ("!!bab2_card", 4.78, "CHAPTER 02", "LANDASAN TEORI",
         "• Tinjauan kritis 13 studi terdahulu.\n• Formulasi Log-RV 24-bar & loss QLIKE.\n• Arsitektur LSTM & 4 model pembanding.\n• Kerangka pemikiran & Hipotesis H0 / H1.",
         "Slide 07 – 12"),
        ("!!bab3_card", 8.86, "CHAPTER 03", "METODE PENELITIAN",
         "• 81 arsip data BTC/USDT (2.464 hari).\n• 6 fitur kausal & partisi kronologis 3-blok.\n• Optuna TPE 50 trial + 3 lapis anti-leakage.\n• Alur Dual-Loop, 34 unit test & Jadwal.",
         "Slide 13 – 17"),
    ]
    for cname, cx, ch_tag, ch_title, ch_desc, ch_range in portal_cards:
        add_glass_card(s3, cx, 1.94, 3.77, 3.80, fill_hex=GLASS_FILL_HEX, fill_alpha=74000,
                       rim_hex=RIM_ICE_HEX if cname == "!!bab1_card" else RIM_SILVER_HEX,
                       rim_alpha=50000 if cname == "!!bab1_card" else 40000,
                       line_pt=1.1 if cname == "!!bab1_card" else 0.9, rad_val=0.05, name=cname)
        add_text(s3, cx + 0.28, 2.20, 2.2, 0.26, ch_tag, size=10.5, color=ICE, bold=True, font=FONT_MONO)
        add_text(s3, cx + 2.35, 2.20, 1.14, 0.26, ch_range, size=9.5, color=MUTED, bold=True,
                 font=FONT_MONO, align=PP_ALIGN.RIGHT)
        add_solid_bar(s3, cx + 0.28, 2.54, 1.35, 0.032, ICE, radius=True, rad_val=0.5)
        add_text(s3, cx + 0.28, 2.72, 3.21, 0.42, ch_title, size=17.5, color=WHITE, bold=True, font=FONT_TITLE)
        add_text(s3, cx + 0.28, 3.22, 3.21, 2.25, ch_desc, size=11.8, color=SILVER,
                 font=FONT_BODY, line_spacing=1.35)

    add_key_takeaway(s3, "Alur presentasi dirancang berurutan: urgensi masalah (BAB I), dasar matematis QLIKE & pemodelan LSTM (BAB II), hingga desain eksperimen anti-leakage (BAB III).")
    add_glass_card(s3, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s3, 0.70, 6.94, 11.93 * (3 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s3, 0.70, 7.03, 7.6, 0.28, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.8, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s3, 10.60, 7.03, 2.03, 0.28, f"03 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    set_notes(s3, "Jelaskan struktur paparan secara ringkas menjadi tiga bagian utama sebelum masuk ke Gerbang BAB I.")

    # =========================================================================
    # SLIDE 4: GERBANG TRANSISI BAB I (MORPH EXPAND !!bab1_card)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg_image(s4, bgs["portal"])
    add_ambient_shards(s4, 4, rot_base=135.0)
    add_chapter_dock(s4, active_chap=1)

    add_crystal_emblem(s4, cx=2.15, cy=3.70, outer_d=2.75, rot_deg=135.0,
                       accent_alpha=56000, silver_alpha=42000, kinetic=False)
    add_picture_fit(s4, LOGO_PATH, 1.50, 3.05, 1.30, 1.30, name="!!unisnu_logo")

    add_glass_card(s4, 3.85, 1.65, 8.78, 4.45, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.1, rad_val=0.04, name="!!bab1_card")
    add_solid_bar(s4, 3.85, 2.08, 0.065, 3.55, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s4, 4.35, 2.05, 5.0, 0.30, "CHAPTER 01  •  SECTION GATE",
             size=11, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s4, 4.35, 2.45, 7.80, 0.65, "PENDAHULUAN",
             size=34, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_solid_bar(s4, 4.35, 3.18, 2.40, 0.04, ICE, radius=True, rad_val=0.5)
    add_text(s4, 4.35, 3.45, 7.80, 1.30,
             "Mengapa volatilitas Bitcoin membutuhkan pendekatan deep learning berbasis optimasi otomatis (Bayesian TPE) dan fungsi evaluasi QLIKE—serta rumusan, tujuan, dan batasan penelitian.",
             size=14, color=SILVER, font=FONT_BODY, line_spacing=1.36, name="slide_sub")
    add_text(s4, 4.35, 5.05, 7.80, 0.45,
             "Slide 05: Latar Belakang & Dinamika Log-RV   |   Slide 06: Rumusan Masalah, Tujuan & Batasan",
             size=10.5, color=GLACIER, bold=True, font=FONT_MONO)

    add_glass_card(s4, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s4, 0.70, 6.94, 11.93 * (4 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s4, 0.70, 7.03, 7.6, 0.28, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.8, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s4, 10.60, 7.03, 2.03, 0.28, f"04 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    set_notes(s4, "Gerbang masuk BAB I: kartu BAB I melebar ke tengah sementara BAB II dan III berpindah rapi ke dock kanan atas.")

    # =========================================================================
    # SLIDE 5: BAB I — LATAR BELAKANG & KONTEKS PASAR
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s5, "01 / PENDAHULUAN",
                        "Latar Belakang & Kompleksitas Volatilitas Bitcoin",
                        "Dinamika pasar kripto 24/7 menuntut prediksi varians yang adaptif terhadap lonjakan ekstrem dan bebas bias skala.",
                        5, bgs["a"], rot_deg=170.0)

    add_glass_card(s5, 0.70, 1.72, 6.35, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s5, 0.94, 1.88, 5.85, 0.28, "DINAMIKA REALIZED VOLATILITY HARIAN (LOG-RV)",
             size=10, color=ICE, bold=True, font=FONT_MONO)
    add_glass_card(s5, 0.92, 2.22, 5.91, 2.75, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=95000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=36000, line_pt=0.8, rad_val=0.03)
    add_picture_fit(s5, F41_PATH, 0.98, 2.28, 5.79, 2.63, name="fig_4_1_plot")
    add_text(s5, 0.94, 5.06, 5.85, 0.56,
             "Visualisasi deret waktu Log-RV Bitcoin menunjukkan klaster volatilitas tajam serta pergeseran rezim antara periode tenang, DEV (2020–2023), VAL (2024–2025), dan evaluasi 2026.",
             size=10.4, color=SILVER, font=FONT_BODY, line_spacing=1.20)

    add_glass_card(s5, 7.28, 1.72, 5.35, 1.92, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s5, 7.52, 1.88, 4.85, 0.28, "MENGAPA MODEL KLASIK KURANG ADAPTIF",
             size=10, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s5, 7.52, 2.20, 4.85, 1.36, [
        ("Pasar 24/7 Non-Stasioner:", "Lonjakan volatilitas (volatility clustering) dan ekor tebal memicu reaksi non-linier yang sulit ditangkap asumsi linier ARIMA/GARCH maupun OLS HAR-RV."),
        ("Ketimpangan Loss MSE:", "MSE simetris rentan didominasi lonjakan besar sehingga berisiko mengabaikan akurasi rasio proporsional varians."),
    ], size=10.6, space_after=4, line_spacing=1.18)

    add_glass_card(s5, 7.28, 3.82, 5.35, 1.92, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.9, rad_val=0.04, name="!!card_right_bot")
    add_text(s5, 7.52, 3.98, 4.85, 0.28, "CELAH HYPERPARAMETER & REPRODUCIBILITY",
             size=10, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s5, 7.52, 4.30, 4.85, 1.36, [
        ("Ketidakstabilan LSTM Manual:", "Pemilihan lookback, jumlah unit tersembunyi, dropout, dan learning rate secara ad-hoc (untuned) mudah mengalami overfitting atau gagal konvergen."),
        ("Solusi Terstruktur:", "Diperlukan pencarian Bayesian (Optuna TPE) di dalam kerangka anti-leakage kronologis + pelatihan berorientasi QLIKE."),
    ], size=10.6, space_after=4, line_spacing=1.18)

    add_key_takeaway(s5, "Bitcoin memiliki rezim volatilitas tinggi dan non-stasioner; mengawinkan arsitektur LSTM dengan Bayesian TPE + QLIKE menjadi landasan utama peningkatan akurasi peramalan varians.")
    set_notes(s5, "Tekankan dua hal utama di Slide 5: regime shift tajam pada grafik Log-RV dan kelemahan model klasik serta LSTM untuned tanpa optimasi Bayesian + QLIKE.")

    # =========================================================================
    # SLIDE 6: BAB I — RUMUSAN MASALAH, TUJUAN & BATASAN
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s6, "01 / PENDAHULUAN",
                        "Rumusan Masalah, Tujuan & Batasan Penelitian",
                        "Tiga pertanyaan inti penelitian yang dijawab secara langsung oleh protokol eksperimen terkunci.",
                        6, bgs["b"], rot_deg=205.0)

    add_glass_card(s6, 0.70, 1.72, 6.20, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s6, 0.94, 1.90, 5.72, 0.28, "RUMUSAN MASALAH & TUJUAN PENELITIAN",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s6, 0.94, 2.26, 5.72, 3.35, [
        ("RM 1 — Implementasi & Konfigurasi:", "Bagaimana merancang pipeline peramalan Log-RV Bitcoin berbasis LSTM dengan optimasi Bayesian TPE serta loss QLIKE secara kronologis tanpa data leakage?"),
        ("RM 2 — Efektivitas vs Pembanding:", "Apakah LSTM-Optuna (QLIKE) mengungguli LSTM untuned serta model baseline (Persistence, HAR-RV, GARCH(1,1)) pada periode validasi dan evaluasi temporal?"),
        ("RM 3 — Signifikansi Statistik:", "Apakah keunggulan prediksi tersebut signifikan secara statistik berdasarkan uji Diebold–Mariano satu sisi dan Moving-Block Bootstrap 95% CI?"),
        ("Tujuan Sejalan:", "Membangun sistem tervalidasi anti-leakage sekaligus menguji signifikansi performa antar 5 seed pelatihan independen."),
    ], size=11.3, space_after=8)

    add_glass_card(s6, 7.12, 1.72, 5.51, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s6, 7.36, 1.90, 5.03, 0.28, "BATASAN PENELITIAN (TERKUNCI SEBELUM UJI)",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s6, 7.36, 2.26, 5.03, 3.35, [
        ("1. Objek & Frekuensi:", "Spot Bitcoin (BTC/USDT) Binance per jam yang diagregasi menjadi Log Realized Volatility harian (15 Sep 2019 s.d. 30 Sep 2026; 2.464 hari efektif)."),
        ("2. Fitur Kausal Terbatas:", "Murni 6 fitur deret waktu historis tanpa data eksternal (berita, on-chain, order book), dengan target t+1 diprediksi hingga waktu t."),
        ("3. Pemisahan Periode:", "Search hanya di DEV (2020–2023), evaluasi utama di VAL (2024–2025), serta evaluasi temporal lanjutan 2026 (273 hari) — dicatat jujur sebagai evaluasi temporal."),
        ("4. Ruang Model:", "Hanya LSTM (untuned vs Optuna TPE) dan 3 pembanding standar ekonometrika pada satu aset."),
    ], size=11.3, space_after=8)

    add_key_takeaway(s6, "Ketiga rumusan masalah diarahkan ke pengujian objektif: arsitektur teroptimasi tidak dinilai dari satu kali run, melainkan dari konsistensi 5 seed dan uji signifikansi Diebold–Mariano & Bootstrap.")
    set_notes(s6, "Bacakan poin RM 1-3 dan jelaskan 4 batasan penelitian secara tegas, termasuk penegasan bahwa 2026 adalah evaluasi temporal lanjutan.")

    # =========================================================================
    # SLIDE 7: GERBANG TRANSISI BAB II (MORPH EXPAND !!bab2_card)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg_image(s7, bgs["portal"])
    add_ambient_shards(s7, 7, rot_base=245.0)
    add_chapter_dock(s7, active_chap=2)

    add_crystal_emblem(s7, cx=2.15, cy=3.70, outer_d=2.75, rot_deg=245.0,
                       accent_alpha=56000, silver_alpha=42000, kinetic=False)
    add_picture_fit(s7, LOGO_PATH, 1.50, 3.05, 1.30, 1.30, name="!!unisnu_logo")

    add_glass_card(s7, 3.85, 1.65, 8.78, 4.45, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.1, rad_val=0.04, name="!!bab2_card")
    add_solid_bar(s7, 3.85, 2.08, 0.065, 3.55, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s7, 4.35, 2.05, 5.2, 0.30, "CHAPTER 02  •  SECTION GATE",
             size=11, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s7, 4.35, 2.45, 7.80, 0.65, "LANDASAN TEORI",
             size=34, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_solid_bar(s7, 4.35, 3.18, 2.40, 0.04, ICE, radius=True, rad_val=0.5)
    add_text(s7, 4.35, 3.45, 7.80, 1.30,
             "Tinjauan 13 penelitian terdahulu, formulasi matematis Log-RV & QLIKE, mekanisme gerbang LSTM, empat model pembanding, kerangka pemikiran, dan hipotesis statistik terukur.",
             size=14, color=SILVER, font=FONT_BODY, line_spacing=1.36, name="slide_sub")
    add_text(s7, 4.35, 5.05, 7.80, 0.45,
             "Slide 08: Kebaruan   |   09: RV & QLIKE   |   10: LSTM   |   11: Kerangka   |   12: Hipotesis",
             size=10.5, color=GLACIER, bold=True, font=FONT_MONO)

    add_glass_card(s7, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s7, 0.70, 6.94, 11.93 * (7 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s7, 0.70, 7.03, 7.6, 0.28, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.8, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s7, 10.60, 7.03, 2.03, 0.28, f"07 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    set_notes(s7, "Masuk ke Gerbang BAB II Landasan Teori: kartu BAB II kini mengambil alih fokus tengah melalui transisi Morph.")

    # =========================================================================
    # SLIDE 8: BAB II — KEBARUAN & POSISI PENELITIAN (13 STUDI)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s8, "02 / LANDASAN TEORI",
                        "Tinjauan Kritis 13 Studi Terdahulu & Kebaruan",
                        "Memetakan kesenjangan metodologis literatur volatilitas kripto dan menempatkan kontribusi spesifik skripsi ini.",
                        8, bgs["a"], rot_deg=280.0)

    add_glass_card(s8, 0.70, 1.72, 5.75, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s8, 0.94, 1.90, 5.25, 0.28, "CELAH PADA 13 STUDI TERDAHULU",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s8, 0.94, 2.26, 5.25, 3.35, [
        ("Optimasi Belum Sistematis:", "Banyak riset deep learning memakai parameter default/grid sempit atau belum memisahkan CV dari evaluasi penuh."),
        ("Risiko Kebocoran Data (Leakage):", "Normalisasi global (StandardScaler fit pada keseluruhan dataset) atau tanpa gap jendela waktu kerap melebih-lebihkan akurasi."),
        ("Ketergantungan Loss MSE/MAE:", "Sebagian besar studi harga/volatilitas belum melatih model secara langsung terhadap QLIKE yang konsisten secara ekonometrik."),
        ("Pelaporan Single-Seed:", "Evaluasi tunggal tanpa multi-seed dan tanpa uji DM + Block Bootstrap rentan terhadap variasi inisialisasi bobot acak."),
    ], size=11.2, space_after=7)

    add_glass_card(s8, 6.68, 1.72, 5.95, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s8, 6.92, 1.90, 5.45, 0.28, "4 KONTRIBUSI KEBARUAN PENELITIAN INI",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s8, 6.92, 2.26, 5.45, 3.35, [
        ("1. Protokol 3-Lapis Anti-Leakage:", "Pemisahan DEV/VAL/2026 ketat, TimeSeriesSplit dengan gap lookback + 1, serta scaler di-fit eksklusif di train tiap fold."),
        ("2. Optimasi Optuna TPE + QLIKE:", "50 trial pencarian Bayesian terstruktur (dengan MedianPruner) yang langsung meminimalkan loss QLIKE di fase training dan CV."),
        ("3. Pembanding Adil Lintas Paradigma:", "Menyandingkan LSTM-Optuna dengan LSTM Untuned serta HAR-RV, GARCH(1,1), dan Persistence dalam satu grid penanggalan identik."),
        ("4. Verifikasi Statistik Multi-Seed:", "Seluruh kesimpulan dievaluasi pada 5 seed independen plus uji DM (HAC Newey–West) & 10.000 Moving-Block Bootstrap."),
    ], size=11.2, space_after=7)

    add_key_takeaway(s8, "Kebaruan skripsi ini terletak pada integrasi menyeluruh: bukan sekadar mengganti model, tetapi menggabungkan optimasi TPE, QLIKE, proteksi leakage, dan pembuktian statistik 5 seed.")
    set_notes(s8, "Rangkum pembeda penelitian ini terhadap 13 studi sebelumnya: fokus pada anti-leakage (gap lookback+1, fold scaler), QLIKE di training, dan uji multi-seed.")

    # =========================================================================
    # SLIDE 9: BAB II — FORMULASI REALIZED VOLATILITY & LOSS QLIKE
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s9, "02 / LANDASAN TEORI",
                        "Formulasi Realized Volatility & Fungsi Loss QLIKE",
                        "Dasar matematis konstruksi target varians harian dari bar per jam serta alasan pemilihan QLIKE.",
                        9, bgs["b"], rot_deg=315.0)

    add_glass_card(s9, 0.70, 1.72, 5.85, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s9, 0.94, 1.90, 5.35, 0.28, "REALIZED VOLATILITY HARIAN & ATURAN BAR",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s9, 0.94, 2.26, 5.35, 3.35, [
        ("Return Intraday per Jam:", "Dihitung secara konsisten dari harga open hingga close tiap bar 1 jam: r(t,j) = ln(Close / Open) sebanyak N bar dalam 1 hari UTC."),
        ("Agregasi Varians & Log-RV:", "RV(t) = Σ r(t,j)² (dengan lantai numerik ε = 10⁻¹⁰), lalu ditransformasikan menjadi y(t) = ln(RV(t)) agar distribusi lebih mendekati normal."),
        ("Filter Kualitas Historis & Ketat:", "Hari dengan < 20 bar didrop (tercatat 1 hari anomali Amandemen A1: 19 Feb 2020), dan periode 2024–2026 mewajibkan tepat 24 bar penuh."),
    ], size=11.2, space_after=8)

    add_glass_card(s9, 6.78, 1.72, 5.85, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s9, 7.02, 1.90, 5.35, 0.28, "MENGAPA QLIKE LOSS (ASYMMETRIC METRIC)",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)

    add_glass_card(s9, 7.02, 2.26, 5.37, 0.72, fill_hex=GLASS_ICE_HEX, fill_alpha=78000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=44000, line_pt=0.9, rad_val=0.14)
    add_text(s9, 7.08, 2.34, 5.25, 0.56,
             "QLIKE(σ², σ_pred²) = (σ² / σ_pred²) − ln(σ² / σ_pred²) − 1",
             size=10.6, color=GLACIER, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_bullets(s9, 7.02, 3.14, 5.35, 2.45, [
        ("Skala Rasio Bebas Besaran:", "Berdasarkan Patton (2011), QLIKE adalah loss function robust yang tidak bias terhadap proksi volatilitas maupun perubahan besaran absolut."),
        ("Penalti Asimetris Risiko:", "Prediksi varians terlalu rendah (under-prediction saat lonjakan pasar) dikenai penalti sangat berat karena merugikan manajemen risiko."),
        ("Stabilitas Pelatihan:", "Output model di domain log diklip aman pada [-25, 10] dan dikonversi via exp() ke varians σ_pred² sebelum evaluasi QLIKE."),
    ], size=11.0, space_after=7)

    add_key_takeaway(s9, "Dengan QLIKE, model tidak sekadar mengejar selisih kuadrat absolut seperti MSE, tetapi dioptimalkan langsung untuk keakuratan proporsi risiko relatif (σ² / σ_pred²) dengan proteksi anti-eksplosi [-25, 10].")
    set_notes(s9, "Jelaskan rumus QLIKE dan mengapa under-prediction varians jauh lebih berbahaya dalam manajemen risiko kripto. Sebutkan juga aturan < 20 bar (19 Feb 2020) dan 24-bar strict 2024-2026.")

    # =========================================================================
    # SLIDE 10: BAB II — ARSITEKTUR LSTM & MODEL PEMBANDING
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s10, "02 / LANDASAN TEORI",
                        "Arsitektur Sel LSTM & Empat Pembanding Eksperimen",
                        "Mekanisme memori jangka panjang gerbang LSTM dibandingkan secara adil terhadap 4 benchmark terstandar.",
                        10, bgs["a"], rot_deg=350.0)

    add_glass_card(s10, 0.70, 1.72, 6.20, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s10, 0.94, 1.88, 5.72, 0.28, "GAMBAR 2.1  •  ARSITEKTUR SEL LSTM & GERBANG",
             size=10, color=ICE, bold=True, font=FONT_MONO)
    add_glass_card(s10, 0.92, 2.22, 5.76, 2.66, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=95000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.8, rad_val=0.03)
    add_picture_fit(s10, G21_PATH, 0.98, 2.28, 5.64, 2.54, name="gambar_2_1_lstm")
    add_text(s10, 0.94, 4.98, 5.72, 0.68,
             "Tiga gerbang utama (Forget, Input, Output) mengatur Cell State C(t) sehingga ketergantungan volatilitas lintas horizon tetap terjaga tanpa hilangnya gradien pada sekuens panjang.",
             size=10.5, color=SILVER, font=FONT_BODY, line_spacing=1.22)

    add_glass_card(s10, 7.12, 1.72, 5.51, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s10, 7.36, 1.90, 5.03, 0.28, "EMPAT PEMBANDING PADA GRID TANGGAL IDENTIK",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s10, 7.36, 2.26, 5.03, 3.35, [
        ("1. Persistence (Naive RW):", "Baseline dasar yang memproyeksikan Log-RV besok sama persis dengan Log-RV hari ini (benchmark minimum)."),
        ("2. HAR-RV (Corsi, 2009 - OLS):", "Regresi multiskala komponen volatilitas harian (t), rata-rata mingguan (5 hari), dan bulanan (22 hari)."),
        ("3. GARCH(1,1):", "Model parametrik volatilitas bersyarat klasik dari return harian yang diskalakan ke domain Log-RV."),
        ("4. LSTM Untuned (Baseline DL):", "Konfigurasi baku tanpa TPE: lookback=20, hidden_size=64, 1 layer, dropout=0,1, lr=10⁻³, batch=32 (5 seed sama)."),
    ], size=11.2, space_after=8)

    add_key_takeaway(s10, "Komparasi terhadap Persistence, HAR-RV, GARCH(1,1), dan LSTM Untuned membuktikan apakah optimasi Bayesian TPE benar-benar memberikan nilai tambah dibandingkan arsitektur standar dan ekonometrika.")
    set_notes(s10, "Jelaskan singkat ketiga gerbang LSTM pada Gambar 2.1, lalu uraikan fungsi 4 model pembanding.")

    # =========================================================================
    # SLIDE 11: BAB II — KERANGKA PEMIKIRAN PENELITIAN
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s11, "02 / LANDASAN TEORI",
                        "Kerangka Pemikiran Penelitian",
                        "Alur logis dari identifikasi masalah pasar kripto hingga validasi statistik keunggulan model.",
                        11, bgs["b"], rot_deg=385.0)

    add_glass_card(s11, 0.70, 1.72, 4.45, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s11, 0.92, 1.86, 4.00, 0.26, "GAMBAR 2.2  •  KERANGKA PEMIKIRAN",
             size=9.8, color=ICE, bold=True, font=FONT_MONO)
    add_glass_card(s11, 0.92, 2.18, 4.00, 3.40, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=96000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.8, rad_val=0.03)
    add_picture_fit(s11, G22_PATH, 0.98, 2.24, 3.88, 3.28, name="gambar_2_2_kerangka")

    reasoning = [
        ("01 • AKAR MASALAH & CELAH RISET",
         "Volatilitas Bitcoin non-stasioner & berklaster; model linier kaku, sementara LSTM manual tidak konsisten dan rentan leakage serta tidak selaras dengan metrik risiko asimetris."),
        ("02 • INTERVENSI SOLUSI TERINTEGRASI",
         "Membentuk 6 fitur kausal harian + Optuna Bayesian TPE (50 trial) di DEV + pelatihan QLIKE + pengaman 3 lapis anti-leakage + mekanisme evaluasi Dual-Loop."),
        ("03 • HASIL YANG DIHARAPKAN & VALIDASI",
         "Memperoleh model LSTM-Optuna terbaik tervalidasi pada 5 seed dan teruji signifikan (DM p < 0,05 & Bootstrap CI 95%) terhadap seluruh baseline pembanding."),
    ]
    for i, (r_head, r_body) in enumerate(reasoning):
        ry = 1.72 + i * 1.38
        add_glass_card(s11, 5.40, ry, 7.23, 1.24,
                       fill_hex=GLASS_ALT_HEX if i == 1 else GLASS_FILL_HEX,
                       fill_alpha=74000,
                       rim_hex=RIM_ICE_HEX if i == 1 else RIM_SILVER_HEX,
                       rim_alpha=42000, line_pt=0.9, rad_val=0.05)
        add_solid_bar(s11, 5.40, ry + 0.18, 0.05, 0.88, ICE if i == 1 else SILVER, radius=True, rad_val=0.4)
        add_text(s11, 5.66, ry + 0.14, 6.75, 0.26, r_head, size=10.5, color=ICE, bold=True, font=FONT_MONO)
        add_text(s11, 5.66, ry + 0.44, 6.75, 0.72, r_body, size=11.4, color=SILVER, font=FONT_BODY, line_spacing=1.22)

    add_key_takeaway(s11, "Kerangka pemikiran ini memastikan setiap pilihan teknis—mulai fitur, loss QLIKE, hingga hyperparameter search—selalu terhubung ke satu tujuan: akurasi risiko yang valid secara ilmiah.")
    set_notes(s11, "Gunakan Slide 11 sebagai jembatan konseptual dari teori (BAB II) ke eksekusi metodologi (BAB III).")

    # =========================================================================
    # SLIDE 12: BAB II — HIPOTESIS & SYARAT PEMBUKTIAN
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s12, "02 / LANDASAN TEORI",
                        "Hipotesis Penelitian & Kriteria Pengujian Statistik",
                        "Rumusan H0 dan H1 beserta protokol uji Diebold–Mariano & Bootstrap sebelum eksperimen berjalan.",
                        12, bgs["a"], rot_deg=420.0)

    add_glass_card(s12, 0.70, 1.72, 6.00, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s12, 0.94, 1.90, 5.52, 0.28, "PERUMUSAN HIPOTESIS STATISTIK",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s12, 0.94, 2.28, 5.52, 3.30, [
        ("H0 (Hipotesis Nol):", "Tidak terdapat perbedaan nilai QLIKE yang signifikan antara prediksi LSTM-Optuna dibandingkan LSTM Untuned maupun baseline ekonometrika (Persistence, HAR-RV, GARCH(1,1))."),
        ("H1 (Hipotesis Alternatif):", "Model LSTM teroptimasi Optuna TPE menghasilkan rata-rata loss QLIKE yang lebih rendah secara signifikan dibanding model pembanding."),
        ("Arah Pengujian Satu Sisi:", "Uji satu sisi (α = 0,05) menguji langsung Δ_t = QLIKE_baseline(t) − QLIKE_LSTM-Optuna(t) > 0."),
    ], size=11.3, space_after=9)

    add_glass_card(s12, 6.94, 1.72, 5.69, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s12, 7.18, 1.90, 5.21, 0.28, "SYARAT KEBERHASILAN & PROTOKOL 5-SEED",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s12, 7.18, 2.28, 5.21, 3.30, [
        ("1. Diebold–Mariano (DM) Test:", "Uji satu sisi menggunakan varian Newey–West HAC lag = 5 guna mengantisipasi autokorelasi galat deret waktu."),
        ("2. Moving-Block Bootstrap:", "Resampling blok sepanjang 20 hari × 10.000 replikasi untuk memastikan batas bawah 95% CI selisih QLIKE tetap berada di atas 0."),
        ("3. Konsistensi Multi-Seed:", "Evaluasi dijalankan di 5 seed tetap (42, 123, 2024, 7, 99) sehingga kesimpulan bebas dari kebetulan inisialisasi bobot."),
        ("4. Metrik Pelengkap:", "MAE dan RMSE Log-RV turut dilaporkan berdampingan pada seluruh baseline."),
    ], size=11.1, space_after=8)

    add_key_takeaway(s12, "H0 hanya ditolak apabila rata-rata QLIKE turun secara konsisten di seluruh 5 seed DAN lolos uji DM HAC (lag=5, p < 0,05) serta interval kepercayaan 95% Moving-Block Bootstrap.")
    set_notes(s12, "Tekankan kriteria penerimaan H1 sudah dikunci ketat: p < 0.05 via DM HAC lag 5 dan 95% CI Block Bootstrap (20 hari x 10.000 reps).")

    # =========================================================================
    # SLIDE 13: GERBANG TRANSISI BAB III (MORPH EXPAND !!bab3_card)
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    set_bg_image(s13, bgs["portal"])
    add_ambient_shards(s13, 13, rot_base=465.0)
    add_chapter_dock(s13, active_chap=3)

    add_crystal_emblem(s13, cx=2.15, cy=3.70, outer_d=2.75, rot_deg=465.0,
                       accent_alpha=56000, silver_alpha=42000, kinetic=False)
    add_picture_fit(s13, LOGO_PATH, 1.50, 3.05, 1.30, 1.30, name="!!unisnu_logo")

    add_glass_card(s13, 3.85, 1.65, 8.78, 4.45, fill_hex=GLASS_ALT_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.1, rad_val=0.04, name="!!bab3_card")
    add_solid_bar(s13, 3.85, 2.08, 0.065, 3.55, ICE, radius=True, rad_val=0.4, name="!!accent_beam")
    add_text(s13, 4.35, 2.05, 5.2, 0.30, "CHAPTER 03  •  SECTION GATE",
             size=11, color=ICE, bold=True, font=FONT_MONO, name="!!kicker_tag")
    add_text(s13, 4.35, 2.45, 7.80, 0.65, "METODE PENELITIAN",
             size=34, color=WHITE, bold=True, font=FONT_TITLE, name="slide_title")
    add_solid_bar(s13, 4.35, 3.18, 2.40, 0.04, ICE, radius=True, rad_val=0.5)
    add_text(s13, 4.35, 3.45, 7.80, 1.30,
             "Rancangan teknis terperinci: akuisisi 81 arsip data BTC/USDT, 6 fitur kausal, partisi 3-blok, ruang pencarian Optuna TPE anti-leakage, alur eksperimen, 34 unit test, hingga jadwal 16 minggu.",
             size=14, color=SILVER, font=FONT_BODY, line_spacing=1.36, name="slide_sub")
    add_text(s13, 4.35, 5.05, 7.80, 0.45,
             "Slide 14: Data & Fitur  |  15: Optuna  |  16: Alur & Tests  |  17: Jadwal & Q&A",
             size=10.3, color=GLACIER, bold=True, font=FONT_MONO)

    add_glass_card(s13, 0.70, 6.94, 11.93, 0.032, fill_hex="1E293B", fill_alpha=90000,
                   rim_hex="334155", rim_alpha=0, line_pt=0, radius=False, name="!!progress_track")
    add_solid_bar(s13, 0.70, 6.94, 11.93 * (13 / TOTAL_SLIDES), 0.032, ICE, radius=False, name="!!progress_fill")
    add_text(s13, 0.70, 7.03, 7.6, 0.28, "OBSIDIAN ICE GLASS  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.8, color=MUTED, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s13, 10.60, 7.03, 2.03, 0.28, f"13 / {TOTAL_SLIDES:02d}",
             size=9.5, color=SILVER, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    set_notes(s13, "Masuk Gerbang BAB III Metode Penelitian — tunjukkan kekuatan teknis & kesiapan implementasi.")

    # =========================================================================
    # SLIDE 14: BAB III — DATASET, 6 FITUR KAUSAL & PARTISI WAKTU
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s14, "03 / METODE PENELITIAN",
                        "Dataset 81 Arsip, 6 Fitur Kausal & Partisi Kronologis",
                        "Menjamin tidak ada satu pun informasi masa depan yang bocor saat membentuk fitur maupun membagi periode uji.",
                        14, bgs["b"], rot_deg=500.0)

    add_glass_card(s14, 0.70, 1.72, 6.00, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s14, 0.94, 1.90, 5.52, 0.28, "AKUISISI DATA & 6 FITUR KAUSAL HARIAN",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s14, 0.94, 2.26, 5.52, 3.35, [
        ("Sumber Data Resmi:", "81 arsip zip kluster 1-jam spot BTC/USDT Binance Data Vision (15 Sep 2019 – 30 Sep 2026) → 2.464 hari efektif."),
        ("6 Fitur Input (Berbasis Waktu ≤ t):",
         "1) log_rv  •  2) log_range (ln High/Low + ε)  •  3) log_volume (ln(1+Vol))  •  4) log_absret  •  5) rv_mean_5 (5-hari)  •  6) rv_mean_22 (22-hari)."),
        ("Target Kausal t+1:", "Jendela input [t − L + 1 .. t] memprediksi Log-RV esok hari y(t+1), selaras pada grid indeks yang sama untuk semua model."),
    ], size=11.2, space_after=8)

    add_glass_card(s14, 6.94, 1.72, 5.69, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s14, 7.18, 1.90, 5.21, 0.28, "PARTISI KRONOLOGIS 3-BLOK TERPISAH",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s14, 7.18, 2.26, 5.21, 3.35, [
        ("Blok 1 — DEV (2020–2023):", "Eksklusif untuk Optuna TPE & TimeSeriesSplit 5-fold CV; periode warm-up Sep–Des 2019 menyediakan sejarah lookback."),
        ("Blok 2 — VAL Utama (2024–2025):", "Evaluasi performa utama yang benar-benar belum tersentuh tuning; model akhir dilatih hingga akhir DEV lalu diuji langsung di VAL."),
        ("Blok 3 — Evaluasi Temporal (2026):", "273 hari (Jan–Sep 2026) menggunakan train pool ≤ 2025-12-31. Dicatat transparan sebagai evaluasi temporal lanjutan (bukan pure unseen external holdout)."),
    ], size=11.1, space_after=8)

    add_key_takeaway(s14, "Ke-6 fitur hanya memakai observasi hingga hari t, sementara partisi kronologis memisahkan tegas fase pencarian (DEV), validasi utama (VAL), dan evaluasi temporal 2026.")
    set_notes(s14, "Sebutkan tepat 6 nama fitur (log_rv, log_range, log_volume, log_absret, rv_mean_5, rv_mean_22) dan jelaskan pembagian 3 blok waktu secara jujur.")

    # =========================================================================
    # SLIDE 15: BAB III — OPTUNA TPE & 3 LAPISAN ANTI-LEAKAGE
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s15, "03 / METODE PENELITIAN",
                        "Ruang Pencarian Optuna TPE & 3 Lapisan Anti-Leakage",
                        "Kombinasi hyperparameter dioptimalkan pada CV bertempo dengan pemisah gap dan penskalaan lokal per fold.",
                        15, bgs["a"], rot_deg=535.0)

    add_glass_card(s15, 0.70, 1.72, 5.85, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s15, 0.94, 1.90, 5.35, 0.28, "RUANG PENCARIAN BAYESIAN OPTUNA TPE",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s15, 0.94, 2.26, 5.35, 3.35, [
        ("Sampler & Pruner:", "50 trial TPESampler (seed=42) dengan MedianPruner (10 startup trials, warmup 2 fold) untuk memangkas konfigurasi lemah secara efisien."),
        ("lookback & Kapasitas:", "lookback ∈ {7..60} (step 7) dan hidden_size ∈ {16, 32, 48, 64, 96, 128} dengan num_layers ∈ {1, 2}."),
        ("Regularisasi & Pelatihan:", "dropout ∈ [0,0; 0,4] (step 0,1; otomatis 0 jika 1 layer), learning_rate log-uniform [10⁻⁴, 5×10⁻³], batch_size ∈ {32, 64, 128} (maks 100 epoch, patience 10)."),
    ], size=11.1, space_after=8)

    add_glass_card(s15, 6.78, 1.72, 5.85, 4.02, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s15, 7.02, 1.90, 5.35, 0.28, "3 LAPISAN PROTEKSI ANTI-DATA LEAKAGE",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s15, 7.02, 2.26, 5.35, 3.35, [
        ("Lapis 1 — Gap TimeSeriesSplit:", "CV 5-fold di DEV menerapkan gap = lookback + 1 (terkunci aman melebihi syarat minimal lookback) agar sekuens input fold val tidak tumpang tindih dengan target train."),
        ("Lapis 2 — StandardScaler per Fold:", "Rata-rata dan simpangan baku fitur di-fit hanya pada irisan train tiap fold (dan tiap blok train model akhir), tidak pernah ke seluruh data."),
        ("Lapis 3 — Isolasi Tuning & Seed:", "Optuna sama sekali tidak melihat VAL maupun 2026; pemilihan arsitektur dikunci di DEV sebelum 5 seed evaluasi dijalankan."),
    ], size=11.1, space_after=8)

    add_key_takeaway(s15, "Penerapan gap lookback + 1 di TimeSeriesSplit serta isolasi scaler per fold mencegah kebocoran informasi masa depan sehingga hasil validasi benar-benar merepresentasikan generalisasi nyata.")
    set_notes(s15, "Jelaskan parameter spesifik Optuna TPE (50 trial, MedianPruner) dan 3 lapis anti-leakage, termasuk klarifikasi implementasi gap = lookback + 1.")

    # =========================================================================
    # SLIDE 16: BAB III — ALUR EKSPERIMEN, DUAL-LOOP & 34 UNIT TESTS
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s16, "03 / METODE PENELITIAN",
                        "Alur Tahapan Komputasi, Kendali & Verifikasi Kode",
                        "Eksekusi eksperimen terjaga otomatis melalui mekanisme Dual-Loop serta lolos verifikasi unit test sebelum pelatihan.",
                        16, bgs["b"], rot_deg=570.0)

    add_glass_card(s16, 0.70, 1.72, 4.45, 4.02, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s16, 0.92, 1.86, 4.00, 0.26, "GAMBAR 3.1  •  ALUR TAHAPAN PENELITIAN",
             size=9.8, color=ICE, bold=True, font=FONT_MONO)
    add_glass_card(s16, 0.92, 2.18, 4.00, 3.40, fill_hex=GLASS_LIGHT_FRAME_HEX, fill_alpha=96000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=38000, line_pt=0.8, rad_val=0.03)
    add_picture_fit(s16, G31_PATH, 0.98, 2.24, 3.88, 3.28, name="gambar_3_1_alur")

    add_glass_card(s16, 5.40, 1.72, 7.23, 1.92, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=40000, line_pt=0.9, rad_val=0.04, name="!!card_right_top")
    add_text(s16, 5.66, 1.88, 6.75, 0.28, "KENDALI DUAL-LOOP & PELATIHAN KRONOLOGIS",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s16, 5.66, 2.22, 6.75, 1.32, [
        ("Early Stopping Kronologis:", "Pelatihan akhir membagi train secara berurutan (90% fit / 10% early stopping, patience 10) dengan gradien terklip 1,0 — tanpa random shuffle."),
        ("Self-Loop vs Rollback:", "Kendali lokal memperbaiki divergensi bobot dalam trial; Rollback mengulang evaluasi secara terstruktur apabila validasi penyelarasan indeks gagal."),
    ], size=11.0, space_after=6)

    add_glass_card(s16, 5.40, 3.82, 7.23, 1.92, fill_hex=GLASS_ALT_HEX, fill_alpha=74000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_right_bot")
    add_text(s16, 5.66, 3.98, 6.75, 0.28, "KESIAPAN KODE & REPRODUKSIBILITAS (PYTEST)",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_bullets(s16, 5.66, 4.32, 6.75, 1.32, [
        ("34 Automated Unit Tests Lulus:", "Mencakup verifikasi kelengkapan 2.464 hari kalender, isolasi gap & scaler per fold, akurasi formula QLIKE, serta DM/Bootstrap (pytest: 34 passed)."),
        ("Penyelarasan Prediksi Ketat:", "validate_prediction_alignment() menjamin tanggal evaluasi ke-5 model identik 100% sebelum uji statistik dilakukan."),
    ], size=11.0, space_after=6)

    add_key_takeaway(s16, "Seluruh infrastruktur kode—dari ekstraksi 81 arsip, proteksi anti-leakage, hingga uji statistik—telah diverifikasi lulus 34 unit test sebelum eksperimen penuh dijalankan.")
    set_notes(s16, "Tunjukkan kesiapan implementasi: modul kode sudah dibangun dan lulus 34 unit test pytest sebelum pelatihan final.")

    # =========================================================================
    # SLIDE 17: JADWAL 16 MINGGU (TABEL 3.6) + PENUTUP Q&A OBSIDIAN ICE
    # =========================================================================
    s17 = prs.slides.add_slide(blank)
    add_obsidian_chrome(s17, "03 / METODE PENELITIAN  •  PENUTUP",
                        "Jadwal Pelaksanaan 16 Minggu & Penutup Seminar Proposal",
                        "Rencana eksekusi terjadwal selama 4 bulan hingga finalisasi naskah BAB IV–V dan siap ujian akhir.",
                        17, bgs["hero"], rot_deg=630.0)

    add_glass_card(s17, 0.70, 1.72, 11.93, 2.78, fill_hex=GLASS_FILL_HEX, fill_alpha=72000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.04, name="!!card_left")
    add_text(s17, 0.94, 1.84, 3.60, 0.26, "TABEL 3.6  •  JADWAL (M1–M16)",
             size=10, color=ICE, bold=True, font=FONT_MONO)

    bar_x0 = 4.65
    bar_w_total = 7.65
    col_w = bar_w_total / 16.0
    for m in range(1, 17):
        add_text(s17, bar_x0 + (m - 1) * col_w, 1.84, col_w, 0.24, f"M{m}",
                 size=8.2, color=MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER)

    schedule_rows = [
        ("1. Akuisisi 81 Arsip & Konstruksi 6 Fitur", 1, 3, SILVER),
        ("2. Verifikasi Unit Test & Baseline Klasik", 3, 5, SILVER),
        ("3. Optimasi Optuna TPE (50 Trial di DEV)", 5, 9, ICE),
        ("4. Pelatihan Multi-Seed (5 Seed) & Uji DM/BS", 9, 13, GLACIER),
        ("5. Penyusunan BAB IV–V & Finalisasi Naskah", 12, 16, ICE),
    ]
    for idx, (label, start_m, end_m, bar_col) in enumerate(schedule_rows):
        ry = 2.16 + idx * 0.44
        add_text(s17, 0.94, ry, 3.60, 0.34, label, size=10.5, color=SILVER, font=FONT_BODY,
                 valign=MSO_ANCHOR.MIDDLE)
        add_glass_card(s17, bar_x0, ry + 0.06, bar_w_total, 0.22,
                       fill_hex="0A101A", fill_alpha=74000, rim_hex="1E293B",
                       rim_alpha=36000, line_pt=0.6, rad_val=0.4)
        bx = bar_x0 + (start_m - 1) * col_w
        bw = (end_m - start_m + 1) * col_w
        add_solid_bar(s17, bx, ry + 0.06, bw, 0.22, bar_col, radius=True, rad_val=0.45)

    add_glass_card(s17, 0.70, 4.66, 11.93, 2.08, fill_hex=GLASS_ICE_HEX, fill_alpha=76000,
                   rim_hex=RIM_ICE_HEX, rim_alpha=48000, line_pt=1.0, rad_val=0.05, name="!!takeaway_box")
    add_solid_bar(s17, 0.70, 4.92, 0.06, 1.56, ICE, radius=True, rad_val=0.4, name="!!accent_beam")

    add_text(s17, 1.05, 4.86, 8.20, 0.30, "FINAL SLIDE  •  TERIMA KASIH",
             size=10.5, color=ICE, bold=True, font=FONT_MONO)
    add_text(s17, 1.05, 5.18, 8.20, 0.56, "Terima Kasih & Sesi Tanya Jawab (Q&A)",
             size=24, color=WHITE, bold=True, font=FONT_TITLE)
    add_text(s17, 1.05, 5.78, 8.20, 0.72,
             "Mohon arahan, kritik konstruktif, dan saran dari Bapak/Ibu Dosen Penguji serta Pembimbing untuk menyempurnakan implementasi eksperimen menuju tahap akhir.",
             size=11.5, color=SILVER, font=FONT_BODY, line_spacing=1.28)

    add_glass_card(s17, 9.48, 4.88, 2.88, 1.64, fill_hex=GLASS_FILL_HEX, fill_alpha=76000,
                   rim_hex=RIM_SILVER_HEX, rim_alpha=40000, line_pt=0.85, rad_val=0.08)
    add_text(s17, 9.64, 5.02, 2.56, 1.36,
             "Zaini Leon Musthofa Kamal\nNIM. 231240001455\nTeknik Informatika\nUNISNU Jepara",
             size=11, color=GLACIER, bold=True, font=FONT_BODY,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    set_notes(s17, "Tutup presentasi dengan membacakan target jadwal 16 minggu secara ringkas, ucapkan terima kasih kepada penguji & pembimbing, lalu buka sesi tanya jawab.")

    prs.save(OUT_PPTX)
    inject_morph_xml(OUT_PPTX)
    print(f"OK: Obsidian Ice Glass v2 PPTX saved with snappy Morph XML -> {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_deck()
