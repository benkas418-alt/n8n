# PitUp motion "SaaS" v4 (2 Dec. 2026), after the v3 refusal ("je vois pas la plus value", "le téléphone doit toujours être en 3D").
# The new idea: the shops of Lubumbashi are the heroes, not the order steps.
#   A. a wall of real PitUp shop logos (all checked "Lubumbashi" on pi-tup.com): behind each logo, someone from here
#   B. four real products of four real shops, with the shop name: shoes, football shirts (the Congo shirt), perfume, glasses
#   C. the realistic 3D phone of build_launch3.py (20 layers, titanium band, buttons, camera block) rises and turns
#      with the real app: market page, MekorStore page, the "maillot Congo DRC" product page (prices and zero stats hidden)
#   D. you order from them, we deliver
#   E. the wall comes back and the camera pulls back: each order makes a shop from here grow
#   F. light end card, spoken signature
# Sound: the sister's voice + "Raindance" (motion_mix.py). No foley.
# Motion: two regimes only. Slow continuous moves (wall drift, phone turn, pull-back) and eased entries of 0.6 s and more.
# usage: build_saas4.py <voice.json>   voice.json = [{"f": wav, "at": s, "w": [[word, start, end], ...]}, ...] (absolute times)
import json, math, os, re, sys, subprocess
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
TOOLS = os.path.dirname(os.path.abspath(__file__))
P = f"{SP}/hf/videos/pitup-saas4"; A = f"{P}/assets"
V = json.load(open(sys.argv[1]))
BED = os.environ.get("BED", f"{SP}/audio/raindance.wav"); OFF = float(os.environ.get("OFF", "54.126"))

norm = lambda s: re.sub(r"[^a-zàâçéèêëîïôûùüÿ]", "", s.lower().replace("’", "'").split("'")[-1])
def w(line, word):   # start of the first word of a voice line that begins with `word` (apostrophes and punctuation ignored)
    for x in V[line]["w"]:
        if norm(x[0]).startswith(word): return round(x[1], 3)
    raise SystemExit(f"word {word} not found in line {line}: {[x[0] for x in V[line]['w']]}")
st = lambda i: round(V[i]["w"][0][1], 3)
end = lambda i: round(V[i]["w"][-1][2], 3)
EV = dict(a=st(0), logo=w(0, "logo"), ici=w(0, "ici"), aend=end(0),
          b=st(1), chau=w(1, "chaussures"), mail=w(1, "maillots"), parf=w(1, "parfums"), lun=w(1, "lunettes"), bend=end(1),
          c=st(2), sur=w(2, "sur"), par=w(2, "par"), jeun=w(2, "jeunes"), lush=w(2, "lu"), cend=end(2),
          d=st(3), cmd=w(3, "commandes"), livr=w(3, "livrons"), dend=end(3),
          e=st(4), gran=w(4, "grandir"), btq=w(4, "boutique"), eend=end(4),
          f=st(5), com=w(5, "commerce"), fend=end(5))
D = round(EV["fend"] + 3.2, 2)

# ---- sound: voice over the music (one continuous duck, linear gain), music fades out at the end
bed = f"{P}/bed.wav"
if not os.environ.get("NOSOUND"): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(OFF), "-t", str(D + 0.5), "-i", BED, "-af",
                f"afade=t=in:d=0.08,afade=t=out:st={D - 2.0}:d=2.0", "-ar", "48000", "-ac", "2", bed], check=True)
if not os.environ.get("NOSOUND"):   # NOSOUND=1: layout check only, with a voice.json of estimated times
    subprocess.run(["python3", f"{TOOLS}/motion_mix.py", bed, f"{A}/mix_lin.wav", json.dumps([[x["f"], x["at"]] for x in V])], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/mix_lin.wav", "-af", "volume=3dB,aresample=192000,alimiter=limit=0.79:level=false:attack=3:release=80,aresample=48000",
                    "-ar", "48000", f"{A}/mix.wav"], check=True)

# ---- the wall: 14 real shop logos, rows of 4 and 3
COLS = [[150, 410, 670, 930], [280, 540, 800]]
WALL = [(x, 860 + r * 290) for r in range(4) for x in COLS[r % 2]][:14]
# ---- four real products of four real shops (pi-tup.com, cut out): product, shop name, shop logo or None
CAR = [("weston3", "Soulier d’or", None), ("rdc", "MekorStore", "w12"), ("kayali", "Natty boutique", None), ("rb3", "KY SHOP Accessories", "w11")]
CATS = ["chaussures,", "maillots,", "parfums,", "lunettes."]
CELL = [(290, 760), (790, 760), (290, 1260), (790, 1260)]   # top-left of each product cell: a 2x2 grid that fills on its word

# ---- the realistic phone of build_launch3.py, a little bigger
PW, PH, PR, DZ, BZ = 500, 1046, 80, 44, 18
PX, PY = (1080 - PW) // 2, 740
NL = 20
def phone():
    def tone(j):   # titanium band: bright in the middle of the edge, darker toward the glass and the back
        v = int(120 + 95 * math.sin(math.pi * j / (NL - 1))); return f"rgb({v},{v + 2},{v + 6})"
    lay = "".join(f'<i class="ly" style="transform:translateZ({-DZ / 2 + DZ * j / (NL - 1):.2f}px);background:{tone(j)}"></i>' for j in range(NL))
    return (f'<div class="sh3" id="H"></div><div class="p3" id="PB">{lay}'
            f'<div class="bk" style="transform:translateZ({-DZ / 2 - .5}px) rotateY(180deg)"><b class="cam"><i></i><i></i><i></i></b></div>'
            f'<b class="btn" style="top:230px;transform:translateX(-3px) rotateY(-90deg)"></b><b class="btn" style="top:340px;height:92px;transform:translateX(-3px) rotateY(-90deg)"></b>'
            f'<b class="btn r" style="top:310px;height:150px;transform:translateX({PW - DZ * .6 + 3}px) rotateY(90deg)"></b>'
            f'<div class="fr" style="transform:translateZ({DZ / 2 + .5}px)"></div></div>'
            f'<div class="scr3" id="PS"><img id="s1" src="assets/app/market.jpg" alt=""><img id="s2" src="assets/app/mekor.jpg" alt=""><img id="s3" src="assets/app/rdc.jpg" alt=""></div>'
            f'<div class="g3" id="PG"><b class="isl"></b></div>')

# ---- words: (id, line 1 in Poppins, accent in serif), when it enters (line 1, accent) and when it leaves
LN = [("A", "Derrière chaque logo,", "quelqu’un d’ici.", EV["a"], EV["ici"] - .1, EV["b"] - .25),
      ("C1", "Ces boutiques", "sur une appli,", EV["c"] + .1, EV["sur"] - .1, EV["par"] - .15),
      ("C2", "créée par des", "jeunes Lushois.", EV["par"] - .15, EV["jeun"] - .1, EV["d"] - .2),
      ("D", "Tu commandes,", "nous livrons.", EV["d"], EV["livr"] - .1, EV["e"] - .2),
      ("E1", "Chaque commande", "fait grandir", EV["e"], EV["gran"] - .1, EV["btq"] - .2),
      ("E2", "une boutique", "de chez nous.", EV["btq"] - .1, EV["btq"] + .45, EV["f"] - .25)]

doc = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-800.woff2);font-weight:800}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#f5f8fb;font-family:P,sans-serif;color:#0d1b2a}}
i.s{{font-family:S,serif;font-style:italic;font-weight:400;letter-spacing:0;color:#1f88c9}}
#light{{position:absolute;left:-700px;top:-500px;width:2600px;height:3000px;pointer-events:none;mix-blend-mode:multiply;opacity:.5;
  background:repeating-linear-gradient(115deg,rgba(13,40,70,0) 0px,rgba(13,40,70,0) 260px,rgba(13,40,70,.15) 330px,rgba(13,40,70,.15) 420px,rgba(13,40,70,0) 490px,rgba(13,40,70,0) 620px);filter:blur(46px);z-index:30}}
#fade{{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(#f5f8fb 0%,#f5f8fb 55%,rgba(245,248,251,0) 100%);z-index:20}}
#brand{{position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center;align-items:center;gap:16px;z-index:25}}
#brand img:first-child{{height:60px}} #brand img:last-child{{height:48px}}
.ln{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:26;opacity:0}}
.ln b{{display:block;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1.05}}
.ln i.s{{display:block;font-size:144px;line-height:1;margin-top:-4px;opacity:0}}
#lnB{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:26;opacity:0}}
#lnB b{{display:block;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1.05}}
#lnB i.s{{position:absolute;left:0;right:0;top:89px;font-size:144px;line-height:1;opacity:0}}
/* the wall of shops */
#wall{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1300px;z-index:5}}
.lg{{position:absolute;left:0;top:0;width:230px;height:230px;margin:-115px 0 0 -115px;border-radius:50%;overflow:hidden;border:8px solid #ffffff;
  box-shadow:0 24px 48px rgba(13,40,70,.2);opacity:0;background:#ffffff}} .lg img{{width:100%;height:100%;display:block}}
#veil{{position:absolute;inset:0;background:#f5f8fb;opacity:0;z-index:6}}
/* products of the shops */
.it{{position:absolute;width:500px;height:480px;margin-left:-250px;opacity:0;z-index:12}}
.it img.p{{position:absolute;left:50%;top:0;height:340px;width:auto;max-width:440px;object-fit:contain;transform:translateX(-50%);filter:drop-shadow(0 28px 34px rgba(13,40,70,.25))}}
.pill{{position:absolute;left:50%;top:370px;transform:translateX(-50%);display:flex;align-items:center;gap:16px;padding:12px 30px 12px 12px;border-radius:60px;background:#ffffff;
  box-shadow:0 16px 36px rgba(13,40,70,.14);white-space:nowrap;font-weight:700;font-size:34px}}
.pill img{{width:64px;height:64px;border-radius:50%;display:block}} .pill u{{width:64px;height:64px;border-radius:50%;background:#1f88c9;display:block}}
/* realistic 3D phone (build_launch3.py) */
.p3{{position:absolute;left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;transform-style:preserve-3d;opacity:0;z-index:14}}
.ly{{position:absolute;inset:0;border-radius:{PR}px}}
.bk{{position:absolute;inset:0;border-radius:{PR}px;background:linear-gradient(160deg,#5a5d63,#2f3136 60%,#45474c)}}
.bk .cam{{position:absolute;left:32px;top:32px;width:196px;height:196px;border-radius:50px;background:#3a3c41;box-shadow:inset 0 0 0 2px #6b6e74}}
.bk .cam i{{position:absolute;width:72px;height:72px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#3b4a63,#05070b 60%);box-shadow:0 0 0 7px #1b1c20}}
.bk .cam i:nth-child(1){{left:18px;top:18px}} .bk .cam i:nth-child(2){{left:18px;top:106px}} .bk .cam i:nth-child(3){{left:106px;top:62px}}
.btn{{position:absolute;left:0;width:{DZ * .6:.0f}px;height:64px;border-radius:4px;background:linear-gradient(#9fa2a8,#d9dbdf,#8c8f95);transform-origin:0 50%}}
.btn.r{{left:0}}
.fr{{position:absolute;inset:0;border-radius:{PR}px;background:#050506;box-shadow:inset 0 0 0 4px #c9ccd1,inset 0 0 0 6px #6d7076,inset 0 0 0 8px #0a0a0c}}
.scr3,.g3{{position:absolute;left:{PX + BZ}px;top:{PY + BZ}px;width:{PW - 2 * BZ}px;height:{PH - 2 * BZ}px;border-radius:{PR - BZ}px;opacity:0;z-index:15;
  transform-origin:{PW / 2 - BZ}px {PH / 2 - BZ}px;overflow:hidden;background:#ffffff}}
.scr3 img{{position:absolute;left:0;top:0;width:100%;opacity:0}} .scr3 img:first-child{{opacity:1}}
.g3{{z-index:16;background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.22) 42%,rgba(255,255,255,0) 55%);background-size:300% 100%}}
.g3 .isl{{position:absolute;left:50%;top:18px;width:140px;height:40px;margin-left:-70px;border-radius:20px;background:#050506}}
.sh3{{position:absolute;left:{PX + 30}px;top:{PY + PH - 24}px;width:{PW - 60}px;height:64px;border-radius:50%;background:rgba(13,40,70,.35);filter:blur(26px);opacity:0;z-index:13}}
/* end card */
#end{{position:absolute;inset:0;background:radial-gradient(110% 70% at 50% 30%,#ffffff 0%,#f3f7fb 55%,#e4eef7 100%);opacity:0;z-index:40}}
#ic,#word,#tagl,#url,#avail,#stores{{opacity:0}}
#ic{{position:absolute;left:446px;top:560px;width:188px}}
#word{{position:absolute;left:50%;top:850px;width:520px;margin-left:-260px}}
#tagl{{position:absolute;left:0;right:0;top:1080px;text-align:center;font-weight:700;font-size:68px;letter-spacing:-.025em;white-space:nowrap}}
#tagl i.s{{font-size:89px}}
#url{{position:absolute;left:0;right:0;top:1270px;text-align:center;font-weight:600;font-size:40px}}
#avail{{position:absolute;left:0;right:0;top:1440px;text-align:center;font-weight:600;font-size:36px}}
#stores{{position:absolute;left:0;right:0;top:1510px;display:flex;gap:28px;justify-content:center}} #stores img{{height:100px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio>
<div id="wall">{"".join(f'<div class="lg" id="lg{k}" style="left:{x}px;top:{y}px"><img src="assets/logo/w{k:02d}.jpg" alt=""></div>' for k, (x, y) in enumerate(WALL))}</div>
<div id="veil"></div>
{"".join(f'<div class="it" id="it{k}" style="left:{CELL[k][0]}px;top:{CELL[k][1]}px"><img class="p" src="assets/prod/{p}.png" alt=""><div class="pill">' + (f'<img src="assets/logo/{l}.jpg" alt="">' if l else '<u></u>') + f'{n}</div></div>' for k, (p, n, l) in enumerate(CAR))}
{phone()}
<div id="fade"></div>
<div id="brand"><img src="assets/icon_blue.png" alt=""><img src="assets/logo_word_navy.png" alt=""></div>
{"".join(f'<div class="ln" id="ln{k}"><b>{a}</b><i class="s">{b}</i></div>' for k, (_, a, b, *_r) in enumerate(LN))}
<div id="lnB"><b>Des</b>{"".join(f'<i class="s" id="cat{k}">{c}</i>' for k, c in enumerate(CATS))}</div>
<div id="light"></div>
<div id="end"><img id="ic" src="assets/icon_blue.png" alt=""><img id="word" src="assets/logo_word_navy.png" alt="">
 <div id="tagl">Le commerce, <i class="s">simplement.</i></div><div id="url">pi-tup.com</div><div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o);
const EV={json.dumps(EV)}, D={D}, LN={json.dumps([x[3:] for x in LN])};
tl.fromTo("#light",{{x:-260,y:-80}},{{x:260,y:120,duration:D,ease:"none"}},0);
tl.fromTo("#brand",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:.6,ease:"power2.out"}},0);
// words: line 1, then the accent on its word; each pair leaves softly before the next, always at the same place
LN.forEach(([a,b,o],k)=>{{
  tl.fromTo("#ln"+k,{{opacity:0,y:34,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power3.out"}}),a);
  tl.fromTo("#ln"+k+" i",{{opacity:0,y:28,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"power3.out"}}),b);
  tl.to("#ln"+k,{{opacity:0,y:-24,filter:"blur(6px)",duration:.3,ease:"power2.in"}},o-.3); }});
// A. the wall of shops: the logos come in softly, then the whole wall drifts in one slow move
document.querySelectorAll(".lg").forEach((el,k)=>{{
  tl.fromTo(el,{{opacity:0,y:70,scale:.8}},E({{opacity:1,y:0,scale:1,duration:.9,ease:"power3.out"}}),.05+k*.06); }});
tl.fromTo("#wall",{{y:40,scale:1}},{{y:-90,scale:1.06,duration:EV.b+.6,ease:"sine.inOut"}},0);
// B. four real products of four real shops, one smooth carousel
const T=[EV.chau,EV.mail,EV.parf,EV.lun];
tl.to("#veil",{{opacity:.9,duration:.9,ease:"sine.inOut"}},EV.b-.35);
tl.to("#wall",{{filter:"blur(6px)",scale:1.12,duration:.9,ease:"sine.inOut"}},EV.b-.35);
tl.fromTo("#lnB",{{opacity:0,y:34,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power3.out"}}),EV.b-.05);
T.forEach((t,k)=>{{
  // each product rises into its cell on its word and stays: the grid fills up
  tl.fromTo("#it"+k,{{opacity:0,y:90,scale:.85}},E({{opacity:1,y:0,scale:1,duration:.8,ease:"power3.out"}}),t-.2);
  tl.fromTo("#it"+k+" img.p",{{rotation:(k%2?5:-5)}},E({{rotation:0,duration:1.4,ease:"sine.out"}}),t-.2);
  tl.fromTo("#cat"+k,{{opacity:0,y:28,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.45,ease:"power3.out"}}),t-.08);
  if(k<3) tl.to("#cat"+k,{{opacity:0,y:-20,filter:"blur(6px)",duration:.25,ease:"power2.in"}},T[k+1]-.3); }});
// the whole grid floats gently while it is there, then gathers toward the centre where the phone rises
tl.fromTo(".it",{{yPercent:0}},E({{yPercent:-4,duration:EV.c-T[0],ease:"sine.inOut"}}),T[0]);
document.querySelectorAll(".it").forEach((el,k)=>{{
  tl.to(el,{{x:(540-{json.dumps([c[0] for c in CELL])}[k])*.7,y:(1270-{json.dumps([c[1] + 240 for c in CELL])}[k])*.7,scale:.45,opacity:0,duration:.7,ease:"power2.inOut"}},EV.c-.55+k*.03); }});
tl.to("#lnB",{{opacity:0,y:-24,filter:"blur(6px)",duration:.3,ease:"power2.in"}},EV.c-.2);
tl.to("#wall",{{opacity:0,duration:.6}},EV.c-.35);
// C-D. the realistic phone: one state drives the body, the screen and the glass, so they stay locked together
const PB=document.getElementById("PB"), PS=document.getElementById("PS"), PG=document.getElementById("PG"), H=document.getElementById("H");
const ph={{y:1100,rx:16,ry:-40,rz:-7,sc:.94}};
const TR=()=>"perspective(2600px) translate3d(0,"+ph.y+"px,0) rotateX("+ph.rx+"deg) rotateY("+ph.ry+"deg) rotateZ("+ph.rz+"deg) scale("+ph.sc+")";
const pp=()=>{{ const t=TR(); PB.style.transform=t; PS.style.transform=t+" translateZ({DZ / 2 + 1}px)"; PG.style.transform=t+" translateZ({DZ / 2 + 1.5}px)";
  PG.style.backgroundPosition=(110-(ph.ry+40)*2.2)+"% 0"; H.style.transform="translateY("+ph.y*0.9+"px) scaleX("+(1-Math.abs(ph.ry)/160)+")"; }};
pp();
const PA=EV.c+.15, PZ=EV.e-.45;
[PB,PS,PG,H].forEach((el)=>{{ tl.set(el,{{opacity:1}},PA); }});
tl.fromTo(ph,{{y:1100,rx:16,ry:-40,rz:-7,sc:.94}},E({{y:0,rx:8,ry:-26,rz:0,sc:1,duration:.9,ease:"expo.out",onUpdate:pp}}),PA);
tl.fromTo(ph,{{rx:8,ry:-26}},E({{rx:4,ry:22,duration:PZ-PA-.9,ease:"sine.inOut",onUpdate:pp}}),PA+.9);
tl.to(ph,{{y:1150,rx:14,ry:34,rz:6,sc:.94,duration:.7,ease:"power2.in",onUpdate:pp}},PZ);
[PB,PS,PG,H].forEach((el)=>{{ tl.set(el,{{opacity:0}},PZ+.7); }});
// the screens: market -> the MekorStore page -> the Congo shirt
tl.set("#s2",{{opacity:1}},EV.lush-.1); tl.fromTo("#s2",{{x:{PW}}},E({{x:0,duration:.7,ease:"power3.inOut"}}),EV.lush-.1);
tl.set("#s3",{{opacity:1}},EV.cmd-.15); tl.fromTo("#s3",{{x:{PW}}},E({{x:0,duration:.7,ease:"power3.inOut"}}),EV.cmd-.15);
// E. the wall comes back, sharp, and the camera pulls back: the shops grow together
tl.set("#wall",{{filter:"blur(0px)"}},EV.e-.4);
tl.to("#veil",{{opacity:0,duration:.8,ease:"sine.inOut"}},EV.e-.3);
tl.fromTo("#wall",{{opacity:0,scale:1.35,y:120}},E({{opacity:1,scale:.9,y:-40,duration:EV.f-EV.e+.3,ease:"sine.inOut"}}),EV.e-.3);
document.querySelectorAll(".lg").forEach((el,k)=>{{
  tl.fromTo(el,{{scale:.92}},E({{scale:1.08,duration:.9,ease:"sine.inOut"}}),EV.gran-.2+k*.05); }});
// F. end card
tl.to("#end",{{opacity:1,duration:.7,ease:"power2.inOut"}},EV.f-.3);
tl.fromTo("#ic",{{scale:.6,opacity:0}},E({{scale:1,opacity:1,duration:.8,ease:"back.out(1.6)"}}),EV.f-.1);
tl.fromTo("#word",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.7,ease:"power3.out"}}),EV.f+.25);
tl.fromTo("#tagl",{{opacity:0,y:30,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.7,ease:"power3.out"}}),EV.com-.1);
tl.fromTo("#url",{{opacity:0}},E({{opacity:.8,duration:.6}}),EV.fend+.2);
tl.fromTo("#avail",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.6,ease:"power3.out"}}),EV.fend+.4);
tl.fromTo("#stores",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.7,ease:"power3.out"}}),EV.fend+.55);
tl.to("#brand",{{opacity:0,duration:.4}},EV.f-.3);
tl.set({{}},{{}},D); window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>'''
open(f"{P}/index.html", "w").write(doc)
print("D", D, {k: v for k, v in EV.items()})
