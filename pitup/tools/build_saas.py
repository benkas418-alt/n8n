# PitUp motion design "in the manner of a SaaS ad" (29 Nov. 2026). The founder asked for "un SaaS" and then
# "une vidéo de motion design", with a reference reel where a design tool is the set: a word typed with a caret,
# a selection box with handles, a toggle as metaphor, a fixed phrase whose last word swaps on the beat,
# process pills joined by a wavy line. Here it tells one idea: on PitUp you find everything and you order in a tap.
# Scenes (beat grid of the music): typed "PitUp." in a design frame -> toggle "Chercher partout." -> "Tout trouver ici."
# -> "Trouve" + swapping words -> a cursor orders in the real app (prices hidden) -> pills of the 4 steps -> end card.
# No voice. Sounds only on real gestures: keys while typing, a click on each tap, a whoosh when the pills move.
# usage: build_saas.py   (env OFF = music start in s). Deliver with livrer.sh (charter check).
import json, os, shutil, numpy as np, soundfile as sf, librosa, subprocess
from PIL import Image
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{SP}/hf/videos/pitup-saas"; A = f"{P}/assets"; sr = 48000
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

# ---- music and its beat grid
BED = f"{SP}/audio/anxiety.wav"; OFF = float(os.environ.get("OFF", "71.0"))
y, _ = librosa.load(BED, sr=22050); _, bf = librosa.beat.beat_track(y=y, sr=22050)
bt = librosa.frames_to_time(bf, sr=22050); OFF = float(bt[np.argmin(np.abs(bt - OFF))])   # start on a beat
B = [round(float(t) - OFF, 3) for t in bt if t >= OFF - 0.01]
b = lambda k: B[k]
S1, S2, S3, S4, S5, S6, SE = 0, 7, 14, 22, 34, 44, 54          # scene starts, in beats
D = round(b(SE) + 0.4, 2)
T = {k: b(v) for k, v in dict(S1=S1, S2=S2, S3=S3, S4=S4, S5=S5, S6=S6).items()}

# ---- phone geometry (screen = 556 px wide for a 1170 px capture)
PX, PY, PW, PAD = 240, 360, 600, 22
SW = PW - 2 * PAD; SH = round(2532 * SW / 1170); PH = SH + 2 * PAD
def at(x, y): return (PX + PAD + x * SW / 1170, PY + PAD + y * SW / 1170)
TAP1, TAP2, TAP3 = at(172, 585), at(302, 845), at(861, 2178)   # "Vêtements", "Polo Lacoste", "Acheter maintenant"

# ---- timings of the gestures
t4 = T["S4"]; st = (b(S4 + 1) - b(S4))                           # one beat
EV = dict(
    keys=[round(b(1) + i * st / 2, 3) for i in range(6)],          # P i t U p . typed on half beats
    box=b(5), toggle=b(S2 + 3), w=[b(S3 + 2 * i) for i in range(4)],
    tap1=b(S4 + 3), scr2=b(S4 + 4), tap2=b(S4 + 6), scr3=b(S4 + 7), tap3=b(S4 + 9), toast=b(S4 + 10),
    pills=[b(S5 + 1) + i * 2.5 * st for i in range(4)], tag=b(S6 + 2), stores=b(S6 + 6))

# ---- sound: the bed, then the sounds of real gestures
def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
m = load(BED)[int(OFF * sr): int((OFF + D) * sr)]
n = len(m); tt = np.arange(n) / sr
m *= np.clip(tt / 0.04, 0, 1)[:, None] * np.clip((D - tt) / 1.6, 0, 1)[:, None]
fx = np.zeros_like(m)
def put(f, at_s, db):
    s = load(f) * 10 ** (db / 20); i = int(at_s * sr); s = s[: max(0, n - i)]; fx[i:i + len(s)] += s
SFX = f"{SP}/sfx/ref28"
for k in EV["keys"]: put(f"{SFX}/key.wav", k - 0.01, -10)
for k in [EV["toggle"], EV["tap1"], EV["tap2"], EV["tap3"]]: put(f"{SFX}/pop.wav", k - 0.01, -6)
for k in EV["pills"][1:]: put(f"{SFX}/whoosh.wav", k - 0.12, -12)
mix = m * 10 ** (-4 / 20) + fx
sf.write(f"{P}/mix_raw.wav", mix, sr, subtype="FLOAT")
meas = subprocess.run(["ffmpeg", "-i", f"{P}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(json.loads(meas[meas.rindex("{"):])["input_i"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P}/mix_raw.wav", "-af", f"volume={-14 - I:.2f}dB,aresample=192000,alimiter=limit=0.7:level=false,aresample={sr}", "-ar", str(sr), f"{A}/mix.wav"], check=True)

CURSOR = ('<svg viewBox="0 0 40 48" width="64" height="77"><path d="M4 3 L4 38 L13 30 L19 44 L25 41 L19 28 L31 28 Z" '
          'fill="#0d1b2a" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"/></svg><b>Toi</b>')
SQUIG = '<svg viewBox="0 0 520 40" width="520" height="40"><path id="sq" d="M6 26 C 60 4, 110 40, 170 20 S 280 6, 340 22 S 450 36, 514 14" fill="none" stroke="#1f88c9" stroke-width="9" stroke-linecap="round"/></svg>'
WAVE = '<svg viewBox="0 0 180 40" width="180" height="40"><path d="M4 20 C 34 2, 56 38, 90 20 S 146 2, 176 20" fill="none" stroke="#1f88c9" stroke-width="5" stroke-linecap="round"/></svg>'
PILLS = ["Tu choisis", "Tu commandes", "On livre", "Tu paies à la livraison"]
WORDS = ["tes habits.", "ton repas.", "tes courses.", 'tout, <i>ici.</i>']
CHK = '<svg viewBox="0 0 24 24" width="56" height="56"><path d="M6 12.5l4 4 8-9" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TAG = "Le commerce, simplement."

def micro(txt, pos): return f'<div class="mc" style="{pos}">{txt}</div>'
FRAME = (micro("PITUP — MARKETPLACE", "left:64px;top:120px") + micro("LUBUMBASHI · RDC", "right:64px;top:120px;text-align:right")
         + micro("1080 × 1920", "left:64px;bottom:120px") + micro("STORY 9:16", "right:64px;bottom:120px;text-align:right"))
letters = "".join(f'<span class="ch" id="k{i}">{c}</span>' for i, c in enumerate("PitUp")) + '<span class="ch dot" id="k5">.</span>'
tagl = "".join(f'<span class="tc{" sf" if i >= 13 else ""}" id="g{i}">{c if c != " " else "&nbsp;"}</span>' for i, c in enumerate(TAG))

doc = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-500.woff2);font-weight:500}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-800.woff2);font-weight:800}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#f5f8fb;font-family:P,sans-serif;color:#0d1b2a}}
i{{font-family:S,serif;font-style:italic;font-weight:400;letter-spacing:0}}
.sc{{position:absolute;inset:0;opacity:0;overflow:hidden;background:#f5f8fb}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#e4eef7 1px,transparent 1px),linear-gradient(90deg,#e4eef7 1px,transparent 1px);background-size:120px 120px;background-position:0 0}}
.mc{{position:absolute;font-weight:600;font-size:21px;letter-spacing:.14em;color:#0d1b2a;opacity:.55;z-index:5}}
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
#off{{color:#90969c}} #on{{opacity:0}} #on i{{color:#1f88c9;font-size:144px}}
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
#toast{{position:absolute;left:110px;right:110px;top:150px;padding:34px 40px;border-radius:40px;background:#ffffff;box-shadow:0 30px 70px rgba(13,40,70,.25);display:flex;gap:30px;align-items:center;opacity:0;z-index:12}}
#toast .ck{{flex:none;width:100px;height:100px;border-radius:50%;background:#1f88c9;display:flex;align-items:center;justify-content:center}}
#toast b{{display:block;font-size:55px;letter-spacing:-.025em;line-height:1.1}} #toast span{{display:block;font-weight:500;font-size:34px;color:#1672ab;margin-top:6px}}
/* scene 5: the pills */
#how{{position:absolute;left:0;right:0;top:700px;text-align:center}}
#row{{position:absolute;left:0;top:880px;display:flex;align-items:center;white-space:nowrap}}
.pill{{flex:none;font-weight:700;font-size:55px;letter-spacing:-.02em;padding:34px 60px;border-radius:999px;border:4px solid #0d1b2a;color:#0d1b2a;background:#f5f8fb}}
.pill.on{{background:#1f88c9;border-color:#1f88c9;color:#ffffff}}
.wv{{flex:none;margin:0 10px}}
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
 <div class="phone" id="ph"><div class="scr"><img id="a1" src="assets/app/shopping.png" alt=""><img id="a2" src="assets/app/store_2.png" alt=""><img id="a3" src="assets/app/product_2.png" alt=""></div><i class="nt"></i></div>
 <div id="toast"><div class="ck">{CHK}</div><div><b>Commande envoyée.</b><span>La boutique prépare ta commande.</span></div></div></div>
<div class="sc" id="s5"><div class="grid"></div>{FRAME}
 <div id="how" class="mc" style="position:absolute;opacity:.7">COMMENT ÇA MARCHE</div>
 <div id="row">{"".join((f'<div class="wv">{WAVE}</div>' if i else "") + f'<div class="pill" id="p{i}">{p}</div>' for i, p in enumerate(PILLS))}</div></div>
<div class="sc" id="s6"><img id="ic" src="assets/icon_blue.png" alt=""><img id="word" src="assets/logo_word_navy.png" alt="">
 <div id="tagl">{tagl}</div><div id="url">pi-tup.com</div><div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div></div>
<div class="cur" id="cur">{CURSOR}</div><div class="rip" id="rip"></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o);
const T={json.dumps(T)}, EV={json.dumps(EV)}, D={D}, ST={st:.4f};
const SCN=[["#s1",T.S1,T.S2],["#s2",T.S2,T.S3],["#s3",T.S3,T.S4],["#s4",T.S4,T.S5],["#s5",T.S5,T.S6],["#s6",T.S6,D+1]];
SCN.forEach(([s,a,e])=>{{ tl.set(s,{{opacity:1}},a); tl.set(s,{{opacity:0}},e); }});
// cuts with a short blur, like a fast camera move
SCN.slice(1).forEach(([s,a])=>tl.fromTo(s,{{filter:"blur(18px)",y:90}},E({{filter:"blur(0px)",y:0,duration:.32,ease:"expo.out"}}),a));
const click=(x,y,t)=>{{ tl.fromTo("#cur",{{scale:1}},E({{scale:.82,duration:.08,yoyo:true,repeat:1,transformOrigin:"6px 6px"}}),t-.08);
  tl.set("#rip",{{left:x,top:y}},t); tl.fromTo("#rip",{{scale:.2,opacity:1}},E({{scale:1.4,opacity:0,duration:.5,ease:"expo.out"}}),t); }};
const go=(x,y,t,d)=>tl.to("#cur",{{x:x-6,y:y-6,duration:d,ease:"power3.inOut"}},t-d);
// 1. typed name, caret, selection box
EV.keys.forEach((k,i)=>tl.set("#k"+i,{{opacity:1}},k));
tl.set("#caret",{{opacity:1}},EV.keys[0]-.15);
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
go({TAP1[0]:.0f},{TAP1[1]:.0f},EV.tap1,.7); click({TAP1[0]:.0f},{TAP1[1]:.0f},EV.tap1);
tl.set("#a2",{{opacity:1}},EV.scr2); tl.fromTo("#a2",{{x:120}},E({{x:0,duration:.35,ease:"expo.out"}}),EV.scr2);
go({TAP2[0]:.0f},{TAP2[1]:.0f},EV.tap2,.6); click({TAP2[0]:.0f},{TAP2[1]:.0f},EV.tap2);
tl.set("#a3",{{opacity:1}},EV.scr3); tl.fromTo("#a3",{{x:120}},E({{x:0,duration:.35,ease:"expo.out"}}),EV.scr3);
go({TAP3[0]:.0f},{TAP3[1]:.0f},EV.tap3,.7); click({TAP3[0]:.0f},{TAP3[1]:.0f},EV.tap3);
tl.fromTo("#toast",{{opacity:0,y:-120}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),EV.toast);
tl.fromTo("#toast .ck",{{scale:0}},E({{scale:1,duration:.4,ease:"back.out(2.2)"}}),EV.toast+.12);
tl.to("#cur",{{opacity:0,duration:.15}},T.S5-.15); tl.set("#cur",{{opacity:0}},T.S5);
// 5. the steps: the row slides so the current pill is centred
const row=document.getElementById("row"), pills=[0,1,2,3].map(i=>document.getElementById("p"+i));
const cx=(i)=>540-(pills[i].offsetLeft+pills[i].offsetWidth/2);   // read when the tween starts, once the fonts are in
const ON={{backgroundColor:"#1f88c9",borderColor:"#1f88c9",color:"#ffffff"}}, OFFP={{backgroundColor:"#f5f8fb",borderColor:"#0d1b2a",color:"#0d1b2a"}};
tl.fromTo("#how",{{opacity:0,y:20}},E({{opacity:.7,y:0,duration:.3}}),T.S5+.1);
tl.set(row,{{x:()=>cx(0)+400}},T.S5); tl.to(row,{{x:()=>cx(0),duration:.45,ease:"expo.out"}},T.S5);
EV.pills.forEach((a,i)=>{{ if(i) {{ tl.to(row,{{x:()=>cx(i),duration:.42,ease:"expo.inOut"}},a-.2);
    tl.fromTo(row,{{filter:"blur(0px)"}},E({{filter:"blur(9px)",duration:.21,yoyo:true,repeat:1}}),a-.2); }}
  tl.set("#p"+i,ON,a); if(i) tl.set("#p"+(i-1),OFFP,a);
  tl.fromTo("#p"+i,{{scale:.9}},E({{scale:1,duration:.35,ease:"back.out(2)"}}),a); }});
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
