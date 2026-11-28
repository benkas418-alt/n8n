# PitUp film "fierté" v1 (28 Nov. 2026). Emotion first: pride in Congo, support for technology made here, PitUp is practical.
# Voice: the sister, validated sound mock-up v5 (audio/fi3/place.json). Music: Tems "Me & U" instrumental from 36.6 s.
# Images: Pexels free stock (licence allows commercial use), chosen line by line so that each shot shows what is said:
# Black African people, close shots, no foreign landmark (no Lagos buses, no foreign currency, no big brand), one warm grade
# on all of them. Real pi-tup.com pages (prices hidden) in the phones. The DRC flag is drawn flat (charter: end only).
# Sounds: voice, music, one deep hit on the logo (from his reference r2). Nothing else (rule of 28 Nov.: "brouhaha").
import json, os, re, shutil, subprocess, unicodedata, numpy as np, soundfile as sf
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
P = f"{SP}/hf/videos/pitup-fierte"; A = f"{P}/assets"; CL = f"{SP}/hf/videos/pitup-clean/assets"; PX = f"{SP}/inbox/px"; sr = 48000
os.makedirs(P, exist_ok=True)
if os.path.isdir(A): shutil.rmtree(A)
shutil.copytree(CL, A, ignore=shutil.ignore_patterns("mix.wav", "img"))
os.makedirs(f"{A}/v", exist_ok=True); os.makedirs(f"{A}/app", exist_ok=True)
for f in ["shopping", "shopping_2", "store_2", "product_2"]: shutil.copy(f"{SP}/appimg/fi/{f}.png", f"{A}/app/{f}.png")

# ---- the voice (validated mock-up v5): line and word times
DISP = ["En Afrique, beaucoup pensent encore que la technologie n'est que pour les Blancs.",
        "Et pourtant, à Lubumbashi, une équipe de jeunes Lushois a créé PitUp.",
        "Des développeurs, des passionnés de marketing, qui croient en leur ville.",
        "Leur idée est simple\u00a0: réunir les boutiques de Lubumbashi dans une seule application.",
        "Pour que toi, tu puisses tout trouver depuis ton téléphone.",
        "Tu choisis ce qui te plaît, tu commandes, et on te livre chez toi.",
        "Et tu paies seulement à la livraison.",
        "Chaque commande fait grandir une boutique d'ici, et une technologie d'ici.",
        "Fièrement lushois. Fièrement congolais. PitUp, le commerce, simplement."]
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)
PL = json.load(open(f"{SP}/audio/fi3/place.json"))
GAP = [0.0, 0.6, 0.4, 0.6, 0.3, 0.5, 0.25, 0.6, 0.8]
t = 0.7; W = []
for i, L in enumerate(PL):
    t += GAP[i]; d = DISP[i].split(" "); tr0 = [x for x in L["words"] if norm(x[0])]; tr = []; k = 0
    for x in d:                                   # glue words the transcript split, align on the display words
        if k >= len(tr0): break
        cur = list(tr0[k]); k += 1
        while norm(cur[0]) != norm(x) and k < len(tr0) and len(norm(cur[0])) < len(norm(x)):
            cur = [cur[0] + tr0[k][0], cur[1], tr0[k][2]]; k += 1
        tr.append(cur)
    if len(tr) != len(d):
        print("! line", i, len(d), len(tr)); s0, e0 = tr0[0][1], tr0[-1][2]; st = (e0 - s0) / len(d)
        tr = [[x, s0 + j * st, s0 + (j + 1) * st] for j, x in enumerate(d)]
    W.append([[x, round(s + t, 3), round(e + t, 3)] for x, (_, s, e) in zip(d, tr)])
    L["t0"] = t; t += L["words"][-1][2]
VEND = t; D = round(t + 3.4, 2); n = int(D * sr)
w = lambda b, k: W[b][k][1]
we = lambda b, k: W[b][k][2]
def wf(b, word):                                  # start of the first word of line b containing `word`
    for x, s, e in W[b]:
        if norm(word) in norm(x): return s
    raise KeyError(word)

# ---- audio: voice and music exactly as validated, one deep hit on the logo
def load(f, ch=1):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
vo = np.zeros(n, np.float32)
for L in PL:
    f = L["file"] if os.path.isabs(L["file"]) else f"{SP}/{L['file']}"
    v = load(f); assert len(v) > sr * 0.3 and np.abs(v).max() > 0.05, f"voice missing: {f}"
    v = v / (np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2)) + 1e-9) * 0.12; i = int(L["t0"] * sr); vo[i:i + len(v)] += v[:n - i]
mus = load(f"{SP}/audio/tems_inst.wav", 2).reshape(-1, 2)[int(36.6 * sr):][:n]; mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / sr
g = np.where(tt < VEND + 0.3, 10 ** (-18 / 20), 10 ** (-8 / 20)); g = np.convolve(g, np.ones(int(.6 * sr)) / int(.6 * sr), "same")
mus = mus / (np.sqrt(np.mean(mus ** 2)) + 1e-9) * 0.12 * g[:, None] * np.clip((D - tt) / 2.0, 0, 1)[:, None] * np.clip(tt / 0.8, 0, 1)[:, None]
END = wf(8, "PitUp") - 0.08                          # the end card arrives with the spoken signature
fx = np.zeros(n, np.float32); SUB = load(f"{SP}/sfx/ref28/sub.wav"); i = int((END - 0.02) * sr); fx[i:i + len(SUB)] += 0.35 * SUB[:n - i]
sf.write(f"{SP}/audio/fierte_raw.wav", mus + (vo + fx)[:, None], sr, subtype="FLOAT")
def lufs(f):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
TGT = -13.6; gn = TGT - lufs(f"{SP}/audio/fierte_raw.wav")
for _ in range(4):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{SP}/audio/fierte_raw.wav", "-af", f"volume={gn:.2f}dB,aresample=192000,alimiter=limit=0.85:level=0,aresample=48000",
                    "-c:a", "pcm_s16le", f"{A}/mix.wav"], check=True)
    out = lufs(f"{A}/mix.wav")
    if abs(out - TGT) < 0.3: break
    gn += TGT - out
print("mix", out, "LUFS")

# ---- shots: (start, end, pexels id, source start, zoom, focus x 0..1, focus y 0..1). Each shot shows its words.
FLAG0 = w(8, 0) - 0.06
SHOTS = [
    (0.0, w(1, 0) - 0.04, 40401159, 1.0, 1.00, 0.5, 0.5),                  # "En Afrique…": an African city from above
    (w(1, 0) - 0.04, w(2, 0) - 0.04, 9365197, 1.5, 1.00, 0.5, 0.5),        # "…une équipe de jeunes Lushois a créé PitUp."
    (w(2, 0) - 0.04, wf(2, "passionnés") - 0.15, 9365197, 9.0, 1.45, 0.62, 0.62),   # "Des développeurs," (the developer at work)
    (wf(2, "passionnés") - 0.15, wf(2, "croient") - 0.25, 7534592, 4.0, 1.00, 0.5, 0.45),  # "des passionnés de marketing" (sticky notes)
    (wf(2, "croient") - 0.25, w(3, 0) - 0.04, 27165160, 1.0, 1.00, 0.45, 0.5),  # "qui croient en leur ville."
    (w(3, 0) - 0.04, wf(3, "dans") - 0.04, 37409117, 2.0, 1.00, 0.45, 0.5),  # "Leur idée est simple : réunir les boutiques de Lubumbashi" (a seamstress)
]
APP1 = (wf(3, "dans") - 0.04, w(4, 0) - 0.04)                              # "dans une seule application." -> the app on blue
PHONE = (w(4, 0) - 0.04, w(5, 0) - 0.04, 9305514, 5.0)                      # "tout trouver depuis ton téléphone" -> the app in her hand
APP2 = (w(5, 0) - 0.04, wf(5, "on") - 0.04)                                # "Tu choisis ce qui te plaît, tu commandes,"
SHOTS += [(wf(5, "on") - 0.04, w(6, 0) - 0.04, 8992550, 0.2, 1.00, 0.62, 0.5)]  # "et on te livre chez toi." (the courier)
PAY = (w(6, 0) - 0.04, w(7, 0) - 0.04)                                     # "Et tu paies seulement à la livraison." -> the payment line
SHOTS += [(w(7, 0) - 0.04, wf(7, "technologie") - 0.35, 34717919, 6.0, 1.00, 0.55, 0.5),   # "…grandir une boutique d'ici," (a vendor)
          (wf(7, "technologie") - 0.35, FLAG0, 9365192, 3.0, 1.00, 0.66, 0.5)]            # "…et une technologie d'ici." (a young developer smiling)
# every shot appears once (rule "un geste, une fois"); the team clip is used for the team line and its cut-in on the developer
GRADE = "eq=contrast=1.06:saturation=1.08:gamma=0.98,colorbalance=rs=0.035:gs=0.01:bs=-0.035:rm=0.025:bm=-0.025,vignette=angle=PI/5"
vid_html = []
for k, (a, e, pid, s0, z, fx_, fy_) in enumerate(SHOTS):
    dur = e - a; src = f"{PX}/{pid}.mp4"
    iw, ih = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(",")[:2])
    ch = ih / z; cw = ch * 9 / 16                    # 9:16 window, zoomed, centred on the focus point
    if cw > iw: cw = iw / z; ch = cw * 16 / 9
    x = min(max(0, fx_ * iw - cw / 2), iw - cw); y = min(max(0, fy_ * ih - ch / 2), ih - ch)
    out = f"{A}/v/s{k}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.2f}", "-t", f"{dur + 0.2:.2f}", "-i", src, "-an",
                    "-vf", f"crop={int(cw)}:{int(ch)}:{int(x)}:{int(y)},scale=1080:1920:flags=lanczos,fps=30,{GRADE}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "30", "-keyint_min", "30", out], check=True)
    vid_html.append(f'<video class="clip" id="s{k}" src="assets/v/s{k}.mp4" muted playsinline data-start="{a:.3f}" data-duration="{dur:.3f}" data-track-index="{2 + k % 2}"></video>')
# the phone shot: graded like the others, screen box tracked (1080x2048 coordinates, then cropped to 1920)
a, e, pid, s0 = PHONE; dur = e - a
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.2f}", "-t", f"{dur + 0.2:.2f}", "-i", f"{PX}/{pid}.mp4", "-an",
                "-vf", f"scale=1080:2048:flags=lanczos,crop=1080:1920:0:64,fps=30,{GRADE}", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-pix_fmt", "yuv420p", "-g", "30", "-keyint_min", "30", f"{A}/v/ph.mp4"], check=True)
vid_html.append(f'<video class="clip" id="ph" src="assets/v/ph.mp4" muted playsinline data-start="{a:.3f}" data-duration="{dur:.3f}" data-track-index="9"></video>')
TR = json.load(open(f"{SP}/work/screen_track.json"))
TR = [r for r in TR if s0 - 0.3 <= r[0] <= s0 + dur + 0.5]
sm = lambda col: np.convolve(np.pad([r[col] for r in TR], 2, mode="edge"), np.ones(5) / 5, "valid")
xs, ys, ws_, hs = sm(1), sm(2), sm(3), sm(4)
SCR = [[round(a + r[0] - s0, 3), round(float(x0) - 3, 1), round(float(y0) - 64 - 16, 1), round(float(w0) + 6, 1), round(float(h0) + 30, 1)]
       for r, x0, y0, w0, h0 in zip(TR, xs, ys, ws_, hs)]

CAP = [(w(1, 0) - 0.04, w(2, 0) - 0.04, "Une équipe de jeunes", "<b>Lushois.</b>")]   # one caption only; the phone speaks for itself
CAPS = "".join(f'<div class="cap" id="cap{i}" data-a="{a:.3f}" data-e="{e:.3f}"><i></i><span>{l1}</span><span>{l2}</span></div>' for i, (a, e, l1, l2) in enumerate(CAP))

doc = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-500.woff2);font-weight:500}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
*{{box-sizing:border-box}}body{{margin:0}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0d1b2a;font-family:P,sans-serif;color:#fff}}
.clip{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
/* the PitUp blue scenes: the real app in a phone */
.blue{{position:absolute;inset:0;background:#1f88c9;opacity:0;z-index:10}}
.rings{{position:absolute;left:50%;top:52%;width:1800px;height:1800px;margin:-900px 0 0 -900px;border-radius:50%;
  background:repeating-radial-gradient(circle,rgba(58,162,223,0) 0 219px,rgba(58,162,223,.9) 220px 222px);
  -webkit-mask:radial-gradient(circle,#000 30%,transparent 70%);mask:radial-gradient(circle,#000 30%,transparent 70%)}}
.phone{{position:absolute;left:50%;top:300px;width:600px;height:1300px;margin-left:-300px;border-radius:84px;background:#0d1b2a;padding:22px;
  box-shadow:0 50px 90px rgba(13,40,70,.35)}}
.phone .scr{{position:relative;width:100%;height:100%;border-radius:64px;overflow:hidden;background:#fff}}
.phone .scr img{{position:absolute;left:0;top:0;width:100%}}
.phone .nt{{position:absolute;left:50%;top:22px;width:170px;height:44px;margin-left:-85px;border-radius:0 0 24px 24px;background:#0d1b2a;z-index:2}}
.payc{{position:absolute;left:90px;right:90px;top:700px;padding:60px 56px;border-radius:48px;background:#fff;color:#0d1b2a;box-shadow:0 40px 80px rgba(13,40,70,.25)}}
.payc .ic{{width:120px;height:120px;border-radius:32px;background:#1f88c9;display:flex;align-items:center;justify-content:center;margin-bottom:40px}}
.payc .ic svg{{width:72px;height:72px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
.payc b{{display:block;font-weight:700;font-size:89px;letter-spacing:-.045em;line-height:1.02}}
.payc span{{display:block;margin-top:24px;font-weight:500;font-size:34px;color:#1672ab}}
/* her phone: the real app on the tracked screen */
#hs{{position:absolute;border-radius:30px;overflow:hidden;z-index:9;opacity:0;background:#fff}}
#hs img{{position:absolute;left:0;top:0;width:100%}}
/* captions, sober (v8 style): a short blue line, two lines of text, bottom left */
.cap{{position:absolute;left:80px;bottom:300px;z-index:20;opacity:0;text-shadow:0 2px 24px rgba(5,20,35,.45)}}
.cap i{{display:block;width:72px;height:8px;border-radius:4px;background:#1f88c9;margin-bottom:26px}}
.cap span{{display:block;font-weight:600;font-size:55px;letter-spacing:-.02em;line-height:1.1}}
.cap span b{{font-weight:700;font-size:89px;letter-spacing:-.045em}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(rgba(5,20,35,0),rgba(5,20,35,.55));z-index:8;pointer-events:none}}
/* the flag, drawn flat, waving */
#flag{{position:absolute;inset:0;z-index:30;opacity:0;background:#0d1b2a}}
#flag canvas{{position:absolute;inset:0}}
.ft{{position:absolute;left:80px;right:80px;bottom:360px;z-index:31;font-weight:700;font-size:89px;letter-spacing:-.045em;line-height:1.05;opacity:0;text-shadow:0 4px 30px rgba(5,20,35,.5)}}
#end{{position:absolute;inset:0;background:#1f88c9;opacity:0;z-index:40;overflow:hidden}}
#et{{position:absolute;left:390px;top:520px;width:300px;height:300px;display:flex;align-items:center;justify-content:center}} #et img{{width:178px}}
#word{{position:absolute;left:50%;top:890px;width:520px;margin-left:-260px;opacity:0}}
#tag{{position:absolute;left:50%;top:1070px;width:560px;margin-left:-280px;opacity:0}}
#stripe{{position:absolute;left:50%;top:1210px;width:360px;height:12px;margin-left:-180px;display:flex;border-radius:6px;overflow:hidden;opacity:0}}
#stripe i{{flex:1}} #stripe i:nth-child(1){{background:#007fff}} #stripe i:nth-child(2){{background:#f7d618}} #stripe i:nth-child(3){{background:#ce1021}}
#made{{position:absolute;left:0;right:0;top:1250px;text-align:center;font-weight:600;font-size:36px;opacity:0}}
#avail{{position:absolute;left:0;right:0;top:1380px;text-align:center;font-weight:600;font-size:36px;opacity:0}}
#stores{{position:absolute;left:0;right:0;top:1450px;display:flex;gap:28px;justify-content:center;opacity:0}} #stores img{{height:100px}}
#url{{position:absolute;left:0;right:0;top:1610px;text-align:center;font-weight:600;font-size:40px;opacity:0}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio>
{"".join(vid_html)}
<div id="hs"><img src="assets/app/shopping_2.png" alt=""></div>
<div class="shade"></div>
<div class="blue" id="b1"><div class="rings"></div><div class="phone"><div class="scr"><img src="assets/app/shopping.png" alt=""></div><i class="nt"></i></div></div>
<div class="blue" id="b2"><div class="rings"></div><div class="phone"><div class="scr"><img id="b2a" src="assets/app/store_2.png" alt=""><img id="b2b" src="assets/app/product_2.png" alt="" style="opacity:0"></div><i class="nt"></i></div></div>
<div class="blue" id="b3"><div class="rings"></div><div class="payc"><div class="ic"><svg viewBox="0 0 24 24"><rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/></svg></div>
  <b>Paiement<br>à la livraison.</b><span>Tu paies quand tu reçois ta commande.</span></div></div>
{CAPS}
<div id="flag"><canvas id="fc" width="1080" height="1920"></canvas></div>
<div class="ft" id="ft">Fièrement lushois.<br>Fièrement congolais.</div>
<div id="end"><div class="rings"></div><div id="et"><img src="assets/icon_white.png" alt=""></div>
 <img id="word" src="assets/logo_word_white.png" alt=""><img id="tag" src="assets/logo_tag_white.png" alt="">
 <div id="stripe"><i></i><i></i><i></i></div><div id="made">Fait à Lubumbashi</div>
 <div id="avail">Disponible sur</div>
 <div id="stores"><img src="assets/appstore.svg" alt=""><img src="assets/Google_Play_Store_badge_EN.svg" alt=""></div>
 <div id="url">pi-tup.com</div></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}}); const E=(o)=>Object.assign({{immediateRender:false}},o); const D={D};
// every shot keeps a slow push-in: the images breathe, nothing jumps
document.querySelectorAll(".clip").forEach(v=>{{ const a=+v.dataset.start, d=+v.dataset.duration;
  tl.fromTo(v,{{scale:1.0}},E({{scale:1.06,duration:d,ease:"none"}}),a); }});
// her phone: the real app on the tracked screen, the page scrolls slowly
const SCR={json.dumps(SCR)};
tl.set("#hs",{{opacity:1}},{PHONE[0]:.3f}); tl.set("#hs",{{opacity:0}},{PHONE[1]:.3f});
SCR.forEach(([t,x,y,w,h],i)=>{{ if(i===0) tl.set("#hs",{{left:x,top:y,width:w,height:h}},t);
  else tl.to("#hs",{{left:x,top:y,width:w,height:h,duration:t-SCR[i-1][0],ease:"none"}},SCR[i-1][0]); }});
tl.fromTo("#hs img",{{y:0}},E({{y:-260,duration:{PHONE[1] - PHONE[0]:.3f},ease:"power1.inOut"}}),{PHONE[0]:.3f});
// the PitUp blue scenes
const blue=(sel,a,e)=>{{ tl.fromTo(sel,{{opacity:0}},E({{opacity:1,duration:.18}}),a); tl.set(sel,{{opacity:0}},e);
  tl.fromTo(sel+" .phone, "+sel+" .payc",{{y:80,opacity:0}},E({{y:0,opacity:1,duration:.6,ease:"expo.out"}}),a); }};
blue("#b1",{APP1[0]:.3f},{APP1[1]:.3f}); blue("#b2",{APP2[0]:.3f},{APP2[1]:.3f}); blue("#b3",{PAY[0]:.3f},{PAY[1]:.3f});
tl.fromTo("#b1 .scr img",{{y:0}},E({{y:-180,duration:{APP1[1] - APP1[0]:.3f},ease:"power1.inOut"}}),{APP1[0]:.3f});
tl.fromTo("#b2a",{{y:0}},E({{y:-300,duration:{wf(5, "commandes") - APP2[0]:.3f},ease:"power1.inOut"}}),{APP2[0]:.3f});
tl.set("#b2b",{{opacity:1}},{wf(5, "commandes") - 0.1:.3f});
// captions
document.querySelectorAll(".cap").forEach(c=>{{ const a=+c.dataset.a, e=+c.dataset.e;
  tl.fromTo(c,{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),a+.15); tl.to(c,{{opacity:0,duration:.2}},e-.2); }});
tl.set(".shade",{{opacity:0}},0); tl.set(".shade",{{opacity:1}},{CAP[0][0]:.3f}); tl.set(".shade",{{opacity:0}},{CAP[0][1]:.3f});
// the DRC flag, drawn flat, waving (sky blue, yellow star, red diagonal edged in yellow)
const cv=document.getElementById("fc"), cx=cv.getContext("2d"), fl=document.createElement("canvas"); fl.width=1400; fl.height=1000;
(()=>{{ const c=fl.getContext("2d"); c.fillStyle="#007fff"; c.fillRect(0,0,1400,1000);
  c.save(); c.translate(0,1000); c.rotate(-Math.atan2(1000,1400)); c.fillStyle="#f7d618"; c.fillRect(-100,-150,1900,300); c.fillStyle="#ce1021"; c.fillRect(-100,-112,1900,224); c.restore();
  c.fillStyle="#f7d618"; c.beginPath(); for(let i=0;i<10;i++){{ const r=i%2?60:150, an=-Math.PI/2+i*Math.PI/5; c.lineTo(250+r*Math.cos(an),220+r*Math.sin(an)); }} c.fill(); }})();
function drawFlag(t){{ cx.fillStyle="#0d1b2a"; cx.fillRect(0,0,1080,1920);
  // the flag fills the whole frame (no dark band around it): star top left, diagonal across the bottom
  const S=40, K=2.05, fh=1000*K, x0=-150, y0=-60;
  for(let i=0;i<700;i+=S){{ const ph=t*2.4-i/260, dy=Math.sin(ph)*38*(i/1400+.25), sh=Math.cos(ph)*.16*(i/1400+.3);
    cx.drawImage(fl,i,0,S+1,1000,x0+i*K,y0+dy,(S+1)*K,fh);
    cx.fillStyle=sh>0?"rgba(255,255,255,"+sh.toFixed(3)+")":"rgba(5,20,35,"+(-sh).toFixed(3)+")"; cx.fillRect(x0+i*K,y0+dy,(S+1)*K,fh); }}
  const gr=cx.createLinearGradient(0,1100,0,1920); gr.addColorStop(0,"rgba(13,27,42,0)"); gr.addColorStop(1,"rgba(13,27,42,.55)"); cx.fillStyle=gr; cx.fillRect(0,1100,1080,820); }}
const ck={{t:0}}; tl.fromTo(ck,{{t:0}},{{t:D,duration:D,ease:"none",immediateRender:false,modifiers:{{t:(v)=>{{ if(v>={FLAG0 - 0.05:.3f}&&v<{END + 0.3:.3f}) drawFlag(+v); return v; }}}}}},0);
tl.fromTo("#flag",{{opacity:0}},E({{opacity:1,duration:.3}}),{FLAG0:.3f}); tl.set("#flag",{{opacity:0}},{END + 0.4:.3f});
tl.fromTo("#ft",{{opacity:0,y:40}},E({{opacity:1,y:0,duration:.6,ease:"expo.out"}}),{FLAG0 + 0.15:.3f}); tl.to("#ft",{{opacity:0,duration:.2}},{END - 0.05:.3f});
// end card: "PitUp, le commerce, simplement."
tl.fromTo("#end",{{opacity:0}},E({{opacity:1,duration:.3}}),{END:.3f});
tl.fromTo("#et",{{scale:.6,opacity:0}},E({{scale:1,opacity:1,duration:.6,ease:"expo.out"}}),{END:.3f});
tl.fromTo("#word",{{opacity:0,y:30}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),{END + 0.15:.3f});
tl.fromTo("#tag",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),{wf(8, "commerce") - 0.05:.3f});
tl.fromTo("#stripe",{{opacity:0,scaleX:0}},E({{opacity:1,scaleX:1,duration:.6,ease:"expo.out"}}),{VEND + 0.2:.3f});
tl.fromTo("#made",{{opacity:0}},E({{opacity:1,duration:.5}}),{VEND + 0.35:.3f});
tl.fromTo("#avail",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),{VEND + 0.8:.3f});
tl.fromTo("#stores",{{opacity:0,y:20}},E({{opacity:1,y:0,duration:.5,ease:"expo.out"}}),{VEND + 0.9:.3f});
tl.fromTo("#url",{{opacity:0}},E({{opacity:.9,duration:.5}}),{VEND + 1.1:.3f});
tl.fromTo("#end .rings",{{scale:.9}},E({{scale:1.1,duration:{D - END:.3f},ease:"none"}}),{END:.3f});
tl.set({{}},{{}},D); window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl; tl.seek(0);
</script></body></html>'''
open(f"{P}/index.html", "w").write(doc)
print("D", D, "END", round(END, 2), "flag", round(FLAG0, 2), "shots", [(round(a, 2), round(e, 2), p) for a, e, p, *_ in SHOTS])
