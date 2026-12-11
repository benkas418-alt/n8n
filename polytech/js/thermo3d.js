// Surfaces d'état d'un gaz parfait en 3D (air, 1 kg) : p-v-T et T-s-p.
// Le dessin vient des équations écrites ici (p·v = r·T ; s = cp·ln(T/T0) − r·ln(p/p0)), jamais d'une image.
// Rendu à la demande : rien ne tourne en boucle.
import * as THREE from '../vendor/three/three.module.min.js';
import { OrbitControls } from '../vendor/three/OrbitControls.js';

const r = 0.287, cv = 0.718, cp = 1.005, g = cp / cv, T0 = 300, p0 = 100, v0 = r * T0 / p0;
const tok = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const fr = (x, d = 0) => Number(x).toLocaleString('fr-FR', { maximumFractionDigits: d });

// Chaque surface : domaine (a, b), position 3D normalisée (x, y vertical, z) et les 4 transformations depuis l'état A.
const SURF = {
  pvT: {
    nom: 'Surface p-v-T', axes: ['v (m³/kg)', 'p (kPa)', 'T (K)'],
    a: [0.25, 2], b: [250, 900],                  // a = v, b = T
    val: (v, T) => [v, r * T / v, T],             // [x, y, z] physiques
    box: [[0.25, 2], [0, 1100], [250, 900]],
    paths: {
      T: (f) => { const v = 0.25 + 1.75 * f; return [v, r * T0 / v, T0]; },
      p: (f) => { const T = 250 + 650 * f, v = r * T / p0; return v > 2 ? null : [v, p0, T]; },
      v: (f) => { const T = 250 + 650 * f; return [v0, r * T / v0, T]; },
      s: (f) => { const v = 0.28 + 1.72 * f, T = T0 * Math.pow(v0 / v, g - 1); return T > 900 ? null : [v, r * T / v, T]; }
    }
  },
  Tsp: {
    nom: 'Surface T-s-p (entropie)', axes: ['s (kJ/kg·K)', 'T (K)', 'p (kPa)'],
    a: [-0.7, 0.7], b: [50, 1000],                // a = s, b = p
    val: (s, p) => [s, T0 * Math.exp((s + r * Math.log(p / p0)) / cp), p],
    box: [[-0.7, 0.7], [0, 1300], [50, 1000]],
    paths: {
      T: (f) => { const p = 50 + 950 * f; return [-r * Math.log(p / p0), T0, p]; },
      p: (f) => { const s = -0.7 + 1.4 * f, T = T0 * Math.exp(s / cp); return [s, T, p0]; },
      v: (f) => { const s = -0.7 + 1.4 * f, T = T0 * Math.exp(s / cv), p = r * T / v0; return p < 50 || p > 1000 ? null : [s, T, p]; },
      s: (f) => { const p = 50 + 950 * f; return [0, T0 * Math.pow(p / p0, (g - 1) / g), p]; }
    }
  }
};
// Point de vue de départ : face au côté montant de chaque surface (sinon on la voit par la tranche).
const VIEW = { pvT: [4.1, 3.0, -4.4], Tsp: [-4.4, 3.0, -4.1] };
const NOMS = { T: 'Isotherme (T constante)', p: 'Isobare (p constante)', v: 'Isochore (v constant)', s: 'Isentropique (s constante)' };
const TXT = {
  pvT: { T: 'Sur la surface, l’isotherme est l’hyperbole p = r·T/v.', p: 'L’isobare est une ligne horizontale de la surface : v grandit comme T.', v: 'L’isochore monte tout droit : p grandit comme T.', s: 'L’isentropique (p·v^1,4 = cte) descend plus vite que l’isotherme : en se détendant sans chaleur, le gaz se refroidit.' },
  Tsp: { T: 'L’isotherme est horizontale : à T fixée, s diminue quand p augmente (s = −r·ln(p/p0)).', p: 'L’isobare monte en exponentielle : T = T0·e^(s/cp). Pente dT/ds = T/cp.', v: 'L’isochore monte plus vite que l’isobare : T = T0·e^(s/cv), pente T/cv, et cv < cp.', s: 'L’isentropique est verticale : s ne change pas. C’est l’idéal d’un compresseur ou d’une turbine.' }
};

export function mount(root, opts = {}) {
  root.innerHTML = `<div class="viz v3d"><div class="seg sf" role="group"><button type="button" data-k="pvT" aria-pressed="${opts.surf !== 'Tsp'}">Surface p-v-T</button><button type="button" data-k="Tsp" aria-pressed="${opts.surf === 'Tsp'}">Surface T-s-p (entropie)</button></div>
    <canvas aria-label="Surface d’état d’un gaz parfait en 3D. Fais glisser pour tourner."></canvas>
    <p class="nogl" hidden>Ton navigateur n’affiche pas la 3D. Les mêmes courbes sont dessinées en 2D dans le schéma des transformations.</p>
    <div class="seg pt" role="group">${Object.entries(NOMS).map(([k, n], i) => `<button type="button" data-k="${k}" aria-pressed="${i === 0}">${n.split(' ')[0]}</button>`).join('')}</div>
    <div class="readout" aria-live="polite"><p class="big"></p><p class="small"></p></div>
    <p class="hint">Fais glisser pour tourner, pince pour zoomer. Air, 1 kg ; toutes les courbes partent de l’état A : 1 bar, 300 K.</p></div>`;
  const $ = (s) => root.querySelector(s), cvs = $('canvas');
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: cvs, antialias: true, alpha: true }); } catch { $('.nogl').hidden = false; cvs.hidden = true; }
  const C = { soft: new THREE.Color(tok('--accent-soft') || '#dbeae8'), acc: new THREE.Color(tok('--accent') || '#1b6e66'), line: new THREE.Color(tok('--muted') || '#5f605d'), ink: tok('--text') || '#1f201d' };
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x9aa09d, 1.7)); const sun = new THREE.DirectionalLight(0xffffff, 1.1); sun.position.set(3, 5, 4); scene.add(sun);
  const world = new THREE.Group(); scene.add(world);
  let surf = opts.surf === 'Tsp' ? 'Tsp' : 'pvT', path = 'T';
  const N = (x, [a, b]) => (x - a) / (b - a) * 2 - 1; // normalise sur [-1, 1]
  const P = (S, q) => new THREE.Vector3(N(q[0], S.box[0]), N(q[1], S.box[1]) * 0.8, N(q[2], S.box[2]));
  function label(text, pos) {
    const c = document.createElement('canvas'), x = c.getContext('2d'); c.width = 384; c.height = 80;
    x.font = '600 40px "Instrument Sans", system-ui, sans-serif'; x.fillStyle = C.ink; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(text, 192, 40);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthTest: false }));
    sp.scale.set(1.05, 0.22, 1); sp.position.copy(pos); return sp;
  }
  function build() {
    world.traverse((o) => { o.geometry?.dispose(); o.material?.map?.dispose(); o.material?.dispose?.(); }); world.clear();
    const S = SURF[surf], n = 48, pos = [], idx = [];
    for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) {
      const a = S.a[0] + (S.a[1] - S.a[0]) * i / n, b = S.b[0] + (S.b[1] - S.b[0]) * j / n, q = S.val(a, b);
      const yv = Math.min(Math.max(q[1], S.box[1][0]), S.box[1][1]); const v = P(S, [q[0], yv, q[2]]); pos.push(v.x, v.y, v.z);
    }
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const a = i * (n + 1) + j, b = a + n + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
    world.add(new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: C.soft, roughness: 0.9, side: THREE.DoubleSide, transparent: true, opacity: 0.92, polygonOffset: true, polygonOffsetFactor: 1 })));
    // Les 4 transformations : celle choisie en couleur, les autres en gris fin.
    for (const k of Object.keys(S.paths)) {
      const pts = []; for (let i = 0; i <= 120; i++) { const q = S.paths[k](i / 120); if (q && q[1] <= S.box[1][1]) pts.push(P(S, q)); }
      if (pts.length < 2) continue;
      const on = k === path, tube = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 160, on ? 0.022 : 0.008, 8, false);
      world.add(new THREE.Mesh(tube, new THREE.MeshBasicMaterial({ color: on ? C.acc : C.line })));
    }
    const A = new THREE.Mesh(new THREE.SphereGeometry(0.045, 16, 12), new THREE.MeshBasicMaterial({ color: C.acc }));
    A.position.copy(P(S, surf === 'pvT' ? [v0, p0, T0] : [0, T0, p0])); world.add(A, label('A', A.position.clone().add(new THREE.Vector3(0.12, 0.1, 0))));
    // Trois arêtes d'axes, avec leur nom.
    const o = new THREE.Vector3(-1, -0.8, -1), ends = [new THREE.Vector3(1, -0.8, -1), new THREE.Vector3(-1, 0.8, -1), new THREE.Vector3(-1, -0.8, 1)];
    ends.forEach((e, i) => {
      world.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([o, e]), new THREE.LineBasicMaterial({ color: C.line })));
      world.add(label(S.axes[i], e.clone().add(new THREE.Vector3(i === 0 ? 0.1 : 0, i === 1 ? 0.12 : -0.08, i === 2 ? 0.12 : 0))));
    });
    $('.big').textContent = NOMS[path]; $('.small').textContent = TXT[surf][path];
    render();
  }
  let need = true, raf = 0; const render = () => { need = true; };
  function view() { if (!renderer) return; cam.position.set(...VIEW[surf]); ctl.update(); render(); }
  const ctl = renderer ? new OrbitControls(cam, cvs) : null;
  if (renderer) {
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    ctl.enablePan = false; ctl.minDistance = 3; ctl.maxDistance = 9; view(); ctl.addEventListener('change', render);
    raf = requestAnimationFrame(function loop() { if (need) { renderer.render(scene, cam); need = false; } raf = requestAnimationFrame(loop); });
  }
  const resize = () => { if (!renderer) return; const w = cvs.clientWidth || 320, h = Math.round(Math.min(420, Math.max(300, w * 0.8))); renderer.setSize(w, h, false); cvs.style.height = h + 'px'; cam.aspect = w / h; cam.updateProjectionMatrix(); render(); };
  const ro = new ResizeObserver(resize); ro.observe(cvs);
  const segs = (sel, on) => root.querySelectorAll(sel + ' button').forEach((b) => b.onclick = () => { root.querySelectorAll(sel + ' button').forEach((x) => x.setAttribute('aria-pressed', x === b)); on(b.dataset.k); });
  segs('.sf', (k) => { surf = k; view(); build(); }); segs('.pt', (k) => { path = k; build(); });
  build(); resize();
  root.__forge3d = { surf: () => surf, path: () => path };
  return () => { cancelAnimationFrame(raf); ro.disconnect(); ctl?.dispose(); world.traverse((o) => { o.geometry?.dispose(); o.material?.map?.dispose(); o.material?.dispose?.(); }); renderer?.dispose(); };
}
