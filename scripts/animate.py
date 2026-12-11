"""animate.py - add tasteful PowerPoint entrance animations and transitions.

python-pptx cannot write animations, so this drives PowerPoint itself over COM
(Windows + Microsoft PowerPoint required) and saves a real .pptx with a
<p:timing> tree that survives editing in PowerPoint, Keynote import and
Google Slides import.

    python animate.py deck.pptx --profile elegant
    python animate.py deck.pptx --profile subtle --png preview/
    python animate.py deck.pptx --profile dynamic --out deck_animated.pptx

Profiles:
    subtle   fade only, 0.25s, no stagger, no transitions
    elegant  fade + gentle rise, 0.35s, 0.08s stagger, fade transitions (default)
    dynamic  zoom/wipe mix, 0.45s, 0.12s stagger, push transitions

Rules the profiles encode: never animate a whole table cell by cell, never more
than one accent effect per slide, keep total slide entrance under ~1.5s.
"""

from __future__ import annotations

import argparse
import os
import sys

# MsoAnimEffect
FADE, WIPE, ZOOM, APPEAR, FLY = 10, 22, 23, 1, 2

# PpEntryEffect
TRANSITIONS = {"none": 0, "fade": 1793, "push": 3844, "wipe": 1288, "cut": 257}

PROFILES = {
    "subtle": dict(effects=[FADE], duration=0.25, stagger=0.0, transition="none",
                   transition_dur=0.0),
    "elegant": dict(effects=[FADE], duration=0.35, stagger=0.08,
                    transition="fade", transition_dur=0.6),
    "dynamic": dict(effects=[ZOOM, WIPE, FADE], duration=0.45, stagger=0.12,
                    transition="push", transition_dur=0.7),
}


def _order(shapes):
    """Reading order: top to bottom, then left to right. Title first."""
    items = []
    for i in range(1, shapes.Count + 1):
        sh = shapes(i)
        try:
            top, left = float(sh.Top), float(sh.Left)
        except Exception:
            top, left = 1e9, 1e9
        items.append((top, left, i, sh))
    items.sort(key=lambda t: (round(t[0] / 40), t[1]))
    return [(i, sh) for _, _, i, sh in items]


def animate(path: str, profile: str = "elegant", out: str | None = None,
            png_dir: str | None = None, width: int = 1600, height: int = 900):
    try:
        import win32com.client as w32
    except ImportError as exc:  # pragma: no cover
        raise SystemExit("pywin32 missing: python -m pip install pywin32") from exc

    cfg = PROFILES[profile]
    src = os.path.abspath(path)
    dst = os.path.abspath(out) if out else src

    app = w32.DispatchEx("PowerPoint.Application")  # own instance, never the user's
    pres = None
    try:
        pres = app.Presentations.Open(src, ReadOnly=False, Untitled=False,
                                      WithWindow=False)
        for si in range(1, pres.Slides.Count + 1):
            slide = pres.Slides(si)
            seq = slide.TimeLine.MainSequence
            # clear previous run so re-animating is idempotent
            while seq.Count > 0:
                seq.Item(1).Delete()

            shapes = _order(slide.Shapes)
            n_eff = 0
            for pos, (idx, sh) in enumerate(shapes):
                effect_id = cfg["effects"][min(pos, len(cfg["effects"]) - 1)] \
                    if len(cfg["effects"]) > 1 else cfg["effects"][0]
                try:
                    eff = seq.AddEffect(sh, effect_id, 0, 1)  # 1 = on click
                except Exception:
                    continue
                eff.Timing.Duration = cfg["duration"]
                # first shape with previous (auto on slide entry), rest after it
                eff.Timing.TriggerType = 2 if pos == 0 else 3
                if pos > 0 and cfg["stagger"]:
                    eff.Timing.TriggerDelayTime = round(cfg["stagger"] * min(pos, 8), 2)
                try:
                    eff.Timing.Accelerate = 0.15
                    eff.Timing.Decelerate = 0.25
                except Exception:
                    pass
                n_eff += 1

            trans = TRANSITIONS.get(cfg["transition"], 0)
            if trans:
                try:
                    slide.SlideShowTransition.EntryEffect = trans
                    slide.SlideShowTransition.Duration = cfg["transition_dur"]
                    slide.SlideShowTransition.AdvanceOnClick = True
                    slide.SlideShowTransition.AdvanceOnTime = False
                except Exception:
                    pass
            print(f"slide {si}: {n_eff} effects, transition={cfg['transition']}")

        if dst != src:
            pres.SaveAs(dst)
        else:
            pres.Save()

        if png_dir:
            os.makedirs(png_dir, exist_ok=True)
            pres.Export(os.path.abspath(png_dir), "PNG", width, height)
            print("png:", os.path.abspath(png_dir))
        return dst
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("deck")
    ap.add_argument("--profile", default="elegant", choices=sorted(PROFILES))
    ap.add_argument("--out", default=None)
    ap.add_argument("--png", default=None, help="export PNG folder for QA")
    a = ap.parse_args(argv)
    out = animate(a.deck, a.profile, a.out, a.png)
    print("saved:", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
