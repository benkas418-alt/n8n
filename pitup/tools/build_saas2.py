# PitUp motion design "in the manner of a SaaS ad", v2 (2 Dec. 2026). v1 = build_saas.py.
# What changes, from the 30 Nov. references (Pulse, CarePath): the video opens on the problem (you look for a piece of
# clothing on a map, market after market), one coloured word per big phrase, and a live order-tracking screen that
# builds itself block by block (grey placeholders -> content -> steps that fill, a route that draws, a delivery dot).
# Scenes (beat grid of the music): problem on a map -> "PitUp." typed -> toggle -> "Trouve" + swapping words
# -> a cursor orders in the real app (prices hidden) -> live tracking screen -> end card.
# No voice. Sounds only on real gestures: keys while typing, a click on each tap.
# usage: build_saas2.py   (env BED = music file, OFF = start in s). Deliver with livrer.sh (charter check).
import json, os, shutil, numpy as np, soundfile as sf, librosa, subprocess
from PIL import Image
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{SP}/hf/videos/pitup-saas2"; A = f"{P}/assets"; sr = 48000
os.makedirs(f"{A}/app", exist_ok=True); os.makedirs(f"{A}/fonts", exist_ok=True)
for f in ["gsap.min.js", "icon_white.png", "logo_word_navy.png", "appstore.svg", "Google_Play_Store_badge_EN.svg"]:
    shutil.copy(f"{SP}/hf/videos/pitup-fierte/assets/{f}", f"{A}/{f}")
for f in ["poppins-500.woff2", "poppins-600.woff2", "poppins-700.woff2", "poppins-800.woff2"]:
    shutil.copy(f"{SP}/hf/videos/pitup-md/assets/fonts/{f}", f"{A}/fonts/{f}")
shutil.copy(f"{REPO}/charte/polices/instrument-serif-latin-400-italic.woff2", f"{A}/fonts/instrument-serif-italic.woff2")
for f in ["shopping.png", "store_2.png", "product_2.png"]:            # real pi-tup.com pages, prices already masked
    shutil.copy(f"{SP}/hf/videos/pitup-fierte/assets/app/{f}", f"{A}/app/{f}")
ic = np.array(Image.open(f"{A}/icon_white.png").convert("RGBA")); ic[:, :, :3] = (31, 136, 201)
Image.fromarray(ic).save(f"{A}/icon_blue.png")

# ---- music and its beat grid. Default: the sung chorus of "Raindance", after the verse line that must not be heard.
BED = os.environ.get("BED", f"{SP}/audio/raindance.wav"); OFF = float(os.environ.get("OFF", "54.13"))
y, _ = librosa.load(BED, sr=22050); _, bf = librosa.beat.beat_track(y=y, sr=22050)
bt = librosa.frames_to_time(bf, sr=22050); OFF = float(bt[np.argmin(np.abs(bt - OFF))])   # start on a beat
B = [round(float(t) - OFF, 3) for t in bt if t >= OFF - 0.01]
b = lambda k: B[int(k)] + (k - int(k)) * (B[int(k) + 1] - B[int(k)])     # fractional beats allowed
S0, S1, S2, S3, S4, S5, S6, SE = 0, 12, 18, 24, 32, 44, 58, 68          # scene starts, in beats
D = round(b(SE) + 0.4, 2)
T = {k: b(v) for k, v in dict(S0=S0, S1=S1, S2=S2, S3=S3, S4=S4, S5=S5, S6=S6).items()}
st = b(1) - b(0)

# ---- phone geometry (screen = 556 px wide for a 1170 px capture)
PX, PY, PW, PAD = 240, 360, 600, 22
SW = PW - 2 * PAD; SH = round(2532 * SW / 1170); PH = SH + 2 * PAD
def at(x, y): return (PX + PAD + x * SW / 1170, PY + PAD + y * SW / 1170)
TAP1, TAP2, TAP3 = at(172, 585), at(302, 845), at(861, 2178)   # "Vêtements", "Polo Lacoste", "Acheter maintenant"

# ---- timings of the gestures
ASK = "Tu cherches"
EV = dict(
    ask=[round(b(0.5) + i * st / 3, 3) for i in range(len(ASK))],     # typed fast, a third of a beat per letter
    map=b(2), acc=b(4), q=[b(5), b(7), b(9)],                                    # the 3 questions, one market each
    keys=[b(S1 + 0.5 + i / 2) for i in range(6)],                      # P i t U p . on half beats
    box=b(S1 + 3.5), toggle=b(S2 + 2), w=[b(S3 + 2 * i) for i in range(4)],
    tap1=b(S4 + 2), scr2=b(S4 + 3), tap2=b(S4 + 5), scr3=b(S4 + 6), tap3=b(S4 + 8), toast=b(S4 + 9),
    sk=b(S5), fill=b(S5 + 1.5), steps=[b(S5 + 2), b(S5 + 4), b(S5 + 6), b(S5 + 11)], ride=(b(S5 + 6), b(S5 + 11)),
    note=b(S5 + 11.5), tag=b(S6 + 2), stores=b(S6 + 6))

# ---- sound: the bed, then the sounds of real gestures
def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
m = load(BED)[int(OFF * sr): int((OFF + D) * sr)]
n = len(m); tt = np.arange(n) / sr
m *= np.clip(tt / 0.08, 0, 1)[:, None] * np.clip((D - tt) / 1.8, 0, 1)[:, None]
fx = np.zeros_like(m)
def put(f, at_s, db):
    s = load(f) * 10 ** (db / 20); i = int(at_s * sr); s = s[: max(0, n - i)]; fx[i:i + len(s)] += s
SFX = f"{SP}/sfx/ref28"
for k in EV["ask"]: put(f"{SFX}/key.wav", k - 0.01, -15)
for k in EV["keys"]: put(f"{SFX}/key.wav", k - 0.01, -10)
for k in [EV["toggle"], EV["tap1"], EV["tap2"], EV["tap3"]]: put(f"{SFX}/pop.wav", k - 0.01, -6)
mix = m * 10 ** (-4 / 20) + fx
sf.write(f"{P}/mix_raw.wav", mix, sr, subtype="FLOAT")
meas = subprocess.run(["ffmpeg", "-i", f"{P}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(json.loads(meas[meas.rindex("{"):])["input_i"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P}/mix_raw.wav", "-af", f"volume={-14 - I:.2f}dB,aresample=192000,alimiter=limit=0.7:level=false,aresample={sr}", "-ar", str(sr), f"{A}/mix.wav"], check=True)

CURSOR = ('<svg viewBox="0 0 40 48" width="64" height="77"><path d="M4 3 L4 38 L13 30 L19 44 L25 41 L19 28 L31 28 Z" '
          'fill="#0d1b2a" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"/></svg><b>Toi</b>')
SQUIG = '<svg viewBox="0 0 520 40" width="520" height="40"><path id="sq" d="M6 26 C 60 4, 110 40, 170 20 S 280 6, 340 22 S 450 36, 514 14" fill="none" stroke="#1f88c9" stroke-width="9" stroke-linecap="round"/></svg>'
WORDS = ["tes habits.", "ton repas.", "tes courses.", 'tout, <i>ici.</i>']
QS = ["Ce marché ?", "Celui-là ?", 'Encore un <i>autre ?</i>']
CHK = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M6 12.5l4 4 8-9" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TAG = "Le commerce, simplement."
STEPS = ["Envoyée", "Préparée", "En route", "Livrée"]

# ---- the city map of scene 0: streets, 3 markets, the walk from one to the next
STREETS = ["M0 150 H900", "M0 400 H900", "M0 640 H900", "M180 0 V760", "M470 0 V760", "M740 0 V760", "M0 720 L900 60"]
PIN = '<path d="M0 0 C -26 -30 -34 -46 -34 -62 A 34 34 0 1 1 34 -62 C 34 -46 26 -30 0 0 Z" fill="#0d1b2a"/><circle cx="0" cy="-62" r="13" fill="#ffffff"/>'
MK = [(180, 150), (740, 150), (740, 640)]
WALK = ["M110 690 L180 640 L180 150", "M180 150 L740 150", "M740 150 L740 640"]
MAP = ('<svg viewBox="0 0 900 760" width="900" height="760">'
       + "".join(f'<path d="{d}" stroke="#e4eef7" stroke-width="34" fill="none" stroke-linecap="round"/>' for d in STREETS)
       + "".join(f'<path class="walk" id="wk{i}" d="{d}" stroke="#1f88c9" stroke-width="8" fill="none" stroke-linecap="round"/>' for i, d in enumerate(WALK))
       + "".join(f'<g class="pin" id="pn{i}" transform="translate({x} {y})"><g class="pg">{PIN}</g></g>' for i, (x, y) in enumerate(MK))
       + '<circle id="me" cx="110" cy="690" r="22" fill="#1f88c9" stroke="#ffffff" stroke-width="8"/></svg>')
# ---- the live tracking screen of scene 5: the route the delivery takes
ROUTE = "M90 380 C 200 380 220 250 340 250 S 520 120 620 160 S 760 90 820 70"
TMAP = ('<svg viewBox="0 0 900 440" width="900" height="440">'
        + "".join(f'<path d="{d}" stroke="#e4eef7" stroke-width="30" fill="none" stroke-linecap="round"/>' for d in ["M0 250 H900", "M340 0 V440", "M620 0 V440", "M0 420 L900 40"])
        + f'<path id="rt" d="{ROUTE}" stroke="#1f88c9" stroke-width="12" fill="none" stroke-linecap="round"/>'
        + '<g id="home" transform="translate(820 70)"><circle r="34" fill="#0d1b2a"/><circle r="12" fill="#ffffff"/></g>'
        + '<circle id="moto" cx="90" cy="380" r="26" fill="#ffffff" stroke="#1f88c9" stroke-width="10"/></svg>')

def micro(txt, pos): return f'<div class="mc" style="{pos}">{txt}</div>'
FRAME = (micro("PITUP — MARKETPLACE", "left:64px;top:120px") + micro("LUBUMBASHI · RDC", "right:64px;top:120px;text-align:right")
         + micro("1080 × 1920", "left:64px;bottom:120px") + micro("STORY 9:16", "right:64px;bottom:120px;text-align:right"))
letters = "".join(f'<span class="ch" id="k{i}">{c}</span>' for i, c in enumerate("PitUp")) + '<span class="ch dot" id="k5">.</span>'
askl = "".join(f'<span class="ak" id="a{i}">{c if c != " " else "&nbsp;"}</span>' for i, c in enumerate(ASK))
tagl = "".join(f'<span class="tc{" sf" if i >= 13 else ""}" id="g{i}">{c if c != " " else "&nbsp;"}</span>' for i, c in enumerate(TAG))
CHIPS = "".join(f'<span class="cp{" b" if i >= 2 else ""}" id="cp{i}">{c}</span>' for i, c in enumerate(["En préparation", "Préparée", "En route", "Livrée"]))
stepsh = "".join(f'<div class="stp" id="st{i}"><div class="dt">{CHK.format(s=40)}</div><span>{s}</span></div>' for i, s in enumerate(STEPS))

doc = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-500.woff2);font-weight:500}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-800.woff2);font-weight:800}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#f5f8fb;font-family:P,sans-serif;color:#0d1b2a}}
i{{font-family:S,serif;font-style:italic;font-weight:400;letter-spacing:0;color:#1f88c9}}
.sc{{position:absolute;inset:0;opacity:0;overflow:hidden;background:#f5f8fb}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#e4eef7 1px,transparent 1px),linear-gradient(90deg,#e4eef7 1px,transparent 1px);background-size:120px 120px}}
.mc{{position:absolute;font-weight:600;font-size:21px;letter-spacing:.14em;color:#0d1b2a;opacity:.55;z-index:5}}
.card{{position:absolute;background:#ffffff;border-radius:48px;box-shadow:0 24px 60px rgba(13,40,70,.12);overflow:hidden}}
/* scene 0: the problem, on a map */
#brand{{position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center;align-items:center;gap:18px}}
#brand img:first-child{{height:64px}} #brand img:last-child{{height:52px}}
#ask{{position:absolute;left:0;right:0;top:260px;text-align:center;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1}}
.ak{{opacity:0}}
#accw{{position:absolute;left:0;right:0;top:350px;text-align:center;font-size:144px;line-height:1;opacity:0}}
#map{{left:90px;top:560px;width:900px;height:760px}}
.pin{{opacity:0}}
#qs{{position:absolute;left:0;right:0;top:1420px;height:200px}}
.q{{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:89px;letter-spacing:-.035em;opacity:0}}
.q i{{font-size:144px;line-height:.6}}
/* scene 1: the name typed in a design frame */
#hook{{position:absolute;left:0;right:0;top:820px;height:280px;display:flex;justify-content:center;align-items:center;font-weight:800;font-size:233px;letter-spacing:-.05em}}
.ch{{opacity:0}} .dot{{color:#1f88c9}}
#caret{{width:10px;height:200px;background:#1f88c9;margin-left:10px;opacity:0}}
#box{{position:absolute;left:150px;top:806px;width:780px;height:310px;border:3px solid #1f88c9;opacity:0}}
#box s{{position:absolute;width:26px;height:26px;background:#ffffff;border:3px solid #1f88c9}}
#box s:nth-child(1){{left:-15px;top:-15px}} #box s:nth-child(2){{right:-15px;top:-15px}} #box s:nth-child(3){{left:-15px;bottom:-15px}} #box s:nth-child(4){{right:-15px;bottom:-15px}}
#box em{{position:absolute;left:50%;bottom:-78px;transform:translateX(-50%);font-style:normal;white-space:nowrap;background:#1f88c9;color:#ffffff;font-weight:600;font-size:21px;letter-spacing:.14em;padding:10px 18px;border-radius:10px}}
.cur{{position:absolute;left:0;top:0;z-index:20;opacity:0}}
.cur b{{position:absolute;left:46px;top:58px;background:#1f88c9;color:#ffffff;font-weight:600;font-size:21px;letter-spacing:.06em;padding:6px 14px;border-radius:10px}}
.rip{{position:absolute;width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;border:5px solid #1f88c9;opacity:0;z-index:19}}
/* scene 2: the toggle */
#tg{{position:absolute;left:310px;top:640px;width:460px;height:240px;border-radius:120px;background:#0d1b2a;opacity:.14}}
#tgf{{position:absolute;left:310px;top:640px;width:460px;height:240px;border-radius:120px;background:#1f88c9;opacity:0}}
#knob{{position:absolute;left:330px;top:660px;width:200px;height:200px;border-radius:50%;background:#ffffff;box-shadow:0 12px 30px rgba(13,40,70,.25)}}
.lbl{{position:absolute;top:740px;font-weight:600;font-size:34px;letter-spacing:.1em}}
.line{{position:absolute;left:60px;right:60px;top:1030px;text-align:center;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1.1}}
#off{{color:#90969c}} #on{{opacity:0}} #on i{{font-size:144px}}
/* scene 3: fixed word, the last one swaps */
.bgb{{position:absolute;inset:0;background:#1f88c9;opacity:0}}
#fix{{position:absolute;left:0;right:0;top:640px;text-align:center;font-weight:800;font-size:144px;letter-spacing:-.045em}}
#sqw{{position:absolute;left:280px;top:830px}}
.wd{{position:absolute;left:0;right:0;top:960px;text-align:center;font-weight:800;font-size:144px;letter-spacing:-.045em;opacity:0}}
.wd i{{font-size:233px;line-height:.8}}
/* scene 4: the phone */
.phone{{position:absolute;left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;border-radius:84px;background:#0d1b2a;padding:{PAD}px;box-shadow:0 40px 90px rgba(13,40,70,.28)}}
.scr{{position:relative;width:100%;height:100%;border-radius:62px;overflow:hidden;background:#ffffff}}
.scr img{{position:absolute;left:0;top:0;width:100%;opacity:0}} .scr img:first-child{{opacity:1}}
.nt{{position:absolute;left:50%;top:{PAD}px;width:170px;height:44px;margin-left:-85px;border-radius:0 0 24px 24px;background:#0d1b2a;z-index:2}}
.toast{{position:absolute;left:110px;right:110px;padding:34px 40px;border-radius:40px;background:#ffffff;box-shadow:0 30px 70px rgba(13,40,70,.25);display:flex;gap:30px;align-items:center;opacity:0;z-index:12}}
.toast .ck{{flex:none;width:100px;height:100px;border-radius:50%;background:#1f88c9;display:flex;align-items:center;justify-content:center}}
.toast b{{display:block;font-size:55px;letter-spacing:-.025em;line-height:1.1}} .toast span{{display:block;font-weight:500;font-size:34px;color:#1672ab;margin-top:6px}}
/* scene 5: the live tracking screen, built block by block */
#trk{{position:absolute;inset:0;transform-origin:540px 1000px}}
.sk{{position:absolute;inset:0;background:#e4eef7;border-radius:48px;z-index:3}}
.ct{{opacity:0}}
#c1{{left:90px;top:330px;width:900px;height:250px}} #c2{{left:90px;top:620px;width:900px;height:300px}} #c3{{left:90px;top:960px;width:900px;height:520px}}
#c1 .ct{{position:absolute;inset:0;display:flex;align-items:center;gap:36px;padding:0 50px}}
#c1 .av{{flex:none;width:130px;height:130px;border-radius:50%;background:#1f88c9;display:flex;align-items:center;justify-content:center}} #c1 .av img{{width:84px}}
#c1 b{{display:block;font-size:55px;letter-spacing:-.025em}} #c1 span{{display:block;font-weight:500;font-size:34px;color:#1672ab}}
#chip{{position:absolute;right:50px;top:50px;font-weight:700;font-size:34px}}
#c1 #chip .cp{{position:absolute;right:0;top:0;white-space:nowrap;background:#e4eef7;color:#1672ab;font-weight:700;padding:12px 30px;border-radius:999px;opacity:0}} #c1 #chip .cp.b{{background:#1f88c9;color:#ffffff}}
#c2 .ct{{position:absolute;inset:0}}
#bar0{{position:absolute;left:142px;right:142px;top:120px;height:12px;border-radius:6px;background:#e4eef7}}
#bar{{position:absolute;left:142px;top:120px;height:12px;width:616px;border-radius:6px;background:#1f88c9;transform-origin:0 50%;transform:scaleX(0)}}
#stps{{position:absolute;left:40px;right:40px;top:76px;display:flex;justify-content:space-between}}
.stp{{width:204px;text-align:center}} .stp span{{display:block;margin-top:22px;font-weight:600;font-size:34px;color:#90969c}}
.dt{{width:100px;height:100px;margin:0 auto;border-radius:50%;background:#e4eef7;display:flex;align-items:center;justify-content:center}} .dt svg{{opacity:0}}
#c3 .ct{{position:absolute;left:0;top:40px}}
#c3 .mc{{left:50px;top:36px;opacity:.55}}
#note{{top:1540px}}
/* scene 6: end card */
#ic{{position:absolute;left:451px;top:560px;width:178px}}
#word{{position:absolute;left:50%;top:840px;width:520px;margin-left:-260px}}
#tagl{{position:absolute;left:0;right:0;top:1090px;text-align:center;font-weight:700;font-size:68px;letter-spacing:-.025em;white-space:nowrap}}
.tc{{opacity:0}} .tc.sf{{font-family:S,serif;font-style:italic;font-weight:400;font-size:89px;color:#1f88c9;letter-spacing:0}}
#url{{position:absolute;left:0;right:0;top:1270px;text-align:center;font-weight:600;font-size:40px;opacity:0}}
#avail{{position:absolute;left:0;right:0;top:1440px;text-align:center;font-weight:600;font-size:36px;opacity:0}}
#stores{{position:absolute;left:0;right:0;top:1510px;display:flex;gap:28px;justify-content:center;opacity:0}} #stores img{{height:100px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio>
<div class="sc" id="s0" style="opacity:1"><div class="grid"></div>
 <div id="brand"><img src="assets/icon_blue.png" alt=""><img src="assets/logo_word_navy.png" alt=""></div>
 <div id="ask">{askl}</div><div id="accw"><i>un habit.</i></div>
 <div class="card" id="map">{MAP}</div>
 <div id="qs">{"".join(f'<div class="q" id="q{i}">{q}</div>' for i, q in enumerate(QS))}</div></div>
<div class="sc" id="s1"><div class="grid"></div>{FRAME}
 <div id="box"><s></s><s></s><s></s><s></s><em>MARKETPLACE · LUBUMBASHI</em></div>
 <div id="hook">{letters}<span id="caret"></span></div></div>
<div class="sc" id="s2"><div class="grid"></div>{FRAME}
 <div id="tg"></div><div id="tgf"></div><div id="knob"></div>
 <div class="lbl" style="left:180px;opacity:.5" id="lo">OFF</div><div class="lbl" style="left:810px;opacity:.5" id="lon">ON</div>
 <div class="line" id="off">Chercher partout.</div><div class="line" id="on">Tout trouver <i>ici.</i></div></div>
<div class="sc" id="s3"><div class="bgb" id="bb"></div>
 <div id="fix">Trouve</div><div id="sqw">{SQUIG}</div>
 {"".join(f'<div class="wd" id="w{i}">{w}</div>' for i, w in enumerate(WORDS))}</div>
<div class="sc" id="s4"><div class="grid"></div>
 <div class="phone" id="ph"><div class="scr"><img id="p1" src="assets/app/shopping.png" alt=""><img id="p2" src="assets/app/store_2.png" alt=""><img id="p3" src="assets/app/product_2.png" alt=""></div><i class="nt"></i></div>
 <div class="toast" id="toast" style="top:150px"><div class="ck">{CHK.format(s=56)}</div><div><b>Commande envoyée.</b><span>La boutique prépare ta commande.</span></div></div></div>
<div class="sc" id="s5"><div class="grid"></div>{FRAME.replace("PITUP — MARKETPLACE", "SUIVI DE COMMANDE")}
 <div id="trk">
  <div class="card" id="c1"><div class="sk"></div><div class="ct"><div class="av"><img src="assets/icon_white.png" alt=""></div><div><b>Ta commande</b><span>Boutique partenaire</span></div></div><div class="ct" id="chip">{CHIPS}</div></div>
  <div class="card" id="c2"><div class="sk"></div><div class="ct"><div id="bar0"></div><div id="bar"></div><div id="stps">{stepsh}</div></div></div>
  <div class="card" id="c3"><div class="sk"></div><div class="ct">{TMAP}</div><div class="mc ct">EN ROUTE VERS CHEZ TOI</div></div>
  <div class="toast" id="note"><div class="ck">{CHK.format(s=56)}</div><div><b>C'est livré.</b><span>Tu paies à la livraison.</span></div></div>
 </div></div>
<div class="sc" id="s6"><img id="ic" src="assets/icon_blue.png" alt=""><img id="word" src="assets/logo_word_navy.png" alt="">
 <div id="tagl">{tagl}</div><div id="url">pi-tup.com</div><div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div></div>
<div class="cur" id="cur">{CURSOR}</div><div class="rip" id="rip"></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o);
const T={json.dumps(T)}, EV={json.dumps(EV)}, D={D}, ST={st:.4f};
const SCN=[["#s0",T.S0,T.S1],["#s1",T.S1,T.S2],["#s2",T.S2,T.S3],["#s3",T.S3,T.S4],["#s4",T.S4,T.S5],["#s5",T.S5,T.S6],["#s6",T.S6,D+1]];
SCN.forEach(([s,a,e])=>{{ tl.set(s,{{opacity:1}},a); tl.set(s,{{opacity:0}},e); }});
SCN.slice(1).forEach(([s,a])=>tl.fromTo(s,{{filter:"blur(18px)",y:90}},E({{filter:"blur(0px)",y:0,duration:.32,ease:"expo.out"}}),a));
const click=(x,y,t)=>{{ tl.fromTo("#cur",{{scale:1}},E({{scale:.82,duration:.08,yoyo:true,repeat:1,transformOrigin:"6px 6px"}}),t-.08);
  tl.set("#rip",{{left:x,top:y}},t); tl.fromTo("#rip",{{scale:.2,opacity:1}},E({{scale:1.4,opacity:0,duration:.5,ease:"expo.out"}}),t); }};
const go=(x,y,t,d)=>tl.to("#cur",{{x:x-6,y:y-6,duration:d,ease:"power3.inOut"}},t-d);
const along=(path,dot,a,e,ease)=>{{ const p=document.getElementById(path), L=p.getTotalLength(), o={{v:0}};
  tl.fromTo(o,{{v:0}},E({{v:1,duration:e-a,ease:ease||"power1.inOut",onUpdate:()=>{{ const q=p.getPointAtLength(o.v*L);
    document.getElementById(dot).setAttribute("cx",q.x); document.getElementById(dot).setAttribute("cy",q.y); }}}}),a); return [p,L]; }};
const draw=(p,L,a,e,ease)=>{{ p.style.strokeDasharray=L; p.style.strokeDashoffset=L; tl.fromTo(p,{{strokeDashoffset:L}},E({{strokeDashoffset:0,duration:e-a,ease:ease||"power1.inOut"}}),a); }};
// 0. the problem: you look for a piece of clothing, market after market
tl.fromTo("#brand",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},0);
EV.ask.forEach((k,i)=>tl.set("#a"+i,{{opacity:1}},k));
tl.fromTo("#accw",{{opacity:0,y:40,filter:"blur(10px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.35,ease:"expo.out"}}),EV.acc-.1);
tl.fromTo("#map",{{opacity:0,y:80}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),EV.map);
document.querySelectorAll(".walk").forEach(w=>{{ w.style.opacity=0; }});
EV.q.forEach((a,i)=>{{ const e=i<2?EV.q[i+1]:T.S1;
  // the walk to this market (the dot moves, a dotted trail stays), then the pin drops, then the question
  tl.set("#wk"+i,{{opacity:1}},a-1.6*ST);
  along("wk"+i,"me",a-1.6*ST,a-.1,"power2.inOut");
  const pk=document.getElementById("wk"+i); draw(pk,pk.getTotalLength(),a-1.6*ST,a-.1,"power2.inOut");
  tl.fromTo("#pn"+i,{{opacity:0}},E({{opacity:1,duration:.1}}),a-.1);
  tl.fromTo("#pn"+i+" .pg",{{scale:0,transformOrigin:"0px 0px"}},E({{scale:1,duration:.35,ease:"back.out(2.4)"}}),a-.1);
  tl.fromTo("#q"+i,{{opacity:0,y:60,filter:"blur(12px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"expo.out"}}),a);
  if(i<2) tl.to("#q"+i,{{opacity:0,y:-40,filter:"blur(10px)",duration:.2}},e-.05);
  if(i<2) tl.to("#pn"+i+" .pg",{{opacity:.3,duration:.25}},e-.1); }});
tl.to("#map",{{scale:.97,duration:2*ST,ease:"power1.in"}},T.S1-2*ST);
// 1. typed name, caret, selection box
EV.keys.forEach((k,i)=>tl.set("#k"+i,{{opacity:1}},k));
tl.set("#caret",{{opacity:1}},T.S1);
for(let t=EV.keys[5]+.3;t<T.S2;t+=.5){{ tl.set("#caret",{{opacity:0}},t); tl.set("#caret",{{opacity:1}},t+.25); }}
tl.fromTo("#box",{{opacity:0,scale:1.08}},E({{opacity:1,scale:1,duration:.3,ease:"expo.out"}}),EV.box);
tl.fromTo("#box em",{{opacity:0,y:-10}},E({{opacity:1,y:0,duration:.3}}),EV.box+.12);
tl.set("#cur",{{x:900,y:1500,opacity:0}},0);
tl.fromTo("#cur",{{opacity:0}},E({{opacity:1,duration:.2}}),EV.box-.4); go(905,1100,EV.box,.4);
// 2. the toggle
go(640,770,EV.toggle,.6); click(640,770,EV.toggle);
tl.to("#knob",{{x:220,duration:.3,ease:"expo.out"}},EV.toggle); tl.to("#tgf",{{opacity:1,duration:.2}},EV.toggle);
tl.to("#lon",{{opacity:1,color:"#1f88c9",duration:.2}},EV.toggle);
tl.to("#off",{{opacity:0,y:-40,filter:"blur(10px)",duration:.2}},EV.toggle); tl.set("#off",{{opacity:0}},EV.toggle+.2);
tl.fromTo("#on",{{opacity:0,y:60,filter:"blur(12px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.4,ease:"expo.out"}}),EV.toggle+.05);
tl.to("#cur",{{opacity:0,duration:.15}},T.S3-.15);
// 3. "Trouve" + the word on the beat, the background flips blue / light
const sq=document.getElementById("sq"), L=sq.getTotalLength(); sq.style.strokeDasharray=L; sq.style.strokeDashoffset=L;
tl.fromTo(sq,{{strokeDashoffset:L}},E({{strokeDashoffset:0,duration:.5,ease:"power2.out"}}),T.S3+.1);
EV.w.forEach((a,i)=>{{ const e=i<3?EV.w[i+1]:T.S4, blue=i%2===1;
  tl.set("#bb",{{opacity:blue?1:0}},a); tl.set("#fix",{{color:blue?"#ffffff":"#0d1b2a"}},a); tl.set(sq,{{attr:{{stroke:blue?"#ffffff":"#1f88c9"}}}},a);
  tl.set("#w"+i,{{color:blue?"#ffffff":"#0d1b2a"}},a);
  tl.fromTo("#w"+i,{{opacity:0,y:70,filter:"blur(14px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"expo.out"}}),a);
  tl.set("#w"+i,{{opacity:0}},e); }});
tl.set("#w3 i",{{color:"#bfe3ff"}},EV.w[3]);   // the last word lands on blue: light accent so "ici." reads
// 4. a cursor orders in the real app
tl.fromTo("#ph",{{y:500}},E({{y:0,duration:.6,ease:"expo.out"}}),T.S4);
tl.set("#cur",{{x:980,y:1700}},T.S4); tl.fromTo("#cur",{{opacity:0}},E({{opacity:1,duration:.2}}),T.S4+.3);
go({TAP1[0]:.0f},{TAP1[1]:.0f},EV.tap1,.6); click({TAP1[0]:.0f},{TAP1[1]:.0f},EV.tap1);
tl.set("#p2",{{opacity:1}},EV.scr2); tl.fromTo("#p2",{{x:120}},E({{x:0,duration:.35,ease:"expo.out"}}),EV.scr2);
go({TAP2[0]:.0f},{TAP2[1]:.0f},EV.tap2,.6); click({TAP2[0]:.0f},{TAP2[1]:.0f},EV.tap2);
tl.set("#p3",{{opacity:1}},EV.scr3); tl.fromTo("#p3",{{x:120}},E({{x:0,duration:.35,ease:"expo.out"}}),EV.scr3);
go({TAP3[0]:.0f},{TAP3[1]:.0f},EV.tap3,.7); click({TAP3[0]:.0f},{TAP3[1]:.0f},EV.tap3);
tl.fromTo("#toast",{{opacity:0,y:-120}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),EV.toast);
tl.fromTo("#toast .ck",{{scale:0}},E({{scale:1,duration:.4,ease:"back.out(2.2)"}}),EV.toast+.12);
tl.to("#cur",{{opacity:0,duration:.15}},T.S5-.15); tl.set("#cur",{{opacity:0}},T.S5);
// 5. the tracking screen builds itself: grey placeholders, then content, then the steps fill and the delivery rides
["#c1","#c2","#c3"].forEach((c,i)=>tl.fromTo(c,{{opacity:0,y:60}},E({{opacity:1,y:0,duration:.4,ease:"expo.out"}}),EV.sk+i*.12));
tl.to(".sk",{{opacity:0,duration:.3,stagger:.1}},EV.fill); tl.to(".ct",{{opacity:1,duration:.3,stagger:.05}},EV.fill);
EV.steps.forEach((a,i)=>{{ tl.to("#st"+i+" .dt",{{backgroundColor:"#1f88c9",duration:.15}},a);
  tl.fromTo("#st"+i+" .dt svg",{{opacity:0,scale:.3}},E({{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"}}),a);
  tl.fromTo("#st"+i+" .dt",{{scale:.85}},E({{scale:1,duration:.35,ease:"back.out(2)"}}),a);
  tl.to("#st"+i+" span",{{color:"#0d1b2a",duration:.15}},a);
  if(i) tl.to("#bar",{{scaleX:i/3,duration:(i===3?.4:.5),ease:"power2.inOut"}},a-(i===3?.4:.5)); }});
const [rp,rL]=along("rt","moto",EV.ride[0],EV.ride[1]-.15,"power1.inOut"); draw(rp,rL,EV.ride[0],EV.ride[1]-.15,"power1.inOut");
// the status chip: one label per step
tl.set("#cp0",{{opacity:1}},EV.fill); [1,2,3].forEach(i=>{{ tl.set("#cp"+(i-1),{{opacity:0}},EV.steps[i]);
  tl.fromTo("#cp"+i,{{opacity:0,y:-20}},E({{opacity:1,y:0,duration:.25,ease:"expo.out"}}),EV.steps[i]); }});
tl.fromTo("#home",{{scale:1}},E({{scale:1.35,duration:.2,yoyo:true,repeat:1,transformOrigin:"820px 70px"}}),EV.steps[3]);
tl.fromTo("#trk",{{scale:1.05}},E({{scale:1,duration:EV.note-T.S5,ease:"power1.inOut"}}),T.S5);
tl.fromTo("#note",{{opacity:0,y:120}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),EV.note);
tl.fromTo("#note .ck",{{scale:0}},E({{scale:1,duration:.4,ease:"back.out(2.2)"}}),EV.note+.12);
// 6. end card: icon, wordmark, the signature typed, stores
tl.fromTo("#ic",{{scale:.2,rotation:-12}},E({{scale:1,rotation:0,duration:.45,ease:"back.out(2)"}}),T.S6);
tl.fromTo("#word",{{opacity:0,y:40}},E({{opacity:1,y:0,duration:.45,ease:"expo.out"}}),T.S6+ST);
{"".join(f'tl.set("#g{i}",{{opacity:1}},EV.tag+{i * 0.045:.3f});' for i in range(len(TAG)))}
tl.fromTo("#url",{{opacity:0}},E({{opacity:.8,duration:.4}}),EV.stores-ST);
tl.fromTo("#avail",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.4,ease:"expo.out"}}),EV.stores);
tl.fromTo("#stores",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.45,ease:"expo.out"}}),EV.stores+.12);
tl.set({{}},{{}},D); window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>'''
open(f"{P}/index.html", "w").write(doc)
print("OFF", round(OFF, 3), "beat", round(st, 3), "D", D, {k: round(v, 2) for k, v in T.items()})
