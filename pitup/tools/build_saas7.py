# PitUp motion "SaaS" v7 (3 Dec. 2026). v6 feedback: the new first line ran faster than the others; the 3 sound effects
# "servent à rien" and fell at the wrong moments; the hook products were too loud in colour.
# v7 = the whole voice from one batch (same pace), a hook closer to his proven one ("tu le trouves"), his own taste photos plus
# young-style catalogue items in the hook, and sounds that follow what the eye sees: a typing sound when a line writes itself,
# one small drop when a product arrives, nothing anywhere else. The sounds come from the 4 videos he sent as "les bruitages d'ici".
# --- v6 notes below ---
# PitUp motion "SaaS" v6 (3 Dec. 2026). v5 was refused on two points: the sound effects (taken from the platform noises at the start
# of the reels, and odd sounds) and the hook ("pas un bon hook"). His proven hook (10K views): "À Lubumbashi, tu peux trouver tout ce que tu veux".
# v6 = v5 pictures, a new first line that names the city and makes a promise, the music from the first frame, and only 3 sound effects
# on 3 key moments, cut from his motion design references (never from the first second of a reel).
# --- v5 notes below ---
# PitUp motion "SaaS" v5 (3 Dec. 2026), after the v4 score "6/10 ... jouer sur le son (effets sonores) et des animations plus sophistiquées".
# Same angle and same voice as v4 (the shops of Lubumbashi are the heroes). What changes is the finish:
#   motion  - a real 3D camera over the wall of shop logos: it opens close on one logo, pulls back to the whole wall
#             laid on a plane in depth, and comes back at the end from high above;
#           - the products fly in from deep space (z) and settle with a soft spring, then they are pulled into the phone;
#           - the shop logos orbit the realistic phone in 3D, in front of and behind it;
#           - "tu commandes": one tap on the real "Acheter maintenant" button, and the Congo shirt rises out of the screen,
#             then leaves the frame ("nous te livrons");
#           - "fait grandir": a wave runs across the wall from the centre.
#   sound   - the r07 pattern (3 Dec. references): voice and sound effects alone at first, the music drops in on "d'ici";
#           - 9 sound effects, each on a real gesture, all taken from his reference videos (sfx/ref28 and sfx/ig03, off the repo).
# usage: build_saas5.py <voice.json>   (voice.json of v4: [{"f": wav, "at": s, "w": [[word, start, end], ...]}, ...])
import json, math, os, re, sys, subprocess
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
TOOLS = os.path.dirname(os.path.abspath(__file__))
P = f"{SP}/hf/videos/pitup-saas7"; A = f"{P}/assets"
V = json.load(open(sys.argv[1]))
BED = os.environ.get("BED", f"{SP}/audio/raindance.wav"); OFF = float(os.environ.get("OFF", "54.126"))
SFX = os.environ.get("SFXDIR", f"{SP}/sfx")

norm = lambda s: re.sub(r"[^a-zàâçéèêëîïôûùüÿ]", "", s.lower().replace("’", "'").split("'")[-1])
def w(line, word, nth=0):   # start of the nth word of a voice line that begins with `word` (apostrophes and punctuation ignored)
    for x in V[line]["w"]:
        if norm(x[0]).startswith(word):
            if nth == 0: return round(x[1], 3)
            nth -= 1
    raise SystemExit(f"word {word} not found in line {line}: {[x[0] for x in V[line]['w']]}")
st = lambda i: round(V[i]["w"][0][1], 3)
end = lambda i: round(V[i]["w"][-1][2], 3)
EV = dict(a=st(0), lub=w(0, "lub"), tout=w(0, "tout"), trouv=w(0, "tu", 1), logo=w(0, "une"), ici=w(0, "ici"), aend=end(0),
          b=st(1), chau=w(1, "chaussures"), mail=w(1, "maillots"), parf=w(1, "parfums"), lun=w(1, "lunettes"), bend=end(1),
          c=st(2), sur=w(2, "sur"), par=w(2, "par"), jeun=w(2, "jeunes"), lush=w(2, "lu"), cend=end(2),
          d=st(3), cmd=w(3, "commandes"), livr=w(3, "livrons"), dend=end(3),
          e=st(4), gran=w(4, "grandir"), btq=w(4, "boutique"), eend=end(4),
          f=st(5), com=w(5, "commerce"), fend=end(5))
D = round(EV["fend"] + 3.2, 2)
T0 = 0.0                                          # v6: the music plays from the first frame
PA, PZ = round(EV["c"] - .35, 3), round(EV["e"] - .45, 3)   # the phone is on screen between PA and PZ + .7
TAP, LIFT, GONE = round(EV["cmd"] + .3, 3), round(EV["livr"] - .35, 3), round(EV["e"] - .62, 3)

# ---- sound effects follow the picture (his rule of 3 Dec.): typing while a line writes itself, one drop per product that arrives.
# v7 cut its sounds out of finished motions (music hits under them): he called them "fake", "bruits de marteau".
# v8 takes them from the sound packs he sent (sfx/s8, off the repo): named sounds played alone on silence.
# typing = 4 single key presses of the "typing" sound (pack t3); drop = "UI Pop" (pack u4, a bubble pop). Env TYPE / DROP override them.
# v8 was refused too ("tu n'as pas reproduit fidèlement"): the keys were chopped into 90 ms bits and every effect sat 6-7 dB under
# the music. v9 lays each sound whole, as recorded in his pack, and ducks the music under it so the sound is heard as it is.
TYPE = os.environ.get("TYPE", "s8/typing_full.wav").split(",")   # one whole "typing" per line that writes itself
DROP = os.environ.get("DROP", "s8/uipop_full.wav").split(",")    # one whole "UI Pop" per product that arrives
CPS = .045                                         # one letter every 45 ms when a line writes itself
TYPED = ["A1", "A2", "D"]                          # the lines that write themselves (bold part only)
FLY = ["g_am95b", "g_corteiz", "shox", "g_samba", "g_halfzip", "balen", "g_penny", "g_teesg"]
FS0, FD = .62, 1.6                                 # first product appears when "À Lubumbashi," is written
FX = []
if not os.environ.get("NOSOUND"):
    os.makedirs(A, exist_ok=True)
    bed = f"{P}/bed.wav"   # silence until T0, then the music from its downbeat
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(OFF), "-t", str(D + 0.5 - T0), "-i", BED, "-af",
                    f"afade=t=in:d=0.02,adelay={int(T0 * 1000)}:all=1,afade=t=out:st={D - 2.0}:d=2.0", "-ar", "48000", "-ac", "2", bed], check=True)
    # voice + music + effects are mixed at the end of the file, once every effect time is known (the music ducks under each effect)

# ---- the wall: 14 real shop logos on a plane, rows of 4 and 3; logo 5 is the one the camera opens on
COLS = [[150, 410, 670, 930], [280, 540, 800]]
WALL = [(x, 860 + r * 290) for r in range(4) for x in COLS[r % 2]][:14]
HERO = 5; HX, HY = WALL[HERO]
ORDER = sorted(range(len(WALL)), key=lambda k: math.hypot(WALL[k][0] - HX, WALL[k][1] - HY))   # from the hero outward
DIST = {k: math.hypot(WALL[k][0] - HX, WALL[k][1] - HY) for k in range(len(WALL))}
# the hook: real PitUp products (pi-tup.com, cut out) fly from deep space past the camera on "tout ce que tu cherches"
FPOS = [(300, 1080), (790, 980), (290, 1460), (800, 1440), (540, 1250), (330, 820), (780, 1650), (560, 760)]
FEND = EV["logo"] - .05
PRE = 2                                            # two products are already on their way at frame 0 (silent): the first frame is never empty
FS = round((FEND - .5 - FS0) / (len(FLY) - PRE - 1), 3)  # the others arrive one by one until "une boutique", each with its drop
FT = [-.7, -.35] + [round(FS0 + k * FS, 3) for k in range(len(FLY) - PRE)]
ORB = ["w00", "w03", "w07", "w09", "w12", "w13"]   # logos that orbit the phone
# ---- four real products of four real shops (pi-tup.com, cut out): product, shop name, shop logo or None
CAR = [("weston3", "Soulier d’or", None), ("rdc", "MekorStore", "w12"), ("kayali", "Natty boutique", None), ("rb3", "KY SHOP Accessories", "w11")]
CATS = ["chaussures,", "maillots,", "parfums,", "lunettes."]
CELL = [(290, 760), (790, 760), (290, 1260), (790, 1260)]

# ---- the realistic phone of build_launch3.py (same as v4)
PW, PH, PR, DZ, BZ = 500, 1046, 80, 44, 18
PX, PY = (1080 - PW) // 2, 740
NL = 20
SW = PW - 2 * BZ; SK = SW / 1290                     # the screen captures are 1290 px wide
BUY = (round(1040 * SK), round(2640 * SK))           # centre of "Acheter maintenant" on rdc.jpg
SHIRT = (PX + BZ + round(645 * SK), PY + BZ + round(980 * SK))   # centre of the product photo on rdc.jpg, in page px
def phone():
    def tone(j):
        v = int(120 + 95 * math.sin(math.pi * j / (NL - 1))); return f"rgb({v},{v + 2},{v + 6})"
    lay = "".join(f'<i class="ly" style="transform:translateZ({-DZ / 2 + DZ * j / (NL - 1):.2f}px);background:{tone(j)}"></i>' for j in range(NL))
    return (f'<div class="sh3" id="H"></div><div class="p3" id="PB">{lay}'
            f'<div class="bk" style="transform:translateZ({-DZ / 2 - .5}px) rotateY(180deg)"><b class="cam"><i></i><i></i><i></i></b></div>'
            f'<b class="btn" style="top:230px;transform:translateX(-3px) rotateY(-90deg)"></b><b class="btn" style="top:340px;height:92px;transform:translateX(-3px) rotateY(-90deg)"></b>'
            f'<b class="btn r" style="top:310px;height:150px;transform:translateX({PW - DZ * .6 + 3}px) rotateY(90deg)"></b>'
            f'<div class="fr" style="transform:translateZ({DZ / 2 + .5}px)"></div></div>'
            f'<div class="scr3" id="PS"><img id="s1" src="assets/app/market.jpg" alt=""><img id="s2" src="assets/app/mekor.jpg" alt=""><img id="s3" src="assets/app/rdc.jpg" alt="">'
            f'<b id="tap" style="left:{BUY[0]}px;top:{BUY[1]}px"></b></div>'
            f'<div class="g3" id="PG"><b class="isl"></b></div>')

LN = [("A1", "À Lubumbashi,", "tout ce que tu cherches,", 0.0, EV["tout"] - .1, EV["trouv"] - .12),
      ("A2", "tu le trouves dans", "une boutique d’ici.", EV["trouv"] - .12, EV["logo"] - .1, EV["b"] - .25),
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
#light{{position:absolute;left:-700px;top:-500px;width:2600px;height:3000px;pointer-events:none;mix-blend-mode:multiply;opacity:.45;
  background:repeating-linear-gradient(115deg,rgba(13,40,70,0) 0px,rgba(13,40,70,0) 260px,rgba(13,40,70,.15) 330px,rgba(13,40,70,.15) 420px,rgba(13,40,70,0) 490px,rgba(13,40,70,0) 620px);filter:blur(46px);z-index:30}}
#fade{{position:absolute;left:0;right:0;top:0;height:700px;background:linear-gradient(#f5f8fb 0%,#f5f8fb 55%,rgba(245,248,251,0) 100%);z-index:20}}
#brand{{position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center;align-items:center;gap:16px;z-index:25}}
#brand img:first-child{{height:60px}} #brand img:last-child{{height:48px}}
.ln{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:26;opacity:0}}
.ln b{{display:block;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1.05}}
.ln i.s{{display:block;font-size:144px;line-height:1;margin-top:-4px;opacity:0}}
#ln0{{opacity:1}} #ln0 i.s{{font-size:89px;margin-top:6px}} #ln1 i.s{{font-size:89px;margin-top:6px}}
.ch{{display:none}} .cur{{display:inline-block;width:6px;height:78px;margin-left:6px;vertical-align:-8px;background:#1f88c9;opacity:0}}
#lnB{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:26;opacity:0}}
#lnB b{{display:block;font-weight:800;font-size:89px;letter-spacing:-.035em;line-height:1.05}}
#lnB i.s{{position:absolute;left:0;right:0;top:89px;font-size:144px;line-height:1;opacity:0}}
/* the wall of shops, laid on a plane: the camera moves the plane; far rows melt into the background */
#wall{{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:5;
  -webkit-mask-image:linear-gradient(rgba(0,0,0,0) 30%,#000 52%);mask-image:linear-gradient(rgba(0,0,0,0) 30%,#000 52%)}}
.lg{{position:absolute;left:0;top:0;width:230px;height:230px;margin:-115px 0 0 -115px;border-radius:50%;overflow:hidden;border:8px solid #ffffff;
  box-shadow:0 24px 48px rgba(13,40,70,.2);opacity:0;background:#ffffff}} .lg img{{width:100%;height:100%;display:block}}
#sheen{{position:absolute;left:-600px;top:600px;width:420px;height:1500px;transform:rotate(18deg);pointer-events:none;z-index:7;opacity:0;mix-blend-mode:screen;
  background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));filter:blur(30px)}}
.fly{{position:absolute;left:0;top:0;width:420px;height:420px;margin:-210px 0 0 -210px;object-fit:contain;opacity:0;z-index:11;filter:drop-shadow(0 30px 40px rgba(13,40,70,.28))}}
#veil{{position:absolute;inset:0;background:#f5f8fb;opacity:0;z-index:6}}
/* products: each one flies in from depth */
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
.scr3,.g3{{position:absolute;left:{PX + BZ}px;top:{PY + BZ}px;width:{SW}px;height:{PH - 2 * BZ}px;border-radius:{PR - BZ}px;opacity:0;z-index:15;
  transform-origin:{PW / 2 - BZ}px {PH / 2 - BZ}px;overflow:hidden;background:#ffffff}}
.scr3 img{{position:absolute;left:0;top:0;width:100%;opacity:0}} .scr3 img:first-child{{opacity:1}}
#tap{{position:absolute;width:90px;height:90px;margin:-45px 0 0 -45px;border-radius:50%;background:rgba(31,136,201,.35);border:3px solid rgba(255,255,255,.9);opacity:0}}
.g3{{z-index:16;background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.22) 42%,rgba(255,255,255,0) 55%);background-size:300% 100%}}
.g3 .isl{{position:absolute;left:50%;top:18px;width:140px;height:40px;margin-left:-70px;border-radius:20px;background:#050506}}
.sh3{{position:absolute;left:{PX + 30}px;top:{PY + PH - 24}px;width:{PW - 60}px;height:64px;border-radius:50%;background:rgba(13,40,70,.35);filter:blur(26px);opacity:0;z-index:13}}
/* the shops orbiting the phone */
.ob{{position:absolute;left:0;top:0;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;overflow:hidden;border:6px solid #ffffff;
  box-shadow:0 18px 32px rgba(13,40,70,.22);opacity:0;background:#ffffff}} .ob img{{width:100%;height:100%;display:block}}
/* the shirt that rises out of the screen */
#shirt{{position:absolute;left:{SHIRT[0]}px;top:{SHIRT[1]}px;width:560px;margin:-245px 0 0 -280px;opacity:0;z-index:19;filter:drop-shadow(0 40px 46px rgba(13,40,70,.3))}}
#shirt img{{width:100%;display:block}}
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
<div id="sheen"></div>
{"".join(f'<img class="fly" id="fl{k}" src="assets/fly/{n}.png" alt="" style="left:{x}px;top:{y}px">' for k, (n, (x, y)) in enumerate(zip(FLY, FPOS)))}
<div id="veil"></div>
{"".join(f'<div class="it" id="it{k}" style="left:{CELL[k][0]}px;top:{CELL[k][1]}px"><img class="p" src="assets/prod/{p}.png" alt=""><div class="pill">' + (f'<img src="assets/logo/{l}.jpg" alt="">' if l else '<u></u>') + f'{n}</div></div>' for k, (p, n, l) in enumerate(CAR))}
{phone()}
{"".join(f'<div class="ob" id="ob{k}"><img src="assets/logo/{l}.jpg" alt=""></div>' for k, l in enumerate(ORB))}
<div id="shirt"><img src="assets/prod/rdc.png" alt=""></div>
<div id="fade"></div>
<div id="brand"><img src="assets/icon_blue.png" alt=""><img src="assets/logo_word_navy.png" alt=""></div>
{"".join(f'<div class="ln" id="ln{k}"><b>' + ("".join(f'<span class="ch">{c}</span>' for c in a) + '<span class="cur"></span>' if n in TYPED else a) + f'</b><i class="s">{b}</i></div>' for k, (n, a, b, *_r) in enumerate(LN))}
<div id="lnB"><b>Des</b>{"".join(f'<i class="s" id="cat{k}">{c}</i>' for k, c in enumerate(CATS))}</div>
<div id="light"></div>
<div id="end"><img id="ic" src="assets/icon_blue.png" alt=""><img id="word" src="assets/logo_word_navy.png" alt="">
 <div id="tagl">Le commerce, <i class="s">simplement.</i></div><div id="url">pi-tup.com</div><div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o);
const EV={json.dumps(EV)}, D={D}, LN={json.dumps([x[3:] for x in LN])}, TYPEDK={json.dumps([k for k, x in enumerate(LN) if x[0] in TYPED])}, CPS={CPS}, T0={T0}, PA={PA}, PZ={PZ}, TAP={TAP}, LIFT={LIFT}, GONE={GONE};
const ORDER={json.dumps(ORDER)}, DIST={json.dumps({k: round(v) for k, v in DIST.items()})};
tl.fromTo("#light",{{x:-260,y:-80}},{{x:260,y:120,duration:D,ease:"none"}},0);
tl.set("#brand",{{opacity:1}},0);
// words: line 1, then the accent on its word; each pair leaves softly before the next, always at the same place
LN.forEach(([a,b,o],k)=>{{
  if(TYPEDK.includes(k)){{   // the bold part writes itself, letter by letter, with a cursor
    if(a>0) tl.set("#ln"+k,{{opacity:1}},a);
    const CH=[...document.querySelectorAll("#ln"+k+" .ch")], CU=document.querySelector("#ln"+k+" .cur");
    tl.set(CU,{{opacity:1}},a); CH.forEach((c,j)=>{{ tl.set(c,{{display:"inline"}},a+.05+j*CPS); }});
    tl.to(CU,{{opacity:0,duration:.08}},a+.05+CH.length*CPS+.25);
  }} else if(a>0) tl.fromTo("#ln"+k,{{opacity:0,y:34,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power3.out"}}),a);
  tl.fromTo("#ln"+k+" i",{{opacity:0,y:28,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"power3.out"}}),b);
  tl.to("#ln"+k,{{opacity:0,y:-24,filter:"blur(6px)",duration:.3,ease:"power2.in"}},o-.3); }});
// A. the camera: close on one shop logo, then it pulls back and tilts the wall into depth, then glides
gsap.set("#wall",{{transformOrigin:"{HX}px {HY}px",transformPerspective:1700}});
// the hook: the products of the shops fly toward the camera, already moving on the first frame
const FL=[...document.querySelectorAll(".fly")], FD={FD}, FT={json.dumps(FT)}, FEND={FEND}, Z0=-2600, Z1=220;
FL.forEach((el,k)=>{{ let t=FT[k], z0=Z0, d=FD, t0=t;
  if(t<0){{ z0=Z0+(Z1-Z0)*(-t/FD); d=FD+t; t=0; }}
  d=Math.min(d,FEND-t);
  tl.fromTo(el,{{z:z0,rotationY:(k%2?-24:24),rotationZ:(k%2?8:-8),transformPerspective:1100}},
    {{z:z0+(Z1-Z0)*(d/FD),rotationY:0,rotationZ:0,duration:d,ease:"none"}},t);
  tl.fromTo(el,{{opacity:t0<0?1:0}},{{opacity:1,duration:t0<0?.05:.2,ease:"sine.out"}},t);
  tl.to(el,{{opacity:0,duration:.3,ease:"sine.in"}},t+d-.3); }});
tl.fromTo("#wall",{{scale:2.3,rotationX:0,y:-80}},E({{scale:2.15,duration:.4,ease:"sine.out"}}),EV.logo-.3);
tl.fromTo("#lg{HERO}",{{opacity:0,scale:.55}},E({{opacity:1,scale:1,duration:.45,ease:"back.out(1.7)"}}),EV.logo-.3);
tl.to("#wall",{{scale:1,rotationX:36,y:-60,duration:1.35,ease:"power3.inOut"}},EV.logo+.1);
ORDER.slice(1).forEach((k,i)=>{{ tl.fromTo("#lg"+k,{{opacity:0,scale:.8}},E({{opacity:1,scale:1,duration:.6,ease:"power2.out"}}),EV.logo+.25+DIST[k]/1400); }});
tl.to("#wall",{{rotationX:26,y:-150,scale:1.06,duration:EV.b+.6-(EV.logo+1.45),ease:"sine.inOut"}},EV.logo+1.45);
// once the whole wall is there: one pass of light across it
tl.fromTo("#sheen",{{x:0,opacity:0}},E({{x:2000,opacity:1,duration:1.3,ease:"power1.inOut"}}),EV.logo+.9);
tl.to("#sheen",{{opacity:0,duration:.3}},EV.logo+1.95);
// B. the products fly in from depth and settle with a soft spring; the grid fills up on the words
const T=[EV.chau,EV.mail,EV.parf,EV.lun];
tl.to("#veil",{{opacity:.9,duration:.9,ease:"sine.inOut"}},EV.b-.35);
tl.to("#wall",{{filter:"blur(6px)",duration:.9,ease:"sine.inOut"}},EV.b-.35);
tl.fromTo("#lnB",{{opacity:0,y:34,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power3.out"}}),EV.b-.05);
T.forEach((t,k)=>{{
  tl.fromTo("#it"+k,{{opacity:0,z:-1500,rotationY:(k%2?-38:38),rotationX:12,transformPerspective:1600}},
    E({{opacity:1,z:0,rotationY:0,rotationX:0,duration:.95,ease:"back.out(1.25)"}}),t-.25);
  tl.fromTo("#cat"+k,{{opacity:0,y:28,filter:"blur(8px)"}},E({{opacity:1,y:0,filter:"blur(0px)",duration:.45,ease:"power3.out"}}),t-.08);
  if(k<3) tl.to("#cat"+k,{{opacity:0,y:-20,filter:"blur(6px)",duration:.25,ease:"power2.in"}},T[k+1]-.3); }});
tl.fromTo(".it",{{yPercent:0}},E({{yPercent:-4,duration:EV.c-T[0],ease:"sine.inOut"}}),T[0]);
// the products are pulled into the rising phone
const CX={json.dumps([c[0] for c in CELL])}, CY={json.dumps([c[1] + 240 for c in CELL])};
document.querySelectorAll(".it").forEach((el,k)=>{{
  tl.to(el,{{x:540-CX[k],y:{PY + PH // 2}-CY[k],z:-300,scale:.2,opacity:0,duration:.6,ease:"power2.in"}},EV.c-.62+k*.05); }});
tl.to("#lnB",{{opacity:0,y:-24,filter:"blur(6px)",duration:.3,ease:"power2.in"}},EV.c-.2);
tl.to("#wall",{{opacity:0,duration:.6}},EV.c-.35);
// C-D. the realistic phone: one state drives the body, the screen and the glass, so they stay locked together
const PB=document.getElementById("PB"), PS=document.getElementById("PS"), PG=document.getElementById("PG"), H=document.getElementById("H");
const ph={{y:1100,rx:16,ry:-40,rz:-7,sc:.94}};
const TR=()=>"perspective(2600px) translate3d(0,"+ph.y+"px,0) rotateX("+ph.rx+"deg) rotateY("+ph.ry+"deg) rotateZ("+ph.rz+"deg) scale("+ph.sc+")";
const pp=()=>{{ const t=TR(); PB.style.transform=t; PS.style.transform=t+" translateZ({DZ / 2 + 1}px)"; PG.style.transform=t+" translateZ({DZ / 2 + 1.5}px)";
  PG.style.backgroundPosition=(110-(ph.ry+40)*2.2)+"% 0"; H.style.transform="translateY("+ph.y*0.9+"px) scaleX("+(1-Math.abs(ph.ry)/160)+")"; }};
pp();
[PB,PS,PG,H].forEach((el)=>{{ tl.set(el,{{opacity:1}},PA); }});
tl.fromTo(ph,{{y:1100,rx:16,ry:-40,rz:-7,sc:.94}},E({{y:0,rx:8,ry:-26,rz:0,sc:1,duration:.9,ease:"expo.out",onUpdate:pp}}),PA);
tl.fromTo(ph,{{rx:8,ry:-26}},E({{rx:4,ry:22,duration:TAP-.35-(PA+.9),ease:"sine.inOut",onUpdate:pp}}),PA+.9);
tl.to(ph,{{rx:2,ry:4,duration:.6,ease:"power2.inOut",onUpdate:pp}},TAP-.35);   // faces the viewer for the tap
tl.to(ph,{{rx:6,ry:-16,duration:PZ-(TAP+.25),ease:"sine.inOut",onUpdate:pp}},TAP+.25);
tl.to(ph,{{y:1150,rx:14,ry:-30,rz:-6,sc:.94,duration:.7,ease:"power2.in",onUpdate:pp}},PZ);
[PB,PS,PG,H].forEach((el)=>{{ tl.set(el,{{opacity:0}},PZ+.7); }});
// the screens: market -> the MekorStore page -> the Congo shirt
tl.set("#s2",{{opacity:1}},EV.lush-.1); tl.fromTo("#s2",{{x:{SW}}},E({{x:0,duration:.7,ease:"power3.inOut"}}),EV.lush-.1);
tl.set("#s3",{{opacity:1}},EV.cmd-.15); tl.fromTo("#s3",{{x:{SW}}},E({{x:0,duration:.7,ease:"power3.inOut"}}),EV.cmd-.15);
// the shops orbit the phone: in front of it they pass over, behind it they pass under
const OB=[...document.querySelectorAll(".ob")], orb={{a:0,o:0}};
const po=()=>{{ OB.forEach((el,k)=>{{ const th=orb.a+k*Math.PI*2/OB.length, c=Math.cos(th), s=Math.sin(th);
  const sc=.78+.3*(c+1)/2; el.style.transform="translate("+(540+455*s)+"px,"+(1330+120*c)+"px) scale("+sc+")";
  el.style.zIndex=c>0?17:12; el.style.opacity=orb.o*(.55+.45*(c+1)/2); el.style.filter="blur("+((1-c)*1.6).toFixed(2)+"px)"; }}); }};
po();
tl.fromTo(orb,{{a:-.6}},E({{a:-.6+Math.PI*1.15,duration:EV.d-.2-(PA+.6),ease:"none",onUpdate:po}}),PA+.6);
tl.fromTo(orb,{{o:0}},E({{o:1,duration:.6,ease:"sine.out",onUpdate:po}}),PA+.6);
tl.to(orb,{{o:0,duration:.45,ease:"sine.in",onUpdate:po}},EV.d-.65);
// D. one tap on the real "Acheter maintenant" button, then the shirt rises out of the screen and leaves: we deliver
tl.fromTo("#tap",{{opacity:.9,scale:.3}},E({{opacity:0,scale:1.6,duration:.55,ease:"power2.out"}}),TAP);
tl.fromTo("#shirt",{{opacity:0,scale:.62,y:0,z:0,rotationY:0,transformPerspective:1500}},
  E({{opacity:1,scale:.92,y:-200,z:160,rotationY:-14,duration:.85,ease:"back.out(1.3)"}}),LIFT);
tl.to("#shirt",{{rotationY:10,y:-225,duration:GONE-(LIFT+.85),ease:"sine.inOut"}},LIFT+.85);
tl.to("#shirt",{{x:900,y:-330,rotationZ:14,z:260,duration:.55,ease:"power3.in"}},GONE);
tl.set("#shirt",{{opacity:0}},GONE+.56);
// E. the wall comes back from high above; on "grandir" a wave runs across it from the centre
tl.set("#wall",{{filter:"blur(0px)"}},EV.e-.4);
tl.to("#veil",{{opacity:0,duration:.8,ease:"sine.inOut"}},EV.e-.3);
tl.fromTo("#wall",{{opacity:0}},E({{opacity:1,duration:.7,ease:"sine.out"}}),EV.e-.3);
tl.fromTo("#wall",{{scale:1.55,rotationX:62,y:260}},E({{scale:.94,rotationX:30,y:-40,duration:EV.f-EV.e+.3,ease:"sine.inOut"}}),EV.e-.3);
document.querySelectorAll(".lg").forEach((el,k)=>{{
  tl.fromTo(el,{{scale:1}},E({{scale:1.16,duration:.35,ease:"power2.out"}}),EV.gran-.05+DIST[k]/2400);
  tl.to(el,{{scale:1.05,duration:.7,ease:"sine.inOut"}},EV.gran+.3+DIST[k]/2400); }});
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
# typing: one key per letter of each typed line, the samples alternate; a drop when each product appears (hook) or lands (B)
NOFX = bool(os.environ.get("NOFX"))   # 3 Dec.: deliver without effects when asked
if not os.environ.get("NOSOUND"):
    import numpy as np, soundfile as sf
    if not NOFX:
        for n, a_, b_, s0, *_r in LN:
            # sparse clicks: peak-normalised at -2 most clicks were masked by the voice; at +5 most clear the mix by 3-19 dB
            if n in TYPED: FX.append((TYPE[0], s0 + .05, 0.0, float(os.environ.get("TYPEG", "5"))))
        for k, t in enumerate(FT):
            if t > 0: FX.append((DROP[k % len(DROP)], t + .04, 0.0, -3))
        for k, t in enumerate([EV["chau"], EV["mail"], EV["parf"], EV["lun"]]): FX.append((DROP[k % len(DROP)], t + .2, 0.0, -3))
    # duck the music by 9 dB under every effect (20 ms ramps), so the effect is heard whole and not masked by the beat
    b, sr = sf.read(f"{P}/bed.wav", dtype="float32"); g = np.ones(len(b), np.float32)
    for f, t, o, _g in FX:
        ln = sf.info(f"{SFX}/{f}").duration; i0, i1 = int((t - o - .03) * sr), int((t - o + ln) * sr)
        g[max(0, i0):max(0, i1)] = np.minimum(g[max(0, i0):max(0, i1)], 10 ** (-9 / 20))
    k = int(.02 * sr); g = np.convolve(g, np.ones(k) / k, mode="same").astype(np.float32)
    sf.write(f"{P}/bed_duck.wav", b * g[:, None], sr)
    subprocess.run(["python3", f"{TOOLS}/motion_mix.py", f"{P}/bed_duck.wav", f"{A}/mix_lin.wav", json.dumps([[x["f"], x["at"]] for x in V])], check=True)
    subprocess.run([f"/home/user/voxcpm/.venv/bin/python", f"{TOOLS}/fx_mix.py", f"{A}/mix_lin.wav.raw.wav", f"{A}/mix.wav",
                    json.dumps([[f"{SFX}/{f}", t - o, g] for f, t, o, g in FX])], check=True)
print("FX", len(FX), "FT", FT)
print("D", D, "T0", T0, "PA", PA, "PZ", PZ, "TAP", TAP, "LIFT", LIFT, "GONE", GONE)
