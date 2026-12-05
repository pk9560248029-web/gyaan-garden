"""Gyaan Garden "Garden Friends" illustration style (draft v0.1, Dec 2026).

Original house style, drawn from scratch for Gyaan Garden:
  1. Seed & leaf shape language: bodies are seed/egg shapes, wings, petals, fins and
     rays are leaf shapes.
  2. Every character carries a tiny two-leaf sprout (the brand's "knowledge grows" mark).
  3. Offset print look: the colour layer sits slightly down-right of the deep-green line,
     like a hand-pulled screen print.
  4. Deep Green line (never black), one weight, round ends.
  5. Master palette only: Deep Green, Mustard, Cream + soft tints of them.
  6. Faces: small upright oval eyes with a white shine, mustard cheeks, tiny smile.

Each illustration is a function returning a list of parts in a 100 x 100 box.
A part is (svg_element_without_paint, fill). Fill None = line only.
`details` (eyes, smiles, stripes) are drawn on top with no colour offset.
"""
import itertools

DG = "#2F5D3A"
MU = "#D9A441"
CR = "#F5EFE0"
T = dict(
    mustard=MU, mustard_lt="#EFD49A", mustard_pale="#F7E7C2",
    sage="#9DB89E", sage_lt="#CFDDCC", sage_pale="#E4ECE1",
    cream=CR, white="#FFFFFF", green=DG, cheek="#E2B66A", water="#C7D9D0",
)
OFFSET = 2.4          # colour-layer shift (box units)
_ids = itertools.count()


def P(d):
    return f'<path d="{d}"/>'


def E(cx, cy, rx, ry, rot=0):
    tr = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"{tr}/>'


def C(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'


def _paint(el, attrs):
    return el.replace("/>", f" {attrs}/>", 1) if el.endswith("/>") else el


# ---------------------------------------------------------------- shared bits
def leaf(x, y, length, angle, fill="sage"):
    """A leaf shape whose stalk end is at (x, y), pointing at `angle` degrees."""
    L = length
    d = f"M0 0 C{L * .25} {-L * .32} {L * .75} {-L * .32} {L} 0 C{L * .75} {L * .32} {L * .25} {L * .32} 0 0 Z"
    return (f'<path d="{d}" transform="translate({x} {y}) rotate({angle})"/>', fill)


def sprout(x, y, s=1.0):
    """The Gyaan Garden sprout: short stem + two leaves. Returns parts."""
    return [(P(f"M{x} {y} L{x} {y - 7 * s}"), None),
            leaf(x, y - 6 * s, 11 * s, -150), leaf(x, y - 6 * s, 11 * s, -30)]


def face(cx, cy, gap=10, s=1.0, smile=True, cheeks=True):
    out = ""
    for dx in (-gap / 2, gap / 2):
        out += (f'<ellipse cx="{cx + dx}" cy="{cy}" rx="{2.2 * s}" ry="{3.1 * s}" fill="{DG}"/>'
                f'<circle cx="{cx + dx + 0.7 * s}" cy="{cy - 1.2 * s}" r="{0.8 * s}" fill="#fff"/>')
    if cheeks:
        for dx in (-gap / 2 - 4 * s, gap / 2 + 4 * s):
            out += f'<ellipse cx="{cx + dx}" cy="{cy + 4.5 * s}" rx="{3 * s}" ry="{1.8 * s}" fill="{T["cheek"]}"/>'
    if smile:
        out += (f'<path d="M{cx - 3 * s} {cy + 5 * s} Q{cx} {cy + 8.5 * s} {cx + 3 * s} {cy + 5 * s}" fill="none" '
                f'stroke="{DG}" stroke-width="1.6" stroke-linecap="round"/>')
    return out


# ---------------------------------------------------------------- the characters
def ankur():
    """Ankur the seedling: Gyaan Garden's mascot."""
    parts = [(E(40, 92, 7, 3.6), "mustard"), (E(60, 92, 7, 3.6), "mustard"),
             (P("M50 34 C71 34 82 52 82 66 C82 83 68 92 50 92 C32 92 18 83 18 66 C18 52 29 34 50 34 Z"), "mustard_lt")]
    parts += [(P("M50 34 L50 22"), None), leaf(50, 24, 22, -155), leaf(50, 22, 26, -28)]
    det = face(50, 62, 15, 1.25) + ''.join(
        f'<circle cx="{x}" cy="{y}" r="1.3" fill="{MU}"/>' for x, y in ((64, 46), (69, 51), (61, 52)))
    return parts, det


def bee():
    parts = [leaf(46, 40, 26, -105, "white"), leaf(52, 40, 24, -60, "white"),
             (P("M20 60 L13 58 L14 63 Z"), "green"),
             (E(48, 60, 30, 22), "mustard")]
    det = (f'<path d="M38 40 Q34 60 38 80 M54 38.5 Q50 60 54 81.5" fill="none" stroke="{DG}" stroke-width="5.5"/>'
           + face(68, 58, 9, 1.05))
    parts += [(P("M70 41 Q74 30 80 26"), None), leaf(80, 26, 10, -60)]
    return parts, det


def flower():
    parts = [(P("M50 52 L50 95"), None), leaf(50, 80, 24, -25), leaf(50, 86, 22, -155)]
    for a in range(0, 360, 72):
        parts.append(leaf(50, 38, 30, a - 90, "mustard_lt"))
    parts.append((C(50, 38, 12), "mustard"))
    return parts, face(50, 37, 8, 0.8, cheeks=False)


def cloud():
    d = ("M22 70 C10 70 8 54 20 52 C18 40 32 34 40 42 C44 28 64 28 66 42 C74 36 88 42 84 54 "
         "C94 56 92 70 80 70 Z")
    return [(P(d), "cream")], face(52, 55, 12, 1.0)


def raindrop():
    d = "M50 8 C50 8 76 42 76 62 C76 78 64 90 50 90 C36 90 24 78 24 62 C24 42 50 8 50 8 Z"
    return [(P(d), "water")], face(50, 64, 11, 1.0) + f'<path d="M34 62 Q34 50 40 42" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'


def snail():
    parts = [(P("M8 88 L78 88 Q92 88 92 76 L92 60 Q92 48 82 48 Q72 48 72 60 L72 72 L16 72 Q8 72 8 80 Z"), "sage_lt"),
             (P("M80 50 L76 32"), None), (P("M88 50 L92 32"), None),
             leaf(76, 32, 9, -120), leaf(92, 32, 9, -60)]
    return parts, face(82, 62, 7, 0.75)


def snail_with_shell():
    parts, det = snail()
    parts.insert(0, (C(40, 50, 26), "mustard_lt"))
    import math
    pts = []
    for i in range(181):
        a = math.radians(-90 + 2.3 * 360 * i / 180)
        r = 3 + 19 * i / 180
        pts.append(f"{40 + r * math.cos(a):.2f} {50 + r * math.sin(a):.2f}")
    det += f'<path d="M{" L".join(pts)}" fill="none" stroke="{DG}" stroke-width="2.4" stroke-linecap="round"/>'
    return parts, det


def fish():
    parts = [(P("M74 50 L92 34 Q86 50 92 66 Z"), "mustard"),
             leaf(46, 34, 16, -60, "mustard"),
             (P("M14 50 C24 28 62 26 76 50 C62 74 24 72 14 50 Z"), "mustard_lt")]
    det = (f'<ellipse cx="30" cy="46" rx="2.4" ry="3.3" fill="{DG}"/><circle cx="30.8" cy="44.7" r="0.85" fill="#fff"/>'
           f'<path d="M22 54 Q25 57 28 55" fill="none" stroke="{DG}" stroke-width="1.6" stroke-linecap="round"/>')
    det += (f'<path d="M50 42 q4 8 0 16 M58 42 q4 8 0 16" fill="none" stroke="{DG}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<ellipse cx="34" cy="53" rx="2.6" ry="1.6" fill="{T["cheek"]}"/>')
    return parts, det


def car():
    parts = [(P("M8 68 L8 56 Q8 48 16 48 L26 48 L36 34 Q38 31 43 31 L64 31 Q68 31 70 34 L80 48 L86 48 "
                "Q93 48 93 56 L93 68 Z"), "sage"),
             (P("M40 36 L52 36 L52 47 L32 47 Z"), "cream"), (P("M57 36 L66 36 L74 47 L57 47 Z"), "cream"),
             (C(28, 70, 10), "green"), (C(74, 70, 10), "green"),
             (P("M54 31 L54 24"), None), leaf(54, 25, 9, -150), leaf(54, 25, 9, -30)]
    det = (f'<circle cx="28" cy="70" r="4" fill="{MU}"/><circle cx="74" cy="70" r="4" fill="{MU}"/>'
           f'<circle cx="88" cy="56" r="2.6" fill="{MU}" stroke="{DG}" stroke-width="1.4"/>')
    return parts, det


def sun():
    parts = [leaf(50 + 30 * __import__("math").cos(a * 3.14159 / 180), 50 + 30 * __import__("math").sin(a * 3.14159 / 180),
                  16, a, "mustard_lt") for a in range(0, 360, 45)]
    parts.append((C(50, 50, 24), "mustard"))
    return parts, face(50, 49, 13, 1.15)


# ---------------------------------------------------------------- more friends (v0.2)
def R(x, y, w, h, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'


def line_(d, w=1.8):
    return f'<path d="{d}" fill="none" stroke="{DG}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def pencil():
    parts = [(R(38, 12, 24, 10, 4), "sage_lt"), (R(37, 20, 26, 6, 1), "cream"),
             (P("M38 26 L62 26 L62 72 L38 72 Z"), "mustard"),
             (P("M38 72 L62 72 L50 94 Z"), "cream"), (P("M45.5 85.5 L54.5 85.5 L50 94 Z"), "green")]
    parts += sprout(50, 12, 0.9)
    det = line_("M46 30 L46 70 M54 30 L54 70", 1.2) + face(50, 46, 9, 0.85)
    return parts, det


def balloon():
    parts = [(P("M46 77 L54 77 L50 71 Z"), "mustard"), (E(50, 40, 27, 32), "mustard_lt")]
    det = (line_("M50 77 Q44 85 50 92 Q55 97 51 100", 1.6) + face(50, 42, 12, 1.0)
           + '<path d="M34 26 Q38 18 46 16" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
    return parts, det


def house():
    parts = [(R(22, 46, 56, 44, 3), "cream"), (P("M12 50 L50 16 L88 50 Z"), "sage"),
             (P("M44 90 L44 72 Q50 64 56 72 L56 90 Z"), "mustard"), (R(28, 56, 11, 11, 2), "white"), (R(62, 56, 11, 11, 2), "white")]
    parts += sprout(50, 18, 0.9)
    det = line_("M33.5 56 L33.5 67 M28 61.5 L39 61.5 M67.5 56 L67.5 67 M62 61.5 L73 61.5", 1.2) + '<circle cx="53" cy="80" r="1.4" fill="#2F5D3A"/>'
    return parts, det


def garage():
    parts = [(R(16, 44, 68, 46, 3), "cream"), (P("M10 48 L50 22 L90 48 Z"), "sage"), (R(28, 56, 44, 34, 2), "sage_lt")]
    parts += sprout(50, 24, 0.9)
    det = line_("M28 64 L72 64 M28 72 L72 72 M28 80 L72 80", 1.2)
    return parts, det


def tree():
    parts = [(P("M44 92 L46 60 L54 60 L56 92 Z"), "mustard"),
             (P("M50 10 C66 10 74 22 72 32 C84 36 86 54 74 60 C70 70 30 70 26 60 C14 54 16 36 28 32 C26 22 34 10 50 10 Z"), "sage")]
    det = face(50, 40, 12, 1.0) + ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{MU}"/>' for x, y in ((32, 46), (68, 30), (66, 54)))
    return parts, det


def apple():
    parts = [(P("M50 30 C62 22 84 26 84 50 C84 74 66 90 50 84 C34 90 16 74 16 50 C16 26 38 22 50 30 Z"), "mustard"),
             (P("M50 30 L52 16"), None), leaf(52, 20, 18, -30)]
    return parts, face(50, 56, 14, 1.15)


def ball():
    parts = [(C(50, 52, 32), "mustard_lt")]
    det = (line_("M20 44 Q50 60 80 44", 2.0) + line_("M24 70 Q50 80 76 70", 2.0) + line_("M50 20 Q40 52 50 84", 2.0))
    return parts, det


def star():
    import math
    pts = []
    for i in range(10):
        a = math.radians(-90 + 36 * i)
        r = 40 if i % 2 == 0 else 19
        pts.append(f"{50 + r * math.cos(a):.1f} {54 + r * math.sin(a):.1f}")
    return [(P("M" + " L".join(pts) + " Z"), "mustard")], face(50, 56, 10, 0.9)


def butterfly():
    parts = [leaf(50, 50, 40, -150, "mustard_lt"), leaf(50, 50, 40, -30, "mustard_lt"),
             leaf(50, 54, 30, 140, "sage_lt"), leaf(50, 54, 30, 40, "sage_lt"),
             (E(50, 58, 6, 22), "green"), (C(50, 32, 9), "mustard"),
             (P("M46 25 Q40 14 34 12"), None), (P("M54 25 Q60 14 66 12"), None),
             leaf(34, 12, 8, -150), leaf(66, 12, 8, -30)]
    return parts, face(50, 32, 6, 0.6, cheeks=False)


def frog():
    parts = [(C(33, 40, 11), "sage"), (C(67, 40, 11), "sage"), (E(50, 64, 34, 24), "sage")]
    parts += sprout(50, 42, 0.9)
    det = ''.join(f'<circle cx="{x}" cy="40" r="4.6" fill="#fff" stroke="{DG}" stroke-width="1.5"/><circle cx="{x + 0.8}" cy="40.6" r="2.6" fill="{DG}"/>' for x in (33, 67))
    det += line_("M36 66 Q50 76 64 66", 1.8) + ''.join(f'<ellipse cx="{x}" cy="64" rx="3.5" ry="2" fill="{T["cheek"]}"/>' for x in (28, 72))
    return parts, det


def lilypad():
    parts = [(P("M50 62 L86 54 C92 70 72 82 50 82 C26 82 8 74 10 62 C12 48 34 42 50 44 Z"), "sage"),
             leaf(50, 52, 14, -120, "mustard_lt"), leaf(50, 52, 14, -60, "mustard_lt"), leaf(50, 52, 14, -90, "mustard")]
    det = line_("M50 62 L30 70 M50 62 L56 76 M50 62 L26 56", 1.2)
    return parts, det


def bunny():
    parts = [leaf(40, 46, 40, -100, "cream"), leaf(60, 46, 40, -80, "cream"),
             leaf(41, 40, 26, -100, "mustard_pale"), leaf(59, 40, 26, -80, "mustard_pale"),
             (E(50, 62, 28, 25), "cream")]
    det = face(50, 60, 14, 1.1) + '<ellipse cx="50" cy="66" rx="2.4" ry="1.7" fill="#2F5D3A"/>'
    return parts, det


def carrot():
    parts = [leaf(50, 30, 22, -120), leaf(50, 30, 24, -90), leaf(50, 30, 22, -60),
             (P("M36 30 Q50 26 64 30 Q64 50 52 92 Q50 96 48 92 Q36 50 36 30 Z"), "mustard")]
    det = line_("M42 44 L48 44 M54 56 L60 56 M45 68 L50 68", 1.6)
    return parts, det


def dog():
    parts = [leaf(30, 34, 34, 110, "mustard"), leaf(70, 34, 34, 70, "mustard"),
             (E(50, 54, 27, 26), "mustard_lt"), (E(50, 68, 13, 10), "cream")]
    parts += sprout(50, 28, 0.9)
    det = face(50, 52, 16, 1.1, smile=False) + '<ellipse cx="50" cy="63.5" rx="4.6" ry="3.4" fill="#2F5D3A"/>' + line_("M45 71 Q50 75 55 71", 1.6)
    return parts, det


def kennel():
    parts = [(R(20, 44, 60, 46, 3), "mustard_lt"), (P("M12 48 L50 18 L88 48 Z"), "green"),
             (P("M38 90 L38 66 Q50 52 62 66 L62 90 Z"), "green")]
    det = line_("M20 60 L38 60 M62 60 L80 60 M20 75 L38 75 M62 75 L80 75", 1.2)
    return parts, det


def bird():
    parts = [leaf(24, 60, 18, 160, "sage"), leaf(24, 62, 16, 200, "sage"),
             (P("M80 46 L94 50 L80 55 Z"), "mustard"),
             (E(54, 56, 28, 24), "sage_lt"), leaf(42, 58, 26, 15, "mustard_lt")]
    parts += sprout(56, 32, 0.9)
    det = (f'<ellipse cx="68" cy="48" rx="2.2" ry="3.1" fill="{DG}"/><circle cx="68.7" cy="46.8" r="0.8" fill="#fff"/>'
           f'<ellipse cx="72" cy="57" rx="3" ry="1.8" fill="{T["cheek"]}"/>')
    return parts, det


def nest():
    parts = [(E(40, 50, 10, 13), "cream"), (E(58, 48, 10, 13), "cream"),
             (P("M12 56 Q50 64 88 56 Q84 86 50 88 Q16 86 12 56 Z"), "mustard")]
    det = line_("M20 66 Q50 74 80 66 M26 76 Q50 82 74 76", 1.4)
    return parts, det


def hive():
    parts = [(P("M50 10 L50 20"), None),
             (P("M50 20 C70 20 80 34 80 50 C80 70 70 86 50 86 C30 86 20 70 20 50 C20 34 30 20 50 20 Z"), "mustard_lt")]
    det = line_("M24 36 L76 36 M20 52 L80 52 M24 68 L76 68", 1.6) + f'<ellipse cx="50" cy="76" rx="7" ry="5" fill="{DG}"/>'
    return parts, det


def bus():
    parts = [(P("M8 72 L8 32 Q8 24 16 24 L84 24 Q92 24 92 32 L92 72 Z"), "mustard"),
             (R(14, 32, 14, 14, 2), "cream"), (R(32, 32, 14, 14, 2), "cream"), (R(50, 32, 14, 14, 2), "cream"),
             (R(70, 32, 15, 30, 2), "cream"), (C(26, 74, 9), "green"), (C(72, 74, 9), "green")]
    parts += sprout(50, 24, 0.9)
    det = line_("M8 56 L66 56", 1.4) + '<circle cx="26" cy="74" r="3.5" fill="#D9A441"/><circle cx="72" cy="74" r="3.5" fill="#D9A441"/>'
    return parts, det


def school():
    parts = [(P("M50 10 L50 30"), None), (P("M50 10 L66 15 L50 20 Z"), "mustard"),
             (R(14, 46, 72, 44, 3), "cream"), (P("M8 50 L50 28 L92 50 Z"), "sage"),
             (P("M42 90 L42 70 Q50 62 58 70 L58 90 Z"), "mustard"),
             (R(20, 56, 12, 12, 2), "white"), (R(68, 56, 12, 12, 2), "white"), (C(50, 42, 5), "mustard_lt")]
    det = line_("M26 56 L26 68 M74 56 L74 68", 1.2)
    return parts, det


def boat():
    parts = [(P("M50 16 L50 64"), None),
             (P("M52 18 C72 30 76 50 70 60 L52 60 Z"), "mustard_lt"), (P("M48 26 C34 36 30 50 34 60 L48 60 Z"), "sage_lt"),
             (P("M10 64 L90 64 Q84 84 70 84 L30 84 Q16 84 10 64 Z"), "sage")]
    det = line_("M8 92 Q16 88 24 92 Q32 96 40 92 M60 92 Q68 88 76 92 Q84 96 92 92", 1.6) + face(50, 72, 10, 0.8)
    return parts, det


def island():
    parts = [(P("M50 82 Q48 56 56 36 L62 37 Q55 58 58 82 Z"), "mustard"),
             leaf(58, 36, 26, -170), leaf(58, 36, 26, -120), leaf(58, 36, 26, -60), leaf(58, 36, 24, -10),
             (P("M8 88 Q50 62 92 88 Z"), "mustard_pale")]
    det = ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{MU}" stroke="{DG}" stroke-width="1.2"/>' for x, y in ((55, 40), (61, 42)))
    return parts, det


def snake():
    parts = [(P("M74 52 L88 48 L84 52 L88 56 Z"), "mustard"), (E(52, 52, 26, 20), "sage")]
    parts += sprout(48, 33, 0.9)
    return parts, face(56, 50, 12, 1.0) + ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#E4ECE1"/>' for x, y in ((34, 46), (38, 60)))


def hand_dot():
    """Fingerprint-style dot used for finger-tracing pages."""
    return [(C(50, 50, 30), "mustard_lt")], line_("M36 50 Q36 36 50 36 Q64 36 64 50 M42 52 Q42 44 50 44 Q58 44 58 52", 2)


MORE = dict(pencil=pencil, balloon=balloon, house=house, garage=garage, tree=tree, apple=apple, ball=ball, star=star,
            butterfly=butterfly, frog=frog, lilypad=lilypad, bunny=bunny, carrot=carrot, dog=dog, kennel=kennel,
            bird=bird, nest=nest, hive=hive, bus=bus, school=school, boat=boat, island=island, snake=snake,
            hand_dot=hand_dot)


ALL = dict(ankur=ankur, bee=bee, flower=flower, cloud=cloud, raindrop=raindrop, snail=snail,
           snail_with_shell=snail_with_shell, fish=fish, car=car, sun=sun)
ALL.update(MORE)
NAMES = dict(ankur="Ankur the seedling (mascot)", bee="Bumble the bee", flower="Sunny flower", cloud="Puffy cloud",
             raindrop="Little raindrop", snail_with_shell="Shanti the snail", fish="Machli the fish",
             car="Garden car", sun="Morning sun")


# ---------------------------------------------------------------- renderer
def render(name, line_mm=1.0, size_mm=36.0, offset=True, outline=False):
    """SVG markup (100 x 100 box units) for illustration `name`."""
    parts, det = ALL[name]()
    k = size_mm / 100.0
    sw = line_mm / k
    uid = next(_ids)
    off = OFFSET if offset and not outline else 0
    fills = "" if outline else "".join(_paint(el, f'fill="{T[f]}"') for el, f in parts if f)
    # each outline is hidden where a later (front) shape covers it
    defs, lines = "", ""
    filled = [(el, f) for el, f in parts]
    for i, (el, f) in enumerate(filled):
        front = "".join(_paint(e2, 'fill="#000"') for e2, f2 in filled[i + 1:] if f2)
        if front:
            mid = f"m{uid}_{i}"
            defs += (f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-20" y="-20" width="140" height="140">'
                     f'<rect x="-20" y="-20" width="140" height="140" fill="#fff"/>{front}</mask>')
            mask = f' mask="url(#{mid})"'
        else:
            mask = ""
        lines += f'<g{mask}>' + _paint(el, f'fill="none" stroke="{DG}" stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round"') + '</g>'
    knock = "".join(_paint(el, 'fill="#fff"') for el, f in parts if f)
    return (f'<defs>{defs}</defs><g>{knock}</g>'
            f'<g transform="translate({off} {off})">{fills}</g>{lines}{det}')


def place(name, cx, cy, size, line_mm=1.0, outline=False, flip=False):
    k = size / 100.0
    tr = (f"translate({cx + size / 2:.2f} {cy - size / 2:.2f}) scale({-k:.4f} {k:.4f})" if flip else
          f"translate({cx - size / 2:.2f} {cy - size / 2:.2f}) scale({k:.4f})")
    return f'<g transform="{tr}">{render(name, line_mm, size, outline=outline)}</g>'
