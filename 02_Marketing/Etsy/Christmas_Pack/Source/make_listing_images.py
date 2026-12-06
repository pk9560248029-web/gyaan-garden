#!/usr/bin/env python3
"""Gyaan Garden – Christmas Activity Pack: 7 listing images (2000x2000 PNG) + website copies (1200x1200 WebP/JPG).

Pages shown are real, unedited renders of the v1 A4 PDF:
    pdftoppm -r 220 -png <Final_PDFs/gg-christmas-activity-pack-age2-a4-v1.pdf> /tmp/ggx/hi/p
Large readable pages carry the light "PREVIEW · © Gyaan Garden" mark (Product Guide v1.3 §10).
Usage: python3 make_listing_images.py <etsy_out_dir> <website_out_dir>
"""
import os
import subprocess
import sys

from PIL import Image

PF = "/mnt/project-files"
HI = "/tmp/ggx/hi"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ggx/out"
WEB = sys.argv[2] if len(sys.argv) > 2 else "/tmp/ggx/web"
BUILD = "/tmp/ggx/build"
for d in (OUT, WEB, BUILD):
    os.makedirs(d, exist_ok=True)
FONTS = f"{PF}/03_Products/Age_2/Line_Tracing/Source/fonts_static"
ILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg_flat")  # v2: flat colour, no offset layer
LOGO = f"{PF}/01_Brand/Logos/PNG_Transparent/gyaan-garden-logo-horizontal-transparent.png"
ICON = f"{PF}/01_Brand/Icons"
DG, MU, CR = "#2F5D3A", "#D9A441", "#F5EFE0"
RATIO = 2573 / 1818


def pg(n):
    return f"file://{HI}/p-{n:02d}.png"


def ill(n):
    return f"file://{ILL}/gg-{n}.svg"


CSS = f"""
@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-800.ttf);font-weight:800}}
@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-600.ttf);font-weight:600}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-800.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:2000px;height:2000px;overflow:hidden}}
body{{background:{CR};font-family:Nunito;color:#000;position:relative}}
.eyebrow{{font:800 40px Nunito;letter-spacing:8px;color:{DG};text-transform:uppercase}}
h1{{font:800 170px/1.0 Baloo;color:{DG};letter-spacing:-1px}}
h2{{font:800 128px/1.0 Baloo;color:{DG}}}
.rule{{width:200px;height:10px;border-radius:5px;background:{MU};margin:34px auto 0}}
.sub{{font:700 52px Nunito;color:#000}}
.center{{text-align:center}}
.page{{position:absolute;background:#fff;box-shadow:0 26px 56px rgba(47,93,58,.30),0 4px 10px rgba(0,0,0,.12);border:2px solid #d9ccab}}
.page img{{width:100%;display:block}}
.pill{{display:inline-block;background:{MU};color:#000;font:800 46px Nunito;padding:16px 42px;border-radius:60px;margin:0 10px}}
.pill.gr{{background:{DG};color:#fff}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:120px;display:flex;align-items:center;justify-content:space-between;
       padding:0 90px;border-top:3px solid #e2d6b8}}
.foot img{{height:84px}}
.foot span{{font:800 34px Nunito;letter-spacing:6px;color:{DG}}}
.card{{background:#fff;border-radius:40px;box-shadow:0 8px 22px rgba(47,93,58,.12)}}
.flake{{position:absolute;opacity:.55}}
"""


def footer():
    return f'<div class="foot"><img src="file://{LOGO}"><span>WHERE KNOWLEDGE GROWS</span><span>gyaangarden.com</span></div>'


def flakes(spots):
    return "".join(f'<img class="flake" src="{ill("snowflake")}" style="left:{x}px;top:{y}px;width:{s}px">' for x, y, s in spots)


def page(n, x, y, w, rot=0, z=1, wm=False):
    mark = ""
    if wm:
        fs = int(w * 0.058)
        mark = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;overflow:hidden">'
                f'<div style="transform:rotate(-35deg);white-space:nowrap;font:800 {fs}px Nunito;letter-spacing:{max(2, fs // 10)}px;'
                f'color:rgba(47,93,58,.16)">PREVIEW · © Gyaan Garden</div></div>')
    return (f'<div class="page" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<img src="{pg(n)}">{mark}</div>')


def capt(t, x, y, w, size=40):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:center;font:800 {size}px/1.25 Nunito;color:{DG}">{t}</div>'


def doc(body):
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"


IMGS = {}

# ---------- 1 MAIN COVER ----------
IMGS["01-main-cover"] = doc(f"""
{flakes([(90, 90, 120), (1790, 120, 110), (1800, 620, 80), (110, 640, 80)])}
<div class="center" style="padding-top:70px">
  <img src="file://{LOGO}" style="width:500px">
  <div class="eyebrow" style="margin-top:22px">Printable Toddler Activities</div>
  <h1 style="margin-top:10px">Christmas Activity Pack</h1>
  <div class="sub" style="margin-top:6px">Trace · Colour · Dot · Count · Cut &amp; Paste</div>
</div>
{page(8, 330, 770, 620, -9, 1)}
{page(18, 1050, 770, 620, 9, 1)}
{page(1, 650, 700, 700, 0, 3)}
<img src="{ill('ankur')}" style="position:absolute;left:70px;top:1330px;width:330px;z-index:4">
<img src="{ill('xmas-tree')}" style="position:absolute;left:1620px;top:1250px;width:330px;z-index:4">
<img src="{ill('gift')}" style="position:absolute;left:1480px;top:1500px;width:170px;z-index:4">
<div class="center" style="position:absolute;left:0;right:0;top:1780px;z-index:5">
  <span class="pill">Age 2 years</span><span class="pill">22 pages</span><span class="pill">A4 + US Letter</span><span class="pill gr">Printable PDF</span>
</div>
""")

# ---------- 2 WHAT'S INSIDE ----------
sections = [("3–7", "Trace", "gift box, candy canes, star, tree, gift-to-tree paths"),
            ("8–11", "Colour", "tree, jingle bell, snowman, Christmas sock"),
            ("12–13", "Dot &amp; Dab", "balls on the tree, dot around the star"),
            ("14–15", "Count 1-2-3", "count the gifts, colour the balls"),
            ("16–17", "Look &amp; Match", "big and small, match the same"),
            ("18–19", "Cut &amp; Paste", "star on the tree, dress the snowman"),
            ("20–21", "Bonus", "Christmas certificate + fold-up card")]
rows = "".join(f'''<div style="display:flex;align-items:center;height:150px;border-bottom:3px solid #efe6d0">
  <div style="width:170px;white-space:nowrap;font:800 36px Nunito;color:{DG}">p. {a}</div>
  <div><div style="font:800 54px/1.05 Baloo;color:{DG}">{b}</div>
  <div style="font:600 34px/1.3 Nunito;color:#000">{c}</div></div></div>''' for a, b, c in sections)
chips = "".join(f'<span style="display:inline-block;border:4px solid {DG};border-radius:50px;padding:10px 30px;margin:8px 6px;'
                f'font:800 36px Nunito;color:{DG};background:#fff">{t}</span>'
                for t in ["One activity per page", "Wide tracing lanes", "Big shapes to colour", "Grown-up tips", "Certificate", "Greeting card"])
IMGS["02-whats-inside"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>What’s Inside</h2><div class="rule"></div></div>
<div style="position:absolute;left:90px;top:330px;width:560px;height:1150px;background:{DG};border-radius:44px;color:#fff;text-align:center;padding-top:80px">
  <div style="font:800 260px/0.9 Baloo">22</div>
  <div style="font:800 64px Baloo">printable pages</div>
  <div style="width:120px;height:8px;background:{MU};border-radius:4px;margin:40px auto"></div>
  <div style="font:600 40px/1.6 Nunito;padding:0 40px">Cover<br>Welcome &amp; contents<br>19 activities<br>Thank-you &amp; terms page</div>
  <img src="{ill('ankur')}" style="width:230px;margin-top:40px">
</div>
<div class="card" style="position:absolute;left:700px;top:330px;width:1210px;height:1150px;padding:20px 50px">{rows}</div>
<div class="center" style="position:absolute;left:60px;right:60px;top:1530px">{chips}</div>
{footer()}
""")

# ---------- 3 LOOK INSIDE ----------
BW = 1000
BH = int(BW * RATIO)
SW = 470
SH = int(SW * RATIO)
IMGS["03-interior-preview"] = doc(f"""
<div class="center" style="padding-top:70px"><h2>Look Inside</h2>
<div class="sub" style="margin-top:14px;font-size:46px">Real pages from the PDF</div></div>
{page(5, 90, 360, BW, wm=True)}
{page(12, 1265, 360, SW, wm=True)}
{page(14, 1265, 360 + SH + 85, SW, wm=True)}
{capt("Trace the Star", 90, 360 + BH + 18, BW, 44)}
{capt("Dot the Balls on the Tree", 1150, 360 + SH + 12, SW + 230, 34)}
{capt("Count the Gifts", 1150, 360 + 2 * SH + 97, SW + 230, 34)}
{footer()}
""")

# ---------- 4 SKILLS ----------
ben = [("pencil", "Pencil control", "Start dot, arrow and wide dashed lanes on every tracing page"),
       ("bell", "Colouring &amp; creativity", "Big, simple Christmas shapes for little hands"),
       ("gift", "Early counting", "Count 1, 2, 3 with gifts and Christmas balls"),
       ("star", "Thinking skills", "Spot big and small, match the same picture"),
       ("hand-dot", "Fine motor skills", "Dot, dab, glue and stick (grown-ups cut)"),
       ("ankur", "Made for age 2", "One short instruction and a grown-up tip per page")]
cards = ""
for i, (ic, t, d) in enumerate(ben):
    cx = 90 + (i % 2) * 930
    cy = 360 + (i // 2) * 470
    cards += f'''<div class="card" style="position:absolute;left:{cx}px;top:{cy}px;width:890px;height:430px;display:flex;align-items:center;padding:0 50px">
      <div style="width:250px;height:250px;border-radius:50%;background:{CR};display:flex;align-items:center;justify-content:center;flex:none">
        <img src="{ill(ic)}" style="width:190px;height:190px;object-fit:contain"></div>
      <div style="margin-left:46px"><div style="font:800 62px/1.05 Baloo;color:{DG}">{t}</div>
      <div style="width:90px;height:8px;background:{MU};border-radius:4px;margin:20px 0"></div>
      <div style="font:600 40px/1.35 Nunito;color:#000">{d}</div></div></div>'''
IMGS["04-learning-benefits"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>Skills Your Child Builds</h2><div class="rule"></div></div>
{cards}
{footer()}
""")

# ---------- 5 ACTIVITY SHOWCASE ----------
W5 = 460
H5 = int(W5 * RATIO)
acts5 = [(4, "Trace the candy canes"), (9, "Colour the bell"), (13, "Dot around the star"),
         (15, "Colour the balls"), (17, "Match the same"), (19, "Dress the snowman")]
b5 = ""
for i, (n, t) in enumerate(acts5):
    x = 180 + (i % 3) * (W5 + 130)
    y = 320 + (i // 3) * (H5 + 110)
    b5 += page(n, x, y, W5, wm=True) + capt(t, x - 60, y + H5 + 22, W5 + 120)
IMGS["05-activity-showcase"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>Fun Christmas Activities</h2><div class="rule"></div></div>
{b5}
{footer()}
""")


# ---------- 6 PRINTING INFORMATION ----------
def row6(icon, title, text, y, iconfile=None):
    src = iconfile or ill(icon)
    return f'''<div class="card" style="position:absolute;left:120px;top:{y}px;width:1760px;height:220px;display:flex;align-items:center;padding:0 60px">
      <img src="{src}" style="width:150px;height:150px;object-fit:contain;flex:none">
      <div style="margin-left:56px"><div style="font:800 62px/1.1 Baloo;color:{DG}">{title}</div>
      <div style="font:600 40px/1.3 Nunito;margin-top:6px">{text}</div></div></div>'''


IMGS["06-printing-information"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>Instant Digital Download</h2><div class="rule"></div></div>
{row6('', 'Printable PDF', 'Download right after purchase, print today.', 330, f'file://{ICON}/icon-tick.svg')}
{row6('pencil', 'A4 + US Letter included', 'Two PDF files, 22 pages each. Print at Actual size / 100%.', 580)}
{row6('house', 'Print at home or in class', 'Works in colour or black &amp; white.', 830)}
{row6('school', 'Print unlimited copies', 'For your own children or your own classroom.', 1080)}
<div style="position:absolute;left:120px;top:1350px;width:1760px;height:210px;border:5px dashed {DG};border-radius:40px;display:flex;align-items:center;justify-content:center;text-align:center;background:#fff">
  <div><div style="font:800 58px Baloo;color:{DG}">This is a digital product</div>
  <div style="font:700 42px Nunito">No physical item will be shipped.</div></div></div>
<div class="center" style="position:absolute;left:0;right:0;top:1640px;font:600 34px/1.5 Nunito">
Personal &amp; single-classroom licence. Each extra teacher needs their own copy.<br>Please do not share or resell the files. Full terms: gyaangarden.com/terms</div>
{footer()}
""")

# ---------- 7 COMPLETE SHOWCASE ----------
fan = [(21, -16, 170, 820), (16, -11, 330, 760), (6, -6, 490, 720), (20, 16, 1330, 820), (10, 11, 1170, 760), (13, 6, 1010, 720)]
f7 = "".join(page(n, x, y, 520, r, 1) for n, r, x, y in fan)
IMGS["07-complete-showcase"] = doc(f"""
{flakes([(90, 120, 110), (1800, 110, 110)])}
<div class="center" style="padding-top:70px">
  <img src="file://{LOGO}" style="width:500px">
  <h1 style="font-size:150px;margin-top:6px">The Complete Pack</h1>
  <div class="sub" style="margin-top:8px">Christmas Activity Pack · Age 2 years</div>
</div>
{f7}
{page(1, 690, 640, 620, 0, 3)}
<img src="{ill('ankur')}" style="position:absolute;left:60px;top:1420px;width:300px;z-index:4">
<img src="{ill('snowman')}" style="position:absolute;left:1680px;top:1400px;width:260px;z-index:4">
<div class="center" style="position:absolute;left:0;right:0;top:1550px;z-index:5">
  <div style="display:inline-block;background:{DG};color:#fff;border-radius:50px;padding:24px 70px;font:800 74px Baloo">22 pages · 19 activities</div>
  <div style="margin-top:30px"><span class="pill">A4 + US Letter</span><span class="pill">Printable PDF</span><span class="pill">Instant download</span></div>
</div>
""")

for name, html in IMGS.items():
    hp = f"{BUILD}/{name}.html"
    open(hp, "w").write(html)
    base = f"gg-christmas-activity-pack-listing-{name}"
    png = f"{OUT}/{base}.png"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--allow-file-access-from-files", "--window-size=2000,2000",
                    "--virtual-time-budget=4000", f"--screenshot={png}", f"file://{hp}"], check=True, capture_output=True)
    im = Image.open(png).convert("RGB").resize((1200, 1200), Image.LANCZOS)
    im.save(f"{WEB}/{base}.jpg", quality=88, optimize=True)
    im.save(f"{WEB}/{base}.webp", quality=85)
    print(png)
