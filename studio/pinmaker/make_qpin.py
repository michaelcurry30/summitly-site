#!/usr/bin/env python3
"""Quiet Progress style Pinterest pin, 1000x1500 PNG (glowing purple on deep indigo).

Usage: python3 studio/pinmaker/make_qpin.py spec.json out.png
spec: {"kicker":"BREAK BAD HABITS","title":"How to break a bad habit in 5 steps",
       "items":["Name the trigger", ...] (3-7),
       "product":"Break the Habit Tracker","price":"$2.99"}
No "free" anywhere (store has no free product).
"""
import json, sys, html, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1] / "kit" / "fonts"
spec = json.load(open(sys.argv[1]))
out = sys.argv[2]
items = spec["items"]
assert 3 <= len(items) <= 7
assert "free" not in json.dumps(spec).lower(), "no 'free' claims"
gap = {3: 44, 4: 36, 5: 28, 6: 20, 7: 14}[len(items)]
rows = "".join(
    f'<div class="r"><span class="n">{i+1}</span><span class="tx">{html.escape(t)}</span></div>'
    for i, t in enumerate(items))
page = f"""<html><head><meta charset="utf-8"><style>
@font-face{{font-family:HG;src:url(file://{ROOT}/hanken-grotesk-latin-600-normal.woff2)}}
@font-face{{font-family:PM;src:url(file://{ROOT}/ibm-plex-mono-latin-400-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1000px;height:1500px;font-family:HG;color:#f1ecff;overflow:hidden;
 background:radial-gradient(ellipse 80% 45% at 50% 30%,#4b3aa8 0%,#2a2170 45%,#130f33 80%,#0b0920 100%)}}
.k{{position:absolute;top:90px;left:0;right:0;text-align:center;font-family:PM;font-size:26px;letter-spacing:10px;color:#c9bcff;text-transform:uppercase}}
.t{{position:absolute;top:150px;left:80px;right:80px;text-align:center;font-size:76px;line-height:1.08;
 text-shadow:0 0 28px rgba(190,170,255,.55)}}
.ls{{position:absolute;left:110px;right:110px;top:400px;display:flex;flex-direction:column;gap:{gap}px}}
.st{{position:absolute;left:50%;transform:translateX(-50%);bottom:300px;display:flex;align-items:flex-end;gap:10px}}
.st i{{display:block;width:62px;border-radius:6px 6px 0 0;background:linear-gradient(#d9d0ff,#7c68e0);box-shadow:0 0 22px rgba(170,150,255,.65)}}
.fig{{position:absolute;bottom:0;width:22px;height:22px;border-radius:50%;background:#fff;box-shadow:0 0 16px 6px rgba(210,200,255,.9)}}
.gl{{position:absolute;left:80px;right:80px;bottom:299px;height:2px;background:rgba(210,200,255,.5);box-shadow:0 0 12px rgba(180,160,255,.7)}}
.r{{display:flex;align-items:center;gap:30px;font-size:42px}}
.n{{flex:none;width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;
 font-size:36px;color:#fff;background:rgba(160,140,255,.22);border:2px solid rgba(210,200,255,.85);
 box-shadow:0 0 18px rgba(170,150,255,.7),inset 0 0 12px rgba(200,185,255,.35)}}
.tx{{text-shadow:0 0 14px rgba(190,170,255,.35)}}
.ft{{position:absolute;left:70px;right:70px;bottom:70px;padding:34px 40px;border-radius:30px;text-align:center;
 background:rgba(120,100,230,.16);border:1.5px solid rgba(200,185,255,.45);box-shadow:0 0 40px rgba(120,100,255,.25)}}
.ft .a{{font-size:38px}} .ft .b{{font-family:PM;font-size:24px;color:#c9bcff;margin-top:14px;letter-spacing:1px}}
.wm{{position:absolute;bottom:30px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:4px;color:rgba(200,190,255,.55)}}
</style></head><body>
<div class="k">{html.escape(spec.get('kicker','HABITS'))}</div>
<div class="t">{html.escape(spec['title'])}</div>
<div class="ls">{rows}</div>
<div class="gl"></div><div class="st">{''.join(f'<i style="height:{14+i*16}px"></i>' for i in range(7))}<span class="fig" style="left:{6*72+20}px;bottom:{14+6*16+8}px"></span></div>
<div class="ft"><div class="a">📒 {html.escape(spec['product'])} · {html.escape(spec['price'])}</div>
<div class="b">digital planner for iPad · changinghabits4good.gumroad.com</div></div>
<div class="wm">QUIET PROGRESS</div>
</body></html>"""
tmp = pathlib.Path(out).with_suffix(".html")
tmp.write_text(page)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1000, "height": 1500})
    pg.goto(f"file://{tmp.resolve()}")
    pg.wait_for_timeout(700)
    pg.evaluate("""()=>{const t=document.querySelector('.t').getBoundingClientRect();document.querySelector('.ls').style.top=(t.bottom+90)+'px'}""")
    pg.screenshot(path=out)
    b.close()
tmp.unlink()
print("wrote", out)
