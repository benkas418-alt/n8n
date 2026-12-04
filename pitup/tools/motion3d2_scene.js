// Scene of build_motion3d2.py (three.js). T (times), D (duration) and CAT (categories) are set by the build script.
// v2: the phone is the validated CSS phone of build_launch3.py (phone3d.py), placed in the 3D room by a CSS3DRenderer
// that uses the same camera. three.js only keeps an invisible body for its shadow on the desk.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RectAreaLightUniformsLib } from 'three/addons/lights/RectAreaLightUniformsLib.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { CSS3DRenderer, CSS3DObject } from 'three/addons/renderers/CSS3DRenderer.js';

const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const pr = (t, a, d) => cl((t - a) / d);
const eo = x => 1 - Math.pow(1 - x, 3), eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const back = x => { const c = 1.6; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, x) => a + (b - a) * x;
const img = s => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = s; });

await document.fonts.load('700 144px P'); await document.fonts.load('600 55px P'); await document.fonts.load('italic 144px S');
const LOGOS = [];
const [SHOE, ICON, WORD, AS, GP, MARKET, RDCAPP] = await Promise.all(['assets/shoe.png', 'assets/icon_blue.png', 'assets/logo_word_navy.png',
  'assets/appstore.svg', 'assets/Google_Play_Store_badge_EN.svg', 'assets/app/market.jpg', 'assets/app/rdc.jpg'].map(img));
for (let i = 0; i < 14; i++) LOGOS.push(await img(`assets/logo/w${String(i).padStart(2, '0')}.jpg`));
for (const c of CAT) c.img = await img('assets/' + c[1]);

const R = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true });
R.setSize(1080, 1920, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; RectAreaLightUniformsLib.init();
const S = new THREE.Scene(); S.background = new THREE.Color(0x0a0a0b); S.fog = new THREE.Fog(0x0a0a0b, 3.2, 6.5);
const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .22;
const C = new THREE.PerspectiveCamera(42, 1080 / 1920, .05, 20);

// ---- room
const desk = new THREE.Mesh(new THREE.PlaneGeometry(8, 5), new THREE.MeshStandardMaterial({ color: 0xc4bfb7, roughness: .62 }));
desk.rotation.x = -Math.PI / 2; desk.receiveShadow = true; S.add(desk);
const wall = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), new THREE.MeshStandardMaterial({ color: 0x161618, roughness: .9 }));
wall.position.set(0, 2, -1.1); S.add(wall);
// ---- monitor
const SW = 1.2, SH = SW * 9 / 16, SY = .66;
const dark = new THREE.MeshStandardMaterial({ color: 0x1b1b1d, roughness: .45, metalness: .35 });
const add = (geo, mat, x, y, z, sh = true) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = sh; S.add(m); return m; };
add(new RoundedBoxGeometry(SW + .03, SH + .045, .032, 4, .01), dark, 0, SY, 0);
add(new RoundedBoxGeometry(.07, .42, .03, 3, .01), dark, 0, .25, -.07);
add(new RoundedBoxGeometry(.38, .016, .24, 3, .007), dark, 0, .008, -.02);
const sc = document.createElement('canvas'); sc.width = 1920; sc.height = 1080; const g = sc.getContext('2d');
const tex = new THREE.CanvasTexture(sc); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
add(new THREE.PlaneGeometry(SW, SH), new THREE.MeshPhysicalMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: tex, roughness: .22, clearcoat: .4 }), 0, SY + .006, .0165, false);
const bar = add(new THREE.CylinderGeometry(.011, .011, .52, 16), dark, 0, SY + SH / 2 + .045, .03); bar.rotation.z = Math.PI / 2;
add(new THREE.BoxGeometry(.5, .003, .006), new THREE.MeshBasicMaterial({ color: 0xfff4e6 }), 0, SY + SH / 2 + .033, .038, false);
const spot = new THREE.SpotLight(0xfff1e0, 4.2, 3, .95, 1, 1.4); spot.position.set(0, SY + SH / 2 + .03, .06); spot.target.position.set(0, 0, .55);
spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); spot.shadow.radius = 6; spot.shadow.bias = -.0004; S.add(spot, spot.target);
const glow = new THREE.RectAreaLight(0xeef3ff, 2.2, SW, SH); glow.position.set(0, SY, .03); glow.lookAt(0, SY, 2); S.add(glow);
S.add(new THREE.HemisphereLight(0x9aa4b4, 0x2a2622, .25));
// ---- keyboard
const kb = new THREE.Group(); kb.position.set(.02, 0, .62); kb.rotation.y = -.05; S.add(kb);
const kbBase = new THREE.Mesh(new RoundedBoxGeometry(.78, .028, .27, 4, .01), new THREE.MeshStandardMaterial({ color: 0xcfcdc8, roughness: .5, metalness: .15 }));
kbBase.position.y = .016; kbBase.castShadow = kbBase.receiveShadow = true; kb.add(kbBase);
const capW = new THREE.MeshStandardMaterial({ color: 0xeeece6, roughness: .55 }), capD = new THREE.MeshStandardMaterial({ color: 0x2a2a2d, roughness: .5 });
const U = .0475, rows = [[1, 13, 2], [1.5, 12, 1.5], [1.75, 11, 2.25], [2.25, 10, 2.75], [1.25, 1.25, 1.25, 6.25, 1.25, 1.25, 1.25]];
rows.forEach((row, ri) => {
  const keys = row.length === 3 ? [row[0], ...Array(row[1]).fill(1), row[2]] : row; let x = -.36; const z = -.1 + ri * U;
  keys.forEach((wd, ki) => {
    const dk = (ki === 0 || ki === keys.length - 1 || (ri === 4 && wd !== 6.25) || (ri === 0 && ki > keys.length - 4));
    const k = new THREE.Mesh(new RoundedBoxGeometry(wd * U - .006, .022, U - .006, 3, .005), dk ? capD : capW);
    k.position.set(x + wd * U / 2, .04, z); k.castShadow = k.receiveShadow = true; kb.add(k); x += wd * U;
  });
});
// ---- the shoe that leaves the screen (cut-out on a plane) and its dashed frame + tag
const st = new THREE.CanvasTexture(SHOE); st.colorSpace = THREE.SRGBColorSpace; const shoeAR = SHOE.height / SHOE.width;
const shoe = new THREE.Mesh(new THREE.PlaneGeometry(1, shoeAR), new THREE.MeshStandardMaterial({ map: st, alphaTest: .5, roughness: .55, side: THREE.DoubleSide, emissive: 0xffffff, emissiveMap: st, emissiveIntensity: .18 }));
shoe.castShadow = true; shoe.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: st, alphaTest: .5 }); shoe.visible = false; S.add(shoe);
const fc = document.createElement('canvas'); fc.width = 1024; fc.height = 900; const fg = fc.getContext('2d');
const ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace;
const frame = new THREE.Mesh(new THREE.PlaneGeometry(1, 900 / 1024), new THREE.MeshBasicMaterial({ map: ft, transparent: true, toneMapped: false, depthWrite: false })); frame.visible = false; S.add(frame);
// ---- the phone (larger than life, like the shoe): the DOM phone of phone3d.py, its screen drawn on a canvas
const PH = .42, PK = PH / 900;   // 900 px = the phone height in phone3d.py
const phone = new THREE.Group(); S.add(phone); phone.visible = false;
const caster = new THREE.Mesh(new RoundedBoxGeometry(430 * PK, PH, 38 * PK, 6, .03), new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }));
caster.castShadow = true; phone.add(caster);   // invisible in the picture, casts the phone's shadow on the desk
const pc = document.getElementById('pscr'), pg = pc.getContext('2d'), GLASS = document.getElementById('glass3d');
const pobj = new CSS3DObject(document.getElementById('phone3d')); pobj.element.style.transformStyle = 'preserve-3d';
// The CSS layer is drawn in a copy of the room scaled x1000: in metres the phone layers would be 0.0002 px apart and Chrome's depth sort fails.
const CSC = 1000, CS = new THREE.Scene(), CC = C.clone(); CC.near *= CSC; CC.far *= CSC; CC.updateProjectionMatrix();
pobj.scale.set(PK * CSC, PK * CSC, PK * CSC); CS.add(pobj);
const CR = new CSS3DRenderer({ element: document.getElementById('css3d') }); CR.setSize(1080, 1920);
const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3();
function renderCSS() {
  phone.updateMatrixWorld(true); phone.matrixWorld.decompose(_p, _q, _s);
  pobj.position.copy(_p).multiplyScalar(CSC); pobj.quaternion.copy(_q); pobj.visible = phone.visible;
  CC.position.copy(C.position).multiplyScalar(CSC); CC.quaternion.copy(C.quaternion); CC.updateMatrixWorld(true);
  CR.render(CS, CC);
}

// ---- screen helpers
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
// centered line made of parts [[text, serif, color]]
function line(parts, y, size, a = 1) {
  const f = p => p[1] ? `italic ${size}px S` : `700 ${size}px P`;
  let tw = 0; for (const p of parts) { g.font = f(p); tw += g.measureText(p[0]).width; }
  let x = 960 - tw / 2; g.save(); g.globalAlpha = a; g.textAlign = 'left';
  for (const p of parts) { g.font = f(p); g.fillStyle = p[2] || '#0d1b2a'; g.fillText(p[0], x, y + 30 * (1 - a)); x += g.measureText(p[0]).width; }
  g.restore();
}
const GL = '<>&#$*@%!?/+=';
function decode(word, x0, y, size, t0, t1, t, center = true) {
  g.font = `700 ${size}px P`; g.textAlign = 'left'; let x = center ? 960 - g.measureText(word).width / 2 : x0;
  for (let i = 0; i < word.length; i++) {
    if (t < t0 + i * .025) break;
    const ti = t0 + .12 + i * (t1 - t0 - .2) / word.length, done = t >= ti;
    g.fillStyle = done ? '#0d1b2a' : (i % 3 === 0 ? '#1f88c9' : i % 3 === 1 ? '#9aa3ad' : '#0d1b2a');
    g.fillText(done ? word[i] : GL[(i * 7 + Math.floor(t * 30)) % GL.length], x, y); x += g.measureText(word[i]).width;
  }
}
function fitImg(c, im, x, y, w, h) { const k = Math.min(w / im.width, h / im.height); c.drawImage(im, x + (w - im.width * k) / 2, y + (h - im.height * k) / 2, im.width * k, im.height * k); }
const CARD = { x: 660, y: 330, w: 600, h: 520 };
function shoeRectOnCard(k) { const w = 470 * k, h = w * shoeAR; return { x: 960 - w / 2, y: CARD.y + 40 + (380 - h) / 2, w, h }; }

// ---- screen scenes
function sceneA(t) {
  if (t > T.tu2 + .1) {
    line([['tu le trouves dans']], 520, 89, eo(pr(t, T.tu2 - .05, .25)));
    line([['une boutique '], ['d’ici.', 1, '#1f88c9']], 700, 144, eo(pr(t, T.une - .05, .25)));
    return;
  }
  const up = eio(pr(t, T.card - .1, .45)), sz = lerp(144, 89, up), y = lerp(600, 255, up);
  decode('Lubumbashi', 0, y, sz, T.dec0, T.dec1, t);
  const ca = back(pr(t, T.card, .42)); if (ca <= 0) return;
  g.save(); g.translate(960, CARD.y + CARD.h / 2); g.scale(ca, ca); g.translate(-960, -(CARD.y + CARD.h / 2));
  g.shadowColor = 'rgba(13,27,42,.16)'; g.shadowBlur = 50; g.shadowOffsetY = 18; g.fillStyle = '#fff'; rr(g, CARD.x, CARD.y, CARD.w, CARD.h, 34); g.fill(); g.shadowColor = 'transparent';
  g.fillStyle = '#e9edf1'; rr(g, CARD.x + 24, CARD.y + 24, CARD.w - 48, 400, 24); g.fill();
  if (t < T.exit) { const k = 1 + .06 * eo(pr(t, T.lift, T.exit - T.lift)); const s = shoeRectOnCard(k); g.drawImage(SHOE, s.x, s.y - 14 * (k - 1) / .06, s.w, s.h); }
  else { g.setLineDash([16, 12]); g.lineDashOffset = -t * 60; g.strokeStyle = 'rgba(31,136,201,.55)'; g.lineWidth = 4; rr(g, CARD.x + 40, CARD.y + 40, CARD.w - 80, 368, 18); g.stroke(); g.setLineDash([]); }
  g.font = '600 34px P'; g.fillStyle = '#0d1b2a'; g.textAlign = 'left'; g.fillText('Nike Shox TL', CARD.x + 34, CARD.y + 480); g.restore();
}
function sceneB(t) {   // the category menu: the arrow steps to each word she says, the product card changes
  let k = 0; for (let i = 0; i < CAT.length; i++) if (t >= CAT[i][3] - .02) k = i;
  const a0 = eo(pr(t, T.b - .15, .3));
  g.save(); g.globalAlpha = a0;
  const MX = 360, MY = 380, LH = 140;
  for (let i = 0; i < CAT.length; i++) {
    const on = i === k; g.font = `700 ${on ? 68 : 55}px P`; g.textAlign = 'left';
    g.fillStyle = on ? '#0d1b2a' : '#b3b9c0'; g.fillText(CAT[i][0], MX + 70, MY + i * LH + (on ? 28 : 18));
  }
  // the arrow glides to the active line
  const prev = Math.max(0, k - 1), ka = eo(pr(t, CAT[k][3] - .02, .22)), ay = MY + lerp(prev, k, k === 0 ? 1 : ka) * LH;
  g.fillStyle = '#1f88c9'; g.beginPath(); g.moveTo(MX - 10, ay - 18); g.lineTo(MX + 34, ay + 2); g.lineTo(MX - 10, ay + 22); g.closePath(); g.fill();
  // product card on the right
  const cx = 1060, cy = 250, cw = 500, ch = 640, s = back(pr(t, CAT[k][3] - .02, .35)), lift = 40 * (1 - eo(pr(t, CAT[k][3] - .02, .3)));
  g.translate(cx + cw / 2, cy + ch / 2 + lift); g.scale(.92 + .08 * s, .92 + .08 * s); g.translate(-(cx + cw / 2), -(cy + ch / 2));
  g.shadowColor = 'rgba(13,27,42,.16)'; g.shadowBlur = 50; g.shadowOffsetY = 18; g.fillStyle = '#fff'; rr(g, cx, cy, cw, ch, 34); g.fill(); g.shadowColor = 'transparent';
  g.fillStyle = '#e9edf1'; rr(g, cx + 24, cy + 24, cw - 48, 460, 24); g.fill();
  fitImg(g, CAT[k].img, cx + 60, cy + 50, cw - 120, 410);
  g.font = '600 34px P'; g.fillStyle = '#8a8f96'; g.fillText('Boutique', cx + 34, cy + 545);
  g.font = '700 55px P'; if (g.measureText(CAT[k][2]).width > cw - 68) g.font = '700 40px P'; g.fillStyle = '#0d1b2a'; g.fillText(CAT[k][2], cx + 34, cy + 610);
  g.restore();
}
function sceneC(t) {   // the wall of real shop logos, then "créée par des jeunes lushois."
  if (t >= T.par - .1) {
    line([['créée par des jeunes']], 470, 89, eo(pr(t, T.par - .1, .25)));
    line([['lushois.', 1, '#1f88c9']], 680, 233, eo(pr(t, T.lush - .1, .3)));
    return;
  }
  line([['Aujourd’hui,']], 300, 89, eo(pr(t, T.c - .1, .25)));
  const cols = 5, tw = 170, gap = 30, x0 = 960 - (cols * tw + (cols - 1) * gap) / 2;
  for (let i = 0; i < 14; i++) {
    const r = Math.floor(i / cols), c = i % cols, a = back(pr(t, T.ces + i * .04, .35)); if (a <= 0) continue;
    const x = x0 + c * (tw + gap), y = 370 + r * (tw + gap);
    g.save(); g.translate(x + tw / 2, y + tw / 2); g.scale(a, a); g.translate(-(x + tw / 2), -(y + tw / 2));
    g.shadowColor = 'rgba(13,27,42,.14)'; g.shadowBlur = 30; g.shadowOffsetY = 10; g.fillStyle = '#fff'; rr(g, x, y, tw, tw, 30); g.fill(); g.shadowColor = 'transparent';
    g.save(); rr(g, x + 14, y + 14, tw - 28, tw - 28, 20); g.clip(); fitImg(g, LOGOS[i], x + 14, y + 14, tw - 28, tw - 28); g.restore(); g.restore();
  }
}
function route(t, a, b) {   // a dotted path from the shop to the home, drawn as she says "nous te livrons"
  const P0 = [560, 760], P1 = [1360, 540], c1 = [760, 420], c2 = [1180, 900];
  const bz = u => [0, 1].map(j => Math.pow(1 - u, 3) * P0[j] + 3 * Math.pow(1 - u, 2) * u * c1[j] + 3 * (1 - u) * u * u * c2[j] + u * u * u * P1[j]);
  const k = eio(pr(t, a, b - a)); g.save();
  g.fillStyle = '#eceae5'; rr(g, 380, 330, 1160, 620, 40); g.fill();
  g.strokeStyle = 'rgba(13,27,42,.06)'; g.lineWidth = 2; for (let x = 420; x < 1540; x += 80) { g.beginPath(); g.moveTo(x, 330); g.lineTo(x, 950); g.stroke(); } for (let y = 370; y < 950; y += 80) { g.beginPath(); g.moveTo(380, y); g.lineTo(1540, y); g.stroke(); }
  g.setLineDash([18, 14]); g.strokeStyle = '#1f88c9'; g.lineWidth = 8; g.beginPath();
  for (let u = 0; u <= k; u += .01) { const p = bz(u); u === 0 ? g.moveTo(p[0], p[1]) : g.lineTo(p[0], p[1]); } g.stroke(); g.setLineDash([]);
  const pin = (p, col, lab) => { g.fillStyle = col; g.beginPath(); g.arc(p[0], p[1], 22, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(p[0], p[1], 9, 0, 7); g.fill();
    g.font = '600 34px P'; g.fillStyle = '#0d1b2a'; g.textAlign = 'center'; g.fillText(lab, p[0], p[1] + 70); };
  pin(P0, '#1f88c9', 'MekorStore'); if (k > .02) { const p = bz(k); g.fillStyle = '#0d1b2a'; g.beginPath(); g.arc(p[0], p[1], 16, 0, 7); g.fill(); }
  g.globalAlpha = eo(pr(t, b - .1, .25)); pin(P1, '#0d1b2a', 'Chez toi'); g.restore();
}
function sceneD(t) {
  line([['Tu commandes chez elle,']], 255, 89, eo(pr(t, T.d - .1, .25)));
  if (t > T.nous - .15) { route(t, T.nous - .1, T.dend + .1); line([['et nous te '], ['livrons.', 1, '#1f88c9']], 1030, 89, eo(pr(t, T.livr - .1, .25))); }
}
function sceneE(t) {   // one shop gets its orders and grows
  line([['Chaque commande fait grandir']], 250, 68, eo(pr(t, T.e - .1, .25)));
  const gr = eio(pr(t, T.gran - .05, .6)), sc0 = back(pr(t, T.e - .05, .4)) * (1 + .1 * gr);
  const cx = 960, cy = 660, cw = 760, ch = 230;
  g.save(); g.translate(cx, cy); g.scale(sc0, sc0);
  g.shadowColor = 'rgba(13,27,42,.16)'; g.shadowBlur = 50; g.shadowOffsetY = 18; g.fillStyle = '#fff'; rr(g, -cw / 2, -ch / 2, cw, ch, 36); g.fill(); g.shadowColor = 'transparent';
  g.save(); rr(g, -cw / 2 + 30, -ch / 2 + 30, 170, 170, 30); g.clip(); fitImg(g, LOGOS[12], -cw / 2 + 30, -ch / 2 + 30, 170, 170); g.restore();
  g.textAlign = 'left'; g.font = '700 55px P'; g.fillStyle = '#0d1b2a'; g.fillText('MekorStore', -cw / 2 + 235, -14);
  g.font = '600 34px P'; g.fillStyle = '#8a8f96'; g.fillText('Lubumbashi', -cw / 2 + 235, 40);
  // growth line, no figures
  g.strokeStyle = '#1f88c9'; g.lineWidth = 12; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); const pts = [[0, 75], [50, 55], [100, 62], [150, 20], [200, -25], [250, -80]];
  const n = Math.max(1, Math.floor(gr * (pts.length - 1)) + 1); for (let i = 0; i < n; i++) { const p = pts[i]; i ? g.lineTo(cw / 2 - 300 + p[0], p[1]) : g.moveTo(cw / 2 - 300 + p[0], p[1]); } g.stroke();
  g.restore();
  // two order notifications
  [[T.ecmd + .1, 'maillot Congo DRC', -310, 400], [T.gran + .05, 'maillot USA', 310, 440]].forEach(([tt, name, dx, yy]) => {
    const a = back(pr(t, tt, .35)); if (a <= 0) return;
    g.save(); g.translate(960 + dx, yy); g.scale(a, a); g.rotate(dx < 0 ? -.03 : .03);
    g.font = '600 34px P'; const tw = Math.max(g.measureText('Nouvelle commande').width, g.measureText(name).width) + 150;
    g.shadowColor = 'rgba(13,27,42,.2)'; g.shadowBlur = 30; g.shadowOffsetY = 10; g.fillStyle = '#fff'; rr(g, -tw / 2, -60, tw, 120, 30); g.fill(); g.shadowColor = 'transparent';
    g.fillStyle = '#1f88c9'; g.beginPath(); g.arc(-tw / 2 + 55, 0, 24, 0, 7); g.fill();
    g.textAlign = 'left'; g.fillStyle = '#0d1b2a'; g.fillText('Nouvelle commande', -tw / 2 + 100, -8); g.fillStyle = '#8a8f96'; g.fillText(name, -tw / 2 + 100, 36); g.restore();
  });
  line([['une boutique de chez '], ['nous.', 1, '#1f88c9']], 1010, 89, eo(pr(t, T.ebtq - .1, .25)));
}
function sceneF(t) {   // "Télécharge l'appli" -> PitUp decodes -> the logo -> the stores
  line([['Télécharge l’appli,']], 255, 89, eo(pr(t, T.f - .1, .25)));
  const L = T.logo;
  if (t < L) decode('PitUp', 0, 600, 233, L - .5, L, t);
  else {
    const a = back(pr(t, L, .4)), ih = 230, wh = 150, ww = wh * WORD.width / WORD.height, tot = ih + 40 + ww;
    g.save(); g.translate(960, 520); g.scale(a, a); g.drawImage(ICON, -tot / 2, -ih / 2, ih, ih); g.drawImage(WORD, -tot / 2 + ih + 40, -wh / 2 + 6, ww, wh); g.restore();
  }
  line([['le commerce, '], ['simplement.', 1, '#1f88c9']], 790, 89, eo(pr(t, T.com - .1, .25)));
  const ba = eo(pr(t, T.fend + .1, .35));
  if (ba > 0) { g.save(); g.globalAlpha = ba; const h = 110, w1 = h * AS.width / AS.height, w2 = h * GP.width / GP.height, x = 960 - (w1 + w2 + 40) / 2;
    g.font = '600 34px P'; g.fillStyle = '#8a8f96'; g.textAlign = 'center'; g.fillText('Disponible sur', 960, 900);
    g.drawImage(AS, x, 930, w1, h); g.drawImage(GP, x + w1 + 40, 930, w2, h); g.restore(); }
}
function drawScreen(t) {
  g.fillStyle = '#f3f1ed'; g.fillRect(0, 0, 1920, 1080);
  g.drawImage(ICON, 190, 44, 84, 84); g.drawImage(WORD, 290, 60, 52 * WORD.width / WORD.height, 52);
  g.font = '600 34px P'; g.fillStyle = '#8a8f96'; g.textAlign = 'right'; g.fillText('Lubumbashi · +100 boutiques locales', 1730, 98);
  g.fillStyle = 'rgba(13,27,42,.08)'; g.fillRect(190, 150, 1540, 2);
  if (t < T.b - .2) sceneA(t); else if (t < T.c - .15) sceneB(t); else if (t < T.d - .15) sceneC(t);
  else if (t < T.e - .15) sceneD(t); else if (t < T.f - .15) sceneE(t); else sceneF(t);
  tex.needsUpdate = true;
}
function drawPhone(t) {
  const im = t < T.d ? MARKET : RDCAPP, PCH = pc.height; pg.fillStyle = '#fff'; pg.fillRect(0, 0, 620, PCH);
  pg.drawImage(im, 0, 0, 620, 620 * im.height / im.width);
  if (t >= T.d) {   // the tap on "Acheter maintenant" (button centre 954,2443 in the 1290-wide capture, measured 4 Dec.; v1 used 760,2327, beside it)
    const s = 620 / 1290, bx = 954 * s, by = 2443 * s, k = pr(t, T.tap - .25, .25), pr2 = pr(t, T.tap, .12) * (1 - pr(t, T.tap + .15, .2));
    if (pr2 > 0) { pg.fillStyle = `rgba(0,0,0,${.18 * pr2})`; rr(pg, 666 * s, 2380 * s, 576 * s, 126 * s, 30 * s); pg.fill(); }
    if (k > 0 && t < T.tap + .6) { pg.strokeStyle = `rgba(31,136,201,${.9 * (1 - pr(t, T.tap + .1, .5))})`; pg.lineWidth = 6; pg.beginPath(); pg.arc(bx, by, 26 + 40 * pr(t, T.tap, .5), 0, 7); pg.stroke();
      pg.fillStyle = 'rgba(13,27,42,.35)'; pg.beginPath(); pg.arc(bx, by, 26 * (1 - .2 * pr2), 0, 7); pg.fill(); }
    const sh = eo(pr(t, T.tap + .45, .35));   // order sent sheet
    if (sh > 0) { const y = PCH - 300 * sh; pg.fillStyle = '#fff'; pg.shadowColor = 'rgba(0,0,0,.25)'; pg.shadowBlur = 30; rr(pg, 20, y, 580, 260, 34); pg.fill(); pg.shadowColor = 'transparent';
      pg.fillStyle = '#1f88c9'; pg.beginPath(); pg.arc(80, y + 90, 30, 0, 7); pg.fill(); pg.strokeStyle = '#fff'; pg.lineWidth = 7; pg.beginPath(); pg.moveTo(66, y + 90); pg.lineTo(77, y + 101); pg.lineTo(96, y + 79); pg.stroke();
      pg.font = '700 34px P'; pg.fillStyle = '#0d1b2a'; pg.textAlign = 'left'; pg.fillText('Commande envoyée', 130, y + 80); pg.font = '600 34px P'; pg.fillStyle = '#8a8f96'; pg.fillText('à MekorStore', 130, y + 125); }
  }
  GLASS.style.backgroundPosition = `${100 - 100 * pr(t, T.phin + .2, 1.6)}% 0`;   // the light slides across the glass once
}
function drawFrame(t) {
  fg.clearRect(0, 0, 1024, 900); const a = pr(t, T.tag - .08, .2) * (1 - pr(t, T.back - .2, .2)); if (a <= 0) return;
  fg.globalAlpha = a; fg.setLineDash([26, 18]); fg.lineDashOffset = -t * 90; fg.strokeStyle = '#1f88c9'; fg.lineWidth = 7; fg.beginPath(); fg.roundRect(20, 60, 984, 640, 28); fg.stroke(); fg.setLineDash([]);
  const k = back(pr(t, T.tag, .4)), rot = lerp(-.16, -.035, eo(pr(t, T.tag + .1, .5)));
  fg.save(); fg.translate(300, 70); fg.rotate(rot); fg.scale(k, k); fg.font = '600 55px P'; const tw = fg.measureText('Nike Shox TL').width;
  fg.fillStyle = '#fff'; fg.shadowColor = 'rgba(0,0,0,.25)'; fg.shadowBlur = 18; fg.beginPath(); fg.roundRect(-30, -52, tw + 130, 104, 52); fg.fill(); fg.shadowColor = 'transparent';
  fg.setLineDash([14, 10]); fg.lineDashOffset = -t * 60; fg.strokeStyle = '#1f88c9'; fg.lineWidth = 5; fg.stroke(); fg.setLineDash([]);
  fg.fillStyle = '#1f88c9'; fg.beginPath(); fg.arc(18, 0, 14, 0, 7); fg.fill(); fg.fillStyle = '#0d1b2a'; fg.textAlign = 'left'; fg.textBaseline = 'middle'; fg.fillText('Nike Shox TL', 52, 3);
  fg.restore(); ft.needsUpdate = true;
}
const s2w = (px, py) => new THREE.Vector3((px / 1920 - .5) * SW, SY + .006 - (py / 1080 - .5) * SH, .018);

// ---- camera: key positions, eased between them; a small handheld drift on top
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const KEYS = [[0, V3(.06, .74, 2.62), V3(0, .5, 0)], [T.aend, V3(-.02, .70, 2.3), V3(0, .52, 0)],
  [T.b + .3, V3(0, .70, 2.05), V3(0, .6, 0)], [T.c - .2, V3(.02, .70, 1.98), V3(0, .6, 0)],
  [T.sur + .6, V3(.08, .66, 2.4), V3(.06, .5, 0)], [T.d - .1, V3(.06, .66, 2.3), V3(.06, .5, 0)],
  [T.cmd + .2, V3(.26, .45, 1.3), V3(.3, .32, .55)], [T.nous - .2, V3(.27, .45, 1.26), V3(.3, .32, .55)],
  [T.nous + .35, V3(0, .70, 2.05), V3(0, .58, 0)], [T.e + .3, V3(0, .70, 1.9), V3(0, .6, 0)], [T.f - .2, V3(0, .70, 1.9), V3(0, .6, 0)],
  [D, V3(0, .68, 1.6), V3(0, .63, 0)]];
function cam(t) {
  let i = 0; while (i < KEYS.length - 2 && t >= KEYS[i + 1][0]) i++;
  const [t0, p0, l0] = KEYS[i], [t1, p1, l1] = KEYS[i + 1], k = eio(pr(t, t0, t1 - t0));
  C.position.lerpVectors(p0, p1, k); const look = l0.clone().lerp(l1, k);
  C.position.x += .004 * Math.sin(t * 1.7) + .002 * Math.sin(t * 4.3); C.position.y += .003 * Math.sin(t * 2.1 + 1);
  C.lookAt(look); C.rotation.z += .006 * Math.sin(t * 1.3); return look;
}
const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, C));
const bokeh = new BokehPass(S, C, { focus: 1.9, aperture: .0035, maxblur: .007 }); comp.addPass(bokeh); comp.addPass(new OutputPass());

function render(t) {
  drawScreen(t); drawFrame(t); drawPhone(t);
  const look = cam(t); let focusOn = look;
  // shoe: out of the screen on the hit, floats, back into the screen when the menu comes
  if (t >= T.exit && t < T.back + .45) {
    shoe.visible = true;
    const s0 = shoeRectOnCard(1.06), c0 = s2w(s0.x + s0.w / 2, s0.y - 14 + s0.h / 2), w0 = s0.w / 1920 * SW;
    const f = eo(pr(t, T.exit, .55)) * (1 - eio(pr(t, T.back, .45))), c1 = V3(.1, .3, .66);
    shoe.position.lerpVectors(c0, c1, f); shoe.position.y += Math.sin((t - T.exit) * 2.2) * .012 * pr(t, T.exit + .5, .4) * f + .08 * Math.sin(Math.PI * f) * (t < T.back ? 1 : 0);
    const wd = lerp(w0, .40, f); shoe.scale.set(wd, wd, wd);
    shoe.rotation.set(lerp(0, -.12, f), lerp(0, .28, f) + .05 * Math.sin((t - T.exit) * 1.3) * f, lerp(0, .07, f));
    shoe.material.opacity = 1; shoe.visible = !(t > T.back + .4);
    frame.visible = t >= T.tag - .08 && t < T.back; frame.position.copy(shoe.position).add(V3(0, 0, .002)); frame.rotation.copy(shoe.rotation); frame.scale.set(wd * 1.05, wd * 1.05, 1);
    if (t < T.back) focusOn = look.clone().lerp(shoe.position, eio(pr(t, T.exit + .15, .35)) * (1 - eio(pr(t, T.dici - .5, .5)) * .6));
  } else { shoe.visible = false; frame.visible = false; }
  // phone: flies in on "sur une appli", stays for the order, leaves before "Chaque commande"
  if (t >= T.phin && t < T.phout + .5) {
    phone.visible = true; const fi = eo(pr(t, T.phin, .6)), fo = eio(pr(t, T.phout, .5));
    const p = V3(lerp(.95, .3, fi) + 1.1 * fo, lerp(.5, .3, fi) + .12 * fo, lerp(.9, .55, fi) + .1 * fo);
    phone.position.copy(p); phone.position.y += .01 * Math.sin(t * 2);
    phone.rotation.set(-.08 - .1 * fo, lerp(-1.1, -.38, fi) + .04 * Math.sin(t * 1.1) - .7 * fo, lerp(-.25, -.04, fi) - .25 * fo);
    if (t > T.d - .3 && t < T.nous + .2) focusOn = phone.position;
  } else phone.visible = false;
  bokeh.uniforms.focus.value = C.position.distanceTo(focusOn);
  comp.render(); renderCSS();
}
const tl = gsap.timeline({ paused: true });
tl.to({}, { duration: D, onUpdate() { render(tl.time()); } });
render(0); window.render = render; window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
