#!/usr/bin/env python3
# Buyers carousels (4 Dec.), 3:4 portrait 1080 x 1440: the 4:3 landscape was too wide on his phone; 3:4 is the tallest
# ratio Instagram accepts for a carousel posted from the app, and the shape of the profile grid.
# Five carousels, each with its own angle (rule of 2 Dec.: every piece must bring something new):
#   acheteurs   = the validated Motion Pro v7 story ("Pas besoin de commander en Chine, à Dubaï ou en Tanzanie…")
#   boutiques   = meet some real shops of Lubumbashi, one per slide
#   tenue       = a full outfit, one item per slide, from the shops of Lubumbashi
#   fierte      = the film « fierté » text (wording of 28 Nov.), flag colours on the last slide only
#   mode-emploi = how to find an item in the app, one gesture per slide, on the real screens
# Same look as Motion Pro: light page, Poppins 700, one key word in a blue box or in blue serif italic, real
# products cut out, real shop logos, the validated 3D phone (phone3d.py). No small cards, no bullets, no page counter.
# usage: python3 build_carrousel_acheteurs.py <out dir> [name]   then   DSF=2 node shot_carrousel.cjs <out dir>/index.html <dir> <prefix>
import os, shutil, sys
TOOLS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TOOLS)
from phone3d import phone_css, phone_html
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
SRC = f"{SP}/hf/videos/pitup-pro2/assets"       # rb3.png there has no brand logo (inpainted 4 Dec.)
FLY = f"{SP}/hf/videos/pitup-saas7/assets/fly"  # only the items without a visible big-brand logo are used
OUT = sys.argv[1]; NAME = sys.argv[2] if len(sys.argv) > 2 else "acheteurs"; A = f"{OUT}/assets"
if not os.path.exists(A): shutil.copytree(SRC, A, ignore=shutil.ignore_patterns("*.wav", "gsap*"))
for f in ("cuir", "g_halfzip", "g_penny", "g_teesg"):
    if not os.path.exists(f"{A}/prod/{f}.png"): shutil.copy(f"{FLY}/{f}.png", f"{A}/prod/")
if not os.path.exists(f"{A}/fonts/instrument-serif-italic.woff2"):
    shutil.copy(f"{SP}/hf/videos/pitup-saas7/assets/fonts/instrument-serif-italic.woff2", f"{A}/fonts/")

HD = ('<div class="hd"><img class="ic" src="assets/icon_blue.png"><img class="wd" src="assets/logo_word_navy.png"></div>'
      '<div class="hd2">Lubumbashi</div>')   # "+100 boutiques" stays for the sellers' message
NEXT = '<div class="nx"><i></i></div>'
def strike(w): return f'<span class="k">{w}</span>'
def BX(w): return f'<span class="bx">{w}</span>'
def SE(w): return f'<span class="se">{w}</span>'
def phone(img, cls=""): return f'<div class="R side"><div class="ph {cls}">{phone_html(f"<img class=\'scr3\' src=\'assets/app/{img}\'>")}</div></div>'
def prod(img, h=600): return f'<div class="R"><img class="pr" style="height:{min(h, 520)}px" src="assets/prod/{img}"></div>'
def logos(ks): return '<div class="R lg">' + "".join(f'<img src="assets/logo/w{k:02d}.jpg">' for k in ks) + '</div>'
def left(h, sh="", cls="L"): return f'<div class="{cls}"><h1>{h}</h1>' + (f'<p class="sh">{sh}</p>' if sh else "") + '</div>'
def cover(h, sh=""): return left(h, sh, "L big")
def shop(k, name, sh): return left(name, sh) + f'<div class="R"><img class="shl" src="assets/logo/w{k:02d}.jpg"></div>'
ICON = '<div class="R"><img class="bigic" src="assets/icon_blue.png"></div>'
def end(tag="le commerce,<br>" + SE("simplement."), flag=False):
    return ('<div class="end"><div class="lk"><img class="ic" src="assets/icon_blue.png"><img class="wm" src="assets/logo_word_navy.png"></div>'
            f'<h1 class="tg">{tag}</h1>' + ('<div class="flag"><i></i><i></i><i></i></div>' if flag else "") +
            '<p class="cta">Télécharge l’appli</p><div class="bd"><img src="assets/appstore.svg"><img src="assets/Google_Play_Store_badge_EN.svg"></div></div>')

C = {}
C["acheteurs"] = [
    cover(f'Pas besoin<br>de commander<br>en {strike("Chine,")}<br>à {strike("Dubaï")}<br>ou en {strike("Tanzanie.")}'),
    left(f'Ce que<br>tu cherches<br>est déjà à<br>{BX("Lubumbashi.")}') + logos([0, 3, 4, 5, 11]),
    left("Des<br>chaussures,", "chez <b>Soulier d’or</b>,<br>à Lubumbashi.") + prod("weston3.png", 640),
    left("des maillots,", "chez <b>MekorStore</b>,<br>à Lubumbashi.") + prod("rdc.png"),
    left("des parfums,", "chez <b>Natty boutique</b>,<br>à Lubumbashi.") + prod("kayali.png", 560),
    left("des lunettes.", "chez <b>KY SHOP Accessories</b>,<br>à Lubumbashi.") + prod("rb3.png", 330),
    left(f'Tout ça,<br>tu le trouves<br>dans les {BX("boutiques")}<br>{SE("d’ici.")}') + phone("market.jpg"),
    left(f'Aujourd’hui,<br>ces boutiques<br>sont sur une {BX("appli")}', f'créée par des jeunes {SE("lushois.")}') + ICON,
    left(f'Tu commandes<br>chez elles,<br>et nous te {SE("livrons.")}', "Tu paies à la livraison.") + phone("rdc.jpg"),
    left(f'Chaque {BX("commande")}<br>fait grandir<br>une boutique<br>de chez {SE("nous.")}') +
    '<div class="R gr"><svg width="640" height="760" viewBox="0 0 640 760"><path d="M20 740 C 200 735, 330 715, 430 640 S 600 400, 620 60" fill="none" stroke="#1f88c9" stroke-width="10" stroke-linecap="round"/></svg>'
    '<div class="lo"><img src="assets/logo/w12.jpg"></div><b>MekorStore</b></div>',
    end()]
# shop facts come from their own logos or from products already shown with their shop (nothing invented)
C["boutiques"] = [
    cover(f'Des boutiques<br>d’ici que tu<br>ne connais<br>{BX("pas encore.")}'),
    shop(12, "MekorStore", "Les maillots,<br>dont celui du " + SE("Congo.")),
    shop(9, "Hussein<br>Fashion", "La boutique " + SE("pour hommes.")),
    shop(1, "MaLingerie", "La lingerie, " + SE("à Lubumbashi.")),
    shop(11, "KY SHOP<br>Accessories", "Les accessoires,<br>comme les " + SE("lunettes.")),
    shop(6, "Magloire<br>Boutique", "« L’élégance " + SE("du succès. »")),
    left(f'Elles sont<br>toutes sur<br>la même {BX("appli.")}', "Chaque boutique a sa page,<br>avec ses articles.") + phone("mekor.jpg"),
    end()]
C["tenue"] = [
    cover(f'Une tenue<br>complète, sans<br>sortir de<br>{BX("Lubumbashi.")}'),
    left("Le t-shirt.") + prod("g_teesg.png", 600),
    left("Le pull<br>demi-zip.") + prod("g_halfzip.png", 640),
    left("La veste<br>en cuir.") + prod("cuir.png", 620),
    left("Les<br>mocassins.") + prod("g_penny.png", 480),
    left("Les lunettes.", "chez <b>KY SHOP Accessories</b>.") + prod("rb3.png", 330),
    left("Le parfum.", "chez <b>Natty boutique</b>.") + prod("kayali.png", 560),
    left(f'Tout vient<br>des {BX("boutiques")}<br>{SE("d’ici.")}', "Tu les trouves sur l’appli.") + phone("market.jpg"),
    end()]
C["fierte"] = [
    cover(f'On dit souvent<br>que la<br>technologie,<br>ça vient<br>{SE("d’ailleurs.")}'),
    left(f'Et pourtant,<br>à {BX("Lubumbashi,")}<br>des jeunes Lushois<br>l’ont créée.') + ICON,
    left('Des<br>développeurs,<br>des passionnés<br>de marketing…', f'qui croient en {SE("leur ville.")}') + '<div class="R"><img class="wmb" src="assets/logo_word_navy.png"></div>',
    left(f'Les boutiques<br>de ta ville,<br>dans ton {BX("téléphone.")}') + phone("market.jpg"),
    left(f'Chaque {BX("commande")}<br>fait grandir<br>une boutique<br>{SE("d’ici.")}') + logos([0, 3, 4, 5, 13]),
    end(f'Fièrement {SE("lushois.")}<br>Fièrement {SE("congolais.")}', flag=True)]
C["mode-emploi"] = [
    cover(f'Trouver<br>un article<br>sans faire<br>{BX("le tour")} de<br>Lubumbashi.'),
    left(f'Ouvre<br>le {BX("Marché.")}', "Toutes les boutiques<br>au même endroit.") + phone("market.jpg"),
    left(f'Entre dans<br>une {BX("boutique.")}', "Sa page, ses articles,<br>ses photos.") + phone("mekor.jpg", "b"),
    left(f'Choisis ton<br>{BX("article.")}', "Ici, le maillot du Congo,<br>chez <b>MekorStore</b>.") + phone("rdc.jpg"),
    cover(f'Appuie sur<br>« Acheter<br>maintenant ».', f'Et la boutique reçoit ta {SE("commande.")}'),
    end()]

S = C[NAME]
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#999;font-family:P,sans-serif;color:#0d1b2a}}
.s{{width:1080px;height:1440px;position:relative;overflow:hidden;margin:0 0 20px;
  background:radial-gradient(120% 80% at 90% 0%,#ffffff 0%,#f6f5f2 45%,#eeece7 100%)}}
.hd{{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:14px}} .hd .ic{{height:56px}} .hd .wd{{height:34px;margin-top:6px}}
.hd2{{position:absolute;right:80px;top:88px;font:600 26px P;color:#8a8f96}}
.L{{position:absolute;left:80px;right:80px;top:180px;height:580px;display:flex;flex-direction:column;justify-content:flex-end}}
.s:has(.side) .L{{top:170px;height:560px}}
h1{{font-weight:700;font-size:89px;line-height:1.1;letter-spacing:-.035em}}
.sh{{font:600 34px P;color:#8a8f96;margin-top:40px;line-height:1.4}} .sh b{{color:#0d1b2a;font-weight:700}}
.bx{{background:#1f88c9;color:#fff;padding:0 .14em .04em;border-radius:.14em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.se{{font-family:S;font-style:italic;font-weight:400;color:#1f88c9;letter-spacing:-.01em;font-size:1.12em}}
.k{{position:relative;color:#8a8f96}} .k:after{{content:"";position:absolute;left:-.04em;right:-.04em;top:.56em;height:.09em;background:#0d1b2a;border-radius:.05em}}
.R{{position:absolute;left:60px;right:60px;top:800px;bottom:130px;display:flex;align-items:center;justify-content:center}}
.pr{{max-width:880px;object-fit:contain;filter:drop-shadow(0 40px 40px rgba(13,27,42,.16))}}
.big{{top:0;bottom:0;height:auto;justify-content:center}} .big h1{{font-size:110px;line-height:1.06}}
.R.side{{top:790px;bottom:auto;height:960px;align-items:flex-start}} .R.side .ph{{transform:none}}   /* the phone rises from the bottom edge, cut by it */
.bigic{{height:420px;transform:rotate(-8deg);filter:drop-shadow(0 40px 50px rgba(13,27,42,.22))}}
.wmb{{width:520px}}
.shl{{width:440px;height:440px;border-radius:90px;object-fit:cover;box-shadow:0 34px 70px rgba(13,27,42,.18)}}
.lg{{flex-wrap:wrap;gap:34px;align-content:center;padding:0 40px}}
.lg img{{width:170px;height:170px;border-radius:44px;object-fit:cover;box-shadow:0 22px 44px rgba(13,27,42,.14)}}
.ph{{perspective:2600px;transform:scale(.92)}} .ph .p3{{transform:rotateY(-16deg) rotateX(6deg) rotateZ(-2deg)}}
.ph.b .p3{{transform:rotateY(14deg) rotateX(5deg) rotateZ(2deg)}}
.p3 img.scr3{{object-fit:cover;object-position:top}}
{phone_css()}
.gr svg{{position:absolute;left:50%;bottom:0;height:480px;width:auto;transform:translateX(-50%)}}
.gr .lo{{position:relative;width:260px;height:260px;border-radius:50%;overflow:hidden;box-shadow:0 24px 48px rgba(13,27,42,.16);margin-top:-60px}}
.gr .lo img{{width:100%;height:100%;object-fit:cover}} .gr b{{display:none}}   /* the logo already reads MekorStore; the label crossed the line */
.nx{{position:absolute;right:80px;bottom:70px;width:90px;height:4px;background:#1f88c9}}
.nx i{{position:absolute;right:-2px;top:-10px;width:22px;height:22px;border-right:4px solid #1f88c9;border-top:4px solid #1f88c9;transform:rotate(45deg)}}
.end{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.end .lk{{display:flex;align-items:center;gap:30px}} .end .lk .ic{{height:180px}} .end .lk .wm{{height:106px;margin-top:12px}}
.end .tg{{text-align:center;margin-top:50px}} .end .cta{{font:600 34px P;color:#8a8f96;margin:60px 0 22px}}
.end .bd img{{height:96px;margin:0 14px}}
.flag{{display:flex;width:240px;height:8px;margin-top:40px;border-radius:4px;overflow:hidden}} .flag i{{flex:1}}
.flag i:nth-child(1){{background:#007fff}} .flag i:nth-child(2){{background:#f7d618}} .flag i:nth-child(3){{background:#ce1021}}
</style></head><body>
{"".join(f'<section class="s" id="s{i}">' + (HD + x + NEXT if i < len(S) - 1 else x) + '</section>' for i, x in enumerate(S))}
</body></html>'''
open(f"{OUT}/index.html", "w").write(html)
print(NAME, len(S), "slides ->", OUT)
