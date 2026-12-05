#!/usr/bin/env python3
"""Gyaan Garden – Pre-Writing Lines Reel ad (1080x1920, 30 fps, ~34 s, no audio).
Layers are rendered with headless Chrome (brand fonts), then animated with PIL and piped to ffmpeg.
Pages are real renders of the v4 A4 PDF (/tmp/gg/hi/p-NN.png) with the PREVIEW mark."""
import os, subprocess, sys, math
from PIL import Image
PF = "/mnt/project-files"; HI = "/tmp/gg/hi"; L = "/tmp/gg/vlayers"; os.makedirs(L, exist_ok=True)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/gg/reel.mp4"
FONTS = f"{PF}/03_Products/Age_2/Line_Tracing/Source/fonts_static"
ILL = f"{PF}/03_Products/Illustrations/colour"
LOGO = f"{PF}/01_Brand/Logos/PNG_Transparent/gyaan-garden-logo-horizontal-transparent.png"
W, H, FPS = 1080, 1920, 30
CREAM = (245, 239, 224)

CSS = f"""@font-face{{font-family:Baloo;src:url(file://{FONTS}/Baloo2-800.ttf);font-weight:800}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-700.ttf);font-weight:700}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/Nunito-800.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{background:transparent;overflow:hidden}}
.wrap{{display:inline-block;padding:40px}}
h1{{font:800 96px/1.02 Baloo;color:#2F5D3A;text-align:center}}
.sub{{font:700 42px/1.3 Nunito;color:#000;text-align:center}}
.pill{{display:inline-block;background:#D9A441;color:#000;font:800 40px Nunito;padding:14px 36px;border-radius:50px;margin:0 6px}}
.pill.gr{{background:#2F5D3A;color:#fff}}
.cta{{display:inline-block;background:#2F5D3A;color:#fff;font:800 60px Baloo;padding:22px 80px;border-radius:80px;box-shadow:0 10px 24px rgba(47,93,58,.3)}}
.page{{background:#fff;box-shadow:0 22px 44px rgba(47,93,58,.30),0 4px 10px rgba(0,0,0,.12);border:2px solid #d9ccab;position:relative}}
.page img{{width:100%;display:block}}"""

def render(name, inner, w, h):
    out = f"{L}/{name}.png"
    if os.path.exists(out): return Image.open(out).convert("RGBA")
    hp = f"{L}/{name}.html"
    open(hp, "w").write(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{inner}</body></html>")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--window-size={w},{h}",
                    "--default-background-color=00000000", "--virtual-time-budget=3000", f"--screenshot={out}", f"file://{hp}"],
                   check=True, capture_output=True)
    return Image.open(out).convert("RGBA")

def text(name, html, w=1080, h=400):
    im = render(name, f'<div style="width:{w}px;padding:20px 40px">{html}</div>', w, h)
    return im.crop(im.getbbox())

def page(n, pw=640):
    ph = int(pw*2481/1754); fs = int(pw*0.058)
    mark = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;overflow:hidden">'
            f'<div style="transform:rotate(-35deg);white-space:nowrap;font:800 {fs}px Nunito;letter-spacing:{fs//10}px;color:rgba(47,93,58,.16)">PREVIEW · © Gyaan Garden</div></div>')
    im = render(f"page{n}_{pw}", f'<div class="wrap" style="padding:60px"><div class="page" style="width:{pw}px"><img src="file://{HI}/p-{n:02d}.png">{mark}</div></div>', pw+120, ph+140)
    return im.crop(im.getbbox())

def svg(name, size):
    im = render(f"ill_{name}_{size}", f'<img src="file://{ILL}/gg-{name}.svg" style="width:{size}px;display:block">', size, size)
    return im.crop(im.getbbox())

logo = Image.open(LOGO).convert("RGBA"); logo = logo.resize((360, int(360*logo.height/logo.width)), Image.LANCZOS)
logo_big = Image.open(LOGO).convert("RGBA"); logo_big = logo_big.resize((560, int(560*logo_big.height/logo_big.width)), Image.LANCZOS)

# ---------- easing ----------
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return 1 - (1 - x)**3
def prog(t, a, d): return ease((t - a)/d)

def put(frame, im, cx, cy, scale=1.0, alpha=1.0, rot=0):
    if alpha <= 0.01: return
    if scale != 1.0: im = im.resize((max(1, int(im.width*scale)), max(1, int(im.height*scale))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: int(v*alpha)); im = im.copy(); im.putalpha(a)
    frame.alpha_composite(im, (int(cx - im.width/2), int(cy - im.height/2)))

# Scene timing (seconds) – matches the voice-over script lines 1..6
S = [(0.0, 5.0), (5.0, 10.5), (10.5, 16.5), (16.5, 22.0), (22.0, 28.0), (28.0, 34.5)]
TOTAL = S[-1][1]

# ---------- layers ----------
h1 = text("s1_h1", '<h1>Pencil pakadna<br>seekh raha hai?</h1>')
s1sub = text("s1_sub", '<div class="sub">2 saal ke bachchon ke liye</div>')
ankur = svg("ankur", 340); pencil = svg("pencil", 230)
s2h = text("s2_h", '<h1 style="font-size:84px">Pre-Writing Lines</h1>')
s2pills = text("s2_p", '<div style="text-align:center"><span class="pill">50 chapters</span><span class="pill">53 pages</span></div>')
cover = page(1, 640)
s3h = text("s3_h", '<h1 style="font-size:84px">Har page = naya skill</h1>')
s3 = [(8, "Standing lines"), (17, "Sleeping lines"), (27, "Zigzag lines"), (32, "Curved lines"), (41, "Spirals")]
s3pages = [page(n, 620) for n, _ in s3]
s3labels = [text(f"s3_l{i}", f'<div style="text-align:center"><span class="pill gr">{l}</span></div>') for i, (_, l) in enumerate(s3)]
s4h = text("s4_h", '<h1 style="font-size:84px">Start dot + arrow</h1>')
s4sub = text("s4_sub", '<div class="sub">Bachcha khud trace kar sake</div>')
p17 = page(17, 1500)
def make_card():
    from PIL import ImageDraw
    c = p17.crop((int(p17.width*0.07), int(p17.height*0.20), int(p17.width*0.93), int(p17.height*0.62)))
    c = c.resize((980, int(980*c.height/c.width)), Image.LANCZOS)
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width-1, c.height-1), 36, fill=255)
    bg = Image.new("RGBA", c.size, (255, 255, 255, 255)); bg.alpha_composite(c); bg.putalpha(m); return bg
s4card = make_card()
CARD_X0 = W/2 - s4card.width/2
DOT = (0, 0)   # set below after locating the yellow start dot
def find_dot():
    px = s4card.load(); best = None
    for y in range(0, s4card.height//2):
        for x in range(0, s4card.width//2):
            r, g, b, al = px[x, y]
            if al > 200 and abs(r-217) < 18 and abs(g-164) < 18 and abs(b-65) < 25:
                return (x+4, y+12)
    return (s4card.width*0.25, s4card.height*0.2)
DOT = find_dot()
def make_ring():
    from PIL import ImageDraw
    r = Image.new("RGBA", (160, 160)); ImageDraw.Draw(r).ellipse((8, 8, 152, 152), outline=(217, 164, 65, 255), width=10); return r
ring = make_ring()
s5h = text("s5_h", '<h1>Screen nahi,<br>pencil!</h1>')
s5sub = text("s5_sub", '<div class="sub">Roz ek chhota page + certificate</div>')
p51 = page(51, 560); star = svg("star", 200)
s6h = text("s6_h", '<h1 style="font-size:84px">Order · Download · Print</h1>')
s6pills = text("s6_p", '<div style="text-align:center"><span class="pill">Age 2+</span><span class="pill">A4 + US Letter</span><span class="pill gr">Instant PDF</span></div>')
cta = text("s6_cta", '<div style="text-align:center;padding:20px"><span class="cta">Shop Now</span></div>')
url = text("s6_url", '<div style="text-align:center;font:800 34px Nunito;letter-spacing:6px;color:#2F5D3A">GYAANGARDEN.COM</div>')
p27s = page(27, 380); p1s = page(1, 300); p51s = page(51, 300)

def scene_alpha(t, i, fade=0.35):
    a, b = S[i]
    if t < a or t > b: return 0.0
    fin = 1.0 if i == 0 else clamp((t - a)/fade)
    fout = 1.0 if i == len(S)-1 else clamp((b - t)/fade)
    return min(fin, fout)

def frame_at(t):
    f = Image.new("RGBA", (W, H), CREAM + (255,))
    # persistent small logo top (inside safe zone)
    if t < S[-1][0]: put(f, logo, W/2, 300)
    # S1 hook
    a = scene_alpha(t, 0)
    if a:
        p = prog(t, 0.1, 0.7); put(f, h1, W/2, 560 + 60*(1-p), alpha=a*p)
        p = prog(t, 0.8, 0.6); put(f, s1sub, W/2, 790, alpha=a*p)
        p = prog(t, 1.3, 0.8); put(f, ankur, W/2 - 150, 1200 + 120*(1-p), scale=0.9+0.5*p, alpha=a*p)
        p = prog(t, 1.8, 0.8); put(f, pencil, W/2 + 260, 1200, scale=1.4, alpha=a*p, rot=-15*(1-p) + 8*math.sin(t*3)*p)
    # S2 cover
    a = scene_alpha(t, 1)
    if a:
        lt = t - S[1][0]
        put(f, s2h, W/2, 470, alpha=a*prog(lt, 0, .5))
        put(f, cover, W/2, 1030, scale=0.9 + 0.08*prog(lt, 0, 5), alpha=a*prog(lt, 0.1, .6))
        put(f, s2pills, W/2, 1560, alpha=a*prog(lt, 0.9, .5))
    # S3 page carousel
    a = scene_alpha(t, 2)
    if a:
        lt = t - S[2][0]; put(f, s3h, W/2, 470, alpha=a*prog(lt, 0, .5))
        per = (S[2][1] - S[2][0]) / len(s3pages)
        k = min(len(s3pages)-1, int(lt / per)); u = lt - k*per
        for j in (k-1, k):
            if j < 0: continue
            uj = lt - j*per
            if j == k:
                p = prog(uj, 0, .45); put(f, s3pages[j], W/2 + 700*(1-p), 1010, alpha=a, rot=4*(1-p))
                put(f, s3labels[j], W/2, 1560, alpha=a*prog(uj, .2, .4))
            elif u < .45:
                p = prog(u, 0, .45); put(f, s3pages[j], W/2 - 700*p, 1010, alpha=a*(1-p), rot=-4*p)
    # S4 close-up card of page 17 with a pulsing ring on the start dot
    a = scene_alpha(t, 3)
    if a:
        lt = t - S[3][0]
        put(f, s4h, W/2, 470, alpha=a*prog(lt, 0, .5))
        p = prog(lt, 0.1, .6)
        put(f, s4card, W/2, 1080 + 80*(1-p), scale=0.92 + 0.08*p, alpha=a*p)
        if lt > 0.9:
            q = ((lt - 0.9) % 1.2)/1.2
            put(f, ring, CARD_X0 + DOT[0], 1080 - s4card.height/2 + DOT[1], scale=0.6 + 0.9*q, alpha=a*(1-q))
        if lt > 2.0 and a > 0.5:   # crayon stroke tracing the dashed line
            from PIL import ImageDraw
            q = prog(lt, 2.0, 2.2); y0 = 1080 - s4card.height/2 + DOT[1]
            x0 = CARD_X0 + DOT[0]; x1 = x0 + (s4card.width*0.70 - DOT[0])*q
            d = ImageDraw.Draw(f); d.line((x0, y0, x1, y0), fill=(47, 93, 58, 255), width=12)
            d.ellipse((x1-6, y0-6, x1+6, y0+6), fill=(47, 93, 58, 255))
            put(f, pencil, x1 + 30, y0 - 70, scale=0.8, rot=-30)
        put(f, s4sub, W/2, 1630, alpha=a*prog(lt, 1.0, .5))
    # S5 screen-free + review/certificate
    a = scene_alpha(t, 4)
    if a:
        lt = t - S[4][0]
        put(f, s5h, W/2, 540, scale=0.9 + 0.1*prog(lt, 0, .5), alpha=a*prog(lt, 0, .4))
        put(f, p51, W/2, 1170, alpha=a*prog(lt, .6, .6), rot=-3*prog(lt, .6, .6))
        put(f, star, W/2 + 330, 1430, scale=0.7 + 0.3*prog(lt, 1.6, .5) + 0.04*math.sin(lt*5), alpha=a*prog(lt, 1.6, .5))
        put(f, s5sub, W/2, 1640, alpha=a*prog(lt, 1.0, .5))
    # S6 CTA
    a = scene_alpha(t, 5)
    if a:
        lt = t - S[5][0]
        put(f, logo_big, W/2, 340, alpha=a*prog(lt, 0, .5))
        put(f, s6h, W/2, 560, alpha=a*prog(lt, .2, .5))
        put(f, p1s, W/2 - 270, 960, alpha=a*prog(lt, .6, .5), rot=7)
        put(f, p51s, W/2 + 270, 960, alpha=a*prog(lt, .7, .5), rot=-7)
        put(f, p27s, W/2, 940, alpha=a*prog(lt, .4, .5))
        put(f, s6pills, W/2, 1330, alpha=a*prog(lt, 1.0, .5))
        pulse = 1 + 0.035*math.sin(max(0, lt - 1.4)*4)
        put(f, cta, W/2, 1480, scale=pulse*prog(lt, 1.3, .5) or 0.01, alpha=a*prog(lt, 1.3, .5))
        put(f, url, W/2, 1610, alpha=a*prog(lt, 1.6, .5))
        put(f, ankur, 150, 1440, scale=0.5, alpha=a*prog(lt, 1.8, .5))
    return f.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "--stills":
        for t in [1.0, 3.5, 7, 12, 15, 17.5, 20, 25, 27, 31, 34]:
            frame_at(t).save(f"/tmp/gg/still_{t:05.1f}.png")
        sys.exit()
    n = int(TOTAL*FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", "-movflags", "+faststart", OUT],
                          stdin=subprocess.PIPE)
    for i in range(n): ff.stdin.write(frame_at(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); print(OUT, n, "frames")
