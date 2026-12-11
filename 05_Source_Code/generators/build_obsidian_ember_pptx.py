"""
Generator Presentasi Seminar Proposal Skripsi (SEMPRO)
Edisi: ROYAL OXBLOOD / MERAH HATI × CHAMPAGNE GOLD — 20-Slide Editorial Bento & Morph Master

Desain & Palet Baru (Deep Merah Hati & Kontras Harmonis):
1. Palet Utama: Deep Merah Hati / Royal Oxblood Velvet (#110308 -> #2B0713),
   Smoked Burgundy Glass (#1E0811 / #2A0C18), Pure Cream Ivory (#FFFCF9),
   Warm Platinum (#ECE0E2), Champagne Gold (#F5C451 / #FDE08D), & Crisp Coral-Rose (#FB7185).
2. Fix Animasi Orbital UNISNU:
   - Menggunakan GroupShape simetris 180 derajat yang memuat lingkaran penuh + 2 segmen arc berhadapan,
     sehingga saat PowerPoint melakukan Spin (360° / -360°), rotasinya berputar TEPAT DI PUSAT (cx, cy)
     mengelilingi logo UNISNU tanpa pernah melintasi logo!
3. Zero Clutter & Konsistensi 20 Slide:
   - 6 variasi layout editorial (Hero Capsule, Hub Bento, Section Gate + Roadmap, Chart Spotlight,
     Hexagon Morph Queue BAB II, Feature Grid, Proportional Split Timeline, 4-Shield Anti-Leakage Flow,
     Alur/34 Tests, & Solid Gantt + Closing Capsule).
   - Substansi 100% sinkron dengan `03_Naskah_Skripsi/study2/file final/bab 1-3.docx`.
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
OUT_MAIN = os.path.join(ROOT, "03_Naskah_Skripsi", "study2", "PRESENTASI_SEMPRO_ZAINI_LEON_EMBER_FINAL.pptx")
OUT_COPY = os.path.join(ROOT, "SEMPRO_PPT_ZAINI", "PRESENTASI_SEMPRO_ZAINI_LEON_EMBER_FINAL.pptx")
BG_DIR = os.path.join(os.path.dirname(__file__), "_oxblood_bgs")

LOGO_PATH = os.path.join(FIG_DIR, "logo_unisnu.png")
G21_PATH = os.path.join(FIG_DIR, "gambar_2_1_arsitektur_lstm.jpg")
G22_PATH = os.path.join(FIG_DIR, "gambar_2_2_kerangka_pemikiran.jpg")
G31_PATH = os.path.join(FIG_DIR, "gambar_3_1_alur_tahapan.jpg")
F41_PATH = os.path.join(RES_FIG_DIR, "fig_4_1_log_rv_timeseries.png")

# --- PURE DARK CRIMSON RED × BRUSHED TITANIUM × CHAMPAGNE GOLD PALETTE ---
IVORY = RGBColor(255, 255, 255)         # #FFFFFF Crisp Pure White Headlines
PLATINUM = RGBColor(228, 228, 231)      # #E4E4E7 Brushed Titanium Body Text
ROSE_MUTED = RGBColor(180, 180, 189)    # #B4B4BD Neutral Brushed Silver Subtitles
META_WINE = RGBColor(142, 142, 152)     # #8E8E98 Clean Steel Footer Metadata

GOLD = RGBColor(245, 158, 11)           # #F59E0B Royal Amber Gold Accent
GOLD_LIGHT = RGBColor(252, 211, 77)     # #FCD34D Luminous Champagne Gold
CORAL_ROSE = RGBColor(239, 68, 68)      # #EF4444 Vivid Scarlet Red Accent (zero pink!)
CRIMSON_ROYAL = RGBColor(185, 28, 28)   # #B91C1C Deep True Crimson Red

CARD_DARK_HEX = "1A0406"                # Deepest Obsidian-Crimson Glass
CARD_ELEV_HEX = "290609"                # Elevated Dark Crimson Card
CARD_GOLD_HEX = "291906"                # Sculpted Champagne-Gold Dark Glass
CARD_RUBY_HEX = "42080D"                # Rich True Dark Crimson Raised Card
LIGHT_MAT_HEX = "F9F6F5"                # Crisp Ceramic Frame for diagrams
RIM_WINE_HEX = "7F1D1D"                 # Metallic Dark Red Rim
RIM_GOLD_HEX = "F59E0B"                 # Specular Champagne Gold Rim
RIM_ROSE_HEX = "EF4444"                 # Specular Scarlet Red Rim

GRAD_MAP = {
    "1A0406": ("260609", "0D0203"),
    "290609": ("38080C", "140305"),
    "291906": ("3A2308", "140B02"),
    "42080D": ("5A0B12", "1E0306"),
    "F9F6F5": ("FFFFFF", "E9E2E2"),
    "260608": ("33080B", "140304"),
}

FONT_TITLE = "Segoe UI Semibold"
FONT_BODY = "Segoe UI"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL_SLIDES = 20

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"


def generate_backdrops():
    """Render 3 volumetric 1920x1080 Dark Crimson Red satin studio backdrops (zero purple/pink!)."""
    os.makedirs(BG_DIR, exist_ok=True)
    W, H = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H

    def make_crimson_studio(blooms, streaks, grid_dots=True, floor_fade=True, name="bg.jpg"):
        # Pure Dark Crimson base (#070102 -> #2D0306) — R dominant, G/B near zero!
        wave = np.sin(nx * 2.2 + ny * 1.4) ** 2
        r = 10 + 34 * (1 - 0.50 * nx) * (1 - 0.35 * ny) + 8 * wave
        g = 1 + 3 * (1 - 0.70 * nx) * (1 - 0.70 * ny) + 1 * wave
        b = 2 + 4 * (1 - 0.65 * nx) * (1 - 0.65 * ny) + 1 * wave
        # Soft corner vignette for rich depth
        dist2 = (nx - 0.50) ** 2 + (ny - 0.45) ** 2
        vig = np.clip(1.0 - 0.55 * dist2, 0.55, 1.0)
        arr = np.stack([np.clip(r * vig, 0, 255), np.clip(g * vig, 0, 255), np.clip(b * vig, 0, 255)], axis=-1).astype(np.uint8)
        base = Image.fromarray(arr, mode="RGB").convert("RGBA")

        # Soft diagonal volumetric crimson light ribbons
        beam_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(beam_layer)
        for poly, col in streaks:
            bd.polygon(poly, fill=col)
        beam_layer = beam_layer.filter(ImageFilter.GaussianBlur(radius=145))
        base = Image.alpha_composite(base, beam_layer)

        # Studio spotlight blooms
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for cx, cy, rad, col in blooms:
            gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
        glow = glow.filter(ImageFilter.GaussianBlur(radius=210))
        base = Image.alpha_composite(base, glow)

        detail = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(detail)
        if grid_dots:
            for gx in range(1510, 1870, 32):
                for gy in range(70, 270, 32):
                    a = int(20 * (1 - (gy - 70) / 230.0))
                    if a > 3:
                        dd.ellipse([gx - 1.3, gy - 1.3, gx + 1.3, gy + 1.3], fill=(245, 158, 11, a))
        if floor_fade:
            dd.line([(0, 960), (W, 960)], fill=(239, 68, 68, 28), width=2)
            dd.line([(260, 960), (1660, 960)], fill=(252, 211, 77, 26), width=1)
        base = Image.alpha_composite(base, detail)

        path = os.path.join(BG_DIR, name)
        base.convert("RGB").save(path, "JPEG", quality=95)
        return path

    return {
        "hero": make_crimson_studio(
            blooms=[
                (960, 440, 520, (155, 10, 16, 86)),
                (440, 540, 400, (185, 16, 20, 62)),
                (1480, 220, 340, (245, 158, 11, 16)),
            ],
            streaks=[
                ([(0, 0), (520, 0), (1260, H), (700, H)], (140, 8, 12, 42)),
                ([(1180, 0), (1640, 0), (W, 560), (W, 920)], (110, 6, 10, 38)),
            ],
            grid_dots=True, floor_fade=True, name="bg_hero.jpg"
        ),
        "portal": make_crimson_studio(
            blooms=[
                (380, 260, 480, (145, 10, 14, 72)),
                (1560, 760, 500, (175, 12, 18, 66)),
                (960, 160, 320, (245, 158, 11, 14)),
            ],
            streaks=[
                ([(180, 0), (620, 0), (1380, H), (880, H)], (125, 8, 12, 36)),
            ],
            grid_dots=True, floor_fade=True, name="bg_portal.jpg"
        ),
        "content": make_crimson_studio(
            blooms=[
                (220, 140, 460, (145, 8, 14, 62)),
                (1700, 860, 480, (130, 8, 12, 58)),
            ],
            streaks=[
                ([(0, 220), (340, 0), (740, 0), (0, 640)], (115, 6, 10, 30)),
                ([(1360, H), (W, 420), (W, 780), (1640, H)], (115, 6, 10, 28)),
            ],
            grid_dots=True, floor_fade=False, name="bg_content.jpg"
        ),
    }


def set_shape_fill_alpha(shape, hex_col, alpha_100k=82000):
    shape.fill.solid()
    spPr = shape._element.spPr
    solidFill = spPr.find(f"{{{NS_A}}}solidFill")
    for ch in list(solidFill):
        solidFill.remove(ch)
    srgb = etree.SubElement(solidFill, f"{{{NS_A}}}srgbClr", val=hex_col)
    if alpha_100k < 100000:
        etree.SubElement(srgb, f"{{{NS_A}}}alpha", val=str(int(alpha_100k)))


def set_shape_rim(shape, hex_col, alpha_100k=54000, line_pt=0.9):
    if alpha_100k <= 0 or line_pt <= 0:
        shape.line.fill.background()
        return
    shape.line.color.rgb = RGBColor.from_string(hex_col)
    shape.line.width = Pt(line_pt)
    ln = shape._element.spPr.find(f"{{{NS_A}}}ln")
    sf = ln.find(f"{{{NS_A}}}solidFill")
    clr = sf[0]
    for old in clr.findall(f"{{{NS_A}}}alpha"):
        clr.remove(old)
    etree.SubElement(clr, f"{{{NS_A}}}alpha", val=str(int(alpha_100k)))


def set_bg_image(slide, img_path):
    pic = slide.shapes.add_picture(img_path, Inches(0), Inches(0), width=SLIDE_W, height=SLIDE_H)
    pic.name = "!!bg_canvas"
    return pic


def apply_3d_depth(shape, hex_col, fill_alpha=88000, rim_hex=RIM_WINE_HEX, rim_alpha=58000, line_pt=0.95,
                   bevel=True, shadow=True, sh_dist=57150, sh_blur=177800, sh_alpha=76000):
    """Apply smooth vertical gradient fill + floating outer drop shadow + crisp 3D beveled glass edge."""
    spPr = shape._element.spPr
    for tag in ("solidFill", "gradFill", "noFill", "ln", "effectLst", "scene3d", "sp3d"):
        for el in spPr.findall(f"{{{NS_A}}}{tag}"):
            spPr.remove(el)

    top_hex, bot_hex = GRAD_MAP.get(hex_col, (hex_col, hex_col))
    if fill_alpha > 0:
        gf = etree.SubElement(spPr, f"{{{NS_A}}}gradFill", rotWithShape="1")
        gsLst = etree.SubElement(gf, f"{{{NS_A}}}gsLst")
        gs1 = etree.SubElement(gsLst, f"{{{NS_A}}}gs", pos="0")
        c1 = etree.SubElement(gs1, f"{{{NS_A}}}srgbClr", val=top_hex)
        if fill_alpha < 100000:
            etree.SubElement(c1, f"{{{NS_A}}}alpha", val=str(int(fill_alpha)))
        gs2 = etree.SubElement(gsLst, f"{{{NS_A}}}gs", pos="100000")
        c2 = etree.SubElement(gs2, f"{{{NS_A}}}srgbClr", val=bot_hex)
        bot_a = min(98000, int(fill_alpha) + 6000)
        if bot_a < 100000:
            etree.SubElement(c2, f"{{{NS_A}}}alpha", val=str(bot_a))
        etree.SubElement(gf, f"{{{NS_A}}}lin", ang="6750000", scaled="1")
    else:
        etree.SubElement(spPr, f"{{{NS_A}}}noFill")

    if line_pt > 0 and rim_alpha > 0:
        ln = etree.SubElement(spPr, f"{{{NS_A}}}ln", w=str(int(line_pt * 12700)))
        lsf = etree.SubElement(ln, f"{{{NS_A}}}solidFill")
        lc = etree.SubElement(lsf, f"{{{NS_A}}}srgbClr", val=rim_hex)
        if rim_alpha < 100000:
            etree.SubElement(lc, f"{{{NS_A}}}alpha", val=str(int(rim_alpha)))
    else:
        ln = etree.SubElement(spPr, f"{{{NS_A}}}ln")
        etree.SubElement(ln, f"{{{NS_A}}}noFill")

    if shadow:
        eff = etree.SubElement(spPr, f"{{{NS_A}}}effectLst")
        sh = etree.SubElement(eff, f"{{{NS_A}}}outerShdw",
                              blurRad=str(sh_blur), dist=str(sh_dist),
                              dir="5400000", algn="ctr", rotWithShape="0")
        sc = etree.SubElement(sh, f"{{{NS_A}}}srgbClr", val="000000")
        etree.SubElement(sc, f"{{{NS_A}}}alpha", val=str(sh_alpha))

    if bevel:
        sp3d = etree.SubElement(spPr, f"{{{NS_A}}}sp3d", contourW="12700")
        etree.SubElement(sp3d, f"{{{NS_A}}}bevelT", w="25400", h="12700", prst="softRound")
        cc = etree.SubElement(sp3d, f"{{{NS_A}}}contourClr")
        cs = etree.SubElement(cc, f"{{{NS_A}}}srgbClr", val="FFFFFF")
        etree.SubElement(cs, f"{{{NS_A}}}alpha", val="22000")


def add_glass_card(slide, x, y, w, h, fill_hex=CARD_DARK_HEX, fill_alpha=88000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=60000, line_pt=1.0,
                   rad_val=0.04, name=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if rad_val is not None:
        shp.adjustments[0] = rad_val
    apply_3d_depth(shp, fill_hex, fill_alpha, rim_hex, rim_alpha, line_pt, bevel=True, shadow=True)
    if name:
        shp.name = name
    return shp


def add_bar(slide, x, y, w, h, color_rgb, radius=True, rad_val=0.5, name=None):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = rad_val
    shp.fill.solid()
    shp.fill.fore_color.rgb = color_rgb
    shp.line.fill.background()
    # Add subtle 3D raise & drop shadow on visible progress/Gantt/accent bars (thickness >= 0.03")
    if h >= 0.03 or w >= 0.03:
        spPr = shp._element.spPr
        eff = etree.SubElement(spPr, f"{{{NS_A}}}effectLst")
        sh = etree.SubElement(eff, f"{{{NS_A}}}outerShdw", blurRad="88900", dist="25400", dir="5400000", algn="ctr", rotWithShape="0")
        sc = etree.SubElement(sh, f"{{{NS_A}}}srgbClr", val="000000")
        etree.SubElement(sc, f"{{{NS_A}}}alpha", val="55000")
        if h >= 0.12 or w >= 0.35:
            sp3d = etree.SubElement(spPr, f"{{{NS_A}}}sp3d")
            etree.SubElement(sp3d, f"{{{NS_A}}}bevelT", w="19050", h="9525", prst="softRound")
    if name:
        shp.name = name
    return shp


def add_geo(slide, shape_type, x, y, w, h, fill_hex=CARD_GOLD_HEX, fill_alpha=0,
            rim_hex=RIM_GOLD_HEX, rim_alpha=60000, line_pt=1.0, adj=None, rot=0.0, name=None):
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if adj:
        for i, val in enumerate(adj):
            shp.adjustments[i] = val
    if fill_alpha > 0:
        apply_3d_depth(shp, fill_hex, fill_alpha, rim_hex, rim_alpha, line_pt, bevel=True, shadow=True)
    else:
        shp.fill.background()
        set_shape_rim(shp, rim_hex, rim_alpha, line_pt)
        shp.shadow.inherit = False
    if rot:
        shp.rotation = rot
    if name:
        shp.name = name
    return shp


def add_hotspot(slide, x, y, w, h, target_slide, name):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    set_shape_fill_alpha(shp, "FFFFFF", 0)
    shp.line.fill.background()
    shp.shadow.inherit = False
    shp.name = name
    shp.click_action.target_slide = target_slide
    return shp


def add_pic_fit(slide, path, x, y, max_w, max_h, name=None):
    with Image.open(path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    dw, dh = iw * ratio, ih * ratio
    px = x + (max_w - dw) / 2
    py = y + (max_h - dh) / 2
    pic = slide.shapes.add_picture(path, Inches(px), Inches(py), width=Inches(dw), height=Inches(dh))
    if name:
        pic.name = name
    return pic


def add_text(slide, x, y, w, h, text, size=12, color=PLATINUM, bold=False, italic=False,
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


def add_bullets(slide, x, y, w, h, items, size=10.8, color=PLATINUM, accent=GOLD,
                space_after=5.5, line_spacing=1.18, bullet="›", name=None):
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
            rb.text = f"{bullet}  "
            rb.font.name = FONT_TITLE
            rb.font.size = Pt(size)
            rb.font.color.rgb = accent

            rl = p.add_run()
            rl.text = lead + " "
            rl.font.name = FONT_TITLE
            rl.font.size = Pt(size)
            rl.font.bold = True
            rl.font.color.rgb = IVORY

            rt = p.add_run()
            rt.text = body
            rt.font.name = FONT_BODY
            rt.font.size = Pt(size)
            rt.font.color.rgb = color
        else:
            rb = p.add_run()
            rb.text = f"{bullet}  "
            rb.font.name = FONT_TITLE
            rb.font.size = Pt(size)
            rb.font.color.rgb = accent

            rt = p.add_run()
            rt.text = item
            rt.font.name = FONT_BODY
            rt.font.size = Pt(size)
            rt.font.color.rgb = color
    if name:
        tb.name = name
    return tb


def add_pill(slide, x, y, w, h, label, target_slide=None, name=None, active=False, rose=False):
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    pill.adjustments[0] = 0.50
    if active:
        fhex = CARD_RUBY_HEX if rose else CARD_GOLD_HEX
        rhex = RIM_ROSE_HEX if rose else RIM_GOLD_HEX
        apply_3d_depth(pill, fhex, 94000, rhex, 85000, 1.1, bevel=True, shadow=True, sh_dist=38100, sh_blur=101600)
        tcol = IVORY if rose else GOLD_LIGHT
    else:
        apply_3d_depth(pill, CARD_DARK_HEX, 88000, RIM_WINE_HEX, 62000, 0.85, bevel=True, shadow=True, sh_dist=25400, sh_blur=76200)
        tcol = PLATINUM
    tf = pill.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = FONT_MONO
    r.font.size = Pt(8.2)
    r.font.bold = True
    r.font.color.rgb = tcol
    if name:
        pill.name = name
    if target_slide is not None:
        pill.click_action.target_slide = target_slide
    return pill


def _make_symmetric_orbital_group(slide, cx, cy, ring_d, span_deg, thickness, fill_hex, track_hex, init_rot, name):
    """
    Create a 100% point-symmetric GroupShape containing:
      - 1 full thin circular OVAL track centered at (cx, cy) with diameter ring_d
      - 2 identical opposite BLOCK_ARC segments (at 0° and 180°) on the exact same perimeter
    Because both X & Y extents match the full ring square centered at (cx, cy),
    PowerPoint COM `$msoSpin = 61` rotates cleanly around the UNISNU logo center with ZERO wobble!
    """
    grp = slide.shapes.add_group_shape()
    grp.shadow.inherit = False
    x0, y0 = cx - ring_d / 2, cy - ring_d / 2

    tr = grp.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x0), Inches(y0), Inches(ring_d), Inches(ring_d))
    tr.fill.background()
    set_shape_rim(tr, track_hex, 42000, 0.75)
    tr.shadow.inherit = False

    for ang in (0.0, 180.0):
        arc = grp.shapes.add_shape(MSO_SHAPE.BLOCK_ARC, Inches(x0), Inches(y0), Inches(ring_d), Inches(ring_d))
        arc.adjustments[0] = 0.0
        arc.adjustments[1] = span_deg * 0.6  # OOXML blockArc = 60000 units/deg
        arc.adjustments[2] = thickness
        arc.rotation = ang
        set_shape_fill_alpha(arc, fill_hex, 92000)
        arc.line.fill.background()
        arc.shadow.inherit = False

    if init_rot:
        grp.rotation = init_rot
    grp.name = name
    return grp


def add_unisnu_emblem(slide, cx, cy, ring_d=2.80, rot1=18.0, rot2=68.0, show_arcs=True):
    """Centered UNISNU logo on raised 3D obsidian-crimson disc + TWO dead-center symmetric orbital rings."""
    disc_d = ring_d * 0.72
    add_geo(slide, MSO_SHAPE.OVAL, cx - disc_d / 2, cy - disc_d / 2, disc_d, disc_d,
            fill_hex=CARD_DARK_HEX, fill_alpha=96000, rim_hex=RIM_WINE_HEX, rim_alpha=76000,
            line_pt=1.2, name="!!logo_disc")

    if show_arcs:
        _make_symmetric_orbital_group(
            slide, cx, cy, ring_d, span_deg=110.0, thickness=0.040,
            fill_hex="EF4444", track_hex="7F1D1D", init_rot=rot1, name="!!orb_grp_1"
        )
        _make_symmetric_orbital_group(
            slide, cx, cy, ring_d * 0.88, span_deg=85.0, thickness=0.032,
            fill_hex="F59E0B", track_hex="5C1418", init_rot=rot2, name="!!orb_grp_2"
        )

    logo_d = disc_d * 0.80
    add_pic_fit(slide, LOGO_PATH, cx - logo_d / 2, cy - logo_d / 2, logo_d, logo_d, name="!!unisnu_logo")


def add_chrome(slide, kicker, title, subtitle, slide_num, bg_path, prs_slides, stepper_specs=None, show_header_meta=True):
    set_bg_image(slide, bg_path)
    add_text(slide, 0.70, 0.34, 5.2, 0.24, kicker.upper(),
             size=9.5, color=GOLD, bold=True, font=FONT_MONO, name="!!kicker_tag")

    if stepper_specs:
        pill_w = 1.18
        gap = 0.08
        total_w = len(stepper_specs) * pill_w + (len(stepper_specs) - 1) * gap
        start_x = 12.63 - total_w
        for idx_s, (slbl, stgt, sact) in enumerate(stepper_specs):
            px = start_x + idx_s * (pill_w + gap)
            add_pill(slide, px, 0.32, pill_w, 0.26, slbl, stgt, f"top_step_{idx_s}", active=sact)
    elif show_header_meta:
        add_text(slide, 8.20, 0.34, 4.43, 0.24, "SEMINAR PROPOSAL SKRIPSI",
                 size=9.0, color=ROSE_MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!header_meta")

    add_text(slide, 0.70, 0.62, 11.93, 0.42, title,
             size=22, color=IVORY, bold=True, font=FONT_TITLE, name="slide_title")
    add_text(slide, 0.70, 1.05, 11.93, 0.28, subtitle,
             size=11.0, color=ROSE_MUTED, font=FONT_BODY, name="slide_sub")

    add_bar(slide, 0.70, 6.95, 11.93, 0.026, RGBColor(64, 14, 18), radius=True, rad_val=0.5, name="!!progress_track")
    prog_w = max(0.65, 11.93 * (slide_num / TOTAL_SLIDES))
    add_bar(slide, 0.70, 6.95, prog_w, 0.026, GOLD, radius=True, rad_val=0.5, name="!!progress_fill")
    add_text(slide, 0.70, 7.04, 6.2, 0.26,
             "DARK CRIMSON EDITION  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=META_WINE, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(slide, 10.60, 7.04, 2.03, 0.26,
             f"{slide_num:02d} / {TOTAL_SLIDES:02d}",
             size=9.5, color=PLATINUM, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")

    if slide_num >= 2:
        idx = slide_num - 1
        add_pill(slide, 7.30, 7.02, 0.88, 0.27, "‹ PREV", prs_slides[idx - 1], f"nav_prev_s{slide_num}")
        add_pill(slide, 8.26, 7.02, 0.86, 0.27, "⌂ HUB", prs_slides[2], f"nav_hub_s{slide_num}", active=(slide_num == 3))
        if slide_num < TOTAL_SLIDES:
            add_pill(slide, 9.20, 7.02, 0.88, 0.27, "NEXT ›", prs_slides[idx + 1], f"nav_next_s{slide_num}")


def add_hex_queue_sidebar(slide, active_idx, prs_slides, bab2_indices=(8, 9, 10, 11, 12, 13)):
    short_tags = ["01\nGAP\n13 STUDI", "02\nRV &\nQLIKE", "03\nSEL\nLSTM", "04\n4 MODEL\nBASELINE", "05\nALUR &\nLOOP 2.2", "06\nUJI\nH0 / H1"]
    step_names = [
        "Tinjauan 13 Studi",
        "Log-RV & Loss QLIKE",
        "Arsitektur Sel LSTM",
        "4 Model Pembanding",
        "Kerangka & Decision Loop",
        "Hipotesis H0 vs H1",
    ]
    add_glass_card(slide, 0.70, 1.48, 2.66, 5.26, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="!!hex_panel")
    add_text(slide, 0.85, 1.64, 2.36, 0.24, "CHAPTER 02  •  FOKUS",
             size=9.5, color=GOLD, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="!!hex_chap_lbl")

    add_geo(slide, MSO_SHAPE.HEXAGON, 2.03 - 1.72 / 2, 2.86 - 1.50 / 2, 1.72, 1.50,
            fill_hex=CARD_RUBY_HEX, fill_alpha=45000, rim_hex=RIM_ROSE_HEX, rim_alpha=56000,
            line_pt=0.9, rot=active_idx * 60.0, name="!!hex_halo")

    mini_slot = 0
    for i in range(6):
        tgt = prs_slides[bab2_indices[i]]
        if i == active_idx:
            fw, fh = 1.46, 1.28
            fx, fy = 2.03 - fw / 2, 2.86 - fh / 2
            add_geo(slide, MSO_SHAPE.HEXAGON, fx, fy, fw, fh,
                    fill_hex=CARD_GOLD_HEX, fill_alpha=90000,
                    rim_hex=RIM_GOLD_HEX, rim_alpha=85000, line_pt=1.5,
                    rot=active_idx * 60.0, name=f"!!hex_{i}")
            add_text(slide, fx + 0.08, fy + 0.14, fw - 0.16, fh - 0.28, short_tags[i],
                     size=10.2, color=IVORY, bold=True, font=FONT_MONO,
                     align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.10,
                     name=f"!!hex_lbl_{i}")
        else:
            mw, mh = 0.42, 0.37
            mcx = 1.07 + mini_slot * 0.48
            mcy = 3.98
            mx, my = mcx - mw / 2, mcy - mh / 2
            mini_slot += 1
            add_geo(slide, MSO_SHAPE.HEXAGON, mx, my, mw, mh,
                    fill_hex=CARD_ELEV_HEX, fill_alpha=82000,
                    rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.85,
                    rot=0.0, name=f"!!hex_{i}")
            add_text(slide, mx + 0.01, my + 0.01, mw - 0.02, mh - 0.02, f"0{i + 1}",
                     size=8.0, color=PLATINUM, bold=True, font=FONT_MONO,
                     align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                     name=f"!!hex_lbl_{i}")
            add_hotspot(slide, mx, my, mw, mh, tgt, f"hex_hit_{i}")

    add_bar(slide, 1.43, 4.34, 1.20, 0.024, GOLD, radius=True, rad_val=0.5, name="!!hex_div")
    items = []
    for idx_n, nm in enumerate(step_names):
        if idx_n == active_idx:
            items.append((f"0{idx_n + 1}.", nm))
        else:
            items.append(f"0{idx_n + 1}. {nm}")
    add_bullets(slide, 0.84, 4.48, 2.38, 2.16, items, size=9.2, color=PLATINUM, accent=GOLD,
                space_after=4.0, line_spacing=1.14, bullet="›", name="side_steps")


def add_section_gate(slide, slide_num, active_chap, gate_title, gate_desc, sub_items, prs_slides, bgs):
    set_bg_image(slide, bgs["portal"])
    gate_slides = {1: prs_slides[3], 2: prs_slides[7], 3: prs_slides[14]}
    gate_next = {1: prs_slides[4], 2: prs_slides[8], 3: prs_slides[15]}

    add_text(slide, 0.70, 0.36, 5.2, 0.26, "SEMINAR PROPOSAL SKRIPSI  •  NAVIGASI BAB",
             size=9.5, color=GOLD, bold=True, font=FONT_MONO, name="!!kicker_tag")
    dock_x = [9.52, 11.12]
    di = 0
    for cnum in (1, 2, 3):
        if cnum == active_chap:
            continue
        add_pill(slide, dock_x[di], 0.34, 1.51, 0.32, f"CHAPTER 0{cnum}", gate_slides[cnum], f"dock_chap_{cnum}")
        di += 1

    add_glass_card(slide, 0.70, 1.25, 8.20, 5.38, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=58000, line_pt=1.05, rad_val=0.04, name="!!gate_card")
    add_bar(slide, 0.70, 1.65, 0.06, 4.58, GOLD, radius=True, rad_val=0.5, name="!!gate_beam")

    add_unisnu_emblem(slide, cx=1.78, cy=2.30, ring_d=1.42, rot1=active_chap * 60.0, rot2=active_chap * 60.0 + 45.0)

    add_text(slide, 2.75, 1.78, 5.8, 0.30, f"CHAPTER 0{active_chap}  •  GERBANG PEMBAHASAN",
             size=10.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="gate_kicker")
    add_text(slide, 2.75, 2.16, 5.8, 0.65, gate_title,
             size=34, color=IVORY, bold=True, font=FONT_TITLE, name="slide_title")
    add_bar(slide, 2.75, 2.92, 2.20, 0.036, CORAL_ROSE, radius=True, rad_val=0.5, name="gate_div")
    add_text(slide, 1.15, 3.36, 7.35, 1.75, gate_desc,
             size=13.5, color=PLATINUM, font=FONT_BODY, line_spacing=1.40, name="slide_sub")
    add_pill(slide, 1.15, 5.62, 2.75, 0.44, f"MASUK CHAPTER 0{active_chap}  ›", gate_next[active_chap],
             f"gate_enter_{active_chap}", active=True)

    add_glass_card(slide, 9.15, 1.25, 3.48, 5.38, fill_hex=CARD_ELEV_HEX, fill_alpha=84000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="!!gate_roadmap")
    add_text(slide, 9.42, 1.52, 2.94, 0.24, f"PETA SLIDE CHAPTER 0{active_chap}",
             size=9.5, color=GOLD, bold=True, font=FONT_MONO, name="road_hdr")
    n_items = len(sub_items)
    gap_y = 0.08
    row_h = min(0.74, (4.42 - (n_items - 1) * gap_y) / n_items)
    for i, (snum_lbl, stitle, stgt) in enumerate(sub_items):
        ry = 1.92 + i * (row_h + gap_y)
        add_glass_card(slide, 9.42, ry, 2.94, row_h, fill_hex=CARD_DARK_HEX, fill_alpha=84000,
                       rim_hex=RIM_WINE_HEX, rim_alpha=48000, line_pt=0.8, rad_val=0.14, name=f"road_bg_{i}")
        add_text(slide, 9.56, ry + 0.04, 0.44, row_h - 0.08, snum_lbl,
                 size=10.2, color=GOLD_LIGHT, bold=True, font=FONT_MONO, valign=MSO_ANCHOR.MIDDLE, name=f"road_n_{i}")
        add_text(slide, 10.02, ry + 0.04, 2.24, row_h - 0.08, stitle,
                 size=10.2, color=IVORY, bold=True, font=FONT_BODY, valign=MSO_ANCHOR.MIDDLE, name=f"road_t_{i}")
        add_hotspot(slide, 9.42, ry, 2.94, row_h, stgt, f"road_hit_{active_chap}_{i}")

    add_bar(slide, 0.70, 6.95, 11.93, 0.026, RGBColor(64, 14, 18), radius=True, rad_val=0.5, name="!!progress_track")
    add_bar(slide, 0.70, 6.95, 11.93 * (slide_num / TOTAL_SLIDES), 0.026, GOLD, radius=True, rad_val=0.5, name="!!progress_fill")
    add_text(slide, 0.70, 7.04, 6.2, 0.26, "DARK CRIMSON EDITION  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=META_WINE, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(slide, 10.60, 7.04, 2.03, 0.26, f"{slide_num:02d} / {TOTAL_SLIDES:02d}",
             size=9.5, color=PLATINUM, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    add_pill(slide, 7.30, 7.02, 0.88, 0.27, "‹ PREV", prs_slides[slide_num - 2], f"nav_prev_s{slide_num}")
    add_pill(slide, 8.26, 7.02, 0.86, 0.27, "⌂ HUB", prs_slides[2], f"nav_hub_s{slide_num}")
    add_pill(slide, 9.20, 7.02, 0.88, 0.27, "NEXT ›", gate_next[active_chap], f"nav_next_s{slide_num}")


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
                                            attrib={f"{{{NS_P14}}}dur": "800", "spd": "med"},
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
    slides = [prs.slides.add_slide(blank) for _ in range(TOTAL_SLIDES)]

    # =========================================================================
    # SLIDE 1: CINEMATIC OPENING TEASER — DEEP MERAH HATI + SYMMETRIC GOLD ORBITAL
    # =========================================================================
    s1 = slides[0]
    set_bg_image(s1, bgs["hero"])
    add_glass_card(s1, 4.92, 1.35, 3.50, 3.50, fill_hex=CARD_DARK_HEX, fill_alpha=56000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=42000, line_pt=0.9, rad_val=0.50, name="!!hero_panel")
    add_unisnu_emblem(s1, cx=6.666, cy=3.10, ring_d=2.86, rot1=20.0, rot2=65.0)

    add_glass_card(s1, 3.10, 5.26, 7.13, 0.92, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=56000, line_pt=0.9, rad_val=0.38, name="!!open_badge")
    add_text(s1, 3.28, 5.36, 6.77, 0.34, "UNIVERSITAS ISLAM NAHDLATUL ULAMA (UNISNU) JEPARA",
             size=12.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="open_univ")
    add_text(s1, 3.28, 5.72, 6.77, 0.30, "TEKNIK INFORMATIKA  •  FAKULTAS SAINS & TEKNOLOGI  •  SEMINAR PROPOSAL",
             size=9.5, color=PLATINUM, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name="open_sub")
    add_bar(s1, 5.30, 6.66, 2.73, 0.032, GOLD, radius=True, rad_val=0.5, name="!!progress_fill")
    set_notes(s1, "Pre-Cover Opening: Cincin orbital Champagne Gold & Rose berputar simetris tepat di pusat mengelilingi logo UNISNU.")

    # =========================================================================
    # SLIDE 2: HERO COVER — HORIZONTAL CAPSULE MORPH + EDITORIAL HERO
    # =========================================================================
    s2 = slides[1]
    set_bg_image(s2, bgs["hero"])
    add_glass_card(s2, 0.70, 0.88, 11.93, 5.72, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=54000, line_pt=1.05, rad_val=0.05, name="!!hero_panel")
    add_unisnu_emblem(s2, cx=2.65, cy=3.74, ring_d=3.05, rot1=110.0, rot2=155.0)
    add_bar(s2, 4.58, 1.38, 0.055, 4.72, GOLD, radius=True, rad_val=0.5, name="!!hero_beam")

    add_pill(s2, 4.92, 1.36, 3.45, 0.30, "SEMINAR PROPOSAL SKRIPSI  •  BAB I – III", None, "!!kicker_tag", active=True)
    add_text(s2, 4.92, 1.80, 7.25, 1.72,
             "Optimasi Hyperparameter LSTM Menggunakan Algoritma Optuna pada Peramalan Realized Volatility Bitcoin",
             size=24.5, color=IVORY, bold=True, font=FONT_TITLE, line_spacing=1.22, name="slide_title")
    add_text(s2, 4.92, 3.58, 7.25, 0.34,
             "Eksperimen Komputasional Bebas Kebocoran Data dengan Evaluasi Asimetris QLIKE",
             size=11.5, color=GOLD_LIGHT, italic=True, font=FONT_BODY, name="slide_sub")

    add_glass_card(s2, 4.92, 4.08, 7.10, 1.24, fill_hex=CARD_ELEV_HEX, fill_alpha=84000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.08, name="cov_id_card")
    add_text(s2, 5.18, 4.22, 3.25, 0.96,
             "PENYUSUN\nZaini Leon Musthofa Kamal\nNIM. 231240001455",
             size=11.5, color=IVORY, bold=True, font=FONT_BODY, line_spacing=1.28, name="cov_student")
    add_text(s2, 8.62, 4.22, 3.25, 0.96,
             "DOSEN PEMBIMBING\nTeguh Tamrin, S.Kom., M.Kom.\nNIY. 4 761220 17 235",
             size=11.5, color=PLATINUM, font=FONT_BODY, line_spacing=1.28, name="cov_advisor")

    kpi_chips = [("2.464 Hari Valid", False), ("50 Trial TPE", True), ("Purge Gap L + 1", False), ("5 Seed × QLIKE", True)]
    for i, (klbl, is_rose) in enumerate(kpi_chips):
        kx = 4.92 + i * 1.81
        add_glass_card(s2, kx, 5.52, 1.69, 0.52,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_GOLD_HEX,
                       fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=56000, line_pt=0.9, rad_val=0.22, name=f"cov_kpi_bg_{i}")
        add_text(s2, kx + 0.04, 5.56, 1.61, 0.44, klbl, size=9.2,
                 color=IVORY if is_rose else GOLD_LIGHT, bold=True,
                 font=FONT_BODY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name=f"cov_kpi_tx_{i}")

    add_bar(s2, 0.70, 6.95, 11.93, 0.026, RGBColor(64, 14, 18), radius=True, rad_val=0.5, name="!!progress_track")
    add_bar(s2, 0.70, 6.95, 11.93 * (2 / TOTAL_SLIDES), 0.026, GOLD, radius=True, rad_val=0.5, name="!!progress_fill")
    add_text(s2, 0.70, 7.04, 6.2, 0.26, "DARK CRIMSON EDITION  •  TEKNIK INFORMATIKA UNISNU JEPARA",
             size=8.6, color=META_WINE, bold=True, font=FONT_MONO, name="!!footer_left")
    add_text(s2, 10.60, 7.04, 2.03, 0.26, f"02 / {TOTAL_SLIDES:02d}",
             size=9.5, color=PLATINUM, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name="!!footer_num")
    add_pill(s2, 7.30, 7.02, 0.88, 0.27, "‹ PREV", slides[0], "nav_prev_s2")
    add_pill(s2, 8.26, 7.02, 0.86, 0.27, "⌂ HUB", slides[2], "nav_hub_s2")
    add_pill(s2, 9.20, 7.02, 0.88, 0.27, "NEXT ›", slides[2], "nav_next_s2")
    set_notes(s2, "Cover Utama: Perkenalkan judul lengkap, NIM 231240001455, dan pembimbing Bapak Teguh Tamrin, S.Kom., M.Kom. (NIY. 4 761220 17 235).")

    # =========================================================================
    # SLIDE 3: NAVIGATION HUB — ROYAL MERAH HATI × GOLD 3-PILLAR PORTAL
    # =========================================================================
    s3 = slides[2]
    add_chrome(
        s3, "NAVIGATION HUB  •  PETA PRESENTASI",
        "Portal Navigasi Seminar Proposal (20 Slide)",
        "Klik salah satu kartu bab di bawah ini untuk langsung melompat menuju gerbang materi.",
        3, bgs["portal"], slides, show_header_meta=False
    )
    add_unisnu_emblem(s3, cx=12.06, cy=0.86, ring_d=1.08, rot1=195.0, rot2=240.0)

    hub_cards = [
        ("!!bab1_card", 0.70, "01", "PENDAHULUAN", "Slide 04 – 07", GOLD,
         [("Mengapa Realized Volatility:", "Lebih terstruktur dibanding harga nominal yang mendekati random walk."),
          ("Celah & Urgensi:", "Batasan linieritas GARCH/HAR, tuning manual, & risiko data leakage."),
          ("Fokus Skripsi:", "3 Rumusan Masalah, Tujuan terukur, & 6 Batasan Masalah terkunci.")],
         slides[3], "nav_hit_bab1"),
        ("!!bab2_card", 4.78, "02", "LANDASAN TEORI", "Slide 08 – 14", CORAL_ROSE,
         [("Posisi Kebaruan:", "Tinjauan kritis 13 studi terdahulu (Tabel 2.1) → 4 kontribusi skripsi."),
          ("Fondasi Matematis:", "Target Log-RV, asimetri Loss QLIKE (Patton, 2011), & 4 model baseline."),
          ("Alur & Hipotesis:", "Sel LSTM (Gambar 2.1), Kerangka Decision Loop (2.2), & H0 vs H1.")],
         slides[7], "nav_hit_bab2"),
        ("!!bab3_card", 8.86, "03", "METODE PENELITIAN", "Slide 15 – 20", GOLD,
         [("Dataset & Fitur:", "81 arsip BTC/USDT (2.464 hari, Amandemen A1) & 6 fitur Tabel 3.1."),
          ("Optuna & Anti-Bocor:", "50 trial TPE, partisi 3-blok (3.2), & 4 benteng purge gap + scaler."),
          ("Verifikasi & Jadwal:", "Alur 8 tahap (3.1), 34 unit test pytest (100% pass), & Tabel 3.6.")],
         slides[14], "nav_hit_bab3"),
    ]
    for cname, cx, cnum, ctit, crng, bcol, cbuls, ctgt, chot in hub_cards:
        is_rose = (bcol == CORAL_ROSE)
        add_glass_card(s3, cx, 1.58, 3.77, 4.98,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_DARK_HEX,
                       fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=56000, line_pt=0.95, rad_val=0.04, name=cname)
        add_bar(s3, cx + 0.24, 1.58, 1.32, 0.045, bcol, radius=True, rad_val=0.5, name=f"hub_beam_{cnum}")
        add_text(s3, cx + 0.24, 1.80, 1.50, 0.56, cnum,
                 size=34, color=CORAL_ROSE if is_rose else GOLD_LIGHT,
                 bold=True, font=FONT_TITLE, name=f"hub_num_{cnum}")
        add_text(s3, cx + 1.90, 1.92, 1.62, 0.28, crng,
                 size=9.5, color=ROSE_MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name=f"hub_rng_{cnum}")
        add_text(slide=s3, x=cx + 0.24, y=2.44, w=3.29, h=0.40, text=ctit,
                 size=18, color=IVORY, bold=True, font=FONT_TITLE, name=f"hub_tit_{cnum}")
        add_bullets(s3, cx + 0.24, 2.98, 3.29, 2.76, cbuls, size=10.6,
                    color=PLATINUM, accent=bcol, space_after=8, line_spacing=1.22, name=f"hub_bul_{cnum}")
        add_pill(s3, cx + 0.24, 5.92, 3.29, 0.38, f"BUKA BAB {cnum}  ›", ctgt,
                 f"hub_btn_{cnum}", active=True, rose=is_rose)
        add_hotspot(s3, cx, 1.58, 3.77, 4.98, ctgt, chot)
    set_notes(s3, "Navigation Hub: Jelaskan struktur 3 bab lalu klik Chapter 01.")

    # =========================================================================
    # SLIDE 4: SECTION GATE — BAB I PENDAHULUAN
    # =========================================================================
    add_section_gate(
        slides[3], 4, 1, "PENDAHULUAN",
        "Mengapa peramalan Realized Volatility harian Bitcoin lebih bernilai dibanding memprediksi harga nominal yang mendekati random walk, celah metodologis literatur terdahulu, 3 Rumusan Masalah, Tujuan, dan 6 Batasan Masalah penelitian.",
        [("05", "Latar Belakang & Log-RV", slides[4]),
         ("06", "3 Rumusan & Tujuan", slides[5]),
         ("07", "6 Batasan Masalah", slides[6])],
        slides, bgs
    )
    set_notes(slides[3], "Gerbang BAB I Pendahuluan.")

    bab1_steps = lambda active: [
        ("01 Latar", slides[4], active == 0),
        ("02 Rumusan", slides[5], active == 1),
        ("03 Batasan", slides[6], active == 2),
    ]

    # =========================================================================
    # SLIDE 5: BAB I (01) — LATAR BELAKANG & GRAFIK DINAMIKA LOG-RV
    # =========================================================================
    s5 = slides[4]
    add_chrome(
        s5, "01 / PENDAHULUAN",
        "Latar Belakang & Dinamika Realized Volatility Bitcoin",
        "Mengapa meramalkan varians harian Bitcoin (log RV) jauh lebih terpola dibanding harga penutupan nominal.",
        5, bgs["content"], slides, stepper_specs=bab1_steps(0)
    )
    add_glass_card(s5, 0.70, 1.48, 5.95, 5.26, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="s5_left_card")
    add_text(s5, 0.96, 1.66, 5.45, 0.24, "GAMBAR 4.1  •  DINAMIKA LOG-RV HARIAN BITCOIN (2020–2026)",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s5_img_hdr")
    add_glass_card(s5, 0.96, 1.98, 5.43, 3.04, fill_hex=LIGHT_MAT_HEX, fill_alpha=98000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=46000, line_pt=0.9, rad_val=0.03, name="s5_img_mat")
    add_pic_fit(s5, F41_PATH, 1.04, 2.04, 5.27, 2.92, name="fig_4_1_plot")
    add_bullets(s5, 0.96, 5.16, 5.43, 1.42, [
        ("Pasar 24/7 & Klastering:", "Perubahan rezim tajam terlihat jelas antara Dev (2020–2023), Validasi/Train Pool (2024–2025), & Evaluasi 2026."),
        ("Sinyal Varians Terukur:", "Harga nominal mendekati random walk, sedangkan volatilitas menunjukkan persistensi jangka pendek–menengah."),
    ], size=10.3, color=PLATINUM, accent=GOLD, space_after=5, line_spacing=1.18, name="s5_img_cap")

    bento5 = [
        ("01  •  KETERBATASAN MODEL LINIER", GOLD,
         "GARCH(1,1) dan HAR-RV mengasumsikan struktur parametrik linier statis sehingga fleksibilitasnya terhadap lonjakan non-linier pasar kripto perlu diuji terhadap LSTM."),
        ("02  •  KELEMAHAN TUNING MANUAL", CORAL_ROSE,
         "Penentuan lookback, jumlah neuron, dropout, dan learning rate LSTM secara trial-and-error boros komputasi, subjektif, dan berisiko terjebak di konfigurasi suboptimal."),
        ("03  •  RISIKO DATA LEAKAGE & METRIK", GOLD,
         "Banyak studi terdahulu memakai pembagian acak atau normalisasi global. Skripsi ini mengunci kontrol anti-leakage + evaluasi asimetris QLIKE untuk risiko ekstrem."),
    ]
    for i, (bhdr, bcol, btxt) in enumerate(bento5):
        by = 1.48 + i * 1.80
        is_rose = (bcol == CORAL_ROSE)
        add_glass_card(s5, 6.85, by, 5.78, 1.64,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_ELEV_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=50000, line_pt=0.9, rad_val=0.05, name=f"s5_bcard_{i}")
        add_bar(s5, 6.85, by + 0.24, 0.055, 1.16, bcol, radius=True, rad_val=0.5, name=f"s5_bbar_{i}")
        add_text(s5, 7.12, by + 0.20, 5.30, 0.26, bhdr,
                 size=9.8, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s5_bhdr_{i}")
        add_text(s5, 7.12, by + 0.50, 5.30, 1.00, btxt,
                 size=11.0, color=PLATINUM, font=FONT_BODY, line_spacing=1.24, name=f"s5_btxt_{i}")
    set_notes(s5, "Slide 5: Soroti grafik log RV harian 2020-2026 & tiga alasan kuat penelitian ini.")

    # =========================================================================
    # SLIDE 6: BAB I (02) — 3 RUMUSAN MASALAH & TUJUAN PENELITIAN
    # =========================================================================
    s6 = slides[5]
    add_chrome(
        s6, "01 / PENDAHULUAN",
        "Rumusan Masalah & Tujuan Penelitian (Bab I.B)",
        "Tiga pertanyaan penelitian utama beserta target pembuktian objektif masing-masing.",
        6, bgs["content"], slides, stepper_specs=bab1_steps(1)
    )
    rm_cols = [
        ("01", "PIPELINE & ANTI-BOCOR", GOLD,
         "Bagaimana merancang pipeline peramalan Realized Volatility Bitcoin berbasis LSTM dan Optuna TPE dengan validasi kronologis rolling-origin dan purge gap, serta apa batasan kendali kebocoran datanya?",
         "TARGET TUJUAN 01",
         "Membangun pipeline LSTM-Optuna bebas data leakage dengan purge gap (lookback + 1) dan StandardScaler per fold/blok serta melaporkan batasannya secara transparan."),
        ("02", "VS PERSISTENCE (2026)", CORAL_ROSE,
         "Sejauh mana model LSTM teroptimasi Optuna mampu menurunkan galat peramalan QLIKE dibandingkan baseline Random Walk Persistence pada periode evaluasi temporal 2026?",
         "TARGET TUJUAN 02",
         "Mengukur penurunan mean QLIKE LSTM-Optuna terhadap Persistence (d1,t) melalui uji Diebold–Mariano satu sisi (HAC lag 5) & Moving-Block Bootstrap."),
        ("03", "VS HAR-RV & GARCH(1,1)", GOLD,
         "Apakah akurasi QLIKE LSTM-Optuna lebih baik secara signifikan dibanding model ekonometrika HAR-RV (Corsi) pada tahun 2026, serta bagaimana kinerjanya dibanding GARCH(1,1)?",
         "TARGET TUJUAN 03",
         "Menguji keunggulan signifikan terhadap HAR-RV secara formal (d2,t) dan melaporkan perbandingan deskriptif terhadap GARCH(1,1) & LSTM Untuned."),
    ]
    for i, (rnum, rtag, rcol, rquest, g_hdr, rgoal) in enumerate(rm_cols):
        rx = 0.70 + i * 4.08
        is_rose = (rcol == CORAL_ROSE)
        add_glass_card(s6, rx, 1.48, 3.78, 5.26, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=52000, line_pt=0.95, rad_val=0.04, name=f"s6_col_{i}")
        add_bar(s6, rx + 0.24, 1.48, 1.35, 0.045, rcol, radius=True, rad_val=0.5, name=f"s6_beam_{i}")
        add_text(s6, rx + 0.24, 1.70, 1.05, 0.44, f"RM {rnum}",
                 size=22, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_TITLE, name=f"s6_n_{i}")
        add_text(s6, rx + 1.32, 1.80, 2.22, 0.24, rtag,
                 size=9.0, color=ROSE_MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, name=f"s6_t_{i}")
        add_text(s6, rx + 0.24, 2.24, 3.30, 1.98, rquest,
                 size=11.4, color=IVORY, font=FONT_BODY, line_spacing=1.28, name=f"s6_q_{i}")
        add_glass_card(s6, rx + 0.22, 4.34, 3.34, 2.18,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_GOLD_HEX,
                       fill_alpha=86000, rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX, rim_alpha=46000,
                       line_pt=0.8, rad_val=0.06, name=f"s6_gbox_{i}")
        add_text(s6, rx + 0.36, 4.48, 3.06, 0.22, g_hdr,
                 size=8.8, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s6_gh_{i}")
        add_text(s6, rx + 0.36, 4.74, 3.06, 1.66, rgoal,
                 size=10.5, color=PLATINUM, font=FONT_BODY, line_spacing=1.24, name=f"s6_g_{i}")
    set_notes(s6, "Slide 6: Setiap kolom memasangkan Rumusan Masalah dengan Tujuan penelitiannya.")

    # =========================================================================
    # SLIDE 7: BAB I (03) — 6 BATASAN MASALAH (CLEAN 2x3 BENTO GRID)
    # =========================================================================
    s7 = slides[6]
    add_chrome(
        s7, "01 / PENDAHULUAN",
        "Enam Batasan Masalah Penelitian (Bab I.C)",
        "Lingkup data, variabel, hyperparameter, partisi, dan metrik dikunci apriori untuk mencegah manipulasi hasil.",
        7, bgs["content"], slides, stepper_specs=bab1_steps(2)
    )
    bat6 = [
        ("01", "DATA SPOT BTC/USDT", "Data kline 1 jam Binance Vision (1 Jan 2020 – 30 Sep 2026), 81 arsip bulanan terverifikasi hash SHA-256 tanpa bursa lain.", False),
        ("02", "TARGET LOG-RV & AUDIT A1", "Prediksi log RV(t+1) 1 langkah ke depan; hari dengan < 20 bar dibuang (19 Feb 2020 = 19 bar), hari 20–23 bar dipertahankan → 2.464 hari.", True),
        ("03", "6 FITUR KAUSAL STRICT", "Hanya memakai log RV, log range, log volume, log absret, rv_mean_5, dan rv_mean_22 (tanpa data masa depan, berita, atau on-chain).", False),
        ("04", "ARSITEKTUR & 50 TRIAL TPE", "LSTM multivariat dengan ruang Optuna TPE 50 trial + MedianPruner (lookback 10–30, units 16–128, 1–2 layers, dropout, lr, batch).", True),
        ("05", "PARTISI 3-BLOK KRONOLOGIS", "Dev 2020–2023 (1.460) untuk HPO CV; Validasi 2024–2025 (731) masuk Train Pool (2.191); Evaluasi Temporal 2026 (273 hari).", False),
        ("06", "INFERENSI & 5 SEED TETAP", "Evaluasi utama QLIKE + DM HAC lag 5 (α=0,05) & Block Bootstrap 10.000 reps vs Persistence & HAR-RV pada 5 seed (42, 123, 2024, 7, 99).", True),
    ]
    for i, (bnum, btit, bdesc, is_rose) in enumerate(bat6):
        col, row = i % 3, i // 3
        bx = 0.70 + col * 4.08
        by = 1.48 + row * 2.70
        bcol = CRIMSON_ROYAL if is_rose else GOLD
        add_glass_card(s7, bx, by, 3.78, 2.48,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_DARK_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=52000, line_pt=0.9, rad_val=0.05, name=f"s7_card_{i}")
        add_bar(s7, bx + 0.24, by + 0.24, 0.42, 0.34, bcol, radius=True, rad_val=0.25, name=f"s7_badge_{i}")
        add_text(s7, bx + 0.24, by + 0.24, 0.42, 0.34, bnum,
                 size=10.5, color=IVORY if is_rose else RGBColor(26, 12, 16), bold=True, font=FONT_MONO,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name=f"s7_num_{i}")
        add_text(s7, bx + 0.78, by + 0.26, 2.76, 0.30, btit,
                 size=10.5, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s7_tit_{i}")
        add_text(s7, bx + 0.24, by + 0.74, 3.30, 1.54, bdesc,
                 size=11.0, color=PLATINUM, font=FONT_BODY, line_spacing=1.26, name=f"s7_dsc_{i}")
    set_notes(s7, "Slide 7: Jelaskan ke-6 batasan masalah agar ruang lingkup tetap ketat.")

    # =========================================================================
    # SLIDE 8: SECTION GATE — BAB II LANDASAN TEORI
    # =========================================================================
    add_section_gate(
        slides[7], 8, 2, "LANDASAN TEORI",
        "Pemetaan kritis 13 penelitian terdahulu (Tabel 2.1), konstruksi Realized Variance & asimetri matematis QLIKE (Patton, 2011), mekanisme 3 gerbang LSTM (Gambar 2.1), 4 model pembanding, Kerangka Pemikiran (Gambar 2.2), serta Hipotesis H0 vs H1.",
        [("09", "13 Studi & Kebaruan", slides[8]),
         ("10", "Log-RV & QLIKE", slides[9]),
         ("11", "Sel LSTM (2.1)", slides[10]),
         ("12", "4 Model Pembanding", slides[11]),
         ("13", "Kerangka & Loop 2.2", slides[12]),
         ("14", "Hipotesis H0 vs H1", slides[13])],
        slides, bgs
    )
    set_notes(slides[7], "Gerbang BAB II Landasan Teori.")

    bab2_steps = lambda active: [
        ("01 Gap 13", slides[8], active == 0),
        ("02 QLIKE", slides[9], active == 1),
        ("03 LSTM", slides[10], active == 2),
        ("04 Baseline", slides[11], active == 3),
        ("05 Alur 2.2", slides[12], active == 4),
        ("06 Uji H1", slides[13], active == 5),
    ]

    # =========================================================================
    # SLIDE 9: BAB II (01) — TINJAUAN 13 STUDI & 4 POSISI KEBARUAN
    # =========================================================================
    s9 = slides[8]
    add_chrome(
        s9, "02 / LANDASAN TEORI",
        "Tinjauan Kritis 13 Studi Terdahulu & Kebaruan Skripsi",
        "Mengidentifikasi 3 celah metodologis literatur volatilitas & prediksi kripto (Tabel 2.1).",
        9, bgs["content"], slides, stepper_specs=bab2_steps(0)
    )
    add_hex_queue_sidebar(s9, 0, slides)

    add_glass_card(s9, 3.58, 1.48, 4.42, 5.26, fill_hex=CARD_RUBY_HEX, fill_alpha=84000,
                   rim_hex=RIM_ROSE_HEX, rim_alpha=52000, line_pt=0.95, rad_val=0.04, name="s9_c1")
    add_text(s9, 3.84, 1.70, 3.90, 0.26, "CELAH PADA 13 STUDI (TABEL 2.1)",
             size=10.0, color=CORAL_ROSE, bold=True, font=FONT_MONO, name="s9_h1")
    add_bullets(s9, 3.84, 2.08, 3.90, 4.44, [
        ("1. Prediksi Harga Nominal:", "Mayoritas riset LSTM/ML berfokus pada harga penutupan yang dekat dengan random walk, bukan realized variance."),
        ("2. Keterbatasan Parametrik Linier:", "Studi GARCH, AR-CGARCH, MSGARCH, & HAR-RV (Corsi, 2009) terbatas pada struktur linier/parametrik statis."),
        ("3. Tuning Manual & Kebocoran:", "Banyak studi deep learning melakukan tuning manual tanpa purge gap, memakai scaler global, atau melewatkan DM HAC & Bootstrap."),
    ], size=10.8, color=PLATINUM, accent=CORAL_ROSE, space_after=10, line_spacing=1.24, name="s9_b1")

    add_glass_card(s9, 8.20, 1.48, 4.43, 5.26, fill_hex=CARD_GOLD_HEX, fill_alpha=84000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=56000, line_pt=0.95, rad_val=0.04, name="s9_c2")
    add_text(s9, 8.46, 1.70, 3.92, 0.26, "4 POSISI KEBARUAN SKRIPSI INI",
             size=10.0, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s9_h2")
    add_bullets(s9, 8.46, 2.08, 3.92, 4.44, [
        ("1. Target Proksi Log-RV 1 Jam:", "Agregasi kuadrat return intrahari 1 jam (Andersen et al., 2003) dengan Amandemen Data A1 → 2.464 hari valid."),
        ("2. Optuna TPE + MedianPruner:", "50 trial Bayesian CV pada 2020–2023 sehingga pencarian hiperparameter objektif & hemat komputasi."),
        ("3. Empat Benteng Anti-Leakage:", "Kronologis murni, purge gap lookback + 1, StandardScaler per fold, & isolasi evaluasi 2026."),
        ("4. Evaluasi QLIKE + DM/Bootstrap:", "Metrik asimetris tahan derau proksi (Patton, 2011) diuji formal pada 5 seed tetap."),
    ], size=10.6, color=PLATINUM, accent=GOLD, space_after=8, line_spacing=1.22, name="s9_b2")
    set_notes(s9, "Slide 9: Kontras antara 3 celah di 13 studi terdahulu vs 4 kebaruan skripsi kita.")

    # =========================================================================
    # SLIDE 10: BAB II (02) — FORMULASI LOG-RV & ASIMETRI PENALTI QLIKE
    # =========================================================================
    s10 = slides[9]
    add_chrome(
        s10, "02 / LANDASAN TEORI",
        "Formulasi Realized Variance & Asimetri Loss QLIKE",
        "Konstruksi log RV dari bar 1 jam serta bukti numerik mengapa QLIKE unggul atas MSE.",
        10, bgs["content"], slides, stepper_specs=bab2_steps(1)
    )
    add_hex_queue_sidebar(s10, 1, slides)

    add_glass_card(s10, 3.58, 1.48, 9.05, 1.66, fill_hex=CARD_DARK_HEX, fill_alpha=88000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=56000, line_pt=0.95, rad_val=0.05, name="s10_fbox")
    add_text(s10, 3.84, 1.64, 4.10, 0.24, "TARGET LOG REALIZED VARIANCE",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s10_f1h")
    add_text(s10, 3.84, 1.94, 4.10, 0.98,
             "r(t,h) = ln(Close) − ln(Open)\nRV_t = Σ r(t,h)²\nlog RV_t = ln(RV_t + 10⁻¹²)",
             size=11.5, color=IVORY, bold=True, font=FONT_MONO, line_spacing=1.25, name="s10_f1t")
    add_bar(s10, 8.08, 1.72, 0.03, 1.18, GOLD, radius=True, rad_val=0.5, name="s10_fsep")
    add_text(s10, 8.32, 1.64, 4.05, 0.24, "FUNGSI KERUGIAN QLIKE (TABEL 3.5)",
             size=9.5, color=CORAL_ROSE, bold=True, font=FONT_MONO, name="s10_f2h")
    add_text(s10, 8.32, 1.94, 4.05, 0.98,
             "QLIKE = exp(e_t) − e_t − 1\ndengan e_t = log RV_t − log RV_pred_t\n(Metrik sekunder: MAE & RMSE log RV)",
             size=11.5, color=IVORY, bold=True, font=FONT_MONO, line_spacing=1.25, name="s10_f2t")

    add_glass_card(s10, 3.58, 3.34, 4.42, 2.18, fill_hex=CARD_RUBY_HEX, fill_alpha=88000,
                   rim_hex=RIM_ROSE_HEX, rim_alpha=68000, line_pt=1.05, rad_val=0.05, name="s10_under_card")
    add_text(s10, 3.84, 3.54, 3.90, 0.24, "KASUS A  •  UNDER-FORECAST (BERBAHAYA)",
             size=9.5, color=CORAL_ROSE, bold=True, font=FONT_MONO, name="s10_uh")
    add_text(s10, 3.84, 3.86, 3.90, 0.44, "QLIKE = 0,307",
             size=24, color=IVORY, bold=True, font=FONT_TITLE, name="s10_un")
    add_text(s10, 3.84, 4.38, 3.90, 0.96,
             "RV aktual = 0,10 vs Prediksi = 0,05 (−0,05).\nMeremehkan lonjakan risiko pasar dihukum > 4× lebih berat karena berbahaya bagi manajemen risiko.",
             size=10.6, color=PLATINUM, font=FONT_BODY, line_spacing=1.24, name="s10_ud")

    add_glass_card(s10, 8.21, 3.34, 4.42, 2.18, fill_hex=CARD_GOLD_HEX, fill_alpha=86000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=56000, line_pt=1.0, rad_val=0.05, name="s10_over_card")
    add_text(s10, 8.47, 3.54, 3.90, 0.24, "KASUS B  •  OVER-FORECAST (+0,05)",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s10_oh")
    add_text(s10, 8.47, 3.86, 3.90, 0.44, "QLIKE = 0,072",
             size=24, color=GOLD_LIGHT, bold=True, font=FONT_TITLE, name="s10_on")
    add_text(s10, 8.47, 4.38, 3.90, 0.96,
             "RV aktual = 0,10 vs Prediksi = 0,15 (+0,05).\nJauh lebih ditoleransi, sementara Patton (2011) membuktikan urutan model tetap konsisten meski RV berderau.",
             size=10.6, color=PLATINUM, font=FONT_BODY, line_spacing=1.24, name="s10_od")

    add_glass_card(s10, 3.58, 5.72, 9.05, 1.02, fill_hex=CARD_ELEV_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=52000, line_pt=0.9, rad_val=0.08, name="s10_a1")
    add_text(s10, 3.84, 5.84, 8.55, 0.22, "AMANDEMEN DATA A1  •  ATURAN KELENGKAPAN BAR HARIAN",
             size=9.2, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s10_a1h")
    add_text(s10, 3.84, 6.10, 8.55, 0.54,
             "Hari dengan < 20 bar dieliminasi (19 Feb 2020 = 19 bar dibuang karena outage Binance); hari dengan 20–23 bar dipertahankan → menghasilkan total 2.464 hari observasi valid.",
             size=10.6, color=PLATINUM, font=FONT_BODY, line_spacing=1.22, name="s10_a1t")
    set_notes(s10, "Slide 10: Jelaskan kontras QLIKE 0,307 vs 0,072 & Amandemen A1.")

    # =========================================================================
    # SLIDE 11: BAB II (03) — ARSITEKTUR SEL LSTM (GAMBAR 2.1)
    # =========================================================================
    s11 = slides[10]
    add_chrome(
        s11, "02 / LANDASAN TEORI",
        "Arsitektur Sel LSTM (Gambar 2.1)",
        "Bagaimana mekanisme tiga gerbang & jalur Cell State menangkap memori jangka pendek–menengah volatilitas.",
        11, bgs["content"], slides, stepper_specs=bab2_steps(2)
    )
    add_hex_queue_sidebar(s11, 2, slides)

    add_glass_card(s11, 3.58, 1.48, 5.15, 5.26, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="s11_img_card")
    add_text(s11, 3.82, 1.68, 4.65, 0.24, "GAMBAR 2.1  •  DIAGRAM INTERNAL SEL LSTM",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s11_ih")
    add_glass_card(s11, 3.82, 2.02, 4.67, 3.22, fill_hex=LIGHT_MAT_HEX, fill_alpha=98000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=46000, line_pt=0.9, rad_val=0.03, name="s11_imat")
    add_pic_fit(s11, G21_PATH, 3.90, 2.08, 4.51, 3.10, name="gambar_2_1_lstm")
    add_text(s11, 3.82, 5.38, 4.67, 1.18,
             "Jalur horizontal atas Cell State (c_t) membawa informasi memori jangka panjang melintasi jendela lookback L hari secara linier agar bebas dari masalah vanishing gradient RNN klasik.",
             size=10.5, color=PLATINUM, font=FONT_BODY, line_spacing=1.24, name="s11_icap")

    gates = [
        ("1. FORGET GATE (f_t)", False, "Memutuskan seberapa besar memori volatilitas lama c_(t−1) yang harus dipertahankan atau dilupakan berdasarkan input saat ini (σ ∈ [0,1])."),
        ("2. INPUT GATE (i_t & c̃_t)", True, "Menyeleksi sinyal guncangan return & range baru (aktivasi σ & tanh) untuk memperbarui status memori."),
        ("3. CELL STATE UPDATE (c_t)", False, "Menggabungkan memori lama tersaring dan informasi baru: c_t = f_t ⊙ c_(t−1) + i_t ⊙ c̃_t."),
        ("4. OUTPUT GATE (o_t & h_t)", True, "Menyaring keadaan sel menjadi hidden state h_t yang diteruskan ke lapisan Linear untuk memproyeksikan log RV(t+1)."),
    ]
    for i, (ghdr, is_rose, gtxt) in enumerate(gates):
        gy = 1.48 + i * 1.34
        add_glass_card(s11, 8.92, gy, 3.71, 1.22,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_ELEV_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=50000, line_pt=0.9, rad_val=0.06, name=f"s11_gc_{i}")
        add_text(s11, 9.12, gy + 0.14, 3.30, 0.24, ghdr,
                 size=9.5, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s11_gh_{i}")
        add_text(s11, 9.12, gy + 0.42, 3.30, 0.72, gtxt,
                 size=10.0, color=PLATINUM, font=FONT_BODY, line_spacing=1.18, name=f"s11_gt_{i}")
    set_notes(s11, "Slide 11: Tunjukkan aliran 3 gerbang LSTM pada Gambar 2.1 naskah.")

    # =========================================================================
    # SLIDE 12: BAB II (04) — 4 MODEL PEMBANDING (TABEL 3.4)
    # =========================================================================
    s12 = slides[11]
    add_chrome(
        s12, "02 / LANDASAN TEORI",
        "Empat Model Pembanding / Baseline (Tabel 3.4)",
        "Semua pembanding dievaluasi pada grid tanggal & panjang deret 273 hari 2026 yang identik.",
        12, bgs["content"], slides, stepper_specs=bab2_steps(3)
    )
    add_hex_queue_sidebar(s12, 3, slides)

    baselines = [
        ("01  •  PERSISTENCE", "PRIMER (UJI FORMAL)", False,
         "Random Walk Tanpa Parameter:\n\nlog RV_pred(t+1) = log RV(t)\n\nBerfungsi sebagai sanity check minimum. Jika LSTM gagal mengungguli baseline ini, model tidak memberi nilai tambah di atas nilai hari terakhir."),
        ("02  •  HAR-RV (CORSI)", "PRIMER (UJI FORMAL)", True,
         "Regresi OLS 3 Skala Horizon:\n\n• log RV harian (lag 1)\n• Rata-rata 7 hari (mingguan)\n• Rata-rata 22 hari (bulanan)\n\nDikalibrasi penuh pada Train Pool (2020–2025) sebagai benchmark ekonometrika terkuat."),
        ("03  •  GARCH(1,1)", "SEKUNDER (DESKRIPTIF)", False,
         "Varians Bersyarat QML:\n\nσ²_t = ω + α·ε²_(t−1) + β·σ²_(t−1)\n\nDiestimasi dari return harian dengan expanding window dan refit bulanan untuk mencerminkan klastering parametrik."),
        ("04  •  LSTM UNTUNED", "SEKUNDER (ABLASI OPTUNA)", True,
         "Konfigurasi Heuristik Baku:\n\n• lookback=21, units=64, layers=1\n• dropout=0,20, lr=10⁻³, batch=32\n\nDilatih identik pada 5 seed tetap agar mengisolasi kontribusi nyata dari optimasi Optuna TPE."),
    ]
    for i, (bhdr, brole, is_rose, bdesc) in enumerate(baselines):
        col, row = i % 2, i // 2
        bx = 3.58 + col * 4.62
        by = 1.48 + row * 2.70
        add_glass_card(s12, bx, by, 4.43, 2.52,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_DARK_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=52000, line_pt=0.95, rad_val=0.05, name=f"s12_bc_{i}")
        add_text(s12, bx + 0.24, by + 0.18, 2.30, 0.24, bhdr,
                 size=10.2, color=IVORY, bold=True, font=FONT_MONO, name=f"s12_bh_{i}")
        add_pill(s12, bx + 2.50, by + 0.16, 1.72, 0.26, brole, None, f"s12_bp_{i}", active=True, rose=is_rose)
        add_text(s12, bx + 0.24, by + 0.56, 3.95, 1.80, bdesc,
                 size=10.3, color=PLATINUM, font=FONT_BODY, line_spacing=1.22, name=f"s12_bd_{i}")
    set_notes(s12, "Slide 12: Jelaskan 2 baseline primer vs 2 baseline sekunder Tabel 3.4.")

    # =========================================================================
    # SLIDE 13: BAB II (05) — KERANGKA PEMIKIRAN & DECISION LOOP (GAMBAR 2.2)
    # =========================================================================
    s13 = slides[12]
    add_chrome(
        s13, "02 / LANDASAN TEORI",
        "Kerangka Pemikiran & Decision Loop (Gambar 2.2)",
        "Enam tahap alur konseptual dengan umpan balik adaptif Optuna sebelum pelatihan model final.",
        13, bgs["content"], slides, stepper_specs=bab2_steps(4)
    )
    add_hex_queue_sidebar(s13, 4, slides)

    add_glass_card(s13, 3.58, 1.48, 3.85, 5.26, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="s13_ic")
    add_text(s13, 3.80, 1.66, 3.40, 0.24, "GAMBAR 2.2  •  KERANGKA KONSEPTUAL",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s13_ih")
    add_glass_card(s13, 3.80, 1.98, 3.41, 4.54, fill_hex=LIGHT_MAT_HEX, fill_alpha=98000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=46000, line_pt=0.9, rad_val=0.03, name="s13_imat")
    add_pic_fit(s13, G22_PATH, 3.86, 2.04, 3.29, 4.42, name="gambar_2_2_kerangka")

    loop_cards = [
        ("TAHAP 1–2  •  MASALAH, 81 ARSIP & 6 FITUR", False,
         "Menjawab ketidakstabilan harga nominal & celah model linier lewat ekstraksi 6 fitur kausal log RV yang bebas kebocoran masa depan."),
        ("TAHAP 3  •  PARTISI 3-BLOK & PURGE GAP", True,
         "Memisahkan Dev (2020–2023), Train Pool (2020–2025), & Evaluasi 2026 lengkap dengan jeda purge gap (lookback + 1) antar fold CV."),
        ("TAHAP 4  •  OPTUNA TPE & DECISION DIAMOND", False,
         "50 trial 5-fold CV dievaluasi; bila kriteria konvergensi QLIKE belum tercapai → Decision Loop mengembalikan sinyal untuk memperbarui distribusi TPE."),
        ("TAHAP 5–6  •  PELATIHAN FINAL & UJI H0/H1", True,
         "Model terpilih dilatih di Train Pool (90%/10%) bersama 4 baseline, lalu diuji inferensial pada 273 hari 2026 via DM HAC lag 5 & Bootstrap."),
    ]
    for i, (lh, is_rose, ld) in enumerate(loop_cards):
        ly = 1.48 + i * 1.34
        add_glass_card(s13, 7.62, ly, 5.01, 1.22,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_ELEV_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=50000, line_pt=0.9, rad_val=0.06, name=f"s13_lc_{i}")
        add_text(s13, 7.84, ly + 0.14, 4.58, 0.24, lh,
                 size=9.5, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s13_lh_{i}")
        add_text(s13, 7.84, ly + 0.42, 4.58, 0.72, ld,
                 size=10.3, color=PLATINUM, font=FONT_BODY, line_spacing=1.20, name=f"s13_ld_{i}")
    set_notes(s13, "Slide 13: Jelaskan fungsi panah Decision Diamond di Gambar 2.2.")

    # =========================================================================
    # SLIDE 14: BAB II (06) — HIPOTESIS H0 VS H1 & PROTOKOL INFERENSI
    # =========================================================================
    s14 = slides[13]
    add_chrome(
        s14, "02 / LANDASAN TEORI",
        "Hipotesis Penelitian (H0 vs H1) & Uji Statistik",
        "Pasangan hipotesis berarah pada selisih kerugian d_t = L_QLIKE(LSTM-Optuna) − L_QLIKE(Baseline).",
        14, bgs["content"], slides, stepper_specs=bab2_steps(5)
    )
    add_hex_queue_sidebar(s14, 5, slides)

    add_glass_card(s14, 3.58, 1.48, 4.42, 2.52, fill_hex=CARD_RUBY_HEX, fill_alpha=88000,
                   rim_hex=RIM_ROSE_HEX, rim_alpha=64000, line_pt=1.0, rad_val=0.05, name="s14_h0_c")
    add_text(s14, 3.84, 1.68, 3.90, 0.24, "HIPOTESIS NOL  (H0)",
             size=9.8, color=CORAL_ROSE, bold=True, font=FONT_MONO, name="s14_h0_t")
    add_text(s14, 3.84, 2.00, 3.90, 0.42, "H0 : E[d_t] ≥ 0",
             size=22, color=IVORY, bold=True, font=FONT_MONO, name="s14_h0_f")
    add_text(s14, 3.84, 2.52, 3.90, 1.32,
             "LSTM-Optuna tidak menghasilkan QLIKE yang lebih rendah secara signifikan dibanding Persistence dan HAR-RV pada periode evaluasi 2026.",
             size=10.8, color=PLATINUM, font=FONT_BODY, line_spacing=1.25, name="s14_h0_d")

    add_glass_card(s14, 8.21, 1.48, 4.42, 2.52, fill_hex=CARD_GOLD_HEX, fill_alpha=88000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=68000, line_pt=1.05, rad_val=0.05, name="s14_h1_c")
    add_text(s14, 8.47, 1.68, 3.90, 0.24, "HIPOTESIS ALTERNATIF  (H1)",
             size=9.8, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s14_h1_t")
    add_text(s14, 8.47, 2.00, 3.90, 0.42, "H1 : E[d_t] < 0",
             size=22, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s14_h1_f")
    add_text(s14, 8.47, 2.52, 3.90, 1.32,
             "LSTM-Optuna menghasilkan QLIKE lebih rendah (selisih d_t negatif) secara signifikan dibanding kedua baseline primer pada 2026.",
             size=10.8, color=PLATINUM, font=FONT_BODY, line_spacing=1.25, name="s14_h1_d")

    add_glass_card(s14, 3.58, 4.20, 4.42, 2.54, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.05, name="s14_dm_c")
    add_text(s14, 3.84, 4.42, 3.90, 0.24, "UJI DIEBOLD–MARIANO SATU SISI",
             size=9.8, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s14_dm_h")
    add_bullets(s14, 3.84, 4.76, 3.90, 1.82, [
        ("Koreksi HAC Newey–West Lag 5:", "Menangani autokorelasi residual galat harian pada taraf signifikansi α = 0,05."),
        ("2 Pasangan Primer:", "d1,t (vs Persistence) & d2,t (vs HAR-RV); GARCH & Untuned dilaporkan deskriptif."),
    ], size=10.3, color=PLATINUM, accent=GOLD, space_after=6, line_spacing=1.20, name="s14_dm_b")

    add_glass_card(s14, 8.21, 4.20, 4.42, 2.54, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.05, name="s14_bs_c")
    add_text(s14, 8.47, 4.42, 3.90, 0.24, "MOVING-BLOCK BOOTSTRAP & VERDICT",
             size=9.8, color=CORAL_ROSE, bold=True, font=FONT_MONO, name="s14_bs_h")
    add_bullets(s14, 8.47, 4.76, 3.90, 1.82, [
        ("Resampling Blok 20 × 10.000:", "Menjaga struktur ketergantungan temporal; batas atas 95% CI harus < 0."),
        ("Klasifikasi Apriori & 5 Seed:", "Verdict Positive / Mixed / Negative dikunci di atas seed (42, 123, 2024, 7, 99)."),
    ], size=10.3, color=PLATINUM, accent=CORAL_ROSE, space_after=6, line_spacing=1.20, name="s14_bs_b")
    set_notes(s14, "Slide 14: Kontras Gold H1 (< 0) vs Merah Hati H0 (>= 0).")

    # =========================================================================
    # SLIDE 15: SECTION GATE — BAB III METODE PENELITIAN
    # =========================================================================
    add_section_gate(
        slides[14], 15, 3, "METODE PENELITIAN",
        "Desain eksperimental komputasional kuantitatif berdisiplin anti-leakage: akuisisi 81 arsip BTC/USDT, 6 fitur kausal (Tabel 3.1), partisi 3-blok (Tabel 3.2), ruang pencarian Optuna (Tabel 3.3), 4 benteng kebocoran, alur 8 tahap (Gambar 3.1), 34 unit test, dan jadwal 16 minggu.",
        [("16", "Data & 6 Fitur (3.1)", slides[15]),
         ("17", "Split (3.2) & Optuna (3.3)", slides[16]),
         ("18", "4 Benteng Anti-Leakage", slides[17]),
         ("19", "Alur 3.1 & 34 Tests", slides[18]),
         ("20", "Jadwal 3.6 & Q&A", slides[19])],
        slides, bgs
    )
    set_notes(slides[14], "Gerbang BAB III Metode Penelitian.")

    bab3_steps = lambda active: [
        ("01 Fitur", slides[15], active == 0),
        ("02 Optuna", slides[16], active == 1),
        ("03 Anti-Bocor", slides[17], active == 2),
        ("04 Alur+Test", slides[18], active == 3),
        ("05 Jadwal", slides[19], active == 4),
    ]

    # =========================================================================
    # SLIDE 16: BAB III (01) — DATASET 81 ARSIP & 6 FITUR KAUSAL (TABEL 3.1)
    # =========================================================================
    s16 = slides[15]
    add_chrome(
        s16, "03 / METODE PENELITIAN",
        "Dataset 81 Arsip BTC/USDT & Enam Fitur Kausal (Tabel 3.1)",
        "Semua fitur hanya memakai observasi hingga hari t guna memprediksi log RV(t+1) tanpa melihat masa depan.",
        16, bgs["content"], slides, stepper_specs=bab3_steps(0)
    )
    add_glass_card(s16, 0.70, 1.48, 11.93, 0.78, fill_hex=CARD_GOLD_HEX, fill_alpha=86000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=58000, line_pt=1.0, rad_val=0.14, name="s16_kpi")
    add_text(s16, 0.96, 1.56, 11.40, 0.62,
             "SPOT BTC/USDT BINANCE VISION (1 JAN 2020 – 30 SEP 2026)  •  81 ARSIP BULANAN SHA-256  •  AMANDEMEN A1 → 2.464 HARI VALID",
             size=11.0, color=GOLD_LIGHT, bold=True, font=FONT_MONO,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, name="s16_kpi_txt")

    feats = [
        ("FITUR 01", "log RV_t", "ln(RV_t + 10⁻¹²)", "Persistensi volatilitas realized variance harian dari penjumlahan kuadrat return intrahari 1 jam.", False),
        ("FITUR 02", "log range_t", "ln(max_h H / min_h L)", "Mengukur dispersi rentang harga tertinggi ke terendah sepanjang bar intrahari hari t.", True),
        ("FITUR 03", "log volume_t", "ln(Σ V_(t,h) + 10⁻¹²)", "Intensitas total aktivitas transaksi perdagangan spot harian BTC/USDT dalam 24 jam.", False),
        ("FITUR 04", "log absret_t", "ln(|ln(C_t / C_(t−1))| + 10⁻¹²)", "Menangkap besaran kejutan (shock) perubahan return penutupan dari hari sebelumnya.", True),
        ("FITUR 05", "rv_mean_5_t", "mean(log RV_(t−4..t))", "Komponen rata-rata bergerak kausal jangka pendek (5 hari kalender aktif terakhir).", False),
        ("FITUR 06", "rv_mean_22_t", "mean(log RV_(t−21..t))", "Komponen rata-rata bergerak kausal jangka menengah/bulanan (22 hari terakhir).", True),
    ]
    for i, (ftag, fnm, fform, fdesc, is_rose) in enumerate(feats):
        col, row = i % 3, i // 3
        fx = 0.70 + col * 4.08
        fy = 2.46 + row * 2.20
        add_glass_card(s16, fx, fy, 3.78, 2.02,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_DARK_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=50000, line_pt=0.9, rad_val=0.05, name=f"s16_fc_{i}")
        add_text(s16, fx + 0.22, fy + 0.16, 1.25, 0.22, ftag,
                 size=8.8, color=ROSE_MUTED, bold=True, font=FONT_MONO, name=f"s16_ft_{i}")
        add_text(s16, fx + 1.48, fy + 0.16, 2.08, 0.24, fnm,
                 size=10.5, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True,
                 font=FONT_MONO, align=PP_ALIGN.RIGHT, name=f"s16_fn_{i}")
        add_text(s16, fx + 0.22, fy + 0.48, 3.34, 0.36, fform,
                 size=11.5, color=IVORY, bold=True, font=FONT_MONO, name=f"s16_ff_{i}")
        add_text(s16, fx + 0.22, fy + 0.92, 3.34, 0.96, fdesc,
                 size=10.2, color=PLATINUM, font=FONT_BODY, line_spacing=1.22, name=f"s16_fd_{i}")
    set_notes(s16, "Slide 16: Jelaskan ke-6 fitur Tabel 3.1 beserta konstanta 10^-12.")

    # =========================================================================
    # SLIDE 17: BAB III (02) — PARTISI 3-BLOK (TABEL 3.2) & RUANG OPTUNA (TABEL 3.3)
    # =========================================================================
    s17 = slides[16]
    add_chrome(
        s17, "03 / METODE PENELITIAN",
        "Partisi Temporal (Tabel 3.2) & Ruang Pencarian Optuna (Tabel 3.3)",
        "Pembagian waktu ketat tanpa acak serta domain 6 hyperparameter dalam 50 trial Bayesian TPE.",
        17, bgs["content"], slides, stepper_specs=bab3_steps(1)
    )
    add_glass_card(s17, 0.70, 1.48, 11.93, 2.08, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="s17_split_card")
    add_text(s17, 0.96, 1.66, 11.40, 0.24, "TABEL 3.2  •  PARTISI TEMPORAL KRONOLOGIS (TOTAL 2.464 HARI VALID)",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s17_sh")
    blocks = [
        (0.96, 6.26, CARD_GOLD_HEX, RIM_GOLD_HEX, "PENGEMBANGAN  (1.460 HARI)", "1 Jan 2020 – 31 Des 2023 • Eksklusif 5-Fold Purged CV & HPO Optuna TPE"),
        (7.30, 3.32, CARD_ELEV_HEX, RIM_WINE_HEX, "VAL / TRAIN POOL  (731 HARI)", "2024–2025 → Train Pool 2.191 (90% Fit / 10% ES)"),
        (10.70, 1.67, CARD_RUBY_HEX, RIM_ROSE_HEX, "UJI  (273 HARI)", "1 Jan – 30 Sep 2026"),
    ]
    for i, (bx, bw, bfill, brim, btit, bsub) in enumerate(blocks):
        add_glass_card(s17, bx, 2.02, bw, 0.78, fill_hex=bfill, fill_alpha=88000,
                       rim_hex=brim, rim_alpha=68000, line_pt=1.0, rad_val=0.14, name=f"s17_blk_{i}")
        add_text(s17, bx + 0.08, 2.08, bw - 0.16, 0.30, btit,
                 size=9.5 if i < 2 else 9.0, color=IVORY, bold=True, font=FONT_MONO,
                 align=PP_ALIGN.CENTER, name=f"s17_bt_{i}")
        add_text(s17, bx + 0.08, 2.40, bw - 0.16, 0.30, bsub,
                 size=8.8 if i < 2 else 8.6, color=PLATINUM, font=FONT_BODY,
                 align=PP_ALIGN.CENTER, name=f"s17_bs_{i}")
    add_text(s17, 0.96, 2.94, 11.40, 0.48,
             "Catatan Penting (Tabel 3.2): Blok 2024–2025 berpartisipasi dalam Train Pool gabungan (2020–2025 = 2.191 baris, 90% awal fit / 10% akhir early stopping), sehingga tidak diklaim sebagai set evaluasi independen murni.",
             size=10.0, color=PLATINUM, font=FONT_BODY, name="s17_note")

    add_text(s17, 0.70, 3.74, 11.93, 0.26, "TABEL 3.3  •  RUANG PENCARIAN OPTUNA TPE (50 TRIAL + MEDIANPRUNER)",
             size=9.8, color=GOLD, bold=True, font=FONT_MONO, name="s17_op_h")
    hparams = [
        ("lookback (L)", "10 – 30 hari", "Integer, langkah 1 (menentukan purge gap L + 1)", False),
        ("units (U)", "16 – 128 sel", "Integer per lapisan tersembunyi LSTM", True),
        ("num_layers", "1 atau 2 lapis", "Kedalaman tumpukan lapisan LSTM", False),
        ("dropout (p)", "0,05 – 0,40", "Langkah diskret 0,05 untuk regularisasi", True),
        ("learning_rate", "3×10⁻⁴ – 2×10⁻³", "Skala logaritmik optimizer Adam", False),
        ("batch_size", "{16, 32, 64}", "Pilihan kategorikal ukuran mini-batch", True),
    ]
    for i, (hnm, hrng, hdsc, is_rose) in enumerate(hparams):
        col, row = i % 3, i // 3
        hx = 0.70 + col * 4.08
        hy = 4.10 + row * 1.38
        add_glass_card(s17, hx, hy, 3.78, 1.24,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_ELEV_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=50000, line_pt=0.9, rad_val=0.08, name=f"s17_hp_{i}")
        add_text(s17, hx + 0.20, hy + 0.14, 1.60, 0.24, hnm,
                 size=10.0, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s17_hn_{i}")
        add_text(s17, hx + 1.82, hy + 0.14, 1.76, 0.28, hrng,
                 size=10.8, color=IVORY, bold=True, font=FONT_TITLE, align=PP_ALIGN.RIGHT, name=f"s17_hr_{i}")
        add_text(s17, hx + 0.20, hy + 0.52, 3.38, 0.60, hdsc,
                 size=10.0, color=PLATINUM, font=FONT_BODY, line_spacing=1.20, name=f"s17_hd_{i}")
    set_notes(s17, "Slide 17: Jelaskan Tabel 3.2 & Tabel 3.3 beserta peran Train Pool 2024-2025.")

    # =========================================================================
    # SLIDE 18: BAB III (03) — 4 BENTENG ANTI-DATA LEAKAGE (DEDICATED FLOW)
    # =========================================================================
    s18 = slides[17]
    add_chrome(
        s18, "03 / METODE PENELITIAN",
        "Empat Benteng Kendali Anti-Data Leakage (Bab III.I)",
        "Desain berlapis guna menjamin tidak ada informasi masa depan yang menyusup ke pelatihan maupun validasi.",
        18, bgs["content"], slides, stepper_specs=bab3_steps(2)
    )
    shields = [
        ("01", "PARTISI\nKRONOLOGIS MURNI", False,
         "Aturan Ketat:", "Data deret waktu tidak pernah diacak (random K-fold dilarang keras).",
         "Pelatihan selalu mendahului validasi secara historis di seluruh fold CV maupun Train Pool."),
        ("02", "PURGE GAP\nLOOKBACK + 1", True,
         "Mekanisme Jeda:", "Menyisipkan jarak (lookback + 1) hari antara ujung train fold dan awal val fold.",
         "Mencegah tumpang-tindih sekuens input sekuensial serta memutus autokorelasi lag pertama."),
        ("03", "STANDARDSCALER\nPER FOLD AKTIF", False,
         "Fit Parameter Lokal:", "Mean (μ) & deviasi standar (σ) fitur hanya dihitung dari data latih fold aktif.",
         "Blok validasi & evaluasi 2026 hanya ditransformasi memakai statistik latih masa lalu."),
        ("04", "ISOLASI HPO &\nEVALUASI 2026", True,
         "Kunci Apriori:", "Optuna TPE 50 trial hanya boleh melihat blok Pengembangan 2020–2023.",
         "Data Evaluasi 2026 (273 hari) dikunci di luar proses pencarian hyperparameter terbaik."),
    ]
    for i, (snum, stit, is_rose, slead, sbody1, sbody2) in enumerate(shields):
        sx = 0.70 + i * 3.04
        bcol = CORAL_ROSE if is_rose else GOLD
        add_glass_card(s18, sx, 1.56, 2.82, 4.98,
                       fill_hex=CARD_RUBY_HEX if is_rose else CARD_DARK_HEX, fill_alpha=86000,
                       rim_hex=RIM_ROSE_HEX if is_rose else RIM_GOLD_HEX,
                       rim_alpha=54000, line_pt=0.95, rad_val=0.05, name=f"s18_sc_{i}")
        add_bar(s18, sx + 0.24, 1.56, 1.00, 0.05, bcol, radius=True, rad_val=0.5, name=f"s18_sb_{i}")
        add_text(s18, sx + 0.24, 1.82, 1.20, 0.48, snum,
                 size=30, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_TITLE, name=f"s18_sn_{i}")
        add_text(s18, sx + 0.24, 2.40, 2.34, 0.60, stit,
                 size=11.6, color=IVORY, bold=True, font=FONT_TITLE, line_spacing=1.18, name=f"s18_st_{i}")
        add_glass_card(s18, sx + 0.20, 3.18, 2.42, 1.50,
                       fill_hex=CARD_DARK_HEX if is_rose else CARD_GOLD_HEX,
                       fill_alpha=82000, rim_hex=RIM_WINE_HEX, rim_alpha=46000,
                       line_pt=0.8, rad_val=0.08, name=f"s18_si_{i}")
        add_text(s18, sx + 0.32, 3.30, 2.18, 0.24, slead,
                 size=9.2, color=CORAL_ROSE if is_rose else GOLD_LIGHT, bold=True, font=FONT_MONO, name=f"s18_sl_{i}")
        add_text(s18, sx + 0.32, 3.56, 2.18, 1.00, sbody1,
                 size=10.2, color=IVORY, font=FONT_BODY, line_spacing=1.22, name=f"s18_sd1_{i}")
        add_text(s18, sx + 0.24, 4.86, 2.34, 1.44, sbody2,
                 size=10.4, color=PLATINUM, font=FONT_BODY, line_spacing=1.24, name=f"s18_sd2_{i}")
        if i < 3:
            add_text(s18, sx + 2.82, 3.80, 0.22, 0.40, "›",
                     size=22, color=GOLD, bold=True, font=FONT_TITLE, align=PP_ALIGN.CENTER, name=f"s18_arr_{i}")
    set_notes(s18, "Slide 18: Empat benteng pencegahan kebocoran data masa depan.")

    # =========================================================================
    # SLIDE 19: BAB III (04) — ALUR 8 TAHAPAN (GAMBAR 3.1) & 34 UNIT TEST
    # =========================================================================
    s19 = slides[18]
    add_chrome(
        s19, "03 / METODE PENELITIAN",
        "Alur 8 Tahapan Komputasional (Gambar 3.1) & 34 Unit Test",
        "Prosedur eksekusi terstruktur dari pengunduhan data hingga pengujian integritas kode via pytest.",
        19, bgs["content"], slides, stepper_specs=bab3_steps(3)
    )
    add_glass_card(s19, 0.70, 1.48, 5.15, 5.26, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="s19_ic")
    add_text(s19, 0.94, 1.66, 4.65, 0.24, "GAMBAR 3.1  •  ALUR 8 TAHAPAN PENELITIAN",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s19_ih")
    add_glass_card(s19, 0.94, 1.98, 4.67, 4.54, fill_hex=LIGHT_MAT_HEX, fill_alpha=98000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=46000, line_pt=0.9, rad_val=0.03, name="s19_imat")
    add_pic_fit(s19, G31_PATH, 1.02, 2.04, 4.51, 4.42, name="gambar_3_1_alur")

    add_glass_card(s19, 6.08, 1.48, 6.55, 2.98, fill_hex=CARD_ELEV_HEX, fill_alpha=86000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=50000, line_pt=0.9, rad_val=0.05, name="s19_pipe_c")
    add_text(s19, 6.34, 1.66, 6.05, 0.24, "RINGKASAN EKSEKUSI TAHAP 1–8",
             size=9.8, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="s19_ph")
    add_bullets(s19, 6.34, 2.00, 6.05, 2.34, [
        ("Tahap 1–3 (Data → Fitur):", "81 arsip terverifikasi SHA-256 → Amandemen A1 (2.464 hari) → target log RV & 6 fitur kausal."),
        ("Tahap 4–5 (Split → Optuna):", "Partisi kronologis + purge gap (L+1) → 50 trial TPE CV pada 2020–2023 + loop konvergensi."),
        ("Tahap 6 (Train Pool 90%/10%):", "Fit akhir 2.191 baris dengan 5 seed tetap & 4 model pembanding (Tabel 3.4)."),
        ("Tahap 7–8 (Uji & Pelaporan):", "Penyelarasan indeks prediksi (validate_prediction_alignment) → QLIKE, DM HAC lag 5, Bootstrap 10.000."),
    ], size=10.3, color=PLATINUM, accent=GOLD, space_after=6.5, line_spacing=1.18, name="s19_pb")

    add_glass_card(s19, 6.08, 4.64, 6.55, 2.10, fill_hex=CARD_RUBY_HEX, fill_alpha=86000,
                   rim_hex=RIM_ROSE_HEX, rim_alpha=56000, line_pt=0.95, rad_val=0.05, name="s19_test_c")
    add_text(s19, 6.34, 4.82, 6.05, 0.24, "VERIFIKASI UNIT TEST  •  34 KASUS UJI LULUS 100% (PYTEST)",
             size=9.8, color=CORAL_ROSE, bold=True, font=FONT_MONO, name="s19_th")
    add_bullets(s19, 6.34, 5.14, 6.05, 1.48, [
        ("tests/test_study2.py & test_s2_calendar.py:", "Validasi rumus log RV, fitur kausal, aturan Amandemen A1 (< 20 bar), & alignment indeks."),
        ("tests/test_s2_split_scaler.py & test_s2_analyze.py:", "Audit purge gap lookback+1, isolasi StandardScaler lokal per fold, & kalkulasi QLIKE/DM."),
    ], size=10.2, color=PLATINUM, accent=CORAL_ROSE, space_after=6, line_spacing=1.20, name="s19_tb")
    set_notes(s19, "Slide 19: Tekankan alur 8 tahap & verifikasi 34 kasus uji pytest.")

    # =========================================================================
    # SLIDE 20: JADWAL PENELITIAN (TABEL 3.6) & PENUTUP TERIMA KASIH + Q&A
    # =========================================================================
    s20 = slides[19]
    add_chrome(
        s20, "03 / METODE PENELITIAN  •  PENUTUP",
        "Jadwal Penelitian (Tabel 3.6) & Sesi Tanya Jawab",
        "Matriks pelaksanaan 4 bulan (16 minggu) beserta penutup Seminar Proposal Skripsi.",
        20, bgs["portal"], slides, stepper_specs=bab3_steps(4)
    )
    add_glass_card(s20, 0.70, 1.44, 11.93, 3.16, fill_hex=CARD_DARK_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=54000, line_pt=0.9, rad_val=0.04, name="!!card_schedule")
    add_text(s20, 0.94, 1.54, 4.10, 0.24, "TABEL 3.6  •  JADWAL 16 MINGGU (BULAN 1–4)",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="sched_hdr")
    gx, gw = 5.10, 7.26
    mw = gw / 16.0
    for m in range(1, 17):
        add_text(s20, gx + (m - 1) * mw, 1.54, mw, 0.22, f"M{m}",
                 size=8.2, color=ROSE_MUTED, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, name=f"sched_m_{m}")

    sched_rows = [
        ("1. Studi literatur & perumusan research gap", 1, 4, GOLD_LIGHT),
        ("2. Akuisisi 81 arsip & verifikasi hash SHA-256", 1, 4, GOLD_LIGHT),
        ("3. Rekayasa 6 fitur kausal & kalkulasi RV", 2, 7, GOLD),
        ("4. Partisi data temporal & 4 model baseline", 5, 8, GOLD_LIGHT),
        ("5. Eksperimen HPO Optuna TPE & Purged CV", 6, 11, GOLD),
        ("6. Pelatihan final 5-seed & evaluasi temporal 2026", 9, 12, CORAL_ROSE),
        ("7. Uji statistik Diebold–Mariano & Bootstrap", 11, 15, CRIMSON_ROYAL),
        ("8. Penyusunan laporan & seminar proposal/skripsi", 12, 16, GOLD),
    ]
    for r_i, (rname, m_start, m_end, rcol) in enumerate(sched_rows):
        ry = 1.84 + r_i * 0.325
        add_text(s20, 0.94, ry, 4.08, 0.26, rname, size=9.6, color=PLATINUM, font=FONT_BODY,
                 valign=MSO_ANCHOR.MIDDLE, name=f"sched_lbl_{r_i}")
        add_glass_card(s20, gx, ry + 0.04, gw, 0.20, fill_hex="260608", fill_alpha=88000,
                       rim_hex=RIM_WINE_HEX, rim_alpha=44000, line_pt=0.5, rad_val=0.45, name=f"sched_trk_{r_i}")
        bx = gx + (m_start - 1) * mw
        bw = (m_end - m_start + 1) * mw
        add_bar(s20, bx, ry + 0.04, bw, 0.20, rcol, radius=True, rad_val=0.45, name=f"sched_bar_{r_i}")

    add_glass_card(s20, 0.70, 4.78, 11.93, 1.98, fill_hex=CARD_DARK_HEX, fill_alpha=88000,
                   rim_hex=RIM_GOLD_HEX, rim_alpha=56000, line_pt=1.0, rad_val=0.14, name="!!hero_panel")
    add_unisnu_emblem(s20, cx=1.82, cy=5.77, ring_d=1.64, rot1=380.0, rot2=425.0)
    add_bar(s20, 2.98, 5.14, 0.055, 1.26, GOLD, radius=True, rad_val=0.5, name="!!hero_beam")
    add_text(s20, 3.24, 5.04, 5.20, 0.24, "FINAL SLIDE  •  TERIMA KASIH & SESI TANYA JAWAB",
             size=9.5, color=GOLD_LIGHT, bold=True, font=FONT_MONO, name="close_tag")
    add_text(s20, 3.24, 5.30, 5.20, 0.50, "Terima Kasih & Diskusi Penguji",
             size=24, color=IVORY, bold=True, font=FONT_TITLE, name="close_title")
    add_text(s20, 3.24, 5.84, 5.15, 0.72,
             "Mohon masukan konstruktif, koreksi metodologis, dan arahan Bapak/Ibu Dosen Penguji serta Pembimbing untuk eksekusi Bab IV–V.",
             size=10.5, color=PLATINUM, font=FONT_BODY, line_spacing=1.22, name="close_msg")

    add_glass_card(s20, 8.60, 5.00, 3.80, 1.54, fill_hex=CARD_ELEV_HEX, fill_alpha=86000,
                   rim_hex=RIM_WINE_HEX, rim_alpha=52000, line_pt=0.9, rad_val=0.08, name="close_id_bg")
    add_text(s20, 8.74, 5.10, 3.52, 1.34,
             "Zaini Leon Musthofa Kamal\nNIM. 231240001455 • Teknik Informatika UNISNU\n\nPembimbing: Teguh Tamrin, S.Kom., M.Kom.\nNIY. 4 761220 17 235",
             size=9.8, color=PLATINUM, font=FONT_BODY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
             line_spacing=1.22, name="close_id_txt")
    set_notes(s20, "Slide 20 Penutup: Terima kasih & sesi tanya jawab.")

    os.makedirs(os.path.dirname(OUT_MAIN), exist_ok=True)
    prs.save(OUT_MAIN)
    inject_morph_xml(OUT_MAIN)
    print(f"OK: Royal Oxblood x Champagne Gold 20-Slide PPTX built -> {OUT_MAIN}")


if __name__ == "__main__":
    build_deck()
