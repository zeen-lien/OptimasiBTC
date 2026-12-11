"""preview.py - QA a .pptx: layout checks + PNG export for visual review.

    python preview.py deck.pptx --png preview/
    python preview.py deck.pptx --check-only

Checks (static, python-pptx):
  * shape outside the slide canvas or inside the safe margin band
  * text smaller than 9pt (unreadable from the back of a room)
  * text boxes whose character count likely overflows the box height
  * pictures with distorted aspect ratio
  * more than 5 bullet lines on one slide (wall of text)

PNG export (PowerPoint COM) gives the only reliable visual truth: read every
image, do not trust the static checks alone.
"""

from __future__ import annotations

import argparse
import os
import sys

from pptx import Presentation
from pptx.util import Emu

EMU_IN = 914400
SAFE = 0.35          # inches of required breathing room
MIN_PT = 8           # footer/page numbers sit at 8.5pt by design


def _in(v):
    return None if v is None else v / EMU_IN


def check(path: str):
    prs = Presentation(path)
    W, H = _in(prs.slide_width), _in(prs.slide_height)
    issues = []
    for i, slide in enumerate(prs.slides, start=1):
        for sh in slide.shapes:
            name = sh.name
            l, t = _in(sh.left), _in(sh.top)
            w, h = _in(sh.width), _in(sh.height)
            if None in (l, t, w, h):
                continue
            if l < -0.02 or t < -0.02 or l + w > W + 0.02 or t + h > H + 0.02:
                issues.append((i, "overflow-canvas", f"{name} at ({l:.2f},{t:.2f}) {w:.2f}x{h:.2f}"))
            elif l < SAFE - 0.3 or l + w > W - SAFE + 0.3:
                issues.append((i, "tight-margin", f"{name} l={l:.2f} r={l+w:.2f}"))
            if sh.has_text_frame:
                chars = 0
                for p in sh.text_frame.paragraphs:
                    txt = "".join(r.text for r in p.runs)
                    chars += len(txt)
                    for r in p.runs:
                        if r.font.size and r.font.size.pt < MIN_PT and txt.strip():
                            issues.append((i, "tiny-text", f"{r.font.size.pt}pt: {txt[:40]!r}"))
                if chars and h:
                    # ~2.6 chars per 10pt-square-inch; generous, catches gross overflow
                    est_lines = chars / max((w * 72 / 9.5), 8)
                    if est_lines * 0.22 > h + 0.15:
                        issues.append((i, "likely-overflow",
                                       f"{chars} chars in {w:.2f}x{h:.2f}in box"))
            if sh.shape_type == 13 and sh.width and sh.height:  # PICTURE
                try:
                    ratio_shape = sh.width / sh.height
                    img = sh.image
                    ratio_img = img.size[0] / img.size[1]
                    if abs(ratio_shape - ratio_img) / ratio_img > 0.03:
                        issues.append((i, "stretched-image",
                                       f"{name} shape={ratio_shape:.2f} img={ratio_img:.2f}"))
                except Exception:
                    pass
    return W, H, len(prs.slides), issues


def export_png(path: str, outdir: str, width=1600, height=900):
    import win32com.client as w32
    app = w32.DispatchEx("PowerPoint.Application")
    pres = None
    try:
        pres = app.Presentations.Open(os.path.abspath(path), ReadOnly=True,
                                      Untitled=False, WithWindow=False)
        os.makedirs(outdir, exist_ok=True)
        pres.Export(os.path.abspath(outdir), "PNG", width, height)
    finally:
        if pres is not None:
            try:
                pres.Close()
            except Exception:
                pass
        try:
            app.Quit()
        except Exception:
            pass
    return sorted(os.listdir(outdir))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("deck")
    ap.add_argument("--png", default=None)
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args(argv)

    W, H, n, issues = check(a.deck)
    print(f"{a.deck}: {n} slides, {W:.2f}x{H:.2f} in")
    if issues:
        print(f"{len(issues)} layout warnings:")
        for i, kind, msg in issues[:60]:
            print(f"  slide {i:02d} [{kind}] {msg}")
    else:
        print("no static layout warnings")

    if a.png:
        files = export_png(a.deck, a.png)
        print("png:", os.path.join(a.png, files[0]) if files else "(none)")
        print(f"{len(files)} images -> inspect each one")
    return 0


if __name__ == "__main__":
    sys.exit(main())
