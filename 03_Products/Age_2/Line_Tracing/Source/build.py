"""Gyaan Garden - "My First Lines" pre-writing line tracing workbook (ages 2-3), v2 design.

Builds HTML pages (inline SVG) and prints them to PDF with headless Chrome.
Usage:  python build.py <out_dir> [--pages 1,5,9] [--size a4|letter|both] [--free] [--name x] [--extra cover,cert,terms]

Design (Pankaj's master instruction, 3 Dec 2026): Deep Green #2F5D3A, Mustard #D9A441,
Cream #F5EFE0, White, Black. Fonts: Baloo 2 (titles), Nunito (instructions).
"""
import argparse
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "99_Archive/Illustrations_v1_generic_2026-12-03"))  # old set, only for the v2 draft
sys.path.insert(0, os.path.join(ROOT, "03_Products/Illustrations"))
import illustrations as IL  # noqa: E402

FONTS = os.path.join(ROOT, "01_Brand/Fonts")
STATIC = os.path.join(HERE, "fonts_static")
LOGO_BW = os.path.join(ROOT, "01_Brand/Logos/Black_and_White/gyaan-garden-logo-horizontal-bw.svg")
LOGO_COL = os.path.join(ROOT, "01_Brand/Logos/SVG_Vector/gyaan-garden-logo-horizontal.svg")
ICONS = os.path.join(ROOT, "01_Brand/Icons")

# master-instruction palette
DG, MU, CR, WH, BK = "#2F5D3A", "#D9A441", "#F5EFE0", "#FFFFFF", "#000000"
# print-friendly working tints of the palette
INK = "#1F2A22"          # near-black outline
EDGE = "#C9BC9A"         # channel edge (mustard-grey)
LANE = "#FBF8F1"         # channel fill (very light cream)
DASH = "#7D7D7D"         # trace dashes
GREY = "#5F5F5F"         # small text
HAIR = "#E4DCC8"         # hairlines

YEAR = 2026
PRODUCT = "My First Lines"
SUBTITLE = "Pre-Writing Line Tracing Workbook"
N_ACT = 50

AW, AH = 186.0, 186.0      # activity drawing area (mm); fits A4 and Letter
CW = 16.0                  # channel width (guide: 15-20 mm)
PIC = 36.0                 # start / end picture size

# ---- illustrations in the brand palette (muted, print-friendly) ----------------
TINT = dict(
    red="#D9A441", rust="#C98F3A", orange="#D9A441", yellow="#EBCB7E", sunny="#F1DBA2",
    cream="#F5EFE0", housecream="#F5EFE0", sand="#F5EFE0", pink="#EED9B5", softpink="#F3E4C8",
    green="#86A68D", leaf="#5E8466", lightgreen="#DCE6DD", brown="#9C7A4D", darktan="#B08D5A",
    darkbrown="#5C4A33", tan="#D8BF92", blue="#9DB5AC", lightblue="#E7EEEA", drop="#C9DAD3",
    grey="#D9D4C8", cloudgrey="#D9D4C8", darkgrey="#55524B", white="#FFFFFF", fur="#FFFFFF",
    skin="#F3DDC0", purple="#6E6A5E",
)
IL.INK = INK


class BrandPen(IL.Pen):
    def c(self, name):
        if self.outline:
            return "#FFFFFF"
        return TINT.get(name, IL.PAL.get(name, name))

    def deco(self, name):
        return "none" if self.outline else TINT.get(name, IL.PAL.get(name, name))


def place(name, cx, cy, size, flip=False, outline=False):
    fn = IL.ALL[name.replace("-", "_")]
    k = size / 100.0
    p = BrandPen(IL.OUTLINE_MM / k, outline)
    tr = (f"translate({cx + size / 2:.2f} {cy - size / 2:.2f}) scale({-k:.4f} {k:.4f})" if flip else
          f"translate({cx - size / 2:.2f} {cy - size / 2:.2f}) scale({k:.4f})")
    return f'<g transform="{tr}">{fn(p)}</g>'


# ------------------------------------------------------------------ geometry
def _lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def along(p0, p1, offset_fn, n=400):
    """Points from p0 to p1, pushed sideways by offset_fn(t) (mm, + = left of travel / up)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    nx, ny = dy / L, -dx / L          # left-hand normal in y-down space (up for left->right)
    pts = []
    for i in range(n + 1):
        t = i / n
        x, y = _lerp(p0, p1, t)
        o = offset_fn(t)
        pts.append((x + nx * o, y + ny * o))
    return pts


def line(p0, p1):
    return along(p0, p1, lambda t: 0, 60)


def zigzag(p0, p1, amp, teeth):
    k = 2 * teeth
    # explicit vertices give crisp corners
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    dx, dy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    nx, ny = dy, -dx
    verts = [p0]
    for i in range(1, k):
        t = i / k
        o = amp if i % 2 else -amp
        x, y = _lerp(p0, p1, t)
        verts.append((x + nx * o, y + ny * o))
    verts.append(p1)
    pts = []
    for a, b in zip(verts, verts[1:]):
        for j in range(40):
            pts.append(_lerp(a, b, j / 40))
    pts.append(p1)
    return pts


def wave(p0, p1, amp, n):
    return along(p0, p1, lambda t: amp * math.sin(2 * math.pi * n * t))


def hops(p0, p1, h, n, up=True):
    s = 1 if up else -1
    return along(p0, p1, lambda t: s * h * abs(math.sin(math.pi * n * t)), 600)


def loops(p0, p1, n, ratio=2.2):
    """Cursive loops (loop at the top), n loops from p0 to p1 (horizontal)."""
    L = p1[0] - p0[0]
    a = L / (2 * math.pi * n)
    b = a * ratio
    pts = []
    N = 900
    for i in range(N + 1):
        s = 2 * math.pi * n * i / N
        pts.append((p0[0] + a * s + b * math.sin(s), p0[1] - b * (1 - math.cos(s))))
    return pts


def circle(cx, cy, r, start_deg=-60, sweep=352):
    """Counter-clockwise (as seen on paper) circle starting at about 1 o'clock."""
    pts = []
    N = 300
    for i in range(N + 1):
        a = math.radians(start_deg - sweep * i / N)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def spiral(cx, cy, r_out, r_in, turns, start_deg=-90):
    """Spiral from the outside in, counter-clockwise on paper."""
    pts = []
    N = int(500 * turns)
    for i in range(N + 1):
        t = i / N
        a = math.radians(start_deg - 360 * turns * t)
        r = r_out + (r_in - r_out) * t
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def chain(*parts):
    out = []
    for p in parts:
        out.extend(p if not out else p[1:])
    return out


def trim(pts, start=None, rs=0, end=None, re=0):
    """Drop points inside the start / end picture circles."""
    i0, i1 = 0, len(pts) - 1
    if start is not None:
        while i0 < i1 and math.dist(pts[i0], start) < rs:
            i0 += 1
    if end is not None:
        while i1 > i0 and math.dist(pts[i1], end) < re:
            i1 -= 1
    return pts[i0:i1 + 1]


# ------------------------------------------------------------------ drawing

def _d(pts):
    return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts)


def _at(pts, dist):
    acc, k = 0.0, 1
    while k < len(pts) - 1 and acc < dist:
        acc += math.dist(pts[k - 1], pts[k])
        k += 1
    k2 = min(k + 4, len(pts) - 1)
    (x, y), (x2, y2) = pts[k], pts[k2]
    return x, y, math.degrees(math.atan2(y2 - y, x2 - x))


def trace(pts, cw=CW, mode="guide", arrow=True):
    """mode 'guide': lane + dashed line + start dot + arrow.
       mode 'own'  : lane + start dot + arrow only ("Your turn": stay inside the lane)."""
    d = _d(pts)
    out = (f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="{cw + 0.9:.2f}" '
           f'stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="{d}" fill="none" stroke="{LANE}" stroke-width="{cw:.2f}" '
           f'stroke-linecap="round" stroke-linejoin="round"/>')
    if mode == "guide":
        out += (f'<path d="{d}" fill="none" stroke="{DASH}" stroke-width="1.06" '
                f'stroke-dasharray="2.6 3.6" stroke-linecap="round" stroke-linejoin="round"/>')
    if arrow:
        x, y, ang = _at(pts, 10)
        out += (f'<path d="M3.4 0 L-2.4 -3.1 L-1.1 0 L-2.4 3.1 Z" fill="{DG}" stroke="{DG}" stroke-width="0.5" '
                f'stroke-linejoin="round" transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f})"/>')
    sx, sy = pts[0]
    out += (f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="2.7" fill="{MU}" stroke="{DG}" stroke-width="0.7"/>')
    if mode == "own" and math.dist(pts[0], pts[-1]) > 8:
        ex, ey = pts[-1]
        out += f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="2.0" fill="none" stroke="{DG}" stroke-width="0.7"/>'
    return out


def your_turn(x, y, anchor="start"):
    w = 25
    x0 = x if anchor == "start" else x - w / 2
    x0 = min(max(x0, 1), AW - w - 1)
    return (f'<rect x="{x0:.2f}" y="{y - 3.4:.2f}" width="{w}" height="6.8" rx="3.4" fill="{MU}"/>'
            f'<text x="{x0 + w / 2:.2f}" y="{y + 1.25:.2f}" text-anchor="middle" font-family="Nunito" '
            f'font-weight="800" font-size="3.5" fill="{BK}">Your turn!</text>')


import garden_friends as GS  # noqa: E402
NEW_STYLE = {"bee": "bee", "flower": "flower", "cloud": "cloud", "raindrop": "raindrop", "fish": "fish",
             "car": "car", "sun": "sun", "snail-body": "snail"}


def pic(name, cx, cy, size=PIC, flip=False):
    if name in NEW_STYLE:
        return GS.place(NEW_STYLE[name], cx, cy, size)
    return place(name, cx, cy, size, flip=flip)


def path_between(name_a, a, name_b, b, gen, size_a=PIC, size_b=PIC, ra=None, rb=None, cw=CW, mode="guide"):
    pts = gen(a, b)
    ra = 0 if name_a is None else (ra if ra is not None else size_a * 0.5)
    pts = trim(pts, a, ra, b, rb if rb is not None else size_b * 0.5)
    first = pic(name_a, *a, size_a) if name_a else ""
    return first + pic(name_b, *b, size_b) + trace(pts, cw, mode)


# ------------------------------------------------------------------ layouts
def rows_h(n, a, b, gen, size=PIC, top=None, bottom=None, x0=22, x1=AW - 22, cw=CW, own_last=True):
    """n horizontal paths, picture a (left) -> picture b (right). Last row = 'Your turn'."""
    top = top if top is not None else size / 2 + 8
    bottom = bottom if bottom is not None else AH - size / 2 - 4
    out = ""
    for i in range(n):
        y = top + (bottom - top) * (i / (n - 1) if n > 1 else 0.5)
        own = own_last and i == n - 1 and n > 1
        out += path_between(a, (x0, y), b, (x1, y), gen, size, size, cw=cw, mode="own" if own else "guide")
        if own:
            out += your_turn(x0 - size / 2 + 2, y - size / 2 - 5)
    return out


def cols_v(n, a, b, gen, size=PIC, left=None, right=None, y0=None, y1=None, cw=CW, own_last=True):
    """n vertical paths, picture a (top) -> picture b (bottom). Last column = 'Your turn'."""
    left = left if left is not None else size / 2 + 8
    right = right if right is not None else AW - size / 2 - 8
    y0 = y0 if y0 is not None else size / 2 + 9
    y1 = y1 if y1 is not None else AH - size / 2 - 3
    out = ""
    for i in range(n):
        x = left + (right - left) * (i / (n - 1) if n > 1 else 0.5)
        own = own_last and i == n - 1 and n > 1
        out += path_between(a, (x, y0), b, (x, y1), gen, size, size, cw=cw, mode="own" if own else "guide")
        if own:
            out += your_turn(x, 3.6, anchor="middle")
    return out


L = line
ZZ = lambda amp, n: (lambda a, b: zigzag(a, b, amp, n))          # noqa: E731
WV = lambda amp, n: (lambda a, b: wave(a, b, amp, n))            # noqa: E731
HP = lambda h, n, up=True: (lambda a, b: hops(a, b, h, n, up))   # noqa: E731


def pg_cake():
    out = pic("cake", AW / 2, AH - 40, 150)
    for x in (AW / 2 - 45, AW / 2 - 15, AW / 2 + 15, AW / 2 + 45):
        out += pic("flame", x, 20, 28) + trace(line((x, 37), (x, AH - 80)))
    return out


def pg_sun_rays():
    sx, sy = AW / 2, 28
    out = pic("sun", sx, sy, 48)
    for t in [(26, AH - 22), (AW / 2, AH - 22), (AW - 26, AH - 22)]:
        out += pic("flower", *t, 38) + trace(trim(line((sx, sy), t), (sx, sy), 28, t, 21))
    return out


def pg_slant_rows(a, b, n=3, size=36, down=True):
    out = ""
    top, bottom = 8, AH - 2
    h = (bottom - top) / n
    for i in range(n):
        y0 = top + i * h
        A, B = ((24, y0 + size / 2), (AW - 24, y0 + h - size / 2)) if down else \
               ((24, y0 + h - size / 2), (AW - 24, y0 + size / 2))
        own = i == n - 1
        out += path_between(a, A, b, B, L, size, size, mode="own" if own else "guide")
        if own:
            out += your_turn(AW / 2 - 12.5, y0 + 2) if down else your_turn(AW / 2 - 12.5, y0 + h - 2)
    return out


def pg_rainbow():
    out = ""
    cx, base = AW / 2, AH - 34
    for r in (80, 56, 32):
        pts = [(cx + r * math.cos(math.radians(180 + 180 * i / 300)),
                base + r * math.sin(math.radians(180 + 180 * i / 300))) for i in range(301)]
        out += trace(pts, 15)
    return out + pic("cloud", cx - 56, base + 14, 62) + pic("cloud", cx + 56, base + 14, 62)


def pg_circles(name, n_cols, n_rows, d, inner=0.5, cw=15, own_last=True):
    out = ""
    cw_, rh = AW / n_cols, AH / n_rows
    total = n_cols * n_rows
    for r in range(n_rows):
        for c in range(n_cols):
            cx, cy = cw_ * (c + 0.5), rh * (r + 0.5)
            own = own_last and total > 1 and (r * n_cols + c) == total - 1
            out += pic(name, cx, cy, d * inner) + trace(circle(cx, cy, d / 2), cw, "own" if own else "guide")
            if own:
                out += your_turn(cx, min(cy + d / 2 + cw / 2 + 5, AH - 3.6), anchor="middle")
    return out


def pg_caterpillar():
    out = ""
    for k, cy in enumerate((AH * 0.27, AH * 0.75)):
        xs = [24 + i * 42 for i in range(3)]
        for x in xs:
            out += trace(circle(x, cy, 20), 14, "own" if k == 1 else "guide")
        out += pic("caterpillar-head", xs[-1] + 50, cy - 4, 48)
        if k == 1:
            out += your_turn(4, cy - 36)
    return out


def snail_at(cx, cy, size, r_out, turns, cw, mode="guide"):
    sx, sy = cx - size / 2 + 0.40 * size, cy - size / 2 + 0.50 * size
    return pic("snail-body", cx, cy, size) + trace(spiral(sx, sy, r_out, r_out * 0.17, turns), cw, mode)


def pg_snail(n):
    if n == 1:
        return snail_at(AW / 2, AH / 2 + 18, 150, 50, 2.0, 14)
    return (snail_at(AW / 2 - 12, AH * 0.26 + 8, 110, 35, 1.5, 13)
            + snail_at(AW / 2 + 12, AH * 0.76 + 8, 110, 35, 1.5, 13, "own")
            + your_turn(AW / 2 - 70, AH * 0.5 + 4))


def pg_bee_spiral(n):
    if n == 1:
        cx, cy, r = AW / 2, AH / 2 + 6, 80
        pts = spiral(cx, cy, r, 30, 1.6, start_deg=-150)
        return (pic("bee", cx + r * math.cos(math.radians(-150)) - 4, cy + r * math.sin(math.radians(-150)) - 18, 30)
                + trace(pts, 15) + pic("flower", cx, cy, 34))
    out = ""
    for k, cx in enumerate((AW * 0.27, AW * 0.73)):
        cy, r = AH * 0.52, 44
        out += pic("bee", cx, cy - r - 22, 30) + trace(spiral(cx, cy, r, 16, 1.25), 13, "own" if k else "guide")
        out += pic("flower", cx, cy, 20)
    return out + your_turn(AW * 0.73, AH * 0.52 + 60, anchor="middle")


def pg_star_spirals():
    out = ""
    for k, (cx, cy) in enumerate(((AW * 0.27, AH * 0.27), (AW * 0.73, AH * 0.27), (AW * 0.27, AH * 0.75), (AW * 0.73, AH * 0.75))):
        out += trace(spiral(cx, cy, 36, 14, 1.2), 12, "own" if k == 3 else "guide") + pic("star", cx, cy, 18)
    return out + your_turn(AW * 0.73, AH - 2.5, anchor="middle")


def pg_loops(a, b, n, ratio=2.0, rows=3):
    out = ""
    top, bottom = 52, AH - 14
    for i in range(rows):
        y = top + (bottom - top) * i / (rows - 1)
        x0, x1 = 46, AW - 46
        full = chain(line((22, y), (x0, y)), loops((x0, y), (x1, y), n, ratio), line((x1, y), (AW - 22, y)))
        full = trim(full, (22, y), PIC / 2 - 2, (AW - 22, y), PIC / 2 - 2)
        own = i == rows - 1
        out += pic(a, 22, y - 4, 32) + pic(b, AW - 22, y - 4, 32) + trace(full, 13, "own" if own else "guide")
        if own:
            out += your_turn(8, y - 30)
    return out


def pg_mix():
    out = ""
    gens = [L, ZZ(10, 4), WV(9, 2.5), HP(18, 4)]
    names = [("car", "garage"), ("bee", "flower"), ("fish", "bubble"), ("frog", "lilypad")]
    for i, (g, (a, b)) in enumerate(zip(gens, names)):
        y = 24 + i * (AH - 46) / 3
        out += path_between(a, (20, y), b, (AW - 20, y), g, 32, 32)
    return out


def pg_road():
    pts = chain(
        line((30, 22), (AW - 34, 22)),
        [(AW - 34 + 30 * math.sin(math.pi * t), 52 - 30 * math.cos(math.pi * t)) for t in [i / 80 for i in range(81)]],
        line((AW - 34, 82), (34, 82)),
        [(34 - 30 * math.sin(math.pi * t), 112 - 30 * math.cos(math.pi * t)) for t in [i / 80 for i in range(81)]],
        line((34, 142), (AW - 30, 142)),
    )
    return pic("car", 18, 22, 32) + trace(trim(pts, (18, 22), 17), 16) + pic("house", AW - 26, 166, 44)


def pg_long_bee():
    pts = chain(line((36, 30), (AW - 20, 30)), line((AW - 20, 30), (AW - 20, 96)), wave((AW - 20, 96), (24, 96), 10, 2),
                line((24, 96), (24, 150)), hops((24, 150), (AW - 46, 150), 20, 3))
    return pic("bee", 18, 30, 32) + trace(pts, 15) + pic("flower", AW - 26, 150, 40)


# ------------------------------------------------------------------ the 50 activities
SECTIONS = [
    ("Standing Lines", "Top to bottom"),
    ("Sleeping Lines", "Left to right"),
    ("Slanting Lines", "Little slides"),
    ("Zig-Zag Lines", "Up and down"),
    ("Wavy Lines", "Smooth and curvy"),
    ("Curves", "Hop, bounce and swing"),
    ("Circles", "Round and round"),
    ("Spirals", "Round and in"),
    ("Loops", "Up, round and down"),
    ("Mix & Trace", "Put it all together"),
]
SKILL = ["Top-to-bottom strokes", "Left-to-right strokes", "Diagonal strokes", "Sharp turns",
         "Smooth curves", "Curved strokes", "Circle control", "Pencil control", "Loop control", "Review"]


def P(section, title, instr, tip, draw):
    return dict(section=section, title=title, instr=instr, tip=tip, draw=draw)


PAGES = [
    P(0, "Rainy Day", "Trace the rain.", "Show your child where to start: the yellow dot.",
      lambda: cols_v(3, "cloud", "raindrop", L, 40)),
    P(0, "Bees to Flowers", "Trace the lines down.", "Say ‘top to bottom’ as you trace together.",
      lambda: cols_v(3, "bee", "flower", L, 38)),
    P(0, "Balloon Strings", "Trace the balloon strings.", "A thick crayon is easiest for little hands.",
      lambda: cols_v(4, "balloon", "child", L, 34)),
    P(0, "Spider Threads", "Trace the spider threads.", "Praise every try, even wobbly lines.",
      lambda: cols_v(4, "treetop", "spider", L, 34)),
    P(0, "Birthday Candles", "Trace the candles.", "Count the candles together: 1, 2, 3, 4.",
      pg_cake),
    P(0, "Apple Picking", "Trace the apples into the basket.", "Talk about apples falling from a tree.",
      lambda: cols_v(4, "apple", "basket", L, 34)),
    P(1, "To the Garage", "Trace the road.", "Make ‘vroom’ sounds as you trace.",
      lambda: rows_h(3, "car", "garage", L, 40)),
    P(1, "Dinner Time", "Trace to the bones.", "Ask: what does the dog like to eat?",
      lambda: rows_h(3, "dog", "bone", L, 40)),
    P(1, "Carrot Snack", "Trace to the carrots.", "We trace left to right, just like reading.",
      lambda: rows_h(4, "bunny", "carrot", L, 34)),
    P(1, "Bubble Swim", "Trace to the bubbles.", "Pretend to blow bubbles together.",
      lambda: rows_h(4, "fish", "bubble", L, 34)),
    P(1, "Bus Ride Home", "Trace the road home.", "Ask: who lives in your house?",
      lambda: rows_h(3, "bus", "house", L, 40)),
    P(1, "Ant Parade", "Trace to the anthills.", "One page a day is plenty.",
      lambda: rows_h(4, "ant", "anthill", L, 34)),
    P(2, "Down the Slide", "Trace the slides down.", "Slide a finger down first, then the crayon.",
      lambda: pg_slant_rows("child", "ball", 3, 36)),
    P(2, "Up to the Flowers", "Trace the lines up.", "Now the lines go up. Start at the yellow dot.",
      lambda: pg_slant_rows("butterfly", "flower", 3, 36, down=False)),
    P(2, "Magic Wands", "Trace to the stars.", "Wave a pretend wand before you begin.",
      lambda: pg_slant_rows("wand", "star", 3, 34, down=False)),
    P(2, "Frog Jumps", "Trace to the lily pads.", "Hold the paper still with the other hand.",
      lambda: pg_slant_rows("frog", "lilypad", 3, 36)),
    P(2, "Sunshine", "Trace the sunshine.", "Every line starts at the sun.",
      pg_sun_rays),
    P(3, "Bee Zig-Zag", "Trace the zig-zags.", "Say ‘up, down, up, down’ as you trace.",
      lambda: rows_h(3, "bee", "flower", ZZ(14, 2), 36)),
    P(3, "Mountain Road", "Trace the mountain road.", "Stop at each corner, then go again.",
      lambda: rows_h(3, "car", "house", ZZ(14, 2), 36)),
    P(3, "Stormy Rain", "Trace the zig-zag rain.", "Zig-zags can go down the page too.",
      lambda: cols_v(3, "cloud", "raindrop", ZZ(10, 3), 40)),
    P(3, "Puppy Path", "Trace to the balls.", "Pause at every corner. No hurry.",
      lambda: rows_h(3, "dog", "ball", ZZ(12, 3), 36)),
    P(3, "Butterfly Flight", "Trace the zig-zags.", "Smaller zig-zags need slower hands.",
      lambda: rows_h(4, "butterfly", "flower", ZZ(9, 3), 32)),
    P(3, "Bunny Hops", "Trace the bunny hops.", "Hop like a bunny after this page.",
      lambda: rows_h(4, "bunny", "carrot", ZZ(9, 4), 32)),
    P(4, "Silly Snakes", "Trace the snakes.", "Make a ‘ssss’ sound as you trace.",
      lambda: rows_h(3, None, "snake-head", WV(12, 1.5), 38, x0=12)),
    P(4, "Sailing Boats", "Trace the waves.", "Talk about boats on the sea.",
      lambda: rows_h(3, "boat", "island", WV(12, 2), 38)),
    P(4, "Fishy Waves", "Trace to the bubbles.", "Smooth and slow, like water.",
      lambda: rows_h(3, "fish", "bubble", WV(11, 2), 36)),
    P(4, "Windy Balloons", "Trace the wavy strings.", "Wavy lines can go down too.",
      lambda: cols_v(3, "balloon", "child", WV(9, 2), 38)),
    P(4, "Busy Bees", "Trace the wavy lines.", "Say ‘up and down, up and down’.",
      lambda: rows_h(4, "bee", "flower", WV(9, 2.5), 32)),
    P(4, "Bumpy Road", "Trace the bumpy roads.", "Well done! Small waves are tricky.",
      lambda: rows_h(4, "car", "garage", WV(8, 3), 32)),
    P(5, "Frog Hops", "Trace the frog hops.", "Say ‘hop’ at the top of every curve.",
      lambda: rows_h(3, "frog", "lilypad", HP(26, 2), 38, top=60, bottom=AH - 18)),
    P(5, "Bunny Bounce", "Trace the bunny bounces.", "Hop your fingers along the line first.",
      lambda: rows_h(3, "bunny", "carrot", HP(24, 3), 36, top=58, bottom=AH - 18)),
    P(5, "Bouncing Ball", "Trace the bouncing ball.", "Bounce a real ball to show the shape.",
      lambda: rows_h(3, "ball", "basket", HP(22, 4), 34, top=56, bottom=AH - 18)),
    P(5, "Rainbow", "Trace the rainbow.", "Start each arch at the yellow dot.",
      pg_rainbow),
    P(5, "Swinging Butterflies", "Trace the swings.", "These curves look like smiles.",
      lambda: rows_h(3, "butterfly", "flower", HP(24, 3, up=False), 36, top=26, bottom=AH - 52)),
    P(6, "Big Ball", "Trace round the ball.", "Go round slowly and join up at the dot.",
      lambda: pg_circles("ball", 1, 1, 132, 0.5, 18)),
    P(6, "Fish Bubbles", "Trace the bubbles.", "Start at the dot and go all the way round.",
      lambda: pg_circles("fish", 2, 2, 62, 0.5)),
    P(6, "Sunny Circles", "Trace round the suns.", "Circles can be big or small.",
      lambda: pg_circles("sun", 2, 2, 62, 0.48)),
    P(6, "Apple Circles", "Trace round the apples.", "Ask: what else is round?",
      lambda: pg_circles("apple", 2, 3, 50, 0.42, 13)),
    P(6, "Caterpillars", "Trace the caterpillars.", "Count the circles on each caterpillar.",
      pg_caterpillar),
    P(7, "Snail Shell", "Trace the snail shell.", "Go round and round, slowly into the middle.",
      lambda: pg_snail(1)),
    P(7, "Two Snails", "Trace the snail shells.", "Snails are slow. Trace slowly too.",
      lambda: pg_snail(2)),
    P(7, "Bee Dance", "Help the bee reach the flower.", "Follow the bee all the way round.",
      lambda: pg_bee_spiral(1)),
    P(7, "Twin Spirals", "Help the bees reach the flowers.", "Big circles first, then smaller ones.",
      lambda: pg_bee_spiral(2)),
    P(7, "Starry Spirals", "Trace the spirals to the stars.", "Look how much better your lines are now.",
      pg_star_spirals),
    P(8, "Loop-the-Loop", "Trace the loops.", "Loops go up, round and down.",
      lambda: pg_loops("bee", "flower", 2)),
    P(8, "Butterfly Loops", "Trace the butterfly loops.", "Fly your hand like a butterfly first.",
      lambda: pg_loops("butterfly", "flower", 2)),
    P(8, "Gift Ribbons", "Trace the ribbon loops.", "Ask: what could be in the gift?",
      lambda: pg_loops("child", "gift", 3, ratio=2.2)),
    P(9, "All the Lines", "Trace all the lines.", "Name each line: straight, zig-zag, wavy, hops.",
      pg_mix),
    P(9, "Drive Home", "Drive the car home.", "A long road. Stop for a rest if needed.",
      pg_road),
    P(9, "The Bee’s Big Trip", "Help the bee reach the flower.", "You did it! Time for the certificate.",
      pg_long_bee),
]
assert len(PAGES) == N_ACT, len(PAGES)
FIRST_ACT = 4      # cover, note, contents, then activities


# ------------------------------------------------------------------ HTML
def font_css():
    f = lambda d, n: "file://" + os.path.join(d, n)  # noqa: E731
    css = ""
    for w in (700, 800):
        css += f"@font-face{{font-family:'Baloo 2';src:url('{f(STATIC, f'Baloo2-{w}.ttf')}');font-weight:{w}}}\n"
    for w in (400, 600, 700, 800):
        css += f"@font-face{{font-family:'Nunito';src:url('{f(STATIC, f'Nunito-{w}.ttf')}');font-weight:{w}}}\n"
    return css


def css(size):
    w, h = (210, 297) if size == "a4" else (215.9, 279.4)
    return font_css() + f"""
@page{{size:{w}mm {h}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#fff}}
.page{{width:{w}mm;height:{h}mm;position:relative;overflow:hidden;page-break-after:always;
  padding:12mm {(w - 186) / 2:.2f}mm 12mm;display:flex;flex-direction:column;color:{BK};font-family:'Nunito'}}
.page:last-child{{page-break-after:auto}}
.eyebrow{{font-weight:800;font-size:9pt;letter-spacing:0.14em;color:{DG};text-transform:uppercase}}
.eyebrow i{{font-style:normal;color:{MU};margin:0 1.6mm}}
h1{{font-family:'Baloo 2';font-weight:800;font-size:32pt;line-height:1.02;color:{DG};margin-top:0.6mm}}
.hdr{{display:flex;justify-content:space-between;align-items:flex-start}}
.chip{{font-weight:700;font-size:9pt;color:{DG};background:{CR};border-radius:20mm;padding:1.4mm 3.6mm;white-space:nowrap;margin-top:0.4mm}}
.rule{{height:0.7mm;background:{MU};border-radius:1mm;margin:2.6mm 0 3mm;width:100%}}
.instr{{font-weight:700;font-size:16pt;color:{BK};display:flex;align-items:center;gap:3mm}}
.instr .ic{{width:9mm;height:9mm;border-radius:50%;background:{CR};display:flex;align-items:center;justify-content:center;flex:none}}
.act{{flex:1;margin-top:4mm;display:flex;align-items:center;justify-content:center}}
.act svg{{width:{AW}mm;height:{AH}mm}}
.tip{{font-size:10.5pt;color:{GREY};margin-top:3mm;display:flex;gap:2mm;align-items:baseline}}
.tip b{{font-weight:800;color:{DG};font-size:8.5pt;letter-spacing:0.08em;text-transform:uppercase}}
.ftr{{height:13mm;display:flex;align-items:flex-end;justify-content:space-between;border-top:0.3mm solid {HAIR};margin-top:3mm;padding-top:2mm}}
.ftr img{{width:26mm;display:block}}
.ftr .t{{font-size:8pt;color:{GREY};padding-bottom:1.2mm}}
.ftr .n{{width:26mm;display:flex;justify-content:flex-end}}
.ftr .n span{{width:8.5mm;height:8.5mm;border-radius:50%;border:0.45mm solid {MU};font-weight:800;font-size:9pt;color:{DG};display:flex;align-items:center;justify-content:center}}
a{{color:inherit;text-decoration:none}}
"""


PENCIL = (f'<svg width="6.4mm" height="6.4mm" viewBox="0 0 24 24"><g transform="rotate(45 12 12)">'
          f'<rect x="9" y="1.5" width="6" height="15" rx="1" fill="{MU}" stroke="{DG}" stroke-width="1.3"/>'
          f'<path d="M9 16.5 L12 22 L15 16.5 Z" fill="#FFFFFF" stroke="{DG}" stroke-width="1.3" stroke-linejoin="round"/>'
          f'<path d="M11 20 L12 22 L13 20 Z" fill="{DG}"/></g></svg>')


def footer(num, free=False):
    text = (f"© {YEAR} Gyaan Garden · Free for personal &amp; classroom use · Not for redistribution · "
            f'More at <a href="https://www.gyaangarden.com">gyaangarden.com</a>' if free else
            f"© {YEAR} Gyaan Garden · For personal &amp; single-classroom use only")
    n = f"<span>{num}</span>" if num else ""
    return (f'<div class="ftr"><img src="file://{LOGO_BW}"><span class="t">{text}</span>'
            f'<span class="n">{n}</span></div>')


def activity_page(i, num, free=False):
    p = PAGES[i]
    s = p["section"]
    svg = f'<svg viewBox="0 0 {AW} {AH}" xmlns="http://www.w3.org/2000/svg">{p["draw"]()}</svg>'
    return (f'<div class="page"><div class="hdr"><div>'
            f'<div class="eyebrow">Step {s + 1}<i>•</i>{SECTIONS[s][0]}</div><h1>{p["title"]}</h1></div>'
            f'<div class="chip">{SKILL[s]}</div></div>'
            f'<div class="rule"></div>'
            f'<div class="instr"><span class="ic">{PENCIL}</span>{p["instr"]}</div>'
            f'<div class="act">{svg}</div>'
            f'<div class="tip"><b>For grown-ups</b><span>{p["tip"]}</span></div>'
            f'{footer(num, free)}</div>')


def mini_sheet(x, y, w, rot, inner):
    h = w * 1.3
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect x="{-w / 2 + 1.2}" y="{-h / 2 + 1.8}" width="{w}" height="{h}" rx="2.5" fill="#000" opacity="0.08"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="2.5" fill="#fff" stroke="{HAIR}" stroke-width="0.4"/>'
            f'<g transform="translate({-w / 2} {-h / 2})">{inner}</g></g>')


def cover(size, n_act, free=False):
    paper = "A4" if size == "a4" else "US Letter"
    s = 0.36
    # three fanned mini worksheets made from real pages
    def mini(idx):
        p = PAGES[idx]
        return (f'<text x="5" y="11" font-family="Baloo 2" font-weight="800" font-size="6" fill="{DG}">{p["title"]}</text>'
                f'<rect x="5" y="14" width="56" height="0.5" fill="{MU}"/>'
                f'<g transform="translate(5 19) scale({s})">{p["draw"]()}</g>')
    w = 76
    sheets = (mini_sheet(52, 92, w, -9, mini(17)) + mini_sheet(148, 92, w, 9, mini(35)) + mini_sheet(100, 84, w, 0, mini(0)))
    badges = (["Free sample", f"{n_act} pages", "Ages 2–3", paper] if free else
              [f"{n_act} activities", "Ages 2–3", paper, "Print &amp; trace"])
    b = "".join(f'<span class="cb">{x}</span>' for x in badges)
    sub = ("Free sample · 5 pages from the full workbook" if free else SUBTITLE)
    return f"""<div class="page" style="background:{CR};padding-top:14mm">
<div style="text-align:center"><img src="file://{LOGO_COL}" style="width:56mm"></div>
<div style="text-align:center;margin-top:9mm">
 <div class="eyebrow" style="font-size:10.5pt">Pre-writing<i>•</i>Ages 2–3</div>
 <div style="font-family:'Baloo 2';font-weight:800;font-size:54pt;line-height:1;color:{DG};margin-top:2mm">{PRODUCT}</div>
 <div style="font-weight:700;font-size:16pt;color:{BK};margin-top:2mm">{sub}</div>
 <div style="width:22mm;height:0.8mm;background:{MU};margin:5mm auto 0;border-radius:1mm"></div>
</div>
<div style="flex:1;display:flex;align-items:center;justify-content:center">
 <svg viewBox="0 0 200 170" style="width:186mm;height:158mm">{sheets}
 {place("bee", 22, 150, 30)}{place("flower", 178, 146, 34)}</svg></div>
<div style="text-align:center;margin-bottom:5mm">{b}</div>
<div style="text-align:center;font-weight:600;font-size:10.5pt;color:{DG}">
 Standing · Sleeping · Slanting · Zig-zag · Wavy · Curves · Circles · Spirals · Loops</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:6mm;border-top:0.3mm solid #DCCFAF;padding-top:3mm;font-size:8pt;color:{GREY}">
 <span>© {YEAR} Gyaan Garden. All rights reserved. Not for resale or sharing.</span>
 <span style="font-weight:800;letter-spacing:0.14em;color:{DG}">WHERE KNOWLEDGE GROWS</span>
 <a href="https://www.gyaangarden.com" style="font-weight:700;color:{DG}">gyaangarden.com</a></div>
<style>.cb{{display:inline-block;font-weight:800;font-size:12pt;color:{BK};background:{MU};border-radius:20mm;padding:1.8mm 5.5mm;margin:0 1.3mm}}</style>
</div>"""


def page_head(eyebrow, title):
    return (f'<div class="hdr"><div><div class="eyebrow">{eyebrow}</div><h1>{title}</h1></div></div>'
            f'<div class="rule"></div>')


def note_page(free=False):
    li = lambda t: f'<li style="margin:2mm 0">{t}</li>'  # noqa: E731
    h2 = lambda t: f'<div style="font-family:\'Baloo 2\';font-weight:800;font-size:18pt;color:{DG};margin:6mm 0 1mm">{t}</div>'  # noqa: E731
    skills = "".join(f'<div style="background:{CR};border-radius:3mm;padding:3mm 4mm"><div style="font-weight:800;color:{DG};font-size:11pt">{a}</div>'
                     f'<div style="font-size:10pt;color:{GREY}">{b}</div></div>'
                     for a, b in [("Pencil control", "Holding and guiding a crayon"),
                                  ("Hand–eye coordination", "Following a path with the eyes and hand"),
                                  ("Pre-writing strokes", "The lines inside every letter and number"),
                                  ("Focus &amp; confidence", "Finishing a task from start to end")])
    return f"""<div class="page">{page_head("For parents &amp; teachers", "Hello, grown-ups!")}
<div style="font-size:12pt;line-height:1.55;color:{BK}">
<p>Every letter and number is made of a few simple strokes. This workbook practises them one at a time, from easy
standing lines to loops, so little hands are ready for writing later. Each page takes about <b>3–5 minutes</b>.</p>
{h2("What your child practises")}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">{skills}</div>
{h2("How each page works")}
<ul style="padding-left:6mm">
{li("Start at the <b>yellow dot</b> and follow the <b>green arrow</b>.")}
{li("Trace the grey dashed line inside the lane.")}
{li("<b>Your turn!</b> rows have no dashes: your child draws inside the lane on their own.")}
{li("When the tracing is done, your child can colour the pictures.")}
</ul>
{h2("Printing &amp; tips")}
<ul style="padding-left:6mm">
{li("Print at <b>Actual size / 100%</b>. Black &amp; white printing works well.")}
{li("Use a thick crayon, a chunky pencil, or a finger first.")}
{li("Laminate pages or use a plastic sleeve to reuse them with dry-erase markers.")}
{li("Little and often works best: one or two pages a day is plenty. Praise every try.")}
</ul></div>
<div style="flex:1"></div>{footer(None, free)}</div>"""


def contents_page():
    first = {}
    for i, p in enumerate(PAGES):
        first.setdefault(p["section"], FIRST_ACT + i)
    rows = ""
    for i, (name, sub) in enumerate(SECTIONS):
        end = (first.get(i + 1, FIRST_ACT + N_ACT)) - 1
        rows += (f'<div style="display:flex;align-items:center;padding:2.7mm 0;border-bottom:0.3mm solid {HAIR}">'
                 f'<span style="width:9mm;height:9mm;border-radius:50%;background:{CR};color:{DG};font-weight:800;font-size:11pt;display:flex;align-items:center;justify-content:center;margin-right:5mm">{i + 1}</span>'
                 f'<span style="font-family:\'Baloo 2\';font-weight:800;font-size:16pt;color:{DG}">{name}</span>'
                 f'<span style="font-size:11pt;color:{GREY};margin-left:4mm">{sub}</span>'
                 f'<span style="flex:1"></span><span style="font-weight:700;font-size:11.5pt;color:{BK}">pages {first[i]}–{end}</span></div>')
    rows += (f'<div style="display:flex;align-items:center;padding:2.7mm 0">'
             f'<span style="width:9mm;margin-right:5mm"></span>'
             f'<span style="font-family:\'Baloo 2\';font-weight:800;font-size:16pt;color:{DG}">My Certificate</span>'
             f'<span style="flex:1"></span><span style="font-weight:700;font-size:11.5pt;color:{BK}">page {FIRST_ACT + N_ACT}</span></div>')
    return f"""<div class="page">{page_head("Contents", "What’s inside")}
<div style="font-size:12pt;color:{GREY};margin-bottom:3mm">{N_ACT} tracing activities in 10 steps, from easiest to hardest.</div>
{rows}<div style="flex:1"></div>{footer(3)}</div>"""


def reward_page(num, free=False):
    stars = "".join(place("star", 18 + i * 36, 15, 24) for i in range(5))
    line_ = lambda w: f'<div style="width:{w}mm;border-bottom:0.4mm solid {BK};height:14mm"></div>'  # noqa: E731
    return f"""<div class="page"><div style="flex:1;border:0.8mm solid {DG};border-radius:5mm;padding:2.5mm;display:flex">
<div style="flex:1;border:0.4mm solid {MU};border-radius:3.5mm;padding:12mm 10mm;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="file://{LOGO_COL}" style="width:50mm">
<div class="eyebrow" style="margin-top:8mm;font-size:10.5pt">Certificate of achievement</div>
<div style="font-family:'Baloo 2';font-weight:800;font-size:50pt;color:{DG};line-height:1;margin-top:3mm">Well done!</div>
<svg viewBox="0 0 180 30" style="width:120mm;margin-top:5mm">{stars}</svg>
<div style="font-weight:600;font-size:15pt;margin-top:8mm">This certificate is proudly given to</div>
{line_(130)}
<div style="font-weight:600;font-size:15pt;margin-top:8mm">for finishing</div>
<div style="font-family:'Baloo 2';font-weight:800;font-size:28pt;color:{DG};line-height:1.1;margin-top:1mm">{PRODUCT}</div>
<div style="font-weight:700;font-size:12pt;color:{GREY}">{SUBTITLE}</div>
<div style="flex:1;display:flex;align-items:center"><svg viewBox="0 0 120 56" style="width:96mm">{place("child", 34, 28, 50)}{place("flower", 86, 28, 50)}</svg></div>
<div style="display:flex;gap:24mm;font-size:10.5pt;color:{GREY}"><div>{line_(56)}Date</div><div>{line_(56)}Signed</div></div>
</div></div>{footer(num, free)}</div>"""


def terms_page(free=False):
    ic = lambda n: f'<img src="file://{ICONS}/icon-{n}.svg" style="width:6.5mm;height:6.5mm;vertical-align:-1.6mm;margin-right:2mm">'  # noqa: E731
    li = lambda t: f'<li style="margin:0.8mm 0">{t}</li>'  # noqa: E731
    name = f"{PRODUCT}{' (Free Sample)' if free else ''}"
    sec = lambda t: f'<div style="font-family:\'Baloo 2\';font-weight:800;font-size:14pt;color:{DG};margin-top:4.5mm">{t}</div>'  # noqa: E731
    return f"""<div class="page" style="font-size:11pt;line-height:1.45;color:{BK}">
<div style="text-align:center"><img src="file://{LOGO_COL}" style="width:52mm"></div>
<div style="text-align:center;margin-top:5mm"><span style="font-family:'Baloo 2';font-weight:800;font-size:32pt;color:{DG}">Thank You!</span> {ic('heart')}</div>
<p style="text-align:center">Thank you for choosing <b>{name}</b> by Gyaan Garden.<br>We hope your little learner enjoys every page!</p>
<div class="rule" style="width:22mm;margin:4mm auto 0"></div>
{sec(ic('tick') + 'YOU MAY')}
<ul style="padding-left:15mm">{li('Print unlimited copies for your own children or your own classroom')}{li('Laminate pages for reuse')}
{li('Share with your own students through a private, password-protected platform')}</ul>
{sec(ic('cross') + 'YOU MAY NOT')}
<ul style="padding-left:15mm">{li('Share, upload or forward this file to others')}{li('Resell, redistribute or sell printed copies')}
{li('Remove the Gyaan Garden name or copyright notice')}{li('Use any part of this file in your own products or for AI training')}</ul>
<p style="margin-top:3mm">Sharing with a friend or fellow teacher? Please send them the link to our store instead.</p>
<p>Full Terms of Use: <a href="https://www.gyaangarden.com/terms" style="color:{DG};font-weight:800">www.gyaangarden.com/terms</a></p>
{sec("LET’S STAY CONNECTED " + ic('sprout'))}
<table style="margin-left:9mm;font-size:11pt;border-spacing:0 0.4mm"><tr><td style="width:28mm;color:{GREY}">Instagram</td><td><a href="https://www.instagram.com/gyaangarden">@gyaangarden</a></td></tr>
<tr><td style="color:{GREY}">Pinterest</td><td><a href="https://www.pinterest.com/gyaangarden">gyaangarden</a></td></tr>
<tr><td style="color:{GREY}">Facebook</td><td>Gyaan Garden</td></tr>
<tr><td style="color:{GREY}">Email</td><td><a href="mailto:hello.gyaangarden@gmail.com">hello.gyaangarden@gmail.com</a></td></tr>
<tr><td style="color:{GREY}">Website</td><td><a href="https://www.gyaangarden.com">www.gyaangarden.com</a></td></tr></table>
<p style="margin-top:2mm">We’d love to see your little learners in action — tag @gyaangarden!</p>
{sec('CREDITS')}
<p style="font-size:9.5pt;color:{GREY}">Fonts: Baloo 2 &amp; Nunito (SIL Open Font License).
Illustrations: original Gyaan Garden illustrations (made with Claude, AI-assisted). No third-party clipart.</p>
<div style="flex:1"></div>
<p style="text-align:center;font-size:9.5pt;color:{DG}">© {YEAR} Gyaan Garden. All rights reserved.<br><b style="letter-spacing:0.14em">WHERE KNOWLEDGE GROWS</b></p>
</div>"""


SAMPLE_IDX = [0, 6, 17, 23, 35]      # free sample: one page from 5 different steps


def build_html(size, only=None, free=False, extra=()):
    parts = []
    if free:
        parts += [cover(size, 2 + len(SAMPLE_IDX) + 1, free=True), note_page(free=True)]
        parts += [activity_page(i, 3 + k, free=True) for k, i in enumerate(SAMPLE_IDX)]
        parts.append(terms_page(free=True))
    elif only is not None:
        if "cover" in extra:
            parts.append(cover(size, N_ACT))
        parts += [activity_page(i - 1, FIRST_ACT + i - 1) for i in only]
        if "cert" in extra:
            parts.append(reward_page(FIRST_ACT + N_ACT))
    else:
        parts += [cover(size, N_ACT), note_page(), contents_page()]
        parts += [activity_page(i, FIRST_ACT + i) for i in range(N_ACT)]
        parts += [reward_page(FIRST_ACT + N_ACT), terms_page()]
    title = f"{PRODUCT} – {SUBTITLE}" + (" – Free Sample" if free else "")
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{css(size)}</style></head><body>{"".join(parts)}</body></html>')


def to_pdf(html_path, pdf_path, title, subject):
    tmp = pdf_path + ".tmp.pdf"
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                    "--no-pdf-header-footer", f"--print-to-pdf={tmp}", "file://" + html_path],
                   check=True, capture_output=True)
    from pypdf import PdfReader, PdfWriter
    r = PdfReader(tmp)
    w = PdfWriter(clone_from=r)
    w.add_metadata({"/Title": title, "/Author": "Gyaan Garden", "/Subject": subject,
                    "/Creator": "Gyaan Garden", "/Keywords": "pre-writing, line tracing, ages 2-3, printable"})
    with open(pdf_path, "wb") as fh:
        w.write(fh)
    os.remove(tmp)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--pages")
    ap.add_argument("--size", default="both")
    ap.add_argument("--free", action="store_true")
    ap.add_argument("--name", default="pack")
    ap.add_argument("--extra", default="")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    only = [int(x) for x in a.pages.split(",")] if a.pages else None
    for size in (["a4", "letter"] if a.size == "both" else [a.size]):
        html = build_html(size, only, a.free, a.extra.split(","))
        hp = os.path.join(a.out, f"{a.name}-{size}.html")
        open(hp, "w").write(html)
        title = f"{PRODUCT} – {SUBTITLE}" + (" (Free Sample)" if a.free else "")
        to_pdf(hp, os.path.join(a.out, f"{a.name}-{size}.pdf"), title, "Ages 2–3 · pre-writing line tracing")
        print("built", size)
