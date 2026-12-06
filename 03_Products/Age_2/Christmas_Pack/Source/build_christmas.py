"""Gyaan Garden - CHRISTMAS ACTIVITY PACK (Age 2), Garden Friends style.

Outline approved by Pankaj (5 Dec 2026): tracing, colouring, dot pages, count 1-2-3,
big & small + matching, cut & paste with grown-up help, bonus certificate + greeting card.
One objective per page. Page 1 cover, page 2 welcome + contents, pages 3-21 activities, 22 Thank you + Terms.

Reuses the Line_Tracing build setup (lanes, css, footer, terms page, PDF export) and the
Garden Friends illustrations (+ the new Christmas set in garden_friends_christmas.py).

Usage:  python build_christmas.py <out_dir> [--size a4|letter|both] [--free] [--pages 3,5] [--name x]
Needs: google-chrome, pypdf.
"""
import argparse
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "03_Products/Age_2/Line_Tracing/Source"))
import build as B                      # noqa: E402  css, footer, terms page, pdf export, mini_sheet
import build_chapters as BC            # noqa: E402  lane(), tag(), panel(), txt()
import garden_friends as G             # noqa: E402
import garden_friends_christmas as X   # noqa: E402,F401  registers the Christmas friends

from build import line, wave, zigzag, chain, trim, AW, AH, DG, MU, CR, BK, GREY, HAIR  # noqa: E402

PRODUCT = "Christmas Activity Pack"
SUBTITLE = "19 Toddler Activities · Trace · Colour · Dot · Count"
AGE = "Age 2 Years"
B.PRODUCT, B.SUBTITLE = PRODUCT, SUBTITLE
YEAR = B.YEAR
CUT = "#5F5F5F"
SPOT = "#8A8A8A"

lane, tag, panel, txt = BC.lane, BC.tag, BC.panel, BC.txt

# v2: the offset colour layer is capped at MAX_OFFSET_MM so big pictures don't look like the colour
# runs outside the outline; cut & paste pieces get no offset at all (they must match their spots).
MAX_OFFSET_MM = 0.0   # v2: no offset colour layer anywhere (looked like colour outside the line)
_place = G.place


def _capped_place(name, cx, cy, size, line_mm=1.0, outline=False, flip=False, offset=True):
    base = G.OFFSET
    G.OFFSET = min(base, MAX_OFFSET_MM / (size / 100.0)) if offset else 0
    try:
        return _place(name, cx, cy, size, line_mm=line_mm, outline=outline, flip=flip)
    finally:
        G.OFFSET = base


G.place = _capped_place


def pic(name, cx, cy, size, outline=False, line_mm=1.0, offset=True):
    return G.place(name, cx, cy, size, line_mm=line_mm, outline=outline, offset=offset)


def poly(verts):
    return chain(*[line(a, b) for a, b in zip(verts, verts[1:])])


def star_verts(cx, cy, R, r):
    v = []
    for i in range(10):
        a = math.radians(-90 + 36 * i)
        rr = R if i % 2 == 0 else r
        v.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return v + [v[0]]


def tree_verts(cx, top, k):
    return [(cx + (x - 50) * k, top + (y - 12) * k) for x, y in X.TREE_PTS] + [(cx, top)]


def d_of(verts, close=True):
    return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in verts) + (" Z" if close else "")


def spot(d, fill="#FFFFFF"):
    """Dashed 'stick it here' / 'dab here' outline."""
    return (f'<path d="{d}" fill="{fill}" stroke="{SPOT}" stroke-width="0.8" stroke-dasharray="2.4 1.8" '
            f'stroke-linejoin="round"/>')


def circ(cx, cy, r):
    return f"M{cx - r:.2f} {cy:.2f} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0 Z"


def cut_rect(x, y, w, h, r=4):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{CUT}" stroke-width="0.7" '
            f'stroke-dasharray="3 2"/>')


SCISSORS = (f'<g fill="none" stroke="{DG}" stroke-width="0.9" stroke-linecap="round">'
            f'<circle cx="-4" cy="-2.6" r="1.9"/><circle cx="-4" cy="2.6" r="1.9"/>'
            f'<path d="M-2.4 -1.6 L5 2.4 M-2.4 1.6 L5 -2.4"/></g>')


def cut_line(y, x0=0, x1=AW):
    return (f'<path d="M{x0} {y} L{x1} {y}" stroke="{CUT}" stroke-width="0.7" stroke-dasharray="3 2"/>'
            f'<g transform="translate({x0 + 8} {y})"><rect x="-7" y="-4.5" width="14" height="9" fill="#fff"/>{SCISSORS}</g>')


def num_bubble(cx, cy, n, r=9):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{DG}" stroke-width="0.8"/>'
            + txt(cx, cy + r * 0.45, str(n), r * 1.35, 800, "Baloo 2", DG, "middle"))


def tree_shape(cx, top, k, fill=None, line_w=1.2, trunk=True):
    out = ""
    if trunk:
        tx, ty = cx - 7 * k, top + (80 - 12) * k
        out += (f'<rect x="{tx:.2f}" y="{ty:.2f}" width="{14 * k:.2f}" height="{13 * k:.2f}" rx="{2 * k:.2f}" '
                f'fill="{MU if fill else "#FFFFFF"}" stroke="{DG}" stroke-width="{line_w}"/>')
    out += (f'<path d="{d_of(tree_verts(cx, top, k))}" fill="{fill or "#FFFFFF"}" stroke="{DG}" stroke-width="{line_w}" '
            f'stroke-linejoin="round"/>')
    return out


# ------------------------------------------------------------------ 1. TRACE
def trace_gift():
    out = ""
    x0, y0, w, h = 50, 30, 86, 76
    out += lane(poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h), (x0, y0)]), 14, "guide")
    out += lane(line((x0 + w / 2, y0 + 17), (x0 + w / 2, y0 + h - 17)), 12, "guide")
    out += bow(x0 + w / 2, y0 - 8, 1.4)
    for cx in (52, 134):
        bx, by, bw, bh = cx - 26, 140, 52, 40
        out += lane(poly([(bx, by), (bx + bw, by), (bx + bw, by + bh), (bx, by + bh), (bx, by)]), 12, "own")
        out += bow(cx, by - 7, 0.9)
    out += BC.your_turn(93, 128, "middle")
    return out


def bow(x, y, s):
    leaf = lambda a: (f'<path d="M0 0 C3.75 -4.8 11.25 -4.8 15 0 C11.25 4.8 3.75 4.8 0 0 Z" fill="{MU}" stroke="{DG}" '  # noqa: E731
                      f'stroke-width="{0.9 / s:.2f}" transform="translate({x} {y}) scale({s}) rotate({a})"/>')
    return leaf(-160) + leaf(-20) + f'<circle cx="{x}" cy="{y}" r="{3.2 * s}" fill="{MU}" stroke="{DG}" stroke-width="0.9"/>'


def cane_pts(x, y0, y1, r):
    hx = x - r
    pts = [(x - 2 * r, y0 + r + 12)] + [(x - 2 * r, y0 + r + 12 - 12 * i / 10) for i in range(1, 11)]
    pts += [(hx + r * math.cos(math.pi - math.pi * i / 40), y0 + r - r * math.sin(math.pi - math.pi * i / 40)) for i in range(1, 41)]
    pts += [(x, y0 + r + (y1 - y0 - r) * i / 40) for i in range(1, 41)]
    return pts


def trace_canes():
    out = ""
    xs = [44, 89, 134, 179]
    for i, x in enumerate(xs):
        own = i == 3
        out += lane(cane_pts(x, 22, 176, 11), 14, "own" if own else "guide")
    out += BC.your_turn(168, 8, "middle")
    return out


def trace_star():
    out = lane(poly(star_verts(93, 60, 53, 23)), 14, "guide")
    for cx in (52, 134):
        out += lane(poly(star_verts(cx, 158, 30, 14.5)), 10, "own")
    out += BC.your_turn(93, 128, "middle")
    return out


def trace_tree():
    out = ""
    k = 1.25
    out += (f'<rect x="{93 - 7 * k:.1f}" y="{10 + 68 * k + 4:.1f}" width="{14 * k:.1f}" height="{9 * k:.1f}" rx="2" '
            f'fill="{MU}" stroke="{DG}" stroke-width="0.9"/>')
    out += lane(poly(tree_verts(93, 10, k)), 13, "guide")
    for cx in (50, 136):
        k2 = 0.8
        out += lane(poly(tree_verts(cx, 127, k2)), 9, "own")
    out += BC.your_turn(93, 128, "middle")
    return out


def gifts_to_tree():
    out = ""
    gens = [lambda a, b: line(a, b), lambda a, b: wave(a, b, 10, 2), lambda a, b: zigzag(a, b, 10, 3)]
    for i, y in enumerate((30, 96, 162)):
        own = i == 2
        A, Bp = (24, y), (162, y)
        out += BC.path_between("gift", A, "xmas_tree", Bp, gens[i](A, Bp), 36, 40, "own" if own else "guide")
        if own:
            out += BC.your_turn(4, y - 26)
    return out


# ------------------------------------------------------------------ 2. COLOUR
def plain(svg):
    """Colouring version: mustard dots and cheeks become white shapes to colour."""
    return (svg.replace(f'fill="{MU}"', f'fill="#FFFFFF" stroke="{DG}" stroke-width="0.9"')
            .replace(f'fill="{G.T["cheek"]}"', 'fill="none"'))


def colour(name, size=188, cy=None):
    return plain(pic(name, AW / 2, cy or AH / 2, size, outline=True, line_mm=1.8))


# ------------------------------------------------------------------ 3. DOT
TREE_DOTS = [(82, 50), (106, 52), (66, 96), (93, 84), (120, 96), (50, 140), (79, 128), (108, 140), (128, 130)]


def dot_tree():
    out = tree_shape(93, 18, 2.0, line_w=1.6)
    out += pic("star", 93, 16, 26)
    for x, y in TREE_DOTS:
        out += spot(circ(x, y + 6, 8))
    return out


def dot_star():
    v = star_verts(93, 100, 86, 37)
    out = f'<path d="{d_of(v)}" fill="none" stroke="{HAIR}" stroke-width="2.2" stroke-linejoin="round"/>'
    pts = []
    for a, b in zip(v, v[1:]):
        pts += [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)]
    for i, (x, y) in enumerate(pts):
        out += spot(circ(x, y, 7.2), "#FFFFFF")
    sx, sy = pts[0]
    out += f'<circle cx="{sx}" cy="{sy}" r="3" fill="{MU}" stroke="{DG}" stroke-width="0.7"/>'
    out += pic("snowflake", 93, 106, 30)
    return out


# ------------------------------------------------------------------ 4. COUNT
def count_gifts():
    out = ""
    for i, n in enumerate((1, 2, 3)):
        y = i * 62
        out += panel(0, y, AW, 56, fill="#FFFFFF")
        span = 118
        for j in range(n):
            cx = 12 + span / 2 + (j - (n - 1) / 2) * 38
            out += pic("gift", cx, y + 28, 34)
        out += f'<path d="M{span + 12} {y + 10} L{span + 12} {y + 46}" stroke="{HAIR}" stroke-width="0.5"/>'
        for k in range(3):
            out += num_bubble(138 + k * 18, y + 28, k + 1, 7.6)
    return out


def colour_balls():
    out = ""
    for i, n in enumerate((1, 2, 3)):
        y = i * 62
        out += panel(0, y, AW, 56, fill="#FFFFFF")
        out += panel(4, y + 4, 44, 48, fill=CR)
        out += txt(26, y + 34, str(n), 26, 800, "Baloo 2", DG, "middle")
        out += "".join(f'<circle cx="{26 + (k - (n - 1) / 2) * 7:.1f}" cy="{y + 45}" r="2.2" fill="{MU}" stroke="{DG}" stroke-width="0.5"/>' for k in range(n))
        for k in range(3):
            out += pic("bauble", 78 + k * 40, y + 28, 40, outline=True, line_mm=1.2)
    return out


# ------------------------------------------------------------------ 5. LOOK & MATCH
def big_small():
    out = ""
    rows_ = [("bell", True), ("xmas_tree", False), ("gift", True)]
    for i, (name, big_left) in enumerate(rows_):
        y = i * 62
        out += panel(0, y, AW, 56, fill="#FFFFFF")
        bx, sx = (50, 136) if big_left else (136, 50)
        out += pic(name, bx, y + 28, 50) + pic(name, sx, y + 34, 24)
    return out


def match_same():
    left = ["bell", "star", "stocking"]
    right = ["star", "stocking", "bell"]
    out = panel(0, 0, 66, AH, fill=CR) + panel(AW - 66, 0, 66, AH, fill=CR)
    for i in range(3):
        y = 32 + i * 61
        out += pic(left[i], 30, y, 40) + pic(right[i], AW - 30, y, 40)
        out += f'<circle cx="58" cy="{y}" r="2.7" fill="{MU}" stroke="{DG}" stroke-width="0.7"/>'
        out += f'<circle cx="{AW - 58}" cy="{y}" r="2.7" fill="#FFFFFF" stroke="{DG}" stroke-width="0.7"/>'
    # worked example: the bell is already joined with a dashed line
    y0, y1 = 32, 32 + 2 * 61
    out += (f'<path d="M61 {y0} L{AW - 61} {y1}" stroke="#7D7D7D" stroke-width="1.06" stroke-dasharray="2.94 4.06" '
            f'stroke-linecap="round"/>')
    return out


# ------------------------------------------------------------------ 6. CUT & PASTE
def paste_star():
    k = 1.3
    out = tree_shape(93, 26, k, fill=G.T["sage"], line_w=1.0)
    out += spot(d_of(star_verts(93, 13, 15, 6.6)))
    spots = [(93, 66), (71, 102), (115, 102)]
    for x, y in spots:
        out += spot(circ(x, y, 10.5))
    out += cut_line(140)
    pieces = [("star", 30, 38), ("bauble", 76, 30), ("bauble", 120, 30), ("bauble", 164, 30)]
    for name, cx, s in pieces:
        out += pic(name, cx, 166, s, offset=False)
        if name == "star":
            out += f'<path d="{d_of(star_verts(cx, 167.5, 20, 9.5))}" fill="none" stroke="{CUT}" stroke-width="0.7" stroke-dasharray="3 2" stroke-linejoin="round"/>'
        else:
            out += f'<circle cx="{cx}" cy="{165.7}" r="{14.5}" fill="none" stroke="{CUT}" stroke-width="0.7" stroke-dasharray="3 2"/>'
    return out


def paste_snowman():
    s = 1.2                            # snowman box size 100 -> 120 mm
    cx, cy = 93, 72
    out = pic("snowman_plain", cx, cy, 100 * s)
    # hat spot: brim sits on the head top
    head_top = cy + (20 - 50) * s
    hk = 34 / 72 * s                   # hat units -> mm
    hx, hy = cx - 50 * hk, head_top - 62 * hk + 2
    out += (f'<g transform="translate({hx:.2f} {hy:.2f}) scale({hk:.4f})">'
            f'<rect x="26" y="20" width="48" height="46" rx="4" fill="#fff" stroke="{SPOT}" stroke-width="{0.8 / hk:.2f}" stroke-dasharray="{2.4 / hk:.2f} {1.8 / hk:.2f}"/>'
            f'<rect x="14" y="62" width="72" height="14" rx="6" fill="#fff" stroke="{SPOT}" stroke-width="{0.8 / hk:.2f}" stroke-dasharray="{2.4 / hk:.2f} {1.8 / hk:.2f}"/></g>')
    # scarf spot at the neck
    sk = 36 / 80 * s
    sx, sy = cx - 50 * sk, cy + (46 - 50) * s - 38 * sk + 2
    out += (f'<g transform="translate({sx:.2f} {sy:.2f}) scale({sk:.4f})">'
            f'<path d="M10 38 Q50 56 90 38 L90 54 Q50 72 10 54 Z" fill="#fff" stroke="{SPOT}" stroke-width="{0.8 / sk:.2f}" stroke-dasharray="{2.4 / sk:.2f} {1.8 / sk:.2f}"/>'
            f'<rect x="58" y="44" width="16" height="44" rx="5" fill="#fff" stroke="{SPOT}" stroke-width="{0.8 / sk:.2f}" stroke-dasharray="{2.4 / sk:.2f} {1.8 / sk:.2f}"/></g>')
    out += cut_line(136)
    # pieces (same size as the spots)
    hs, ss = 100 * hk, 100 * sk
    out += pic("top_hat", 60, 170.7, hs, offset=False) + cut_rect(60 - 26, 140, 52, 50)
    out += pic("scarf", 128, 158, ss, offset=False) + cut_rect(128 - 26, 140, 52, 50)
    return out


# ------------------------------------------------------------------ 7. BONUS
def card_svg():
    out = cut_rect(0, 0, AW, AH, 5)
    out += (f'<path d="M6 {AH / 2} L{AW - 6} {AH / 2}" stroke="{DG}" stroke-width="0.5" stroke-dasharray="1 2"/>'
            + txt(AW / 2, AH / 2 - 1.6, "fold here", 3.2, 700, "Nunito", GREY, "middle"))
    # front (top half): outlined title to colour + friends
    out += (f'<text x="{AW / 2}" y="30" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="19" '
            f'fill="#FFFFFF" stroke="{DG}" stroke-width="0.7" stroke-linejoin="round">Merry Christmas!</text>')
    out += plain(pic("xmas_tree", 46, 60, 44, outline=True, line_mm=1.2) + pic("ankur", 93, 62, 36, outline=True, line_mm=1.2)
                 + pic("gift", 140, 62, 36, outline=True, line_mm=1.2))
    # back (bottom half, upside down so it reads correctly after folding)
    back = (txt(AW / 2, 126, "Made with love by", 5, 700, "Nunito", BK, "middle")
            + f'<path d="M48 146 L138 146" stroke="{BK}" stroke-width="0.4"/>'
            + pic("star", AW / 2, 162, 16)
            + txt(AW / 2, 180, "Gyaan Garden · Where Knowledge Grows", 3.4, 700, "Nunito", GREY, "middle"))
    out += f'<g transform="rotate(180 {AW / 2} {AH * 0.75})">{back}</g>'
    return out


def certificate_html(page_no, free=False):
    stars = "".join(G.place("star", 18 + i * 36, 15, 24) for i in range(5))
    line_ = lambda w: f'<div style="width:{w}mm;border-bottom:0.4mm solid {BK};height:14mm"></div>'  # noqa: E731
    return f"""<div class="page">{head(20)}<div style="flex:1;border:0.8mm solid {DG};border-radius:5mm;padding:2.5mm;display:flex;margin-top:2mm">
<div style="flex:1;border:0.4mm solid {MU};border-radius:3.5mm;padding:8mm 10mm;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="file://{B.LOGO_COL}" style="width:44mm">
<div style="font-family:'Baloo 2';font-weight:800;font-size:44pt;color:{DG};line-height:1;margin-top:5mm">Merry Christmas!</div>
<svg viewBox="0 0 180 30" style="width:110mm;margin-top:4mm">{stars}</svg>
<div style="font-weight:600;font-size:14pt;margin-top:5mm">This Christmas star goes to</div>
{line_(120)}
<div style="font-weight:600;font-size:14pt;margin-top:6mm">for tracing, colouring and counting in the</div>
<div style="font-family:'Baloo 2';font-weight:800;font-size:26pt;color:{DG};line-height:1.1">{PRODUCT}</div>
<div style="flex:1;display:flex;align-items:center"><svg viewBox="0 0 150 56" style="width:96mm">{G.place("xmas_tree", 30, 30, 52)}{G.place("ankur", 75, 30, 52)}{G.place("gift", 120, 32, 48)}</svg></div>
<div style="display:flex;gap:22mm;font-size:10.5pt;color:{GREY}"><div>{line_(52)}Date</div><div>{line_(52)}Signed</div></div>
</div></div>{B.footer(page_no, free)}</div>"""


# ------------------------------------------------------------------ page list
SECTIONS = {"Trace": "Pencil control", "Colour": "Colouring", "Dot": "Dot &amp; dab", "Count": "Count 1-2-3",
            "Look &amp; Match": "Thinking skills", "Cut &amp; Paste": "Scissor skills", "Bonus": "Celebrate"}

# page no: (section, title, instruction, grown-up tip, draw, icon)
PAGES = {
    3: ("Trace", "Trace the Gift Box", "Start at the yellow dot. Trace the box.",
        "Say ‘across, down, across, up’ as you trace. Finger first, then crayon.", trace_gift, "pencil"),
    4: ("Trace", "Trace the Candy Canes", "Go up, round and down.",
        "Trace one cane together first. A thick crayon is easiest.", trace_canes, "pencil"),
    5: ("Trace", "Trace the Star", "Trace the big star, then the small ones.",
        "Stop at each point of the star, then keep going.", trace_star, "pencil"),
    6: ("Trace", "Trace the Christmas Tree", "Trace the tree from the top.",
        "Go slowly at the corners. Wobbly lines are fine!", trace_tree, "pencil"),
    7: ("Trace", "Take the Gifts to the Tree", "Help each gift reach the tree.",
        "Talk about who the gifts are for as you trace.", gifts_to_tree, "pencil"),
    8: ("Colour", "Colour the Christmas Tree", "Colour the tree green.",
        "Name the colours as your child picks them. Any colour is fine!", lambda: colour("xmas_tree"), "crayon"),
    9: ("Colour", "Colour the Jingle Bell", "Colour the bell.",
        "Ring a real bell or sing ‘Jingle Bells’ while you colour.", lambda: colour("bell"), "crayon"),
    10: ("Colour", "Colour the Snowman", "Colour the snowman’s hat and scarf.",
         "White parts can stay white. Talk about cold, snowy days.", lambda: colour("snowman", 180), "crayon"),
    11: ("Colour", "Colour the Christmas Sock", "Colour the sock.",
         "Ask: what would you like to find in your sock?", lambda: colour("stocking"), "crayon"),
    12: ("Dot", "Dot the Balls on the Tree", "Dab a dot in every circle.",
         "Use a dot marker, a cotton bud or a painty fingertip.", dot_tree, "dot"),
    13: ("Dot", "Dot Around the Star", "Start at the yellow dot. Dab all the way round.",
         "Count the dots together as you go.", dot_star, "dot"),
    14: ("Count", "Count the Gifts", "Count the gifts. Circle the number.",
         "Touch each gift as you count: ‘one, two, three’.", count_gifts, "pencil"),
    15: ("Count", "Colour the Christmas Balls", "Look at the number. Colour that many balls.",
         "Count the yellow dots first, then colour the same number.", colour_balls, "crayon"),
    16: ("Look &amp; Match", "Big and Small", "Circle the big one.",
         "Then ask: which one is small? Point together.", big_small, "pencil"),
    17: ("Look &amp; Match", "Match the Same", "Draw a line to the same picture.",
         "The bell is done for you. Say each name before matching.", match_same, "pencil"),
    18: ("Cut &amp; Paste", "Put the Star on the Tree", "Cut out the pieces. Stick them on the tree.",
         "Grown-ups do the cutting. Your child puts on the glue and sticks each piece.", paste_star, "scissors"),
    19: ("Cut &amp; Paste", "Dress the Snowman", "Cut out the hat and scarf. Stick them on.",
         "Grown-ups do the cutting. Ask: where does the hat go?", paste_snowman, "scissors"),
    21: ("Bonus", "Make a Christmas Card", "Colour the card. Cut it out and fold it.",
         "Write the name on the back. Inside, add a handprint or drawing.", card_svg, "crayon"),
}
CERT_PAGE, TERMS_PAGE, N_PAGES = 20, 22, 22
ACT_NO = {p: i + 1 for i, p in enumerate(sorted(list(PAGES) + [CERT_PAGE]))}


def icon(kind):
    if kind == "scissors":
        return f'<svg width="7mm" height="7mm" viewBox="-7 -7 14 14">{SCISSORS}</svg>'
    if kind == "dot":
        return (f'<svg width="6.4mm" height="6.4mm" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8" fill="{MU}" '
                f'stroke="{DG}" stroke-width="1.4"/></svg>')
    if kind == "crayon":
        return (f'<svg width="6.4mm" height="6.4mm" viewBox="0 0 24 24"><g transform="rotate(45 12 12)">'
                f'<rect x="8.5" y="3" width="7" height="13" rx="1.5" fill="{DG}" stroke="{DG}" stroke-width="1.3"/>'
                f'<rect x="8.5" y="7" width="7" height="3" fill="{MU}"/>'
                f'<path d="M8.5 16 L12 22 L15.5 16 Z" fill="{DG}" stroke="{DG}" stroke-width="1.3" stroke-linejoin="round"/></g></svg>')
    return B.PENCIL


def head(p, free=False):
    if p == CERT_PAGE:
        sec, title = "Bonus", "My Christmas Certificate"
    else:
        sec, title = PAGES[p][0], PAGES[p][1]
    first = "Free sample" if free else f"Activity {ACT_NO[p]}"
    return (f'<div class="hdr"><div class="eyebrow">{first}<i>•</i>{sec}</div>'
            f'<div class="chip">{SECTIONS[sec]}</div></div>'
            f'<h1>{title}</h1><div class="rule"></div>')


def activity_html(p, num=None, free=False):
    num = num or p
    if p == CERT_PAGE:
        return certificate_html(num, free)
    sec, title, instr, tip, draw, ic = PAGES[p]
    svg = f'<svg viewBox="0 0 {AW} {AH}" xmlns="http://www.w3.org/2000/svg">{draw()}</svg>'
    return (f'<div class="page">{head(p, free)}<div class="instr"><span class="ic">{icon(ic)}</span>{instr}</div>'
            f'<div class="act">{svg}</div><div class="tip"><b>For grown-ups</b><span>{tip}</span></div>'
            f'{B.footer(num, free)}</div>')


def welcome_html(free=False):
    tips = ["Print at Actual size / 100%. Black &amp; white printing works too.",
            "Use thick crayons, a dot marker or a fingertip with paint.",
            "Grown-ups do all the cutting with safe scissors.",
            "One or two pages a day is plenty. Praise every try!"]
    box = (panel(0, 0, AW, 92, fill=CR) + pic("ankur", 36, 48, 60)
           + txt(72, 24, "Hello, little gardener!", 8.4)
           + txt(72, 35, "I’m Ankur. Merry Christmas! Let’s trace,", 4.6, 600, "Nunito", BK)
           + txt(72, 42, "colour, dot and count together.", 4.6, 600, "Nunito", BK)
           + txt(72, 55, "For grown-ups", 5.0)
           + "".join(txt(72, 63 + i * 6.6, "• " + s, 3.9, 600, "Nunito", BK) for i, s in enumerate(tips)))
    svg = f'<svg viewBox="0 0 {AW} 92" style="width:{AW}mm;height:92mm">{box}</svg>'
    if free:
        rows = [(PAGES[p][0], PAGES[p][1], i + 3) for i, p in enumerate(FREE)]
    else:
        rows = [(PAGES[p][0] if p != CERT_PAGE else "Bonus", PAGES[p][1] if p != CERT_PAGE else "My Christmas Certificate", p)
                for p in sorted(list(PAGES) + [CERT_PAGE])]
    li = "".join(f'<div style="display:flex;align-items:baseline;padding:1.15mm 0;border-bottom:0.25mm solid {HAIR};font-size:10pt">'
                 f'<span style="width:30mm;font-weight:800;color:{DG};font-size:8.5pt;letter-spacing:0.06em;text-transform:uppercase">{s}</span>'
                 f'<span style="font-weight:700;color:{BK}">{t}</span><span style="flex:1"></span>'
                 f'<span style="font-weight:800;color:{DG}">{n}</span></div>' for s, t, n in rows)
    return (f'<div class="page"><div class="hdr"><div class="eyebrow">Gyaan Garden<i>•</i>{AGE}</div></div>'
            f'<h1>Welcome &amp; Contents</h1><div class="rule"></div>{svg}'
            f'<div style="margin-top:4mm">{li}</div>{upsell() if free else ""}<div style="flex:1"></div>{B.footer(2, free)}</div>')


def upsell():
    items = [("Trace", "gift box, candy canes, star, tree and a gift-to-tree path"),
             ("Colour", "tree, jingle bell, snowman and Christmas sock"),
             ("Dot", "balls on the tree and a big dot star"),
             ("Count 1-2-3", "count the gifts, colour the balls"),
             ("Look &amp; Match", "big and small, match the same"),
             ("Cut &amp; Paste", "star on the tree, dress the snowman"),
             ("Bonus", "Christmas certificate and a fold-up card")]
    rows = "".join(f'<div style="margin:1mm 0;font-size:10.5pt"><b style="color:{DG}">{a}:</b> {b}</div>' for a, b in items)
    return (f'<div style="margin-top:7mm;background:{CR};border-radius:4mm;padding:5mm 6mm">'
            f'<div style="font-family:\'Baloo 2\';font-weight:800;font-size:17pt;color:{DG}">In the full pack: 19 activities, {N_PAGES} pages</div>'
            f'{rows}<div style="margin-top:2.5mm;font-weight:800;font-size:11pt">Get the full Christmas Activity Pack at '
            f'<a href="https://www.gyaangarden.com" style="color:{DG}">gyaangarden.com</a></div></div>')


def cover_html(size, free=False):
    paper = "A4" if size == "a4" else "US Letter"

    def mini(p):
        return (f'<text x="5" y="10" font-family="Baloo 2" font-weight="800" font-size="5" fill="{DG}">{PAGES[p][1]}</text>'
                f'<rect x="5" y="13" width="56" height="0.5" fill="{MU}"/><g transform="translate(5 18) scale(0.355)">{PAGES[p][4]()}</g>')
    w = 76
    sheets = B.mini_sheet(52, 92, w, -9, mini(12)) + B.mini_sheet(148, 92, w, 9, mini(14)) + B.mini_sheet(100, 84, w, 0, mini(5))
    badges = (["Free sample", f"{len(FREE) + 3} pages", "Age 2 years", paper] if free else
              [f"{N_PAGES} pages", "19 activities", "Age 2 years", paper])
    b = "".join(f'<span class="cb">{x}</span>' for x in badges)
    sub = "Free sample · 4 activities from the full pack" if free else "Toddler Activity Pack"
    return f"""<div class="page" style="background:{CR};padding-top:14mm">
<div style="text-align:center"><img src="file://{B.LOGO_COL}" style="width:56mm"></div>
<div style="text-align:center;margin-top:7mm">
 <div class="eyebrow" style="font-size:10.5pt">Gyaan Garden<i>•</i>{AGE}</div>
 <div style="font-family:'Baloo 2';font-weight:800;font-size:54pt;line-height:1;color:{DG};margin-top:2mm">Merry Christmas</div>
 <div style="font-weight:700;font-size:16pt;color:{BK};margin-top:2mm">{sub}</div>
 <div style="width:22mm;height:0.8mm;background:{MU};margin:5mm auto 0;border-radius:1mm"></div>
</div>
<div style="flex:1;display:flex;align-items:center;justify-content:center">
 <svg viewBox="0 0 200 170" style="width:{186 if size == "a4" else 165}mm;height:{158 if size == "a4" else 140}mm">{sheets}
 {G.place("ankur", 24, 146, 36)}{G.place("xmas_tree", 180, 138, 42)}{G.place("gift", 152, 154, 22)}</svg></div>
<div style="text-align:center;margin-bottom:5mm">{b}</div>
<div style="text-align:center;font-weight:600;font-size:10.5pt;color:{DG}">
 Trace · Colour · Dot · Count 1-2-3 · Big &amp; Small · Match · Cut &amp; Paste · Card &amp; Certificate</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:6mm;border-top:0.3mm solid #DCCFAF;padding-top:3mm;font-size:8pt;color:{GREY}">
 <span>© {YEAR} Gyaan Garden. All rights reserved. Not for resale or sharing.</span>
 <span style="font-weight:800;letter-spacing:0.14em;color:{DG}">WHERE KNOWLEDGE GROWS</span>
 <a href="https://www.gyaangarden.com" style="font-weight:700;color:{DG}">gyaangarden.com</a></div>
<style>.cb{{display:inline-block;font-weight:800;font-size:12pt;color:{BK};background:{MU};border-radius:20mm;padding:1.8mm 5.5mm;margin:0 1.3mm}}</style>
</div>"""


FREE = [5, 8, 12, 14]


def build_html(size, pages=None, free=False):
    if free:
        parts = [cover_html(size, True), welcome_html(True)]
        parts += [activity_html(p, 3 + i, True) for i, p in enumerate(FREE)]
        parts.append(B.terms_page(free=True))
    elif pages:
        parts = [cover_html(size) if p == 1 else welcome_html() if p == 2 else B.terms_page() if p == TERMS_PAGE
                 else activity_html(p) for p in pages]
    else:
        parts = [cover_html(size), welcome_html()] + [activity_html(p) for p in range(3, TERMS_PAGE)] + [B.terms_page()]
    body = "".join(parts)
    extra = ".act svg{overflow:visible}.tip{font-size:11pt}"
    if free:
        extra += (f".ribbon{{position:absolute;top:13mm;right:-17mm;width:70mm;transform:rotate(45deg);"
                  f"background:{MU};border-top:0.6mm solid {DG};border-bottom:0.6mm solid {DG};text-align:center;"
                  f"font-family:'Nunito';font-weight:800;font-size:9.5pt;letter-spacing:0.18em;color:{DG};"
                  f"padding:1.3mm 0;z-index:5}}.page .chip{{visibility:hidden}}")
        body = re.sub(r'(<div class="page"[^>]*>)', lambda m: m.group(1) + '<div class="ribbon">FREE SAMPLE</div>', body)
        body = body.replace("Free for personal &amp; classroom use · Not for redistribution · More at ",
                            "Free sample for personal &amp; classroom use · ")
    title = f"{PRODUCT} – Gyaan Garden" + (" – Free Sample" if free else "")
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{B.css(size)}{extra}</style></head><body>{body}</body></html>')


def to_pdf(html_path, pdf_path, title):
    B.to_pdf(html_path, pdf_path, title, f"{AGE} · Christmas toddler activities")
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter(clone_from=PdfReader(pdf_path))
    w.add_metadata({"/Keywords": "christmas, toddler activities, tracing, colouring, dot marker, counting, age 2, printable"})
    with open(pdf_path, "wb") as fh:
        w.write(fh)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--size", default="both")
    ap.add_argument("--free", action="store_true")
    ap.add_argument("--pages")
    ap.add_argument("--name", default="pack")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    pages = [int(x) for x in a.pages.split(",")] if a.pages else None
    for size in (["a4", "letter"] if a.size == "both" else [a.size]):
        hp = os.path.join(a.out, f"{a.name}-{size}.html")
        open(hp, "w").write(build_html(size, pages, a.free))
        title = f"{PRODUCT}" + (" (Free Sample)" if a.free else "")
        to_pdf(hp, os.path.join(a.out, f"{a.name}-{size}.pdf"), title)
        print("built", size)
