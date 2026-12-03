#!/usr/bin/env python3
# Hook test in real 3D (three.js / WebGL), 3 Dec. Founder: "Essaye d'abord de faire en 3D toi-même".
# A dark room, a monitor on a light desk, a keyboard in the foreground, a handheld phone camera.
# On the screen: "Lubumbashi" decodes from symbols, a real product card appears, the shoe leaves the
# screen and floats in the room, a dashed frame and its tag land on it, then "dans une boutique d'ici."
# Sound: one sound for each action, taken whole from his sound banks; the music hit lands on the exit.
# Usage: python3 build_hook3d.py   (then livrer.sh, or preview_hook3d.cjs for stills)
import json, os, shutil, subprocess, sys
SP = "/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad"
P = f"{SP}/hf/videos/pitup-hook3d"; A = f"{P}/assets"; TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS); THREE = "/home/user/ext/npm/node_modules/three"
SFX = f"{SP}/sfx"
D = 5.6
V0 = .30                                   # the voice starts here
# word times of sel/v_1.wav (faster-whisper), moved by V0
W = {"lub": .26, "lub_e": 1.08, "tout": 1.32, "cherch_e": 2.36, "tu2": 2.46, "trouv": 2.78, "dans": 3.02, "btq": 3.40, "dici": 3.82, "end": 4.22}
W = {k: round(v + V0, 3) for k, v in W.items()}
EXIT = round(W["cherch_e"] + .04, 3)       # the shoe leaves the screen; the music hit is here
MUS = ("THIZZY52___BALOTELLI", 107.67)     # music file key and the time of its hit (+24 dB after a swell)
MUS_AT = round(MUS[1] - EXIT, 3)
T = dict(dec0=W["lub"] - .05, dec1=W["lub_e"] + .05, card=W["tout"] + .05, lift=W["tout"] + .55, exit=EXIT,
         tag=EXIT + .62, line=W["tu2"], dici=W["dici"])

os.makedirs(f"{A}/three/build", exist_ok=True); os.makedirs(f"{A}/three/jsm", exist_ok=True)
shutil.copy(f"{THREE}/build/three.module.js", f"{A}/three/build/")
for d in ("postprocessing", "shaders", "geometries", "environments", "lights"):
    if not os.path.exists(f"{A}/three/jsm/{d}"): shutil.copytree(f"{THREE}/examples/jsm/{d}", f"{A}/three/jsm/{d}")
os.makedirs(f"{A}/fonts", exist_ok=True)
for f in ("poppins-600.woff2", "poppins-700.woff2", "instrument-serif-italic.woff2"):
    shutil.copy(f"{SP}/hf/videos/pitup-saas7/assets/fonts/{f}", f"{A}/fonts/")
for f in ("gsap.min.js", "icon_blue.png", "logo_word_navy.png"): shutil.copy(f"{SP}/hf/videos/pitup-saas7/assets/{f}", f"{A}/")
shutil.copy(f"{SP}/work/s7/cut/shox.png", f"{A}/shoe.png")                # Nike Shox TL, pi-tup.com p161, cut out

doc = r'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<script type="importmap">{"imports":{"three":"./assets/three/build/three.module.js","three/addons/":"./assets/three/jsm/"}}</script>
<style>
@font-face{font-family:P;src:url(assets/fonts/poppins-600.woff2);font-weight:600}
@font-face{font-family:P;src:url(assets/fonts/poppins-700.woff2);font-weight:700}
@font-face{font-family:S;src:url(assets/fonts/instrument-serif-italic.woff2);font-style:italic}
body{margin:0}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0b0b0c}
canvas{display:block}#pre{position:absolute;left:-9999px;font-family:P;font-weight:700}#pre i{font-family:S}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__D__" data-width="1080" data-height="1920">
<canvas id="c" width="1080" height="1920"></canvas><span id="pre">Ab <i>Ab</i></span>
<audio id="bgm" src="assets/mix.wav" data-start="0" data-duration="__D__" data-track-index="11"></audio></div>
<script type="module">
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RectAreaLightUniformsLib } from 'three/addons/lights/RectAreaLightUniformsLib.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
const T = __T__, D = __D__;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const pr = (t, a, d) => cl((t - a) / d);
const eo = x => 1 - Math.pow(1 - x, 3), eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const back = x => { const c = 1.6; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, x) => a + (b - a) * x;
const img = s => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = s; });

await document.fonts.load('700 144px P'); await document.fonts.load('600 55px P'); await document.fonts.load('italic 144px S');
const [SHOE, ICON, WORD] = await Promise.all([img('assets/shoe.png'), img('assets/icon_blue.png'), img('assets/logo_word_navy.png')]);

const R = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true });
R.setSize(1080, 1920, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; RectAreaLightUniformsLib.init();
const S = new THREE.Scene(); S.background = new THREE.Color(0x0a0a0b); S.fog = new THREE.Fog(0x0a0a0b, 3.2, 6.5);
const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .22;
const C = new THREE.PerspectiveCamera(42, 1080 / 1920, .05, 20);

// ---- room: light desk, dark back wall
const desk = new THREE.Mesh(new THREE.PlaneGeometry(8, 5), new THREE.MeshStandardMaterial({ color: 0xc4bfb7, roughness: .62 }));
desk.rotation.x = -Math.PI / 2; desk.receiveShadow = true; S.add(desk);
const wall = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), new THREE.MeshStandardMaterial({ color: 0x161618, roughness: .9 }));
wall.position.set(0, 2, -1.1); S.add(wall);

// ---- monitor
const SW = 1.2, SH = SW * 9 / 16, SY = .66;
const dark = new THREE.MeshStandardMaterial({ color: 0x1b1b1d, roughness: .45, metalness: .35 });
const bez = new THREE.Mesh(new RoundedBoxGeometry(SW + .03, SH + .045, .032, 4, .01), dark); bez.position.set(0, SY, 0); bez.castShadow = true; S.add(bez);
const neck = new THREE.Mesh(new RoundedBoxGeometry(.07, .42, .03, 3, .01), dark); neck.position.set(0, .25, -.07); neck.castShadow = true; S.add(neck);
const base = new THREE.Mesh(new RoundedBoxGeometry(.38, .016, .24, 3, .007), dark); base.position.set(0, .008, -.02); base.castShadow = true; S.add(base);
const sc = document.createElement('canvas'); sc.width = 1920; sc.height = 1080; const g = sc.getContext('2d');
const tex = new THREE.CanvasTexture(sc); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
const screen = new THREE.Mesh(new THREE.PlaneGeometry(SW, SH), new THREE.MeshPhysicalMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: 1.0, roughness: .22, clearcoat: .4 }));
screen.position.set(0, SY + .006, .0165); S.add(screen);
// light bar on top of the monitor, and the light it throws on the desk
const bar = new THREE.Mesh(new THREE.CylinderGeometry(.011, .011, .52, 16), dark); bar.rotation.z = Math.PI / 2; bar.position.set(0, SY + SH / 2 + .045, .03); S.add(bar);
const strip = new THREE.Mesh(new THREE.BoxGeometry(.5, .003, .006), new THREE.MeshBasicMaterial({ color: 0xfff4e6 })); strip.position.set(0, SY + SH / 2 + .033, .038); S.add(strip);
const spot = new THREE.SpotLight(0xfff1e0, 4.2, 3, .95, 1, 1.4); spot.position.set(0, SY + SH / 2 + .03, .06); spot.target.position.set(0, 0, .55);
spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); spot.shadow.radius = 6; spot.shadow.bias = -.0004; S.add(spot, spot.target);
const glow = new THREE.RectAreaLight(0xeef3ff, 2.2, SW, SH); glow.position.set(0, SY, .03); glow.lookAt(0, SY, 2); S.add(glow);
S.add(new THREE.HemisphereLight(0x9aa4b4, 0x2a2622, .25));

// ---- keyboard in the foreground (light keycaps, a few dark ones), like the references
const kb = new THREE.Group(); kb.position.set(.02, 0, .62); kb.rotation.y = -.05; S.add(kb);
const kbBase = new THREE.Mesh(new RoundedBoxGeometry(.78, .028, .27, 4, .01), new THREE.MeshStandardMaterial({ color: 0xcfcdc8, roughness: .5, metalness: .15 }));
kbBase.position.y = .016; kbBase.castShadow = kbBase.receiveShadow = true; kb.add(kbBase);
const capW = new THREE.MeshStandardMaterial({ color: 0xeeece6, roughness: .55 }), capD = new THREE.MeshStandardMaterial({ color: 0x2a2a2d, roughness: .5 });
const U = .0475, rows = [[1, 13, 2], [1.5, 12, 1.5], [1.75, 11, 2.25], [2.25, 10, 2.75], [1.25, 1.25, 1.25, 6.25, 1.25, 1.25, 1.25]];
rows.forEach((row, ri) => {
  let keys = row.length === 3 ? [row[0], ...Array(row[1]).fill(1), row[2]] : row;
  let x = -.36; const z = -.1 + ri * U;
  keys.forEach((w, ki) => {
    const dk = (ki === 0 || ki === keys.length - 1 || (ri === 4 && w !== 6.25) || (ri === 0 && ki > keys.length - 4));
    const k = new THREE.Mesh(new RoundedBoxGeometry(w * U - .006, .022, U - .006, 3, .005), dk ? capD : capW);
    k.position.set(x + w * U / 2, .04, z); k.castShadow = true; k.receiveShadow = true; kb.add(k); x += w * U;
  });
});

// ---- the shoe that leaves the screen: the cut-out on a plane, with its own shadow
const st = new THREE.CanvasTexture(SHOE); st.colorSpace = THREE.SRGBColorSpace;
const shoeAR = SHOE.height / SHOE.width;
const shoe = new THREE.Mesh(new THREE.PlaneGeometry(1, shoeAR), new THREE.MeshStandardMaterial({ map: st, alphaTest: .5, roughness: .55, side: THREE.DoubleSide, emissive: 0xffffff, emissiveMap: st, emissiveIntensity: .18 }));
shoe.castShadow = true; shoe.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: st, alphaTest: .5 });
shoe.visible = false; S.add(shoe);
// dashed frame and tag, drawn on a canvas plane that follows the shoe
const fc = document.createElement('canvas'); fc.width = 1024; fc.height = 900; const fg = fc.getContext('2d');
const ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace;
const frame = new THREE.Mesh(new THREE.PlaneGeometry(1, 900 / 1024), new THREE.MeshBasicMaterial({ map: ft, transparent: true, toneMapped: false, depthWrite: false }));
frame.visible = false; S.add(frame);

// ---- screen drawing
const GL = '<>&#$*@%!?/+=';
function rr(x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
// card position on the screen (canvas px) and where the shoe sits inside it
const CARD = { x: 960 - 300, y: 330, w: 600, h: 520 };
function shoeRectOnCard(k) { const w = 470 * k, h = w * shoeAR; return { x: 960 - w / 2, y: CARD.y + 40 + (380 - h) / 2, w, h }; }
function drawScreen(t) {
  g.fillStyle = '#f3f1ed'; g.fillRect(0, 0, 1920, 1080);
  // app header: the brand is on screen from the first frame
  g.drawImage(ICON, 190, 44, 84, 84); const ww = 52 * WORD.width / WORD.height; g.drawImage(WORD, 290, 60, ww, 52);
  g.font = '600 34px P'; g.fillStyle = '#8a8f96'; g.textAlign = 'right'; g.fillText('Lubumbashi · +100 boutiques locales', 1730, 98);
  g.fillStyle = 'rgba(13,27,42,.08)'; g.fillRect(190, 150, 1540, 2);
  // 1. "Lubumbashi" decodes from symbols, letter by letter as she says it; then it moves up
  const word = 'Lubumbashi'; const up = eio(pr(t, T.card - .1, .45)); if (t > T.line + .2) return tailText(t);
  const sz = lerp(144, 89, up), y = lerp(600, 255, up);
  g.font = `700 ${sz}px P`; g.textAlign = 'left';
  const total = g.measureText(word).width; let x = 960 - total / 2;
  for (let i = 0; i < word.length; i++) {
    const ti = T.dec0 + .12 + i * (T.dec1 - T.dec0 - .2) / word.length;
    if (t < T.dec0 + i * .025) break;
    const done = t >= ti, ch = done ? word[i] : GL[(i * 7 + Math.floor(t * 30)) % GL.length];
    g.fillStyle = done ? '#0d1b2a' : (i % 3 === 0 ? '#1f88c9' : i % 3 === 1 ? '#9aa3ad' : '#0d1b2a');
    g.fillText(ch, x, y); x += g.measureText(word[i]).width;
  }
  // 2. the product card scales in; the shoe sits in it until it leaves
  const ca = back(pr(t, T.card, .42));
  if (ca > 0) {
    g.save(); g.translate(960, CARD.y + CARD.h / 2); g.scale(ca, ca); g.translate(-960, -(CARD.y + CARD.h / 2));
    g.shadowColor = 'rgba(13,27,42,.16)'; g.shadowBlur = 50; g.shadowOffsetY = 18;
    g.fillStyle = '#ffffff'; rr(CARD.x, CARD.y, CARD.w, CARD.h, 34); g.fill(); g.shadowColor = 'transparent';
    g.fillStyle = '#e9edf1'; rr(CARD.x + 24, CARD.y + 24, CARD.w - 48, 400, 24); g.fill();
    if (t < T.exit) { const k = 1 + .06 * eo(pr(t, T.lift, T.exit - T.lift)); const s = shoeRectOnCard(k); g.drawImage(SHOE, s.x, s.y - 14 * (k - 1) / .06, s.w, s.h); }
    else { g.setLineDash([16, 12]); g.lineDashOffset = -t * 60; g.strokeStyle = 'rgba(31,136,201,.55)'; g.lineWidth = 4; rr(CARD.x + 40, CARD.y + 40, CARD.w - 80, 368, 18); g.stroke(); g.setLineDash([]); }
    g.font = '600 34px P'; g.fillStyle = '#0d1b2a'; g.textAlign = 'left'; g.fillText('Nike Shox TL', CARD.x + 34, CARD.y + 480);
    g.restore();
  }
  tailText(t, true);
  tex.needsUpdate = true;
}
function tailText(t, over) {
  if (!over) { g.fillStyle = '#f3f1ed'; g.fillRect(0, 170, 1920, 910); }
  const la = pr(t, T.line, .08);
  if (la > 0) {
    const ox = eio(la); g.save(); g.globalAlpha = 1;
    g.fillStyle = '#f3f1ed'; g.globalAlpha = ox; g.fillRect(0, 170, 1920, 910); g.globalAlpha = 1;
    const words = [['tu', W.tu2], ['le', W.tu2 + .06], ['trouves', W.trouv], ['dans', W.dans]];
    g.font = '700 89px P'; g.textAlign = 'left'; let line = words.map(w => w[0]).join(' ');
    let xx = 960 - g.measureText(line).width / 2;
    words.forEach(([w, tw]) => { const a = eo(pr(t, tw - .05, .25)); g.globalAlpha = a; g.fillStyle = '#0d1b2a'; g.fillText(w, xx, 520 + 30 * (1 - a)); xx += g.measureText(w + ' ').width; });
    const a2 = eo(pr(t, W.btq - .05, .25)), a3 = eo(pr(t, T.dici - .04, .3));
    g.font = '700 144px P'; const p1 = 'une boutique '; g.font = 'italic 144px S'; const wd = g.measureText("d’ici.").width; g.font = '700 144px P';
    const x2 = 960 - (g.measureText(p1).width + wd) / 2;
    g.globalAlpha = a2; g.fillStyle = '#0d1b2a'; g.fillText(p1, x2, 700 + 30 * (1 - a2));
    g.globalAlpha = a3; g.font = 'italic 144px S'; g.fillStyle = '#1f88c9'; g.fillText("d’ici.", x2 + (g.font = '700 144px P', g.measureText(p1).width), 700 + 30 * (1 - a3));
    g.restore();
  }
  tex.needsUpdate = true;
}
// screen canvas px -> world point on the screen plane
const s2w = (px, py) => new THREE.Vector3((px / 1920 - .5) * SW, SY + .006 - (py / 1080 - .5) * SH, .018);
function drawFrame(t) {
  fg.clearRect(0, 0, 1024, 900);
  const a = pr(t, T.tag - .08, .2); if (a <= 0) return;
  fg.globalAlpha = a; fg.setLineDash([26, 18]); fg.lineDashOffset = -t * 90; fg.strokeStyle = '#1f88c9'; fg.lineWidth = 7;
  fg.beginPath(); fg.roundRect(20, 60, 984, 640, 28); fg.stroke(); fg.setLineDash([]);
  // tag: lands tilted, then straightens
  const k = back(pr(t, T.tag, .4)), rot = lerp(-.16, -.035, eo(pr(t, T.tag + .1, .5)));
  fg.save(); fg.translate(300, 70); fg.rotate(rot); fg.scale(k, k);
  fg.font = '600 55px P'; const tw = fg.measureText('Nike Shox TL').width;
  fg.fillStyle = '#ffffff'; fg.shadowColor = 'rgba(0,0,0,.25)'; fg.shadowBlur = 18; fg.beginPath(); fg.roundRect(-30, -52, tw + 130, 104, 52); fg.fill(); fg.shadowColor = 'transparent';
  fg.setLineDash([14, 10]); fg.lineDashOffset = -t * 60; fg.strokeStyle = '#1f88c9'; fg.lineWidth = 5; fg.stroke(); fg.setLineDash([]);
  fg.fillStyle = '#1f88c9'; fg.beginPath(); fg.arc(18, 0, 14, 0, 7); fg.fill();
  fg.fillStyle = '#0d1b2a'; fg.textAlign = 'left'; fg.textBaseline = 'middle'; fg.fillText('Nike Shox TL', 52, 3);
  fg.restore(); ft.needsUpdate = true;
}

// ---- post: depth of field like a phone filming a screen
const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, C));
const bokeh = new BokehPass(S, C, { focus: 1.9, aperture: .0035, maxblur: .007 }); comp.addPass(bokeh); comp.addPass(new OutputPass());

const START = new THREE.Vector3(.06, .74, 2.62), END = new THREE.Vector3(-.02, .70, 2.3);
function render(t) {
  drawScreen(t); drawFrame(t);
  // handheld camera: slow push in, small drift
  const m = eio(cl(t / D)); C.position.lerpVectors(START, END, m);
  C.position.x += .004 * Math.sin(t * 1.7) + .002 * Math.sin(t * 4.3); C.position.y += .003 * Math.sin(t * 2.1 + 1);
  const look = new THREE.Vector3(0, .5 + .02 * m, 0); C.lookAt(look); C.rotation.z += .006 * Math.sin(t * 1.3);
  // shoe: flat in the card until the hit, then out of the screen into the room
  if (t >= T.exit) {
    shoe.visible = true;
    const s0 = shoeRectOnCard(1.06), c0 = s2w(s0.x + s0.w / 2, s0.y - 14 + s0.h / 2), w0 = s0.w / 1920 * SW;
    const f = eo(pr(t, T.exit, .55)), w1 = .40, c1 = new THREE.Vector3(.1, .3, .66);
    const fl = Math.sin((t - T.exit) * 2.2) * .012 * pr(t, T.exit + .5, .4);
    shoe.position.lerpVectors(c0, c1, f); shoe.position.y += fl + .08 * Math.sin(Math.PI * f);
    const w = lerp(w0, w1, f); shoe.scale.set(w, w, w);
    shoe.rotation.set(lerp(0, -.12, f), lerp(0, .28, f) + .05 * Math.sin((t - T.exit) * 1.3) * f, lerp(0, .07, f));
    frame.visible = t >= T.tag - .08; frame.position.copy(shoe.position).add(new THREE.Vector3(0, .0, .002)); frame.rotation.copy(shoe.rotation);
    frame.scale.set(w * 1.05, w * 1.05, 1);
  } else { shoe.visible = false; frame.visible = false; }
  // focus: the screen, then the shoe when it is out, then back toward the text
  const dS = C.position.distanceTo(new THREE.Vector3(0, SY, 0)), dO = shoe.visible ? C.position.distanceTo(shoe.position) : dS;
  const fk = eio(pr(t, T.exit + .15, .35)) * (1 - eio(pr(t, T.dici - .5, .5)) * .6);
  bokeh.uniforms.focus.value = lerp(dS, dO, fk);
  comp.render();
}
const tl = gsap.timeline({ paused: true });
tl.to({}, { duration: D, onUpdate() { render(tl.time()); } });
render(0); window.render = render; window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''
doc = doc.replace("__T__", json.dumps(T)).replace("__D__", str(D)).replace("W.tu2", str(W["tu2"])).replace("W.trouv", str(W["trouv"])).replace("W.dans", str(W["dans"])).replace("W.btq", str(W["btq"]))
open(f"{P}/index.html", "w").write(doc)
print("T", T, "music at", MUS_AT)

# ---- sound: music bed with its hit on the exit, the voice, and one whole sound per action
if not os.environ.get("NOSOUND"):
    import glob
    mus = glob.glob(f"{SP}/inbox/mus27/*{MUS[0]}*")[0]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(MUS_AT), "-t", str(D), "-i", mus, "-ac", "2", "-ar", "48000",
                    "-af", f"afade=t=in:d=0.25,afade=t=out:st={D-.5}:d=0.5", f"{P}/bed.wav"], check=True)
    FX = [("s8/typing_full.wav", T["dec0"] + .05, 5),     # the word types itself (the keyboard is in the shot)
          ("s10/swoosh.wav", T["exit"] - .12, -1),         # the shoe leaves the screen
          ("s10/uipop.wav", T["tag"], -3),                 # the tag lands on it
          ("s10/glassshine.wav", T["dici"] - .02, -6)]     # "d'ici." appears
    if os.environ.get("NOFX"): FX = []
    import numpy as np, soundfile as sf
    b, sr = sf.read(f"{P}/bed.wav", dtype="float32"); gg = np.ones(len(b), np.float32)
    for f, t, _g in FX:
        ln = sf.info(f"{SFX}/{f}").duration; i0, i1 = int((t - .03) * sr), int((t + ln) * sr)
        gg[max(0, i0):max(0, i1)] = np.minimum(gg[max(0, i0):max(0, i1)], 10 ** (-7 / 20))
    k = int(.02 * sr); gg = np.convolve(gg, np.ones(k) / k, mode="same").astype(np.float32)
    sf.write(f"{P}/bed_duck.wav", b * gg[:, None], sr)
    subprocess.run(["env", "MM_DEPTH=-14", "MM_NORIDE=1", "python3", f"{TOOLS}/motion_mix.py", f"{P}/bed_duck.wav", f"{A}/mix_lin.wav", json.dumps([[f"{SP}/audio/s7/sel/v_1.wav", V0]])], check=True)
    subprocess.run(["/home/user/voxcpm/.venv/bin/python", f"{TOOLS}/fx_mix.py", f"{A}/mix_lin.wav.raw.wav", f"{A}/mix.wav",
                    json.dumps([[f"{SFX}/{f}", t, g] for f, t, g in FX])], check=True)
