#!/usr/bin/env python3
"""Gyaan Garden – Instagram ad creatives for Pre-Writing Lines (Age 2).
Feed 1080x1350 (4:5) and Story/Reel 1080x1920 (9:16). Pages shown are real,
unedited renders of the v4 A4 PDF with a light PREVIEW mark.
Rebuild: pdftoppm -r 150 -png <a4 v4 pdf> /tmp/gg/hi/p ; python3 make_instagram_ads.py <out_dir>"""
import os, subprocess, sys
PF = "/mnt/project-files"
HI = "/tmp/gg/hi"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/gg/igout"
os.makedirs(OUT, exist_ok=True); os.makedirs("/tmp/gg/build", exist_ok=True)
FONTS = f"{PF}/03_Products/Age_2/Line_Tracing/Source/fonts_static"
ILL = f"{PF}/03_Products/Illustrations/colour"
LOGO = f"{PF}/01_Brand/Logos/PNG_Transparent/gyaan-garden-logo-horizontal-transparent.png"
RATIO = 2481/1754   # A4 page render h/w

def ill(n): return f"file://{ILL}/gg-{n}.svg"

def css(W, H): return f"""
@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-800.ttf);font-weight:800}}
@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-600.ttf);font-weight:600}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-800.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:#F5EFE0;font-family:Nunito;color:#000;position:relative}}
.c{{text-align:center}}
.eye{{font:800 26px Nunito;letter-spacing:5px;color:#2F5D3A;text-transform:uppercase}}
h1{{font:800 84px/1.02 Baloo;color:#2F5D3A}}
.sub{{font:700 34px/1.3 Nunito;color:#000}}
.rule{{width:110px;height:7px;border-radius:4px;background:#D9A441;margin:22px auto}}
.page{{position:absolute;background:#fff;box-shadow:0 18px 40px rgba(47,93,58,.28),0 3px 8px rgba(0,0,0,.12);border:1.5px solid #d9ccab}}
.page img{{width:100%;display:block}}
.pill{{display:inline-block;background:#D9A441;color:#000;font:800 28px Nunito;padding:11px 28px;border-radius:40px;margin:6px 5px}}
.pill.gr{{background:#2F5D3A;color:#fff}}
.cta{{display:inline-block;background:#2F5D3A;color:#fff;font:800 40px Baloo;padding:18px 56px;border-radius:60px}}
.card{{background:#fff;border-radius:28px;box-shadow:0 6px 16px rgba(47,93,58,.12)}}
.logo{{position:absolute;left:0;right:0;text-align:center}}
"""

def page(n, x, y, w, rot=0, z=1, wm=True):
    mark = ""
    if wm:
        fs = max(14, int(w*0.058))
        mark = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;overflow:hidden">'
                f'<div style="transform:rotate(-35deg);white-space:nowrap;font:800 {fs}px Nunito;letter-spacing:{max(2,fs//10)}px;'
                f'color:rgba(47,93,58,.16)">PREVIEW · © Gyaan Garden</div></div>')
    return (f'<div class="page" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<img src="file://{HI}/p-{n:02d}.png">{mark}</div>')

def doc(W, H, body): return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css(W,H)}</style></head><body>{body}</body></html>"

def footer(W, y):
    return (f'<div style="position:absolute;left:0;top:{y}px;width:{W}px;text-align:center;font:800 22px Nunito;letter-spacing:4px;color:#2F5D3A">'
            f'GYAANGARDEN.COM · WHERE KNOWLEDGE GROWS</div>')

ADS = {}
# ---------------- 01 HOOK: pencil control (feed + story) ----------------
def ad01(W, H):
    s = H > 1500; top = 360 if s else 70
    pw = 500 if s else 470
    py = top + (290 if s else 300)
    ph = int(pw*RATIO)
    return doc(W, H, f"""
<div class="logo" style="top:{top-130 if s else 40}px"><img src="file://{LOGO}" style="width:{260 if s else 230}px"></div>
<div class="c" style="position:absolute;left:50px;right:50px;top:{top+ (20 if s else 70)}px">
  <h1 style="font-size:{84 if s else 76}px">Pencil pakadna<br>seekh raha hai?</h1>
  <div class="sub" style="margin-top:14px;font-size:{36 if s else 31}px">50 din, 50 aasaan tracing pages – age 2+</div>
</div>
{page(32, W//2-pw//2-int(pw*0.55), py+40, int(pw*0.78), -8, 1)}
{page(37, W//2-pw//2+int(pw*0.77), py+40, int(pw*0.78), 8, 1)}
{page(27, W//2-pw//2, py, pw, 0, 3)}
<img src="{ill('ankur')}" style="position:absolute;left:{40 if s else 30}px;top:{py+ph-(170 if s else 150)}px;width:{220 if s else 170}px;z-index:4">
<img src="{ill('pencil')}" style="position:absolute;right:{40 if s else 30}px;top:{py+ph-(190 if s else 170)}px;width:{170 if s else 140}px;z-index:4">
<div class="c" style="position:absolute;left:0;right:0;top:{py+ph+(36 if s else 30)}px;z-index:5">
  <span class="pill">Age 2+</span><span class="pill">53 pages</span><span class="pill">Instant PDF</span>
  {'<div style="margin-top:34px"><span class="cta">Shop Now</span></div>' if s else ''}
</div>
{footer(W, H-(130 if s else 50))}
""")
ADS["01-pencil-hook"] = ad01

# ---------------- 02 LOOK INSIDE grid ----------------
def ad02(W, H):
    s = H > 1500
    pages = [5, 17, 27, 32, 41, 46] if not s else [5, 17, 27, 32, 41, 46]
    cols = 3; gap = 34
    pw = (W - 2*70 - (cols-1)*gap)//cols
    ph = int(pw*RATIO)
    gy = 480 if s else 230
    g = ""
    for i, n in enumerate(pages):
        g += page(n, 70 + (i%cols)*(pw+gap), gy + (i//cols)*(ph+gap), pw)
    rows = (len(pages)+cols-1)//cols
    end = gy + rows*ph + (rows-1)*gap
    return doc(W, H, f"""
<div class="c" style="position:absolute;left:40px;right:40px;top:{280 if s else 44}px">
  <div class="eye">Real pages · Look inside</div>
  <h1 style="margin-top:8px;font-size:{80 if s else 70}px">Har page = ek naya skill</h1>
</div>
{g}
<div class="c" style="position:absolute;left:40px;right:40px;top:{end+(50 if s else 30)}px">
  <div class="sub" style="font-size:{34 if s else 30}px">Finger paths · Lines · Zigzag · Curves · Spirals</div>
  <div style="margin-top:{40 if s else 22}px"><span class="pill">Age 2+</span><span class="pill">50 chapters</span><span class="pill gr">Printable PDF</span></div>
</div>
{footer(W, H-(130 if s else 50))}
""")
ADS["02-look-inside"] = ad02

# ---------------- 03 SCREEN-FREE benefits ----------------
def ad03(W, H):
    s = H > 1500
    ben = [("pencil", "Pencil control", "Start dot + arrow on every line"),
           ("bee", "Hand-eye coordination", "Help the bee reach the flower"),
           ("balloon", "Fine motor skills", "Finger paths, then crayon"),
           ("star", "Confidence", "Review page + certificate")]
    top = 560 if s else 330
    ch = 200 if s else 190; gap = 30 if s else 22
    cards = ""
    for i, (ic, t, d) in enumerate(ben):
        y = top + i*(ch+gap)
        cards += f'''<div class="card" style="position:absolute;left:60px;top:{y}px;width:{W-120}px;height:{ch}px;display:flex;align-items:center;padding:0 40px">
  <div style="width:{ch-50}px;height:{ch-50}px;border-radius:50%;background:#F5EFE0;display:flex;align-items:center;justify-content:center;flex:none">
  <img src="{ill(ic)}" style="width:{ch-90}px;height:{ch-90}px;object-fit:contain"></div>
  <div style="margin-left:34px"><div style="font:800 {48 if s else 44}px/1.05 Baloo;color:#2F5D3A">{t}</div>
  <div style="width:64px;height:6px;background:#D9A441;border-radius:3px;margin:12px 0"></div>
  <div style="font:600 {30 if s else 28}px/1.3 Nunito">{d}</div></div></div>'''
    end = top + 4*(ch+gap)
    return doc(W, H, f"""
<div class="logo" style="top:{240 if s else 40}px"><img src="file://{LOGO}" style="width:{260 if s else 200}px"></div>
<div class="c" style="position:absolute;left:40px;right:40px;top:{350 if s else 120}px">
  <h1 style="font-size:{86 if s else 80}px">Screen nahi, pencil!</h1>
  <div class="sub" style="margin-top:8px;font-size:{32 if s else 30}px">Roz ek chhota page, 2 saal ke bachchon ke liye</div>
</div>
{cards}
<img src="{ill('ankur')}" style="position:absolute;right:40px;top:{end-6 if s else end-26}px;width:{170 if s else 140}px">
<div class="c" style="position:absolute;left:0;right:0;top:{end+(40 if s else 14)}px">
  {'<span class="cta">Get the PDF</span>' if s else '<span class="pill gr">Pre-Writing Lines · Age 2+</span>'}
</div>
{footer(W, H-(130 if s else 50))}
""")
ADS["03-screen-free"] = ad03

# ---------------- 04 HOW IT WORKS (buy → print → trace) ----------------
def ad04(W, H):
    s = H > 1500
    steps = [("1", "Order karo", "Payment ke turant baad PDF download"),
             ("2", "Print karo", "A4 ya US Letter · colour ya B&amp;W"),
             ("3", "Trace karo", "Roz ek page, 50 din ki practice")]
    top = 560 if s else 330
    sh = 140 if s else 120; gap = 26 if s else 18
    rows = ""
    for i, (n, t, d) in enumerate(steps):
        y = top + i*(sh+gap)
        rows += f'''<div class="card" style="position:absolute;left:60px;top:{y}px;width:{W-120}px;height:{sh}px;display:flex;align-items:center;padding:0 34px">
  <div style="width:{sh-46}px;height:{sh-46}px;border-radius:50%;background:#2F5D3A;color:#fff;font:800 {50 if s else 42}px Baloo;display:flex;align-items:center;justify-content:center;flex:none;border:5px solid #D9A441">{n}</div>
  <div style="margin-left:30px"><div style="font:800 {46 if s else 40}px/1.05 Baloo;color:#2F5D3A">{t}</div>
  <div style="font:600 {28 if s else 25}px/1.3 Nunito;margin-top:4px">{d}</div></div></div>'''
    end = top + 3*(sh+gap)
    pw = 330 if s else 300
    return doc(W, H, f"""
<div class="logo" style="top:{240 if s else 40}px"><img src="file://{LOGO}" style="width:{260 if s else 200}px"></div>
<div class="c" style="position:absolute;left:40px;right:40px;top:{350 if s else 125}px">
  <h1 style="font-size:{82 if s else 74}px">Aaj order, aaj practice</h1>
  <div class="sub" style="margin-top:8px;font-size:{32 if s else 29}px">Printable PDF · koi shipping nahi, koi wait nahi</div>
</div>
{rows}
{page(1, W//2-pw//2-int(pw*0.55), end+30, int(pw*0.8), -7, 1)}
{page(51, W//2-pw//2+int(pw*0.75), end+30, int(pw*0.8), 7, 1)}
{page(27, W//2-pw//2, end+10, pw, 0, 3)}
{'<div class="c" style="position:absolute;left:0;right:0;top:'+str(end+10+int(pw*RATIO)+40)+'px"><span class="cta">Shop Now</span></div>' if s else ''}
{footer(W, H-(130 if s else 40))}
""")
ADS["04-how-it-works"] = ad04

for name, fn in ADS.items():
    for fmt, (W, H) in {"feed-1080x1350": (1080, 1350), "story-1080x1920": (1080, 1920)}.items():
        hp = f"/tmp/gg/build/ig-{name}-{fmt}.html"
        open(hp, "w").write(fn(W, H))
        png = f"{OUT}/gg-ig-ad-prewriting-{name}-{fmt}.png"
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--window-size={W},{H}",
                        "--virtual-time-budget=4000", f"--screenshot={png}", f"file://{hp}"], check=True, capture_output=True)
        print(png)
