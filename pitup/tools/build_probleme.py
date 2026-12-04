#!/usr/bin/env python3
# PitUp motion "le problème d'abord" (4 Dec.), track E of the menu (pistes-video.md), chosen by the founder after the carousels.
# Story: a real problem lived in Lubumbashi (market after market for the Leopards shirt, back with nothing), then the twist
# ("Pourtant, il était là, chez MekorStore"), the app, one single path on the real screens, the validated ending of Motion Pro v7.
# Look: the validated Motion Pro (light page, words that rise out of their mask when the voice says them, one key word in a blue
# box or in blue serif italic, the real product, the 3D phone of phone3d.py). New here: in the problem, each new line pushes the
# previous ones to grey, so the eye feels the repetition.
# Sound: the voice of the sister (VoxCPM), the LINKEDIN instrumental with its drop on "Pourtant", music level of v7 (validated).
# usage: python3 build_probleme.py <voice.json>   (NOSOUND=1: picture only; then livrer.sh)
import json, os, shutil, subprocess, sys
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
P = f"{SP}/hf/videos/pitup-probleme"; A = f"{P}/assets"; TOOLS = os.path.dirname(os.path.abspath(__file__))
SRC = f"{SP}/hf/videos/pitup-pro2/assets"; S7 = f"{SP}/hf/videos/pitup-saas7/assets"; SFX = f"{SP}/sfx"
sys.path.insert(0, TOOLS); from phone3d import phone_css, phone_html
V = json.load(open(sys.argv[1]))
st = lambda i, j: round(V[i]["w"][j][1], 3)
end = lambda i: round(V[i]["w"][-1][2], 3)
NL = len(V) - 1                      # the last line is the ending of v7
D = round(end(NL) + 3.2, 2)

def L(*words): return list(words)
# (display word, voice line, voice word index, style). "" plain, "box" blue box, "ser" blue serif italic
CAPS = [
    dict(id="A", top=620, out=st(1, 0) - .3, lines=[
        L(("Tu", 0, 0, ""), ("cherches", 0, 1, "")), L(("le", 0, 2, ""), ("maillot", 0, 3, "")),
        L(("des", 0, 4, ""), ("Léopards.", 0, 5, "ser"))]),
    # each new market pushes the lines before it to grey
    dict(id="B", top=560, out=st(2, 0) - .3, grey=1, lines=[
        L(("Tu", 1, 0, ""), ("fais", 1, 1, "")), L(("un", 1, 2, ""), ("marché,", 1, 3, "")),
        L(("puis", 1, 4, ""), ("un", 1, 5, ""), ("autre,", 1, 6, "")), L(("puis", 1, 7, ""), ("un", 1, 8, ""), ("autre…", 1, 9, ""))]),
    dict(id="C", top=560, out=st(3, 0) - .3, lines=[
        L(("Toute", 2, 0, ""), ("la", 2, 1, "")), L(("matinée.", 2, 2, "")),
        L(("Et", 2, 3, ""), ("tu", 2, 4, ""), ("rentres", 2, 5, "")), L(("sans", 2, 6, ""), ("rien.", 2, 7, "ser"))]),
    dict(id="D", top=300, out=st(4, 0) - .3, lines=[
        L(("Pourtant,", 3, 0, "")), L(("il", 3, 1, ""), ("était", 3, 2, ""), ("là,", 3, 3, "box")),
        L(("chez", 3, 4, ""), ("MekorStore,", 3, 5, "")), L(("à", 3, 6, ""), ("Lubumbashi.", 3, 7, "ser"))]),
    dict(id="E", top=250, out=st(5, 0) - .3, lines=[
        # whisper cuts "Aujourd 'hui" and "d 'ici" in two tokens: 10 words on this line
        L(("Aujourd’hui,", 4, 0, "")), L(("les", 4, 2, ""), ("boutiques", 4, 3, "")),
        L(("d’ici", 4, 4, ""), ("sont", 4, 6, ""), ("sur", 4, 7, "")), L(("une", 4, 8, ""), ("appli.", 4, 9, "box"))]),
    dict(id="F", top=230, out=st(NL, 0) - .3, lines=[
        L(("Tu", 5, 0, ""), ("trouves", 5, 1, ""), ("ton", 5, 2, "")), L(("maillot,", 5, 3, "")),
        L(("tu", 5, 4, ""), ("commandes,", 5, 5, "")), L(("et", 5, 6, ""), ("nous", 5, 7, ""), ("te", 5, 8, ""), ("livrons.", 5, 9, "ser"))]),
]
for c in CAPS:
    for ln in c["lines"]:
        for k, (txt, li, wi, sty) in enumerate(ln): ln[k] = dict(t=txt, at=st(li, wi), s=sty)

# the ending of v7 is "Télécharge l'appli, PitUp, le commerce, simplement." (words 0..6 as whisper cut them)
fw = [w[0].lower() for w in V[NL]["w"]]
iw = lambda key: next(i for i, w in enumerate(fw) if key in w)
T = dict(la=st(3, 3), d=st(4, 0), maillot=st(5, 3), cmd=st(5, 5), nous=st(5, 7), f=st(NL, 0),
         pit=st(NL, iw("pit")), com=st(NL, iw("commerce")) - .25, simp=st(NL, iw("simpl")), fend=end(NL), D=D)
T["tap"] = round(T["cmd"] + .25, 3); T["sheet"] = round(T["cmd"] + .7, 3)

# ---- assets
os.makedirs(f"{A}/fonts", exist_ok=True)
for f in ("poppins-600.woff2", "poppins-700.woff2", "instrument-serif-italic.woff2"): shutil.copy(f"{S7}/fonts/{f}", f"{A}/fonts/")
for f in ("gsap.min.js", "icon_blue.png", "logo_word_navy.png", "appstore.svg", "Google_Play_Store_badge_EN.svg"): shutil.copy(f"{S7}/{f}", f"{A}/")
for d in ("prod", "app", "logo"):
    if not os.path.exists(f"{A}/{d}"): shutil.copytree(f"{SRC}/{d}", f"{A}/{d}")

def word(w):
    cls = {"box": "w box", "ser": "w ser"}.get(w["s"], "w")
    bx = '<span class="bx"></span>' if w["s"] == "box" else ""
    return f'<span class="{cls}" data-at="{w["at"]}">{bx}<span class="i">{w["t"]}</span></span>'
caps = "".join(f'<div class="cap" id="cap{c["id"]}" data-out="{c["out"]}"{" data-grey=1" if c.get("grey") else ""} style="top:{c["top"]}px">' +
               "".join('<div class="ln">' + " ".join(word(w) for w in ln) + "</div>" for ln in c["lines"]) + "</div>" for c in CAPS)

html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>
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
.cap#capA .ln,.cap#capB .ln,.cap#capC .ln{{font-size:144px;line-height:1.06}}
.w{{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .02em .08em;margin-bottom:-.08em}}
.w .i{{display:inline-block;transform:translateY(140%)}}
.w.box{{position:relative;padding:0 .14em .08em}} .w.box .i{{color:#fff;position:relative;z-index:1}}
.w.box .bx{{position:absolute;left:0;right:0;top:.1em;bottom:.04em;background:#1f88c9;border-radius:.14em;transform:scaleX(0);transform-origin:0 50%}}
.w.ser .i{{font-family:S;font-style:italic;font-weight:400;color:#1f88c9;letter-spacing:-.01em;font-size:1.12em;line-height:.95}}
#prod{{position:absolute;left:0;top:900px;width:1080px;height:760px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;opacity:0}}
#prod img{{height:600px;max-width:900px;object-fit:contain;filter:drop-shadow(0 40px 40px rgba(13,27,42,.14))}}
#stage{{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:2600px;pointer-events:none}}
#ph{{position:absolute;left:325px;top:800px;width:430px;height:900px;transform-style:preserve-3d;transform:translateY(1250px)}}
{phone_css()}
#lockup{{position:absolute;left:0;width:1080px;top:820px;display:flex;justify-content:center;align-items:center;gap:36px;opacity:0}}
#lockup .ic{{height:220px}} #lockup .wm{{overflow:hidden}} #lockup .wm img{{height:130px;display:block;margin-top:14px}}
#tag{{position:absolute;left:0;width:1080px;top:1120px;text-align:center}} #tag .ln{{font-size:89px}}
#bdg{{position:absolute;left:0;width:1080px;top:1420px;text-align:center;opacity:0}} #bdg p{{font:600 32px P;color:#8a8f96;margin:0 0 22px}}
#bdg img{{height:110px;margin:0 16px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<div id="hd"><img class="ic" src="assets/icon_blue.png"><img class="wd" src="assets/logo_word_navy.png"></div>
<div id="hd2">Lubumbashi</div>
{caps}
<div id="prod"><img src="assets/prod/rdc.png"></div>
<div id="stage"><div id="ph">{phone_html('<canvas id="pscr" class="scr3" width="620" height="1352"></canvas>')}</div></div>
<div id="lockup"><img class="ic" src="assets/icon_blue.png"><div class="wm"><img src="assets/logo_word_navy.png"></div></div>
<div id="tag"><div class="ln"><span class="w" data-at="{T["com"]}"><span class="i">le commerce,</span></span></div><div class="ln"><span class="w ser" data-at="{T["simp"]}"><span class="i">simplement.</span></span></div></div>
<div id="bdg"><p>Disponible sur</p><img src="assets/appstore.svg"><img src="assets/Google_Play_Store_badge_EN.svg"></div>
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio></div>
<script>
const T = {json.dumps(T)};
{open(f"{TOOLS}/probleme_scene.js").read()}
</script></body></html>'''
open(f"{P}/index.html", "w").write(html)
print("D", D, "T", T)

# ---- sound: LINKEDIN instrumental (demucs), its drop on "Pourtant"; the voice; 2 sounds on the tap and "Commande envoyée"
FX = [("mk3/mk_1113_Mouse-click-close.wav", T["tap"] - .01, -4), ("mk3/mk_2357_Bubble-pop-up-alert-notification.wav", T["sheet"], -4)]
if os.environ.get("NOFX"): FX = []
if not os.environ.get("NOSOUND"):
    import numpy as np, soundfile as sf
    INST = f"{SP}/work/pro1/sep/htdemucs/li_0_62/no_vocals.wav"
    DROP = float(os.environ.get("DROP", "25.30"))
    MUS_AT = round(DROP - st(3, 0), 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(MUS_AT), "-t", str(D), "-i", INST, "-ac", "2", "-ar", "48000",
                    "-af", f"afade=t=in:d=0.4,afade=t=out:st={D - 1.6}:d=1.6", f"{P}/bed.wav"], check=True)
    b, sr = sf.read(f"{P}/bed.wav", dtype="float32"); gg = np.ones(len(b), np.float32)
    for f, t, _g in FX:
        ln = sf.info(f"{SFX}/{f}").duration; i0, i1 = int((t - .03) * sr), int((t + ln) * sr)
        gg[max(0, i0):max(0, i1)] = np.minimum(gg[max(0, i0):max(0, i1)], 10 ** (-7 / 20))
    k = int(.02 * sr); gg = np.convolve(gg, np.ones(k) / k, mode="same").astype(np.float32)
    last = max(x["at"] + sf.info(x["f"]).duration for x in V); tt = np.arange(len(b)) / sr
    gg *= (10 ** (float(os.environ.get("OUTRO_DB", "9.5")) * np.clip((tt - last) / .5, 0, 1) / 20)).astype(np.float32)
    sf.write(f"{P}/bed_duck.wav", b * gg[:, None], sr)
    env = {**os.environ, "MM_DEPTH": os.environ.get("MM_DEPTH", "-12"), "MM_RIDEMAX": os.environ.get("MM_RIDEMAX", "10"),
           "MM_LAST_DB": os.environ.get("MM_LAST_DB", "-4")}   # music level of v7, validated ("C'est bon")
    subprocess.run(["python3", f"{TOOLS}/motion_mix.py", f"{P}/bed_duck.wav", f"{A}/mix_lin.wav",
                    json.dumps([[x["f"], x["at"]] for x in V])], check=True, env=env)
    subprocess.run(["/home/user/voxcpm/.venv/bin/python", f"{TOOLS}/fx_mix.py", f"{A}/mix_lin.wav.raw.wav", f"{A}/mix_orig.wav",
                    json.dumps([[f"{SFX}/{f}", t, g] for f, t, g in FX])], check=True)
    print("music from", MUS_AT, "s of the instrumental")
