#!/usr/bin/env python3
# PitUp motion "pro" v3 (4 Dec.): v1 without the small cards. Founder: "tu utilises un point bleu, tu les mets dans une petite carte ... ce côté générique IA".
# Products come one at a time, large and cut out; the shop grows instead of stacking notifications; no pill, no delivery card.
# Based on v1 (4 Dec.). After Motion 3D v2 the founder: "un autre style de motion avec la même voix ... Pas 3D à fond ... Un motion juste pro."
# Track C of the menu (pistes-video.md, "mot par mot"), in a sober version: a light page, the charter type (Poppins + serif italic),
# each word comes in when the voice says it, one key word per line in a blue box or in blue serif italic, real products, real shop
# logos and real app screens. The only 3D is the validated phone of build_launch3.py (phone3d.py), slightly turned, no room around it.
# Sound: the v9 voice, the instrumental of "LINKEDIN" (vocals removed with demucs), its drop on "Aujourd'hui", 2 Mixkit sounds
# (the tap, "Commande envoyée").
# usage: python3 build_pro1.py <voice.json>   (NOSOUND=1: picture only; then livrer.sh)
import glob, json, os, re, shutil, subprocess, sys
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
HOOK = os.environ.get("HOOK", "")   # 4 Dec.: "" = v3 opening; "A" (Dubaï) or "B" (the market), the two new hooks
P = f"{SP}/hf/videos/pitup-pro2" + (f"-{HOOK.lower()}" if HOOK else ""); A = f"{P}/assets"; TOOLS = os.path.dirname(os.path.abspath(__file__))
S7 = f"{SP}/hf/videos/pitup-saas7/assets"; M3 = f"{SP}/hf/videos/pitup-motion3d2/assets"; SFX = f"{SP}/sfx"
sys.path.insert(0, TOOLS); from phone3d import phone_css, phone_html
V = json.load(open(sys.argv[1]))
st = lambda i, j: round(V[i]["w"][j][1], 3)
end = lambda i: round(V[i]["w"][-1][2], 3)
D = round(end(5) + 3.2, 2)
BR = len(V) > 6   # 4 Dec.: line 6 is the bridge "Tout ça, tu le trouves dans les boutiques d'ici." said between the products and "Aujourd'hui"

# ---- the captions: (display word, voice line, voice word index, style). Style: "" plain, "box" blue box, "ser" blue serif italic.
def L(*words): return list(words)
CAPS = [] + {
    "": [dict(id="A", top=300, out=st(1, 0) - .3, lines=[
        L(("À", 0, 0, ""), ("Lubumbashi,", 0, 1, "box")),
        L(("tout", 0, 2, ""), ("ce", 0, 3, ""), ("que", 0, 4, ""), ("tu", 0, 5, "")),
        L(("cherches,", 0, 6, "")),
        L(("tu", 0, 7, ""), ("le", 0, 8, ""), ("trouves", 0, 9, ""), ("dans", 0, 10, "")),
        L(("une", 0, 11, ""), ("boutique", 0, 12, ""), ("d’ici.", 0, 13, "ser"))])],
    # "Dubaï" is struck out, then "Lubumbashi" comes in its blue box
    "A": [dict(id="A1", top=300, out=st(0, 13) - .3, lines=[
        L(("Pas", 0, 0, ""), ("besoin", 0, 1, "")), L(("de", 0, 2, ""), ("commander", 0, 3, "")),
        L(("à", 0, 4, ""), ("Dubaï.", 0, 5, "strk"))]),
          dict(id="A2", top=720, out=st(1, 0) - .3, lines=[
        L(("Ce", 0, 6, ""), ("que", 0, 7, ""), ("tu", 0, 8, ""), ("cherches", 0, 9, "")),
        L(("est", 0, 10, ""), ("déjà", 0, 11, ""), ("à", 0, 12, "")), L(("Lubumbashi.", 0, 13, "box"))])],
    # 4 Dec., founder: "parle aussi de Chine, de Tanzanie": the three places are struck out one by one
    "C": [dict(id="A1", top=300, out=st(0, 18) - .3, lines=[
        L(("Pas", 0, 0, ""), ("besoin", 0, 1, "")), L(("de", 0, 2, ""), ("commander", 0, 3, "")),
        L(("en", 0, 4, ""), ("Chine,", 0, 5, "strk"), ("à", 0, 6, ""), ("Dubaï", 0, 7, "strk")),
        L(("ou", 0, 8, ""), ("en", 0, 9, ""), ("Tanzanie.", 0, 10, "strk"))]),
          dict(id="A2", top=820, out=st(1, 0) - .3, lines=[
        L(("Ce", 0, 11, ""), ("que", 0, 12, ""), ("tu", 0, 13, ""), ("cherches", 0, 14, "")),
        L(("est", 0, 15, ""), ("déjà", 0, 16, ""), ("à", 0, 17, "")), L(("Lubumbashi.", 0, 18, "box"))])],
    # the shoe comes in large on "ta paire" and stays for "des chaussures"
    "B": [dict(id="A1", top=300, out=st(0, 10) - .25, lines=[
        L(("Tu", 0, 0, ""), ("as", 0, 1, ""), ("fait", 0, 2, "")), L(("tout", 0, 3, ""), ("le", 0, 4, ""), ("marché", 0, 5, "")),
        L(("sans", 0, 6, ""), ("trouver", 0, 7, "")), L(("ta", 0, 8, ""), ("paire.", 0, 9, "ser"))]),
          dict(id="A2", top=300, out=st(1, 0) - .3, lines=[
        L(("Elle", 0, 10, ""), ("était", 0, 11, ""), ("dans", 0, 12, "")),
        L(("une", 0, 13, ""), ("boutique", 0, 14, ""), ("d’ici.", 0, 15, "ser"))])],
}[HOOK] + [
    dict(id="B", top=300, out=(st(6, 0) if BR else st(2, 0)) - .25, lines=[
        L(("des", 1, 0, ""), ("chaussures,", 1, 1, "")), L(("des", 1, 2, ""), ("maillots,", 1, 3, "")),
        L(("des", 1, 4, ""), ("parfums,", 1, 5, "")), L(("des", 1, 6, ""), ("lunettes.", 1, 7, ""))]),
    dict(id="C1", top=250, out=st(2, 8) - .25, lines=[
        L(("Aujourd’hui,", 2, 0, "")), L(("ces", 2, 2, ""), ("boutiques", 2, 3, ""), ("sont", 2, 4, "")),
        L(("sur", 2, 5, ""), ("une", 2, 6, ""), ("appli", 2, 7, "box"))]),
    dict(id="C2", top=250, out=st(3, 0) - .25, lines=[
        L(("créée", 2, 8, ""), ("par", 2, 9, ""), ("des", 2, 10, "")), L(("jeunes", 2, 11, ""), ("lushois.", 2, 12, "ser"))]),
    dict(id="D", top=250, out=st(4, 0) - .3, lines=[
        L(("Tu", 3, 0, ""), ("commandes", 3, 1, ""), ("chez", 3, 2, ""), ("elle,", 3, 3, "")),
        L(("et", 3, 4, ""), ("nous", 3, 5, ""), ("te", 3, 6, ""), ("livrons.", 3, 7, "ser"))]),
    dict(id="E", top=300, out=st(5, 0) - .3, lines=[
        L(("Chaque", 4, 0, ""), ("commande", 4, 1, "box")), L(("fait", 4, 2, ""), ("grandir", 4, 3, "")),
        L(("une", 4, 4, ""), ("boutique", 4, 5, "")), L(("de", 4, 6, ""), ("chez", 4, 7, ""), ("nous.", 4, 8, "ser"))]),
    dict(id="F", top=300, out=D + 1, cls=" ctr", lines=[L(("Télécharge", 5, 0, ""), ("l’appli,", 5, 1, ""))]),
]
# founder: "il manque un pont" between the new hook and "Aujourd'hui, ces boutiques…"
if BR: CAPS.insert(next(i for i, c in enumerate(CAPS) if c["id"] == "B") + 1, dict(id="P", top=300, out=st(2, 0) - .25, lines=[
    L(("Tout", 6, 0, ""), ("ça,", 6, 1, ""), ("tu", 6, 2, "")), L(("le", 6, 3, ""), ("trouves", 6, 4, ""), ("dans", 6, 5, "")),
    L(("les", 6, 6, ""), ("boutiques", 6, 7, "box")), L(("d’ici.", 6, 8, "ser"))]))
for c in CAPS:
    for ln in c["lines"]:
        for k, (txt, li, wi, sty) in enumerate(ln): ln[k] = dict(t=txt, at=st(li, wi), s=sty)

T = dict(a=st(0, 0), ici=st(0, {"": 13, "A": 13, "B": 15, "C": 18}[HOOK]), b=st(1, 0), cat=[st(1, j) for j in (1, 3, 5, 7)], c=st(2, 0), appli=st(2, 7), lush=st(2, 12),
         d=st(3, 0), cmd=st(3, 1), tap=round(st(3, 1) + .3, 3), sheet=round(st(3, 1) + .75, 3), nous=st(3, 5), e=st(4, 0),
         ecmd=st(4, 1), gran=st(4, 3), f=st(5, 0), pit=st(5, 3), com=st(5, 6), simp=st(5, 7), fend=end(5), D=D)
CAT = [["Chaussures", "prod/weston3.png", "Soulier d’or"], ["Maillots", "prod/rdc.png", "MekorStore"],
       ["Parfums", "prod/kayali.png", "Natty boutique"], ["Lunettes", "prod/rb3.png", "KY SHOP Accessories"]]
ROW = [0, 3, 4, 5, 11]          # 5 real shop logos (pi-tup.com, Lubumbashi) under "une boutique d'ici"
T["rowout"] = (st(2, 0) if BR else st(1, 0)) - .3
if BR: T["ici"] = st(6, 7); T["pc3out"] = st(6, 0) - .3   # the shop logos come with the bridge, not with the hook
if HOOK == "B": ROW = []; T["cat"][0] = st(0, 8)   # the shoe takes their place, from "ta paire"

# ---- assets
os.makedirs(f"{A}/fonts", exist_ok=True)
for f in ("poppins-500.woff2", "poppins-600.woff2", "poppins-700.woff2", "instrument-serif-italic.woff2"): shutil.copy(f"{S7}/fonts/{f}", f"{A}/fonts/")
for f in ("gsap.min.js", "icon_blue.png", "logo_word_navy.png", "appstore.svg", "Google_Play_Store_badge_EN.svg"): shutil.copy(f"{S7}/{f}", f"{A}/")
for d, src in (("prod", f"{SP}/hf/videos/pitup-pro2/assets" if HOOK else S7), ("app", S7), ("logo", M3)):   # pitup-pro2 holds rb3.png without its logo
    if not os.path.exists(f"{A}/{d}"): shutil.copytree(f"{src}/{d}", f"{A}/{d}")

def word(w):
    cls = {"box": "w box", "ser": "w ser", "strk": "w strk"}.get(w["s"], "w")
    bx = '<span class="bx"></span>' if w["s"] == "box" else '<span class="sk"></span>' if w["s"] == "strk" else ""
    return f'<span class="{cls}" data-at="{w["at"]}">{bx}<span class="i">{w["t"]}</span></span>'
caps = "".join(f'<div class="cap{c.get("cls", "")}" id="cap{c["id"]}" data-out="{c["out"]}" style="top:{c["top"]}px">' +
               "".join('<div class="ln">' + " ".join(word(w) for w in ln) + "</div>" for ln in c["lines"]) + "</div>" for c in CAPS)
cards = "".join(f'<div class="pc" id="pc{i}"><img src="assets/{c[1]}"><div class="pn">{c[2]}</div></div>'
                for i, c in enumerate(CAT))
row = "".join(f'<div class="lg"><img src="assets/logo/w{k:02d}.jpg"></div>' for k in ROW)

html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-500.woff2);font-weight:500}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:P,sans-serif;color:#0d1b2a;
  background:radial-gradient(120% 60% at 85% 0%,#ffffff 0%,#f6f5f2 45%,#eeece7 100%)}}
#hd{{position:absolute;left:88px;top:96px;display:flex;align-items:center;gap:16px}} #hd .ic{{height:64px}} #hd .wd{{height:40px;margin-top:6px}}
#hd2{{position:absolute;right:88px;top:116px;font:600 30px P;color:#8a8f96}}
.cap{{position:absolute;left:88px;width:904px}}
.ln{{font-weight:700;font-size:89px;line-height:1.12;letter-spacing:-.035em;white-space:nowrap}}
.w{{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .02em .08em;margin-bottom:-.08em}}
.w .i{{display:inline-block;transform:translateY(140%)}}
.w.box{{position:relative;padding:0 .14em .08em}} .w.box .i{{color:#fff;position:relative;z-index:1}}
.w.box .bx{{position:absolute;left:0;right:0;top:.1em;bottom:.04em;background:#1f88c9;border-radius:.14em;transform:scaleX(0);transform-origin:0 50%}}
.cap.ctr{{text-align:center}}
.w.strk{{position:relative}} .w.strk .sk{{position:absolute;left:-.04em;right:-.04em;top:.56em;height:.09em;background:#0d1b2a;border-radius:.05em;transform:scaleX(0);transform-origin:0 50%;z-index:2}}
.w.ser .i{{font-family:S;font-style:italic;font-weight:400;color:#1f88c9;letter-spacing:-.01em;font-size:1.12em;line-height:.95}}
#row{{position:absolute;left:88px;top:{ 1080 if BR else {"A": 1160, "C": 1250}.get(HOOK, 980) }px;display:flex;gap:26px}}
.lg{{width:160px;height:160px;border-radius:40px;background:#fff;box-shadow:0 18px 40px rgba(13,27,42,.10);overflow:hidden;opacity:0}}
.lg img{{width:100%;height:100%;object-fit:cover}}
#grid{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.pc{{position:absolute;left:0;top:820px;width:1080px;height:760px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;opacity:0}}
.pc img{{height:560px;max-width:860px;object-fit:contain;filter:drop-shadow(0 40px 40px rgba(13,27,42,.14))}}
#pc3 img{{height:420px}}
.pc .pn{{font:600 34px P;color:#8a8f96;margin-top:34px}}
#stage{{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:2600px;pointer-events:none}}
#ph{{position:absolute;left:325px;top:760px;width:430px;height:900px;transform-style:preserve-3d;transform:translateY(1250px)}}
{phone_css()}
#shop{{position:absolute;left:0;top:780px;width:1080px;height:900px;opacity:0}}
#shop svg{{position:absolute;left:0;top:0}}
#shop .lo{{position:absolute;left:390px;top:250px;width:300px;height:300px;border-radius:50%;overflow:hidden;transform-origin:50% 50%}}
#shop .lo img{{width:100%;height:100%;object-fit:cover}}
#shop b{{position:absolute;left:0;width:1080px;top:600px;text-align:center;font:700 55px P}}
#lockup{{position:absolute;left:0;width:1080px;top:820px;display:flex;justify-content:center;align-items:center;gap:36px;opacity:0}}
#lockup .ic{{height:220px}} #lockup .wm{{overflow:hidden}} #lockup .wm img{{height:130px;display:block;margin-top:14px}}
#tag{{position:absolute;left:0;width:1080px;top:1120px;text-align:center}} #tag .ln{{font-size:89px}}
#bdg{{position:absolute;left:0;width:1080px;top:1420px;text-align:center;opacity:0}} #bdg p{{font:600 32px P;color:#8a8f96;margin:0 0 22px}}
#bdg img{{height:110px;margin:0 16px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<div id="hd"><img class="ic" src="assets/icon_blue.png"><img class="wd" src="assets/logo_word_navy.png"></div>
<div id="hd2">Lubumbashi · +100 boutiques locales</div>
{caps}
<div id="row">{row}</div>
<div id="grid">{cards}</div>
<div id="stage"><div id="ph">{phone_html('<canvas id="pscr" class="scr3" width="620" height="1352"></canvas>')}</div></div>
<div id="shop"><svg width="1080" height="900" viewBox="0 0 1080 900"><path id="gr" d="M60 880 C 300 872, 520 850, 720 770 S 960 520, 1020 210" fill="none" stroke="#1f88c9" stroke-width="10" stroke-linecap="round"/></svg><div class="lo"><img src="assets/logo/w12.jpg"></div><b>MekorStore</b></div>
<div id="lockup"><img class="ic" src="assets/icon_blue.png"><div class="wm"><img src="assets/logo_word_navy.png"></div></div>
<div id="tag"><div class="ln"><span class="w" data-at="{T["com"]}"><span class="i">le commerce,</span></span></div><div class="ln"><span class="w ser" data-at="{T["simp"]}"><span class="i">simplement.</span></span></div></div>
<div id="bdg"><p>Disponible sur</p><img src="assets/appstore.svg"><img src="assets/Google_Play_Store_badge_EN.svg"></div>
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio></div>
<script>
const T = {json.dumps(T)};
{open(f"{TOOLS}/pro2_scene.js").read()}
</script></body></html>'''
open(f"{P}/index.html", "w").write(html)
print("D", D)

# ---- sound: instrumental of LINKEDIN (demucs), its +10 dB drop on "Aujourd'hui"; the voice; 2 sounds on 2 gestures
FX = [("mk3/mk_1113_Mouse-click-close.wav", T["tap"] - .01, -4),                 # the finger presses "Acheter maintenant"
      ("mk3/mk_2357_Bubble-pop-up-alert-notification.wav", T["sheet"], -4)]      # "Commande envoyée" comes up
if os.environ.get("NOFX"): FX = []
if not os.environ.get("NOSOUND"):
    import numpy as np, soundfile as sf
    INST = f"{SP}/work/pro1/sep/htdemucs/li_0_62/no_vocals.wav"   # demucs htdemucs, first 62 s of the track
    DROP = float(os.environ.get("DROP", "25.30"))                  # 10 ms RMS: -24 dB before, -9 dB after (measured 4 Dec.)
    MUS_AT = round(DROP - T["c"], 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(MUS_AT), "-t", str(D), "-i", INST, "-ac", "2", "-ar", "48000",
                    "-af", f"afade=t=in:d=0.15,afade=t=out:st={D - 1.6}:d=1.6", f"{P}/bed.wav"], check=True)
    b, sr = sf.read(f"{P}/bed.wav", dtype="float32"); gg = np.ones(len(b), np.float32)
    for f, t, _g in FX:
        ln = sf.info(f"{SFX}/{f}").duration; i0, i1 = int((t - .03) * sr), int((t + ln) * sr)
        gg[max(0, i0):max(0, i1)] = np.minimum(gg[max(0, i0):max(0, i1)], 10 ** (-7 / 20))
    k = int(.02 * sr); gg = np.convolve(gg, np.ones(k) / k, mode="same").astype(np.float32)
    # after the last line the music swells under the logo: the voice is dense, so this end is what gives the mix its range
    last = max(x["at"] + sf.info(x["f"]).duration for x in V); tt = np.arange(len(b)) / sr
    gg *= (10 ** (float(os.environ.get("OUTRO_DB", "7")) * np.clip((tt - last) / .5, 0, 1) / 20)).astype(np.float32)
    sf.write(f"{P}/bed_duck.wav", b * gg[:, None], sr)
    subprocess.run(["env", f"MM_DEPTH={os.environ.get('MM_DEPTH', '-24')}", "python3", f"{TOOLS}/motion_mix.py", f"{P}/bed_duck.wav", f"{A}/mix_lin.wav",
                    json.dumps([[x["f"], x["at"]] for x in V])], check=True)
    subprocess.run(["/home/user/voxcpm/.venv/bin/python", f"{TOOLS}/fx_mix.py", f"{A}/mix_lin.wav.raw.wav", f"{A}/mix.wav",
                    json.dumps([[f"{SFX}/{f}", t, g] for f, t, g in FX])], check=True)
    print("music from", MUS_AT, "s of the instrumental")
