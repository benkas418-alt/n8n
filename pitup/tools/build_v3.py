# PitUp motion v3 (28 Nov. 2026): the solo motion rebuilt on the founder's Instagram references (Lumo, Bitstack, Holo).
# What they do and what is taken here:
#   Lumo: a mini story of the problem before the brand ("ready to pay… the network goes off… What if…? Meet Lumo"),
#         photos in large cards with soft organic shapes behind, a word wheel over city images ("At the market. In Lagos.").
#   Bitstack: phone notifications posed over the scene, an object in place of a word, a marker line through words.
#   Holo: products that flicker fast, a dot before the active word of a list.
# Kept from the solo version: the sister's voice alone, 1 to 3 huge words that rise out of a mask on the voice,
# the typed opening with a cursor, cream / PitUp blue, small corner labels, flat logo, real sounds from his references.
# Input: audio/v3/place.json (picked takes, one per voice block, in order). Neighbourhoods: "partout à Lubumbashi"
# confirmed by the founder (28 Nov.); Golf, Bel-Air and Kenya to be validated by him on delivery.
import json, os, re, shutil, subprocess, unicodedata, numpy as np, soundfile as sf
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
P = f"{SP}/hf/videos/pitup-v3"; A = f"{P}/assets"; CL = f"{SP}/hf/videos/pitup-clean/assets"; sr = 48000
os.makedirs(P, exist_ok=True)
if os.path.isdir(A): shutil.rmtree(A)
shutil.copytree(CL, A, ignore=shutil.ignore_patterns("mix.wav"))
os.makedirs(f"{A}/cut", exist_ok=True)
for f in os.listdir(f"{SP}/appimg/cut2"): shutil.copy(f"{SP}/appimg/cut2/{f}", f"{A}/cut/{f}")
for f in ["lb_minibus", "lb_tour", "lb_avenue2", "lb_lac", "lb_alilac", "lb_avenue"]: shutil.copy(f"{SP}/inbox/rj/{f}.jpg", f"{A}/img/{f}.jpg")
SFXD = f"{SP}/sfx/ref28"
shutil.copy(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "charte/polices/instrument-serif-latin-400-italic.woff2"), f"{A}/fonts/instrument-serif-italic.woff2")   # accent font (OFL, in the repo)

BLOCKS = ["Tu as vu un pull qui te plaît… mais la boutique est à l'autre bout de la ville.",
          "Le soleil, les embouteillages… et quand tu arrives, plus ta taille.",
          "Et si la boutique venait à toi\u00a0? Sur PitUp, tu choisis, tu commandes, on te livre.",
          "Et tu paies seulement à la livraison.",
          "À Golf, à Bel-Air, à Kenya… partout à Lubumbashi.",
          "Télécharge PitUp, et fais tes achats sans bouger de chez toi."]
DISP = [b.split(" ") for b in BLOCKS]
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)
PL = json.load(open(f"{SP}/audio/v3/place.json"))
GAP = [0.0, 0.35, 0.40, 0.30, 0.40, 0.45]
t = 0.30; W = []
for i, L in enumerate(PL):
    t += GAP[i]
    tr0 = [x for x in L["words"] if norm(x[0])]
    d = DISP[i]; tr = []; k = 0
    for x in d:                                    # glue words the transcript split ("Bel" + "Air" = "Bel-Air,")
        if k >= len(tr0): break
        cur = list(tr0[k]); k += 1
        while norm(cur[0]) != norm(x) and k < len(tr0) and len(norm(cur[0])) < len(norm(x)):
            cur = [cur[0] + tr0[k][0], cur[1], tr0[k][2]]; k += 1
        tr.append(cur)
    if len(tr) != len(d):
        print("! block", i, "word count", len(d), "vs", len(tr))
        s0, e0 = tr[0][1], tr[-1][2]; step = (e0 - s0) / len(d)
        tr = [[x, s0 + k * step, s0 + (k + 1) * step] for k, x in enumerate(d)]
    W.append([[x, round(s + t, 3), round(e + t, 3)] for x, (_, s, e) in zip(d, tr)])
    L["t0"] = t; t += L["words"][-1][2]
D = round(t + 2.4, 2); n = int(D * sr)
w = lambda b, k: W[b][k][1]
we = lambda b, k: W[b][k][2]

# ---- scenes
S2 = w(1, 0) - 0.08          # blue + photo card: "Le soleil, les embouteillages…"
S3 = w(1, 4) - 0.08          # cream: "et quand tu arrives,"
S4 = w(1, 8) - 0.08          # blue: "plus ta taille." (struck through)
S5 = w(2, 0) - 0.08          # cream: "Et si la boutique venait à toi ?"
LOGO = w(2, 8)               # "Sur PitUp,"
CHO, COM, LIV = w(2, 9), w(2, 11), w(2, 13)   # tu choisis / tu commandes / on te livre
S7 = w(3, 0) - 0.08          # cream: "Et tu paies seulement à la livraison."
S8 = w(4, 0) - 0.08          # blue + city: the neighbourhood wheel
WH = [w(4, 1), w(4, 3), w(4, 5), w(4, 6)]
END = w(5, 0) - 0.10
BG = [(0, 0), (S2, 1), (S3, 0), (S4, 1), (S5, 0), (S8, 1)]   # (time, 1 = blue)

# ---- audio
def load(f, ch=1):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
vo = np.zeros(n, np.float32)
for L in PL:
    f = L["file"] if os.path.isabs(L["file"]) else f"{SP}/{L['file']}"
    v = load(f); assert len(v) > sr * 0.3 and np.abs(v).max() > 0.05, f"voice missing or silent: {f}"
    v = v / (np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2)) + 1e-9) * 0.12
    i = int(L["t0"] * sr); vo[i:i + len(v)] += v[:n - i]
BED = os.environ.get("BED", f"{SP}/audio/raindance_inst.wav"); OFF = float(os.environ.get("OFF", "36.873"))
mus = load(BED, 2).reshape(-1, 2)[int(OFF * sr):][:n]; mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / sr; vend = W[-1][-1][2]
gain = np.where(tt < vend + 0.2, 10 ** (-20 / 20), 10 ** (-9 / 20))
gain = np.convolve(gain, np.ones(int(0.25 * sr)) / int(0.25 * sr), "same")
mus = mus / (np.sqrt(np.mean(mus ** 2)) + 1e-9) * 0.12 * gain[:, None] * np.clip((D - tt) / 1.0, 0, 1)[:, None]
fx = np.zeros(n, np.float32)
def put(snd, at, g):
    i = max(0, int(at * sr)); s_ = snd[:n - i]; fx[i:i + len(s_)] += g * s_
KEY, WHO, STAB, RISE, SUB = (load(f"{SFXD}/{x}.wav") for x in ("key", "whoosh", "stab", "riser", "sub"))
POPF = f"{SP}/sfx/ig28/pop.wav"; WHO2F = f"{SP}/sfx/ig28/whoosh.wav"
CLK = load(f"{SP}/sfx/mk/1432.mp3")
tick = KEY[:int(0.09 * sr)] * np.linspace(1, 0, int(0.09 * sr)) ** 2
POP = load(POPF) if os.path.exists(POPF) else tick
WHO2 = load(WHO2F) if os.path.exists(WHO2F) else WHO
rng = np.random.default_rng(7)
TYPED = [0, 1, 2]                                    # "Tu as vu" is typed: one key per letter
nx0 = w(0, 3)
for k in TYPED:
    t0 = w(0, k); t1 = w(0, k + 1) if k + 1 < len(TYPED) else min(nx0 - 0.1, t0 + 0.4)
    word = W[0][k][0]; du = max(0.12, (t1 - t0) * 0.85)
    for j in range(len(word)): put(tick, t0 + du * (j + 0.5) / len(word) - 0.004, 0.26 * 10 ** (rng.uniform(-3, 1) / 20))
put(WHO2, S2 - 0.10, 0.34)                           # into the city photo (Lumo's whoosh when available)
put(CLK, S3 - 0.30, 0.26)
put(WHO, S4 - 0.12, 0.30)
put(STAB, we(1, 10) - 0.10, 0.40)                    # the line through "ta taille."
put(CLK, LOGO - 0.30, 0.30)                          # the flat PitUp logo arrives
put(RISE, COM - 0.74, 0.26)                          # all the pieces flicker, then the order is placed
put(POP, COM - 0.02, 0.40); put(POP, LIV - 0.02, 0.40)   # the two notifications
put(CLK, S7 - 0.30, 0.24)
put(STAB, we(3, 6) - 0.22, 0.30)                     # the line under "livraison."
put(WHO2, S8 - 0.10, 0.32)
for x in WH: put(tick, x - 0.02, 0.22)               # the wheel of neighbourhoods turns
put(SUB, END - 0.02, 0.45)
sf.write(f"{SP}/audio/v3_raw.wav", mus + (vo + fx)[:, None], sr, subtype="FLOAT")
print("sfx peak", round(float(np.abs(fx).max()), 2), "voice peak", round(float(np.abs(vo).max()), 2))
def lufs(f):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
TGT = -13.6; g = TGT - lufs(f"{SP}/audio/v3_raw.wav")
for _ in range(4):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{SP}/audio/v3_raw.wav", "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.8:level=0,aresample=48000",
                    "-c:a", "pcm_s16le", f"{A}/mix.wav"], check=True)
    out = lufs(f"{A}/mix.wav")
    if abs(out - TGT) < 0.3: break
    g += TGT - out
print("mix", out, "LUFS")

# ---- words: (block, first, last, size, classes)
CH = [(0, 0, 2, 144, "typed"), (0, 3, 4, 233, "low"), (0, 5, 7, 144, "low"), (0, 8, 10, 144, ""), (0, 11, 14, 144, ""), (0, 15, 17, 144, "low"),
      (1, 0, 1, 144, "onb"), (1, 2, 3, 89, "onb"),
      (1, 4, 7, 144, ""),
      (1, 8, 10, 144, "onb"),
      (2, 0, 3, 144, ""), (2, 4, 6, 144, ""),
      (2, 9, 10, 89, "low"), (2, 11, 12, 89, "low"), (2, 13, 15, 89, "low"),
      (3, 0, 2, 144, ""), (3, 3, 3, 144, ""), (3, 4, 6, 144, ""),
      (5, 6, 10, 55, "onb endl")]
KEYW = {"pull", "ville", "embouteillages", "taille", "toi", "commandes", "livre", "seulement", "livraison"}
ACC = {"pull", "ville", "taille", "toi", "livraison"}   # 1 or 2 words per screen in the accent font
CHIPS = {(0, 10): "lb_alilac"}
STRIKE = {(1, 9), (1, 10)}                           # "ta taille." is struck through
UL = 17
SPECIAL_END = {5: S2, 7: S3, 9: S5, 11: w(2, 7) + 0.02, 14: S7, 17: S8, 18: D}
def chunk_end(j):
    b, a, z, *_ = CH[j]
    if j + 1 < len(CH):
        nb, na, *_ = CH[j + 1]
        return min(w(nb, na) + 0.02, we(b, z) + 1.4)
    return D
html_chunks = []
for j, (b, a, z, size, cls) in enumerate(CH):
    ws = W[b][a:z + 1]; end = SPECIAL_END.get(j, chunk_end(j)); spans = []
    for k, (x, s, e) in enumerate(ws):
        key = (" k a" if norm(x) in ACC else " k") if norm(x) in KEYW else ""
        im = CHIPS.get((b, a + k)); chip = f'<span class="chip" style="background-image:url(assets/img/{im}.jpg)"></span>' if im else ""
        deco = '<i class="u"></i>' if (j == UL and k == len(ws) - 1) else ('<i class="st"></i>' if (b, a + k) in STRIKE else "")
        spans.append(f'{chip}<span class="m"><span class="in{key}" data-t="{s:.3f}">{x}{deco}</span></span>')
    html_chunks.append(f'<div class="ch {cls} ch{j}" id="ch{j}" data-a="{ws[0][1]:.3f}" data-e="{end:.3f}" style="font-size:{size}px">{" ".join(spans)}</div>')

# ---- products: all his pieces flicker on "tu choisis", the pull stays for the order
ALL = ["am95gris", "robe", "samba", "cardigans", "rolex", "nb9060", "robes9", "mocassins_daim", "tees4", "pulls_rl", "am95corteiz", "polos_col", "nb1906", "mocassins_cuir", "pulls_rl2", "am95galets", "pull_rl"]
fst = (COM - 0.06 - CHO) / len(ALL)
CUTI = "".join(f'<img class="cut" src="assets/cut/{p}.png" data-a="{CHO + k * fst:.3f}" data-e="{(CHO + (k + 1) * fst) if k + 1 < len(ALL) else S7:.3f}" alt="">' for k, p in enumerate(ALL))
CITY = ["lb_tour", "lb_avenue2", "lb_lac", "lb_avenue"]
CITYI = "".join(f'<img class="ci" id="ci{i}" src="assets/img/{f}.jpg" alt="">' for i, f in enumerate(CITY))
WHEEL = ["Golf", "Bel-Air", "Kenya", "partout à<br>Lubumbashi"]
WHH = [200, 200, 200, 320]                           # item heights; the last one is on two lines
WHY = [270 - (sum(WHH[:i]) + WHH[i] / 2) for i in range(len(WHEEL))]   # list offset that centres item i in the wheel
WHI = "".join(f'<div class="wi" id="wi{i}" style="height:{h}px">{x}</div>' for i, (x, h) in enumerate(zip(WHEEL, WHH)))
NOTE = lambda i, title, body: (f'<div class="nt" id="nt{i}"><i class="ap"><img src="assets/icon_white.png" alt=""></i><div>'
                               f'<p class="nh">PitUp · maintenant</p><p class="nb"><b>{title}</b><br>{body}</p></div></div>')
NOTES = NOTE(1, "Commande confirmée", "Pull torsadé Ralph Lauren") + NOTE(2, "Ton livreur est en route", "Paiement à la livraison")

doc = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-500.woff2);font-weight:500}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-weight:400;font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:P,sans-serif;color:#0d1b2a;
  background:radial-gradient(110% 70% at 28% 12%,#ffffff 0%,#efe9dd 72%)}}
#blue{{position:absolute;inset:0;background:#1f88c9;opacity:0}}
#rings{{position:absolute;left:50%;top:50%;width:1800px;height:1800px;margin:-900px 0 0 -900px;border-radius:50%;
  background:repeating-radial-gradient(circle,rgba(58,162,223,0) 0 219px,rgba(58,162,223,.9) 220px 222px);
  -webkit-mask:radial-gradient(circle,#000 30%,transparent 70%);mask:radial-gradient(circle,#000 30%,transparent 70%)}}
.lab{{position:absolute;font-weight:500;font-size:21px;letter-spacing:.22em;text-transform:uppercase;z-index:30}}
.lab.c{{color:rgba(13,27,42,.55)}} .lab.w{{color:rgba(255,255,255,.75);opacity:0}}
#tl,#tlw{{left:64px;top:84px;display:flex;align-items:center;gap:16px}}
#tl i,#tlw i{{width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center}}
#tl i{{background:#1f88c9}} #tl i img{{width:26px}} #tlw i{{background:#fff}}
#tlw i b{{width:26px;height:29px;background:#1f88c9;-webkit-mask:url(assets/icon_white.png) center/contain no-repeat;mask:url(assets/icon_white.png) center/contain no-repeat}}
#tr,#trw{{right:64px;top:96px}} #bl,#blw{{left:64px;bottom:84px}} #br,#brw{{right:64px;bottom:84px}}
.ch{{position:absolute;left:40px;right:40px;top:50%;transform:translateY(-50%);text-align:center;font-weight:700;letter-spacing:-.055em;line-height:1.02;z-index:20;opacity:0}}
.ch.low{{top:1330px;transform:none}}
.ch.endl{{top:1590px;transform:none;z-index:45;letter-spacing:-.02em;font-weight:600}}
.m{{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 .04em .22em;margin-bottom:-.14em}}
.in{{display:inline-block;position:relative}} .k{{color:#1f88c9}}
.k.a{{font-family:S,serif;font-style:italic;font-weight:400;letter-spacing:-.01em;font-size:1.12em;line-height:.9}}   /* accent word: italic serif */
.onb{{color:#fff}} .onb .k{{color:#bfe3ff}}
.chip{{display:inline-block;width:0;height:.62em;border-radius:.31em;background-size:cover;background-position:center;vertical-align:.06em;margin:0 .06em}}
.u{{position:absolute;left:.02em;right:.12em;bottom:.02em;height:.07em;border-radius:.04em;background:#1f88c9;transform:scaleX(0);transform-origin:0 50%}}
.st{{position:absolute;left:-.04em;right:-.04em;top:52%;height:.09em;border-radius:.05em;background:#bfe3ff;transform:scaleX(0);transform-origin:0 50%}}
#cur{{position:absolute;width:10px;height:120px;background:#1f88c9;z-index:21;opacity:0}}
/* Lumo: photos in large cards with a soft organic shape behind */
.blob{{position:absolute;border-radius:42% 58% 63% 37% / 41% 44% 56% 59%;opacity:0}}
#blob1{{left:150px;top:260px;width:860px;height:860px;background:#8fd0ff}}
#card1{{position:absolute;left:110px;top:330px;width:860px;height:720px;border-radius:48px;overflow:hidden;opacity:0;z-index:5}}
#card1 img,#card2 img{{width:100%;height:100%;object-fit:cover}}
#blob2{{left:60px;top:240px;width:1000px;height:1000px;background:#3aa2df}}
#card2{{position:absolute;left:70px;top:300px;width:940px;height:1320px;border-radius:56px;overflow:hidden;opacity:0;z-index:5}}
.veil{{position:absolute;inset:0;background:linear-gradient(rgba(5,20,35,.05),rgba(5,20,35,.55))}}
#obj{{position:absolute;left:170px;right:170px;top:330px;height:860px;object-fit:contain;opacity:0;z-index:6}}
#sur{{position:absolute;left:0;right:0;top:600px;text-align:center;font-weight:700;font-size:144px;letter-spacing:-.055em;opacity:0;z-index:20}}
#logo{{position:absolute;left:50%;top:50%;width:640px;margin:-145px 0 0 -320px;opacity:0;z-index:20}}
#prod{{position:absolute;left:150px;right:150px;top:520px;height:760px;z-index:6}}
.cut{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain;opacity:0}}
/* Bitstack: notifications over the scene */
.nt{{position:absolute;left:70px;right:70px;top:250px;display:flex;gap:26px;align-items:center;padding:30px 34px;border-radius:40px;
  background:rgba(255,255,255,.94);box-shadow:0 24px 60px rgba(13,40,70,.18);z-index:25;opacity:0}}
#nt2{{top:470px}}
.ap{{flex:none;width:96px;height:96px;border-radius:24px;background:#1f88c9;display:flex;align-items:center;justify-content:center}} .ap img{{width:56px}}
.nh{{margin:0 0 6px;font-weight:500;font-size:21px;letter-spacing:.12em;text-transform:uppercase;color:rgba(13,27,42,.55)}}
.nb{{margin:0;font-weight:500;font-size:34px;line-height:1.25;color:#0d1b2a}} .nb b{{font-weight:700}}
/* Lumo: a wheel of places over the city */
#card3{{position:absolute;left:70px;top:300px;width:940px;height:1320px;border-radius:56px;overflow:hidden;opacity:0;z-index:5}}
.ci{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0}}
#wlab{{position:absolute;left:150px;top:700px;color:rgba(255,255,255,.8);font-weight:500;font-size:21px;letter-spacing:.22em;text-transform:uppercase;z-index:22;opacity:0}}
#wheel{{position:absolute;left:150px;right:90px;top:800px;height:540px;overflow:hidden;z-index:22;opacity:0;
  -webkit-mask:linear-gradient(transparent,#000 28%,#000 72%,transparent);mask:linear-gradient(transparent,#000 28%,#000 72%,transparent)}}
#ww{{position:absolute;left:0;right:0;top:0}}
.wi{{display:flex;align-items:center;color:#fff;font-weight:700;font-size:144px;letter-spacing:-.055em;line-height:1;opacity:.3;transform:scale(.5);transform-origin:0 50%;white-space:nowrap}}
#wdot{{position:absolute;left:104px;top:1059px;width:22px;height:22px;border-radius:50%;background:#bfe3ff;z-index:22;opacity:0}}
#end{{position:absolute;inset:0;background:#1f88c9;opacity:0;z-index:40;overflow:hidden}}
#rings2{{position:absolute;left:50%;top:44%;width:1800px;height:1800px;margin:-900px 0 0 -900px;border-radius:50%;
  background:repeating-radial-gradient(circle,rgba(58,162,223,0) 0 219px,rgba(58,162,223,.9) 220px 222px);
  -webkit-mask:radial-gradient(circle,#000 30%,transparent 70%);mask:radial-gradient(circle,#000 30%,transparent 70%)}}
#et{{position:absolute;left:390px;top:560px;width:300px;height:300px;display:flex;align-items:center;justify-content:center}} #et img{{width:178px}}
#word{{position:absolute;left:50%;top:930px;width:520px;margin-left:-260px;opacity:0}}
#tag{{position:absolute;left:50%;top:1110px;width:560px;margin-left:-280px;opacity:0}}
#url{{position:absolute;left:0;right:0;top:1240px;text-align:center;color:#fff;font-weight:600;font-size:40px;opacity:0}}
#avail{{position:absolute;left:0;right:0;top:1340px;text-align:center;color:#fff;font-weight:600;font-size:36px;opacity:0}}
#stores{{position:absolute;left:0;right:0;top:1410px;display:flex;gap:28px;justify-content:center;opacity:0}} #stores img{{height:100px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio>
<div id="blue"><div id="rings"></div></div>
<div class="lab c" id="tl"><i><img src="assets/icon_white.png" alt=""></i>PitUp</div><div class="lab c" id="tr">Lubumbashi — RDC</div>
<div class="lab c" id="bl">Boutiques locales</div><div class="lab c" id="br">pi-tup.com</div>
<div class="lab w" id="tlw"><i><b></b></i>PitUp</div><div class="lab w" id="trw">Lubumbashi — RDC</div>
<div class="lab w" id="blw">Livraison</div><div class="lab w" id="brw">pi-tup.com</div>
<div class="blob" id="blob1"></div><div id="card1"><img src="assets/img/lb_avenue.jpg" alt=""></div>
<div class="blob" id="blob2"></div><div id="card2"><img src="assets/img/lb_minibus.jpg" alt=""><div class="veil"></div></div>
<div id="card3">{CITYI}<div class="veil"></div></div>
<img id="obj" src="assets/cut/pull_rl.png" alt="">
<div id="prod">{CUTI}</div>
{NOTES}
{"".join(html_chunks)}<div id="cur"></div>
<div id="sur">Sur</div><img id="logo" src="assets/logo_word_blue.png" alt="">
<div id="wlab">Livré à</div><div id="wheel"><div id="ww">{WHI}</div></div><div id="wdot"></div>
<div id="end"><div id="rings2"></div><div id="et"><img src="assets/icon_white.png" alt=""></div>
 <img id="word" src="assets/logo_word_white.png" alt=""><img id="tag" src="assets/logo_tag_white.png" alt="">
 <div id="url">pi-tup.com</div><div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o); const D={D};
const BG={json.dumps([[round(a, 3), b] for a, b in BG])};
BG.forEach(([a,on])=>{{ tl.set("#blue",{{opacity:on}},a); tl.set(".lab.c",{{opacity:1-on}},a); tl.set(".lab.w",{{opacity:on}},a); }});
tl.fromTo("#rings",{{scale:.9,rotation:0}},E({{scale:1.12,rotation:8,duration:D,ease:"none"}}),0);
// words rise out of their mask when they are said; the next words push them out
document.querySelectorAll(".ch").forEach(ch=>{{ const a=+ch.dataset.a, e=+ch.dataset.e;
  tl.set(ch,{{opacity:1}},a-.05); tl.set(ch,{{opacity:0}},e);
  const ins=[...ch.querySelectorAll(".in")];
  if(!ch.classList.contains("typed")) ins.forEach(el=>{{ tl.set(el,{{yPercent:110}},0);
    tl.fromTo(el,{{yPercent:110}},E({{yPercent:0,duration:.42,ease:"expo.out"}}),+el.dataset.t-.06); }});
  tl.to(ins,{{yPercent:-110,duration:.22,ease:"power3.in",stagger:.02}},e-.24);
  ch.querySelectorAll(".chip").forEach(c=>{{ const t0=+c.nextElementSibling.firstElementChild.dataset.t;
    tl.fromTo(c,{{width:0}},E({{width:"1.25em",duration:.45,ease:"expo.out"}}),t0-.1); }});
}});
// typed opening with a blue cursor; letters and cursor are drawn from the time together
(()=>{{ const ch=document.querySelector(".ch.typed"), ins=[...ch.querySelectorAll(".in")];
  const words=ins.map(el=>[el,el.textContent,+el.dataset.t]); const nx={w(0, 3):.3f};
  const typ=words.map(([el,txt,t0],i)=>{{ const t1=i+1<words.length?words[i+1][2]:Math.min(nx-.1,t0+.4);
    el.textContent=""; return [el,txt,t0,Math.max(.12,(t1-t0)*.85)]; }});
  tl.set("#cur",{{opacity:1}},0); tl.set("#cur",{{opacity:0}},+ch.dataset.e);
  const place=(v)=>{{ typ.forEach(([el,txt,t0,du])=>{{ el.textContent=txt.slice(0,Math.round(Math.max(0,Math.min(1,(v-t0)/du))*txt.length)); }});
    const r=ch.getBoundingClientRect(), last=ins.filter(x=>x.textContent).pop()||ins[0], q=last.getBoundingClientRect();
    const root=document.getElementById("root").getBoundingClientRect(), s=root.width/1080;
    gsap.set("#cur",{{left:(q.right-root.left)/s+8,top:(r.top-root.top)/s+(r.height/s-120)/2}}); }};
  const ck={{t:0}}; tl.fromTo(ck,{{t:0}},{{t:+ch.dataset.e,duration:+ch.dataset.e,ease:"none",immediateRender:false,modifiers:{{t:(v)=>{{ place(+v); return v; }}}}}},0);
  for(let b=0;b<+ch.dataset.e;b+=.5) tl.set("#cur",{{autoAlpha:(Math.floor(b/.5)%2&&b>{we(0, 2):.3f})?0:1}},b);
}})();
// "un pull": the piece itself, above the words
tl.set("#obj",{{opacity:0}},0);
tl.fromTo("#obj",{{opacity:0,y:60,scale:.9}},E({{opacity:1,y:0,scale:1,duration:.45,ease:"expo.out"}}),{w(0, 4) - 0.05:.3f});
tl.to("#obj",{{opacity:0,y:-60,duration:.22,ease:"power3.in"}},{w(0, 8) - 0.2:.3f});
// "de la ville.": a photo card with a soft shape behind (Lumo)
tl.fromTo("#blob1",{{opacity:0,scale:.6,rotation:-20}},E({{opacity:1,scale:1,rotation:10,duration:.7,ease:"expo.out"}}),{w(0, 15) - 0.1:.3f});
tl.fromTo("#card1",{{opacity:0,y:80,scale:.92}},E({{opacity:1,y:0,scale:1,duration:.55,ease:"expo.out"}}),{w(0, 15) - 0.05:.3f});
tl.set(["#blob1","#card1"],{{opacity:0}},{S2:.3f});
// "Le soleil, les embouteillages…": the city in a large card on blue
tl.fromTo("#blob2",{{opacity:0,scale:.7,rotation:15}},E({{opacity:.9,scale:1,rotation:-8,duration:.8,ease:"expo.out"}}),{S2:.3f});
tl.fromTo("#card2",{{opacity:0,scale:.94}},E({{opacity:1,scale:1,duration:.45,ease:"expo.out"}}),{S2:.3f});
tl.fromTo("#card2 img",{{scale:1.18}},E({{scale:1.02,duration:{S3 - S2:.3f},ease:"none"}}),{S2:.3f});
tl.set(["#blob2","#card2"],{{opacity:0}},{S3:.3f});
// "plus ta taille.": a line through the size (Bitstack marker)
tl.to(".st",{{scaleX:1,duration:.32,ease:"power3.out",stagger:.12}},{we(1, 10) - 0.15:.3f});
// "Sur PitUp,": the word, then the flat logo
tl.set("#sur",{{opacity:1}},{w(2, 7) - 0.05:.3f}); tl.fromTo("#sur",{{yPercent:60,opacity:0}},E({{yPercent:0,opacity:1,duration:.35,ease:"expo.out"}}),{w(2, 7) - 0.05:.3f});
tl.fromTo("#logo",{{opacity:0,y:40}},E({{opacity:1,y:0,duration:.4,ease:"expo.out"}}),{LOGO - 0.05:.3f});
tl.to(["#sur","#logo"],{{opacity:0,y:-60,duration:.22,ease:"power3.in"}},{CHO - 0.25:.3f});
// "tu choisis,": all of his pieces flicker (Holo), the pull stays for the order
document.querySelectorAll(".cut").forEach(el=>{{ tl.set(el,{{opacity:1}},+el.dataset.a); tl.set(el,{{opacity:0}},+el.dataset.e); }});
tl.fromTo("#prod",{{scale:.9}},E({{scale:1,duration:{COM - CHO:.3f},ease:"power2.out"}}),{CHO:.3f});
tl.to("#prod",{{y:180,scale:.82,duration:.5,ease:"power3.inOut"}},{COM - 0.1:.3f});
// "tu commandes," / "on te livre.": PitUp notifications drop in (Bitstack)
[["#nt1",{COM:.3f}],["#nt2",{LIV:.3f}]].forEach(([n,a])=>{{ tl.fromTo(n,{{opacity:0,y:-160,scale:.96}},E({{opacity:1,y:0,scale:1,duration:.5,ease:"back.out(1.6)"}}),a-.05); }});
tl.to(["#nt1","#nt2"],{{opacity:0,y:-80,duration:.22,ease:"power3.in"}},{S7 - 0.2:.3f});
// "à la livraison.": a blue line under it
tl.to("#ch{UL} .u",{{scaleX:1,duration:.5,ease:"expo.out"}},{we(3, 6) - 0.2:.3f});
// the wheel of neighbourhoods over the city (Lumo)
tl.fromTo("#card3",{{opacity:0,scale:.94}},E({{opacity:1,scale:1,duration:.45,ease:"expo.out"}}),{S8:.3f}); tl.set("#card3",{{opacity:0}},{END:.3f});
tl.set(["#wheel","#wlab","#wdot"],{{opacity:1}},{S8 + 0.1:.3f}); tl.set(["#wheel","#wlab","#wdot"],{{opacity:0}},{END:.3f});
const WH={json.dumps([round(x, 3) for x in WH])};
const WHY={json.dumps([round(y, 1) for y in WHY])}; tl.set("#ww",{{y:WHY[0]+200}},0); tl.set("#ci0",{{opacity:1}},{S8:.3f});
WH.forEach((a,i)=>{{ tl.to("#ww",{{y:WHY[i],duration:.34,ease:"power3.inOut"}},a-.16);
  document.querySelectorAll(".wi").forEach((el,j)=>tl.to(el,{{scale:j===i?1:.5,opacity:j===i?1:.3,duration:.34,ease:"power3.inOut"}},a-.16));
  if(i) {{ tl.fromTo("#ci"+i,{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},a-.16); tl.set("#ci"+(i-1),{{opacity:0}},a+.1); }}
  tl.fromTo("#ci"+i,{{scale:1.12}},E({{scale:1.02,duration:1.6,ease:"none"}}),a-.16); }});
// end: "Télécharge PitUp, et fais tes achats sans bouger de chez toi."
tl.set("#end",{{opacity:1}},{END:.3f});
tl.fromTo("#et",{{scale:.3,rotation:-10}},E({{scale:1,rotation:0,duration:.45,ease:"back.out(2)"}}),{END:.3f});
tl.fromTo("#word",{{opacity:0,y:40}},E({{opacity:1,y:0,duration:.4,ease:"expo.out"}}),{END + 0.25:.3f});
tl.fromTo("#tag",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.4,ease:"expo.out"}}),{END + 0.5:.3f});
tl.fromTo("#url",{{opacity:0}},E({{opacity:.9,duration:.4}}),{END + 0.8:.3f});
tl.fromTo("#avail",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.4,ease:"expo.out"}}),{END + 1.0:.3f});
tl.fromTo("#stores",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.45,ease:"expo.out"}}),{END + 1.1:.3f});
tl.fromTo("#rings2",{{scale:.9}},E({{scale:1.1,duration:{D - END:.3f},ease:"none"}}),{END:.3f});
tl.set({{}},{{}},D); window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>'''
open(f"{P}/index.html", "w").write(doc)
print("scenes", [round(x, 2) for x in (S2, S3, S4, S5, LOGO, CHO, COM, LIV, S7, S8, END)], "D", D)
