"""Gyaan Garden "Garden Friends" – Christmas set (Dec 2026).

Same rules as garden_friends.py: seed & leaf shapes, Deep Green line, offset colour layer,
master palette only (a green-and-gold Christmas, no red), gentle faces, sprout/leaf bows.
Importing this module registers the new friends in garden_friends.ALL, so
garden_friends.place("xmas_tree", ...) works everywhere.
"""
import math

import garden_friends as G
from garden_friends import P, E, C, R, leaf, sprout, face, line_, DG, MU

T = G.T


def _bow(x, y, s=1.0, fill="mustard"):
    """A Christmas bow made of two leaves (the sprout idea)."""
    return [leaf(x, y, 15 * s, -160, fill), leaf(x, y, 15 * s, -20, fill), (C(x, y, 3.2 * s), fill)]


def _tube(pts, w):
    """Closed outline of a thick round-ended line through pts (for candy canes)."""
    h = w / 2
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        left.append((x + nx * h, y + ny * h))
        right.append((x - nx * h, y - ny * h))
    d = "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in left)
    d += f" A{h} {h} 0 0 1 {right[-1][0]:.2f} {right[-1][1]:.2f}"
    d += " L" + " L".join(f"{x:.2f} {y:.2f}" for x, y in reversed(right))
    d += f" A{h} {h} 0 0 1 {left[0][0]:.2f} {left[0][1]:.2f} Z"
    return d, left, right


TREE_PTS = [(50, 12), (70, 38), (61, 38), (80, 60), (69, 60), (88, 82), (12, 82), (31, 60), (20, 60), (39, 38), (30, 38)]


def xmas_tree():
    parts = [(R(43, 80, 14, 13, 2), "mustard"),
             (P("M" + " L".join(f"{x} {y}" for x, y in TREE_PTS) + " Z"), "sage")]
    pts = []
    for i in range(10):
        a = math.radians(-90 + 36 * i)
        r = 10 if i % 2 == 0 else 4.6
        pts.append(f"{50 + r * math.cos(a):.1f} {12 + r * math.sin(a):.1f}")
    parts.append((P("M" + " L".join(pts) + " Z"), "mustard"))
    det = face(50, 56, 11, 0.95) + ''.join(
        f'<circle cx="{x}" cy="{y}" r="2.8" fill="{MU}" stroke="{DG}" stroke-width="1.1"/>'
        for x, y in ((44, 34), (60, 47), (30, 70), (72, 74), (40, 75)))
    return parts, det


def gift():
    parts = [(R(18, 46, 64, 44, 3), "sage_lt"), (R(14, 34, 72, 14, 3), "sage"),
             (R(45, 34, 10, 56), "mustard")]
    parts += _bow(50, 34)
    return parts, ""


def candy_cane():
    pts = [(62, 92)]
    pts += [(62, 92 - 50 * i / 20) for i in range(1, 21)]
    for i in range(1, 31):
        a = math.radians(180 * i / 30)
        pts.append((50 + 12 * math.cos(a), 42 - 12 * math.sin(a)))
    pts += [(38, 42 + 10 * i / 6) for i in range(1, 7)]
    d, left, right = _tube(pts, 12)
    parts = [(P(d), "cream")]
    # mustard stripes along the cane
    for k in range(4, len(pts) - 4, 9):
        q = [left[k], left[k + 3], right[k + 5], right[k + 2]]
        parts.append((P("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in q) + " Z"), "mustard"))
    return parts, ""


def bell():
    parts = [(C(50, 80, 7), "mustard"),
             (P("M50 22 C66 22 72 36 72 50 C72 62 76 70 84 76 L16 76 C24 70 28 62 28 50 C28 36 34 22 50 22 Z"), "mustard_lt"),
             (R(14, 74, 72, 7, 3.5), "mustard")]
    parts += [leaf(50, 22, 16, -150, "sage"), leaf(50, 22, 16, -30, "sage"), (C(50, 21, 3.2), "sage")]
    return parts, face(50, 50, 12, 1.0)


def snowman():
    parts = [(C(50, 70, 24), "white"), (C(50, 36, 16), "white"),
             (P("M34 46 Q50 54 66 46 L66 53 Q50 61 34 53 Z"), "mustard"), (R(56, 50, 8, 15, 2.5), "mustard"),
             (R(33, 20, 34, 6, 3), "green"), (R(39, 6, 22, 16, 2), "green")]
    parts += sprout(50, 6, 0.75)
    det = face(50, 34, 10, 0.9) + ''.join(f'<circle cx="50" cy="{y}" r="2.4" fill="{DG}"/>' for y in (66, 76, 86))
    return parts, det


def snowman_plain():
    """Snowman with no hat or scarf (for the cut & paste page)."""
    parts = [(C(50, 70, 24), "white"), (C(50, 36, 16), "white")]
    det = face(50, 36, 10, 0.9) + ''.join(f'<circle cx="50" cy="{y}" r="2.4" fill="{DG}"/>' for y in (64, 74, 84))
    return parts, det


def top_hat():
    parts = [(R(14, 62, 72, 14, 6), "green"), (R(26, 20, 48, 46, 4), "green"), (R(26, 50, 48, 9), "mustard")]
    parts += sprout(50, 20, 1.2)
    return parts, ""


def scarf():
    parts = [(R(58, 44, 16, 44, 5), "mustard"),
             (P("M10 38 Q50 56 90 38 L90 54 Q50 72 10 54 Z"), "mustard")]
    det = line_("M62 80 L62 88 M66 80 L66 88 M70 80 L70 88", 1.8)
    return parts, det


def stocking():
    parts = [(P("M32 22 L64 22 L64 52 C64 58 68 62 76 64 C90 68 90 92 72 92 L44 92 C30 92 28 80 32 70 Z"), "sage"),
             (P("M76 64 C90 68 90 92 72 92 L66 92 C76 86 78 72 76 64 Z"), "mustard_lt"),
             (R(26, 10, 44, 16, 5), "cream")]
    det = ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{MU}"/>' for x, y in ((42, 40), (54, 48), (44, 60), (56, 70)))
    det += line_("M36 10 C33 1 45 1 42 10", 1.8)
    return parts, det


def bauble():
    parts = [(C(50, 58, 30), "mustard_lt"), (R(42, 22, 16, 9, 2), "sage")]
    det = line_("M50 22 Q44 12 50 10 Q56 12 50 22", 1.8) + line_("M22 52 Q36 60 50 52 Q64 44 78 52", 2.0)
    det += '<path d="M34 46 Q36 38 42 34" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    return parts, det


def snowflake():
    s = ""
    for k in range(6):
        a = math.radians(60 * k - 90)
        x2, y2 = 50 + 38 * math.cos(a), 50 + 38 * math.sin(a)
        s += f"M50 50 L{x2:.1f} {y2:.1f} "
        mx, my = 50 + 24 * math.cos(a), 50 + 24 * math.sin(a)
        for side in (-1, 1):
            b = a + side * math.radians(40)
            s += f"M{mx:.1f} {my:.1f} L{mx + 11 * math.cos(b):.1f} {my + 11 * math.sin(b):.1f} "
    return [(C(50, 50, 9), "water")], line_(s, 3.2) + f'<circle cx="50" cy="50" r="7" fill="{T["water"]}" stroke="{DG}" stroke-width="2"/>'


XMAS = dict(xmas_tree=xmas_tree, gift=gift, candy_cane=candy_cane, bell=bell, snowman=snowman,
            snowman_plain=snowman_plain, top_hat=top_hat, scarf=scarf, stocking=stocking, bauble=bauble,
            snowflake=snowflake)
G.ALL.update(XMAS)
G.NAMES.update(xmas_tree="Christmas tree", gift="Gift box", candy_cane="Candy cane", bell="Jingle bell",
               snowman="Snowman", stocking="Christmas sock", bauble="Christmas ball", snowflake="Snowflake")
