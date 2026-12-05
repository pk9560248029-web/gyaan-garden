"""Gyaan Garden - PRE-WRITING LINES, 50 chapters (Age 2), Garden Friends style.

Chapter list from Pankaj (3 Dec 2026). One chapter per page.
Page 1 cover, page 2 contents, chapter n on page n + 2, last page Thank you + Terms.

Usage:  python build_chapters.py <out_dir> [--size a4|letter|both] [--free] [--chapters 1,6,22] [--name x]
"""
import argparse
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B          # noqa: E402  (geometry, lanes, css, footer, terms, pdf export)
import garden_friends as GS      # noqa: E402

from build import (line, zigzag, wave, hops, loops, circle, spiral, chain, trim, _d, _at,  # noqa: E402,F401
                   AW, AH, DG, MU, CR, BK, GREY, HAIR, EDGE, LANE, DASH)

PRODUCT = "Pre-Writing Lines"
SUBTITLE = "50 Chapters of Tracing Practice"
AGE = "Age 2 Years"
B.PRODUCT, B.SUBTITLE = PRODUCT, SUBTITLE
YEAR = B.YEAR

CHAPTERS = [
    "Welcome to Pre-Writing", "Meet Your Pencil", "Finger Movement Activities", "Pencil Control Warm-Up",
    "Free Hand Scribbling", "Standing Lines – Introduction", "Standing Lines – Trace the Dots",
    "Standing Lines – Short Practice", "Standing Lines – Long Practice", "Standing Lines – Picture Activities",
    "Sleeping Lines – Introduction", "Sleeping Lines – Trace the Dots", "Sleeping Lines – Short Practice",
    "Sleeping Lines – Long Practice", "Sleeping Lines – Picture Activities", "Slanting Lines – Introduction",
    "Slanting Lines – Right Slant", "Slanting Lines – Left Slant", "Slanting Lines – Trace the Dots",
    "Slanting Lines – Picture Activities", "Zigzag Lines – Introduction", "Zigzag Lines – Small Zigzags",
    "Zigzag Lines – Big Zigzags", "Zigzag Lines – Trace the Dots", "Zigzag Lines – Picture Activities",
    "Curved Lines – Introduction", "Curved Lines – Upward Curves", "Curved Lines – Downward Curves",
    "Curved Lines – Trace the Dots", "Curved Lines – Picture Activities", "Wavy Lines – Introduction",
    "Wavy Lines – Small Waves", "Wavy Lines – Big Waves", "Wavy Lines – Trace the Dots",
    "Wavy Lines – Picture Activities", "Loops and Curves – Introduction", "Simple Loop Tracing",
    "Circular Movement Practice", "Spiral Movement – Basic Practice", "Mixed Curve Practice",
    "Trace the Straight Roads", "Trace the Curved Roads", "Help Animals Reach Their Homes",
    "Help Vehicles Reach Their Places", "Follow the Simple Paths", "Mixed Line Tracing – Level 1",
    "Mixed Line Tracing – Level 2", "Mixed Line Tracing – Level 3", "My Pre-Writing Practice Review",
    "My Achievement Certificate",
]
assert len(CHAPTERS) == 50
GROUPS = [("Getting Ready", "Hand warm-up"), ("Standing Lines", "Top-to-bottom strokes"),
          ("Sleeping Lines", "Left-to-right strokes"), ("Slanting Lines", "Diagonal strokes"),
          ("Zigzag Lines", "Sharp turns"), ("Curved Lines", "Curved strokes"), ("Wavy Lines", "Smooth curves"),
          ("Loops & Curves", "Round movements"), ("Roads & Paths", "Following a path"),
          ("Review & Reward", "Putting it together")]
CW = 16.0


def group(n):
    return GROUPS[(n - 1) // 5]


# ------------------------------------------------------------------ drawing helpers
def pic(name, cx, cy, size=36, outline=False, flip=False):
    return GS.place(name, cx, cy, size, outline=outline, flip=flip)


def lane(pts, cw=CW, mode="guide", arrow=True, start=True):
    """guide: lane + dashes · own: lane only · dots: lane + big dots · finger: wide lane, finger marker
       demo: solid example line (no lane)."""
    d = _d(pts)
    if mode == "demo":
        out = f'<path d="{d}" fill="none" stroke="{DG}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        out = (f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="{cw + 0.9:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
               f'<path d="{d}" fill="none" stroke="{LANE}" stroke-width="{cw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    if mode == "guide":
        out += (f'<path d="{d}" fill="none" stroke="{DASH}" stroke-width="1.06" stroke-dasharray="2.94 4.06" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    elif mode == "dots":
        # evenly spaced dots after the arrow; a dot on every sharp corner and on the end of the line
        cum = [0.0]
        for i in range(1, len(pts)):
            cum.append(cum[-1] + math.dist(pts[i - 1], pts[i]))
        total, first = cum[-1], 15.0

        def at(t):
            j = 0
            while j < len(cum) - 2 and cum[j + 1] < t:
                j += 1
            seg = cum[j + 1] - cum[j] or 1
            u = min(max((t - cum[j]) / seg, 0), 1)
            return (pts[j][0] + u * (pts[j + 1][0] - pts[j][0]), pts[j][1] + u * (pts[j + 1][1] - pts[j][1]))
        breaks = [first]
        for i in range(1, len(pts) - 1):
            a1 = math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0])
            a2 = math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0])
            d = abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi)
            if d > math.radians(35) and cum[i] > first + 3:
                breaks.append(cum[i])
        breaks.append(total)
        ts = [first]
        for t0, t1 in zip(breaks, breaks[1:]):
            n = max(1, round((t1 - t0) / 6.5))
            ts += [t0 + (t1 - t0) * k / n for k in range(1, n + 1)]
        dots = [at(t) for t in ts]
        out += "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.35" fill="#6A6A6A"/>' for x, y in dots)
    if arrow:
        x, y, ang = _at(pts, 10 if mode != "finger" else 14)
        s = 1.25 if mode == "finger" else 1.0
        out += (f'<path d="M3.4 0 L-2.4 -3.1 L-1.1 0 L-2.4 3.1 Z" fill="{DG}" stroke="{DG}" stroke-width="0.5" '
                f'stroke-linejoin="round" transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f}) scale({s})"/>')
    if start:
        sx, sy = pts[0]
        if mode == "finger":
            out += pic("hand_dot", sx, sy, 13) if "hand_dot" in GS.ALL else ""
        else:
            out += f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="2.7" fill="{MU}" stroke="{DG}" stroke-width="0.7"/>'
    if mode == "own" and math.dist(pts[0], pts[-1]) > 8:
        ex, ey = pts[-1]
        out += f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="2.0" fill="none" stroke="{DG}" stroke-width="0.7"/>'
    return out


def tag(x, y, text, fill=MU, anchor="start", w=None):
    w = w or (4.6 + 2.05 * len(text))
    x0 = x if anchor == "start" else x - w / 2
    x0 = min(max(x0, 1), AW - w - 1)
    return (f'<rect x="{x0:.2f}" y="{y - 3.4:.2f}" width="{w:.1f}" height="6.8" rx="3.4" fill="{fill}"/>'
            f'<text x="{x0 + w / 2:.2f}" y="{y + 1.25:.2f}" text-anchor="middle" font-family="Nunito" '
            f'font-weight="800" font-size="3.5" fill="{BK}">{text}</text>')


def your_turn(x, y, anchor="start"):
    return tag(x, y, "Your turn!", anchor=anchor, w=25)


def panel(x, y, w, h, label=None, fill="#FFFFFF"):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{HAIR}" stroke-width="0.5"/>'
    if label:
        out += (f'<text x="{x + 5}" y="{y + 8}" font-family="Baloo 2" font-weight="800" font-size="5.2" '
                f'fill="{DG}">{label}</text>')
    return out


def txt(x, y, s, size=5, weight=800, fam="Baloo 2", fill=DG, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def shape(kind, x, y, w, h):
    """A line of the given kind inside box (x, y, w, h)."""
    cx, cy = x + w / 2, y + h / 2
    if kind == "standing":
        return line((cx, y), (cx, y + h))
    if kind == "sleeping":
        return line((x, cy), (x + w, cy))
    if kind == "right":          # top-left to bottom-right
        return line((x, y), (x + w, y + h))
    if kind == "left":           # top-right to bottom-left
        return line((x + w, y), (x, y + h))
    if kind == "zigzag":
        return zigzag((x, cy), (x + w, cy), h / 2, 2)
    if kind == "up":             # upward curve (arch)
        return hops((x, y + h), (x + w, y + h), h, 1)
    if kind == "down":           # downward curve (cup)
        return hops((x, y), (x + w, y), h, 1, up=False)
    if kind == "wavy":
        return wave((x, cy), (x + w, cy), h / 2, 1.5)
    if kind == "circle":
        return circle(cx, cy, min(w, h) / 2)
    if kind == "spiral":
        return spiral(cx, cy, min(w, h) / 2, min(w, h) * 0.08, 1.6)
    if kind == "loop":
        n = 2
        return loops((x, y + h), (x + w, y + h), n, h / (w / (2 * math.pi * n)) / 2 * 1.0)
    raise ValueError(kind)


def path_between(a, A, b, Bp, pts, sa=34, sb=34, mode="guide", cw=CW):
    pts = trim(pts, A, 0 if a is None else sa / 2 + cw / 2 - 3, Bp, sb / 2 + cw / 2 - 3)
    return (pic(a, *A, sa) if a else "") + pic(b, *Bp, sb) + lane(pts, cw, mode)


def rows(n, a, b, gen, size=34, top=None, bottom=None, x0=22, x1=AW - 22, cw=CW, own_last=True, mode="guide"):
    top = top if top is not None else size / 2 + 8
    bottom = bottom if bottom is not None else AH - size / 2 - 4
    out = ""
    for i in range(n):
        y = top + (bottom - top) * (i / (n - 1) if n > 1 else 0.5)
        own = own_last and i == n - 1 and n > 1
        A, Bp = (x0, y), (x1, y)
        if a is None and b is None:
            out += lane(gen(A, Bp), cw, "own" if own else mode)
        else:
            out += path_between(a, A, b, Bp, gen(A, Bp), size, size, "own" if own else mode, cw)
        if own:
            out += your_turn(max(x0 - (size / 2 if a else 0), 2), y - (size / 2 if a else cw / 2) - 6)
    return out


def cols(n, a, b, gen, size=34, left=None, right=None, y0=None, y1=None, cw=CW, own_last=True, mode="guide"):
    left = left if left is not None else (size / 2 + 8 if a else 14)
    right = right if right is not None else AW - (size / 2 + 8 if a else 14)
    y0 = y0 if y0 is not None else (size / 2 + 10 if a else 14)
    y1 = y1 if y1 is not None else AH - (size / 2 + 3 if b else 8)
    out = ""
    for i in range(n):
        x = left + (right - left) * (i / (n - 1) if n > 1 else 0.5)
        own = own_last and i == n - 1 and n > 1
        if a is None and b is None:
            out += lane(gen((x, y0), (x, y1)), cw, "own" if own else mode)
        else:
            out += path_between(a, (x, y0), b, (x, y1), gen((x, y0), (x, y1)), size, size, "own" if own else mode, cw)
        if own:
            out += your_turn(x, (y0 - cw / 2 - 4.2) if a is None else 3.6, anchor="middle")
    return out


L = line
ZZ = lambda amp, n: (lambda a, b: zigzag(a, b, amp, n))          # noqa: E731
WV = lambda amp, n: (lambda a, b: wave(a, b, amp, n))            # noqa: E731
HP = lambda h, n, up=True: (lambda a, b: hops(a, b, h, n, up))   # noqa: E731


# ------------------------------------------------------------------ page templates
INTRO = {
    "standing": ("standing line", "Top to bottom, like rain.", "raindrop"),
    "sleeping": ("sleeping line", "Left to right, like a road.", "car"),
    "right": ("slanting line", "Roll down, like a ball.", "ball"),
    "zigzag": ("zigzag line", "Up, down, up, down!", "bee"),
    "up": ("curved line", "Up and over, like a frog hop.", "frog"),
    "wavy": ("wavy line", "Smooth waves, like the sea.", "boat"),
}


def intro(kind):
    name, say, friend = INTRO[kind]
    out = panel(0, 0, AW, 70, fill=CR)
    # demo shape on the left
    box = {"standing": (34, 10, 0, 50), "sleeping": (12, 35, 56, 0), "right": (14, 12, 44, 46),
           "zigzag": (10, 22, 60, 26), "up": (10, 18, 60, 40), "wavy": (10, 22, 60, 26)}[kind]
    out += lane(shape(kind, *box), mode="demo")
    out += txt(86, 22, "This is a", 5.2, 700, "Nunito", BK)
    out += txt(86, 36, name, 11.5)
    out += txt(86, 48, say, 5.2, 700, "Nunito", BK)
    out += pic(friend, AW - 20, 54, 26)
    # two big practice lanes: finger, then crayon
    if kind == "standing":
        out += lane(shape(kind, 30, 96, 60, 84), 20, "finger") + tag(60, 81.5, "1  Finger", anchor="middle")
        out += lane(shape(kind, 96, 96, 60, 84), 20, "guide") + tag(126, 81.5, "2  Crayon", anchor="middle")
    else:
        bx = {"sleeping": (20, 0), "right": (20, 0), "zigzag": (12, 13), "up": (14, 28), "wavy": (12, 13)}[kind]
        for i, (lab, mode) in enumerate((("1  Finger", "finger"), ("2  Crayon", "guide"))):
            y = 82 + i * 54
            if kind == "sleeping":
                pts = shape(kind, 22, y + 20, AW - 44, 0)
            elif kind == "right":
                pts = line((24, y + 8), (AW - 24, y + 40))
            elif kind == "up":
                y = (82, 142)[i]
                pts = hops((22, (120, 182)[i]), (AW - 22, (120, 182)[i]), 28, 1)
            else:
                pts = shape(kind, 22, y + 6, AW - 44, 30)
            out += lane(pts, 20, mode) + tag(2, y - (7.5 if kind == "right" else 5), lab)
    return out


def dotted_rows(kind, n=4):
    out = ""
    top, bot = 14, AH - 10
    for i in range(n):
        y = top + (bot - top) * i / (n - 1)
        if kind == "sleeping":
            pts = line((16, y), (AW - 16, y))
        elif kind == "zigzag":
            pts = zigzag((16, y), (AW - 16, y), 9, 4)
        elif kind == "wavy":
            pts = wave((16, y), (AW - 16, y), 9, 2.5)
        out += lane(pts, 15, "own" if i == n - 1 else "dots")
        if i == n - 1:
            out += your_turn(4, y - 14)
    return out


def short_vertical(nr=3, nc=5):
    out = ""
    for r in range(nr):
        y0 = 12 + r * (AH - 8) / nr
        for c in range(nc):
            x = 20 + c * (AW - 40) / (nc - 1)
            own = r == nr - 1
            out += lane(line((x, y0), (x, y0 + 34)), 16, "own" if own else "guide")
        out += pic("star", AW - 8, y0 + 19, 0.01) if False else ""
        if r == nr - 1:
            out += your_turn(4, y0 - 12.6)
    return out


def short_horizontal(nr=5, nc=3):
    out = ""
    for r in range(nr):
        y = 12 + r * (AH - 22) / (nr - 1)
        for c in range(nc):
            x0 = 10 + c * (AW - 10) / nc
            out += lane(line((x0 + 8, y), (x0 + (AW - 10) / nc - 16, y)), 15, "own" if r == nr - 1 else "guide")
        if r == nr - 1:
            out += your_turn(4, y - 11)
    return out


def slant_rows(kind, nr=3, nc=4, mode=None):
    out = ""
    h = 30
    step = (AH - 12 - h - 8) / (nr - 1)
    for r in range(nr):
        y0 = 12 + r * step
        own = r == nr - 1
        for c in range(nc):
            x0 = 14 + c * (AW - 28 - 30) / (nc - 1)
            k = kind if kind in ("right", "left") else ("right" if (c % 2 == 0) else "left")
            sw = 30 if (kind in ("right", "left") or nc <= 3) else 22
            x0 += (30 - sw) / 2
            pts = line((x0, y0), (x0 + sw, y0 + h)) if k == "right" else line((x0 + sw, y0), (x0, y0 + h))
            out += lane(pts, 15, "own" if own else (mode or "guide"))
        if own:
            out += your_turn(AW / 2, y0 - (step - h) / 2, anchor="middle")
    return out


def sun_rays():
    sx, sy = AW / 2, 28
    out = pic("sun", sx, sy, 48)
    for i, (s0, t) in enumerate([((sx - 34, 66), (26, AH - 22)), ((sx, 66), (AW / 2, AH - 22)),
                                  ((sx + 34, 66), (AW - 26, AH - 22))]):
        out += pic("flower", *t, 38) + lane(trim(line(s0, t), None, 0, t, 21), CW, "own" if i == 2 else "guide")
    return out + your_turn(sx + 46, 66)


def curve_rows(up=True, n=3, humps=3, h=26):
    out = ""
    for i in range(n):
        y = (52 + i * 56) if up else (16 + i * 56)
        pts = hops((18, y), (AW - 18, y), h, humps, up)
        out += lane(pts, 15, "own" if i == n - 1 else "guide")
        if i == n - 1:
            out += your_turn(4, y - (h + 14 if up else 12.5))
    return out


def curve_dots():
    out = ""
    specs = [(True, 42), (False, 68), (True, 130), (False, 156)]
    for i, (up, y) in enumerate(specs):
        out += lane(hops((16, y), (AW - 16, y), 18, 3, up), 13, "own" if i == 3 else "dots")
    return out + your_turn(4, 143)


def welcome():
    legend = (lane(line((14, 130), (64, 130)), 14, "guide") + txt(76, 128, "Start at the yellow dot.", 4.8, 700, "Nunito", BK)
              + txt(76, 135, "Follow the arrow and the dashes.", 4.8, 600, "Nunito", GREY)
              + lane(line((14, 152), (64, 152)), 14, "own") + txt(76, 150, "Your turn! No dashes:", 4.8, 700, "Nunito", BK)
              + txt(76, 157, "draw inside the lane on your own.", 4.8, 600, "Nunito", GREY)
              + lane(line((14, 174), (64, 174)), 14, "dots") + txt(76, 172, "Trace the dots", 4.8, 700, "Nunito", BK)
              + txt(76, 179, "to join them into a line.", 4.8, 600, "Nunito", GREY))
    return (panel(0, 0, AW, 108, fill=CR) + pic("ankur", 40, 56, 70)
            + txt(80, 30, "Hello, little gardener!", 9.5)
            + txt(80, 42, "I’m Ankur. Let’s grow our lines together,", 4.8, 600, "Nunito", BK)
            + txt(80, 49, "one small step every day.", 4.8, 600, "Nunito", BK)
            + txt(80, 64, "For grown-ups", 5.2)
            + "".join(txt(80, 72 + i * 7, s, 4.2, 600, "Nunito", BK) for i, s in enumerate([
                "• Print at Actual size / 100%. B&amp;W printing is fine.",
                "• Use a thick crayon. Finger first, then crayon.",
                "• One or two chapters a day is plenty.",
                "• Sit together and praise every try.",
                "• Laminate pages to reuse with dry-erase markers."]))
            + txt(0, 120, "How each page works", 6.5) + legend)


def meet_pencil():
    out = pic("pencil", 56, AH / 2, 176, outline=True)
    out += panel(104, 22, 80, 46, fill=CR)
    out += txt(110, 36, "Hello! I’m Pencil.", 6.4)
    out += txt(110, 46, "Colour me with", 4.8, 600, "Nunito", BK)
    out += txt(110, 53, "your favourite crayon.", 4.8, 600, "Nunito", BK)
    out += panel(104, 82, 80, 80)
    out += txt(110, 94, "Hold your crayon", 5.6) + txt(110, 101, "like this:", 5.6)
    for i, s in enumerate(["Pinch it with your", "thumb and finger.", "Rest it on your", "middle finger.",
                           "Hold the paper still", "with your other hand."]):
        out += txt(110, 112 + i * 7 + (i // 2) * 3, s, 4.4, 600, "Nunito", BK)
    return out


def finger_paths():
    out = ""
    specs = [("bunny", "carrot", L), ("bee", "flower", WV(12, 1.5)), ("frog", "lilypad", HP(26, 2))]
    for i, (a, b, g) in enumerate(specs):
        y = 26 + i * 64 + (14 if i == 2 else 0)
        A, Bp = (20, y), (AW - 20, y)
        pts = trim(g(A, Bp), A, 19, Bp, 19)
        out += pic(a, *A, 36) + pic(b, *Bp, 36) + lane(pts, 22, "finger")
    return out


def warmup():
    out = ""
    pics = ["apple", "star", "ball", "flower", "balloon", "carrot"]
    for k, p in enumerate(pics):
        c, r = k % 2, k // 2
        x0, y = 10 + c * 94, 30 + r * 62
        own = r == 2
        out += lane(trim(line((x0, y), (x0 + 66, y)), None, 0, (x0 + 66, y), 17), 14, "own" if own else "guide") + pic(p, x0 + 66, y, 28)
    return out + your_turn(4, 30 + 2 * 62 - 18)


def scribble():
    out = pic("balloon", 46, 70, 100, outline=True) + pic("balloon", 138, 62, 82, outline=True)
    out += pic("balloon", 112, 150, 62, outline=True)
    return out


def loops_intro():
    out = panel(0, 0, AW, 70, fill=CR)
    for i, (k, lab) in enumerate((("loop", "loop"), ("circle", "circle"), ("spiral", "spiral"))):
        x = 10 + i * 60
        if k == "loop":
            pts = loops((x, 46), (x + 44, 46), 2, 2.0)
        elif k == "circle":
            pts = circle(x + 22, 32, 17)
        else:
            pts = spiral(x + 22, 32, 18, 3, 2.0)
        out += lane(pts, mode="demo") + txt(x + 22, 64, lab, 7, anchor="middle")
    for i, (lab, mode) in enumerate((("1  Finger", "finger"), ("2  Crayon", "guide"))):
        y = 124 + i * 58
        pts = chain(line((16, y), (42, y)), loops((42, y), (AW - 42, y), 2, 2.5), line((AW - 42, y), (AW - 16, y)))
        out += lane(pts, 13 if mode == "guide" else 14, mode) + tag(2, y - 46, lab)
    return out


def loop_rows(a, b, n=2, rows_=3, ratio=2.5):
    out = ""
    for i in range(rows_):
        y = 60 + 58 * i
        x0, x1 = 40, AW - 40
        full = chain(line((20, y), (x0, y)), loops((x0, y), (x1, y), n, ratio), line((x1, y), (AW - 20, y)))
        full = trim(full, (20, y), 15, (AW - 20, y), 15)
        own = i == rows_ - 1
        out += pic(a, 20, y - 2, 28) + pic(b, AW - 20, y - 2, 28) + lane(full, 12, "own" if own else "guide")
        if own:
            out += your_turn(6, y - 28)
    return out


def circles(name="ball", d=62):
    out = ""
    for k, (cx, cy) in enumerate(((AW * .25, AH * .25), (AW * .75, AH * .25), (AW * .25, AH * .75), (AW * .75, AH * .75))):
        out += pic(name, cx, cy, d * 0.5) + lane(circle(cx, cy, d / 2), 15, "own" if k == 3 else "guide")
    return out + your_turn(AW * .75, AH - 3.6, anchor="middle")


def snail_spiral():
    size, cx, cy = 150, AW / 2, AH / 2 + 18
    sx, sy = cx - size / 2 + 0.40 * size, cy - size / 2 + 0.50 * size
    return pic("snail", cx, cy, size) + lane(spiral(sx, sy, 50, 8.5, 2.0), 14)


def mixed_curves():
    out = ""
    gens = [HP(18, 3), HP(18, 3, False), WV(10, 2.5), None]
    for i, g in enumerate(gens):
        y = [30, 58, 106, 168][i]
        if g is None:
            x0, x1 = 46, AW - 46
            pts = chain(line((22, y + 8), (x0, y + 8)), loops((x0, y + 8), (x1, y + 8), 2, 2.4), line((x1, y + 8), (AW - 22, y + 8)))
            out += pic("butterfly", 18, y, 26) + pic("flower", AW - 18, y, 26) + lane(trim(pts, (22, y), 12, (AW - 22, y), 12), 13, "own")
            out += your_turn(4, y - 22)
        else:
            A, Bp = (18, y), (AW - 18, y)
            out += path_between("butterfly", A, "flower", Bp, g(A, Bp), 26, 26, "guide", 14)
    return out


def straight_roads():
    out = path_between("car", (20, 22), "garage", (AW - 20, 22), line((20, 22), (AW - 20, 22)), 34, 36, "guide", 18)
    out += path_between("bus", (36, 66), "school", (36, AH - 22), line((36, 66), (36, AH - 22)), 34, 38, "guide", 18)
    pts = chain(line((92, 66), (92, 140)), line((92, 140), (AW - 40, 140)))
    out += pic("car", 92, 66, 34) + pic("house", AW - 20, 140, 38) + lane(trim(pts, (92, 66), 23, (AW - 20, 140), 25), 18, "own")
    return out + your_turn(110, 74)


def curved_roads():
    out = path_between("bus", (20, 40), "school", (AW - 20, 40), wave((20, 40), (AW - 20, 40), 22, 1), 34, 38, "guide", 18)
    pts = chain(line((24, 112), (60, 112)),
                [(60 + 30 * math.sin(math.pi * t), 142 - 30 * math.cos(math.pi * t)) for t in [i / 60 for i in range(61)]][1:],
                line((60, 172), (AW - 24, 172))[1:])
    out += pic("car", 20, 112, 32) + pic("house", AW - 20, 166, 38) + lane(trim(pts, (20, 112), 23, (AW - 20, 172), 30), 18, "own")
    return out + your_turn(4, 92)


def animals_home():
    out = ""
    specs = [("bird", "nest", WV(9, 1.5)), ("dog", "kennel", L), ("bee", "hive", ZZ(10, 2)), ("frog", "lilypad", HP(20, 2))]
    for i, (a, b, g) in enumerate(specs):
        y = 20 + i * 48 + (10 if i == 3 else 0)
        A, Bp = (20, y), (AW - 20, y)
        own = i == 3
        out += path_between(a, A, b, Bp, g(A, Bp), 32, 34, "own" if own else "guide", 14)
    return out + your_turn(4, 20 + 3 * 48 + 10 - 30)


def vehicles_home():
    out = ""
    specs = [("car", "garage", HP(22, 2)), ("bus", "school", ZZ(12, 2)), ("boat", "island", WV(12, 1.5))]
    for i, (a, b, g) in enumerate(specs):
        y = 32 + i * 64 + (8 if i else 0)
        A, Bp = (20, y), (AW - 20, y)
        out += path_between(a, A, b, Bp, g(A, Bp), 36, 38, "own" if i == 2 else "guide", 16)
    return out + your_turn(4, 32 + 2 * 64 + 8 - 28)


def simple_paths():
    pts = chain(line((32, 20), (AW - 34, 20)), line((AW - 34, 20), (AW - 34, 74)), line((AW - 34, 74), (34, 74)),
                line((34, 74), (34, 128)), line((34, 128), (AW - 34, 128)), line((AW - 34, 128), (AW - 34, AH - 30)))
    return (pic("ankur", 16, 20, 30) + lane(trim(pts, (16, 20), 21, (AW - 34, AH - 16), 26), 17)
            + pic("tree", AW - 34, AH - 16, 34))


def grid4(kinds, labels):
    out = ""
    W, H = (AW - 8) / 2, (AH - 8) / 2
    for k, (kind, lab) in enumerate(zip(kinds, labels)):
        x, y = (k % 2) * (W + 8), (k // 2) * (H + 8)
        out += panel(x, y, W, H, lab)
        bx, by, bw, bh = x + 16, y + 20, W - 32, H - 32
        if kind in ("standing",):
            pts = line((x + W / 2, by), (x + W / 2, by + bh))
        elif kind == "circle":
            pts = circle(x + W / 2, y + H / 2 + 6, 26)
        elif kind == "loop":
            pts = loops((bx - 4, by + bh - 2), (bx + bw + 4, by + bh - 2), 2, 2.6)
        else:
            pts = shape(kind, bx, by + 6, bw, bh - 12) if kind != "sleeping" else line((bx, y + H / 2 + 6), (bx + bw, y + H / 2 + 6))
        out += lane(pts, 14)
    return out


def long_trip():
    pts = chain(line((36, 26), (AW - 20, 26)), line((AW - 20, 26), (AW - 20, 90)), wave((AW - 20, 90), (24, 90), 10, 2),
                line((24, 90), (24, 146)), hops((24, 146), (AW - 46, 146), 20, 3))
    return pic("bee", 18, 26, 32) + lane(trim(pts, (18, 26), 22, (AW - 26, 146), 27), 15) + pic("flower", AW - 26, 146, 40)


def review():
    """2 columns x 4 rows of wide cards: each line big enough to read, with dashes to follow."""
    out = ""
    items = [("standing", "Standing"), ("sleeping", "Sleeping"), ("right", "Slanting"), ("zigzag", "Zigzag"),
             ("up", "Curved"), ("wavy", "Wavy"), ("circle", "Circle"), ("spiral", "Spiral")]
    W, H = (AW - 6) / 2, (AH - 12) / 4
    for k, (kind, lab) in enumerate(items):
        x, y = (k % 2) * (W + 6), (k // 2) * (H + 4)
        out += panel(x, y, W, H)
        out += txt(x + 5, y + 8.5, lab, 5.4)
        bx, bw = x + 12, W - 42          # drawing zone, star on the right
        cx, cy = bx + bw / 2, y + H / 2 + 3
        if kind == "standing":
            pts = line((cx, y + 12), (cx, y + H - 11))
        elif kind == "sleeping":
            pts = line((bx, cy), (bx + bw, cy))
        elif kind == "right":
            pts = line((bx + 20, y + 15), (bx + bw - 2, y + H - 7))
        elif kind == "zigzag":
            pts = zigzag((bx, cy), (bx + bw, cy), 8, 2)
        elif kind == "up":
            pts = hops((bx, y + H - 11), (bx + bw, y + H - 11), 20, 1)
        elif kind == "wavy":
            pts = wave((bx, cy), (bx + bw, cy), 8, 1.5)
        elif kind == "circle":
            pts = circle(cx, cy, 12)
        else:
            pts = spiral(cx, cy, 14, 3, 1.0)
        out += lane(pts, 9 if kind == "spiral" else 11, "guide")
        out += pic("star", x + W - 14, y + H / 2 + 2, 16, outline=True)
    return out


def certificate_svg():
    return ""


# ------------------------------------------------------------------ chapter -> page content
def ch(n):
    k = {6: "standing", 11: "sleeping", 16: "right", 21: "zigzag", 26: "up", 31: "wavy"}
    if n in k:
        return intro(k[n])
    return {
        1: welcome, 2: meet_pencil, 3: finger_paths, 4: warmup, 5: scribble,
        7: lambda: cols(5, None, None, L, mode="dots", cw=15, y0=16, y1=AH - 8),
        8: lambda: short_vertical(nc=3),
        9: lambda: cols(4, None, None, L, cw=16, y0=16, y1=AH - 8),
        10: lambda: cols(3, "cloud", "flower", L, 40),
        12: lambda: rows(5, None, None, L, mode="dots", cw=14, top=14, bottom=AH - 10, x0=14, x1=AW - 14),
        13: lambda: short_horizontal(nr=4, nc=2),
        14: lambda: rows(4, None, None, L, cw=16, top=16, bottom=AH - 10, x0=14, x1=AW - 14),
        15: lambda: rows(3, "bunny", "carrot", L, 38),
        17: lambda: slant_rows("right", nc=3),
        18: lambda: slant_rows("left", nc=3),
        19: lambda: slant_rows("mix", nc=3, mode="dots"),
        20: sun_rays,
        22: lambda: rows(4, None, None, ZZ(7, 5), cw=13, top=18, bottom=AH - 12, x0=14, x1=AW - 14),
        23: lambda: rows(3, None, None, ZZ(17, 2), cw=16, top=26, bottom=AH - 22, x0=16, x1=AW - 16),
        24: lambda: dotted_rows("zigzag"),
        25: lambda: rows(3, "bee", "flower", ZZ(14, 2), 36),
        27: lambda: curve_rows(True),
        28: lambda: curve_rows(False),
        29: curve_dots,
        30: lambda: rows(3, "frog", "lilypad", HP(26, 2), 36, top=60, bottom=AH - 18),
        32: lambda: rows(4, None, None, WV(6, 4), cw=13, top=16, bottom=AH - 12, x0=14, x1=AW - 14),
        33: lambda: rows(3, None, None, WV(18, 1.5), cw=16, top=28, bottom=AH - 24, x0=16, x1=AW - 16),
        34: lambda: dotted_rows("wavy"),
        35: lambda: rows(3, "boat", "island", WV(12, 2), 38),
        36: loops_intro,
        37: lambda: loop_rows("bee", "flower"),
        38: lambda: circles("ball"),
        39: snail_spiral,
        40: mixed_curves,
        41: straight_roads,
        42: curved_roads,
        43: animals_home,
        44: vehicles_home,
        45: simple_paths,
        46: lambda: grid4(["standing", "sleeping", "right", "zigzag"], ["Standing", "Sleeping", "Slanting", "Zigzag"]),
        47: lambda: grid4(["up", "wavy", "circle", "loop"], ["Curved", "Wavy", "Circle", "Loop"]),
        48: long_trip,
        49: review,
    }[n]()


INSTR = {
    1: "Say hello to Ankur!", 2: "Colour the pencil.", 3: "Walk your finger along the paths.",
    4: "Trace from the dot to the picture.", 5: "Scribble inside the balloons.",
    6: "Trace with your finger, then a crayon.", 7: "Trace the dots from top to bottom.",
    8: "Trace the short standing lines.", 9: "Trace the long standing lines.", 10: "Trace the rain to the flowers.",
    11: "Trace with your finger, then a crayon.", 12: "Trace the dots from left to right.",
    13: "Trace the short sleeping lines.", 14: "Trace the long sleeping lines.", 15: "Help the bunnies reach the carrots.",
    16: "Trace with your finger, then a crayon.", 17: "Trace the lines sliding right.",
    18: "Trace the lines sliding left.", 19: "Trace the dotted slanting lines.", 20: "Trace the sunshine to the flowers.",
    21: "Trace with your finger, then a crayon.", 22: "Trace the small zigzags.", 23: "Trace the big zigzags.",
    24: "Trace the dotted zigzags.", 25: "Help the bees reach the flowers.",
    26: "Trace with your finger, then a crayon.", 27: "Trace the curves going up.", 28: "Trace the curves going down.",
    29: "Trace the dotted curves.", 30: "Help the frogs hop to the lily pads.",
    31: "Trace with your finger, then a crayon.", 32: "Trace the small waves.", 33: "Trace the big waves.",
    34: "Trace the dotted waves.", 35: "Sail the boats to the islands.",
    36: "Trace with your finger, then a crayon.", 37: "Trace the loops.", 38: "Trace round the balls.",
    39: "Trace the snail shell.", 40: "Trace all the curvy lines.",
    41: "Drive along the straight roads.", 42: "Drive along the curved roads.", 43: "Help the animals go home.",
    44: "Help the vehicles reach the end.", 45: "Help Ankur reach the tree.",
    46: "Trace each line.", 47: "Trace each line.", 48: "Help the bee reach the flower.",
    49: "Trace each line, then colour a star.", 50: "",
}
TIPS = {
    1: "Read this page together before you start.", 2: "At age 2 a fist grip is normal. Show the pinch grip gently.",
    3: "Finger tracing builds the movement before the crayon.", 4: "Short lines are a great warm-up. Praise every try.",
    5: "Scribbling is real practice. Any marks are perfect.",
    6: "Say ‘top to bottom’ as you trace together.", 7: "Join the dots without lifting the crayon.",
    8: "Short lines first: start each one at the yellow dot.", 9: "Long lines need a steady hand. Go slowly.",
    10: "Talk about rain helping flowers grow.",
    11: "Say ‘left to right’, just like reading.", 12: "Join the dots in one smooth line.",
    13: "Short lines are easier. Praise each one.", 14: "Hold the paper still with the other hand.",
    15: "Ask: what does the bunny like to eat?",
    16: "Roll a finger down first, then the crayon.", 17: "These lines slide down to the right.",
    18: "These lines slide down to the left.", 19: "Point out right slants and left slants.",
    20: "Every line starts at the sun.",
    21: "Say ‘up, down, up, down’ as you trace.", 22: "Small zigzags need slow hands.",
    23: "Big zigzags: stop at each corner.", 24: "Pause at every corner.", 25: "Buzz like a bee as you trace!",
    26: "A curve has no corners. Go smooth.", 27: "Like a rainbow: up, over and down.",
    28: "Like a smile: down, round and up.", 29: "Swap between rainbows and smiles.", 30: "Say ‘hop’ at the top of each curve.",
    31: "Move like the sea: smooth and slow.", 32: "Small waves need small movements.",
    33: "Big waves: use the whole arm.", 34: "Join the dots in one smooth wave.", 35: "Talk about boats on the sea.",
    36: "Loops are hard at age 2. Finger tracing is enough.", 37: "Finger tracing is enough at this age. Go slowly round each loop.",
    38: "Start at the dot and go round. Finger tracing is enough at this age.", 39: "Go slowly into the middle. Finger tracing is enough at this age.",
    40: "Name each line. For the loop row, finger tracing is enough.",
    41: "Make ‘vroom’ sounds as you drive.", 42: "Slow down on the bends!", 43: "Ask: where does each animal live?",
    44: "Name each vehicle together.", 45: "Turn at each corner, then keep going.",
    46: "Name each line before tracing.", 47: "Curvy lines: smooth and slow.", 48: "A long trip! Take a rest if needed.",
    49: "Celebrate every star your child colours.", 50: "",
}


# ------------------------------------------------------------------ HTML pages
def head(n):
    title = CHAPTERS[n - 1]
    size = 32
    g, skill = group(n)
    return (f'<div class="hdr"><div class="eyebrow">Chapter {n}<i>•</i>{g}</div><div class="chip">{skill}</div></div>'
            f'<h1 style="font-size:{size}pt">{title}</h1><div class="rule"></div>')


def chapter_page(n, free=False):
    page_no = n + 2
    if n == 50:
        return certificate(page_no, free)
    svg = f'<svg viewBox="0 0 {AW} {AH}" xmlns="http://www.w3.org/2000/svg">{ch(n)}</svg>'
    instr = f'<div class="instr"><span class="ic">{B.PENCIL}</span>{INSTR[n]}</div>' if n != 1 else ""
    return (f'<div class="page">{head(n)}{instr}<div class="act">{svg}</div>'
            f'<div class="tip"><b>For grown-ups</b><span>{TIPS[n]}</span></div>{B.footer(page_no, free)}</div>')


def certificate(page_no, free=False):
    stars = "".join(GS.place("star", 18 + i * 36, 15, 24) for i in range(5))
    line_ = lambda w: f'<div style="width:{w}mm;border-bottom:0.4mm solid {BK};height:14mm"></div>'  # noqa: E731
    return f"""<div class="page">{head(50)}<div style="flex:1;border:0.8mm solid {DG};border-radius:5mm;padding:2.5mm;display:flex;margin-top:2mm">
<div style="flex:1;border:0.4mm solid {MU};border-radius:3.5mm;padding:8mm 10mm;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="file://{B.LOGO_COL}" style="width:44mm">
<div style="font-family:'Baloo 2';font-weight:800;font-size:44pt;color:{DG};line-height:1;margin-top:5mm">Well done!</div>
<svg viewBox="0 0 180 30" style="width:110mm;margin-top:4mm">{stars}</svg>
<div style="font-weight:600;font-size:14pt;margin-top:5mm">This certificate is proudly given to</div>
{line_(120)}
<div style="font-weight:600;font-size:14pt;margin-top:6mm">for finishing all 50 chapters of</div>
<div style="font-family:'Baloo 2';font-weight:800;font-size:26pt;color:{DG};line-height:1.1">{PRODUCT}</div>
<div style="flex:1;display:flex;align-items:center"><svg viewBox="0 0 150 56" style="width:96mm">{GS.place("ankur", 30, 30, 52)}{GS.place("pencil", 75, 30, 52)}{GS.place("flower", 120, 30, 52)}</svg></div>
<div style="display:flex;gap:22mm;font-size:10.5pt;color:{GREY}"><div>{line_(52)}Date</div><div>{line_(52)}Signed</div></div>
</div></div>{B.footer(page_no, free)}</div>"""


def cover(size, free=False):
    paper = "A4" if size == "a4" else "US Letter"

    def mini(n):
        return (f'<text x="5" y="10" font-family="Baloo 2" font-weight="800" font-size="4.6" fill="{DG}">{CHAPTERS[n - 1]}</text>'
                f'<rect x="5" y="13" width="56" height="0.5" fill="{MU}"/><g transform="translate(5 18) scale(0.355)">{ch(n)}</g>')
    w = 76
    sheets = (B.mini_sheet(52, 92, w, -9, mini(25)) + B.mini_sheet(148, 92, w, 9, mini(43)) + B.mini_sheet(100, 84, w, 0, mini(10)))
    badges = (["Free sample", f"{len(FREE) + 3} pages", "Age 2 years", paper] if free else ["53 pages", "50 chapters", "Age 2 years", paper])
    b = "".join(f'<span class="cb">{x}</span>' for x in badges)
    sub = "Free sample · 6 chapters from the full book" if free else SUBTITLE
    return f"""<div class="page" style="background:{CR};padding-top:14mm">
<div style="text-align:center"><img src="file://{B.LOGO_COL}" style="width:56mm"></div>
<div style="text-align:center;margin-top:8mm">
 <div class="eyebrow" style="font-size:10.5pt">Gyaan Garden<i>•</i>{AGE}</div>
 <div style="font-family:'Baloo 2';font-weight:800;font-size:54pt;line-height:1;color:{DG};margin-top:2mm">{PRODUCT}</div>
 <div style="font-weight:700;font-size:16pt;color:{BK};margin-top:2mm">{sub}</div>
 <div style="width:22mm;height:0.8mm;background:{MU};margin:5mm auto 0;border-radius:1mm"></div>
</div>
<div style="flex:1;display:flex;align-items:center;justify-content:center">
 <svg viewBox="0 0 200 170" style="width:186mm;height:158mm">{sheets}
 {GS.place("ankur", 24, 146, 36)}{GS.place("pencil", 182, 140, 40)}</svg></div>
<div style="text-align:center;margin-bottom:5mm">{b}</div>
<div style="text-align:center;font-weight:600;font-size:10.5pt;color:{DG}">
 Standing · Sleeping · Slanting · Zigzag · Curved · Wavy · Loops · Circles · Spirals · Roads</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:6mm;border-top:0.3mm solid #DCCFAF;padding-top:3mm;font-size:8pt;color:{GREY}">
 <span>© {YEAR} Gyaan Garden. All rights reserved. Not for resale or sharing.</span>
 <span style="font-weight:800;letter-spacing:0.14em;color:{DG}">WHERE KNOWLEDGE GROWS</span>
 <a href="https://www.gyaangarden.com" style="font-weight:700;color:{DG}">gyaangarden.com</a></div>
<style>.cb{{display:inline-block;font-weight:800;font-size:12pt;color:{BK};background:{MU};border-radius:20mm;padding:1.8mm 5.5mm;margin:0 1.3mm}}</style>
</div>"""


def contents(chapters=None, free=False):
    chapters = chapters or list(range(1, 51))
    pages = {n: (n + 2) for n in range(1, 51)}
    if free:
        pages = {n: 3 + i for i, n in enumerate(chapters)}

    def row(n):
        return (f'<div style="display:flex;align-items:baseline;padding:1.05mm 0;border-bottom:0.25mm solid {HAIR};font-size:9.4pt">'
                f'<span style="width:7mm;font-weight:800;color:{DG}">{n}</span><span style="font-weight:700;color:{BK}">{CHAPTERS[n - 1]}</span>'
                f'<span style="flex:1"></span><span style="font-weight:700;color:{DG}">{pages[n]}</span></div>')
    half = (len(chapters) + 1) // 2
    c1 = "".join(row(n) for n in chapters[:half])
    c2 = "".join(row(n) for n in chapters[half:])
    return (f'<div class="page"><div class="hdr"><div class="eyebrow">Gyaan Garden<i>•</i>{AGE}</div></div>'
            f'<h1>Contents</h1><div class="rule"></div>'
            f'<div style="font-size:11pt;color:{GREY};margin-bottom:2mm">{len(chapters)} chapters, one page each, from easiest to hardest.</div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 8mm">'
            f'<div>{c1}</div><div>{c2}</div></div><div style="flex:1"></div>{B.footer(2, free)}</div>')


FREE = [1, 6, 13, 23, 33, 43]


def build_html(size, chapters=None, free=False):
    parts = [cover(size, free)]
    if free:
        parts.append(contents(FREE, True))
        parts += [chapter_page(n, True).replace(f'<span>{n + 2}</span>', f'<span>{3 + i}</span>') for i, n in enumerate(FREE)]
        parts.append(B.terms_page(free=True))
    else:
        chs = chapters or list(range(1, 51))
        if not chapters:
            parts.append(contents())
        parts += [chapter_page(n) for n in chs]
        if not chapters:
            parts.append(B.terms_page())
    title = f"{PRODUCT} – {SUBTITLE}" + (" – Free Sample" if free else "")
    extra = ".act svg{overflow:visible}.tip{font-size:11pt}"
    if free:
        # "FREE SAMPLE" corner ribbon, top-right of every page (clear of the activity area)
        extra += (f".ribbon{{position:absolute;top:13mm;right:-17mm;width:70mm;transform:rotate(45deg);"
                  f"background:{MU};border-top:0.6mm solid {DG};border-bottom:0.6mm solid {DG};text-align:center;"
                  f"font-family:'Nunito';font-weight:800;font-size:9.5pt;letter-spacing:0.18em;color:{DG};"
                  f"padding:1.3mm 0;z-index:5}}.page .chip{{visibility:hidden}}")
        parts = [x.replace('<div class="page"', '<div class="page"', 1) for x in parts]
        html_body = "".join(parts).replace('<div class="page"', '<div class="page"')
        ribbon = '<div class="ribbon">FREE SAMPLE</div>'
        import re
        html_body = re.sub(r'(<div class="page"[^>]*>)', lambda m: m.group(1) + ribbon, html_body)
        # shorter free footer so it stays on one line next to the logo
        html_body = html_body.replace("Free for personal &amp; classroom use · Not for redistribution · More at ",
                                      "Free sample for personal &amp; classroom use · ")
        return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>'
                f'<style>{B.css(size)}{extra}</style></head><body>{html_body}</body></html>')
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{B.css(size)}{extra}</style></head><body>{"".join(parts)}</body></html>')


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--size", default="both")
    ap.add_argument("--free", action="store_true")
    ap.add_argument("--chapters")
    ap.add_argument("--name", default="book")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    chs = [int(x) for x in a.chapters.split(",")] if a.chapters else None
    for size in (["a4", "letter"] if a.size == "both" else [a.size]):
        hp = os.path.join(a.out, f"{a.name}-{size}.html")
        open(hp, "w").write(build_html(size, chs, a.free))
        title = f"{PRODUCT} – {SUBTITLE}" + (" (Free Sample)" if a.free else "")
        B.to_pdf(hp, os.path.join(a.out, f"{a.name}-{size}.pdf"), title, f"{AGE} · pre-writing line tracing")
        print("built", size)
