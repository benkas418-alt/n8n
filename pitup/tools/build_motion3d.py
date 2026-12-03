#!/usr/bin/env python3
# PitUp motion "3D desk" v1 (3 Dec.). After the 3D hook test, the founder: "Ok, fais la vidéo complète dans cette scène".
# One continuous scene in three.js: a dark room, a monitor on a light desk, a keyboard in the foreground, a handheld camera.
# The screen tells the story, objects leave it and float in the room (the shoe, then the phone), like the references of 3 Dec.
# Voice: the v9 lines (sister clone, one batch). Sound: one whole sound from his packs for each action, nothing else.
# usage: python3 build_motion3d.py <voice.json>    (then livrer.sh; preview_hook3d.cjs for stills)
import json, os, re, shutil, subprocess, sys
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
P = f"{SP}/hf/videos/pitup-motion3d"; A = f"{P}/assets"; TOOLS = os.path.dirname(os.path.abspath(__file__))
THREE = "/home/user/ext/npm/node_modules/three"; SFX = f"{SP}/sfx"; S7 = f"{SP}/hf/videos/pitup-saas7/assets"
V = json.load(open(sys.argv[1]))
norm = lambda s: re.sub(r"[^a-zàâçéèêëîïôûùüÿ]", "", s.lower().replace("’", "'").split("'")[-1])
def w(line, word, nth=0):
    for x in V[line]["w"]:
        if norm(x[0]).startswith(word):
            if nth == 0: return round(x[1], 3)
            nth -= 1
    raise SystemExit(f"word {word} not in line {line}")
end = lambda i: round(V[i]["w"][-1][2], 3)
W = dict(lub=w(0, "lub"), lube=round(V[0]["w"][1][2], 3), tout=w(0, "tout"), cher=round(V[0]["w"][6][2], 3), tu2=w(0, "tu", 1), le=w(0, "le"),
         trouv=w(0, "trouves"), dans=w(0, "dans"), une=w(0, "une"), btq=w(0, "boutique"), dici=w(0, "ici") - .28, aend=end(0),
         b=V[1]["w"][0][1], chau=w(1, "chaussures"), mail=w(1, "maillots"), parf=w(1, "parfums"), lun=w(1, "lunettes"), bend=end(1),
         c=V[2]["w"][0][1], ces=w(2, "ces"), sur=w(2, "sur"), appli=w(2, "appli"), par=w(2, "par"), jeun=w(2, "jeunes"), lush=w(2, "lu"), cend=end(2),
         d=V[3]["w"][0][1], cmd=w(3, "commandes"), nous=w(3, "nous"), livr=w(3, "livrons"), dend=end(3),
         e=V[4]["w"][0][1], ecmd=w(4, "commande"), gran=w(4, "grandir"), ebtq=w(4, "boutique"), enous=w(4, "nous"), eend=end(4),
         f=V[5]["w"][0][1], fapp=w(5, "appli"), pit=w(5, "pit"), com=w(5, "commerce"), simp=w(5, "simplement"), fend=end(5))
D = round(W["fend"] + 3.2, 2)
EXIT = round(W["cher"] + .04, 3)                      # the shoe leaves the screen on the music hit
MUS = ("THIZZY52___BALOTELLI", 107.67); MUS_AT = round(MUS[1] - EXIT, 3)
T = dict(dec0=W["lub"] - .05, dec1=W["lube"] + .05, card=W["tout"] + .05, lift=W["tout"] + .55, exit=EXIT, tag=EXIT + .62,
         back=W["aend"] + .25, tap=W["cmd"] + .3, phin=W["sur"] - .05, phout=W["e"] - .3, logo=W["pit"] + .05)
T.update(W)

os.makedirs(f"{A}/three/build", exist_ok=True); os.makedirs(f"{A}/three/jsm", exist_ok=True); os.makedirs(f"{A}/fonts", exist_ok=True)
shutil.copy(f"{THREE}/build/three.module.js", f"{A}/three/build/")
for d in ("postprocessing", "shaders", "geometries", "environments", "lights"):
    if not os.path.exists(f"{A}/three/jsm/{d}"): shutil.copytree(f"{THREE}/examples/jsm/{d}", f"{A}/three/jsm/{d}")
for f in ("poppins-600.woff2", "poppins-700.woff2", "instrument-serif-italic.woff2"): shutil.copy(f"{S7}/fonts/{f}", f"{A}/fonts/")
for f in ("gsap.min.js", "icon_blue.png", "logo_word_navy.png", "appstore.svg", "Google_Play_Store_badge_EN.svg"): shutil.copy(f"{S7}/{f}", f"{A}/")
for d in ("prod", "app", "logo"):
    if not os.path.exists(f"{A}/{d}"): shutil.copytree(f"{S7}/{d}", f"{A}/{d}")
shutil.copy(f"{SP}/work/s7/cut/shox.png", f"{A}/shoe.png")               # Nike Shox TL, pi-tup.com p161, cut out
# the 4 categories she names, each with a real product of a real shop (pi-tup.com)
CAT = [["Chaussures", "prod/weston3.png", "Soulier d’or", W["chau"]], ["Maillots", "prod/rdc.png", "MekorStore", W["mail"]],
       ["Parfums", "prod/kayali.png", "Natty boutique", W["parf"]], ["Lunettes", "prod/rb3.png", "KY SHOP Accessories", W["lun"]]]

doc = open(f"{TOOLS}/motion3d_scene.js").read()
html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<script type="importmap">{{"imports":{{"three":"./assets/three/build/three.module.js","three/addons/":"./assets/three/jsm/"}}}}</script>
<style>
@font-face{{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}}
@font-face{{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}}
@font-face{{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}}
body{{margin:0}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0a0a0b}}canvas{{display:block}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<canvas id="c" width="1080" height="1920"></canvas>
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="11"></audio></div>
<script type="module">
const T = {json.dumps(T)}, D = {D}, CAT = {json.dumps(CAT, ensure_ascii=False)};
{doc}
</script></body></html>'''
open(f"{P}/index.html", "w").write(html)
print("D", D, "EXIT", EXIT, "music at", MUS_AT)

# ---- sound: the music (its hit on the exit), the voice, and one whole sound per action
FX = [("s8/typing_full.wav", T["dec0"] + .05, 5),        # "Lubumbashi" types itself (keyboard in the shot)
      ("s10/swoosh.wav", EXIT - .12, -1),                 # the shoe leaves the screen
      ("s10/uipop.wav", T["tag"], -3),                    # its tag lands
      ("s10/glassshine.wav", W["dici"] - .02, -6),        # "d'ici." appears
      *[("s10/scroll.wav", c[3] - .02, -3) for c in CAT], # the menu arrow steps to each category she names
      ("s10/swoosh.wav", T["phin"] - .1, -4),             # the phone flies into the room
      ("s10/uistart.wav", T["tap"], -2),                  # the tap on "Acheter maintenant"
      ("s10/uipop.wav", W["ecmd"] + .1, -5),              # first "Nouvelle commande" notification
      ("s10/uipop.wav", W["gran"] + .05, -5),             # second one
      ("s8/typing_full.wav", T["logo"] - .45, 5),         # "PitUp" types itself
      ("s10/flash.wav", T["logo"] + .05, -2)]             # the logo lands
if os.environ.get("NOFX"): FX = []
if not os.environ.get("NOSOUND"):
    import glob, numpy as np, soundfile as sf
    mus = glob.glob(f"{SP}/inbox/mus27/*{MUS[0]}*")[0]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(MUS_AT), "-t", str(D), "-i", mus, "-ac", "2", "-ar", "48000",
                    "-af", f"afade=t=in:d=0.2,afade=t=out:st={D - 1.4}:d=1.4", f"{P}/bed.wav"], check=True)
    b, sr = sf.read(f"{P}/bed.wav", dtype="float32"); gg = np.ones(len(b), np.float32)
    for f, t, _g in FX:
        ln = sf.info(f"{SFX}/{f}").duration; i0, i1 = int((t - .03) * sr), int((t + ln) * sr)
        gg[max(0, i0):max(0, i1)] = np.minimum(gg[max(0, i0):max(0, i1)], 10 ** (-7 / 20))
    k = int(.02 * sr); gg = np.convolve(gg, np.ones(k) / k, mode="same").astype(np.float32)
    sf.write(f"{P}/bed_duck.wav", b * gg[:, None], sr)
    # -22 dB with the ride: 10.6 dB of dynamics (rule > 10) and the hit on the exit stays 4 dB over the bed (tested 3 Dec.)
    subprocess.run(["env", "MM_DEPTH=-22", "python3", f"{TOOLS}/motion_mix.py", f"{P}/bed_duck.wav", f"{A}/mix_lin.wav",
                    json.dumps([[x["f"], x["at"]] for x in V])], check=True)
    subprocess.run(["/home/user/voxcpm/.venv/bin/python", f"{TOOLS}/fx_mix.py", f"{A}/mix_lin.wav.raw.wav", f"{A}/mix.wav",
                    json.dumps([[f"{SFX}/{f}", t, g] for f, t, g in FX])], check=True)
