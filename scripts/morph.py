"""PowerPoint Morph support for deck_kit.

Morph is a *transition* that PowerPoint renders by matching objects between two
consecutive slides and interpolating position, size, rotation, colour and shape
geometry. python-pptx has no API for it, so we write the XML directly.

Two things are required for a morph to look right:

1. The transition on the *incoming* slide (``apply_morph``).
2. Object continuity: the same object must exist on both slides. Give shapes an
   explicit name that starts with ``!!`` (``name_shape`` / ``Shape.name``) so
   PowerPoint matches them exactly instead of guessing by similarity.

Everything here is idempotent: re-running replaces an existing transition.
"""

from __future__ import annotations

from lxml import etree
from pptx.oxml.ns import qn

P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P = "http://schemas.openxmlformats.org/presentationml/2006/main"

VALID_OPTIONS = ("byObject", "byWord", "byChar")
VALID_FALLBACK = ("fade", "wipe", "push", "cut")


def _transition_xml(duration_ms: int, option: str, fallback: str, adv_click: bool) -> str:
    if option not in VALID_OPTIONS:
        raise ValueError(f"option must be one of {VALID_OPTIONS}")
    if fallback not in VALID_FALLBACK:
        raise ValueError(f"fallback must be one of {VALID_FALLBACK}")
    adv = "" if adv_click else ' advClick="0"'
    dur = max(200, int(duration_ms))
    return (
        f'<mc:AlternateContent xmlns:mc="{MC}" xmlns:p="{P}" xmlns:p14="{P14}" xmlns:p159="{P159}">'
        f'<mc:Choice Requires="p159">'
        f'<p:transition spd="slow" p14:dur="{dur}"{adv}>'
        f'<p159:morph option="{option}"/>'
        f"</p:transition>"
        f"</mc:Choice>"
        f"<mc:Fallback>"
        f"<p:transition spd=\"slow\"{adv}><p:{fallback}/></p:transition>"
        f"</mc:Fallback>"
        f"</mc:AlternateContent>"
    )


def apply_morph(slide, duration_ms: int = 1100, option: str = "byObject",
                fallback: str = "fade", adv_click: bool = True,
                auto_advance_ms: int | None = None) -> None:
    """Attach a Morph transition to ``slide`` (a pptx Slide object).

    duration_ms     how long the transition runs, 700-1600 reads best.
    option          byObject (default), byWord, byChar.
    fallback        transition used by PowerPoint 2010-2016, which lack Morph.
    auto_advance_ms if set, the slide also advances itself after this delay.
    """
    sld = slide._element  # <p:sld>
    # remove a previous transition so re-runs stay idempotent
    for tag in (qn("p:transition"), f"{{{MC}}}AlternateContent"):
        for old in sld.findall(tag):
            # only strip AlternateContent that actually holds a transition
            if tag.endswith("transition") or b"transition" in etree.tostring(old):
                sld.remove(old)

    frag = etree.fromstring(_transition_xml(duration_ms, option, fallback, adv_click).encode())

    if auto_advance_ms is not None:
        for tr in frag.iter(f"{{{P}}}transition"):
            tr.set("advTm", str(int(auto_advance_ms)))

    # schema order inside <p:sld>: cSld, clrMapOvr, transition, timing, extLst
    anchor = sld.find(qn("p:clrMapOvr"))
    if anchor is None:
        anchor = sld.find(qn("p:cSld"))
    anchor.addnext(frag)


def name_shape(shape, name: str, force: bool = True):
    """Name a shape for exact morph matching.

    force=True prefixes with ``!!`` which tells PowerPoint "this is the same
    object as the one with the same name on the previous slide, morph it".
    """
    if force and not name.startswith("!!"):
        name = "!!" + name
    shape.name = name
    return shape


def has_morph(slide) -> bool:
    return bool(slide._element.findall(f".//{{{P159}}}morph"))


def audit(prs) -> list[str]:
    """Return one line per slide: index, transition kind, shape-name continuity."""
    lines, prev = [], set()
    for i, slide in enumerate(prs.slides, 1):
        xml = etree.tostring(slide._element).decode()
        kind = "morph" if P159 in xml else ("other" if "p:transition" in xml or "AlternateContent" in xml else "none")
        names = {s.name for s in slide.shapes if s.name.startswith("!!")}
        shared = names & prev if i > 1 else set()
        lines.append(f"slide {i:>2}: {kind:<5} named={len(names):<2} shared_with_prev={len(shared)}")
        prev = names
    return lines
