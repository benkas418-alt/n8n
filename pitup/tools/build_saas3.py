# PitUp motion "SaaS" v3 (2 Dec. 2026), after the v2 refusal ("trop mécanique et IA", drawn map, foley).
# One continuous thread: the real OpenStreetMap of Lubumbashi is the floor of the whole film.
#   A. the camera drifts over the tilted city (you search every market)
#   B. real PitUp shop logos rise from the city and gather around the PitUp tile (the shops come to you)
#   C. a 3D phone rises with the real app, real products float around it (you choose, you order)
#   D. the camera comes back down onto the flat map; the delivery route draws along real streets to a home pin
#   E. light end card: icon, wordmark, signature, stores
# Sound: the sister's voice + "Raindance" (motion_mix.py). No foley at all.
# Motion: long, eased moves (0.6 s and more), nothing on the metronome, no scene that restarts.
# usage: build_saas3.py <voice.json>   voice.json = [{"f": wav, "at": s, "w": [[word, start, end], ...]}, ...] (absolute times)
import json, os, sys, subprocess
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
TOOLS = os.path.dirname(os.path.abspath(__file__))
P = f"{SP}/hf/videos/pitup-saas3"; A = f"{P}/assets"
V = json.load(open(sys.argv[1]))
BED = os.environ.get("BED", f"{SP}/audio/raindance.wav"); OFF = float(os.environ.get("OFF", "54.126"))

def w(line, word):   # start time of the first word that begins with `word` in a voice line
    for x in V[line]["w"]:
        if x[0].lower().strip(".,").startswith(word): return round(x[1], 3)
    raise SystemExit(f"word {word} not found in line {line}: {[x[0] for x in V[line]['w']]}")
st = lambda i: round(V[i]["w"][0][1], 3)
end = lambda i: round(V[i]["w"][-1][2], 3)
EV = dict(a=st(0), habit=w(0, "habit"), tous=w(0, "tous"), ville=w(0, "ville"),
          b=st(1), btq=w(1, "boutiques"), vien=w(1, "viennent"),
          c=st(2), cho=w(2, "choisis"), cmd=w(2, "commandes"),
          d=st(3), liv=w(3, "livrons"), chez=w(3, "chez"), paie=w(3, "paies"), livr=w(3, "livraison"), dend=end(3),
          e=st(4), com=w(4, "commerce"), eend=end(4))
D = round(EV["eend"] + 3.2, 2)

# ---- sound: voice over the music (one continuous duck, linear gain), music fades out at the end
bed = f"{P}/bed.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(OFF), "-t", str(D + 0.5), "-i", BED, "-af",
                f"afade=t=in:d=0.08,afade=t=out:st={D - 2.0}:d=2.0", "-ar", "48000", "-ac", "2", bed], check=True)
subprocess.run(["python3", f"{TOOLS}/motion_mix.py", bed, f"{A}/mix_lin.wav", json.dumps([[x["f"], x["at"]] for x in V])], check=True)
# motion_mix stops at -1.5 dBTP with a linear gain (-15 LUFS here): +3 dB and a light peak limiter reach -14.3 LUFS, LRA 5.5 LU
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/mix_lin.wav", "-af", "volume=3dB,aresample=192000,alimiter=limit=0.79:level=false:attack=3:release=80,aresample=48000",
                "-ar", "48000", f"{A}/mix.wav"], check=True)

# ---- map, route (real streets, map_route.py), phone geometry
R = json.load(open(f"{P}/route.json"))
PW, PAD = 560, 22; SW = PW - 2 * PAD; SH = round(2532 * SW / 1170); PH = SH + 2 * PAD; PX, PY = (1080 - PW) // 2, 1180 - PH // 2
NL, DZ, PR = 9, 26, 86
LOGOS = [f"s{i:02d}" for i in range(12)]
PRODS = ["am95galets", "samba", "pull_rl", "rolex", "nb9060", "mocassins_cuir", "tees4", "polos_col"]
# products around the phone: (x, y, width, behind?) in screen px
PPOS = [(-30, 640, 250, 0), (840, 600, 230, 0), (-20, 1040, 220, 1), (860, 1010, 200, 1), (-30, 1420, 250, 0), (830, 1400, 240, 0), (60, 1760, 230, 1), (790, 1760, 230, 1)]
# logos start spread over the city, then gather in a ring around the tile
import math
START = [(160, 980), (900, 1060), (420, 1500), (760, 1680), (240, 1780), (980, 1430), (560, 1250), (110, 1340), (650, 920), (330, 1120), (860, 1830), (520, 1840)]
RING = [(540 + 390 * math.cos(2 * math.pi * k / 12 - math.pi / 2), 1180 + 390 * math.sin(2 * math.pi * k / 12 - math.pi / 2)) for k in range(12)]
HOUSE = ('<svg viewBox="0 0 24 24" width="44" height="44"><path d="M4 11.5 L12 5 L20 11.5 V20 H14.5 V15 H9.5 V20 H4 Z" fill="#ffffff"/></svg>')

def phone():
    def tone(j):
        v = int(120 + 95 * math.sin(math.pi * j / (NL - 1))); return f"rgb({v},{v + 2},{v + 6})"
    lay = "".join(f'<i class="ly" style="transform:translateZ({-DZ / 2 + DZ * j / (NL - 1):.2f}px);background:{tone(j)}"></i>' for j in range(NL))
    return (f'<div id="ph">{lay}<div class="bk" style="transform:translateZ({-DZ / 2 - .5}px) rotateY(180deg)"></div>'
            f'<b class="btn" style="top:230px;transform:translateX(-3px) rotateY(-90deg)"></b><b class="btn" style="top:330px;height:90px;transform:translateX(-3px) rotateY(-90deg)"></b>'
            f'<b class="btn" style="top:300px;height:140px;left:auto;right:-3px;transform:rotateY(90deg)"></b>'
            f'<div class="fr" style="transform:translateZ({DZ / 2 + .5}px)"><div class="scr"><img id="p1" src="assets/app/shopping.png" alt="">'
            f'<img id="p2" src="assets/app/store_2.png" alt=""><img id="p3" src="assets/app/product_2.png" alt=""></div><i class="isl"></i></div></div>')

LINES = [("Tu cherches", "un habit."), ("Tous les marchés", "de la ville."), ("Les boutiques", "viennent à toi."),
         ("Tu choisis,", "tu commandes."), ("Nous te livrons", "chez toi."), ("Tu paies", "à la livraison.")]
# when each line enters (line 1 then line 2) and leaves
TX = [(EV["a"], EV["habit"]), (EV["tous"], EV["ville"]), (EV["btq"] - .15, EV["vien"]), (EV["cho"] - .1, EV["cmd"]),
      (EV["liv"] - .15, EV["chez"]), (EV["paie"] - .1, EV["livr"])]
TOUT = [TX[1][0] - .05, TX[2][0] - .05, TX[3][0] - .05, EV["d"] - 1.2, TX[5][0] - .05, EV["e"] - .2]

doc = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-800.woff2);font-weight:800}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#f5f8fb;font-family:P,sans-serif;color:#0d1b2a}}
i.s{{font-family:S,serif;font-style:italic;font-weight:400;letter-spacing:0;color:#1f88c9}}
/* the city: real OSM map, the floor of the film */
#stage{{position:absolute;inset:0;perspective:1700px;perspective-origin:540px 700px}}
#mw{{position:absolute;inset:0;transform-origin:540px 1180px;transform-style:preserve-3d}}
#mi{{position:absolute;left:0;top:0;width:2160px;height:3840px;transform-origin:0 0}}
#mi img{{position:absolute;inset:0;width:2160px;height:3840px}}
#mi svg{{position:absolute;inset:0}}
#veil{{position:absolute;inset:0;background:#f5f8fb;opacity:0}}
/* window light drifting over everything: soft shadow bars */
#light{{position:absolute;left:-700px;top:-500px;width:2600px;height:3000px;pointer-events:none;mix-blend-mode:multiply;opacity:.55;
  background:repeating-linear-gradient(115deg,rgba(13,40,70,0) 0px,rgba(13,40,70,0) 260px,rgba(13,40,70,.16) 330px,rgba(13,40,70,.16) 420px,rgba(13,40,70,0) 490px,rgba(13,40,70,0) 620px);filter:blur(46px);z-index:30}}
#fade{{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(#f5f8fb 0%,#f5f8fb 52%,rgba(245,248,251,0) 100%);z-index:20}}
#brand{{position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center;align-items:center;gap:16px;z-index:25}}
#brand img:first-child{{height:60px}} #brand img:last-child{{height:48px}}
/* words: line 1 Poppins, line 2 serif accent, always at the same place */
.ln{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:26;opacity:0}}
.ln b{{display:block;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1.05}}
.ln i.s{{display:block;font-size:144px;line-height:1;margin-top:-4px;opacity:0}}
/* shops */
.lg{{position:absolute;left:0;top:0;width:200px;height:200px;margin:-100px 0 0 -100px;border-radius:50%;overflow:hidden;border:8px solid #ffffff;
  box-shadow:0 26px 50px rgba(13,40,70,.22);opacity:0;z-index:12}} .lg img{{width:100%;height:100%;display:block}}
#tile{{position:absolute;left:440px;top:1080px;width:200px;height:200px;border-radius:56px;background:#1f88c9;display:flex;align-items:center;justify-content:center;opacity:0;z-index:13}}
#tile img{{width:118px}}
/* phone */
#phw{{position:absolute;left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;perspective:2200px;z-index:14;opacity:0}}
#ph{{position:absolute;inset:0;transform-style:preserve-3d}}
.ly{{position:absolute;inset:0;border-radius:{PR}px}}
.bk{{position:absolute;inset:0;border-radius:{PR}px;background:linear-gradient(160deg,#5a5d63,#2f3136 60%,#45474c)}}
.btn{{position:absolute;left:-3px;width:6px;height:60px;border-radius:3px;background:#8b8e95}}
.fr{{position:absolute;inset:0;border-radius:{PR}px;background:#0d1b2a;padding:{PAD}px;box-shadow:0 0 0 2px #9a9da3}}
.scr{{position:relative;width:100%;height:100%;border-radius:{PR - PAD}px;overflow:hidden;background:#ffffff}}
.scr img{{position:absolute;left:0;top:0;width:100%;opacity:0}} .scr img:first-child{{opacity:1}}
.isl{{position:absolute;left:50%;top:{PAD + 18}px;width:150px;height:42px;margin-left:-75px;border-radius:21px;background:#0d1b2a}}
#phs{{position:absolute;left:{PX + 40}px;top:{PY + PH - 40}px;width:{PW - 80}px;height:80px;border-radius:50%;background:rgba(13,40,70,.28);filter:blur(30px);opacity:0;z-index:13}}
.pr{{position:absolute;opacity:0;filter:drop-shadow(0 26px 34px rgba(13,40,70,.25))}} .pr.bh{{z-index:13}} .pr.fw{{z-index:15}}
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
.osm{{position:absolute;right:40px;bottom:36px;font-weight:600;font-size:21px;color:#0d1b2a;opacity:0;z-index:22}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio>
<div id="stage"><div id="mw"><div id="mi"><img src="assets/osm.jpg" alt="">
 <svg viewBox="0 0 2160 3840" width="2160" height="3840"><path id="rt" d="{R["d"]}" fill="none" stroke="#1f88c9" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>
 <g id="shop" transform="translate({R["A"][0]} {R["A"][1]})" opacity="0"><circle r="30" fill="#1f88c9"/><circle r="12" fill="#ffffff"/></g>
 <g id="home" transform="translate({R["B"][0]} {R["B"][1]})" opacity="0"><g id="hg"><path d="M0 0 C -34 -38 -44 -60 -44 -80 A 44 44 0 1 1 44 -80 C 44 -60 34 -38 0 0 Z" fill="#1f88c9"/><g transform="translate(-22 -102)">{HOUSE}</g></g></g>
 <circle id="dot" r="22" fill="#ffffff" stroke="#1f88c9" stroke-width="10" opacity="0"/></svg></div></div>
 <div id="veil"></div></div>
<div class="osm" id="osm">© OpenStreetMap</div>
{"".join(f'<div class="lg" id="lg{k}"><img src="assets/logo/{n}.jpg" alt=""></div>' for k, n in enumerate(LOGOS))}
<div id="tile"><img src="assets/icon_white.png" alt=""></div>
{"".join(f'<img class="pr {"bh" if b else "fw"}" id="pr{k}" src="assets/prod/{n}.png" alt="" style="left:{x}px;top:{y}px;width:{wd}px">' for k, (n, (x, y, wd, b)) in enumerate(zip(PRODS, PPOS)))}
<div id="phs"></div><div id="phw">{phone()}</div>
<div id="fade"></div>
<div id="brand"><img src="assets/icon_blue.png" alt=""><img src="assets/logo_word_navy.png" alt=""></div>
{"".join(f'<div class="ln" id="ln{k}"><b>{a}</b><i class="s">{b}</i></div>' for k, (a, b) in enumerate(LINES))}
<div id="light"></div>
<div id="end"><img id="ic" src="assets/icon_blue.png" alt=""><img id="word" src="assets/logo_word_navy.png" alt="">
 <div id="tagl">Le commerce, <i class="s">simplement.</i></div><div id="url">pi-tup.com</div><div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o);
const EV={json.dumps(EV)}, D={D}, TX={json.dumps(TX)}, TOUT={json.dumps(TOUT)};
const START={json.dumps(START)}, RING={json.dumps([[round(x), round(y)] for x, y in RING])};
// light drifts over the whole film, one slow move
tl.fromTo("#light",{{x:-260,y:-80}},{{x:260,y:120,duration:D,ease:"none"}},0);
// brand from the first frame
tl.fromTo("#brand",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:.6,ease:"power2.out"}},0);
// words: line 1, then line 2 on its word; each pair leaves in a soft fade before the next, same place
TX.forEach(([a,b],k)=>{{
  tl.fromTo("#ln"+k,{{opacity:0,y:34,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power3.out"}}),a);
  tl.fromTo("#ln"+k+" i",{{opacity:0,y:28,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"power3.out"}}),b-.05);
  tl.to("#ln"+k,{{opacity:0,y:-24,filter:"blur(6px)",duration:.3,ease:"power2.in"}},TOUT[k]-.3); }});
// A. the city, tilted, the camera drifts slowly over it (one long move)
const MI=document.getElementById("mi");
const cam={{x:-300,y:-700,k:.62,cl:0}};
const put=()=>{{ let x=cam.x,y=cam.y; if(cam.cl){{ x=Math.min(0,Math.max(1080-cam.k*2160,x)); y=Math.min(0,Math.max(1920-cam.k*3840,y)); }}
  MI.style.transform=`translate(${{x}}px,${{y}}px) scale(${{cam.k}})`; }}; put();
tl.set("#mw",{{rotationX:46,scale:1.55,y:140}},0);
tl.to(cam,{{x:-640,y:-980,k:.7,duration:EV.b-0.0+.6,ease:"sine.inOut",onUpdate:put}},0);
tl.fromTo("#osm",{{opacity:0}},{{opacity:.55,duration:.6}},0);
// B. the shops rise from the city and gather around the tile
tl.to("#veil",{{opacity:.55,duration:1.4,ease:"sine.inOut"}},EV.b-.2);
tl.to("#mw",{{filter:"blur(3px)",duration:1.4,ease:"sine.inOut"}},EV.b-.2);
START.forEach(([x,y],k)=>{{ const t=EV.b-.1+k*.07;
  tl.set("#lg"+k,{{x:x,y:y}},0);
  tl.fromTo("#lg"+k,{{opacity:0,scale:.25}},E({{opacity:1,scale:.55,duration:.5,ease:"power2.out"}}),t);
  tl.to("#lg"+k,{{x:RING[k][0],y:RING[k][1],scale:1,duration:1.5,ease:"power3.inOut"}},t+.25); }});
tl.fromTo("#tile",{{opacity:0,scale:.6}},E({{opacity:1,scale:1,duration:.8,ease:"back.out(1.6)"}}),EV.vien-.2);
// the ring keeps turning slowly while it is there (a proxy angle drives all the logos)
const ring={{a:0}};
const spin=()=>{{ for(let k=0;k<12;k++){{ const ang=2*Math.PI*k/12-Math.PI/2+ring.a, r=390;
  if(ring.a>0) gsap.set("#lg"+k,{{x:540+r*Math.cos(ang),y:1180+r*Math.sin(ang)}}); }} }};
tl.to(ring,{{a:.45,duration:EV.c-(EV.b+2.5),ease:"sine.in",onUpdate:spin}},EV.b+2.5);
// C. the ring opens and fades, the phone rises with the real app, real products float around it
tl.to(".lg",{{scale:.4,opacity:0,duration:.5,ease:"power2.in",stagger:.02}},EV.c-.85);
tl.to("#tile",{{scale:.5,opacity:0,duration:.5,ease:"power2.in"}},EV.c-.75);
tl.fromTo("#phw",{{opacity:0,y:700}},E({{opacity:1,y:0,duration:1.1,ease:"power3.out"}}),EV.c-.2);
tl.fromTo("#phs",{{opacity:0}},E({{opacity:1,duration:.8}}),EV.c-.1);
tl.fromTo("#ph",{{rotationY:-24,rotationX:8}},E({{rotationY:10,rotationX:2,duration:EV.d-EV.c-.7,ease:"sine.inOut"}}),EV.c-.35);
document.querySelectorAll(".pr").forEach((p,k)=>{{ const t=EV.c+.05+k*.09;
  tl.fromTo(p,{{opacity:0,scale:.7,y:60}},E({{opacity:1,scale:1,y:0,duration:.8,ease:"back.out(1.4)"}}),t);
  tl.to(p,{{y:-26+(k%2)*52,rotation:(k%2?3:-3),duration:Math.max(.5,EV.d-1.5-t-.8),ease:"sine.inOut"}},t+.8); }});
tl.set("#p2",{{opacity:1}},EV.cho+.15); tl.fromTo("#p2",{{x:540}},E({{x:0,duration:.7,ease:"power3.inOut"}}),EV.cho+.15);
tl.set("#p3",{{opacity:1}},EV.cmd-.25); tl.fromTo("#p3",{{x:540}},E({{x:0,duration:.7,ease:"power3.inOut"}}),EV.cmd-.25);
// D. back down onto the city, flat now; the route draws along real streets to the home pin
tl.to(".pr",{{opacity:0,y:"+=120",duration:.6,ease:"power2.in",stagger:.03}},EV.d-1.5);
tl.to("#phw",{{opacity:0,y:240,scale:.8,duration:.7,ease:"power2.in"}},EV.d-1.5); tl.to("#phs",{{opacity:0,duration:.5}},EV.d-1.5);
tl.to("#veil",{{opacity:0,duration:1.0,ease:"sine.inOut"}},EV.d-1.4); tl.to("#mw",{{filter:"blur(0px)",duration:1.0}},EV.d-1.4);
tl.to("#mw",{{rotationX:0,scale:1,y:0,duration:1.3,ease:"power3.inOut"}},EV.d-1.4);
const rt=document.getElementById("rt"), L=rt.getTotalLength(), K=.8, FX=540, FY=1180;
rt.style.strokeDasharray=L; rt.style.strokeDashoffset=L;
const p0=rt.getPointAtLength(0);
tl.set(cam,{{cl:1}},EV.d-1.4);
tl.to(cam,{{x:FX-K*p0.x,y:FY-K*p0.y,k:K,duration:1.3,ease:"power3.inOut",onUpdate:put}},EV.d-1.4);
tl.to("#shop",{{opacity:1,duration:.4}},EV.d-.45); tl.set("#rt",{{opacity:1}},EV.d-.25); tl.to("#dot",{{opacity:1,duration:.3}},EV.d-.25);
const ride={{v:0}}, RA=EV.d-.2, RB=EV.livr;
tl.fromTo(ride,{{v:0}},E({{v:1,duration:RB-RA,ease:"power1.inOut",onUpdate:()=>{{
  const q=rt.getPointAtLength(ride.v*L); rt.style.strokeDashoffset=L*(1-ride.v);
  const d=document.getElementById("dot"); d.setAttribute("cx",q.x); d.setAttribute("cy",q.y);
  // the camera follows the head of the route, softly
  cam.x=FX-K*q.x; cam.y=FY-K*q.y; put(); }}}}),RA);
tl.to("#home",{{opacity:1,duration:.3}},RB-.5);
tl.fromTo("#hg",{{scale:.3}},E({{scale:1,duration:.7,ease:"back.out(2)",transformOrigin:"0px 0px"}}),RB-.5);
tl.to("#dot",{{opacity:0,duration:.3}},RB);
tl.to(cam,{{k:.7,duration:EV.e-RB+.4,ease:"sine.inOut",onUpdate:put}},RB);
// E. end card
tl.to("#end",{{opacity:1,duration:.7,ease:"power2.inOut"}},EV.e-.3);
tl.fromTo("#ic",{{scale:.6,opacity:0}},E({{scale:1,opacity:1,duration:.8,ease:"back.out(1.6)"}}),EV.e-.1);
tl.fromTo("#word",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.7,ease:"power3.out"}}),EV.e+.25);
tl.fromTo("#tagl",{{opacity:0,y:30,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.7,ease:"power3.out"}}),EV.com-.1);
tl.fromTo("#url",{{opacity:0}},E({{opacity:.8,duration:.6}}),EV.eend+.2);
tl.fromTo("#avail",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.6,ease:"power3.out"}}),EV.eend+.4);
tl.fromTo("#stores",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.7,ease:"power3.out"}}),EV.eend+.55);
tl.to("#brand",{{opacity:0,duration:.4}},EV.e-.3); tl.to("#osm",{{opacity:0,duration:.4}},EV.e-.3);
tl.set({{}},{{}},D); window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>'''
open(f"{P}/index.html", "w").write(doc)
print("D", D, {k: v for k, v in EV.items()})
