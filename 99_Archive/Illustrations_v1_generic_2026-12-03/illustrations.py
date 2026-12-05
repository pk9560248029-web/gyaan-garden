"""Gyaan Garden illustration library — simple, flat, cute SVG art (made with Claude).

Every illustration is a function f(p) that returns SVG markup drawn inside a
100 x 100 box. `p` is a Pen: it supplies fills (colour, or white in outline mode)
and stroke attributes. Use place() to put one on a page at any size.

Run this file directly to export every illustration as standalone colour and
outline SVG files:   python illustrations.py <out_dir>
"""
import math
import os
import sys

INK = "#2B2B2B"
OUTLINE_MM = 1.06            # 3 pt outline at printed size

PAL = dict(
    red="#E94B3C", yellow="#FFC928", orange="#F28C18", green="#78B82A", leaf="#4D963C",
    brown="#9C6B3F", tan="#D9A066", darktan="#B97A45", darkbrown="#5A3A22",
    lightblue="#E3F1FB", drop="#9BD0F0", blue="#4FA3E0", pink="#F7A8B8", softpink="#F7C6D0",
    cream="#FFF4C2", housecream="#FFE9B0", grey="#BDBDBD", darkgrey="#555555", white="#FFFFFF",
    skin="#F5C9A0", purple="#6B5B8C", sand="#F6E7C1", lightgreen="#DDEFCB", rust="#C0603F",
    fur="#F2F2F2", sunny="#FFE08A", cloudgrey="#D5D8DC",
)


class Pen:
    def __init__(self, sw=OUTLINE_MM, outline=False):
        self.sw = sw
        self.outline = outline

    def c(self, name):
        """Fill colour (white in outline / colouring mode)."""
        return "#FFFFFF" if self.outline else PAL.get(name, name)

    def deco(self, name):
        """Decorative fill (highlights, cheeks) — hidden in outline mode."""
        return "none" if self.outline else PAL.get(name, name)

    def s(self, w=1.0):
        return (f'stroke="{INK}" stroke-width="{self.sw * w:.3f}" '
                f'stroke-linejoin="round" stroke-linecap="round"')

    def ink_on_dark(self):
        """Line colour for details drawn on a dark fill."""
        return INK if self.outline else "#FFFFFF"


def place(fn, cx, cy, size, outline=False, weight=OUTLINE_MM, flip=False, **kw):
    """Place illustration `fn` centred at (cx, cy), `size` mm wide/high."""
    k = size / 100.0
    p = Pen(weight / k, outline)
    if flip:
        tr = f"translate({cx + size / 2:.2f} {cy - size / 2:.2f}) scale({-k:.4f} {k:.4f})"
    else:
        tr = f"translate({cx - size / 2:.2f} {cy - size / 2:.2f}) scale({k:.4f})"
    return f'<g transform="{tr}">{fn(p, **kw)}</g>'


def union(p, shapes, fill):
    """Draw overlapping shapes as one outlined blob (outline only on the outside)."""
    outer = "".join(f'<{sh} fill="{INK}" stroke="{INK}" stroke-width="{p.sw * 2:.3f}" stroke-linejoin="round"/>'
                    for sh in shapes)
    inner = "".join(f'<{sh} fill="{fill}"/>' for sh in shapes)
    return outer + inner


# ----------------------------------------------------------------- vehicles & places
def car(p, body="red"):
    s = p.s()
    wheel = lambda x: (f'<circle cx="{x}" cy="68" r="10" fill="{p.c("darkgrey")}" {s}/>'
                       f'<circle cx="{x}" cy="68" r="4" fill="{p.c("grey")}" {s}/>')
    return (f'<path d="M8 64 L8 52 Q8 45 16 45 L28 45 L38 30 Q40 27 45 27 L66 27 Q70 27 72 30 L81 45 '
            f'L86 45 Q93 45 93 53 L93 64 Q93 68 89 68 L12 68 Q8 68 8 64 Z" fill="{p.c(body)}" {s}/>'
            f'<path d="M42 32 L52 32 L52 44 L33 44 Z" fill="{p.c("lightblue")}" {s}/>'
            f'<path d="M57 32 L66 32 L74 44 L57 44 Z" fill="{p.c("lightblue")}" {s}/>'
            f'{wheel(28)}{wheel(74)}'
            f'<circle cx="88" cy="53" r="2.6" fill="{p.c("yellow")}" {s}/>')


def house(p):
    s = p.s()
    return (f'<rect x="64" y="20" width="9" height="20" fill="{p.c("brown")}" {s}/>'
            f'<rect x="20" y="46" width="60" height="44" fill="{p.c("housecream")}" {s}/>'
            f'<path d="M12 50 L50 16 L88 50 Z" fill="{p.c("red")}" {s}/>'
            f'<rect x="42" y="64" width="16" height="26" rx="2" fill="{p.c("tan")}" {s}/>'
            f'<circle cx="54.5" cy="78" r="1.4" fill="{INK}"/>'
            f'<rect x="26" y="56" width="12" height="12" fill="{p.c("lightblue")}" {s}/>'
            f'<path d="M32 56 L32 68 M26 62 L38 62" fill="none" {p.s(0.7)}/>'
            f'<rect x="62" y="56" width="12" height="12" fill="{p.c("lightblue")}" {s}/>'
            f'<path d="M68 56 L68 68 M62 62 L74 62" fill="none" {p.s(0.7)}/>')


def garage(p):
    s = p.s()
    return (f'<rect x="14" y="44" width="72" height="46" fill="{p.c("housecream")}" {s}/>'
            f'<path d="M8 48 L50 18 L92 48 Z" fill="{p.c("blue")}" {s}/>'
            f'<rect x="26" y="56" width="48" height="34" fill="{p.c("grey")}" {s}/>'
            f'<path d="M26 64 L74 64 M26 72 L74 72 M26 80 L74 80" fill="none" {p.s(0.7)}/>')


def bus(p, door_bottom=66):
    """Bus body without wheels (wheels at local (26,74) and (72,74), r 10 — traced).
    door_bottom: lower it (e.g. 58) when big traced wheels would cover the door."""
    s = p.s()
    win = "".join(f'<rect x="{x}" y="30" width="13" height="15" rx="2" fill="{p.c("lightblue")}" {s}/>'
                  for x in (12, 29, 46))
    return (f'<rect x="6" y="22" width="88" height="52" rx="8" fill="{p.c("yellow")}" {s}/>'
            f'{win}<rect x="66" y="30" width="20" height="{door_bottom - 30}" rx="2" fill="{p.c("white")}" {s}/>'
            f'<path d="M76 30 L76 {door_bottom}" fill="none" {p.s(0.7)}/>'
            f'<path d="M6 54 L62 54" fill="none" {p.s(0.7)}/>'
            f'<circle cx="90" cy="62" r="2.6" fill="{p.c("orange")}" {s}/>')


def boat(p):
    s = p.s()
    return (f'<rect x="48" y="14" width="4" height="50" fill="{p.c("brown")}" {s}/>'
            f'<path d="M52 18 L84 58 L52 58 Z" fill="{p.c("white")}" {s}/>'
            f'<path d="M48 16 L34 21 L48 26 Z" fill="{p.c("red")}" {s}/>'
            f'<path d="M10 62 L90 62 L78 84 Q76 88 72 88 L28 88 Q24 88 22 84 Z" fill="{p.c("red")}" {s}/>'
            f'<circle cx="36" cy="73" r="4" fill="{p.c("lightblue")}" {s}/>'
            f'<circle cx="52" cy="73" r="4" fill="{p.c("lightblue")}" {s}/>'
            f'<circle cx="68" cy="73" r="4" fill="{p.c("lightblue")}" {s}/>')


def island(p):
    s = p.s()
    leaves = "".join(
        f'<path d="M56 30 Q{a} {b} {c} {d} Q{e} {f} 56 30 Z" fill="{p.c("green")}" {s}/>'
        for a, b, c, d, e, f in [(40, 16, 22, 28, 40, 24), (72, 16, 90, 28, 72, 24),
                                 (44, 30, 30, 48, 46, 36), (68, 30, 84, 48, 66, 36)])
    return (f'<path d="M4 90 Q50 58 96 90 Z" fill="{p.c("sand")}" {s}/>'
            f'<path d="M48 80 Q44 54 53 30 L59 32 Q52 54 56 80 Z" fill="{p.c("brown")}" {s}/>'
            f'{leaves}<circle cx="53" cy="34" r="4" fill="{p.c("darktan")}" {s}/>'
            f'<circle cx="60" cy="35" r="4" fill="{p.c("darktan")}" {s}/>')


# ----------------------------------------------------------------- weather & nature
def cloud(p, col="lightblue", face=True):
    k = 0.7
    sw = p.sw / k
    s = f'stroke="{INK}" stroke-width="{sw:.3f}" stroke-linejoin="round" stroke-linecap="round"'
    f = ""
    if face:
        f = (f'<circle cx="70" cy="44" r="3.2" fill="{p.deco("pink")}" opacity="0.6"/>'
             f'<circle cx="116" cy="44" r="3.2" fill="{p.deco("pink")}" opacity="0.6"/>'
             f'<circle cx="80" cy="37" r="2.3" fill="{INK}"/><circle cx="106" cy="37" r="2.3" fill="{INK}"/>'
             f'<circle cx="80.8" cy="36.2" r="0.7" fill="#fff"/><circle cx="106.8" cy="36.2" r="0.7" fill="#fff"/>'
             f'<path d="M86 42.5 Q93 48.5 100 42.5" fill="none" {s}/>')
    return (f'<g transform="translate(-15.1 31.1) scale({k})">'
            f'<path d="M40 52 C27 52 25 33 42 32 C41 16 61 9 72 18 C78 3 113 2 118 16 '
            f'C129 7 151 14 146 30 C161 32 161 52 146 52 Z" fill="{p.c(col)}" {s}/>{f}</g>')


def raindrop(p):
    return (f'<path d="M50 12 C50 12 76 48 76 64 A26 26 0 0 1 24 64 C24 48 50 12 50 12 Z" '
            f'fill="{p.c("drop")}" {p.s()}/>'
            f'<ellipse cx="40" cy="62" rx="4" ry="8" fill="{p.deco("white")}" opacity="0.6"/>')


def flower(p, petal="yellow"):
    s = p.s()
    petals = "".join(
        f'<circle cx="{50 + 16 * math.cos(math.radians(a)):.2f}" cy="{36 + 16 * math.sin(math.radians(a)):.2f}" '
        f'r="13" fill="{p.c(petal)}" {s}/>' for a in range(-90, 270, 72))
    return (f'<rect x="47.5" y="50" width="5" height="46" fill="{p.c("leaf")}" {s}/>'
            f'<path d="M50 84 C42 68 24 70 22 78 C26 88 42 90 50 84 Z" fill="{p.c("green")}" {s}/>'
            f'<path d="M50 76 C58 60 76 62 78 70 C74 80 58 82 50 76 Z" fill="{p.c("green")}" {s}/>'
            f'{petals}<circle cx="50" cy="36" r="9.5" fill="{p.c("cream")}" {s}/>')


def tree(p):
    s = p.s()
    return (f'<rect x="43" y="52" width="14" height="42" rx="2" fill="{p.c("brown")}" {s}/>'
            f'<path d="M18 56 C6 56 6 34 22 32 C20 16 38 8 50 15 C62 6 84 16 79 32 C94 34 94 56 82 56 Z" '
            f'fill="{p.c("green")}" {s}/>')


def treetop(p):
    return (f'<path d="M14 70 C0 70 0 42 18 40 C16 20 38 10 50 18 C62 8 88 20 82 40 C100 42 100 70 86 70 Z" '
            f'fill="{p.c("green")}" {p.s()}/>')


def sun_small(p):
    s = p.s()
    rays = "".join(
        f'<path d="M{50 + 30 * math.cos(math.radians(a)):.1f} {50 + 30 * math.sin(math.radians(a)):.1f} '
        f'L{50 + 44 * math.cos(math.radians(a)):.1f} {50 + 44 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{INK}" stroke-width="{p.sw * 1.0:.3f}" stroke-linecap="round"/>' for a in range(0, 360, 45))
    return (f'{rays}<circle cx="50" cy="50" r="24" fill="{p.c("yellow")}" {s}/>'
            f'<circle cx="42" cy="46" r="2.6" fill="{INK}"/><circle cx="58" cy="46" r="2.6" fill="{INK}"/>'
            f'<path d="M42 56 Q50 63 58 56" fill="none" {s}/>')


def hole(p):
    return (f'<ellipse cx="50" cy="62" rx="42" ry="18" fill="{p.c("tan")}" {p.s()}/>'
            f'<ellipse cx="50" cy="60" rx="28" ry="10" fill="{p.c("darkbrown")}" {p.s()}/>')


def anthill(p):
    return (f'<path d="M6 90 Q50 22 94 90 Z" fill="{p.c("tan")}" {p.s()}/>'
            f'<ellipse cx="50" cy="62" rx="8" ry="5.5" fill="{p.c("darkbrown")}" {p.s(0.8)}/>')


def lilypad(p):
    s = p.s()
    return (f'<path d="M50 62 L91 54 A42 24 0 1 0 91 70 Z" fill="{p.c("green")}" {s}/>'
            f'<path d="M50 62 L22 52 M50 62 L30 76 M50 62 L62 82" fill="none" {p.s(0.6)}/>'
            f'<ellipse cx="40" cy="44" rx="6" ry="10" fill="{p.c("pink")}" {s}/>'
            f'<ellipse cx="52" cy="44" rx="6" ry="10" fill="{p.c("pink")}" {s}/>'
            f'<ellipse cx="46" cy="40" rx="6" ry="11" fill="{p.c("softpink")}" {s}/>')


def bubble(p):
    return (f'<circle cx="50" cy="50" r="40" fill="{p.c("lightblue")}" {p.s()}/>'
            f'<path d="M30 36 Q36 26 48 24" fill="none" stroke="{p.deco("white")}" '
            f'stroke-width="{p.sw * 2:.2f}" stroke-linecap="round"/>')


def star(p, col="yellow"):
    pts = []
    for i in range(10):
        r = 44 if i % 2 == 0 else 19
        a = math.radians(-90 + i * 36)
        pts.append(f"{50 + r * math.cos(a):.2f},{53 + r * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{p.c(col)}" {p.s()}/>'


# ----------------------------------------------------------------- food & things
def apple(p):
    s = p.s()
    return (f'<path d="M50 30 C50 23 52 18 56 14" fill="none" {s}/>'
            f'<path d="M51 24 C58 13 74 12 77 17 C71 25 60 28 51 24 Z" fill="{p.c("green")}" {s}/>'  # leaf joins the stem
            f'<path d="M50 31 C40 23 18 25 18 50 C18 75 35 90 50 84 C65 90 82 75 82 50 C82 25 60 23 50 31 Z" '
            f'fill="{p.c("red")}" {s}/>'
            f'<ellipse cx="33" cy="48" rx="4" ry="8.5" transform="rotate(-20 33 48)" fill="{p.deco("white")}" opacity="0.55"/>')


def carrot(p):
    s = p.s()
    return (f'<path d="M50 30 C44 18 36 14 32 16 C34 24 42 30 50 30 Z" fill="{p.c("green")}" {s}/>'
            f'<path d="M50 30 C50 16 52 8 56 6 C60 14 56 26 50 30 Z" fill="{p.c("leaf")}" {s}/>'
            f'<path d="M50 30 C58 20 66 18 70 20 C66 28 58 32 50 30 Z" fill="{p.c("green")}" {s}/>'
            f'<path d="M37 33 Q50 26 63 33 L52 92 Q50 96 48 92 Z" fill="{p.c("orange")}" {s}/>'
            f'<path d="M43 46 L50 46 M51 58 L57 58 M45 70 L50 70" fill="none" {p.s(0.7)}/>')


def bone(p):
    shapes = ['circle cx="22" cy="38" r="12"', 'circle cx="22" cy="62" r="12"',
              'circle cx="78" cy="38" r="12"', 'circle cx="78" cy="62" r="12"',
              'rect x="22" y="40" width="56" height="20"']
    return union(p, shapes, p.c("white"))


def ball(p):
    s = p.s()
    return (f'<circle cx="50" cy="52" r="32" fill="{p.c("yellow")}"/>'
            f'<path d="M50 20 C31 34 31 70 50 84 A32 32 0 0 1 50 20 Z" fill="{p.c("red")}" {s}/>'
            f'<path d="M50 20 C69 34 69 70 50 84 A32 32 0 0 0 50 20 Z" fill="{p.c("blue")}" {s}/>'
            f'<circle cx="50" cy="52" r="32" fill="none" {s}/>'
            f'<ellipse cx="36" cy="36" rx="3.5" ry="6.5" transform="rotate(35 36 36)" fill="{p.deco("white")}" opacity="0.6"/>')


def basket(p):
    s = p.s()
    handle = (f'<path d="M24 46 C24 12 76 12 76 46" fill="none" stroke="{INK}" stroke-width="{p.sw * 3.2:.3f}" stroke-linecap="round"/>'
              f'<path d="M24 46 C24 12 76 12 76 46" fill="none" stroke="{p.c("darktan")}" stroke-width="{p.sw * 1.4:.3f}" stroke-linecap="round"/>')
    return (f'{handle}<path d="M18 50 L82 50 L74 88 Q73 92 69 92 L31 92 Q27 92 26 88 Z" fill="{p.c("tan")}" {s}/>'
            f'<path d="M23 64 L77 64 M26 78 L74 78 M38 52 L40 90 M50 52 L50 90 M62 52 L60 90" fill="none" {p.s(0.6)}/>'
            f'<rect x="14" y="44" width="72" height="9" rx="4" fill="{p.c("darktan")}" {s}/>')


def cake(p):
    s = p.s()
    # sprinkles in two neat, evenly spaced rows (5 in the top layer, 4 in the bottom layer)
    top = [(20 + i * 15, 67, c) for i, c in enumerate(["red", "blue", "green", "orange", "yellow"])]
    bottom = [(27.5 + i * 15, 80.5, c) for i, c in enumerate(["yellow", "green", "red", "blue"])]
    sprinkles = "".join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{p.deco(c)}"/>' for x, y, c in top + bottom)
    return (f'<ellipse cx="50" cy="89" rx="45" ry="6" fill="{p.c("white")}" {s}/>'
            f'<rect x="10" y="48" width="80" height="38" rx="6" fill="{p.c("softpink")}" {s}/>'
            f'<path d="M10 54 Q10 46 18 46 L82 46 Q90 46 90 54 L90 58 Q85 66 80 58 Q75 66 70 58 Q65 66 60 58 '
            f'Q55 66 50 58 Q45 66 40 58 Q35 66 30 58 Q25 66 20 58 Q15 66 10 58 Z" fill="{p.c("white")}" {s}/>'
            f'<path d="M10 74 L90 74" fill="none" {p.s(0.7)}/>{sprinkles}')


def flame(p):
    return (f'<path d="M50 14 C63 34 67 50 59 62 A12 12 0 0 1 41 62 C33 50 37 34 50 14 Z" fill="{p.c("orange")}" {p.s()}/>'
            f'<path d="M50 36 C56 46 57 54 53 59 A5 5 0 0 1 47 59 C43 54 44 46 50 36 Z" fill="{p.deco("yellow")}"/>')


def gift(p):
    """Gift box without ribbon (ribbon traced: vertical x=50 y32-94, horizontal y=66 x12-88)."""
    s = p.s()
    return (f'<rect x="12" y="44" width="76" height="50" fill="{p.c("red")}" {s}/>'
            f'<rect x="8" y="30" width="84" height="14" rx="3" fill="{p.c("red")}" {s}/>'
            f'<ellipse cx="39" cy="21" rx="11" ry="8" transform="rotate(-20 39 21)" fill="{p.c("yellow")}" {s}/>'
            f'<ellipse cx="61" cy="21" rx="11" ry="8" transform="rotate(20 61 21)" fill="{p.c("yellow")}" {s}/>'
            f'<circle cx="50" cy="25" r="5" fill="{p.c("yellow")}" {s}/>')


def wand(p):
    return (f'<rect x="47" y="52" width="6" height="44" rx="3" fill="{p.c("blue")}" {p.s()}/>'
            f'<circle cx="50" cy="32" r="20" fill="none" stroke="{INK}" stroke-width="{p.sw * 3:.3f}"/>'
            f'<circle cx="50" cy="32" r="20" fill="none" stroke="{p.c("pink")}" stroke-width="{p.sw * 1.4:.3f}"/>')


def balloon(p, col="red"):
    s = p.s()
    return (f'<path d="M50 80 Q44 88 50 94 Q56 99 52 100" fill="none" {p.s(0.8)}/>'
            f'<path d="M46 81 L54 81 L50 74 Z" fill="{p.c(col)}" {s}/>'
            f'<ellipse cx="50" cy="42" rx="27" ry="33" fill="{p.c(col)}" {s}/>'
            f'<ellipse cx="39" cy="30" rx="4" ry="8" transform="rotate(20 39 30)" fill="{p.deco("white")}" opacity="0.6"/>')


# ----------------------------------------------------------------- animals
def bee(p):
    s = p.s()
    return (f'<ellipse cx="43" cy="31" rx="11" ry="16" transform="rotate(-25 43 31)" fill="{p.c("lightblue")}" {s}/>'
            f'<ellipse cx="61" cy="31" rx="11" ry="16" transform="rotate(20 61 31)" fill="{p.c("lightblue")}" {s}/>'
            f'<path d="M79 54 L90 58 L79 62 Z" fill="{INK}"/>'
            f'<ellipse cx="54" cy="58" rx="26" ry="19" fill="{p.c("yellow")}" {s}/>'
            f'<path d="M50 40 L50 76 M62 41 L62 75" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="54" cy="58" rx="26" ry="19" fill="none" {s}/>'
            f'<path d="M24 45 Q20 35 14 33 M30 45 Q32 35 38 31" fill="none" {s}/>'
            f'<circle cx="14" cy="33" r="2.2" fill="{INK}"/><circle cx="38" cy="31" r="2.2" fill="{INK}"/>'
            f'<circle cx="28" cy="57" r="13" fill="{p.c("yellow")}" {s}/>'
            f'<circle cx="24" cy="54" r="2.4" fill="{INK}"/><circle cx="24.7" cy="53.3" r="0.7" fill="#fff"/>'
            f'<path d="M20 62 Q24 65 29 62" fill="none" {p.s(0.8)}/>'
            f'<circle cx="32" cy="61" r="2.6" fill="{p.deco("pink")}" opacity="0.7"/>')


def butterfly(p):
    s = p.s()
    return (f'<ellipse cx="37" cy="64" rx="13" ry="15" transform="rotate(25 37 64)" fill="{p.c("orange")}" {s}/>'
            f'<ellipse cx="63" cy="64" rx="13" ry="15" transform="rotate(-25 63 64)" fill="{p.c("orange")}" {s}/>'
            f'<ellipse cx="34" cy="38" rx="17" ry="19" transform="rotate(-20 34 38)" fill="{p.c("orange")}" {s}/>'
            f'<ellipse cx="66" cy="38" rx="17" ry="19" transform="rotate(20 66 38)" fill="{p.c("orange")}" {s}/>'
            f'<ellipse cx="35" cy="39" rx="9" ry="11" transform="rotate(-20 35 39)" fill="{p.c("yellow")}" {p.s(0.6)}/>'
            f'<ellipse cx="65" cy="39" rx="9" ry="11" transform="rotate(20 65 39)" fill="{p.c("yellow")}" {p.s(0.6)}/>'
            f'<ellipse cx="38" cy="64" rx="6" ry="7" fill="{p.c("yellow")}" {p.s(0.6)}/>'
            f'<ellipse cx="62" cy="64" rx="6" ry="7" fill="{p.c("yellow")}" {p.s(0.6)}/>'
            f'<ellipse cx="50" cy="54" rx="5" ry="22" fill="{p.c("brown")}" {s}/>'
            f'<circle cx="50" cy="30" r="6" fill="{p.c("brown")}" {s}/>'
            f'<path d="M48 25 Q44 13 38 11 M52 25 Q56 13 62 11" fill="none" {s}/>'
            f'<circle cx="38" cy="11" r="2" fill="{INK}"/><circle cx="62" cy="11" r="2" fill="{INK}"/>')


def fish(p, col="orange"):
    s = p.s()
    return (f'<path d="M68 50 L92 32 L88 50 L92 68 Z" fill="{p.c(col)}" {s}/>'
            f'<path d="M36 33 Q48 20 60 33 Z" fill="{p.c(col)}" {s}/>'
            f'<ellipse cx="44" cy="50" rx="30" ry="20" fill="{p.c(col)}" {s}/>'
            f'<path d="M50 42 Q54 50 50 58 M60 42 Q64 50 60 58" fill="none" {p.s(0.6)}/>'
            f'<circle cx="26" cy="45" r="5" fill="#FFFFFF" {p.s(0.7)}/><circle cx="25" cy="45" r="2.5" fill="{INK}"/>'
            f'<path d="M17 56 Q21 59 26 57" fill="none" {p.s(0.8)}/>')


def dog(p):
    s = p.s()
    return (f'<ellipse cx="24" cy="44" rx="10" ry="20" transform="rotate(20 24 44)" fill="{p.c("brown")}" {s}/>'
            f'<ellipse cx="76" cy="44" rx="10" ry="20" transform="rotate(-20 76 44)" fill="{p.c("brown")}" {s}/>'
            f'<circle cx="50" cy="52" r="28" fill="{p.c("tan")}" {s}/>'
            f'<ellipse cx="50" cy="66" rx="16" ry="12" fill="{p.c("cream")}" {s}/>'
            f'<path d="M47 70 Q50 81 53 70 Z" fill="{p.c("pink")}" {p.s(0.6)}/>'
            f'<ellipse cx="50" cy="59" rx="6" ry="4.5" fill="{INK}"/>'
            f'<path d="M50 63 L50 68 M43 68 Q50 74 57 68" fill="none" {p.s(0.8)}/>'
            f'<circle cx="39" cy="47" r="3.5" fill="{INK}"/><circle cx="61" cy="47" r="3.5" fill="{INK}"/>'
            f'<circle cx="40" cy="46" r="1" fill="#fff"/><circle cx="62" cy="46" r="1" fill="#fff"/>')


def bunny(p):
    s = p.s()
    ear = lambda x, r: (f'<ellipse cx="{x}" cy="26" rx="9" ry="22" transform="rotate({r} {x} 26)" fill="{p.c("fur")}" {s}/>'
                        f'<ellipse cx="{x}" cy="28" rx="4" ry="14" transform="rotate({r} {x} 28)" fill="{p.c("pink")}" {p.s(0.5)}/>')
    return (f'{ear(38, -8)}{ear(62, 8)}<circle cx="50" cy="62" r="26" fill="{p.c("fur")}" {s}/>'
            f'<circle cx="41" cy="58" r="3" fill="{INK}"/><circle cx="59" cy="58" r="3" fill="{INK}"/>'
            f'<path d="M47 65 L53 65 L50 69 Z" fill="{p.c("pink")}" {p.s(0.6)}/>'
            f'<path d="M50 69 L50 73 M44 74 Q50 78 56 74 M30 66 L40 67 M30 72 L40 70 M70 66 L60 67 M70 72 L60 70" '
            f'fill="none" {p.s(0.6)}/>'
            f'<circle cx="36" cy="68" r="3" fill="{p.deco("pink")}" opacity="0.6"/>'
            f'<circle cx="64" cy="68" r="3" fill="{p.deco("pink")}" opacity="0.6"/>')


def spider(p):
    s = p.s()
    legs = ""
    for d in ["M40 52 Q26 40 16 48", "M38 58 Q22 54 12 62", "M38 64 Q24 68 16 80", "M42 68 Q32 78 28 90"]:
        legs += f'<path d="{d}" fill="none" {p.s(1.1)}/>'
        legs += f'<path d="{d}" transform="translate(100 0) scale(-1 1)" fill="none" {p.s(1.1)}/>'
    eye = lambda x: (f'<circle cx="{x}" cy="54" r="4.5" fill="#FFFFFF" {p.s(0.6)}/>'
                     f'<circle cx="{x + 0.8}" cy="55" r="2" fill="{INK}"/>')
    return (f'{legs}<circle cx="50" cy="58" r="16" fill="{p.c("purple")}" {s}/>{eye(44)}{eye(56)}'
            f'<path d="M44 64 Q50 69 56 64" fill="none" stroke="{p.ink_on_dark()}" stroke-width="{p.sw * 0.8:.3f}" stroke-linecap="round"/>')


def ant(p):
    s = p.s()
    legs = "".join(f'<path d="M{x} 62 L{x + dx} 80" fill="none" {p.s(0.9)}/>'
                   for x, dx in [(30, -8), (34, 4), (50, -4), (54, 6), (72, 2), (76, 10)])
    return (f'{legs}<ellipse cx="28" cy="58" rx="14" ry="12" fill="{p.c("rust")}" {s}/>'
            f'<ellipse cx="52" cy="57" rx="11" ry="10" fill="{p.c("rust")}" {s}/>'
            f'<circle cx="76" cy="50" r="14" fill="{p.c("rust")}" {s}/>'
            f'<path d="M80 38 Q84 24 92 22 M72 38 Q70 24 62 20" fill="none" {s}/>'
            f'<circle cx="92" cy="22" r="2" fill="{INK}"/><circle cx="62" cy="20" r="2" fill="{INK}"/>'
            f'<circle cx="81" cy="47" r="3" fill="#FFFFFF" {p.s(0.5)}/><circle cx="81.6" cy="47.4" r="1.5" fill="{INK}"/>'
            f'<path d="M76 56 Q80 59 84 56" fill="none" stroke="{p.ink_on_dark()}" stroke-width="{p.sw * 0.8:.3f}" stroke-linecap="round"/>')


def frog(p):
    s = p.s()
    eye = lambda x: (f'<circle cx="{x}" cy="36" r="13" fill="{p.c("green")}" {s}/>'
                     f'<circle cx="{x}" cy="36" r="8" fill="#FFFFFF" {p.s(0.6)}/>'
                     f'<circle cx="{x + 1}" cy="37" r="4" fill="{INK}"/>')
    return (f'<ellipse cx="50" cy="62" rx="34" ry="26" fill="{p.c("green")}" {s}/>'
            f'<ellipse cx="50" cy="70" rx="20" ry="13" fill="{p.deco("lightgreen")}"/>'
            f'{eye(32)}{eye(68)}<path d="M34 64 Q50 78 66 64" fill="none" {s}/>'
            f'<circle cx="26" cy="62" r="3.5" fill="{p.deco("pink")}" opacity="0.7"/>'
            f'<circle cx="74" cy="62" r="3.5" fill="{p.deco("pink")}" opacity="0.7"/>')


def snake_head(p):
    s = p.s()
    return (f'<path d="M86 56 L96 52 M86 56 L96 60" fill="none" stroke="{p.c("red") if not p.outline else INK}" '
            f'stroke-width="{p.sw * 1.2:.3f}" stroke-linecap="round"/>'
            f'<ellipse cx="56" cy="54" rx="30" ry="22" fill="{p.c("green")}" {s}/>'
            f'<circle cx="62" cy="44" r="5" fill="#FFFFFF" {p.s(0.6)}/><circle cx="63" cy="44" r="2.5" fill="{INK}"/>'
            f'<path d="M70 62 Q78 66 84 60" fill="none" {p.s(0.8)}/>'
            f'<circle cx="40" cy="50" r="3" fill="{p.deco("leaf")}"/><circle cx="48" cy="64" r="3" fill="{p.deco("leaf")}"/>')


def caterpillar_head(p):
    s = p.s()
    return (f'<path d="M42 30 Q36 14 28 12 M58 30 Q64 14 72 12" fill="none" {s}/>'
            f'<circle cx="28" cy="12" r="3" fill="{INK}"/><circle cx="72" cy="12" r="3" fill="{INK}"/>'
            f'<circle cx="50" cy="54" r="28" fill="{p.c("green")}" {s}/>'
            f'<circle cx="40" cy="48" r="3.5" fill="{INK}"/><circle cx="60" cy="48" r="3.5" fill="{INK}"/>'
            f'<path d="M40 62 Q50 70 60 62" fill="none" {s}/>'
            f'<circle cx="32" cy="60" r="3.5" fill="{p.deco("pink")}" opacity="0.7"/>'
            f'<circle cx="68" cy="60" r="3.5" fill="{p.deco("pink")}" opacity="0.7"/>')


def face(p):
    """Round face without a mouth (mouth is traced): wide smile from local x 30–70 at y 57.
    Cheeks sit out and up (x 17/83, y 45) so a traced smile band never covers them."""
    return (f'<circle cx="50" cy="50" r="42" fill="{p.c("sunny")}" {p.s()}/>'
            f'<circle cx="36" cy="38" r="5" fill="{INK}"/><circle cx="64" cy="38" r="5" fill="{INK}"/>'
            f'<circle cx="37.5" cy="36.5" r="1.5" fill="#fff"/><circle cx="65.5" cy="36.5" r="1.5" fill="#fff"/>'
            f'<circle cx="17" cy="45" r="6" fill="{p.deco("pink")}" opacity="0.6"/>'
            f'<circle cx="83" cy="45" r="6" fill="{p.deco("pink")}" opacity="0.6"/>')


def child(p):
    s = p.s()
    return (f'<path d="M32 64 Q50 56 68 64 L72 96 L28 96 Z" fill="{p.c("red")}" {s}/>'
            f'<circle cx="50" cy="40" r="22" fill="{p.c("skin")}" {s}/>'
            f'<path d="M28 38 Q30 14 50 16 Q72 14 72 38 Q62 26 50 30 Q38 24 28 38 Z" fill="{p.c("darkbrown")}" {s}/>'
            f'<circle cx="42" cy="42" r="2.6" fill="{INK}"/><circle cx="58" cy="42" r="2.6" fill="{INK}"/>'
            f'<path d="M43 50 Q50 56 57 50" fill="none" {s}/>'
            f'<circle cx="36" cy="49" r="3" fill="{p.deco("pink")}" opacity="0.7"/>'
            f'<circle cx="64" cy="49" r="3" fill="{p.deco("pink")}" opacity="0.7"/>')


def snail_body(p):
    """Snail body only; the shell spiral is traced around local (40, 50)."""
    s = p.s()
    return (f'<path d="M6 92 L84 92 Q96 92 96 80 L96 56 Q96 44 86 44 Q76 44 76 56 L76 76 L16 76 Q6 76 6 84 Z" '
            f'fill="{p.c("lightgreen")}" {s}/>'
            f'<path d="M82 46 L76 26 M90 46 L94 26" fill="none" {s}/>'
            f'<circle cx="76" cy="26" r="3.5" fill="{INK}"/><circle cx="94" cy="26" r="3.5" fill="{INK}"/>'
            f'<path d="M80 60 Q86 65 92 60" fill="none" {p.s(0.8)}/>')


ALL = dict(car=car, house=house, garage=garage, bus=bus, boat=boat, island=island, cloud=cloud,
           raindrop=raindrop, flower=flower, tree=tree, treetop=treetop, sun=sun_small, hole=hole,
           anthill=anthill, lilypad=lilypad, bubble=bubble, star=star, apple=apple, carrot=carrot,
           bone=bone, ball=ball, basket=basket, cake=cake, flame=flame, gift=gift, wand=wand,
           balloon=balloon, bee=bee, butterfly=butterfly, fish=fish, dog=dog, bunny=bunny,
           spider=spider, ant=ant, frog=frog, snake_head=snake_head, caterpillar_head=caterpillar_head,
           face=face, child=child, snail_body=snail_body)


if __name__ == "__main__":
    out = sys.argv[1]
    for mode in ("colour", "outline"):
        os.makedirs(os.path.join(out, mode), exist_ok=True)
    for name, fn in ALL.items():
        for mode in ("colour", "outline"):
            body = fn(Pen(OUTLINE_MM * (1.5 if mode == "outline" else 1.0), mode == "outline"))
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100mm" height="100mm">'
                   + body + "</svg>\n")
            with open(os.path.join(out, mode, f"gg-{name.replace('_', '-')}.svg"), "w", encoding="utf-8") as f:
                f.write(svg)
    print(f"exported {len(ALL)} illustrations x 2 to {out}")
