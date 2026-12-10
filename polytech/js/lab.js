// Laboratoire : installations industrielles en 3D (Three.js, chargé seulement ici).
// Règles : le modèle est dessiné en code (léger, hors ligne) ; aucun mouvement en boucle ;
// les chiffres du bilan viennent de formules écrites ci-dessous, jamais de l'IA.
import * as THREE from '../vendor/three/three.module.min.js';
import { OrbitControls } from '../vendor/three/OrbitControls.js';

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const tok = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const fr = (x, d = 0) => Number(x).toLocaleString('fr-FR', { maximumFractionDigits: d, minimumFractionDigits: d });

export const LABS = [
  { id: 'haut-fourneau', titre: 'Le haut-fourneau', cours: 'metgen', resume: 'Du minerai de fer à la fonte : les zones, les réactions et le bilan matière.', pret: true },
  { id: 'broyeur', titre: 'Le broyeur à boulets', cours: 'procedes', resume: 'Broyage du minerai, granulométrie et énergie (loi de Bond).', pret: false },
  { id: 'cellule-electrolyse', titre: 'La cellule d’électrolyse du cuivre', cours: 'electro', resume: 'Anodes, cathodes, électrolyte et rendement de courant.', pret: false }
];

export function labIndex(root) {
  root.innerHTML = `<h1>Laboratoire</h1>
    <p class="lead">Des installations industrielles en 3D. Tourne-les, ouvre-les, touche chaque partie et fais varier les réglages.</p>
    <div class="labs">${LABS.map((l) => l.pret
      ? `<a class="panel lab-card" href="#/lab/${l.id}"><span class="t">${esc(l.titre)}</span><span class="muted">${esc(l.resume)}</span><span class="go">Ouvrir le laboratoire</span></a>`
      : `<div class="panel lab-card soon"><span class="t">${esc(l.titre)}</span><span class="muted">${esc(l.resume)}</span><span class="go muted">En préparation</span></div>`).join('')}</div>`;
  return () => {};
}

// ---------- Données du haut-fourneau (valeurs de manuel) ----------
const ZONES = [
  { id: 'gueulard', nom: 'Gueulard', t: '≈ 150 à 250 °C', y: [9, 10], txt: 'Le sommet. On y verse par couches le minerai, le coke et le fondant (calcaire). Les gaz sortent par là, refroidis, et sont récupérés comme combustible.', rx: ['Séchage : l’eau du minerai s’évapore.'] },
  { id: 'cuve', nom: 'Cuve', t: '≈ 400 à 900 °C', y: [3.8, 9], txt: 'La charge descend lentement pendant que le gaz chaud monte. Le monoxyde de carbone CO enlève l’oxygène du minerai, étape par étape : c’est la réduction indirecte.', rx: ['3 Fe₂O₃ + CO → 2 Fe₃O₄ + CO₂', 'Fe₃O₄ + CO → 3 FeO + CO₂', 'FeO + CO → Fe + CO₂', 'CaCO₃ → CaO + CO₂ (vers 850 °C)'] },
  { id: 'ventre', nom: 'Ventre', t: '≈ 1 000 à 1 300 °C', y: [3, 3.8], txt: 'La partie la plus large. La charge ramollit. Le carbone du coke enlève directement le dernier oxygène (réduction directe), et le CO₂ redevient du CO au contact du coke.', rx: ['FeO + C → Fe + CO', 'C + CO₂ → 2 CO (réaction de Boudouard)'] },
  { id: 'etalages', nom: 'Étalages', t: '≈ 1 300 à 1 500 °C', y: [1.6, 3], txt: 'La paroi se resserre. Le fer fond et absorbe du carbone (jusqu’à environ 4,5 %) : il devient de la fonte. La gangue et la chaux fondent ensemble : c’est le laitier.', rx: ['Fe + C → fonte (≈ 4,5 % C)', 'SiO₂ + CaO → laitier'] },
  { id: 'tuyeres', nom: 'Tuyères', t: 'Air soufflé ≈ 1 200 °C, flamme ≈ 2 000 °C', y: [2.85, 3.15], txt: 'Des buses tout autour soufflent de l’air chaud. Le coke y brûle : c’est la source de chaleur et de CO de tout le fourneau.', rx: ['C + O₂ → CO₂', 'CO₂ + C → 2 CO'] },
  { id: 'creuset', nom: 'Creuset', t: '≈ 1 450 à 1 500 °C', y: [0, 1.6], txt: 'Le fond. La fonte, lourde, reste en bas ; le laitier, plus léger, flotte dessus. On les coule par des trous séparés plusieurs fois par jour.', rx: ['Densité fonte ≈ 7, laitier ≈ 2,8 : ils se séparent seuls'] }
];
const STEPS = [
  { z: 'gueulard', t: 'Chargement', x: 'Minerai, coke et calcaire sont versés par couches au gueulard. Ils mettront environ six à huit heures à descendre.' },
  { z: 'tuyeres', t: 'Soufflage', x: 'Les tuyères soufflent l’air chaud. Le coke brûle et produit le gaz réducteur CO, qui monte en quelques secondes.' },
  { z: 'cuve', t: 'Réduction indirecte', x: 'Dans la cuve, le CO enlève l’oxygène du minerai : Fe₂O₃, puis Fe₃O₄, puis FeO, puis fer.' },
  { z: 'ventre', t: 'Réduction directe', x: 'Au ventre, la charge ramollit. Le carbone du coke termine la réduction.' },
  { z: 'etalages', t: 'Fusion', x: 'Aux étalages, le fer fond et prend du carbone : c’est la fonte. La gangue et la chaux forment le laitier.' },
  { z: 'creuset', t: 'Coulée', x: 'La fonte et le laitier se séparent dans le creuset, puis sont coulés par des trous différents.' }
];
const QUIZ = [
  { q: 'Quel gaz réduit le minerai dans la cuve ?', c: ['Le dioxyde de carbone CO₂', 'Le monoxyde de carbone CO', 'L’oxygène O₂', 'L’azote N₂'], r: 1, e: 'Le CO prend l’oxygène des oxydes de fer et devient du CO₂.' },
  { q: 'Pourquoi le laitier se trouve-t-il au-dessus de la fonte ?', c: ['Il est plus chaud', 'Il est moins dense', 'Il est soufflé par les tuyères', 'Il refroidit plus vite'], r: 1, e: 'Densité du laitier ≈ 2,8 contre ≈ 7 pour la fonte : il flotte.' },
  { q: 'Si le minerai est plus riche en fer, que devient la quantité de laitier ?', c: ['Elle augmente', 'Elle ne change pas', 'Elle diminue', 'Elle double'], r: 2, e: 'Moins de gangue à éliminer, donc moins de fondant et moins de laitier. Vérifie-le avec le bilan.' }
];

// ---------- Bilan matière simplifié, pour 1 tonne de fonte ----------
// Hypothèses : minerai = hématite Fe₂O₃ + gangue ; fonte à 94,5 % Fe ; 99,5 % du fer passe dans la fonte ;
// gangue à 70 % de silice ; basicité CaO/SiO₂ = 1,1 ; coke à 88 % de carbone et 10 % de cendres ; 45 kg de C dans la fonte.
export function bilan(fe, coke) {
  const FE_FONTE = 945, FE2O3 = 2 * 55.845 / (2 * 55.845 + 3 * 15.999); // 0,699
  const minerai = FE_FONTE / (fe / 100 * 0.995);
  const gangue = minerai * (1 - (fe / 100) / FE2O3);
  const chaux = 1.1 * 0.7 * gangue;
  const cendres = 0.10 * coke;
  const laitier = gangue + chaux + cendres;
  const oxygene = FE_FONTE * (3 * 15.999) / (2 * 55.845);
  const co2 = Math.max(0, 0.88 * coke - 45) * 44.01 / 12.011;
  return { minerai, gangue, chaux, laitier, oxygene, co2 };
}

export function blastFurnace(root, { Voice, toast }) {
  root.innerHTML = `
    <p class="crumb"><a href="#/lab">Laboratoire</a> · Métallurgie générale</p>
    <h1>Le haut-fourneau</h1>
    <p class="lead">Du minerai de fer à la fonte. Fais tourner le fourneau, ouvre-le, puis touche une zone.</p>
    <div class="viz lab3d">
      <div class="stage3d"><canvas aria-label="Haut-fourneau en 3D. Glisse pour tourner, pince pour zoomer, touche une zone."></canvas><p class="nogl" hidden>Ton navigateur ne peut pas afficher la 3D. Les explications et le bilan ci-dessous marchent quand même.</p></div>
      <div class="row tools"><button type="button" class="btn-quiet" id="cut" aria-pressed="true">Vue en coupe</button><button type="button" class="btn-quiet" id="reset">Recentrer</button></div>
      <div class="seg zones" role="group" aria-label="Zones">${ZONES.map((z) => `<button type="button" data-z="${z.id}" aria-pressed="false">${z.nom}</button>`).join('')}</div>
      <div class="zone-info" aria-live="polite"><p class="muted">Touche une zone sur le fourneau ou dans la liste.</p></div>
    </div>
    <h2 class="sec">Le procédé, étape par étape</h2>
    <div class="panel steps">
      <ol class="timeline">${STEPS.map((s, i) => `<li><button type="button" data-i="${i}" aria-label="Étape ${i + 1} : ${s.t}"><span>${i + 1}</span></button></li>`).join('')}</ol>
      <p class="kicker" id="st-k"></p><h3 id="st-t"></h3><p id="st-x"></p>
      <div class="row"><button type="button" class="btn-quiet" id="prev">Précédent</button><button type="button" class="btn" id="next">Étape suivante</button><button type="button" class="btn-quiet" id="say">Écouter</button></div>
    </div>
    <h2 class="sec">Bilan matière pour 1 tonne de fonte</h2>
    <div class="viz">
      <label class="sl"><span>Fer dans le minerai <output class="fe-o"></output> %</span><input type="range" class="fe" min="50" max="68" step="1" value="62"></label>
      <label class="sl"><span>Coke <output class="ck-o"></output> kg par tonne de fonte</span><input type="range" class="ck" min="300" max="550" step="10" value="380"></label>
      <dl class="facts bil"></dl>
      <details class="how"><summary>Comment c’est calculé</summary>
        <p>Minerai = 945 kg de fer ÷ (teneur × 0,995). Gangue = minerai × (1 − teneur ÷ 0,699), car l’hématite Fe₂O₃ contient 69,9 % de fer. Chaux = 1,1 × 0,7 × gangue (basicité 1,1, gangue à 70 % de silice). Laitier = gangue + chaux + cendres du coke (10 %). CO₂ = (0,88 × coke − 45 kg de carbone restés dans la fonte) × 44 ÷ 12.</p>
        <p class="muted">Modèle simplifié pour comprendre les tendances. Un vrai haut-fourneau injecte aussi du charbon pulvérisé et réutilise une partie de ses gaz.</p></details>
    </div>
    <h2 class="sec">Teste-toi</h2><div id="lq"></div>`;

  const $ = (s) => root.querySelector(s);
  const offs = [];
  // ---------- Scène 3D ----------
  const cv = $('canvas'); let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); }
  catch { $('.nogl').hidden = false; cv.hidden = true; }
  let api = { select() {}, focus() {}, play() {}, cut() {}, reset() {} };
  if (renderer) api = scene3d(renderer, cv, (id) => select(id), offs);

  // ---------- Zones ----------
  let cur = null;
  function select(id) {
    cur = id; const z = ZONES.find((x) => x.id === id);
    root.querySelectorAll('.zones button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.z === id));
    $('.zone-info').innerHTML = z ? `<p class="big">${z.nom}</p><p class="small">${z.t}</p><p>${z.txt}</p><ul class="rx">${z.rx.map((r) => `<li>${r}</li>`).join('')}</ul>` : '';
    api.select(id);
  }
  root.querySelectorAll('.zones button').forEach((b) => b.onclick = () => { select(b.dataset.z); api.focus(b.dataset.z); });
  $('#cut').onclick = (e) => { const on = e.currentTarget.getAttribute('aria-pressed') !== 'true'; e.currentTarget.setAttribute('aria-pressed', on); api.cut(on); };
  $('#reset').onclick = () => api.reset();

  // ---------- Étapes (indépendantes de la voix) ----------
  let si = 0;
  function step(i, animate = true) {
    si = Math.max(0, Math.min(STEPS.length - 1, i)); const s = STEPS[si];
    root.querySelectorAll('.timeline button').forEach((b, k) => { b.classList.toggle('done', k < si); b.setAttribute('aria-current', k === si ? 'step' : 'false'); });
    $('#st-k').textContent = `Étape ${si + 1} sur ${STEPS.length}`; $('#st-t').textContent = s.t; $('#st-x').textContent = s.x;
    $('#prev').disabled = si === 0; $('#next').textContent = si === STEPS.length - 1 ? 'Recommencer' : 'Étape suivante';
    select(s.z); if (animate) { api.focus(s.z); api.play(s.z); }
  }
  root.querySelectorAll('.timeline button').forEach((b) => b.onclick = () => step(+b.dataset.i));
  $('#prev').onclick = () => step(si - 1);
  $('#next').onclick = () => step(si === STEPS.length - 1 ? 0 : si + 1);
  $('#say').onclick = (e) => Voice.speak(`${STEPS[si].t}. ${STEPS[si].x} ${ZONES.find((z) => z.id === STEPS[si].z).txt}`, e.currentTarget);
  step(0, false);

  // ---------- Bilan ----------
  const fe = $('.fe'), ck = $('.ck');
  const upd = () => {
    const b = bilan(+fe.value, +ck.value);
    $('.fe-o').textContent = fe.value; $('.ck-o').textContent = ck.value;
    $('.bil').innerHTML = [['Minerai à charger', b.minerai], ['Gangue à éliminer', b.gangue], ['Chaux (fondant)', b.chaux], ['Laitier produit', b.laitier], ['Oxygène retiré du minerai', b.oxygene], ['CO₂ venant du coke', b.co2]]
      .map(([k, v]) => `<div><dt>${k}</dt><dd>${fr(Math.round(v / 5) * 5)} kg</dd></div>`).join('');
  };
  fe.oninput = upd; ck.oninput = upd; upd();

  // ---------- Quiz ----------
  const lq = $('#lq'); let good = 0, done = 0;
  lq.innerHTML = QUIZ.map((q, k) => `<fieldset class="panel q" data-k="${k}"><legend>${esc(q.q)}</legend><div class="choices">${q.c.map((x, j) => `<button type="button" data-j="${j}">${esc(x)}</button>`).join('')}</div><p class="expl" hidden></p></fieldset>`).join('');
  lq.querySelectorAll('.q').forEach((el) => {
    const q = QUIZ[+el.dataset.k];
    el.querySelectorAll('.choices button').forEach((b) => b.onclick = () => {
      if (el.dataset.done) return; el.dataset.done = 1; done++;
      const ok = +b.dataset.j === q.r; if (ok) good++;
      b.classList.add(ok ? 'ok' : 'ko'); el.querySelectorAll('.choices button')[q.r].classList.add('ok');
      el.querySelectorAll('.choices button').forEach((x) => x.setAttribute('aria-disabled', 'true'));
      const ex = el.querySelector('.expl'); ex.hidden = false; ex.textContent = (ok ? 'Juste. ' : 'Pas tout à fait. ') + q.e;
      if (done === QUIZ.length) { toast(`${good} sur ${QUIZ.length}.`); try { const s = JSON.parse(localStorage.forge_lab || '{}'); s['haut-fourneau'] = Math.max(s['haut-fourneau'] || 0, good / QUIZ.length); localStorage.forge_lab = JSON.stringify(s); } catch { /* stockage indisponible */ } }
    });
  });

  window.__forgeLab = { select, step, bilan, api }; // pour les tests automatiques
  return () => { offs.forEach((f) => f()); renderer && renderer.dispose(); delete window.__forgeLab; };
}

// ---------- Construction de la scène ----------
function scene3d(renderer, cv, onPick, offs) {
  const col = (n, d) => new THREE.Color(tok(n) || d);
  const C = { shell: col('--surface-2', '#eceeed'), line: col('--muted', '#5f605d'), acc: col('--accent', '#1b6e66'), soft: col('--accent-soft', '#dbeae8'), ink: col('--text', '#1f201d') };
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(35, 1, 0.1, 200);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8f8c, 1.6));
  const sun = new THREE.DirectionalLight(0xffffff, 1.4); sun.position.set(6, 12, 8); scene.add(sun);

  const R = (y) => { // rayon intérieur du profil, de bas en haut
    if (y <= 1.6) return 1.45; if (y <= 3) return 1.45 + (y - 1.6) / 1.4 * 0.55; if (y <= 3.8) return 2.0;
    if (y <= 9) return 2.0 - (y - 3.8) / 5.2 * 0.75; return 1.25 - (y - 9) * 0.1;
  };
  // Ouverture de la coupe tournée vers la caméra de départ (x = r·sin φ, z = r·cos φ)
  const GAP = Math.PI * 0.6, FACE = Math.atan2(11, 15), CUT = { start: FACE + GAP / 2, len: Math.PI * 2 - GAP };
  const group = new THREE.Group(); group.position.y = -5; scene.add(group);
  const zoneMesh = {};
  const shellMat = () => new THREE.MeshStandardMaterial({ color: C.shell, roughness: 0.85, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1 });
  function shell(full) {
    for (const z of ZONES) {
      if (z.id === 'tuyeres') continue;
      const [a, b] = z.y, pts = [];
      for (let k = 0; k <= 12; k++) { const y = a + (b - a) * k / 12; pts.push(new THREE.Vector2(R(y) + 0.18, y)); }
      const g = new THREE.LatheGeometry(pts, 64, full ? 0 : CUT.start, full ? Math.PI * 2 : CUT.len);
      const m = zoneMesh[z.id] || new THREE.Mesh(g, shellMat(z));
      m.geometry.dispose(); m.geometry = g; m.userData.zone = z.id;
      const edges = new THREE.LineSegments(new THREE.EdgesGeometry(g, 30), new THREE.LineBasicMaterial({ color: C.line, transparent: true, opacity: 0.35 }));
      if (m.children[0]) { m.children[0].geometry.dispose(); m.remove(m.children[0]); }
      m.add(edges); zoneMesh[z.id] = m; group.add(m);
    }
  }
  shell(false);
  // Tuyères : petites buses autour du haut des étalages
  const tuy = new THREE.Group(); tuy.userData.zone = 'tuyeres';
  const tg = new THREE.CylinderGeometry(0.09, 0.12, 0.9, 12); tg.rotateZ(Math.PI / 2);
  const tm = new THREE.MeshStandardMaterial({ color: C.line, roughness: 0.6 });
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, t = new THREE.Mesh(tg, tm); t.position.set(Math.cos(a) * 2.1, 2.95, Math.sin(a) * 2.1); t.rotation.y = -a; t.userData.zone = 'tuyeres'; tuy.add(t); }
  group.add(tuy); zoneMesh.tuyeres = tuy;
  // Intérieur : couches de charge (minerai et coke) dans la cuve, bain dans le creuset
  const ore = new THREE.MeshStandardMaterial({ color: new THREE.Color('#9c7a66'), roughness: 1 });
  const coke = new THREE.MeshStandardMaterial({ color: new THREE.Color('#4a4b48'), roughness: 1 });
  for (let y = 3.9, k = 0; y < 9; y += 0.42, k++) {
    const h = 0.4, r = R(y + h / 2) - 0.02, g = new THREE.CylinderGeometry(r * 0.97, r * 0.97, h, 48);
    const m = new THREE.Mesh(g, k % 2 ? coke : ore); m.position.y = y + h / 2; m.userData.zone = 'cuve'; group.add(m);
  }
  const bath = (y0, h, color, zone) => { const g = new THREE.CylinderGeometry(1.4, 1.4, h, 48); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: new THREE.Color(color), roughness: 0.4 })); m.position.y = y0 + h / 2; m.userData.zone = zone; group.add(m); return m; };
  bath(0.05, 0.75, '#c4673a', 'creuset'); bath(0.8, 0.45, '#cdbf9e', 'creuset');
  // Particules : gaz qui monte (bulles claires) et gouttes de métal qui descendent
  const pg = new THREE.SphereGeometry(0.07, 8, 6);
  const gas = new THREE.InstancedMesh(pg, new THREE.MeshBasicMaterial({ color: C.soft }), 36);
  const drops = new THREE.InstancedMesh(pg, new THREE.MeshBasicMaterial({ color: new THREE.Color('#c4673a') }), 24);
  gas.visible = drops.visible = false; group.add(gas, drops);
  const seeds = Array.from({ length: 36 }, (_, i) => [Math.random(), Math.random() * Math.PI * 2, Math.random()]);

  const ctl = new OrbitControls(cam, cv);
  ctl.enableDamping = false; ctl.enablePan = false; ctl.minDistance = 7; ctl.maxDistance = 30; ctl.target.set(0, 0, 0);
  const HOME = new THREE.Vector3(11, 4, 15);
  cam.position.copy(HOME); ctl.update();

  let need = true; const render = () => { need = true; };
  let raf = requestAnimationFrame(function loop() { if (need) { renderer.render(scene, cam); need = false; } raf = requestAnimationFrame(loop); });
  ctl.addEventListener('change', render);
  const resize = () => { const w = cv.clientWidth || 320, h = Math.round(Math.min(460, Math.max(320, w * 0.9))); renderer.setSize(w, h, false); cv.style.height = h + 'px'; cam.aspect = w / h; cam.updateProjectionMatrix(); render(); };
  const ro = new ResizeObserver(resize); ro.observe(cv); resize();

  // Sélection au toucher (un appui sans glisser)
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(); let down = null;
  cv.addEventListener('pointerdown', (e) => { down = [e.clientX, e.clientY]; });
  cv.addEventListener('pointerup', (e) => {
    if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 6) return;
    const r = cv.getBoundingClientRect(); ptr.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1);
    ray.setFromCamera(ptr, cam);
    const hit = ray.intersectObjects(group.children, true).find((h) => (h.object.userData.zone || h.object.parent?.userData.zone));
    if (hit) onPick(hit.object.userData.zone || hit.object.parent.userData.zone);
  });

  // Mouvements bornés : chaque animation s'arrête seule
  const stops = {};
  const stopAnim = () => Object.values(stops).forEach((f) => f());
  function tween(ms, frame, ch = 'cam') {
    stops[ch]?.();
    if (reduce()) { frame(1); render(); return; }
    let id, t0 = performance.now(), alive = true;
    const st = (t) => { if (!alive) return; const p = Math.min(1, (t - t0) / ms); frame(p); render(); if (p < 1) id = requestAnimationFrame(st); };
    id = requestAnimationFrame(st); stops[ch] = () => { alive = false; cancelAnimationFrame(id); };
  }
  const ease = (p) => 1 - Math.pow(1 - p, 3);
  function moveTo(pos, tgt) {
    const p0 = cam.position.clone(), t0 = ctl.target.clone();
    tween(800, (p) => { const k = ease(p); cam.position.lerpVectors(p0, pos, k); ctl.target.lerpVectors(t0, tgt, k); ctl.update(); });
  }
  const dummy = new THREE.Object3D();
  function particles(p, zone) {
    const showGas = ['tuyeres', 'cuve', 'ventre', 'gueulard'].includes(zone), showDrops = ['etalages', 'creuset', 'ventre'].includes(zone);
    gas.visible = showGas && p < 1; drops.visible = showDrops && p < 1;
    seeds.forEach(([u, a, v], i) => {
      const y = 3 + ((u + p * 1.5) % 1) * 6.5, r = R(y) * 0.6 * v;
      dummy.position.set(Math.cos(a) * r, y, Math.sin(a) * r); dummy.updateMatrix(); gas.setMatrixAt(i, dummy.matrix);
      if (i < 24) { const y2 = 3.2 - ((u + p * 1.2) % 1) * 2.2, r2 = R(y2) * 0.5 * v; dummy.position.set(Math.cos(a) * r2, y2, Math.sin(a) * r2); dummy.updateMatrix(); drops.setMatrixAt(i, dummy.matrix); }
    });
    gas.instanceMatrix.needsUpdate = drops.instanceMatrix.needsUpdate = true;
  }

  let sel = null;
  const paint = (id) => {
    sel = id;
    for (const [k, m] of Object.entries(zoneMesh)) {
      const on = k === id;
      if (k === 'tuyeres') tm.color.copy(on ? C.acc : C.line);
      else m.material.color.copy(on ? C.soft : C.shell), m.children[0].material.color.copy(on ? C.acc : C.line), m.children[0].material.opacity = on ? 0.9 : 0.35;
    }
    render();
  };

  offs.push(() => { stopAnim(); cancelAnimationFrame(raf); ro.disconnect(); ctl.dispose(); scene.traverse((o) => { o.geometry?.dispose(); }); });
  return {
    select: paint,
    focus(id) { const z = ZONES.find((x) => x.id === id); if (!z) return; const y = (z.y[0] + z.y[1]) / 2 - 5; moveTo(new THREE.Vector3(9, y + 2.5, 11), new THREE.Vector3(0, y, 0)); },
    play(id) { tween(4000, (p) => particles(p, id), 'fx'); },
    cut(on) { shell(!on); paint(sel); },
    reset() { moveTo(HOME.clone(), new THREE.Vector3(0, 0, 0)); }
  };
}
