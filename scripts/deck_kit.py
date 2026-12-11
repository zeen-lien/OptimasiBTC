"""deck_kit.py - build modern, editorial-style PowerPoint decks with python-pptx.

Design intent: generous margins, one idea per slide, strong type hierarchy,
hairline rules instead of boxes, one accent colour, real data charts.

Usage:
    from deck_kit import Deck, PALETTES
    d = Deck(PALETTES["midnight"], running_title="Volatility Forecasting")
    d.cover(kicker="SEMPRO", title="...", subtitle="...", meta="...")
    d.bullets(kicker="Latar belakang", title="...", items=[("Head","Detail")])
    d.save("out.pptx")

All geometry is in inches on a 13.333 x 7.5 canvas (16:9).
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------- tokens

@dataclass
class Theme:
    paper: str          # slide background
    ink: str            # primary text
    ink_soft: str       # secondary text
    accent: str         # one accent only
    accent_soft: str    # accent wash / card fill
    line: str           # hairline rules
    card: str           # card fill
    font_display: str = "Segoe UI Variable Display"
    font_body: str = "Segoe UI"


PALETTES = {
    # deep navy + warm amber: academic, high contrast
    "midnight": Theme(
        paper="0B1220", ink="F8FAFC", ink_soft="9FB0C7",
        accent="F5B544", accent_soft="1C2A3F", line="243349", card="121C2B",
    ),
    # light editorial: ivory paper, ink text, deep teal accent
    "ivory": Theme(
        paper="FBFAF7", ink="12161C", ink_soft="5B6672",
        accent="0F766E", accent_soft="E6F2F0", line="DDD9D0", card="FFFFFF",
    ),
    # cool minimal: near-black ink, indigo accent
    "graphite": Theme(
        paper="F4F5F7", ink="111318", ink_soft="5F6672",
        accent="4338CA", accent_soft="E8E7FB", line="D8DBE1", card="FFFFFF",
    ),
    # warm sand + oxblood: for humanities / management
    "sand": Theme(
        paper="F7F3EC", ink="1E1A16", ink_soft="6B625A",
        accent="9F1239", accent_soft="F6E3E8", line="E0D8CB", card="FFFFFF",
    ),
}

W, H = 13.333, 7.5
M = 0.85                     # outer margin
CW = W - 2 * M               # content width


def rgb(hexstr: str) -> RGBColor:
    return RGBColor.from_string(hexstr.replace("#", "").upper())


# ---------------------------------------------------------------- helpers

def _track(run, points: float):
    """Letter-spacing (tracking) in points, via DrawingML spc (1/100 pt)."""
    run.font._rPr.set("spc", str(int(points * 100)))


def _frame(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return tb


def _para(tf, text, *, size, color, bold=False, font=None, first=False,
          space_before=0, space_after=0, line_spacing=None, align=PP_ALIGN.LEFT,
          tracking=None, italic=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    if line_spacing:
        p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    f = r.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = rgb(color)
    if font:
        f.name = font
    if tracking is not None:
        _track(r, tracking)
    return p


def _rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75, radius=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius is not None else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None:
        sh.adjustments[0] = radius
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(line_w)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    sh.text_frame.word_wrap = True
    return sh


def _hairline(slide, x, y, w, color, weight=0.9):
    ln = slide.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w), Inches(y))
    ln.line.color.rgb = rgb(color)
    ln.line.width = Pt(weight)
    return ln


def _cell_borders(cell, color, edges=(), width=0.75):
    """Hairline borders only on the given edges; clears the default table style."""
    from lxml import etree
    from pptx.oxml.ns import qn
    tcPr = cell._tc.get_or_add_tcPr()
    order = ["L", "R", "T", "B"]
    for e in order:
        for old in tcPr.findall(qn(f"a:ln{e}")):
            tcPr.remove(old)
    for e in reversed(order):  # insert at 0 in reverse so order stays L,R,T,B
        ln = etree.SubElement(tcPr, qn(f"a:ln{e}"))
        ln.set("w", str(int(width * 12700)))
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        if e in edges:
            sf = etree.SubElement(ln, qn("a:solidFill"))
            clr = etree.SubElement(sf, qn("a:srgbClr"))
            clr.set("val", color.upper())
        else:
            etree.SubElement(ln, qn("a:noFill"))
        tcPr.remove(ln)
        tcPr.insert(0, ln)


def _strip_table_style(tbl):
    from pptx.oxml.ns import qn
    tblPr = tbl._tbl.tblPr
    for el in tblPr.findall(qn("a:tableStyleId")):
        tblPr.remove(el)
    tblPr.set("firstRow", "0")
    tblPr.set("bandRow", "0")


# ---------------------------------------------------------------- deck

class Deck:
    def __init__(self, theme: Theme, running_title: str = ""):
        self.theme = theme
        self.running = running_title
        self.prs = Presentation()
        self.prs.slide_width = Inches(W)
        self.prs.slide_height = Inches(H)
        self._blank = self.prs.slide_layouts[6]

    # -- primitives -------------------------------------------------
    def _slide(self, bg: str | None = None):
        s = self.prs.slides.add_slide(self._blank)
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(bg or self.theme.paper)
        return s

    def _chrome(self, slide, number=True):
        t = self.theme
        if self.running:
            tb = _frame(slide, M, H - 0.62, CW - 1.0, 0.3)
            _para(tb.text_frame, self.running.upper(), size=8.5, color=t.ink_soft,
                  font=t.font_body, tracking=1.6, first=True)
        if number:
            tb = _frame(slide, W - M - 0.9, H - 0.62, 0.9, 0.3)
            _para(tb.text_frame, f"{len(self.prs.slides._sldIdLst):02d}", size=9,
                  color=t.ink_soft, font=t.font_body, align=PP_ALIGN.RIGHT, first=True)

    def _kicker(self, slide, text, x=M, y=0.72, w=8.0):
        t = self.theme
        tb = _frame(slide, x, y, w, 0.28)
        _para(tb.text_frame, text.upper(), size=10, color=t.accent,
              bold=True, font=t.font_body, tracking=2.2, first=True)

    def _headline(self, slide, text, x=M, y=1.10, w=CW, size=36, color=None):
        t = self.theme
        tb = _frame(slide, x, y, w, 1.5)
        _para(tb.text_frame, text, size=size, color=color or t.ink, bold=True,
              font=t.font_display, line_spacing=1.02, first=True)

    def _note(self, slide, text, y=H - 1.05, x=M, w=CW - 1.0, size=9.5):
        t = self.theme
        tb = _frame(slide, x, y, w, 0.5)
        _para(tb.text_frame, text, size=size, color=t.ink_soft,
              font=t.font_body, line_spacing=1.15, first=True)

    # -- layouts ----------------------------------------------------
    def cover(self, kicker, title, subtitle=None, meta=None):
        t = self.theme
        s = self._slide()
        # accent rule at top-left
        _rect(s, M, 1.05, 0.55, 0.06, fill=t.accent)
        tb = _frame(s, M, 1.35, CW * 0.86, 0.3)
        _para(tb.text_frame, kicker.upper(), size=10.5, color=t.accent, bold=True,
              font=t.font_body, tracking=2.4, first=True)
        tb = _frame(s, M, 1.85, CW * 0.88, 2.9)
        _para(tb.text_frame, title, size=46, color=t.ink, bold=True,
              font=t.font_display, line_spacing=1.0, first=True)
        if subtitle:
            tb = _frame(s, M, 4.30, CW * 0.72, 1.1)
            _para(tb.text_frame, subtitle, size=16, color=t.ink_soft,
                  font=t.font_body, line_spacing=1.35, first=True)
        _hairline(s, M, H - 1.55, CW * 0.28, t.line)
        if meta:
            tb = _frame(s, M, H - 1.35, CW * 0.7, 0.9)
            _para(tb.text_frame, meta, size=10.5, color=t.ink_soft,
                  font=t.font_body, line_spacing=1.4, first=True)
        return s

    def section(self, number, title, subtitle=None):
        t = self.theme
        s = self._slide(bg=t.card)
        tb = _frame(s, M, 2.35, 2.2, 1.4)
        _para(tb.text_frame, number, size=84, color=t.accent, bold=True,
              font=t.font_display, first=True)
        tb = _frame(s, M + 2.3, 2.55, CW - 2.3, 1.6)
        _para(tb.text_frame, title, size=34, color=t.ink, bold=True,
              font=t.font_display, line_spacing=1.05, first=True)
        if subtitle:
            tb = _frame(s, M + 2.3, 4.15, CW - 2.3, 0.9)
            _para(tb.text_frame, subtitle, size=14, color=t.ink_soft,
                  font=t.font_body, line_spacing=1.3, first=True)
        self._chrome(s)
        return s

    def statement(self, kicker, text, note=None):
        """One big sentence. Best slide in the deck: use for the research gap."""
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        tb = _frame(s, M, 2.05, CW * 0.9, 2.8)
        _para(tb.text_frame, text, size=32, color=t.ink, bold=True,
              font=t.font_display, line_spacing=1.18, first=True)
        if note:
            self._note(s, note)
        self._chrome(s)
        return s

    def bullets(self, kicker, title, items, note=None, size=15, gap=0.28):
        """items: list of str, or (head, detail) tuples. Max 4."""
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        self._headline(s, title)
        y = 2.55
        for item in items:
            head, detail = (item, None) if isinstance(item, str) else item
            _rect(s, M, y + 0.11, 0.13, 0.13, fill=t.accent)
            tb = _frame(s, M + 0.42, y, CW - 0.6, 0.5)
            tf = tb.text_frame
            _para(tf, head, size=size + 2, color=t.ink, bold=True,
                  font=t.font_body, first=True, line_spacing=1.15)
            if detail:
                _para(tf, detail, size=size, color=t.ink_soft, font=t.font_body,
                      space_before=3, line_spacing=1.3)
            y += (0.62 if not detail else 1.02) + gap
        if note:
            self._note(s, note)
        self._chrome(s)
        return s

    def kpis(self, kicker, title, stats, note=None):
        """stats: list of (value, label) or (value, label, delta). Max 4."""
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        self._headline(s, title)
        n = len(stats)
        gap = 0.25
        cw = (CW - gap * (n - 1)) / n
        has_delta = any(len(s) > 2 for s in stats)
        card_h = 2.15 if has_delta else 1.75
        for i, stat in enumerate(stats):
            value, label = stat[0], stat[1]
            delta = stat[2] if len(stat) > 2 else None
            x = M + i * (cw + gap)
            _rect(s, x, 2.75, cw, card_h, fill=t.card, line=t.line, radius=0.06)
            tb = _frame(s, x + 0.3, 2.98, cw - 0.6, 0.9)
            _para(tb.text_frame, value, size=38, color=t.accent, bold=True,
                  font=t.font_display, first=True)
            tb = _frame(s, x + 0.3, 3.85, cw - 0.6, 0.75)
            _para(tb.text_frame, label, size=11.5, color=t.ink_soft,
                  font=t.font_body, line_spacing=1.25, first=True)
            if delta:
                tb = _frame(s, x + 0.3, 4.5, cw - 0.6, 0.3)
                _para(tb.text_frame, delta, size=10, color=t.ink,
                      font=t.font_body, first=True)
        if note:
            self._note(s, note)
        self._chrome(s)
        return s

    def chart(self, kicker, title, image_path, caption=None, source=None,
              img_w=CW, img_h=None, img_y=2.45, align="center", max_h=3.6):
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        self._headline(s, title, size=30)
        if img_h is None:
            # fit inside (img_w x max_h) without stretching the chart
            from PIL import Image
            with Image.open(image_path) as im:
                ratio = im.size[1] / im.size[0]
            img_h = img_w * ratio
            if img_h > max_h:
                img_h = max_h
                img_w = max_h / ratio
        x = M if align == "left" else M + (CW - img_w) / 2
        pic = s.shapes.add_picture(image_path, Inches(x), Inches(img_y),
                                   width=Inches(img_w), height=Inches(img_h))
        pic.line.fill.background()
        pic.shadow.inherit = False
        y = img_y + img_h + 0.18
        if caption:
            tb = _frame(s, M, y, CW * 0.8, 0.4)
            _para(tb.text_frame, caption, size=10.5, color=t.ink_soft,
                  font=t.font_body, first=True)
            y += 0.32
        if source:
            tb = _frame(s, M, y, CW * 0.85, 0.35)
            _para(tb.text_frame, source, size=8.5, color=t.ink_soft,
                  font=t.font_body, italic=True, first=True)
        self._chrome(s)
        return s

    def table(self, kicker, title, headers, rows, note=None, col_widths=None,
              font_size=11.5, head_size=10.5, y=2.5, row_h=0.42):
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        self._headline(s, title, size=28)
        nrows, ncols = len(rows) + 1, len(headers)
        height = row_h * nrows
        shape = s.shapes.add_table(nrows, ncols, Inches(M), Inches(y),
                                   Inches(CW), Inches(height))
        tbl = shape.table
        tbl.first_row = False
        tbl.horz_banding = False
        _strip_table_style(tbl)
        if col_widths:
            total = sum(col_widths)
            for i, cwv in enumerate(col_widths):
                tbl.columns[i].width = Emu(int(Inches(CW) * cwv / total))
        for r in range(nrows):
            tbl.rows[r].height = Inches(row_h)
        for c, htxt in enumerate(headers):
            cell = tbl.cell(0, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(t.accent_soft)
            _cell_borders(cell, t.accent, edges=("B",), width=1.4)
            cell.margin_left = cell.margin_right = Inches(0.1)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            _para(tf, htxt, size=head_size, color=t.ink, bold=True,
                  font=t.font_body, tracking=0.6, first=True)
        for r, row in enumerate(rows, start=1):
            for c, val in enumerate(row):
                cell = tbl.cell(r, c)
                cell.fill.solid()
                cell.fill.fore_color.rgb = rgb(t.card if r % 2 else t.paper)
                _cell_borders(cell, t.line,
                              edges=("B",) if r < nrows - 1 else (), width=0.75)
                cell.margin_left = cell.margin_right = Inches(0.1)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame
                tf.word_wrap = True
                _para(tf, str(val), size=font_size,
                      color=t.ink if c == 0 else t.ink_soft,
                      bold=(c == 0), font=t.font_body, first=True)
        if note:
            self._note(s, note, y=min(y + height + 0.3, H - 1.1))
        self._chrome(s)
        return s

    def two_col(self, kicker, title, left_head, left_items,
                right_head, right_items, note=None):
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        self._headline(s, title, size=30)
        colw = (CW - 0.9) / 2
        for idx, (head, items) in enumerate(((left_head, left_items),
                                             (right_head, right_items))):
            x = M + idx * (colw + 0.9)
            _hairline(s, x, 2.55, colw, t.accent, weight=1.4)
            tb = _frame(s, x, 2.72, colw, 0.4)
            _para(tb.text_frame, head.upper(), size=10, color=t.accent, bold=True,
                  font=t.font_body, tracking=1.8, first=True)
            tb = _frame(s, x, 3.15, colw, 2.9)
            tf = tb.text_frame
            for k, it in enumerate(items):
                _para(tf, it, size=13.5, color=t.ink_soft, font=t.font_body,
                      first=(k == 0), space_after=9, line_spacing=1.3)
        if note:
            self._note(s, note)
        self._chrome(s)
        return s

    def timeline(self, kicker, title, steps, note=None):
        """steps: list of (label, caption). 4-6 steps."""
        t = self.theme
        s = self._slide()
        self._kicker(s, kicker)
        self._headline(s, title, size=30)
        n = len(steps)
        y_line = 3.6
        _hairline(s, M + 0.2, y_line, CW - 0.4, t.line, weight=1.2)
        step = (CW - 0.4) / max(n - 1, 1)
        for i, (label, caption) in enumerate(steps):
            x = M + 0.2 + i * step
            _rect(s, x - 0.075, y_line - 0.075, 0.15, 0.15, fill=t.accent)
            tb = _frame(s, x - 0.9, y_line + 0.28, 1.9, 0.35)
            _para(tb.text_frame, label, size=11, color=t.ink, bold=True,
                  font=t.font_body, align=PP_ALIGN.CENTER, first=True)
            tb = _frame(s, x - 0.95, y_line + 0.68, 1.95, 1.2)
            _para(tb.text_frame, caption, size=9.5, color=t.ink_soft,
                  font=t.font_body, align=PP_ALIGN.CENTER, line_spacing=1.25,
                  first=True)
        if note:
            self._note(s, note)
        self._chrome(s)
        return s

    def quote(self, text, attribution=None):
        t = self.theme
        s = self._slide(bg=t.card)
        tb = _frame(s, M + 0.4, 1.9, CW - 0.8, 3.2)
        _para(tb.text_frame, f"\u201c{text}\u201d", size=26, color=t.ink,
              italic=True, font=t.font_display, line_spacing=1.3, first=True)
        if attribution:
            tb = _frame(s, M + 0.4, 5.25, CW - 0.8, 0.4)
            _para(tb.text_frame, f"\u2014 {attribution}", size=11,
                  color=t.ink_soft, font=t.font_body, first=True)
        self._chrome(s)
        return s

    def closing(self, title, subtitle=None, contact=None):
        t = self.theme
        s = self._slide(bg=t.card)
        _rect(s, M, 2.05, 0.55, 0.06, fill=t.accent)
        tb = _frame(s, M, 2.35, CW * 0.8, 1.8)
        _para(tb.text_frame, title, size=40, color=t.ink, bold=True,
              font=t.font_display, line_spacing=1.05, first=True)
        if subtitle:
            tb = _frame(s, M, 4.0, CW * 0.72, 1.0)
            _para(tb.text_frame, subtitle, size=15, color=t.ink_soft,
                  font=t.font_body, line_spacing=1.35, first=True)
        if contact:
            tb = _frame(s, M, H - 1.5, CW * 0.7, 0.4)
            _para(tb.text_frame, contact, size=10.5, color=t.ink_soft,
                  font=t.font_body, first=True)
        return s

    # -- output -----------------------------------------------------
    def save(self, path):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        self.prs.save(path)
        return path


# ---------------------------------------------------------------- charts

def _plt(theme: Theme):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "font.family": "Segoe UI",
        "font.size": 11,
        "axes.edgecolor": "#" + theme.line,
        "axes.labelcolor": "#" + theme.ink_soft,
        "xtick.color": "#" + theme.ink_soft,
        "ytick.color": "#" + theme.ink_soft,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": "#" + theme.line,
        "grid.linewidth": 0.8,
        "grid.alpha": 0.55,
        "figure.dpi": 200,
    })
    return plt


def _save(fig, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fig.savefig(path, transparent=True, bbox_inches="tight", pad_inches=0.06)
    import matplotlib.pyplot as plt
    plt.close(fig)
    return path


def bar_chart(labels, values, path, theme: Theme, ylabel="", highlight=None,
              value_fmt="{:.2f}"):
    plt = _plt(theme)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    colors = ["#" + (theme.accent if (highlight is None or i in highlight)
                     else theme.ink_soft) for i in range(len(labels))]
    bars = ax.bar(labels, values, color=colors, width=0.55)
    for b, v in zip(bars, values):
        ax.annotate(value_fmt.format(v), (b.get_x() + b.get_width() / 2, v),
                    textcoords="offset points", xytext=(0, 6), ha="center",
                    fontsize=10, color="#" + theme.ink)
    ax.set_ylabel(ylabel)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    return _save(fig, path)


def grouped_bar(categories, series, path, theme: Theme, ylabel="",
                value_fmt="{:.2f}"):
    """series: dict name -> list of values, aligned to categories."""
    plt = _plt(theme)
    fig, ax = plt.subplots(figsize=(9.4, 4.2))
    n = len(series)
    width = 0.72 / n
    import numpy as np
    x = np.arange(len(categories))
    shades = [theme.accent, theme.ink_soft, theme.ink]
    for i, (name, vals) in enumerate(series.items()):
        off = (i - (n - 1) / 2) * width
        bars = ax.bar(x + off, vals, width=width * 0.92,
                      label=name, color="#" + shades[i % len(shades)])
        for b, v in zip(bars, vals):
            ax.annotate(value_fmt.format(v), (b.get_x() + b.get_width() / 2, v),
                        textcoords="offset points", xytext=(0, 4), ha="center",
                        fontsize=8.5, color="#" + theme.ink)
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel(ylabel)
    ax.legend(frameon=False, loc="upper right", fontsize=10)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    return _save(fig, path)


def line_chart(x, series, path, theme: Theme, ylabel="", xlabel=""):
    """series: dict name -> list of values aligned to x."""
    plt = _plt(theme)
    fig, ax = plt.subplots(figsize=(9.4, 4.2))
    styles = ["-", "--", ":", "-."]
    shades = [theme.accent, theme.ink_soft, theme.ink]
    for i, (name, vals) in enumerate(series.items()):
        ax.plot(x, vals, styles[i % len(styles)], label=name, linewidth=2.2,
                color="#" + shades[i % len(shades)])
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    ax.legend(frameon=False, loc="best", fontsize=10)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    return _save(fig, path)


def hbar_chart(labels, values, path, theme: Theme, highlight=None,
               value_fmt="{:.3f}"):
    plt = _plt(theme)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    colors = ["#" + (theme.accent if (highlight is None or i in highlight)
                     else theme.ink_soft) for i in range(len(labels))]
    bars = ax.barh(labels, values, color=colors, height=0.55)
    for b, v in zip(bars, values):
        ax.annotate(value_fmt.format(v), (v, b.get_y() + b.get_height() / 2),
                    textcoords="offset points", xytext=(6, 0), va="center",
                    fontsize=10, color="#" + theme.ink)
    ax.invert_yaxis()
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    return _save(fig, path)
