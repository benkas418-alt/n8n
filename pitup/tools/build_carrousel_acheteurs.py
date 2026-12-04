#!/usr/bin/env python3
# Buyers carousel (4 Dec.), 4:3 landscape 1440 x 1080 (the format the founder asked for in November).
# Same story as the validated Motion Pro v7: "Pas besoin de commander en Chine, à Dubaï ou en Tanzanie…".
# Same look: light page, Poppins 700, one key word in a blue box or in blue serif italic, real products cut out,
# real shop logos, the validated 3D phone (phone3d.py). One idea per slide; no small cards, no bullets, no page counter.
# usage: python3 build_carrousel_acheteurs.py <out dir>   then   node shot_carrousel.cjs <out dir>/index.html <out dir>/png
import os, shutil, sys
TOOLS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TOOLS)
from phone3d import phone_css, phone_html
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
SRC = f"{SP}/hf/videos/pitup-pro2/assets"       # rb3.png there has no brand logo (inpainted 4 Dec.)
OUT = sys.argv[1]; A = f"{OUT}/assets"
if not os.path.exists(A): shutil.copytree(SRC, A, ignore=shutil.ignore_patterns("*.wav", "gsap*"))
for f in ("instrument-serif-italic.woff2",):
    if not os.path.exists(f"{A}/fonts/{f}"): shutil.copy(f"{SP}/hf/videos/pitup-saas7/assets/fonts/{f}", f"{A}/fonts/")

def strike(w): return f'<span class="k">{w}</span>'
def phone(img, cls=""): return f'<div class="ph {cls}">{phone_html(f"<img class=\'scr3\' src=\'assets/app/{img}\'>")}</div>'
HD = ('<div class="hd"><img class="ic" src="assets/icon_blue.png"><img class="wd" src="assets/logo_word_navy.png"></div>'
      '<div class="hd2">Lubumbashi</div>')   # "+100 boutiques" is kept for the sellers' message
NEXT = '<div class="nx"><i></i></div>'
PROD = [("Des chaussures,", "weston3.png", "Soulier d’or", 640), ("des maillots,", "rdc.png", "MekorStore", 600),
        ("des parfums,", "kayali.png", "Natty boutique", 560), ("des lunettes.", "rb3.png", "KY SHOP Accessories", 420)]
LOGOS = [0, 3, 4, 5, 11]

S = []
S.append(f'''<div class="L big"><h1>Pas besoin de commander<br>en {strike("Chine,")} à {strike("Dubaï")}<br>ou en {strike("Tanzanie.")}</h1></div>{NEXT}''')   # cover: text alone, the shoe comes on slide 3
S.append(f'''<div class="L"><h1>Ce que<br>tu cherches<br>est déjà à<br><span class="bx">Lubumbashi.</span></h1></div>
<div class="R lg">{"".join(f'<img src="assets/logo/w{k:02d}.jpg">' for k in LOGOS)}</div>{NEXT}''')
for t, img, shop, h in PROD:
    S.append(f'''<div class="L"><h1>{t}</h1><p class="sh">chez <b>{shop}</b>,<br>à Lubumbashi.</p></div>
<div class="R"><img class="pr" style="height:{h}px" src="assets/prod/{img}"></div>{NEXT}''')
S.append(f'''<div class="L"><h1>Tout ça,<br>tu le trouves<br>dans les <span class="bx">boutiques</span><br><span class="se">d’ici.</span></h1></div>
<div class="R">{phone("market.jpg")}</div>{NEXT}''')
S.append(f'''<div class="L"><h1>Aujourd’hui,<br>ces boutiques<br>sont sur une <span class="bx">appli</span></h1><p class="sh">créée par des jeunes <span class="se">lushois.</span></p></div>
<div class="R"><img class="bigic" src="assets/icon_blue.png"></div>{NEXT}''')
S.append(f'''<div class="L"><h1>Tu commandes<br>chez elles,<br>et nous te <span class="se">livrons.</span></h1><p class="sh">Tu paies à la livraison.</p></div>
<div class="R">{phone("rdc.jpg")}</div>{NEXT}''')
S.append(f'''<div class="L"><h1>Chaque <span class="bx">commande</span><br>fait grandir<br>une boutique<br>de chez <span class="se">nous.</span></h1></div>
<div class="R gr"><svg width="640" height="760" viewBox="0 0 640 760"><path d="M20 740 C 200 735, 330 715, 430 640 S 600 400, 620 60" fill="none" stroke="#1f88c9" stroke-width="10" stroke-linecap="round"/></svg>
<div class="lo"><img src="assets/logo/w12.jpg"></div><b>MekorStore</b></div>{NEXT}''')
S.append('''<div class="end"><div class="lk"><img class="ic" src="assets/icon_blue.png"><img class="wm" src="assets/logo_word_navy.png"></div>
<h1 class="tg">le commerce,<br><span class="se">simplement.</span></h1>
<p class="cta">Télécharge l’appli</p><div class="bd"><img src="assets/appstore.svg"><img src="assets/Google_Play_Store_badge_EN.svg"></div></div>''')

html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#999;font-family:P,sans-serif;color:#0d1b2a}}
.s{{width:1440px;height:1080px;position:relative;overflow:hidden;margin:0 0 20px;
  background:radial-gradient(120% 80% at 90% 0%,#ffffff 0%,#f6f5f2 45%,#eeece7 100%)}}
.hd{{position:absolute;left:96px;top:72px;display:flex;align-items:center;gap:14px}} .hd .ic{{height:56px}} .hd .wd{{height:34px;margin-top:6px}}
.hd2{{position:absolute;right:96px;top:88px;font:600 26px P;color:#8a8f96}}
.L{{position:absolute;left:96px;top:0;bottom:0;width:700px;display:flex;flex-direction:column;justify-content:center;padding-top:40px}}
h1{{font-weight:700;font-size:89px;line-height:1.1;letter-spacing:-.035em}}
.sh{{font:600 34px P;color:#8a8f96;margin-top:40px;line-height:1.4}} .sh b{{color:#0d1b2a;font-weight:700}}
.bx{{background:#1f88c9;color:#fff;padding:0 .14em .04em;border-radius:.14em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.se{{font-family:S;font-style:italic;font-weight:400;color:#1f88c9;letter-spacing:-.01em;font-size:1.12em}}
.k{{position:relative;color:#8a8f96}} .k:after{{content:"";position:absolute;left:-.04em;right:-.04em;top:.56em;height:.09em;background:#0d1b2a;border-radius:.05em}}
.R{{position:absolute;left:760px;right:60px;top:150px;bottom:60px;display:flex;align-items:center;justify-content:center}}
.pr{{max-width:600px;object-fit:contain;filter:drop-shadow(0 40px 40px rgba(13,27,42,.16))}}
.big{{width:1260px}} .big h1{{font-size:118px;line-height:1.08}}
.bigic{{height:420px;transform:rotate(-8deg);filter:drop-shadow(0 40px 50px rgba(13,27,42,.22))}}
.lg{{flex-wrap:wrap;gap:34px;align-content:center;padding:0 40px}}
.lg img{{width:170px;height:170px;border-radius:44px;object-fit:cover;box-shadow:0 22px 44px rgba(13,27,42,.14)}}
.ph{{perspective:2600px;transform:scale(.92)}} .ph .p3{{transform:rotateY(-16deg) rotateX(6deg) rotateZ(-2deg)}}
.ph.b .p3{{transform:rotateY(14deg) rotateX(5deg) rotateZ(2deg)}}
.p3 img.scr3{{object-fit:cover;object-position:top}}
{phone_css()}
.gr{{position:absolute}} .gr svg{{position:absolute;left:0;bottom:0}}
.gr .lo{{position:relative;width:260px;height:260px;border-radius:50%;overflow:hidden;box-shadow:0 24px 48px rgba(13,27,42,.16);margin-top:-60px}}
.gr .lo img{{width:100%;height:100%;object-fit:cover}} .gr b{{position:absolute;top:calc(50% + 120px);font:700 55px P}}
.nx{{position:absolute;right:96px;bottom:70px;width:90px;height:4px;background:#1f88c9}}
.nx i{{position:absolute;right:-2px;top:-10px;width:22px;height:22px;border-right:4px solid #1f88c9;border-top:4px solid #1f88c9;transform:rotate(45deg)}}
.end{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.end .lk{{display:flex;align-items:center;gap:30px}} .end .lk .ic{{height:180px}} .end .lk .wm{{height:106px;margin-top:12px}}
.end .tg{{text-align:center;margin-top:50px}} .end .cta{{font:600 34px P;color:#8a8f96;margin:60px 0 22px}}
.end .bd img{{height:96px;margin:0 14px}}
</style></head><body>
{"".join(f'<section class="s" id="s{i}">{HD if i < len(S) - 1 else ""}{x}</section>' for i, x in enumerate(S))}
</body></html>'''
open(f"{OUT}/index.html", "w").write(html)
print(len(S), "slides ->", OUT)
