import sys, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
R = HERE.parents[3]  # repo root
IMG = R / '02_Marketing/Etsy/Pre-Writing_Lines'
IL = R / '03_Products/Illustrations/colour'
LOGO = R / '01_Brand/Logos/PNG_Transparent/gyaan-garden-logo-horizontal-transparent.png'
F = R / '01_Brand/Fonts'
WORK = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'reel_build').resolve()
OUT = WORK / 'frames'; OUT.mkdir(parents=True, exist_ok=True)

def u(p): return pathlib.Path(p).as_uri()
def il(n): return u(IL / f'gg-{n}.svg')

CSS = f"""
@font-face{{font-family:Baloo;src:url('{u(F/'Baloo2-Variable.ttf')}')}}
@font-face{{font-family:Nunito;src:url('{u(F/'Nunito-Variable.ttf')}')}}
*{{box-sizing:border-box}}
body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#FFF6DC;font-family:Nunito;color:#2B2B2B;position:relative}}
.hill{{position:absolute;left:-200px;right:-200px;bottom:-760px;height:1200px;border-radius:50%;background:#D7EBC0}}
.hill2{{position:absolute;left:-160px;right:-320px;bottom:-900px;height:1150px;border-radius:50%;background:#BFDDA0}}
.deco{{position:absolute}}
.col{{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-align:center}}
h1{{margin:0;font-family:Baloo;font-weight:800;color:#2F5D3A;line-height:.95}}
.pill{{background:#2F5D3A;color:#fff;font-family:Baloo;font-weight:700;border-radius:999px}}
.sticker{{background:#FFC928;border-radius:999px;font-weight:800;box-shadow:0 8px 0 #D9A441}}
.card{{border:10px solid #fff;border-radius:36px;overflow:hidden;box-shadow:0 16px 0 #B98A2E;background:#fff}}
.card img{{display:block;width:100%;height:100%;object-fit:cover}}
.chip{{background:#fff;border:4px solid #2F5D3A;border-radius:999px;padding:12px 28px;font-weight:800;font-size:38px;color:#2F5D3A}}
"""

def page(body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='hill'></div><div class='hill2'></div>{body}</body></html>"

def photo_scene(img, kicker, title, sub, decos):
    d = ''.join(f"<img class='deco' src='{il(n)}' style='{s}'>" for n, s in decos)
    return page(f"""{d}
<div class='col' style='top:150px;gap:26px;padding:0 80px'>
 <div class='pill' style='font-size:40px;padding:10px 34px'>{kicker}</div>
 <h1 style='font-size:120px'>{title}</h1>
 <div style='font-size:50px;font-weight:700;line-height:1.25;max-width:900px'>{sub}</div>
</div>
<div class='card' style='position:absolute;left:150px;top:730px;width:780px;height:780px;transform:rotate(-2deg)'><img src='{u(IMG/img)}'></div>
""")

SCENES = {
 's1': page(f"""
<img class='deco' src='{il('sun')}' style='top:120px;right:90px;width:240px'>
<img class='deco' src='{il('cloud')}' style='top:210px;left:70px;width:230px'>
<img class='deco' src='{il('butterfly')}' style='top:1180px;right:120px;width:190px;transform:rotate(12deg)'>
<img class='deco' src='{il('bee')}' style='top:1250px;left:130px;width:160px;transform:rotate(-10deg)'>
<img class='deco' src='{il('flower')}' style='bottom:250px;left:110px;width:200px'>
<img class='deco' src='{il('ankur')}' style='bottom:240px;right:130px;width:210px'>
<div class='col' style='top:620px;gap:40px'>
 <img src='{u(LOGO)}' style='width:860px'>
 <div class='sticker' style='font-size:54px;padding:16px 44px;transform:rotate(-2deg)'>Printable worksheets for kids 2–7</div>
</div>"""),
 's2': photo_scene('gg-prewriting-lines-listing-01-main-cover.png', 'NEW · FOR AGE 2', 'Ready, set,<br>trace!', 'Pre-Writing Lines tracing workbook',
       [('pencil', 'top:610px;right:60px;width:150px;transform:rotate(20deg)')]),
 's3': photo_scene('gg-prewriting-lines-listing-03-interior-preview.png', 'LOOK INSIDE', '50 fun<br>chapters', 'Standing, sleeping, zigzag, curvy lines &amp; spirals',
       [('bee', 'top:640px;left:40px;width:130px;transform:rotate(-12deg)')]),
 's4': photo_scene('gg-prewriting-lines-listing-05-activity-showcase.png', 'PLAY &amp; LEARN', 'Help them<br>find home!', 'Picture paths that feel like a game',
       [('frog', 'top:630px;right:50px;width:150px')]),
 's5': photo_scene('gg-prewriting-lines-listing-04-learning-benefits.png', 'SKILLS THAT GROW', 'Little hands,<br>big steps', 'Pencil control · hand-eye coordination · confidence',
       [('butterfly', 'top:640px;left:50px;width:140px;transform:rotate(-10deg)')]),
 's6': page(f"""
<img class='deco' src='{il('flower')}' style='bottom:300px;left:60px;width:150px'>
<img class='deco' src='{il('ankur')}' style='bottom:300px;right:60px;width:150px'>
<div class='col' style='top:140px;gap:30px;padding:0 80px'>
 <img src='{u(LOGO)}' style='width:620px'>
 <h1 style='font-size:110px'>Start tracing<br>today!</h1>
</div>
<div class='card' style='position:absolute;left:250px;top:640px;width:580px;height:580px;transform:rotate(-3deg)'><img src='{u(IMG/'gg-prewriting-lines-listing-07-complete-showcase.png')}'></div>
<div class='sticker' style='position:absolute;left:740px;top:540px;width:280px;height:280px;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(8deg)'>
 <div style='font-size:34px'>ONLY</div><div style='font-family:Baloo;font-size:120px;line-height:.9;color:#2F5D3A'>₹99</div><div style='font-size:36px;color:#4A4A4A;text-decoration:line-through'>₹299</div>
</div>
<div style='position:absolute;left:60px;right:60px;top:1250px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px'>
 <div class='chip'>53 pages</div><div class='chip'>A4 + US Letter</div><div class='chip'>Instant PDF</div>
</div>
<div class='pill' style='position:absolute;left:170px;width:740px;top:1370px;height:120px;display:flex;align-items:center;justify-content:center;font-size:60px;font-weight:800;box-shadow:0 10px 0 #1E3D26'>Shop now · link in bio</div>
"""),
}

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for k, html in SCENES.items():
        f = WORK / f'{k}.html'; f.write_text(html)
        pg.goto(f.as_uri()); pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f'{k}.png'))
        print(k)
    b.close()
