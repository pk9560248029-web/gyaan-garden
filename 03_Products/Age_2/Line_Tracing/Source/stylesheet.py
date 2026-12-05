"""Style sheet for the Gyaan Garden 'Garden Friends' illustration style (for approval)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import garden_friends as G

names = ["ankur", "bee", "flower", "sun", "cloud", "raindrop", "snail_with_shell", "fish", "car"]
cards = "".join(
    f'<div style="text-align:center"><svg viewBox="0 0 100 100" style="width:42mm;height:42mm">{G.render(n, 1.0, 50)}</svg>'
    f'<div style="font-weight:800;font-size:10pt;color:{B.DG}">{G.NAMES.get(n, n)}</div></div>' for n in names)
sw = "".join(f'<div style="text-align:center;font-size:8pt;color:{B.GREY}"><div style="width:16mm;height:16mm;border-radius:3mm;background:{c};border:0.3mm solid #ddd"></div>{l}</div>'
             for c, l in [(G.DG, "Deep Green<br>#2F5D3A"), (G.MU, "Mustard<br>#D9A441"), (G.CR, "Cream<br>#F5EFE0"),
                          (G.T["mustard_lt"], "Mustard tint"), (G.T["sage"], "Green tint"), (G.T["sage_lt"], "Green pale"), (G.T["water"], "Water tint")])
rules = "".join(f'<li style="margin:1.2mm 0"><b style="color:{B.DG}">{a}</b> {b}</li>' for a, b in [
    ("Seed &amp; leaf shapes.", "Bodies are seed shapes; wings, petals, fins and sun rays are leaves."),
    ("The sprout mark.", "Every friend carries a tiny two-leaf sprout: knowledge grows."),
    ("Offset print look.", "The colour sits a little down-right of the line, like a hand-pulled print."),
    ("Deep Green line.", "One line weight, round ends, never black."),
    ("Master palette only.", "Deep Green, Mustard, Cream and soft tints of them."),
    ("Gentle faces.", "Upright oval eyes with a shine, mustard cheeks, tiny smile.")])
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Gyaan Garden – Garden Friends illustration style</title>
<style>{B.css('a4')}</style></head><body><div class="page">
<div class="hdr"><div><div class="eyebrow">Gyaan Garden<i>•</i>Illustration style · draft for approval</div><h1>Garden Friends</h1></div>
<img src="file://{B.LOGO_COL}" style="width:40mm"></div><div class="rule"></div>
<div style="font-size:11pt;line-height:1.5"><ul style="padding-left:5mm">{rules}</ul></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 4mm;margin-top:3mm;margin-bottom:6mm">{cards}</div>
<div style="flex:1"></div>
<div style="display:flex;gap:4mm;justify-content:center">{sw}</div>
{B.footer(None)}</div></body></html>"""
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
hp = os.path.join(out, "stylesheet.html")
open(hp, "w").write(html)
B.to_pdf(hp, os.path.join(out, "gg-illustration-style-garden-friends-DRAFT.pdf"), "Gyaan Garden – Garden Friends illustration style", "Illustration style draft")
print("ok")
