#!/usr/bin/env python3
"""Gyaan Garden – Pre-Writing Lines: 7 Etsy/website listing images (2000x2000).
Pages shown are real renders of the v4 A4 PDF (pdftoppm, 220 dpi), unmodified."""
import os, subprocess, sys

PF = "/mnt/project-files"
HI = "/tmp/gg/hi"            # real page renders p-01.png … p-53.png
# Output: 2000x2000 PNGs for Etsy -> 02_Marketing/Etsy/Pre-Writing_Lines/
# Website copies (1200x1200 WebP + JPG) belong in WEBSITE_DIR.
ETSY_DIR = f"{PF}/02_Marketing/Etsy/Pre-Writing_Lines"
WEBSITE_DIR = f"{PF}/02_Marketing/Website/Pre-Writing_Lines"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/gg/out"
os.makedirs(OUT, exist_ok=True)
FONTS = f"{PF}/03_Products/Age_2/Line_Tracing/Source/fonts_static"
ILL = f"{PF}/03_Products/Illustrations/colour"
LOGO = f"{PF}/01_Brand/Logos/PNG_Transparent/gyaan-garden-logo-horizontal-transparent.png"
ICON = f"{PF}/01_Brand/Icons"

def pg(n): return f"file://{HI}/p-{n:02d}.png"
def ill(n): return f"file://{ILL}/gg-{n}.svg"

CSS = f"""
@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-800.ttf);font-weight:800}}
@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-400.ttf);font-weight:400}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-600.ttf);font-weight:600}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-800.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:2000px;height:2000px;overflow:hidden}}
body{{background:#F5EFE0;font-family:Nunito;color:#000;position:relative}}
.g{{color:#2F5D3A}}
.eyebrow{{font:800 40px Nunito;letter-spacing:8px;color:#2F5D3A;text-transform:uppercase}}
h1{{font:800 150px/1.0 Baloo;color:#2F5D3A;letter-spacing:-1px}}
h2{{font:800 128px/1.0 Baloo;color:#2F5D3A}}
.rule{{width:200px;height:10px;border-radius:5px;background:#D9A441;margin:34px auto 0}}
.sub{{font:700 52px Nunito;color:#000}}
.center{{text-align:center}}
.page{{position:absolute;background:#fff;box-shadow:0 26px 56px rgba(47,93,58,.30),0 4px 10px rgba(0,0,0,.12);
       border:2px solid #d9ccab}}
.page img{{width:100%;display:block}}
.pill{{display:inline-block;background:#D9A441;color:#000;font:800 46px Nunito;padding:16px 42px;border-radius:60px;margin:0 10px}}
.pill.gr{{background:#2F5D3A;color:#fff}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:120px;display:flex;align-items:center;justify-content:space-between;
       padding:0 90px;border-top:3px solid #e2d6b8}}
.foot img{{height:84px}}
.foot span{{font:800 34px Nunito;letter-spacing:6px;color:#2F5D3A}}
.card{{background:#fff;border-radius:40px;box-shadow:0 8px 22px rgba(47,93,58,.12)}}
"""

def footer():
    return f'<div class="foot"><img src="file://{LOGO}"><span>WHERE KNOWLEDGE GROWS</span><span>gyaangarden.com</span></div>'

def page(n, x, y, w, rot=0, z=1, wm=False):
    mark = ""
    if wm:   # Product Guide v1.3 §10: light "PREVIEW · © Gyaan Garden" mark on preview pages
        fs = int(w*0.058)
        mark = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;overflow:hidden;pointer-events:none">'
                f'<div style="transform:rotate(-35deg);white-space:nowrap;font:800 {fs}px Nunito;letter-spacing:{max(2,fs//10)}px;'
                f'color:rgba(47,93,58,.16)">PREVIEW · © Gyaan Garden</div></div>')
    return f'<div class="page" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}"><img src="{pg(n)}">{mark}</div>'

def doc(body): return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"

IMGS = {}

# ---------- 1 HERO ----------
IMGS["01-main-cover"] = doc(f"""
<div class="center" style="padding-top:70px">
  <img src="file://{LOGO}" style="width:520px">
  <div class="eyebrow" style="margin-top:22px">Printable Tracing Worksheets</div>
  <h1 style="font-size:176px;margin-top:10px">Pre-Writing Lines</h1>
  <div class="sub" style="margin-top:6px">50 Chapters of Tracing Practice</div>
</div>
{page(27, 330, 760, 640, -9, 1)}
{page(41, 1030, 760, 640, 9, 1)}
{page(1, 640, 690, 720, 0, 3)}
<img src="{ill('ankur')}" style="position:absolute;left:80px;top:1350px;width:330px;z-index:4">
<img src="{ill('pencil')}" style="position:absolute;left:1640px;top:1280px;width:260px;z-index:4">
<div class="center" style="position:absolute;left:0;right:0;top:1770px;z-index:5">
  <span class="pill">Age 2 years</span><span class="pill">53 pages</span><span class="pill">A4 + US Letter</span><span class="pill gr">Printable PDF</span>
</div>
""")

# ---------- 2 WHAT'S INSIDE ----------
sections = [("1–5","Getting Ready","hand warm-up, scribbling"),("6–10","Standing Lines","top to bottom"),
            ("11–15","Sleeping Lines","left to right"),("16–20","Slanting Lines","diagonal strokes"),
            ("21–25","Zigzag Lines","sharp turns"),("26–30","Curved Lines","curved strokes"),
            ("31–35","Wavy Lines","smooth curves"),("36–40","Loops & Curves","circles and spirals"),
            ("41–45","Roads & Paths","following a path"),("46–50","Review & Reward","review + certificate")]
rows = "".join(f'''<div style="display:flex;align-items:center;height:106px;border-bottom:3px solid #efe6d0">
  <div style="width:200px;white-space:nowrap;font:800 38px Nunito;color:#2F5D3A">Ch {a}</div>
  <div style="font:800 50px Baloo;color:#2F5D3A;width:450px">{b}</div>
  <div style="font:600 34px Nunito;color:#000">{c}</div></div>''' for a,b,c in sections)
acts = ["Finger tracing","Trace the dashes","Trace the dots","“Your turn!” lanes","Picture paths","Scribbling","Review page","Certificate"]
chips = "".join(f'<span style="display:inline-block;border:4px solid #2F5D3A;border-radius:50px;padding:10px 30px;margin:8px 6px;font:800 36px Nunito;color:#2F5D3A;background:#fff">{t}</span>' for t in acts)
IMGS["02-whats-inside"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>What’s Inside</h2><div class="rule"></div></div>
<div style="position:absolute;left:90px;top:330px;width:560px;height:1120px;background:#2F5D3A;border-radius:44px;color:#fff;text-align:center;padding-top:90px">
  <div style="font:800 260px/0.9 Baloo">53</div>
  <div style="font:800 64px Baloo">printable pages</div>
  <div style="width:120px;height:8px;background:#D9A441;border-radius:4px;margin:40px auto"></div>
  <div style="font:600 40px/1.6 Nunito;padding:0 40px">Cover<br>Contents page<br>50 chapters (1 page each)<br>Thank-you &amp; terms page</div>
  <img src="{ill('ankur')}" style="width:230px;margin-top:40px">
</div>
<div class="card" style="position:absolute;left:700px;top:330px;width:1210px;height:1120px;padding:26px 50px">
  {rows}
</div>
<div class="center" style="position:absolute;left:60px;right:60px;top:1500px">
  <div style="font:800 50px Baloo;color:#2F5D3A;margin-bottom:12px">Activity types</div>{chips}
</div>
{footer()}
""")

# ---------- 3 INTERIOR PREVIEW ----------
def capt(t, x, y, w, align="center", size=40): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:{align};font:800 {size}px/1.25 Nunito;color:#2F5D3A">{t}</div>'
BW = 1000; BH = int(BW*2573/1818)       # big page
SW = 470;  SH = int(SW*2573/1818)       # small pages
IMGS["03-interior-preview"] = doc(f"""
<div class="center" style="padding-top:70px"><h2>Look Inside</h2>
<div class="sub" style="margin-top:14px;font-size:46px">Real pages from the PDF</div></div>
{page(27, 90, 360, BW, wm=True)}
{page(3, 1265, 360, SW, wm=True)}
{page(8, 1265, 360+SH+85, SW, wm=True)}
{capt("Ch 25 · Picture activity", 90, 360+BH+18, BW, size=44)}
{capt("Ch 1 · How each page works", 1150, 360+SH+12, SW+230, size=34)}
{capt("Ch 6 · Standing lines", 1150, 360+2*SH+97, SW+230, size=34)}
{footer()}
""")

# ---------- 4 LEARNING BENEFITS ----------
ben = [("balloon","Fine motor skills","Finger paths, scribbling and crayon tracing"),
       ("pencil","Pencil control","A start dot, arrow and dashed guide on every line"),
       ("bee","Hand-eye coordination","Follow the path to help bees, frogs and boats"),
       ("snail-with-shell","Ready for writing","Standing, sleeping, slanting, curved and wavy lines"),
       ("ankur","Made for age 2","Wide lanes, short instructions, easy to harder"),
       ("star","Confidence","Colour a star, then earn a certificate")]
cards = ""
for i,(ic,t,d) in enumerate(ben):
    cx = 90 + (i%2)*930; cy = 360 + (i//2)*470
    cards += f'''<div class="card" style="position:absolute;left:{cx}px;top:{cy}px;width:890px;height:430px;display:flex;align-items:center;padding:0 50px">
      <div style="width:250px;height:250px;border-radius:50%;background:#F5EFE0;display:flex;align-items:center;justify-content:center;flex:none">
        <img src="{ill(ic)}" style="width:190px;height:190px;object-fit:contain"></div>
      <div style="margin-left:46px"><div style="font:800 64px/1.05 Baloo;color:#2F5D3A">{t}</div>
      <div style="width:90px;height:8px;background:#D9A441;border-radius:4px;margin:20px 0"></div>
      <div style="font:600 40px/1.35 Nunito;color:#000">{d}</div></div></div>'''
IMGS["04-learning-benefits"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>Skills Your Child Builds</h2><div class="rule"></div></div>
{cards}
{footer()}
""")

# ---------- 5 ACTIVITY SHOWCASE ----------
W5 = 460; H5 = int(W5*2573/1818)
acts5 = [(5,"Finger paths"),(17,"Sleeping lines"),(32,"Curved lines"),(37,"Wavy lines"),(41,"Spirals"),(46,"Roads & paths")]
b5 = ""
for i,(n,t) in enumerate(acts5):
    x = 180 + (i%3)*(W5+130); y = 320 + (i//3)*(H5+110)
    b5 += page(n, x, y, W5, wm=True) + capt(t, x-40, y+H5+22, W5+80)
IMGS["05-activity-showcase"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>Fun Tracing Activities</h2><div class="rule"></div></div>
{b5}
{footer()}
""")

# ---------- 6 PRINTING INFORMATION ----------
def row6(icon, title, text, y, iconfile=None):
    src = iconfile or ill(icon)
    return f'''<div class="card" style="position:absolute;left:120px;top:{y}px;width:1760px;height:220px;display:flex;align-items:center;padding:0 60px">
      <img src="{src}" style="width:150px;height:150px;object-fit:contain;flex:none">
      <div style="margin-left:56px"><div style="font:800 62px/1.1 Baloo;color:#2F5D3A">{title}</div>
      <div style="font:600 40px/1.3 Nunito;margin-top:6px">{text}</div></div></div>'''
IMGS["06-printing-information"] = doc(f"""
<div class="center" style="padding-top:80px"><h2>Instant Digital Download</h2><div class="rule"></div></div>
{row6('', 'Printable PDF', 'Download right after purchase.', 330, f'file://{ICON}/icon-tick.svg')}
{row6('pencil', 'A4 + US Letter included', 'Two PDF files, 53 pages each. Print at Actual size / 100%.', 580)}
{row6('house', 'Print at home or in class', 'Works in colour or black &amp; white.', 830)}
{row6('school', 'Print unlimited copies', 'For your own children or your own classroom.', 1080)}
<div style="position:absolute;left:120px;top:1350px;width:1760px;height:210px;border:5px dashed #2F5D3A;border-radius:40px;display:flex;align-items:center;justify-content:center;text-align:center;background:#fff">
  <div><div style="font:800 58px Baloo;color:#2F5D3A">This is a digital product</div>
  <div style="font:700 42px Nunito">No physical item will be shipped.</div></div></div>
<div class="center" style="position:absolute;left:0;right:0;top:1640px;font:600 34px/1.5 Nunito">
Personal &amp; single-classroom licence. Each extra teacher needs their own copy.<br>Please do not share or resell the files. Full terms: gyaangarden.com/terms</div>
{footer()}
""")

# ---------- 7 COMPLETE SHOWCASE ----------
fan = [(51,-16,170,820),(46,-11,330,760),(32,-6,490,720),(41,16,1330,820),(27,11,1170,760),(17,6,1010,720)]
f7 = "".join(page(n, x, y, 520, r, 1) for n,r,x,y in fan)
IMGS["07-complete-showcase"] = doc(f"""
<div class="center" style="padding-top:70px">
  <img src="file://{LOGO}" style="width:500px">
  <h1 style="font-size:150px;margin-top:6px">The Complete Pack</h1>
  <div class="sub" style="margin-top:8px">Pre-Writing Lines · Age 2 years</div>
</div>
{f7}
{page(1, 690, 640, 620, 0, 3)}
<img src="{ill('ankur')}" style="position:absolute;left:60px;top:1420px;width:300px;z-index:4">
<img src="{ill('star')}" style="position:absolute;left:1700px;top:1470px;width:220px;z-index:4">
<div class="center" style="position:absolute;left:0;right:0;top:1550px;z-index:5">
  <div style="display:inline-block;background:#2F5D3A;color:#fff;border-radius:50px;padding:24px 70px;font:800 74px Baloo">53 pages · 50 chapters</div>
  <div style="margin-top:30px"><span class="pill">A4 + US Letter</span><span class="pill">Printable PDF</span><span class="pill">Instant download</span></div>
</div>
""")

for name, html in IMGS.items():
    hp = f"/tmp/gg/build/{name}.html"
    open(hp, "w").write(html)
    png = f"{OUT}/gg-prewriting-lines-listing-{name}.png"
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars",
                    "--force-device-scale-factor=1","--allow-file-access-from-files","--window-size=2000,2000",
                    "--virtual-time-budget=4000", f"--screenshot={png}", f"file://{hp}"],
                   check=True, capture_output=True)
    print(png)
